# pumpfun-data

Pump.fun / Solana memecoin research data pack for AI agents and analysts.
Aggregates, schemas, samples, pull scripts, and findings reports — **not** the raw 5.6GB tape (see "Getting full data").

## ⚠️ Execution-realistic warning (read first)
Every strategy tested on this data lost live on paper (ex-top3 0.77–0.92x).
Backtests that fill stops at the crossing tick manufacture expectancy:
tape edge 1.058x at 0s exit latency → 0.955x at +1s. Any result must clear:
**ex-top3 > 1.03x, n ≥ 200, both halves same sign, +1s exit latency, 2x costs.**
Modelled fills are not a live edge. See `reports/all-methods-profitability-audit-2026-12-21.md`.

## Contents
- `AGENTS.md` — **read first**: load order, hard gates, pitfalls for AI agents
- `MANIFEST.json` — datasets, rows/coverage/license, file hashes
- `data/aggregates/` — graduation rates by regime/bundle/creator/symbol/hour,
  creator-fee distribution, migrated-curve features parquet (6,197 mints)
- `data/samples/` — 50k per-mint feature sample parquet + 2k-launch CSV
- `docs/` — data dictionary, master schema, audit, query templates
- `queries/` + `sql/init_views.sql` — DuckDB views + 8 query templates
- `mcp/server.py` — read-only MCP server (200-row cap) over the views
- `scripts/` — pull Astrolabe/Raiden/Anaxer, build feature store
  (6.70M + 3.96M mints), Anaxer daily parquet compaction
- `reports/` — findings: bot buy signals, operator blueprint, dev economics, profitability audit, autopsy

## Key findings
- Graduation base rate ~2.22% (standard SOL-quote); mayhem mode ~53% of flow, 1.21% grad.
- Bot buy signals: dev buy sweet spot 2–10 SOL / 5–20% share (~21% P(outside ≥10 SOL/60s) vs 1% at zero);
  unique traders ≥20 by t=10s → 46.6% precision for inflow; breadth > size, net > gross.
  Momentum bots deliver bulk flow t=11–60s (63%). Terminal cleanliness caps bind humans, not bots.
- Dev economics: median dev net ~0, adjusted mean −0.45 SOL/launch; +25 SOL in 60s = 0.04–0.13% of launches.
  Creator fees median 0.073 SOL/earning mint, ~3.1% earn any.
- Traced operator (Dec 20): 12 copycat launches, +291.81 SOL on 261.79 float, 39–42% dev buy,
  scripted ladder, disposable wallets. Buyers −410 SOL/5min, median 0.36x. Detection:
  dev >35% + fresh wallet + copycat + dev sell <15s = exit-liquidity setup.
- No live-candidate strategy. CORE/G shadow only. Band/grid/copy/sniper/dip/momentum dead.

## Held datasets (not in repo, pull your own)
| Dataset | Coverage | Size | Access |
|---|---|---|---|
| Astrolabe launches/migrations/swaps/fees | Jul–Dec 20, 2026, ~5.19M launches | 2.5GB | free SQL, ~1d lag, `scripts/pull_astrolabe.py` |
| Master tape (Slinky21/loopholetape) | 67M trades Jun 5–Jul 14 + Oct 15; 3.96M launches to Nov 16 | 3.2GB | HuggingFace |
| Slinky21 v2 raw | full corpus | 363GB | HuggingFace, local drive only |
| Raiden tick swaps/holders/bundles/failed/fees | since May 1, 2026 | API | wallet-sign key, 200k trial credits |
| Anaxer live creations/graduations | forward-only stream | WS | free email signup |
| MELT pre-migration features | Dec 2024–Feb 2025, 45.6k mints | 4.85GB | CC BY-NC — **not redistributed here** |

## Getting full data
```bash
git clone https://github.com/the1337agent/pumpfun-data
cd pumpfun-data
python3 scripts/pull_astrolabe.py --help   # free, no key
RAIDEN_KEY=... python3 scripts/pull_raiden.py --help
ANAXER_KEY=... python3 scripts/anaxer_logger.py --help
python3 scripts/analysis_starter.py        # duckdb aggregates on sample
```
Raw files via GitHub raw/LFS are intentionally avoided: GitHub caps files at 100MB
and bulk tape belongs in object storage/HF. Clone gives schemas+scripts to rebuild locally.

## Rules for other AIs
- No secrets in repo; bring your own API keys via env vars.
- Paper analysis only. No live trading without paper expectancy >1.03x realistic n≥200 + owner sign-off.
- Operator reports are analysis/detection, not a replication playbook.
