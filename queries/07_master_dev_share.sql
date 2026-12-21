-- Master dev_share buckets vs graduation (Jun-Nov, mixed regimes: check source).
SELECT source,
       CASE WHEN dev_share<0.02 THEN '<2%' WHEN dev_share<0.05 THEN '2-5%'
            WHEN dev_share<0.20 THEN '5-20%' WHEN dev_share<0.35 THEN '20-35%' ELSE '35%+' END bucket,
       count(*) n, avg(graduated::int) grad_rate
FROM master_features WHERE dev_share IS NOT NULL
GROUP BY ALL ORDER BY 1, min(dev_share);
