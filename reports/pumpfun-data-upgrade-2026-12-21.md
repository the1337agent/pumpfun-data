# Pump.fun data upgrade — 2026-12-21 ($0 spent)

## Verdict
More data: Astrolabe refreshed to Dec 20, MELT was already complete.
Better data: the gaps are live-capture fields (slot/block-time/holders/bundle/fees
0% persisted) and two gated sets (loopholetape HF click, Raiden wallet sign).
Nothing new replaces Astrolabe for bulk SQL; Flipside is dead.

## 1. Astrolabe refresh — DONE, verified
Latest in source: migrations 2026-12-20, swaps 2026-12-19 (1-day lag).
New files in `~/workspace/band-scanner-sniper/data/astrolabe/`:
| File | Rows |
|---|---|
| launches_2026-12-19_2026-12-20.parquet | 97,531 (48,538 + 48,993/day) |
| migrations_2026-12-19_2026-12-20.parquet | 1,805 |
| curve_swaps_migrated_2026-12-19_2026-12-19.parquet | 513,550 |
| pumpswap_first60s_2026-12-19_2026-12-19.parquet | 312,693 |
| creator_fee_distributions_2026-12-10_2026-12-20.parquet | 810,874 (source count 810,882; 8-row keyset diff, noted) |
Coverage now continuous: launches/migrations → Dec 20, creator fees → Dec 20,
migrated-token curve+PumpSwap slices → Dec 19 migration day.
Refresh cadence: daily after 11:00 UTC, same pull_astrolabe.py commands.

## 2. Missing sets retry
- **MELT: already complete** (Dec 10, Drive quota cleared). 3 files, 4.85GB on
  D:\band-scanner-sniper\data\hf\MELT\ (pre_migration_tx 4.02GB, bundle 0.31GB,
  feature.pkl 0.52GB). 41,470 migrated launches 2024-12-01–2025-03-01, CC BY-NC.
  Memory listing it missing is stale. No gate.
- **RED-PUMP Zenodo: still 403** both VM and PC IPs ("unusual traffic" block,
  record 20633603). Wanted launches file 47.9MB, 860,213 launches
  2026-05-08–2026-06-10; outcome labels withdrawn, don't use. Tyler gate
  optional: manual download/unblock click in his browser, or wait.
- **loopholetape HF: now gated-auto** (was open). Unauth resolve 401.
  Repo 159 files ~0.93GB, launches_v2 daily to 2026-12-13; local copy ends
  Nov 16. Tyler gate: one click "Open the files" at
  huggingface.co/datasets/loopholetape/pumpfun-launches + HF token via secure
  flow. $0, no card/ID, email not shared.
- **Kaggle frozen tape: competition ended Nov 30**, unauth API 401, joining
  may be closed. Tyler gate: Kaggle Google sign-in + join if open; else
  Astrolabe is the $0 substitute (same indexer).

## 3. Live capture audit (paper only, trial untouched, no restart)
Trial window Dec 19–21: ladder 1,299 rows, quick2x 470, events 1,421.
Core ledger fields 100%. Persisted ideal fields: slot 0%, block time 0%
(receive-ts only, feed latency unknowable), holder snapshot 0%, dev holding
0%, pool reserves 0% (fetched every poll, discarded), real priority/Jito 0%,
real failed txs 0% (modeled only), bundle 0% (quick2x null 470/470),
ladder wallet 0%, signature events 100% joinable / quick2x 0%.
No tick series → no exit replay. 771/1,398 event mints have no closed row
(no-entry decisions invisible). G screen_snapshot 0/155 (bug, never assigned).
Sidecar implemented, not launched: `capture_sidecar.py` in paper-trading dir,
reads events.jsonl, enriches signature→slot/block_time/latency/fee/Jito/
balances via public RPC. Sample 4/5 enriched; public RPC 429 even at 1 req/s
(shared egress). Daemon decision for parent: supervised run needs RPC source
that won't compete with engine quota; historical enrichment from stored
signatures stays possible except holder snapshots (current-only, lost if
not captured live). Restart-required patch list in /tmp/live-capture-audit.md,
post-Jan 2 only.

## 4. New free sources (tested 2026-12-21, 0 sample rows — all key-gated)
Ranked obtainability-adjusted edge vs Astrolabe:
1. **Raiden trial** — best fields (bundle flag, failed swaps, fees/tips/
   priority, holders/concentration, funding clusters), 200k one-time credits
   ≈ 18.2M swap rows. Gate: Tyler signs once with any Solana wallet (no
   email/card). Verify retention (May 1 claim vs 6-month) with first cheap
   call; plan extract before burning credits.
2. **Anaxer** — cleanest $0 recurring: email signup, unmetered live
   creations+graduations WS (sub-350ms claim) vs Astrolabe 1-day lag.
   REST history only 7 days. Start logging now or lose it; needs browser
   signup the1337agent@gmail.com (parent route).
3. **Solana Tracker** — good fields, free 2,500 req/mo, but €1 verification
   or linked X/GitHub gate; GitHub link only $0 path.
4. **Allium** — deepest history (genesis, pumpfun+pumpswap, wash-flagged),
   free 100 SQL units, work-email access request gate. Spot-check value only.
