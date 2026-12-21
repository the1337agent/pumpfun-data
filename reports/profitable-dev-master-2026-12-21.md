# Profitable memecoin dev — master report (evidence-first)
Dec 21, 2026. Tyler capital reference ~262 SOL batch float. Benchmark: Dec 20 operator +291.81 SOL/12 launches, 39-42% dev buy, scripted ladder, disposable wallets — analyzed, NOT replicated (concealed concentration/dump/rotation = manipulation pattern).

## Verdict
**No legitimate disclosed version matches operator returns. Gap is structural, not capital.**
- Operator: +291.81 SOL on 262 float in ~10 min, 91% position dump into manufactured bot flow.
- Disclosed dev (2/5/10% allocation, paper sim 758,685 launches): EV +0.025/+0.044/+0.050 SOL/launch bare ($1.53-$2.99), median negative, ~90% lose, 1 graduation/181 clean launches. Any promo/time cost >~$3/launch flips negative. Dex $299 = -4.95 SOL/launch EV.
- 262 SOL disclosed buys 438/174/83 launches, batch EV +11.1/+7.9/+4.2 SOL iid-ceiling (false independence: repeat-wallet decay 4.23%->0.98%). Capital doesn't scale disclosed dev; audience/flow is constraint.
- What would have to be true to match operator legitimately: ~84 SOL outside net per launch on demand (~336 buyers @0.25 SOL, 6.7-16.8k engaged audience) repeated 12x, or $500k volume per $1,500 creator fees at 0.30%. Tyler has no such audience today. Building it = weeks, distribution business with coin attached.

## Playbook (only legitimate lane)
Audience-first 2-4wk, commitment test >=20 SOL outside net plausible (~80+ buyers) before launch as money route; else bare content cap 0.60 SOL. pump.fun default (0.30% curve creator, 0.95% peak PumpSwap 420-1470 SOL mcap); Bags only with owned audience; LetsBonk dominated. Insider cap <=5% target/8% hard, named wallets, pre-committed sell windows, same-day tx disclosure, fee-split, multisig treasury, tax reserve. Spend Dex/KOL only after organic graduation proof, disclosed #ad cash. Timing US evening 00-04 UTC, original coin into live meta (not copycat), transparency to pass capped presets.

## Capital preservation / kill criteria
Max loss: pilot 20 launches at 2% (~12 SOL at risk), stop 0 graduations or cum <-2 SOL; per-launch spend >$3 pre-proof = negative EV, banned; never scale allocation/batch to recover; hold/vest buys budgeted sunk; max day loss = pilot budget/5. No live launch without paper proof + Tyler explicit sign-off.

## Bot signals summary
Bots buy shape: recognizable ticker + instant curve jump + netbuy velocity 10-60s + unique breadth inside terminal gates. Netbuy >=$1k by 600s = 39x lift; bulk flow t=11-60s scanners; humans <5%. Disclosed 2-5% buy produces none of shape — only brought audience crosses thresholds ethically.

---
# EV + paper simulation — legitimate disclosed memecoin dev (2026-12-21)

Benchmark only: Dec 20 operator +291.81 SOL / 12 launches, 39–42% concealed
positions, scripted ladder, disposable wallets. **Not modeled for replication.**
Below is disclosed-only: named wallet, stated allocation + sell schedule, no alts/wash.

## Verdict
- Bare disclosed dev is **~zero EV before time/marketing, negative after any real cost**.
  Best schedule (hold-to-graduation, else exit at 24h) on clean-ish tape:
  **+0.025 / +0.044 / +0.050 SOL per launch** at 2% / 5% / 10% allocation
  = **$1.53 / $2.65 / $2.99 per launch** at SOL $60. That is the entire
  break-even budget for time + promotion + extra priority fees combined.
- Transparent staged selling (25% at outside-net +10/+25/+50 SOL and at
  graduation, remainder out at 24h) is worse: **+0.001 / −0.008 / −0.033 SOL**.
  Selling into strength caps the graduation tail that pays for everything.
- A genuine hold/vest promise (staged sells, remainder held, marked 0 at 24h):
  **−0.54 / −1.41 / −2.97 SOL per launch**, ~90–95% of the buy written off.
  Community-honest holding and launch EV are mutually exclusive at base rates;
  only post-graduation fee royalty (excluded here, tail-only) can rescue it.
- 262 SOL does not scale this. At disclosed sizes it buys 438 / 174 / 83
  launches — independent-draw math gives batch EV +11.1 / +7.9 / +4.2 SOL
  (hold-grad) vs operator +291.81 SOL on same capital, and the independence
  assumption is false for one disclosed wallet (repeat-launch graduation decay
  4.23%→0.98%, blacklist effects, flow cannibalization). Capital is not the
  constraint; flow/audience is. Deploying 262 SOL disclosed = buying lottery
  tickets at ~$1.50–3.00 expected gross edge each, before labor.

## Method (actual simulation on held tape)
- Universe: master Slinky21 launches 2026-06-06–07-13, n=758,685 with creator;
  joined to 25.7M non-failed curve trades, first 24h per mint, creator-wallet
  trades excluded. Per mint: outside net-buy path peak `x_peak`, 24h final
  `x_final`, gross outside volume. 475,972 mints had any outside trade.
  Median x_peak ≈ 0, p90 4.03, p99 22.20, p99.9 66.18 SOL; median gross vol
  0.14 SOL, mean 9.18; graduation 0.67% (this window; Dec Astrolabe 1.84%,
  standard-quote 2.22% — regime differs, see limits).
- CLEAN subset (headline): historical dev_buy 0.1–2 SOL and dev_share ≤7%,
  n=282,508, graduation 0.55%. ALL-universe shown as upper bound (its flow was
  partly manufactured by large/bundled devs).
- Counterfactual curve: virtual 30 SOL / 1.073B tokens, k=32,190 (SOL·M tok),
  1B supply. Disclosed buy: 2% = 0.570 SOL, 5% = 1.466 SOL, 10% = 3.083 SOL.
  Cost = buy ×1.0125 (1.25% curve fee) + 0.02 SOL create/priority/claim
  = **0.597 / 1.505 / 3.142 SOL**. Sells: constant-product proceeds ×0.9875
  (curve impact = slippage, explicit), −0.003 SOL priority per sell tx.
- Creator fees: 0.30% × gross outside curve volume (24h). Mean 0.028 SOL,
  median 0.001 SOL (clean). Cross-check: empirical Jul 4–Dec 9 attributed fees
  mean ≈0.070 SOL/launch lifetime incl. post-grad, median 0.073 per *earning*
  mint, 3.1% earn any — adding the full +0.042 difference still leaves
  break-even budget < $6/launch.
