-- Graduation base rates by regime. Stratify ALWAYS: mayhem x SOL-quote.
SELECT mayhem_mode, is_sol_quote, count(*) n, avg(graduated::int) grad_rate
FROM mint_features GROUP BY ALL ORDER BY 1,2;
