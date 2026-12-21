# Master tape schema (verified 2026-12-21 via DESCRIBE)

Master = unified pump.fun history from 3 HF sources, built 2026-11-28.
67.0M trades, 3.96M launches, 3.2 GiB. Not in repo (bulk); rebuild/pull from
sources (Slinky21/Pumpfun_Memecoin_Corpus, loopholetape/pumpfun-launches,
pumpdatafun/pump-fun-trades-sample). Cleaning: 7.65M System-Program accounting
rows dropped, 1,486 suspect-concentration tokens dropped, 1.14M ratio-
inconsistent SOL rows dropped, 2.36M null-price rows kept flagged.

## trades/ (42 day/part parquet, Jun 5–Jul 14 + Oct 15 2026)
| col | type | notes |
|---|---|---|
| mint | varchar | WSOL mint rows = failed PumpSwap, filter `failed=false` |
| ts / block_time | bigint | unix seconds UTC |
| slot / idx / seq | bigint | exact ordering (Oct 15 only; null Slinky) |
| venue | varchar | curve / pumpswap (Slinky curve-only) |
| failed | boolean | Oct 15 only |
| wallet | varchar | trader (signer; may be fleet/bot) |
| side | varchar | buy / sell |
| sol_lamports | bigint | ÷1e9 = SOL |
| token_amount | bigint | base units, 6dp assumed (Slinky converted ×1e6) |
| r1 / r2 / r3 | double | virtual reserves; pre/post semantics unverified — prefer market_cap_sol |
| price_sol / market_cap_sol | double | null on flagged rows |
| curve_pct_depleted | double | |
| seconds_since_launch | double | |
| sol_amount_suspect | boolean | |
| sol_price_missing | boolean | 2,358,113 rows — exclude from SOL math |
| source / source_day | varchar | slinky21 / pumpdata-sample |

Gaps: no trades Jul 3, Jul 12 (collector outage), nothing Jul 15–Oct 14 or
post-Oct 15. No per-trade holder balances in any source.

## launches.parquet (3,962,308 rows, Jun 5–Nov 16 2026)
mint, creator (varchar); t0 (bigint unix); name, symbol; is_mayhem_mode (bool);
dev_buy_sol, dev_share, initial_top10_pct, initial_holder_count, initial_gini
(double, launch-time; dev_share present 3.83M/3.96M); graduated (bool, 1.67%);
seconds_to_graduation, peak_market_cap_sol (present 0.78M); trade_count;
rugged (bool, broad loopholetape flag); rug_detected_postgrad (bool, 100% null);
f10_dev_share, f10_insider_share, f10_bundle_wallets, f10_n_buys, f10_age,
f60_rs, f60_insider_share (double, loopholetape early-life features, ~2.62M rows);
decoder_complete (bigint; 0 = legacy Aug 31–Sep 26, ~48% buys missing);
source (loopholetape 2.31M / legacy 0.86M / slinky21 0.80M / pumpdata 119),
source_day. Deduped by mint (46,421 dup mints dropped).

## outcomes.parquet (5,669 Slinky post-graduation)
mint, computed_at, peak_price_usd, peak_price_at, peak_mcap_usd,
peak_liquidity_usd, price_at_grad/1m/5m/10m/20s/30s/30m_usd,
price_change_1h/6h/24h/36h_pct, still_liquid_at_24h/48h, rug_detected, rug_at,
total_volume_24h/48h_usd, success_label, success_window_mins,
target_label_legacy, volume_to_liquidity_ratio, outcome_label.
Selected subset (graduated only) — never base rates from here.

## migrations.parquet (5,701) / postgrad_snapshots.parquet (1,392,133)
migrations: mint, migrated_at (timestamptz), seconds_to_graduation,
pool_address (~25% synthetic sentinels). Snapshots: DEX pair snapshots
post-graduation (see source docs; heartbeat dupes in raw snapshots excluded
from master build).

## events.parquet (75,466) / pumpdata_graduations.parquet (302)
Oct 15 pumpdata events (launches/migrations/pool) and graduations.

## Astrolabe tables (for reference; full dictionary in data-dictionary.md)
- launches (6,700,376, Jul 1–Dec 20): block_time, slot, tx_idx, mint, creator,
  name, symbol, url, bundle_size, bundled_buys (base units; /1e15 = supply
  share), bundled_buys_count, dev_balance (lamports), curve_address,
  creation_ix_index, mayhem_mode, is_cashback_enabled, token_program,
  quote_coin (111…111 = SOL), signature, fee_payer, parent_program.
- migrations (165,297): block_time (varchar in some files — cast), slot, tx_idx,
  user, mint, mint_amount, sol_amount, pool_migration_fee, bonding_curve, pool,
  signature, parent_program.
- curve_swaps_migrated (4,911,960, migrated cohorts Dec 5–9/16–19, Dec 7
  overlap dupes): migration_time, block_time, slot, tx_idx, ix_idx,
  signing_wallet, fee_payer, direction (buy/sell), base_coin (mint), quote_coin,
  instruction_type, base/quote_coin_amount, virtual_token/sol_balance_after,
  failed, terminal, parent_program, signature.
- pumpswap_first60s (2,607,413): as curve but direction B/S, base_token,
  quote_token (filter WSOL for SOL math), pool reserves before/after, coin_creator.
- creator_fee_distributions (4,207,651): block_time, slot, tx_idx, ix_idx, mint,
  receiver, amount (lamports), fee_distribution_method, parent_program, signature.