- Schedules: (A) hold_grad — sell 100% at graduation (virtual SOL 115), else
  sell all at 24h terminal state; (B) staged_exit24 — 25% at x_peak crossing
  +10/+25/+50/graduation thresholds (sold at threshold state, overshoot
  ignored), remainder at 24h; (C) staged_hold0 — as B, remainder held/marked 0.
  A/B's 24h full exit must itself be disclosed to be legitimate — and disclosing
  "dev exits day 1" would reduce the replayed flow, so A/B are upper bounds.

## Per-launch PnL (SOL, net of fees/costs above; SOL $60)

CLEAN n=282,508, grad 0.55%:
| Alloc | Sched | Mean | ex-top0.1% | Median | p10 | p90 | p99 | % profit | % ≥5 SOL | % ≥25 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2% | hold_grad | +0.025 | +0.015 | −0.037 | −0.088 | +0.002 | +1.18 | 10.4% | 0.59% | 0% |
| 2% | staged_exit24 | +0.001 | −0.006 | −0.037 | −0.085 | +0.006 | +1.13 | 11.0% | 0.05% | 0% |
| 2% | staged_hold0 | −0.541 | −0.549 | −0.596 | −0.597 | −0.540 | +0.64 | 1.6% | 0.04% | 0% |
| 5% | hold_grad | +0.044 | +0.026 | −0.060 | −0.231 | −0.001 | +2.54 | 9.9% | 0.64% | 0% |
| 5% | staged_exit24 | −0.008 | −0.018 | −0.060 | −0.215 | +0.011 | +2.32 | 10.9% | 0.20% | 0% |
| 5% | staged_hold0 | −1.407 | −1.418 | −1.503 | −1.505 | −1.448 | +0.79 | 1.2% | 0.13% | 0% |
| 10% | hold_grad | +0.050 | +0.020 | −0.100 | −0.473 | −0.007 | +4.62 | 9.6% | 0.83% | 0.56% |
| 10% | staged_exit24 | −0.033 | −0.049 | −0.100 | −0.429 | +0.016 | +4.21 | 10.7% | 0.79% | 0% |
| 10% | staged_hold0 | −2.973 | −2.991 | −3.141 | −3.142 | −3.085 | +1.07 | 1.2% | 0.72% | 0% |

ALL n=758,685 (upper bound): hold_grad mean +0.035/+0.067/+0.090 SOL,
staged_exit24 +0.005/+0.000/−0.018, staged_hold0 −0.539/−1.400/−2.959.
Median loss is small in A/B only because the dev can sell back into virtual
reserves at 24h if outsiders haven't extracted the buy; ~90% of launches
still lose money. 1 graduation per ~181 clean launches; 1 profitable launch
per ~10; 1 ≥5 SOL launch per 120–171 (hold_grad).

Why mean ≥0 in A at all: 0.55% graduation tail (sell-all ≈ +7.1/+16.1/+27 SOL
gross-ish at 2/5/10%) + 0.028 mean creator fees, against small median bleed.
Remove either, or price 10 minutes of labor, and it flips.

## Batch / capital simulation (bootstrap, 8,000 batches, CLEAN, iid draws)
n = floor(capital / cost-per-launch). Max DD = peak-to-trough of cumulative
batch PnL in launch order. **iid is a fiction at scale for one disclosed
wallet — treat 262 SOL rows as arithmetic ceiling, not a plan.**

hold_grad:
| Alloc | Capital | n launches | Batch EV | Median | p5 | p95 | P(profit) | DD med | DD p95 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2% | 1 SOL | 1 | +0.03 | −0.04 | −0.14 | +0.12 | 10% | 0.04 | 0.14 |
| 2% | 5 | 8 | +0.17 | −0.29 | −0.62 | +2.18 | 24% | 0.32 | 0.64 |
| 2% | 20 | 33 | +0.93 | −0.58 | −1.79 | +7.62 | 36% | 1.13 | 1.85 |
| 2% | 262 | 438 | +11.11 | +9.47 | −7.86 | +34.84 | 80% | 6.17 | 11.48 |
| 5% | 1 | 0 — infeasible (cost 1.505) | | | | | | | |
| 5% | 5 | 3 | +0.14 | −0.19 | −0.86 | +1.56 | 13% | 0.20 | 0.88 |
| 5% | 20 | 13 | +0.57 | −0.86 | −2.19 | +14.66 | 27% | 1.09 | 2.25 |
| 5% | 262 | 174 | +7.88 | +5.42 | −14.00 | +39.89 | 64% | 8.58 | 15.12 |
| 10% | 1 | 0 — infeasible (cost 3.142) | | | | | | | |
| 10% | 5 | 1 | +0.02 | −0.10 | −0.84 | +0.23 | 10% | 0.10 | 0.84 |
| 10% | 20 | 6 | +0.25 | −0.75 | −2.72 | +4.58 | 18% | 0.89 | 2.80 |
| 10% | 262 | 83 | +4.17 | −3.60 | −16.67 | +44.00 | 44% | 10.36 | 17.76 |

staged_exit24 batch EV: 2%: +0.01/+0.01/+0.09/+0.55 SOL at 1/5/20/262
(P(profit) 11/28/39/46%, DD p95 at 262 = 10.72); 5%: —/−0.02/−0.08/−1.11
(P 17/31/39% at 5/20/262, DD p95 13.35); 10%: —/−0.04/−0.18/−2.56
(P 10/22/34%, DD p95 16.11). No batch lost >50% of capital in A/B because
24h exit recovers most of each buy — drawdown risk is bleed + labor, not ruin.
Under staged_hold0, batch EV ≈ −91 to −95% of deployed capital at any size.

## Sensitivity / kill criteria
- Extra cost per launch: +0.1 SOL ($6, e.g. 10 min labor or promo) →
  hold_grad mean −0.075/−0.056/−0.050 SOL. DexScreener $299 (4.98 SOL) →
  ≈ −4.95 SOL/launch. Paid distribution is disqualifying at base rates.
- Flow haircut (disclosed small dev attracts less than replayed flow; scale
  x_peak/x_final/gross, graduation dies if scaled peak <50): at 50% flow,
  hold_grad mean −0.026/−0.053/−0.102 SOL, %profit ~6%; at 25% flow
  −0.032/−0.058/−0.104. Cliff is graduation loss. Conversely Dec graduation
  rates (1.84–2.22% vs 0.55% clean tape) would raise A — but Dec flow is even
  more operator/bundle-driven, so crediting both Dec grad rate and clean flow
  double-counts. Honest range: roughly −0.05 to +0.09 SOL/launch bare.
