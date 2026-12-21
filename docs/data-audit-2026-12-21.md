# Pump.fun data audit — 2026-12-21

Verdict: tiered access, not one host. **GitHub index → precomputed aggregates/feature store → DuckDB-over-Parquet (local/HF private) → PC vault raw-only → live APIs forward validation.** 95% of questions answerable from reports + aggregates + per-mint features + 5.6GB core. Other AI should almost never touch 610GB raw.

Total held: **VM 15.7 GiB** (band-scanner data) + **PC vault 568.3 GiB / 610.2 GB** (D:\band-scanner-sniper\data\hf, 3,245 files, 18 datasets; D: 3,396 GiB free). Prior "376GB" was Nov 29; Diogenes+MELT+signatures landed since.

## VM inventory (2026-12-21 ~12:37 UTC)

| Dataset | Size | Rows | Coverage | Freshness |
|---|---|---|---|---|
| Master tape `data/hf/master/` | 3.2 GiB | 66,999,451 trades, 3,962,308 launches | Trades Jun 5–Jul 14 + Oct 15 only; launches Jun 5–Nov 16 | Static Nov 28 |
| Astrolabe `data/astrolabe/` | 2.5 GiB | 6,700,376 launches (0 dup), 165,297 migrations, 4,207,651 fee rows, 4,911,960 curve swaps, 2,607,413 PumpSwap first-60s | Launches Jul 1–Dec 20 all 173d; migrations/fees Jul 4–Dec 20; swaps migrated cohorts Dec 5–9, 16–19 only | Fresh Dec 21 |
| Raw HF (Slinky/pumpdata/loophole) | 7.8 GiB | 33.6M + 42.2M trades, 3.17M launches | Jun–Nov | Nov 28, ~duplicates master |
| Vault copies loopholetape features | 291 MiB | 7,165,853 feature rows | Sep 24–Nov 16 | Dec 11 |
| Acquired 2026-12-10 | 1.1 GiB | pumpdata trade_detail 21.8M (Oct 15), calls/cohorts/samples | Mixed | Dec 11 |
| Paper ledgers | 20 MiB | 6,378 closes + 1,038 quick2x + 8,505 events | Dec 11–21 live | Live |
| Anaxer live WS | ~124 KiB | 149 creations + 2 graduations at snapshot | Dec 21 12:32 UTC forward-only | Live |
| Raiden | 48 KiB | No data file yet; ~3,592/200,000 credits spent | Per-token packs | Extract running |
| Capture sidecar | 48 KiB | 10 enriched migrations | Dec 21 ~12:09 UTC | **Stalled** |
| GMGN lists | 12 MiB | blacklist 25k/38,749 rows, follow 100+100 | Dec 8–10 | Stale 10+d |
| Reports | 271 KiB | 21 md dev/bot/data | Dec 20–21 | Fresh |
| pumpfun-data pack | 1.5 MiB / 25 files | aggregates 656,867 launches Dec 8–20, sample 2k, 13 reports | Dec 8–20 | Dec 21, not git yet |

## PC vault (SSH verified, read-only)

| Dataset | GiB | Files | Notes |
|---|---|---|---|
| Slinky21 v2 | 338.35 (363.3 GB) | 1,457 | 721 parquet, manifest 723/723 complete, 2026-08-10..10-08 tables create/graduate/swap/trade/txmeta/transfer/program |
| Diogenes memecoins | 209.75 (225.2 GB) | 1,190 | 892 csv.gz; pull log ALL DONE 2026-12-11, count/size exact, no hash check |
| Slinky Corpus | 5.63 | 55 | 22 parquet trades |
| MELT | 4.52 (4.85 GB) | 3 | pre_migration_tx.zip, feature.pkl, bundle.zip; CC BY-NC |
| pumpdatafun sample | 3.98 | 39 | Oct 15 single day |
| pumpdatafun signatures | 2.58 | 7 | **Duplicate** of signatures inside sample dir |
| rincel | 1.10 | 9 | degens csv 1.1GB |
| loopholetape | 0.70 | 281 | daily parquet Aug 31–Nov 16 |
| github-zipballs | 0.59 | 8 | code archives Dec 10 |
| Coin-Meme / Obliviongt / sentiment / SolRPDS / Tr4m0ryp / seekal / calls / Belphor | ~0.9 total | — | Obliviongt Sep 2025 first-30s; sentiment 100k jsonl; SolRPDS 2023–Nov 2024 |
| RED-PUMP-2026 | 0 | 0 | Empty, Zenodo 403 |

