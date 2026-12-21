-- Creator-history effect (point-in-time prior launches).
-- WARNING left-censoring: prior=0 early window = first-seen, not fresh.
-- Restrict to launch_time >= 2026-09-01 for cleaner read.
SELECT CASE WHEN creator_prior_launches=0 THEN '0' WHEN creator_prior_launches<=4 THEN '1-4'
            WHEN creator_prior_launches<=20 THEN '5-20' ELSE '21+' END bucket,
       count(*) n, avg(graduated::int) grad_rate
FROM mint_features
WHERE is_sol_quote AND mayhem_mode=0 AND launch_time >= TIMESTAMP '2026-09-01'
GROUP BY ALL ORDER BY min(creator_prior_launches);
