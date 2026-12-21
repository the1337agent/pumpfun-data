-- Bundle size + dev balance vs graduation (standard SOL only).
SELECT bundle_size, count(*) n, avg(graduated::int) grad_rate,
       avg(bundled_share_est) avg_bundled_share, median(dev_balance_sol) median_dev_bal
FROM mint_features WHERE is_sol_quote AND mayhem_mode=0
GROUP BY ALL ORDER BY 1;
