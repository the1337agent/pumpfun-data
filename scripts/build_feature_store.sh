#!/usr/bin/env bash
# Build per-mint feature store parquet from local Astrolabe + master copies.
# Usage: ASTRO_DIR=... MASTER_DIR=... OUT_DIR=... ./build_feature_store.sh
set -euo pipefail
ASTRO_DIR="${ASTRO_DIR:-$HOME/workspace/band-scanner-sniper/data/astrolabe}"
MASTER_DIR="${MASTER_DIR:-$HOME/workspace/band-scanner-sniper/data/hf/master}"
OUT_DIR="${OUT_DIR:-$HOME/workspace/band-scanner-sniper/data/feature-store}"
DUCKDB="${DUCKDB:-duckdb}"
command -v "$DUCKDB" >/dev/null || DUCKDB="$HOME/workspace/bin/duckdb"
mkdir -p "$OUT_DIR"
HERE="$(cd "$(dirname "$0")" && pwd)"
sed -e "s|__ASTRO__|$ASTRO_DIR|g" -e "s|__MASTER__|$MASTER_DIR|g" -e "s|__OUT__|$OUT_DIR|g" \
  "$HERE/build_feature_store.sql" | "$DUCKDB" -batch
ls -lh "$OUT_DIR"
"$DUCKDB" -batch -noheader -list -c "
SELECT 'astrolabe_features', count(*), avg(graduated::int) FROM read_parquet('$OUT_DIR/mint_features_astrolabe.parquet');
SELECT 'master_features', count(*), avg(graduated::int) FROM read_parquet('$OUT_DIR/mint_features_master.parquet');
SELECT 'migrated_curve_features', count(*) FROM read_parquet('$OUT_DIR/migrated_curve_features.parquet');"
