#!/usr/bin/env python3
"""Pull fresher pump.fun data from Astrolabe (On-Chain Divers) via its free MCP endpoint.

No account, no key, read-only SQL over ClickHouse. Data loads daily at 11:00 UTC
for the previous UTC day, so the newest complete day is yesterday (UTC).

Usage (needs pyarrow + requests; the workspace venv has both):
    ~/workspace/.venv-pyarrow/bin/python pull_astrolabe.py \
        --start 2026-11-17 --end 2026-12-07 \
        --tables launches,migrations,curve,pumpswap --slice-days 3

- launches / migrations: full pull for [--start, --end] (UTC days, inclusive).
- curve / pumpswap: bounded Kaggle-style slice for tokens that MIGRATED in the
  last --slice-days days of the range: bonding-curve swaps (failed=0, 30-day
  lookback, cut at migration_time+60s) and PumpSwap swaps on the migration
  pool in [migration_time, migration_time+60s].
  A full trade pull is not reasonable through this endpoint: pumpfun_v2_swaps
  is ~17-20M rows/day (~4M/day with failed=0) and pumpswap_all_swaps ~15M/day.

Output: zstd Parquet files in --out (default: this script's directory).
Queries are sequential with a small delay; on HTTP errors it retries a few
times with backoff, then stops rather than hammering the endpoint.
"""
import argparse
import datetime as dt
import http.client
import json
import os
import sys
import time
import urllib.error
import urllib.request

try:
    import requests as _requests
    _RETRYABLE = (_requests.exceptions.RequestException,)
except ImportError:
    _RETRYABLE = ()

MCP_URL = "https://astrolabe.cartographer.club/mcp"
# Cloudflare 403s the default python-urllib user agent; identify as an MCP client.
USER_AGENT = "claude-code/1.0 (MCP client)"


class Astrolabe:
    """Minimal MCP (streamable HTTP) client, stdlib only."""

    def __init__(self, delay=0.5):
        self.session = None
        self._id = 0
        self.delay = delay
        self.queries = 0
        self._init_session()

    def _init_session(self):
        self.session = None
        self._rpc("initialize", {
            "protocolVersion": "2025-03-26",
            "capabilities": {},
            "clientInfo": {"name": "claude-code", "version": "1.0"},
        })
        self._notify("notifications/initialized")

    def _post(self, payload):
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": USER_AGENT,
        }
        if self.session:
            headers["Mcp-Session-Id"] = self.session
        try:
            import requests
        except ImportError:
            requests = None
        if requests is not None:
            resp = requests.post(MCP_URL, json=payload, headers=headers, timeout=300)
            sid = resp.headers.get("mcp-session-id")
            if sid:
                self.session = sid
            if resp.status_code >= 400:
                raise urllib.error.HTTPError(
                    MCP_URL, resp.status_code, resp.text[:500], resp.headers, None)
            return resp.text
        headers["Connection"] = "close"
        headers["Accept-Encoding"] = "identity"
        req = urllib.request.Request(
            MCP_URL, data=json.dumps(payload).encode(), headers=headers, method="POST")
        with urllib.request.urlopen(req, timeout=300) as resp:
            sid = resp.headers.get("mcp-session-id")
            if sid:
                self.session = sid
            try:
                body = resp.read()
            except http.client.IncompleteRead as e:
                body = e.partial  # SSE stream closed after the message
            return body.decode("utf-8", "replace")

    def _rpc(self, method, params=None):
        self._id += 1
        body = self._post({"jsonrpc": "2.0", "id": self._id,
                           "method": method, "params": params or {}})
        for line in body.splitlines():
            if line.startswith("data:"):
                msg = json.loads(line[5:].strip())
                if msg.get("id") == self._id:
                    if "error" in msg:
                        raise RuntimeError(f"MCP error: {json.dumps(msg['error'])[:1000]}")
                    return msg.get("result")
        raise RuntimeError(f"no matching MCP response: {body[:500]}")

    def _notify(self, method):
        try:
            self._post({"jsonrpc": "2.0", "method": method})
        except Exception:
            pass

    def query(self, sql, retries=3):
        """Run SQL via run_query; return (columns, rows). Retries transient HTTP errors."""
        last = None
        for attempt in range(retries):
            try:
                self.queries += 1
                res = self._rpc("tools/call", {"name": "run_query",
                                               "arguments": {"query": sql}})
                texts = [c.get("text", "") for c in res.get("content", [])
                         if c.get("type") == "text"]
                text = "\n".join(texts)
                if res.get("isError"):
                    raise RuntimeError(f"query error: {text[:1000]}")
                data = json.loads(text)
                if self.delay:
                    time.sleep(self.delay)
                return data["columns"], data["rows"]
            except (urllib.error.URLError, http.client.HTTPException,
                    ConnectionError, TimeoutError, json.JSONDecodeError) + _RETRYABLE as e:
                # JSONDecodeError here = truncated SSE body on a large result;
                # retrying the same read-only query is safe. If it persists,
                # lower --chunk (50k launch rows ≈ 29MB and truncates).
                last = e
                wait = 5 * (attempt + 1)
                print(f"  {type(e).__name__}: {e}; re-init session, retry in {wait}s",
                      file=sys.stderr)
                time.sleep(wait)
                try:
                    self._init_session()
                except Exception as e2:
                    last = e2
        raise RuntimeError(f"query failed after {retries} tries: {last}")

    def scalar(self, sql):
        _, rows = self.query(sql)
        return rows[0][0]


