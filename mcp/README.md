# Read-only MCP server
Stdlib Python, shells to duckdb CLI. Tools: `query` (single SELECT/WITH,
200-row cap, 30s timeout, file-read functions banned), `schema`.
```json
{"mcpServers":{"pumpfun-data":{"command":"python3","args":["/path/to/pumpfun-data/mcp/server.py"],
 "env":{"DUCKDB_BIN":"duckdb","FEATURE_STORE_DIR":"/path/to/feature-store"}}}}
```
Build feature store first (`scripts/build_feature_store.sh`) or query
`mint_features_sample` repo-local. Read ../AGENTS.md before querying.
