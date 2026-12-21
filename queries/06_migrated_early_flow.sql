-- Early-flow on migrated cohort ONLY (survivorship: all graduated).
-- Use for conditional-on-graduation questions, never base rates.
SELECT count(*) n,
       median(curve_uniq_10s) uniq10, median(curve_uniq_60s) uniq60,
       median(curve_buy_sol_60s - curve_sell_sol_60s) net60,
       median(dev_first_sell_sec) dev_first_sell_sec,
       median(pumpswap_buy_sol_first60s) ps_buy60
FROM migrated_curve_features;