def clean(col):
    """FixedString columns come back zero-padded; strip NULs in SQL."""
    return f"replaceAll(CAST({col} AS String), '\\\\0', '')"


LAUNCH_COLS = [
    ("block_time", "block_time", "ts"),
    ("slot", "slot", "int"),
    ("tx_idx", "tx_idx", "int"),
    ("mint", clean("mint"), "str"),
    ("creator", clean("creator"), "str"),
    ("name", clean("name"), "str"),        # FixedString(20): truncated at 20 bytes
    ("symbol", clean("symbol"), "str"),    # FixedString(16): truncated at 16 bytes
    ("url", clean("url"), "str"),
    ("bundle_size", "bundle_size", "int"),
    ("bundled_buys", "bundled_buys", "int"),          # lamports
    ("bundled_buys_count", "bundled_buys_count", "int"),
    ("dev_balance", "dev_balance", "int"),            # lamports
    ("curve_address", clean("curve_address"), "str"),
    ("creation_ix_index", "creation_ix_index", "int"),
    ("mayhem_mode", "mayhem_mode", "int"),
    ("is_cashback_enabled", "is_cashback_enabled", "int"),
    ("token_program", "token_program", "str"),
    ("quote_coin", clean("quote_coin"), "str"),
    ("signature", "signature", "str"),
    ("fee_payer", "fee_payer", "str"),
    ("parent_program", "parent_program", "str"),
]

MIGRATION_COLS = [
    ("block_time", "block_time", "ts"),
    ("block_date_utc", "toString(block_date_utc)", "str"),
    ("slot", "slot", "int"),
    ("tx_idx", "tx_idx", "int"),
    ("user", "user", "str"),
    ("mint", "mint", "str"),
    ("mint_amount", "mint_amount", "int"),
    ("sol_amount", "sol_amount", "int"),              # lamports into pool
    ("pool_migration_fee", "pool_migration_fee", "int"),
    ("bonding_curve", "bonding_curve", "str"),
    ("pool", "pool", "str"),
    ("signature", "signature", "str"),
    ("parent_program", "parent_program", "str"),
]

CURVE_COLS = [
    ("migration_time", "g.block_time", "ts"),
    ("block_time", "s.block_time", "ts"),
    ("slot", "s.slot", "int"),
    ("tx_idx", "s.tx_idx", "int"),
    ("ix_idx", "s.ix_idx", "int"),
    ("signing_wallet", "s.signing_wallet", "str"),
    ("fee_payer", "s.fee_payer", "str"),
    ("direction", "s.direction", "str"),              # buy / sell
    ("base_coin", "s.base_coin", "str"),              # mint
    ("quote_coin", "s.quote_coin", "str"),
    ("instruction_type", "s.instruction_type", "str"),
    ("base_coin_amount", "s.base_coin_amount", "int"),    # token base units
    ("quote_coin_amount", "s.quote_coin_amount", "int"),  # lamports if quote=SOL
    ("virtual_token_balance_after", "s.virtual_token_balance_after", "int"),
    ("virtual_sol_balance_after", "s.virtual_sol_balance_after", "int"),  # lamports
    ("failed", "s.failed", "int"),                    # always 0 in this pull
    ("terminal", "s.terminal", "str"),
    ("parent_program", "s.parent_program", "str"),
    ("signature", "s.signature", "str"),
]

