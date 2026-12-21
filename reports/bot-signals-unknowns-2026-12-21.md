# Pump.fun bot-buy signals — unknown-unknowns sweep (2026-12-21)

Analysis/paper only, held data/reports only. No manipulation playbook: operator
patterns below are detection/avoidance evidence, not reproduction instructions.

## Verdict first

**What makes bots buy is largely known; what makes a follower profit is not in
that list — it is mostly its inverse.** Bots chase manufactured velocity: a
large dev/bundle buy (39–42% of supply in the Dec 20 cluster) on a live-meta
ticker, producing instant mcap/volume that momentum scanners (55–65% of buy
SOL) and snipers (15–25%) pile into within 11–60s at 0.20 SOL median size,
95% flipping within 5 min (median hold 15s), aggregate −410 SOL/5 min,
median return 0.36x, 9.3% profitable (dev-cluster-buyers-2026-12-20).
Every signal that predicts graduation/migration is priced into the follower's
entry: New Pairs, Almost Bonded/quick-2x, sniper/bundle-following, momentum,
metadata, copy-trading all lose live/paper (ex-top3 0.65–0.94x;
audit-memecoin-other + audit-ladder-quick2x, Dec 21). The genuine unknowns
are mostly **unmeasurable in held data** (wallet-age/funding graph at scale,
image/social content, failed-tx layer, MEV/sandwich incidence, SOL-price
regime series) — not untested transformations of held fields. Fresh queries
below add two real, previously unquantified effects — **competing-launch
density dilution** and a **symbol-saturation inverted-U** — both are
graduation-rate effects, neither is a buyer-profit edge, and both are
confounded by spam composition in ways stated explicitly.

## Fresh queries: Astrolabe launches Dec 10–18, 2026

Method: duckdb (threads=1, memory_limit 2GB) on
`launches_2026-12-10_2026-12-18.parquet` (470,901 launches, 77,396 creators,
92,223 symbols) joined to `migrations_2026-12-10_2026-12-18.parquet`.
Outcome = graduation within 24h; cohort restricted to launches ≤Dec 17
(n=404,871) so the 24h window is fully observed. Base: **1.566% graduate
≤24h** (6,340), 1.375% ≤1h; median time-to-graduation 201s, p90 4,072s.
All-launch universe includes mayhem (53% of flow, 1.21% grad) and non-SOL
quotes (0.2–0.9%); standard universe (non-mayhem, SOL-quote) is 2.16% ≤24h
(n=145,257 ≤Dec 17). Symbol prior counts use Nov 17–Dec 9 lookback files
where stated. Graduation ≠ buyer profit throughout.

### 1. Competing launch density — strong dilution, partly spam composition

Contemporaneous launches/minute (all launches):

| per-min | n | grad ≤24h |
|---|---:|---:|
| <20 (avg 16.4) | 22,871 | **2.138%** |
| 20–29 | 88,200 | 1.892% |
| 30–39 | 106,510 | 1.673% |
| 40–49 | 84,014 | 1.530% |
| 50–64 | 56,145 | 1.377% |
| 65+ (avg 124) | 47,131 | **0.726%** |

Monotone, ~2.9x from quietest to burst minutes. Ex-ante version (launches in
prior 10 min, knowable at launch): <200 → 1.850% (n=19,185); 200–299 →
1.780%; 300–399 → 1.720%; 400–499 → 1.454%; 500+ → **1.131%** (n=77,094).
Per-hour: peak at 1,200–1,799/hr (1.824%), <1,200/hr slightly lower (1.667%,
dead-hours effect), 3,000+/hr 1.107%. Standard-universe-only density shows
the same shape steeper: <5 std/min 3.161% → 25+/min 0.928%.

Confound, measured: burst density is not just "more competition for the same
coins." Dec 15 had 67,540 launches (vs 43,938–52,662 other days ≤Dec 17),
28,746 distinct symbols (vs 10,229–15,050), grad 1.266% — a novel-symbol spam
burst (top minute: 318 launches, Dec 15 03:26 UTC; 8 of top 10 minutes are
Dec 15). Dec 18 similarly 66,030 launches, 1.308% ≤24h (censored). Within
symbol-saturation strata the density effect shrinks but survives: at
saturation 0, prior-10 density <300 → 1.713% vs 500+ → 0.584%; at saturation
1–9, 2.134% vs 1.843%; at 25+, 1.500% vs 1.159%. So: real attention
dilution plus a large composition term. **Negative for trading use:** density
is a market-state variable, not a per-coin selector; low-density windows are
also low-flow windows (dead hours), and no held test shows follower returns
improve in them. The one adjacent measured result: CORE-like tape, hour
0–8 UTC ex-top3 0.919 vs 14–24 UTC 0.866 (post-hoc, still <1.0).