- Kill / go gates (pre-register before any launch):
  1. No pre-committed audience plausibly delivering ≥20 SOL outside net in the
     launch window (≈80 buyers @0.25 SOL; ~1,600–4,000 engaged followers at
     5–2% buy rate) → do not launch as a money route; cap as content at
     0.60 SOL (2%) total at-risk, zero paid promo.
  2. Any per-launch spend (Dex/KOL/boosts/time valued) > $3 → EV negative on
     this tape. Spend only after organic graduation + sustained volume.
  3. Paper/pilot stop: after 20 disclosed launches with 0 graduations and
     cumulative PnL < −2 SOL (2% alloc), stop — posterior grad rate is then
     inconsistent with the tail that funds the strategy. Do not scale to
     5/10% or batch capital to "make it back"; larger alloc raises median
     bleed faster than mean.
  4. If schedule promises holding/vesting, budget the buy as sunk
     (−0.54 SOL/launch at 2% marked at 24h); justification must be fee
     royalty on sustained post-grad volume (~$500k gross volume per $1,500
     at 0.30%), not position appreciation.
  5. One wallet, disclosed: expect repeat-launch decay; batch-of-hundreds
     math must not be used to justify deploying 20–262 SOL.

## Limits
Replayed outside flow was induced by historical dev size/meta/bundles/alt
wallets (counted as "outside" — inflates flow and fees); disclosed schedule
front-running/MEV and congestion priority fees beyond 0.003/sell not modeled;
sell-all at graduation assumes curve-price exit pre-migration (pool slippage
ignored, optimistic); post-graduation position/fee upside excluded
(conservative, tail-only); dev_buy_sol field capped ~15 SOL (clean filter
imperfect); Jun–Jul tape graduation regime below Dec; 24h horizon truncates
late revivals. Net: A/B means are upper bounds, C is a 24h mark not lifetime.

## Files / reproducibility
Inputs: `~/workspace/band-scanner-sniper/data/hf/master/launches.parquet`,
`.../trades/slinky21_*.parquet`; reports `~/workspace/research_notes/
memecoin-dev-profit-data-2026-12-20.md`, `dev-reproduction-lane-2026-12-20.md`.
Scripts/outputs this run: `/tmp/agg.py`, `/tmp/sim.py`, `/tmp/per_mint.parquet`,
`/tmp/sim.json`. No live trades, no spend.

---

# Bot-buy signals + meta/timing — synthesis for a legitimate disclosed memecoin dev
2026-12-21. Sources (all 2026-12-20 unless noted): `dev-cluster-buyers`, `dev-operator-blueprint`,
`memecoin-dev-patterns`, `memecoin-dev-profit-data`, `memecoin-dev-mechanics`,
`dev-tools-lane`, `dev-callouts-lane`, `dev-cluster-tools-callouts`, `dev-reproduction-lane`
(all in `~/workspace/research_notes/`), plus GMGN/Axiom trench-preset state in
`~/memory/topics/memecoin-trading.md`. SOL ≈ $60. Analysis only — no manufactured-signal playbook.

## Verdict in one paragraph
Bots do not buy a coin; they buy a **shape**: recognizable ticker + instant curve progress/mcap
jump + sustained positive net-buy velocity over ~10–60s + rising unique-trader count, inside a
terminal column whose filters the coin passes. In the traced 12-launch cluster that shape was
manufactured by one 17.5–20 SOL dev buy (39–42% supply) on a live meta, and it harvested
636 SOL of outside buys in 60s across 12 tokens from 863 unique wallets (median 0.20 SOL,
median flip 15s, aggregate buyer PnL −410 SOL/5min, 9.3% profitable) with **zero detected
wash/rat flow and no public callout**. A legitimate disclosed launch (2–5% dev buy =
0.57–1.48 SOL) produces almost none of that shape by itself — it sits below common terminal
mcap/volume floors — so the only ethical substitute is **real brought flow**: a pre-built
audience whose genuine, disclosed, uncoordinated-in-secret buying crosses the same thresholds
organically. Everything else that crosses them (concealed size, bundles, wash/volume bots,
copycat ticker, fake holders/comments) is the deceptive layer, and it is also where ~91% of
the operator's profit came from.

## 1. Ranked signals bots respond to (effect sizes)

Ranking = strength of evidence × size of effect in held data. "Trigger" = plausibly causal for
bot entry; "gate" = filter that must pass for the coin to be visible/eligible; "proxy" =
correlated marker, not itself bought.