## Gaps, duplicates, schema, license

- **Gaps:** master trades nothing Jul 15–Oct 14 or post-Oct 15; launches Jul 15–Aug 30 (Astrolabe closes launches/migrations/fees, not tape). Astrolabe swaps migrated-only, missing Dec 10–15/20+, non-migrated, pre-Dec — binding Dec backtest constraint. Sidecar stalled at 10 rows. Anaxer minutes old, Raiden no file yet.
- **Duplicates:** Astrolabe Dec 7 cohort duplicated (~440k curve + ~241k PumpSwap excess rows — dedupe before Dec 5–9 analysis). Raw HF ~8 GiB redundancy behind master (byte-identical tables md5). PC signatures 2.58 GiB duplicate. 11/13 pack reports byte-identical to research_notes.
- **Schema:** Astrolabe clean typed parquet; caveats name/symbol truncated, signing_wallet≠beneficiary, quote variants, no decimals. Master unified, documented cleaning, 2.36M null-price flagged, rug field 100% null, no holder counts. Paper ledgers valid JSONL, early-row schema drift, symbol 95% null. GMGN lists bare addresses, provenance filename-only.
- **License:** Slinky MIT/CC BY conflict → treat CC BY. loophole/pumpdata/feng CC BY 4.0, Smurfetc CC0, muhammetakkurt + MELT CC BY-NC (never public/commercial merge), Ashxr unknown. Astrolabe/Anaxer/Raiden redistribution unverified → aggregates/scripts public, bulk private. pumpdata full files internal-only warning.

## Ranked access patterns for other AI

1. **Aggregates + per-mint feature store** (first-10s/60s point-in-time features + outcomes) — default layer, $0, highest token efficiency.
2. **GitHub index repo** — README/AGENTS.md/manifest/dictionary/reports/pull scripts/queries. 100MiB/file cap, clone ~1.5MB. Current pack missing AGENTS.md, manifest, master/MELT column schemas (biggest gap), query templates, LICENSE; sample CSV→Parquet.
3. **DuckDB over Parquet** local or HF `hf://` pushdown; read-only MCP (`mcp-server-motherduck`, max-rows 200, timeout 30, external access off + views for untrusted agent). Partition date, sort mint/ts, 128–512MB files.
4. **HF private dataset** core+features: free 100GB private fits core; PRO $9/mo 1TB fits vault. Public only own aggregates/reports/sample — rights, not cost, decide.
5. **PC-local agent** direct files SSH/Tailscale — raw derivation/audit only, PC-on availability, not portable.
6. **Reports grep/RAG** — 212KB corpus, grep beats embeddings.
7. **Live streams** Anaxer/Raiden — forward validation/enrichment; Raiden credits scarce (70% shortlist enrichment / 20% forward / 10% reserve), Anaxer logger must never stop.
8. **GitHub LFS bulk — avoid** (~$26/mo storage + ~$33/clone at 376GB, not range-queryable).

## Token/context protocol

Load order (~8–12k tokens before first query): gates/warnings → manifest+dictionary → dead-ends index → grep reports top sections → DESCRIBE/counts via SQL → aggregates → sample → core tape → vault last. Every query ≤100 rows out; intermediates to Parquet, print summaries only; never raw ticks into context.

Samples: scan all launches for aggregates; 10k launches ≈220 graduations at 2.22%; rare +25 SOL dev events need 100k+ or stratified reweighting; tick joins sample mints (20–50k, month×regime×outcome), not rows; strategy claims n≥200 floor, aim ≥500.

Pitfalls (encode in AGENTS.md): tick-fill flaw (+1s/+2s exit latency mandatory, edge 1.058→0.955x), gap-through stops, survivorship (migrated/MELT subsets; base rates from full Astrolabe universe), lookahead (as_of ≤ decision, split by time/group creator), regime mixing (mayhem 53% flow 1.21% grad vs standard 2.22%), top-3 dominance (ex-top3+median+both halves+config count), same-slot ordering, wash flow breadth>size.

## Build sequence

1. GitHub repo push + AGENTS.md/manifest/dictionary expansion/queries/LICENSE.
2. Per-mint feature store Parquet — highest leverage.
3. HF private core+Astrolabe+features partitioned; public aggregates mirror.
4. DuckDB init.sql views + MCP config in repo.
5. PC vault catalog in manifest; sync derived Parquet up, not raw down.
6. Anaxer daily Parquet partitions; Raiden shortlists only.