### 2. Symbol reuse age / saturation — inverted-U (all) vs monotone (standard)

Prior same-symbol launches within window (all launches): first use 1.190%
(n=81,610) → 1 prior 1.597% → 2–4: 1.960% → 5–9: 2.112% → **10–19: 2.123%
peak** → 20–49: 1.966% → 50+: **1.338%** (n=158,364, 39% of cohort).
Same-symbol launches in prior 24h: 0 → 1.279%; 1 → 1.776%; 2–3 → 2.118%;
4–9 → 2.145%; 10–24 → 2.095%; 25+ → 1.303% (n=161,754). Time since previous
same-symbol launch: <5m 1.478% (n=189,976 — clone-spam cadence), 5–60m
1.673%, 1–6h 2.320%, **6–24h 2.489% peak**, 24h+ 1.783%, none-in-window
1.190%.

Universe matters: in the standard universe the curve does **not** turn down —
0 prior 1.092%, 1–5: 2.470%, 6–20: 2.788%, 21–50: 2.626%, 51+: 2.971%
(matches memecoin-dev-patterns: novel 1.08% → 51+ 2.92%). The all-launch
downturn at 50+/25+-per-day is mayhem/clone-spam composition, not meta
exhaustion per se. Against Nov 17–Dec 9 lookback (first-in-window only):
never-seen symbol 0.980% (n=60,990) vs 20–49 priors 2.436%, 50+ 2.434%;
first-seen age 3–7d 2.145%, 14d+ 1.837%, <1d 2.362% (n=127, noise).
**Read:** meta heat is real and large (~2.5x novel→established), saturation
penalty is a spam-universe artifact; but prior held tests already showed
meta heat predicts migration, not buyer profit (symbol seen >20x net20 0.938
vs first use 0.950; prior-hour symbol launches 3.61/4.46% migration, still
losing entries). Fresh numbers refine the graduation curve; they do not
reopen an entry lane.

### 3. Hour / day — spam-hour dilution, no day claim

All launches, grad ≤24h by UTC hour: best 00–09 UTC cluster 1.62–1.88%
(00: 1.882%, 06: 1.878%, 08: 1.877%; = 16:00–01:00 PT), worst **16 UTC
(08:00 PT) 0.997%** on the highest count (25,965 in cohort), 18 UTC 1.303%,
02 UTC 1.392%. Standard universe same shape: 03 UTC 2.869% top, 16 UTC
1.224% bottom (n=13,317 std launches that hour vs ~3,500–6,100 overnight).
This is the density effect wearing a clock: 16 UTC is peak spam issuance,
not peak buyer absence. Day-of-week: 8 usable days, one observation per
weekday except Thursday (Dec 10: 1.616%, Dec 17: 1.669%); Sat Dec 12 highest
1.742%, Tue Dec 15 lowest 1.266% but that is the spam-burst day, not a
Tuesday effect. **Negative result: no day-of-week claim is supportable from
9 days; hour effect is real but is density/composition, and the post-hoc
CORE hour gate (0–8 UTC) still failed the Dec 21 gate (0.919–0.961 combo).**

### 4. Name / ticker length and metadata proxies — U-shape, meta proxy

Name length (all): ≤3 chars **2.165%** (n=14,966), 4–6: 1.670%, 7–10:
1.353% (trough, n=153,038), 11–15: 1.620%, 16–25: 1.725%, 26+: 2.079%
(n=433). Standard: ≤3: 3.251%, 7–10 trough 1.773%, 11–15: 2.508%.
Symbol length: 1 char 1.120%, **3 chars 1.933%**, 6 chars trough 1.203%,
10–12 chars 2.043–2.426%, 13 chars 0.744% (n=1,075). Name==symbol
(case-insensitive): 1.993% vs 1.427% (24.5% of launches). All-lowercase
symbol: 1.327% vs all-upper 1.545%, mixed 1.848% (standard: lower 1.568%
vs upper 2.142%, mixed 2.446% — replicates prior ×0.71–0.75 avoid signal).
Metadata URL: 2.87% have none; ipfs-hosted 1.586%, j7m-hosted 1.198%,
other-host 1.787% — host is a launch-tool proxy, not content quality.
**Negative:** length/case/host are meta-and-tool proxies with ±25–50%
graduation lifts on a ~1.6% base; prior metadata entry tests are dead
(caps/emoji/length/keywords ≈×1.0 migration in Jun–Jul master; the Dec
length signal likely rides which metas were live). Image content, social
links/followers, description text: **not in held launch data** (`url` is a
metadata URI; contents not held) — true unknown, untestable held-only.