| # | Signal | Type | Quantified effect | Evidence |
|---|---|---|---|---|
| 1 | **Early net-buy velocity** (positive netbuy in first minutes) | Trigger | Netbuy ≥$1k (~16.6 SOL) by ~600s: passes 0.8% of launches, **18.3% graduation precision, 39× lift**, 30% recall — strongest single field measured. Netbuy ≤0 at 180s → clean ~1–2%; netbuy 2–5 SOL → clean 25.2%. Buy/sell ratio ≤0.5 → clean 0.4%; 1–1.5 → 12.3%. | Patterns §5 (master Jun–Jul, 687k) |
| 2 | **Instant curve progress / mcap jump from a large first buy** | Trigger (manufactured in cluster) | 17.5–20 SOL dev buy → mcap ~70–78 SOL (~$4.2–4.7k) and ~50%+ of curve tokens sold at t=0, vs 28 SOL starting mcap. Result: per-token outside buy SOL in 60s median ~28 (range 11.2–117.2); 90% of all buy SOL landed ≤60s. No-dev-buy launches graduate **0.07%** vs 2.84% with large initial buy present (~40×). | Buyers; Mechanics curve math; Patterns §1 |
| 3 | **Meta/ticker recognition** (name already moving that week) | Trigger/gate for click + scanner keyword flow | Symbol seen 51+ times prior: grad **2.92%** vs novel 1.08% (2.7×); name 6+ priors 3.42% vs novel 1.21%. Top live metas Dec 10–18: 6.5–11.8% grad (AMC, Starknet, Anthropic, Claude AI, Santa). Cluster: SATOSHI (2wk-primed) top-2 nets (+60.0, +57.3 SOL), HACCURATE (terminal-native, churning that hour) 8/8 profitable, DUNEWORM (5-day cooling) +11.1, READ (unidentified) +5.9 weakest. | Patterns §3 (n=162k); Blueprint §7; Callouts |
| 4 | **Unique-trader / holder breadth** | Trigger + gate | Holders/unique ≥15 → 2.9× graduation lift. Post-grad CORE edge requires unique60 ≥50 + buy share ≥0.5 + vol60 <100 SOL. Cluster drew 863 unique buyers/60s across 12 (~72/token, overlapping); repeat rate 67% bought ≥2 of 12, 47% ≥3 — scanner fleets sweeping every meta token. Terminal gates: Axiom New holders ≥5, Final Stretch ≥50; GMGN New holders ≥5. | Patterns §5; Buyers; trench presets |
| 5 | **Dev-wallet capitalization** (balance at launch) | Proxy (operator quality/audience/size) | Balance 10+ SOL: grad **5.24%** vs <1 SOL 0.46% (**11×**); 1–10 SOL 1.29%. Profit-data cohort: +25 SOL-in-60s launches had median initial dev buy 15 SOL (p25 10, p75 24.7) and mcap 90–125 SOL at first sell. But 10+ SOL dev-buy bucket median net **−11.1 SOL** — size buys tail, not expectancy. | Patterns §1; Profit-data §1 |
| 6 | **Coordinated first buys / bundle present** | Trigger-shaped, legitimacy-ambiguous | Bundle size 2: grad **5.62%** vs 0–1: 1.58% (3.6×); bundle 3–5: 3.47%, 6–10: 4.38%. Bundled share 20–50% of supply → migration 4.81%; 50%+ → 47.1% (mechanical). Data cannot separate genuine community coordination from one-actor bundles — same on-chain signature. | Patterns §4; Profit-data §3 |
| 7 | **Fresh creator wallet** | Gate/proxy (inverted by operators) | First-seen creator grad **4.23%** vs 21+ priors 0.98% (4.3×), stable across periods. Blacklisted zero-grad devs 0.42% vs 2.03%. Disposable-wallet rotation weaponizes this — fresh ≠ honest. | Patterns §2 |
| 8 | **Mcap band / column placement** | Gate | Axiom pro New: mcap ≥$9k, vol ≥$2k, txns ≥15, age ≤10m; Final Stretch mcap ≥$15k, vol ≥$10k (momentum), txns ≥100; Migrated liq ≥$50k, vol ≥$50k, mcap ≥$20k, txns ≥200, holders ≥200. GMGN flow-holding New: age ≤10m, mcap $1.5–10k, netbuy ≥0, TXs ≥10, holders ≥5. Graduation (~411 SOL mcap, ~$25k) drops coin into Migrated column = second flow surface (cluster launch B: 1,012 PumpSwap buys cumulative, $30.8k vol). Too-high early mcap flips sign: New >~65 SOL mcap ≈ 59.5% rug; vol60 ≥50 SOL post-grad → rug 53.3%. | Trench presets Dec 19; Blueprint §6/§10 |
| 9 | **Timing: US evening, meta-live hour** | Weak trigger multiplier | 00–04 UTC (4–8pm PT) grad **2.5–2.9%** vs 16 UTC (8am PT, highest launch count 14,126/hr) 1.31% — ~2×, largely spam-dilution. Meta must be live *that hour*: HACCURATE drew 2,424 buys/$77k vol on a copy ~11 min old; SATOSHI viral post at 19:13 UTC postdated the 18:22 launches — primed recognition, not a news trigger. | Patterns §7; Callouts |
| 10 | **Metadata/socials presence** | Gate (effect size unmeasured) | No-URL launches grad ~0.03% (prior data); metadata URI present on ~99.96% of standard launches (ipfs 2.37% vs other-host 2.02%). Socials/image quality are **not in held data** — no honest effect size exists. Sniper presets reportedly filter on socials presence. | Patterns §6; Callouts |
| 11 | **Concentration caps (dev%, top10, bundle%, sniper%, insider%)** | Negative gate — binds only preset users who set it | Axiom pro caps: dev ≤5%, top10 ≤30%, snipers ≤10%, insiders ≤25%, bundle ≤15% — a 39–42% dev buy fails all of these, yet still harvested 636 SOL/60s. Inference: the harvesting flow runs **uncapped or loosely capped** presets (GMGN flow-holding config explicitly cleared caps; filters do not cap dev%). Concentration caps delete funded runners from view — protection and blindness are the same setting. | Trench presets; Buyers flow split |

### Timing anatomy of the bot response (cluster, 12 tokens)
- First outside buy: slot +0/+1/+2 on **every** token — launch-block snipers exist but are small:
  slot ≤+5 = 71 buys / 18.6 SOL (**3%** of 60s SOL); t≤2s = 15% (57.9 of 93.8 SOL was one token).
- **Bulk arrives t=11–60s: 402.8 SOL, 63% of 60s flow** — momentum scanners need an observation
  window / threshold crossing, they are not pre-positioned. Slot ≤+20 / t≤5s snipers ≈ 15–25%.
- After 60s: 58 buys / 73.8 SOL total across 12 — **dead**. 90% of buy SOL ≤60s.
- Flip: 95% of wallet-token pairs bought **and** sold within 5 min; median hold **15s**
  (p25 7s, p75 29s). Buy sizes flat preset values: median 0.20 SOL, p90 0.43, modes at
  0.01/0.02/0.05/0.10; only 2.4% of buys ≥1 SOL. Matches terminal quick-buy presets
  (0.05–0.5 SOL) + TP/SL ladders (+30%/+80%/−20% in our GMGN audit) — inference, consistent.
- Flow split (share of 60s buy SOL, evidence-based): momentum/launch scanners **55–65%**,
  snipers **15–25%**, multi-wallet fleets ~15% of buys but **80% of sell proceeds** (165
  multi-signer batch txs, up to 12+ wallets/tx), humans/callout **<5%**, dev-cluster wash **0% detected**.

## 2. Presets and fleets — who is actually on the other side
- **Terminal column traders + auto-snipers** (Axiom Pulse / GMGN Trenches / Photon): discovery is
  the column, entry is one-click/preset. Filters that matter: age, mcap band, netbuy ≥0,
  TXs, holders, vol — mostly **cumulative** fields (GMGN has no 1m/5m windowed velocity), so a
  big first buy permanently inflates the fields scanners sort by. That is the exploit surface.
- **Sniper presets** auto-buy on launch/graduation triggers with creator-share/bundle/socials
  filters (vendor-described). Block-0 fee (1%, Dec 4 2026, creator-exempt) shifted non-creator
  launch-block buying 26.3%→19.2%; bundlers moved to block 1.
- **Fleet operators**: multi-signer batch exits dominate sell side; buyer wallets median 38–62
  sigs, 11–23% at 1,000-sig cap, many same-day fresh 20–40-sig disposable wallets. Entries
  diffuse, exits scripted — fleets run ladders like the dev's.
- **Dev-side tooling** is commodity ingredients (washed funding, dev-only launch, timed/ladder
  exits, sweep/rent-reclaim, copycat multiplier — Vortex/Smithii/GMGN Cooking/PumpPortal/Tazer
  class, 0.5–2%/swap or flat) but the cluster's configuration (single 40% wallet, geometric
  5%-of-remaining ladder, 19-wallet dust ping, ~90s consolidation) matches **no advertised
  preset** — custom stack inference. Commercial bundlers sell the opposite: splitting buys so
  no wallet exceeds ~3%.

## 3. Saturation and decay
- **Meta decay is fast and visible**: SATOSHI (primed, live that weekend) ≫ HACCURATE (churning
  that hour, 8 copies all profitable but net range +6.7 to +40.8 SOL) > DUNEWORM (5 days,
  film weekend) > READ. Blueprint reads the HACCURATE sequence as decaying +40.84 → +6.66
  across copies; note the table is not timestamp-ordered in the source, so treat the slope as
  directional, the range as proof. Even the weakest copy cleared +5.87 SOL — saturation had
  not bitten within 12 launches/10 min because bot flow re-arms per token (67% repeat buyers).
