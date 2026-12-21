# Data dictionary

## Astrolabe launches (parquet, per date-range file)
block_time timestamp, slot bigint, tx_idx bigint, mint varchar, creator varchar,
name varchar, symbol varchar, url varchar, bundle_size bigint, bundled_buys bigint,
bundled_buys_count bigint, dev_balance bigint (lamports), curve_address varchar,
creation_ix_index bigint, mayhem_mode bigint (0/1), is_cashback_enabled bigint,
token_program varchar, quote_coin varchar (111...111 = SOL), signature varchar,
fee_payer varchar, parent_program varchar.

## Astrolabe other tables
- migrations: mint, migration time/slot, pool address (graduation ~85 SOL net buying, ~411 SOL mcap)
- curve_swaps_migrated: swaps on bonding curve for migrated tokens (Dec slices)
- pumpswap_first60: PumpSwap swaps first 60s post-migration
- creator_fee_distributions: mint, creator, fee SOL, time (Jul 4–Dec 20, 2026)

## Master tape (HF, not in repo)
Full column schema: `docs/master-schema.md`. 67M trades Jun 5–Jul 14 + Oct 15, 2026; 3.96M launches to Nov 16.
2.36M null-price rows flagged sol_price_missing=true — filter for SOL math only.

## Feature store (scripts/build_feature_store.sh)
mint_features_astrolabe: 6,700,376 mints — launch_time, creator/symbol prior
launches (point-in-time, left-censored early), bundle_size, bundled_share_est,
dev_balance_sol, mayhem_mode, is_sol_quote, hour/dow; LABELS graduated,
seconds_to_migration, creator_fees_sol. mint_features_master: 3,962,308 master
launches + outcomes. migrated_curve_features: 6,197 Dec migrated mints,
first-10s/60s curve + PumpSwap-first-60s flow (survivorship).

## Raiden API (env RAIDEN_KEY)
Tick swaps (price, SOL/token amounts, fee components, tip, priority, slot),
holders/concentration, launch bundles, insider funding clusters, failed txs,
wallet PnL/positions/funding chains, 1s candles. 20 req/s, credits per endpoint.

## Anaxer (env ANAXER_KEY)
Live WS creations + graduations, forward-only, REST history 7 days.

## Paper ledgers (aggregated in reports only)
Variant closes with realistic multiples/costs/latency. Kill lines, fair trial
Dec 19, 2026–Jan 2, 2027. Raw ledgers stay private.