### 5. Bundle / dev-capital / creator-repeat (fresh, confirms prior)

Bundle size: 1 → 1.321% (n=361,294), 2 → 4.681%, 3–4 → 2.737%, 5–9 →
4.766%. Bundled supply share: 0% → 0.183%, <1% → 1.125%, 1–5% → 0.690%,
5–10% → 0.794%, 10–20% → 1.422%, 20–35% → 2.746%, **35%+ → 15.71%**
(n=13,125) — mechanical: a ≥35% initial buy is most of the way up the
curve; it predicts graduation and simultaneously marks the exit-liquidity
setup (bundle-following EV 0.36–0.79x; true bundle-stack subset live
0.540x). Dev balance at launch: <0.1 SOL 0.815% → 20–100 SOL 3.490%,
100+ 3.207%. Creator repeat in-window: 1st launch 3.863% → 21st+ 0.979%
(n=245,851); vs lookback, novel creator 4.152% (n=51,418) vs 21+ priors
1.208%. Mayhem 1.187% vs non-mayhem 2.006% (all quotes). Cashback flag:
no enabled rows in cohort (all 0) — untestable. **All of these predict
graduation; every follower-entry version tested loses.** The one surviving
use is avoidance: bundled_buys_count<2 lifts CORE 0.917→0.941 / G
0.924→0.964 live, bundle≥3 subsets collapse to 0.50–0.83 — but bundle
fields are Astrolabe-only with ~1d lag, so today it is shadow-scoring only.

## Dimension-by-dimension sweep

**Wallet age / funding graph.** Known: fresh creator wallet graduates
4.15–4.28% vs serial 0.98–1.21%; blacklist of 5,000 zero-graduation devs
migrates 0.42% vs 2.03%; repeat-after-+25-SOL-hit 10–29% vs ~0.1% base =
operator signature; Dec 20 cluster used disposable same-operator wallets,
~21–22 SOL each, 262 SOL batch float, recycled via collectors/hops in ~90s;
buyer side 0/223 first-funders cluster-linked, largest shared buyer funder
= 4 wallets. Unknown: wallet age in days (only first-seen-in-window proxies
held), funding-graph features at population scale (only 4-token/223-wallet
trace held), alt-wallet linkage beyond traced clusters. Creator≠owner is
the binding limit; age/funding would need full-history graph data not held.
Verdict: avoid-filter value proven; entry value disproven where tested
(creator-history categories E300: new 0.928, repeat-no-grad 0.940,
repeat-prior-grad 0.899).

**Holder distribution.** Known: concentration marks funded runners —
top10/dev/insider/bundle caps mostly *hurt* (delete highest-graduation
coins; only snipers≤10% helps, +0.02); Δtop10<−0.2 (distributing) forward
0.803 vs rising concentration 0.950 — broadening = dump in progress;
holders>250 at Almost-Bonded cross → 0.312; unique traders ≥50 is the one
filter carrying CORE's modeled edge, yet CORE live ex-top3 0.907–0.917.
Unknown: per-trade holder balances at entry (holders≥100 band gate never
evaluable — no balance snapshots held); holder-age/quality (bot vs human
holders) beyond buyer forensics on 12 coins. Verdict: distribution is a
late/dump signal, not an entry signal, in every held test.