- **Per-token decay is ~1 minute**: 90% of flow ≤60s, −63% to −95%/hr after. Graduation buys a
  second column, not a holder base.
- **Creator-history decay**: 4.23% (first-seen) → 1.64% (1–4) → 1.22% (5–20) → 0.98% (21+).
  A disclosed persistent dev **cannot reset this**; disposable rotation is the evasion.
- **Repeat-operator persistence**: P(next launch ≥+25 SOL | previous ≥+25) = 10–29% vs
  0.05–0.13% base (~200×). Persistence = capital + automation + meta timing, not a copyable trick.
- **Base rates**: graduation 2.22% (standard SOL-quote), best observable combo 4.80%,
  P(dev +$1.5k in ~1min) <1%, +25 SOL in 60s on 0.04–0.13% of launches, adjusted mean dev
  net **−0.45 SOL/launch**, median ~0. Creator fees: 3.1% of launches earn any, median earning
  mint 0.073 SOL.

## 4. What a legitimate disclosed launch can ethically use
| Lever | Legit form | Expected effect (honest size) |
|---|---|---|
| **Audience first** | Build/join a real community weeks before; pre-announced launch window; genuine buyers buy because they want the coin. Telegram-advertising coins graduated ~9× in an 832k-launch study (blueprint §12, secondary). Flow math: graduation needs ~84 SOL outside net ≈ 336 buyers @0.25 SOL ≈ 6,700–16,800 engaged audience at 5%/2% buy rates; a respectable move ~20 SOL net. | The only lever that crosses netbuy/holder thresholds (#1, #4) without deception. Still ~5% graduation doing everything right. |
| **Meta participation** | Launch an **original** coin into a live conversation/community that already exists (recognizable theme, own name/art, no impersonation of an existing token/ticker). | Meta-name lift 2.7× vs novel (2.92–3.42% vs 1.08–1.21%); top metas 6–12% — but copycat-ticker version is the deceptive form (below). |
| **Timing** | US evening (00–04 UTC), meta-live hour, socials/banner/pinned CA ready at minute zero. | ~2× vs morning spam hour (2.5–2.9% vs 1.31%). Margin, not magic. |
| **Transparency as filter-pass** | Persistent disclosed dev wallet, disclosed 2–5% buy (0.57–1.48 SOL), stated hold/lock/sell schedule, real socials/metadata, holder-rewards or fee-split if pitched. Passes dev≤5%/top10/bundle caps that capped presets require — the capped, slower flow is the legit flow. | Qualifies for quality-filtered columns; forfeits the uncapped scanner harvest. Payoff cap: sell-all at graduation $428–969 gross; fees need $500k curve vol per $1,500. |
| **Spend after proof** | DexScreener Enhanced ($299)/boosts/disclosed KOL only after organic holders/volume exist; paid posts labeled. | Boosts multiply existing trending score, don't create it. Pre-proof spend pushes break-even hit rate to 21–40% vs 2.2% base. |
| **Breadth over size** | Many small genuine buyers (unique ≥15, ideally ≥50 in first minute post-grad shape), moderate vol60 (<100 SOL), buy share ≥0.5 — the CORE healthy shape. | 2.9× lift at uniq≥15; avoids the vol60≥50 SOL rug profile (53.3%). |

## 5. Manufactured signals to avoid (the deceptive layer)
- **Concealed/concentrated dev position** (15–42% in one or split wallets) to fake curve
  progress/mcap/velocity — the cluster's core signal; ~91% of its profit was position dump,
  ~8.6% fees.
- **Bundles / one-actor multi-wallet first buys**, washed/pass-through funding, disposable
  dev rotation, hop-chain recycling — concealment of common control; evades dev-history and
  blacklist signals (#7).
- **Copycat ticker/name** trading on another token's recognition; parallel copies to harvest
  indiscriminate scanner flow.
- **Wash/volume/bump/holder/comment/favorite bots** — fake netbuy, TXs, holders, social proof
  (FTC fake-indicator exposure; vendor packs exist at ~2% of target volume — do not use).
- **Undisclosed paid callouts/KOL**, fake community/audience claims.
- **Scripted ladder exit into induced flow starting seconds after launch** while marketing
  organic demand. (A disclosed sell schedule is the legit opposite; expect it to be front-run.)
- Legal frame (not advice): SEC Feb 2025 staff statement does not cover fraud/manipulation;
  exposure = deceptive conduct, concealed control, fake indicators, undisclosed touting,
  platform ToS. On-chain permanence makes it provable later.

## 6. Unknown-unknowns / unmeasured
1. **21,028 no-transfer txs** (85% of curve-referencing txs) to program
   `GcKJeQNPbM1TmLo5EYj3bLanbnHWHgvTZjfbzK5VgjNc` via 2–3 fee payers — move no
   SOL/tokens, never buy. Activity cosmetics? Searcher probes? Unknown; if scanners count raw
   tx references, this could be an unpriced signal.
2. **1-lamport ping to exactly 19 wallets** at launch+2–12s, rotating senders — no advertised
   feature matches; downstream role untraced.
3. **HACCURATE origin** — terminal-native or earlier same-day runner, unindexed; whether the
   operator's own copies *created* the meta signal scanners then chased is unresolved
   (self-fulfilling meta is a possible second-order trigger).
4. **Exact scanner/sniper thresholds** are proprietary; preset values above are ours/vendor
   descriptions, not the harvesting fleets' configs. The 11–60s arrival bulk implies a
   threshold/window, its parameters are inferred.
5. **Private Telegram/Discord callouts** unsearchable; same-day indexing lag + no live X access
   weaken the no-callout finding (trade pattern carries it).
6. **Adjacent-cycle P&L** untraced — loss denominator for the operator unknown; survivorship
   in what was spotted. Buyer PnL is curve-window only (PumpSwap excluded, remainder = 0);
   funding-link check is first-funder, 4-token subset (≥2-hop rat layer not excluded by that
   test alone — PnL/timing/repeat pattern argue against it).
7. **Socials/image-quality effect size** — not in held data; any number would be invented.
8. **Fee-recipient / Jito structure** in cluster txs unrun — tool identity unproven.
9. **Regime dependence**: all effect sizes are Dec 2026 / Jun–Jul 2026 windows; block-0 fee,
   terminal filter defaults, and meta half-life shift fast. December CORE numbers explicitly
   not annualizable.

## Bottom line for a legit dev
Ranked legit levers: **(1) real audience delivering genuine early netbuy + unique breadth,
(2) original coin into a live meta/conversation, (3) US-evening timing, (4) transparency that
passes capped presets, (5) post-proof disclosed spend.** Expected outcome even stacked:
~4.8% graduation, median creator fee ~0.073 SOL, graduation sell-all <$1k gross. The bot
harvest (636 SOL/60s, dev +291.81 SOL/12 launches) is not reachable legitimately at small
size because its trigger — manufactured velocity from concealed size on a copycat ticker —
is precisely the deceptive layer. No audience → no launch as a money route; treat as
capped-cost content.

---

# Legitimate memecoin launch playbook — Dec 21, 2026

Scope: disclosed, audience-first launch only. No wash volume, concealed/bundled supply,
fake engagement, undisclosed paid promotion, impersonation, or dump-into-callouts.
Not legal/tax advice. Internal base rates from Dec 20, 2026 research in
`memecoin-dev-mechanics-2026-12-20.md`, `dev-reproduction-lane-2026-12-20.md`, and
`dev-callouts-lane-2026-12-20.md`; fee/flow facts rechecked by web search Dec 21, 2026.

## Verdict

**Default pad: pump.fun if flow matters; Bags only if the audience is already yours and
will follow a link; LetsBonk/Bonk.fun is dominated on creator economics.**
The legitimate business is not the launch minute. It is: pre-built distribution →
disclosed small allocation → creator-fee royalty on sustained volume → day-2+ content.
Without committed buyers, expected value is negative once Dex/KOL spend is added and
roughly zero-to-negative bare after time. Internal data: standard pump.fun graduation
2.22%, best observable combo 4.80%; median creator-fee outcome per earning mint
0.073 SOL, only ~3.1% of launches earn any attributed fee, adjusted mean dev net
−0.45 SOL/launch. A disclosed 5% dev position sold entirely at graduation pays only
~$969 gross at SOL $60.27 in the internal model; $1,500 of fees needs ~$500k volume
at 0.30%, ~$158k at the 0.95% peak PumpSwap tier, or $150k at a full 1% Bags pool.

**Go / no-go gate:** do not launch as a money route unless pre-launch commitments
plausibly deliver ≥20 SOL outside net buying in the window (respectable move), ideally
40+ SOL; graduation needs ~84–85 SOL net. At 0.25 SOL average net buy that is
80 / 160 / ~336 actual buyers; at a 2–5% audience buy-rate, roughly
1,600–4,000 / 3,200–8,000 / 6,720–16,800 engaged followers respectively (illustrative
conversion assumptions from the reproduction lane, not measured rates). Below that,
cap it as content/entertainment: bare launch, disclosed 2–5% buy, no paid distribution.

## 1. Launchpad choice

|  | pump.fun | Bags.fm | LetsBonk / Bonk.fun (Raydium LaunchLab) |
|---|---|---|---|
| Curve trade fee | 1.25% total | 2% default (modes 0.25–10%) | 1.50% Memes mode; 1.30% Bonkers mode |
| Creator take, curve | **0.30%** | **1% gross claimers pool** default | **0% Memes; 0.05% Bonkers** |
| Creator take, post-grad | PumpSwap canonical: 0.30% <420 SOL mcap, **peak 0.95% at 420–1,470 SOL**, stepping down to 0.05% >98,240 SOL; non-canonical pools 0% | 0.75% gross pool default (+0.5% compounding to liquidity) | Raydium CPMM creator fee only if pool config enables it — verify on-chain; LP-fee rights post-Aug 2026 migrations sit with platform Fee Key, not creator |
| Graduation | ~85 SOL net, ~411 SOL mcap, 0.015 SOL migration fee, LP burned | ~85 SOL default, to Meteora DAMM v2 | ~85 SOL target, to Raydium CPMM, no migration fee taken |
| Create cost | No platform fee; network/rent only (~0.007 SOL measured Oct 2026) | Verify at launch | No fixed published launch cost |
| Flow (Dec 2026) | Dominant: Dec 16 curve volume $82.9M + PumpSwap $127.5M; 49,729 launches, 776 graduations that day (1.56/100) | Meteora DBC (Bags + Jupiter Studio) $2.8M Dec 16; ~70–158 launches/day Dec 14–16 | LaunchLab curve $1.5M Dec 16; Bonk.fun 2–15 launches/day Dec 14–16, 0 graduations those days |
| Fee-share flexibility | Holder Rewards option redirects creator fee to holders ≥$20, permanent | Split pool among up to 100 recipients; **new SOL fee-share v2: deployer gets 25% of gross pool, named recipients split 75%** | Platform-set; creator rate is a config value, check before signing |
| Extra | Block0 fee from Dec 4, 2026: +1% on creation-block trades by non-creator wallets | Social-account verification to claim royalties | BONK-community identity, little current flow |

Sources: pump.fun fee page updated Dec 7, 2026 https://pump.fun/docs/fees ;
Bags docs https://docs.bags.fm/how-to-guides/customize-token-fees ;
Raydium creator-fee docs https://docs.raydium.io/user-flows/how-creator-fees-work and
https://docs.raydium.io/products/launchlab/tips-and-gotchas/launchlab-cpmm-fee-reference ;
LetsBonk fee reads https://dexsheet.com/letsbonk/ (trades checked Nov 27, 2026) and
https://pumpradar.io/pump-fun/pump-fun-vs-letsbonk-launchlab (on-chain read Dec 18, 2026);
flow Dec 14–16 https://www.solvolume.com/solana-launchpad-stats/2026-12-16/ ;
fee share Nov 4–Dec 3 (pump.fun 55.1%, LetsBONK 3.4%, Bags 0.5% of tracked reported
fees) https://misprints.studio/print-room/beyond-the-bonding-curve/

Decision rules:

- **No audience → pump.fun or don't launch.** It is where terminal columns
  (GMGN/Axiom/Photon new → almost-bonded → migrated), snipers, and retail already are.
  The callouts lane found Dec 20 operator flow was terminal/sniper churn on legible
  tickers, not public callouts — discovery is the columns, and pump.fun owns them.
  Caveat: that same flow is indiscriminate and exits in minutes; it is not a community.
- **Audience that clicks your link → Bags can win on rate** (1%/0.75% gross pool vs
  0.30%/tiered), *if* you actually capture the pool. Headline ≠ personal take:
  deployer-only = 0.25% pre / ~0.19% post; sole named recipient but not deployer =
  0.75% of pool; both deployer and sole recipient = full pool. Screenshot the exact
  fee-share config before launch and publish it. Cost: 2% trade fee is the most
  expensive curve for your own buyers, and organic discovery is ~30× smaller by volume.
  Bags' high reported graduation share Dec 14–16 (37/70, 76/142, 100/158) is **not
  comparable** to pump.fun's rate — different counting (that day's cohort vs day's
  migrations) and a tiny, curated launch count; a Dec 3 cohort scorecard had Bags
  0/122 reaching a DEX in 24h vs pump.fun 807/41,294 (1.95%). Do not budget on it.
- **LetsBonk only for BONK-community fit**, accepting ~0–0.05% creator fee. For a
  fee-income model it is strictly worse than both alternatives at current flow.
- Whichever pad: re-verify fees in the launch UI/config on launch day. All three have
  changed rates repeatedly; pump.fun's page explicitly reserves change without notice.

## 2. Tokenomics and disclosed allocation

Keep it boring and legible; complexity reads as extraction.

- **Supply:** pad standard (1B, 793.1M curve / 206.9M pool on pump.fun and LetsBonk).
  No custom mint/freeze authority games; LP burned (pump.fun) or locked per pad rules —
  state which, with pool link, after graduation.
- **Insider cap:** total disclosed insider allocation (dev + team + treasury tokens)
  **≤5% target, hard cap 8%**, all from named wallets published pre-launch.
  Reference costs at launch (pump.fun curve): 2% ≈ 0.57 SOL, 3.5% ≈ 1 SOL,
  5% ≈ 1.48 SOL. Above ~10% disclosed, community trust and terminal concentration
  filters kill you; concealed, it is the scheme pattern. There is no legitimate
  version of 15–40%.
- **Structure:** dev wallet (named, doxxed to the project identity) holds the dev buy;
  separate named treasury wallet holds any community/treasury allocation and receives
  fee claims. No other project wallets. Publish both addresses in the pinned post,
  website, and DexScreener profile before the CA goes live.
- **Lock/vest:** lock the majority of dev+treasury tokens with a reputable locker or
  vesting contract (e.g. cliff through launch week, then linear vest over 3–6 months),
  publish lock tx/link. Unlocked remainder = stated operating float. If you will not
  lock, say so plainly and accept the discount buyers apply.
- **Sell transparency (commit before launch, in writing):**
  1. No dev/treasury sells in the first 24h (or 7d — pick one, keep it).
  2. After that, sells only in pre-announced windows, capped at a stated % of
     trailing 24h volume (e.g. ≤2%) and a stated max % of allocation per week.
  3. Every sell posted same-day with tx link and reason (taxes, ops, personal —
     honest label). Fee claims posted the same way.
  4. Any change to the schedule announced ≥48h before it takes effect.
  A disclosed schedule will be front-run at the margin; that is the price of trust
  and it is cheaper than the alternative.
- **Fee split as tokenomics:** prefer splitting creator fees over hoarding tokens.
  Options: keep 0.30% (pump.fun) and publish treasury spend; Bags split to
  community/artist/charity recipients (up to 100) with % published; or pump.fun
  Holder Rewards (creator earns 0% — only if the pitch is genuinely holder-first and
  you have another income line; it is permanent). Never promise buybacks, yield,
  listings, or price targets to justify the split (see legal).
- **No utility promises.** Meme/entertainment framing, original name/art, no
  trademarked IP, no impersonation of a person/project/news event as if affiliated.
  Riding a live narrative with original art is fine; implying endorsement is not.

## 3. Treasury

- Treasury = fee claims + any disclosed allocation proceeds, in the named treasury
  wallet; convert operating funds to SOL/stablecoin on a stated cadence, not by
  surprise token dumps.
- Published budget lines: content/art, community rewards (disclosed, rules posted),
  DexScreener/profile costs, KOL tests (disclosed), legal/tax reserve.
  Suggested reserve: hold back 25–35% of fee income for taxes until filed.
- Weekly public ledger post: fees claimed, sells (if any), spend by line, wallet
  balances. Five minutes with explorer links; it is the cheapest trust asset available.
- Multisig for treasury once balances exceed ~$1k–5k; single-key hot wallet holding
  community funds is a failure mode, not a shortcut. Hardware key for dev wallet;
  never enter seed phrases into terminals/bots.
- Kill rule: if treasury cannot fund day-2 content for 2–4 weeks without selling
  allocation into thin flow, the launch was undercapitalized — wind down honestly
  (post it, keep fees claimable, no silent abandonment/relaunch of the same ticker).

## 4. Audience and callout channels (build before coin)

The coin does not create first-minute flow; distribution does. Sequence over 2–4+ weeks:

1. **Character/meme first:** daily original content (art, clips, running gag) on X +
   Telegram (+ TikTok/IG if visual). No coin mention until there is an audience that
   engages with the meme itself. Metric: repeat commenters and shares, not followers.
2. **Community home:** Telegram group/channel + X community; pinned rules, mod
   coverage, anti-scam pinned CA policy (CA only ever from the official account).
   Internal/external evidence: tokens advertising a Telegram graduated 1.485% vs
   0.166% without in an 832,941-launch study (~9×, weakened out-of-sample) — treat
   as directional: a real TG is the single strongest legitimate correlate.
3. **Commitment test before launch:** poll + waitlist/"launch list" signup; ask for
   intended buy size bands. Count *committed buyers*, apply a haircut (assume
   ≤50% show), compare against the 80/160/336-buyer thresholds above. If short,
   keep building or launch bare as content — do not buy the difference with KOLs.
4. **Callout channels, legitimately:** your own channel is the call. Partner
   communities/callers only with (a) disclosure in the post if paid/gifted/allocated,
   (b) no guaranteed-return language, (c) CA from official source, (d) no
   coordinated buy timing designed to simulate organic demand — a pre-announced
   public launch window everyone can see is fine; a private "buy at T, sell at T+5"
   arrangement is a pump scheme, refuse it.
5. **Launch window:** US daytime/evening (internal data: evening US graduation
   2.5–2.9% vs 1.31% morning spam hour), socials/banner/pinned CA/disclosure post
   ready at minute zero, team present in TG/X replying genuinely for the first hours.
   No comment/favorite bots, no bought followers — fake social proof is both an FTC
   violation and instantly visible to trench filters.
6. **Day-2+ plan (where legit coins live or die):** content calendar, spaces/AMAs,
   meme contests with disclosed prizes from treasury, holder-recognition (not yield),
   collaborations. ~68.7% of tokens last traded on launch day (CoinGecko
   Jan 2024–Jun 2026 via mechanics lane); launch-as-only-event is the default death.

## 5. DexScreener / KOL ROI — spend after proof

Prices checked Nov–Dec 2026: Enhanced Token Info **$299** one-time (was $499);
boosts 10x $99 / 30x $249 / 50x $399 / 100x $899 / 500x $3,999 for 12–24h,
non-refundable; boosts multiply an existing Trending Score, they do not create one.
https://solforger.io/blog/dexscreener-enhanced-token-info/ ;
https://dxttools.trade/dexscreener/paid-services
KOL rate cards 2026: nano (<25k) ~$50–1,500/post, micro ~$500–5,000, 100–500k
~$2,000–25,000; wide variance, agency cards inflate. https://ankhlabs.co/articles/crypto-kol-pricing-in-2026-what-crypto-influencers-really-charge

Break-even volume to recover spend from creator fees alone (cost ÷ fee rate):

| Spend | @0.30% pump curve | @0.95% peak PumpSwap | @1% Bags pool (full capture) | @0.25% Bags deployer-only |
|---|---:|---:|---:|---:|
| Dex info $299 | $99,667 | $31,474 | $29,900 | $119,600 |
| Dex + 10x boost $398 | $132,667 | $41,895 | $39,800 | $159,200 |
| Nano KOL $500 | $166,667 | $52,632 | $50,000 | $200,000 |
| Micro KOL $2,000 | $666,667 | $210,526 | $200,000 | $800,000 |

Rules:
- **$0 paid distribution pre-proof.** Proof = organic volume/holders trending without
  spend (e.g. sustained 24h volume where the break-even table is plausibly reachable
  in days, holder count growing, TG active). Then Dex info first (permanent profile,
  trust table-stakes), boosts only while already trending, KOLs last.
- Hit-rate math forbids front-loading: $400 burned per failed launch needs a 21%
  hit rate at a $1,500 win; $1,000 stack needs 40% — vs 2.22% base graduation.
- KOL terms: cash fee, **#ad disclosure in-post**, vetted history (check their past
  promoted mints' charts and whether they dumped), no unlocked-token payment
  (scheduled dump + undisclosed-allocation risk), post must carry official CA and
  no return promises, keep screenshots/invoice. One nano test with a unique link/
  landing and pre-registered success metric (incremental holders/volume vs baseline
  hours) before any second buy. Most KOL flow sells the same window it buys; price
  that in.
- Never volume bots / wash / comment bots: illegal (below), labeled by terminals,
  and they poison the holder base you need for fee income.

## 6. Tax / legal / platform risk (CA/US) — not advice

- **Securities:** SEC Division of Corporation Finance staff statement Feb 27, 2025:
  typical memecoins (entertainment/social, no yield/rights, no promised managerial
  efforts) generally do not involve securities offers. Limits: staff view, no legal
  force, courts/private plaintiffs not bound; promises of roadmap/buybacks/listings/
  utility or pooled-fund management can pull a token back toward Howey; products
  labeled memecoins to evade law excluded. Keep marketing inside the staff-statement
  fact pattern: no profit promises, no "team will make you money."
  https://www.hellowarrant.com/blog/memecoin-mayhem-the-sec-s-landmark-decision-and-what-it-means-for-crypto-marketing-compliance ;
  https://cryptocited.com/trading/crypto-influencers-paid-promotions/
- **Fraud/manipulation survive regardless:** wire fraud, commodities fraud/
  manipulation, state consumer-protection (CA UCL). Concealed supply + coordinated
  dump, wash volume, fake comments/holders, undisclosed paid promotion are the
  prosecuted fact pattern. FTC Endorsement Guides: disclose material connections
  in-post; Consumer Reviews Rule (Oct 2024) bans fake social indicators. Securities
  Act §17(b) anti-touting (disclose pay + amount) if the token is a security.
- **California DFAL:** licensing live July 1, 2026 for digital-financial-asset
  *businesses* exchanging/transferring/storing for CA residents (DFPI; $50k de-minimis
  exemption in internal research). A one-off personal launch is generally not the
  licensing target; running launches/promotion/treasury-for-others as a business at
  scale changes the analysis — get counsel before scaling or taking others' funds.
  https://dfpi.ca.gov/regulated-industries/digital-financial-assets/digital-financial-assets-law-frequently-asked-questions/digital-financial-assets-law-preparing-for-your-application ;
  https://sutterlegal.com/cryptocurrency-regulations-in-california/
- **Tax:** creator fees = ordinary income at FMV when received/claimable; token
  sales/swaps = property disposals (capital gain/loss, Form 8949); CA taxes gains at
  ordinary rates (top 13.3%). 1099-DA broker reporting phasing in from 2025
  transactions. Serial launching looks like a business: per-wallet/per-launch records
  from day one (date, FMV, fees, costs, sells), tax reserve in treasury, quarterly
  estimates if income materializes.
- **Platform risk:** pump.fun terms prohibit artificial price influence incl.
  pump-and-dump and wash trading, with discretionary restriction/termination;
  GMGN/terminals label dev/bundle/insider wallets and dev rug history on the token
  page. Repeat launching from a transparent wallet decays graduation (4.23%
  first-seen → 0.98% at 21+ priors, internal data) — reputation is the asset; one
  extractive launch permanently reprices every future launch from that identity.
  Also: X/TG account loss (appeal/suspension) can orphan the community — keep an
  owned channel (website + email/list) and backup admins/mods.

## 7. Failure modes

1. **No-flow launch:** ticker + hope, <20 SOL outside net, dies in New Pairs.
   Mitigation: commitment gate (§4.3); bare cost cap.
2. **Paid-distribution bonfire:** Dex/boost/KOL stack on a dead coin; needs 21–40%
   hit rate vs ~2% base. Mitigation: spend-after-proof rules (§5).
3. **Graduation then death:** 8% of measured pump.fun graduates were ≥ graduation
   mcap 24h later, 4% at 7d; median mcap 0.04× graduation at 24h (Dec 2026 study
   above). Mitigation: day-2 content/treasury runway; do not mark paper value as income.
4. **Trust collapse:** undisclosed wallet, broken sell schedule, silent fee claims,
   KOL dump. On-chain permanence makes it provable forever. Mitigation: §2–3 disclosure.
5. **Copycat/impersonation:** same ticker, fake CA in replies/TG. Mitigation: official
   CA pinned everywhere, verified profiles, Dex info, mod sweeps, warn pre-launch.
6. **Meta mistiming / IP:** narrative already dead, or trademark/celebrity likeness
   takedown. Mitigation: original art, launch inside the live window or not at all.
7. **Concentration optics:** even honest coordinated community buys read as bundle/
   insider to filters. Mitigation: public window, no same-block coordination asks,
   accept slower curve progress.
8. **Treasury/key failure:** hot-wallet drain, lost seed, single admin. Mitigation:
   multisig, hardware keys, backups.
9. **Legal/tax surprise:** profit promises in a space, undisclosed paid post, no
   records at filing time. Mitigation: marketing guardrails, disclosure template,
   ledger from day one.
10. **Opportunity cost:** weeks of audience building vs agency/money-loop hours with
    clearer first dollars. This is the binding constraint at Tyler's scale — the
    playbook only wins if the content/community itself is an asset he wants anyway.

## 8. Launch checklist (condensed)

- [ ] Audience gate met (committed buyers ≥ threshold) or launch reclassified as content
- [ ] Pad chosen; fee config screenshotted (Bags: deployer/recipient split verified)
- [ ] Dev + treasury wallets published; allocation % and lock/vest stated
- [ ] Sell/claim transparency policy posted; fee split posted
- [ ] Original name/art; no IP/impersonation; no profit/utility promises anywhere
- [ ] X/TG/site live, pinned CA policy, mods ready, backup admins
- [ ] Disclosure template for any paid/gifted promotion (#ad in-post)
- [ ] Records sheet started (wallets, costs, FMV); tax reserve rule set
- [ ] $0 Dex/KOL until organic proof; break-even volume computed before any spend
- [ ] Day-2–14 content calendar + treasury runway confirmed
