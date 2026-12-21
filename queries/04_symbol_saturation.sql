-- Meta-riding / symbol saturation (inverted-U expected).
SELECT CASE WHEN symbol_prior_launches=0 THEN '0' WHEN symbol_prior_launches<=9 THEN '1-9'
            WHEN symbol_prior_launches<=50 THEN '10-50' ELSE '51+' END bucket,
       count(*) n, avg(graduated::int) grad_rate
FROM mint_features WHERE is_sol_quote AND mayhem_mode=0
GROUP BY ALL ORDER BY min(symbol_prior_launches);
