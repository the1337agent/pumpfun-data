# Feature store (built locally, not committed bulk)
Build: `scripts/build_feature_store.sh` (env ASTRO_DIR/MASTER_DIR/OUT_DIR).
Outputs: mint_features_astrolabe.parquet (6,700,376 mints, ~444MB),
mint_features_master.parquet (3,962,308, ~267MB),
migrated_curve_features.parquet (6,197 migrated-only Dec mints, in repo at
data/aggregates/). Repo sample: data/samples/mint_features_sample_50k.parquet.
Labels (graduated/fees/peak) are outcomes, never features. See AGENTS.md.