5. **Flipside — DEAD.** Sold to SonarX May 2026, Flipspace shut Jun 17.
   Do not pursue.

## Ranked by edge value / cost
1. Daily Astrolabe refresh (done today) — $0, bulk truth, 1-day lag. Automate.
2. Anaxer stream logging — $0, only live-lag fix, forward-only, start ASAP.
3. Raiden trial extract — $0, one wallet sign, best microstructure fields.
4. loopholetape HF click — $0, fills Nov 17–Dec 13 launches_v2/features.
5. Capture sidecar supervised + post-trial engine patch — $0, fixes 0% fields.
6. MELT analysis (already on disk) — bundle/pre-migration features, NC license.
7. Solana Tracker GitHub-link / Allium work-email — marginal, gated.
8. RED-PUMP manual / Kaggle join — low, Astrolabe substitutes.

## Execution 2026-12-21 (follow-up)

### 1. Anaxer — BLOCKED on browser signup, logger ready
No existing key in workspace. Health endpoint OK. Logger built+verified
(NO_KEY exit): `~/workspace/band-scanner-sniper/data/anaxer/anaxer_logger.py`
— WS creations+graduations (pump_fun), daily jsonl, reconnect/resubscribe,
key from `.anaxer.env` 0600 beside script. Generic subagent cannot operate
live browser: parent must do console.anaxer.com signup the1337agent@gmail.com
free plan no card, save key to that .anaxer.env, then run:
`~/workspace/.venv-pyarrow/bin/python anaxer_logger.py --once-secs 60` verify,
then daemonize (nohup, pid/log beside script). Forward-only — every day
without key is lost live data (REST backfill only 7 days).

### 2. Capture sidecar — LIVE
Helius (engine fallback-only; Shyft is engine primary), 2.5s interval,
--holders on. Test 5/5 enriched slot/block_time/fee/CU/balances/holders.
Daemon pid 13955 at launch, poll 30s, `--skip-existing-on-start` added
(tail mode would backfill 8,494 stale events). Live-verified new migration
enriched <30s, holder snapshot age 24.5s. Engines/trial untouched, not in
supervisor (fair-trial design). Restart:
`cd ~/workspace/goals/strategy-finding-lab/hidden_files/paper-trading && ./capture_sidecar_launch.sh`
Stop: `kill "$(cat capture_sidecar.pid)"`. Unsupervised: death = capture
gap, restart promptly (skip-existing drops downtime events).
Note receive_latency_s slightly negative (block_time ahead of receive ts).

### 3. Astrolabe daily refresh — SCHEDULED
Cron `astrolabe-daily-refresh` daily 11:30 UTC, owner strategy-finding-lab,
silent success, failure-only message. Wrapper
`~/workspace/band-scanner-sniper/data/astrolabe/refresh_daily.sh` pulls
yesterday UTC launches/migrations/curve/pumpswap. Creator fees not in
pull_astrolabe.py — known gap. Next run 2026-12-22 11:30 UTC.

### 4. MELT — schema verified via SSH (read-only, pickles not unpickled)
D:\band-scanner-sniper\data\hf\MELT\ 3 files. Coverage corrected:
2024-12-09→2025-02-28, 45,609 pre-migration mints (13.15GB uncompressed),
41,703 feature mints. pre_migration_tx: per-mint JSONL, 11 fields incl.
multi-wallet trader_map (bundle composition, 2.3% rows >1 wallet), slot/
block_index, fee. feature.pkl: 126 keys, holder Gini/topN, sniper/dev hold,
cluster %, PnL means, price series; NO labels. bundle.zip: bundle→sigs
(~361k→1.09M), first-sig signer graph 1.72M lines, 100 exchange addrs.
Adds vs Astrolabe: complete pre-migration tape, holder/sniper/cluster
features, bundle/funding identity layer. Lacks: non-migrated negatives
(survivorship), post-migration tape, labels, creator/socials. CC BY-NC
unverified on disk; pickle needs sandboxed numpy unpickle, streaming
parquet conversion before analysis. Join mint/signature/wallet; eras
disjoint locally, Astrolabe creation table claims 2024-01-17 history.

### 5. Tyler gate pack (batched, exact)
1. **Raiden wallet sign** (highest value): https://terminal.raiden.wtf/account
   → connect any Solana wallet → sign message (free, no tx) → create API key
   (shown once, 200k trial credits). Hand key via secure flow; Pepper plans
   extract before burning credits. No email/card.
2. **Anaxer signup** (parent browser route, not Tyler): console.anaxer.com
   free plan the1337agent@gmail.com → API key → .anaxer.env → logger live.
3. **HF loopholetape click**: https://huggingface.co/datasets/loopholetape/pumpfun-launches
   signed in → "Open the files"/agree gated-auto → HF read token via secure
   flow. Fills Nov 17–Dec 13 launches_v2. $0, email not shared.
4. **RED-PUMP manual download** (optional, low): Zenodo concept DOI
   10.5281/zenodo.20633486, launches file red_pump_2026_v1_launches.jsonl.gz
   47.9MB; automated IPs 403. Outcome labels withdrawn — launches only.
