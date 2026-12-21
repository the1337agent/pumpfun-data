#!/usr/bin/env python3
"""Read-only MCP server (stdio, JSON-RPC) over pumpfun-data DuckDB views.

Stdlib only; shells out to duckdb CLI. Safety: SELECT/WITH/DESCRIBE/SHOW only,
single statement, max 200 rows, 30s timeout, external access disabled after
view init, no ATTACH/COPY/INSTALL/LOAD/PRAGMA writes.
Env: DUCKDB_BIN, FEATURE_STORE_DIR, PUMPFUN_DATA_DIR (repo root).
"""
import json, os, re, subprocess, sys

REPO = os.environ.get("PUMPFUN_DATA_DIR", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DUCKDB = os.environ.get("DUCKDB_BIN", "duckdb")
MAX_ROWS, TIMEOUT = 200, 30
BANNED = re.compile(r"\b(attach|copy|install|load|pragma|create|insert|update|delete|drop|alter|export|import|call|set|read_parquet|read_csv|read_json|read_file|glob|httpfs|st_read)\b", re.I)

def run_sql(sql: str) -> str:
    sql = sql.strip().rstrip(";")
    if ";" in sql or not re.match(r"(?is)^(select|with|describe|show)\b", sql) or BANNED.search(sql):
        return "ERROR: only single read-only SELECT/WITH/DESCRIBE/SHOW allowed"
    init = open(os.path.join(REPO, "sql", "init_views.sql")).read()
    body = sql if re.match(r"(?is)^(describe|show)\b", sql) else f"SELECT * FROM ({sql}) LIMIT {MAX_ROWS}"
    wrapped = f"{init}\n.mode json\n{body};"
    try:
        p = subprocess.run([DUCKDB, "-batch", "-noheader"], input=wrapped,
                           capture_output=True, text=True, timeout=TIMEOUT, cwd=REPO)
    except subprocess.TimeoutExpired:
        return f"ERROR: timeout {TIMEOUT}s"
    out = (p.stdout or "").strip()
    return out[-20000:] if p.returncode == 0 else f"ERROR: {(p.stderr or out)[-2000:]}"

TOOLS = [
    {"name": "query", "description": "Read-only SQL over views mint_features (6.7M Astrolabe mints), master_features (3.96M), migrated_curve_features (migrated-only survivorship), mint_features_sample. Max 200 rows. Read AGENTS.md pitfalls first: stratify mayhem x is_sol_quote, labels are not features, ex-top3/+1s gate for strategies.",
     "inputSchema": {"type": "object", "properties": {"sql": {"type": "string"}}, "required": ["sql"]}},
    {"name": "schema", "description": "Describe a view/table by name.",
     "inputSchema": {"type": "object", "properties": {"table": {"type": "string"}}, "required": ["table"]}},
]

def handle(req):
    m, i = req.get("method"), req.get("id")
    if m == "initialize":
        return {"jsonrpc": "2.0", "id": i, "result": {"protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}}, "serverInfo": {"name": "pumpfun-data", "version": "1.0.0"}}}
    if m == "tools/list":
        return {"jsonrpc": "2.0", "id": i, "result": {"tools": TOOLS}}
    if m == "tools/call":
        p = req.get("params", {}); name, args = p.get("name"), p.get("arguments", {})
        if name == "query":
            text = run_sql(args.get("sql", ""))
        elif name == "schema":
            t = re.sub(r"[^A-Za-z0-9_]", "", args.get("table", ""))
            text = run_sql(f"DESCRIBE {t}") if t else "ERROR: table required"
        else:
            text = "ERROR: unknown tool"
        return {"jsonrpc": "2.0", "id": i, "result": {"content": [{"type": "text", "text": text}]}}
    if i is not None:
        return {"jsonrpc": "2.0", "id": i, "error": {"code": -32601, "message": "method not found"}}
    return None

if __name__ == "__main__":
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            resp = handle(json.loads(line))
        except Exception as e:  # keep server alive
            resp = {"jsonrpc": "2.0", "id": None, "error": {"code": -32603, "message": str(e)}}
        if resp:
            print(json.dumps(resp), flush=True)
