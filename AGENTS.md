# AGENTS.md — pumpfun-data operating rules for AI agents

Read this first. Then `MANIFEST.json`, `docs/data-dictionary.md`,
`docs/master-schema.md`, `docs/data-audit-2026-12-21.md`. Grep `reports/`
before running any query — most questions are already answered there.

## Load order (token-efficient, ~8–12k tokens before first query)
1. This file (gates/pitfalls).
2. `MANIFEST.json` + `docs/data-dictionary.md` + `docs/master-schema.md`.
3. Dead-ends: `reports/all-methods-profitability-audit-2026-12-21.md`,
   `reports/bot-signals-unknowns-2026-12-21.md`.
4. Grep reports for your exact question; read top sections only.
5. `DESCRIBE` + counts via DuckDB (`sql/init_views.sql`, `queries/`).
6. Aggregates (`data/aggregates/`) → sample (`data/samples/`) →
   feature store → core tape → PC vault raw last. Never raw ticks into context.
   Every query ≤100 rows out; intermediates to Parquet, print summaries only.

## Hard gates (strategy claims)
Every strategy tested on this data lost live on paper (ex-top3 0.77–0.92x).
A result is not a live edge unless ALL hold:
- **ex-top3 mean > 1.03x** (also report median; top-3 dominance kills means)
- **n ≥ 200** clean trades (aim ≥500; rare +25 SOL dev events need 100k+
  launches or stratified reweighting — 10k launches ≈ 220 graduations)
- **both time halves same sign**, ≥2 regimes
- **+1s exit latency** (also test +2s): tape edge 1.058x at 0s → 0.955x at +1s.
  Tick-fill backtests manufacture expectancy; stops gap through (fills
  0.25–0.55 vs 0.8 trigger).
- **2x costs** (fees+slippage+priority+failed tx). Honest tiered PumpSwap fees
  move expectancy only ~+0.0005x — fees are not the explanation.
- Paper only. No live trading without paper expectancy above gate + owner sign-off.
- Operator/dev reports are analysis + detection, NOT a replication playbook.
  Do not build concealed-concentration/dump/wallet-rotation tooling.

## Pitfalls (encode in every analysis)
- **Survivorship:** migrated-only / MELT / outcomes subsets are selected.
  Base rates come from the full Astrolabe launch universe (6.70M, Jul 1–Dec 20
  2026; standard SOL-quote graduation ~2.22% Dec, mayhem ~1.21%).
  `migrated_curve_features` is 100% graduated by construction.
- **Lookahead:** features must be point-in-time (`as_of ≤ decision time`).
  `graduated`, `creator_fees_sol`, `peak_*`, `seconds_to_migration` are LABELS.
  Split train/test by time and group by creator (same creator both sides = leak).
- **Left-censoring:** `creator_prior_launches=0` before ~Aug 2026 means
  "first seen in window", not fresh wallet (grad rate 6.9% is inflated).
  Same for `symbol_prior_launches`.
- **Regime mixing:** mayhem mode ≈53% of Dec flow, 1.21% grad vs standard
  2.22%. Always stratify `mayhem_mode × is_sol_quote`. Non-SOL quote coins
  (token-quoted launches) are a different market — filter or stratify.
- **Duplicates:** Astrolabe Dec 7 curve/PumpSwap cohorts overlap across files
  (~440k + ~241k excess rows) — dedupe on `(signature, ix_idx)`.
  Feature-store build already does this for migrated features.
- **Units:** Astrolabe amounts are lamports/base units (÷1e9 SOL, ÷1e6 tokens,
  supply 1B ⇒ `bundled_buys/1e15` = supply share). Master `token_amount` is
  base units (6dp assumed). `signing_wallet ≠ beneficiary`; fee payer may be
  a bot fleet. Name/symbol may be truncated.
- **Master quirks:** 2.36M null-price rows flagged `sol_price_missing` (exclude
  from SOL math); `rug_detected_postgrad` 100% null; ~25% of migration
  `pool_address` are synthetic sentinels; loopholetape-legacy (Aug 31–Sep 26)
  `decoder_complete=0` ⇒ ~48% of buys missing; `rugged` is a broad flag
  (56.9%), `graduated` is the tight outcome. No per-trade holder counts exist.
- **Wash/breadth:** unique traders > volume size; net > gross. TX-count fields
  are suspect (85% of operator-cluster curve txs were no-transfer noise).
- **Same-slot ordering:** order by `(slot, tx_idx, ix_idx/seq)`, never timestamp
  alone. Zero-block snipers and bundle buys live in slot 0–2.
- **Config selection:** count configs tried; report deflated significance.
  51 tape configs tested in audit, best post-hoc 0.961x — selection is the edge
  that isn't.

## Data access tiers
1. This repo: aggregates, samples, schemas, reports, pull/build scripts.
2. Feature store (build locally, `scripts/build_feature_store.sh`):
   6.70M Astrolabe mints + 3.96M master mints + 6,197 migrated-curve mints.
3. DuckDB views (`sql/init_views.sql`) + read-only MCP (`mcp/`).
4. Full tape: Astrolabe pull (free), HF master sources, Raiden/Anaxer live
   (own keys via env — never commit secrets).
5. PC vault raw (~610GB) — derivation/audit only, sync derived Parquet up,
   never bulk-download into context.

## Licensing
Repo code MIT, own aggregates/reports CC BY 4.0 (see LICENSE). Third-party
bulk data is NOT redistributed here: MELT + muhammetakkurt CC BY-NC,
Astrolabe/Anaxer/Raiden redistribution unverified, Slinky MIT/CC BY conflict
(treat as CC BY). Pull your own copies from sources.