**Liquidity / mcap.** Known: graduation ≈85 SOL net buying, ~411 SOL mcap,
206.9M/1B reserved to PumpSwap, LP burned; CORE window 400–500 SOL mcap +
first-60s vol <100 SOL + buy share ≥0.5 + uniq≥50 modeled 1.02–1.15x,
live 0.91x; entry mcap 140–187 SOL on curve forward 0.700; vol60 ≥50 SOL
post-grad rug 53.3%; band $15–28k dead in 7 tests; grid ≥1,000 SOL subset
is mooner lottery (median −9 to −18%). Unknown: true executable liquidity
at size (tick mcap = average exec price; +1s fills flatter vs draining
pool), depth beyond first ticks. Verdict: mcap/liquidity windows select
already-moved coins; priced in.

**Name/ticker/image/social metadata.** Fresh §4 above; prior: metadata
mostly ×1.0, name==symbol ×1.26/1.37 migration, lowercase ×0.71–0.75,
ticker-clone ≤1m worst, socials/url no signal (near-universal presence).
Unknown: image content/originality, social account age/followers, pinned
callouts (Dec 20 cluster: no public callouts for exact mints — bots needed
none). GMGN original-avatar/social toggles exist as fields but held data
cannot price them. Verdict: avoid-stack only.

**Meta lifecycle / copycat saturation.** Fresh §2: heat ~2.5x, saturation
downturn is spam composition; since-prev peak 6–24h (2.489%), clone cadence
<5m dilutes (1.478%, 47% of cohort). Top Dec metas graduated 6.5–11.8%
(AMC, Starknet, Doomsday, Fight, Anthropic, Claude AI, Santa) vs 1.57%
base. Unknown: meta half-life across weeks (9-day window; lookback gives
age but not narrative identity), cross-platform meta origin (X/TikTok
lead-lag not held; X feed suspended). Verdict: riding live meta is what
bots do; follower EV still negative (copycat net20 0.938).

**Graduation / PumpSwap transition.** Known: median 201s to graduate,
62% ≤5m, 72% ≤10m (prior); first-60s post-migration shape is CORE's whole
basis and it decays live (stop fills 0.25–0.41x trigger on screened
variants; rug gap-through is the binding term, +0.10–0.28x/trade model
overstatement); post-grad dip monotone adverse (≤0.3x first price → 0.323
forward). Unknown: migration-block ordering/MEV around pool creation,
canonical vs non-canonical pool routing share at entry. Verdict: transition
is where modeled edges go to die; no held fix (+1s/2x gate: 0/48 configs
≥1.00).

**Fee regime (Dec 4 Block0, tiered PumpSwap).** Known: curve fee 1.25%
(0.30 creator/0.95 protocol); PumpSwap creator tier 0.30% <420 SOL mcap,
peak 0.95% at 420–1,470, →0.05% >98,240; non-canonical pools pay creator
0; Block0 (Dec 4): +1% on creation-block trades by non-creator, launch-block
non-creator buying 26.3%→19.2% week one, bundlers shifted to block 1,
creator exempt. Dec 21 fee-corrected expectancy: tier correction moves
expectancy **+0.0005x**; direct PumpSwap at fee floor still CORE/G/G-WIN
0.939–0.944 mean; zero fees/priority still leaves best variant 0.954x.
Unknown: Block0's effect on *follower* expectancy specifically (all held
tape is post-Dec 4; no pre/post controlled comparison held), fee-tier
boundary behavior at 420 SOL (does flow bunch?). Verdict: fees are a toll,
not the binding constraint; regime change would need round-trip cost near
zero *and* no gap-through.

**Failed-tx / no-transfer layer.** Known: 21,028 of 24,748 curve-referencing
txs (85%) on the 12 cluster coins were zero-transfer calls to one program,
fee-paid by 2–3 wallets, referencing many mints, never buying — not wash
(no volume prints), purpose unexplained (activity cosmetics / searcher
probes). Master tape is non-failed trades only (25.7M), so failed-tx rate
is unmeasured population-wide. Unknown: whether no-transfer/failed volume
inflates GMGN TX-count fields enough to matter for trench filters (TXs≥10
etc.), who operates it, whether it correlates with graduation. This is the
largest genuinely unexplained layer in held data. Verdict: flag for trench
hygiene (TX-count fields are suspect); no entry signal claimed.

**MEV / sandwich.** Known: presets run anti-MEV Secure both sides; sniper
arrival slot +0/+1/+2 every cluster token but slot≤+5 is only 3% of 60s buy
SOL — bulk is 11–60s momentum, not sandwich extraction; multi-signer fleet
batch txs carry 80% of sell proceeds (fleet ladders, not MEV). Unknown:
sandwich incidence/cost on follower-sized trades (no held measurement;
priority/tip accounting excluded from wallet PnL headlines), Jito bundle
inclusion rates. Verdict: unmeasured, bounded small for the observed flow
shape; latency arms race unjustified until a paper edge >1.03x exists.

