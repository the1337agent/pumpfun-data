-- Strategy evaluation template: fill trades CTE with your fills.
-- REQUIRED reporting: ex-top3, median, both halves, +1s latency, 2x costs.
-- Gate: ex_top3 > 1.03 AND n >= 200 AND halves same sign. Else: no edge.
WITH trades AS (
  SELECT * FROM (VALUES (1.0)) t(multiple)  -- replace with per-trade realistic multiples
), ranked AS (
  SELECT multiple, row_number() OVER (ORDER BY multiple DESC) rn,
         row_number() OVER (ORDER BY multiple) / count(*) OVER () AS half
  FROM trades
)
SELECT count(*) n, avg(multiple) mean_x,
       avg(multiple) FILTER (WHERE rn > 3) ex_top3_x,
       median(multiple) median_x,
       avg(multiple) FILTER (WHERE half <= 0.5) first_half_x,
       avg(multiple) FILTER (WHERE half > 0.5) second_half_x
FROM ranked;
