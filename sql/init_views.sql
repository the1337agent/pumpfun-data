-- DuckDB views over local feature store + repo sample/aggregates.
-- Usage: duckdb -init sql/init_views.sql   (run from repo root)
-- Override paths with env: FEATURE_STORE_DIR, ASTRO_DIR, MASTER_DIR
-- DuckDB getenv() reads env vars; defaults assume repo layout + local build.
CREATE OR REPLACE VIEW mint_features AS
  SELECT * FROM read_parquet(coalesce(nullif(getenv('FEATURE_STORE_DIR'),''),
    '/home/hatch/workspace/band-scanner-sniper/data/feature-store')
    || '/mint_features_astrolabe.parquet');
CREATE OR REPLACE VIEW master_features AS
  SELECT * FROM read_parquet(coalesce(nullif(getenv('FEATURE_STORE_DIR'),''),
    '/home/hatch/workspace/band-scanner-sniper/data/feature-store')
    || '/mint_features_master.parquet');
CREATE OR REPLACE VIEW migrated_curve_features AS
  SELECT * FROM read_parquet(coalesce(nullif(getenv('FEATURE_STORE_DIR'),''),
    '/home/hatch/workspace/band-scanner-sniper/data/feature-store')
    || '/migrated_curve_features.parquet');
-- Repo-local fallbacks (no build needed):
CREATE OR REPLACE VIEW mint_features_sample AS
  SELECT * FROM read_parquet('data/samples/mint_features_sample_50k.parquet');
CREATE OR REPLACE VIEW migrated_curve_features_repo AS
  SELECT * FROM read_parquet('data/aggregates/migrated_curve_features_dec2026.parquet');
-- Raw Astrolabe (if pulled locally):
-- CREATE VIEW astro_launches AS SELECT * FROM read_parquet(getenv('ASTRO_DIR') || '/launches*.parquet');
-- CREATE VIEW astro_migrations AS SELECT * FROM read_parquet(getenv('ASTRO_DIR') || '/migrations*.parquet');
-- Master tape (if pulled locally):
-- CREATE VIEW master_launches AS SELECT * FROM read_parquet(getenv('MASTER_DIR') || '/launches.parquet');
-- CREATE VIEW master_trades AS SELECT * FROM read_parquet(getenv('MASTER_DIR') || '/trades/*.parquet');
