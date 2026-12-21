-- Per-mint feature store from Astrolabe + master. Run via build_feature_store.sh
-- Env placeholders substituted by sed: __ASTRO__ __MASTER__ __OUT__
-- Point-in-time rule: creator_prior/symbol_prior use only launches strictly
-- before this row (window frame excludes current row; same-timestamp peers
-- ordered by slot/tx_idx). Outcome columns (graduated/fees) are LABELS, never features.

COPY (
  WITH launches AS (
    SELECT * FROM read_parquet('__ASTRO__/launches*.parquet')
  ),
  mig AS (
    SELECT mint, min(block_time::timestamp) AS migration_time
    FROM read_parquet('__ASTRO__/migrations*.parquet') GROUP BY mint
  ),
  fees AS (
    SELECT mint, sum(amount)/1e9 AS creator_fees_sol, count(*) AS fee_events,
           min(block_time) AS first_fee_time, max(block_time) AS last_fee_time
    FROM read_parquet('__ASTRO__/creator_fee_distributions*.parquet') GROUP BY mint
  ),
  enriched AS (
    SELECT
      l.mint, l.block_time AS launch_time, l.slot, l.creator, l.name, l.symbol,
      length(coalesce(l.name,'')) AS name_len, length(coalesce(l.symbol,'')) AS symbol_len,
      l.mayhem_mode, l.is_cashback_enabled,
      (l.quote_coin = '11111111111111111111111111111111') AS is_sol_quote,
      l.quote_coin, l.bundle_size, l.bundled_buys_count,
      l.bundled_buys / 1e15 AS bundled_share_est,  -- base units / (1B supply x 1e6 dp)
      l.dev_balance / 1e9 AS dev_balance_sol,
      extract(hour FROM l.block_time)::int AS hour_utc,
      extract(dow FROM l.block_time)::int AS dow_utc,
      (row_number() OVER (PARTITION BY l.creator ORDER BY l.block_time, l.slot, l.tx_idx) - 1)
        AS creator_prior_launches,
      (row_number() OVER (PARTITION BY upper(coalesce(l.symbol,''))
                          ORDER BY l.block_time, l.slot, l.tx_idx) - 1)
        AS symbol_prior_launches,
      (m.mint IS NOT NULL) AS graduated,
      CASE WHEN m.mint IS NOT NULL
           THEN epoch(m.migration_time) - epoch(l.block_time) END AS seconds_to_migration,
      coalesce(f.creator_fees_sol, 0) AS creator_fees_sol,
      coalesce(f.fee_events, 0) AS fee_events
    FROM launches l
    LEFT JOIN mig m USING (mint)
    LEFT JOIN fees f USING (mint)
  )
  SELECT * FROM enriched ORDER BY launch_time
) TO '__OUT__/mint_features_astrolabe.parquet' (FORMAT PARQUET, COMPRESSION ZSTD);

COPY (
  SELECT l.*, o.peak_mcap_usd, o.peak_liquidity_usd, o.price_change_1h_pct,
         o.price_change_24h_pct, o.still_liquid_at_24h, o.rug_detected AS outcome_rug_detected,
         o.total_volume_24h_usd, o.success_label, o.outcome_label
  FROM read_parquet('__MASTER__/launches.parquet') l
  LEFT JOIN read_parquet('__MASTER__/outcomes.parquet') o USING (mint)
  ORDER BY l.t0
) TO '__OUT__/mint_features_master.parquet' (FORMAT PARQUET, COMPRESSION ZSTD);

-- Migrated-only Dec curve/PumpSwap early-flow features. SURVIVORSHIP: every mint
-- here graduated; never use as universe/base-rate. Dedupes overlapping Dec 7 files
-- on (signature, ix_idx). SOL-quote rows only for SOL amounts.
COPY (
  WITH curve AS (
    SELECT * FROM (
      SELECT *, row_number() OVER (PARTITION BY signature, ix_idx ORDER BY block_time) AS rn
      FROM read_parquet('__ASTRO__/curve_swaps_migrated*.parquet')
      WHERE quote_coin = 'So11111111111111111111111111111111111111112'
    ) WHERE rn = 1
  ),
  launches AS (SELECT mint, block_time AS launch_time, creator
               FROM read_parquet('__ASTRO__/launches*.parquet')),
  c AS (
    SELECT cv.base_coin AS mint,
      count(*) FILTER (WHERE epoch(cv.block_time)-epoch(l.launch_time) <= 10) AS curve_tx_10s,
      count(*) FILTER (WHERE epoch(cv.block_time)-epoch(l.launch_time) <= 60) AS curve_tx_60s,
      count(DISTINCT cv.signing_wallet) FILTER (WHERE epoch(cv.block_time)-epoch(l.launch_time) <= 10) AS curve_uniq_10s,
      count(DISTINCT cv.signing_wallet) FILTER (WHERE epoch(cv.block_time)-epoch(l.launch_time) <= 60) AS curve_uniq_60s,
      sum(cv.quote_coin_amount) FILTER (WHERE cv.direction='buy'  AND epoch(cv.block_time)-epoch(l.launch_time) <= 10)/1e9 AS curve_buy_sol_10s,
      sum(cv.quote_coin_amount) FILTER (WHERE cv.direction='sell' AND epoch(cv.block_time)-epoch(l.launch_time) <= 10)/1e9 AS curve_sell_sol_10s,
      sum(cv.quote_coin_amount) FILTER (WHERE cv.direction='buy'  AND epoch(cv.block_time)-epoch(l.launch_time) <= 60)/1e9 AS curve_buy_sol_60s,
      sum(cv.quote_coin_amount) FILTER (WHERE cv.direction='sell' AND epoch(cv.block_time)-epoch(l.launch_time) <= 60)/1e9 AS curve_sell_sol_60s,
      sum(cv.quote_coin_amount) FILTER (WHERE cv.direction='buy' AND cv.signing_wallet <> l.creator
                                             AND epoch(cv.block_time)-epoch(l.launch_time) <= 60)/1e9 AS curve_outside_buy_sol_60s,
      min(epoch(cv.block_time)-epoch(l.launch_time)) FILTER (WHERE cv.direction='sell' AND cv.signing_wallet = l.creator)
        AS dev_first_sell_sec
    FROM curve cv JOIN launches l ON l.mint = cv.base_coin
    GROUP BY cv.base_coin
  ),
  ps AS (
    SELECT base_token AS mint, count(*) AS pumpswap_tx_first60s,
      count(DISTINCT signing_wallet) AS pumpswap_uniq_first60s,
      sum(quote_token_amount) FILTER (WHERE direction='B')/1e9 AS pumpswap_buy_sol_first60s,
      sum(quote_token_amount) FILTER (WHERE direction='S')/1e9 AS pumpswap_sell_sol_first60s
    FROM (SELECT *, row_number() OVER (PARTITION BY signature, ix_idx ORDER BY block_time) AS rn
          FROM read_parquet('__ASTRO__/pumpswap_first60s*.parquet')
          WHERE quote_token = 'So11111111111111111111111111111111111111112')
    WHERE rn = 1 GROUP BY base_token
  )
  SELECT c.*, ps.pumpswap_tx_first60s, ps.pumpswap_uniq_first60s,
         ps.pumpswap_buy_sol_first60s, ps.pumpswap_sell_sol_first60s,
         true AS migrated_only_survivorship
  FROM c LEFT JOIN ps USING (mint)
) TO '__OUT__/migrated_curve_features.parquet' (FORMAT PARQUET, COMPRESSION ZSTD);
