#!/usr/bin/env python3
"""Compact Anaxer daily JSONL (creations/graduations) to partitioned Parquet.

Input:  $ANAXER_DIR/{creations,graduations}_YYYY-MM-DD.jsonl (logger output)
Output: $ANAXER_DIR/parquet/{channel}/date=YYYY-MM-DD/data.parquet
Dedupes on signature, flattens data.* fields, keeps raw JSON. Idempotent:
re-running a day rewrites that partition from the full JSONL.
Uses duckdb CLI (DUCKDB_BIN env). Usage: anaxer_compact.py [YYYY-MM-DD ...]
Default: all dates found. Schedule daily after UTC midnight; logger must
never stop (forward-only stream, gaps are permanent).
"""
import glob, os, re, subprocess, sys

ANAXER_DIR = os.environ.get("ANAXER_DIR", os.path.expanduser("~/workspace/band-scanner-sniper/data/anaxer"))
DUCKDB = os.environ.get("DUCKDB_BIN", "duckdb")

FIELDS = {
    "creations": """data.signature AS signature, data.slot AS slot,
      to_timestamp(data.timestamp/1000) AS block_time, data.source AS source,
      data.mint AS mint, data.creator AS creator, data.name AS name,
      data.symbol AS symbol, data.uri AS uri, data.mayhemMode AS mayhem_mode,
      data.socials.website AS website, data.socials.twitter AS twitter,
      data.socials.telegram AS telegram""",
    "graduations": """data.signature AS signature, data.slot AS slot,
      to_timestamp(data.timestamp/1000) AS block_time, data.source AS source,
      data.mint AS mint, data.name AS name, data.symbol AS symbol,
      data.uri AS uri, data.mayhemMode AS mayhem_mode,
      data.liquiditySol AS liquidity_sol, data.liquidityUsd AS liquidity_usd,
      data.timeToGraduateSeconds AS time_to_graduate_seconds""",
}

def compact(channel: str, date: str) -> int:
    src = os.path.join(ANAXER_DIR, f"{channel}_{date}.jsonl")
    if not os.path.exists(src):
        return 0
    outdir = os.path.join(ANAXER_DIR, "parquet", channel, f"date={date}")
    os.makedirs(outdir, exist_ok=True)
    out = os.path.join(outdir, "data.parquet")
    sql = f"""
    COPY (
      SELECT * FROM (
        SELECT {FIELDS[channel]}, _recv_ts, to_json(data) AS raw_json,
               row_number() OVER (PARTITION BY data.signature ORDER BY _recv_ts) AS rn
        FROM read_json_auto('{src}', format='newline_delimited')
      ) WHERE rn = 1 ORDER BY block_time
    ) TO '{out}' (FORMAT PARQUET, COMPRESSION ZSTD);
    SELECT count(*) FROM read_parquet('{out}');"""
    p = subprocess.run([DUCKDB, "-batch", "-noheader", "-list"], input=sql,
                       capture_output=True, text=True, timeout=300)
    if p.returncode != 0:
        raise SystemExit(f"{channel} {date} failed: {p.stderr[-1000:]}")
    n = int(p.stdout.strip().splitlines()[-1])
    print(f"{channel} {date}: {n} rows -> {out}")
    return n

if __name__ == "__main__":
    dates = sys.argv[1:]
    if not dates:
        found = glob.glob(os.path.join(ANAXER_DIR, "*_20*.jsonl"))
        dates = sorted({re.search(r"(\d{4}-\d{2}-\d{2})", f).group(1) for f in found})
    for d in dates:
        for ch in FIELDS:
            compact(ch, d)
