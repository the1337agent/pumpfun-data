-- Creator-fee lane economics (labels, not features).
SELECT count(*) n, count(*) FILTER (WHERE creator_fees_sol>0) earning,
       median(creator_fees_sol) FILTER (WHERE creator_fees_sol>0) median_earning_sol,
       quantile_cont(creator_fees_sol,0.99) p99, max(creator_fees_sol) max_sol
FROM mint_features;