PUMPSWAP_COLS = [
    ("migration_time", "g.block_time", "ts"),
    ("block_time", "p.block_time", "ts"),
    ("slot", "p.slot", "int"),
    ("tx_idx", "p.tx_idx", "int"),
    ("ix_idx", "p.ix_idx", "int"),
    ("signing_wallet", "p.signing_wallet", "str"),
    ("fee_payer", "p.fee_payer", "str"),
    ("direction", "p.direction", "str"),              # B / S relative to base
    ("base_token", "p.base_token", "str"),            # mint
    ("quote_token", "p.quote_token", "str"),
    ("base_token_amount", "p.base_token_amount", "int"),
    ("quote_token_amount", "p.quote_token_amount", "int"),  # lamports if quote=SOL
    ("pool", "p.pool", "str"),
    ("pool_base_token_reserves_before", "p.pool_base_token_reserves_before", "int"),
    ("pool_quote_token_reserves_before", "p.pool_quote_token_reserves_before", "int"),
    ("pool_base_token_reserves_after", "p.pool_base_token_reserves_after", "int"),
    ("pool_quote_token_reserves_after", "p.pool_quote_token_reserves_after", "int"),
    ("coin_creator", "p.coin_creator", "str"),
    ("terminal", "p.terminal", "str"),
    ("parent_program", "p.parent_program", "str"),
    ("signature", "p.signature", "str"),
]


def select_sql(cols):
    return ", ".join(f"{expr} AS {name}" for name, expr, _ in cols)


def write_parquet(path, cols, rows):
    import pyarrow as pa
    import pyarrow.parquet as pq

    arrays = {}
    for i, (name, _expr, kind) in enumerate(cols):
        vals = [r[i] for r in rows]
        if kind == "ts":
            vals = [dt.datetime.strptime(v, "%Y-%m-%d %H:%M:%S") if v else None
                    for v in vals]
            arrays[name] = pa.array(vals, type=pa.timestamp("s"))
        elif kind == "int":
            arrays[name] = pa.array([int(v) if v is not None else None for v in vals],
                                    type=pa.int64())
        else:
            arrays[name] = pa.array([str(v) if v is not None else None for v in vals],
                                    type=pa.string())
    table = pa.table(arrays)
    pq.write_table(table, path, compression="zstd")
    return table.num_rows


def pull_paged(client, base_sql, key_exprs, key_indices, chunk, label):
    """Keyset paging: WHERE (k1,k2,...) > (last row's keys) ORDER BY k1,k2,...

    Keys start with (slot, tx_idx), the tables' sorting key, so each chunk is
    an index range scan instead of a re-sort (OFFSET paging was ~12s/chunk).
    """
    rows, last = [], None
    order_by = ", ".join(key_exprs)
    while True:
        where = ""
        if last is not None:
            vals = ", ".join(
                f"'{str(v).replace(chr(39), chr(39) * 2)}'" if isinstance(v, str)
                else str(v) for v in last)
            where = f" AND ({order_by}) > ({vals})"
        sql = f"{base_sql}{where} ORDER BY {order_by} LIMIT {chunk}"
        _, batch = client.query(sql)
        rows.extend(batch)
        print(f"  {label}: +{len(batch)} (total {len(rows)})", flush=True)
        if len(batch) < chunk:
            return rows
        last = [batch[-1][i] for i in key_indices]


