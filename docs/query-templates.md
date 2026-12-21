# Query templates
Run: `duckdb -init sql/init_views.sql -c ".read queries/01_base_rates.sql"`
01 base rates by regime · 02 creator history (left-censor warning) ·
03 bundle/dev-balance · 04 symbol saturation · 05 creator fees ·
06 migrated early flow (survivorship) · 07 master dev_share ·
08 execution-gate evaluation (ex-top3/median/halves; +1s, 2x costs required).