**Time/day.** Fresh §3: hour = density proxy, 16 UTC spam trough; day
untestable in 9 days. Prior: evening US ≈2x morning spam hour graduation.
Unknown: weekly seasonality, event-driven windows (listings, KOL hours).
Verdict: schedule paper scoring by density, not clock superstition.

**SOL price regime.** Known: SOL ≈$60 Dec 20 ($59.92); band rescale
SOL=$100/$200 → 0.955/0.914 (no flip); pooled CORE/G/G-WIN daily ex-top3
Dec 11–21 ranged 0.842–0.988 — no regime in window rescues any variant;
$1.5k = 25 SOL at $60 vs 11.5 SOL at $130 (dev cohort economics halve).
Unknown: no SOL price series joined to launches held; quote-coin mix
(USDC-quote mayhem graduated 2.108% n=2,182 vs SOL-mayhem 1.178% — small,
confounded). Verdict: regime is a sizing/denominator effect in held
evidence, not a signal.

**Competing launch density.** Fresh §1: monotone dilution, ex-ante prior-10
<200 → 1.850% vs 500+ → 1.131%; survives saturation stratification at
reduced size; Dec 15 novel-symbol burst is the composition extreme.
Unknown: density of *competing metas* vs raw count (same-meta density is
§2 saturation; cross-meta attention split unmeasured), density on other
launchpads (Bags/LetsBonk flow not held). Verdict: real graduation-rate
state variable; unproven for follower returns; candidate covariate for
paper shadow scoring, not a gate.

## Negative results, collected

- Density, saturation, hour, name/symbol length, case, URL host: all move
  graduation 1.3–2.9x and none has a measured positive follower expectancy;
  adjacent entry tests (metadata, momentum, copycat, hour-gated CORE) all
  <1.0x live/gate.
- Day-of-week: no claim supportable (9 days, burst-confounded).
- Cashback flag: zero enabled rows in cohort — no signal measurable.
- Symbol first-seen age <1d bucket: n=127, noise.
- Fee-tier correction: +0.0005x. Zero-fee bound still <1.0. Speed: zero-lag
  +0.013x, +0.5s exit +0.004–0.020x. None bridges gaps of +0.09–0.26x.
- Bundle/dev-buy/creator-freshness predict graduation up to 15.71% and are
  simultaneously the strongest *avoid* markers for followers (0.36–0.79x
  bundle-following EV; detection rule: dev >35% + fresh wallet + copycat +
  dev sell <15s).
- Wash/callouts: none detected in cluster (0 cluster buys, 0/223 funded,
  2.5% round-trips) — the bot flow is organic-to-the-scanners, which is why
  it re-arms every launch.

## What would actually reduce uncertainty (held-data-feasible first)

1. Paper shadow-score CORE/G with density + saturation covariates (prior-10
   density, same-symbol prior-24h) alongside the already-authorized
   bundle-avoid scoring — pre-registered, n≥200, ex-top3, 2x costs/+1s.
   Expected: fail, per every adjacent result; cheap to falsify.
2. Join metadata URI contents (image hash reuse, social links) for a sample
   — the only metadata dimension with zero held measurement. Needs fetching,
   so outside held-only scope; do not claim effects until measured.
3. Failed/no-transfer layer: quantify share of GMGN TX counts it represents
   on sampled mints before trusting TX-count trench fields.
4. Wallet-age/funding graph and MEV incidence require data not held
   (full-history graph, failed-tx tape); do not buy latency/data until a
   paper rule clears >1.03x ex-top3 n≥200 OOS — standing bar unchanged.

Sources: memecoin-dev-{mechanics,patterns,profit-data}-2026-12-20,
dev-cluster-{HKK9L1,buyers,tools-callouts}-2026-12-20,
audit-{ladder-quick2x,memecoin-other}-2026-12-21 (incl. fee-corrected and
paused-variants autopsy Dec 21 as cited therein), trench derivation/optimal
Dec 19 via memecoin topic file, fresh duckdb queries above (Astrolabe
Dec 10–18 + Nov 17–Dec 9 lookback).