def daterange(start, end):
    d = start
    while d <= end:
        yield d
        d += dt.timedelta(days=1)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--start", default="2026-11-17", help="first UTC day (inclusive)")
    ap.add_argument("--end", default=None,
                    help="last UTC day (inclusive); default = latest day in the data")
    ap.add_argument("--tables", default="launches,migrations,curve,pumpswap")
    ap.add_argument("--slice-days", type=int, default=3,
                    help="migration days at the end of the range for curve/pumpswap")
    ap.add_argument("--chunk", type=int, default=20000,
                    help="rows per query (50k truncates; 20k tested OK)")
    ap.add_argument("--out", default=os.path.dirname(os.path.abspath(__file__)))
    args = ap.parse_args()

    start = dt.date.fromisoformat(args.start)
    client = Astrolabe()
    latest = client.scalar("SELECT max(block_date_utc) FROM solana.pfamm_migrations")
    end = dt.date.fromisoformat(args.end) if args.end else dt.date.fromisoformat(str(latest))
    print(f"Astrolabe latest day: {latest}; pulling {start} .. {end}")
    os.makedirs(args.out, exist_ok=True)
    summary = {}

    tables = [t.strip() for t in args.tables.split(",") if t.strip()]

    if "launches" in tables:
        rows = []
        for day in daterange(start, end):
            nxt = day + dt.timedelta(days=1)
            base = (f"SELECT {select_sql(LAUNCH_COLS)} FROM solana.pumpfun_token_creation "
                    f"WHERE block_time >= '{day} 00:00:00' AND block_time < '{nxt} 00:00:00'")
            rows += pull_paged(client, base,
                               ["slot", "tx_idx", "creation_ix_index"], [1, 2, 13],
                               args.chunk, f"launches {day}")
        path = os.path.join(args.out, f"launches_{start}_{end}.parquet")
        summary[path] = write_parquet(path, LAUNCH_COLS, rows)

    if "migrations" in tables:
        base = (f"SELECT {select_sql(MIGRATION_COLS)} FROM solana.pfamm_migrations "
                f"WHERE block_date_utc >= '{start}' AND block_date_utc <= '{end}'")
        rows = pull_paged(client, base, ["slot", "tx_idx", "mint"], [2, 3, 5],
                          args.chunk, "migrations")
        path = os.path.join(args.out, f"migrations_{start}_{end}.parquet")
        summary[path] = write_parquet(path, MIGRATION_COLS, rows)

    slice_start = end - dt.timedelta(days=args.slice_days - 1)
    if "curve" in tables:
        rows = []
        for day in daterange(slice_start, end):
            base = (
                f"SELECT {select_sql(CURVE_COLS)} FROM solana.pumpfun_v2_swaps s "
                f"INNER JOIN solana.pfamm_migrations g ON s.base_coin = g.mint "
                f"WHERE g.block_date_utc = '{day}' AND s.failed = 0 "
                f"AND s.block_date_utc >= '{day - dt.timedelta(days=31)}' "
                f"AND s.block_date_utc <= '{day + dt.timedelta(days=1)}' "
                f"AND s.block_time >= g.block_time - INTERVAL 30 DAY "
                f"AND s.block_time <= g.block_time + INTERVAL 60 SECOND")
            rows += pull_paged(client, base,
                               ["s.slot", "s.tx_idx", "s.ix_idx", "s.signature"],
                               [2, 3, 4, 18], args.chunk, f"curve mig-day {day}")
        path = os.path.join(args.out, f"curve_swaps_migrated_{slice_start}_{end}.parquet")
        summary[path] = write_parquet(path, CURVE_COLS, rows)

    if "pumpswap" in tables:
        rows = []
        for day in daterange(slice_start, end):
            base = (
                f"SELECT {select_sql(PUMPSWAP_COLS)} FROM solana.pumpswap_all_swaps p "
                f"INNER JOIN solana.pfamm_migrations g ON p.pool = g.pool "
                f"WHERE g.block_date_utc = '{day}' "
                f"AND p.block_date_utc >= '{day}' "
                f"AND p.block_date_utc <= '{day + dt.timedelta(days=1)}' "
                f"AND p.block_time >= g.block_time "
                f"AND p.block_time <= g.block_time + INTERVAL 60 SECOND")
            rows += pull_paged(client, base,
                               ["p.slot", "p.tx_idx", "p.ix_idx", "p.signature"],
                               [2, 3, 4, 20], args.chunk, f"pumpswap mig-day {day}")
        path = os.path.join(args.out, f"pumpswap_first60s_{slice_start}_{end}.parquet")
        summary[path] = write_parquet(path, PUMPSWAP_COLS, rows)

    print(json.dumps({"queries": client.queries, "files": summary}, indent=2))


if __name__ == "__main__":
    main()
