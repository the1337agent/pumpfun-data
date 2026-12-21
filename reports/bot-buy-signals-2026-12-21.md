# What signals bots to buy pump.fun launches — 2026-12-21

Analysis/paper only. No live launches/trades, no manipulation playbook. Tyler has
operator-scale capital (~262 SOL batch float reference); capital math below is
for risk sizing and legitimate disclosed-launch design, not a replication recipe.

Companions: `bot-presets-2026-12-21.md` (terminal/sniper preset thresholds,
evidence-graded), `bot-signals-unknowns-2026-12-21.md` (unknown-unknowns sweep),
Dec 20 dev-cluster buyer forensics + memecoin-dev reports.

## Answer in one paragraph

Bots do not buy "a good coin." Three buyer classes run three clocks:
zero-block snipers read the create tx (dev buy band, socials, creator history,
keyword, non-Mayhem/SOL quote) in slot 0–2; momentum scanners read **early
curve velocity** — net buy, unique buyers, tx count, mcap jump in the first
2–10 seconds — and deliver the bulk at t=11–60s (63% of buy SOL in the Dec 20
cluster, 863 buyers/636 SOL/60s on a shape that failed every cleanliness cap);
terminal Quick Buy humans read filter columns (caps, holders, age) seconds to
minutes later. Velocity binds bots, caps bind humans. The signal is mostly
**manufactured shape + live meta**, not fundamentals: median bot buy 0.20 SOL,
median flip 15s, aggregate buyer PnL −410 SOL/5min in the traced cluster.
Passing bot screens predicts attention, not buyer EV — buyers lose.

## Fresh quantification (held tape, this run)

### A. Master tape Jun 5–Jul 14 2026, all 796,944 slinky21 launches
Outside flow = non-creator curve trades, failed/suspect excluded. Base:
graduation 0.71%, mean outside buy 0–60s 2.48 SOL, median 0, P(outside buy60
≥10 SOL) 6.8%, ≥25 SOL 2.5%, P(buy 11–60s ≥10 SOL) 4.0%. 58.9% of first-minute
buy SOL arrives after t=10s; 61–300s adds only 0.41× the first minute. Signal
window is ~60 seconds, then decay.

Dev buy size → outside inflow 11–60s (mean SOL / P(buy60≥10) / graduation):
| Dev buy | n | Mean buy 11–60 | P(≥10 SOL 60s) | Grad |
|---|---:|---:|---:|---:|
| 0 | 110,080 | 0.24 | 1.0% | 0.12% |
| <0.5 | 351,316 | 0.52 | 1.7% | 0.80% |
| 0.5–1 | 75,124 | 1.61 | 7.5% | 0.51% |
| 1–2 | 67,777 | 2.29 | 11.9% | 0.45% |
| 2–5 | 114,548 | 4.16 | 21.0% | 0.45% |
| 5–10 | 37,126 | 3.84 | 20.9% | 0.66% |
| 10+ | 15,352 | 4.01 | 11.5% | 8.04% |

Dev share: <2% → P(≥10) 1.7%; 5–10% → 20.2%; 10–20% → 21.8% (peak);
20–35% → 18.2%; 35%+ → 11.0% but graduation 14.6% (mechanical: dev buy itself
nearly fills curve; outside inflow needed is small, and many such graduations
have little outside curve flow — linkage/selection caveat). **Bot inflow is
non-monotonic: sweet spot dev buy ~2–10 SOL / share 5–20%.** Bigger buys stop
adding outside flow; they substitute for it. That is the single most useful
capital fact: past ~10 SOL initial, extra dev capital buys curve position,
not bot attention.

First outside buy timing: ≤2s → P(buy60≥10) 25–28%; 2–5s 23.2%; 5–10s 9.0%;
10–60s 2.1%; none in 300s (355k launches) graduation 0.49%. Snipers present
in first 2 seconds is a strong revealed-preference signal — someone programmed
this shape/meta in advance.

### B. Hazard thresholds: features at t≤10s → inflow 11–60s ≥10 SOL (base 4.0%)
| Rule (t≤10s unless noted) | n pass | Precision | Recall | Mean buy 11–60 |
|---|---:|---:|---:|---:|
| Net buy ≥2 SOL | 50,310 | 34.4% | 53.8% | 11.4 |
| Net buy ≥5 SOL | 25,559 | 42.4% | 33.7% | 14.9 |
| Unique buyers ≥5 | 82,618 | 29.0% | 74.6% | 9.4 |
| Unique buyers ≥10 | 46,311 | 38.4% | 55.2% | 12.6 |
| Unique buyers ≥20 | 19,289 | 46.6% | 27.9% | 17.3 |
| Mcap 40–150 SOL | 129,531 | 20.4% | 82.2% | 6.5 |
| Net ≥2 & uniq ≥5 | 40,957 | 39.8% | 50.8% | 13.1 |
| Net5s ≥1 & uniq5s ≥3 | 35,847 | 31.0% | 34.6% | 10.4 |
| Buy SOL 0–2s ≥2 | 9,946 | 26.7% | 8.3% | 9.2 |
| Dev buy 2–10 SOL (t=0) | 152,944 | 11.9% | 56.8% | 4.1 |
| Dev share 5–20% (t=0) | 168,814 | 11.9% | 62.7% | 4.0 |

Gradients: net10 ≤0 → P(inflow≥10) 1.5%, mean 0.6 SOL; net10 2–5 → 26.2%,
mean 7.7; net10 10+ → 46.4%, mean 19.9. Unique10: 0 → 0.5%; 5–9 → 17.1%;
20–49 → 44.7%; 50+ → 63.3% (mean inflow 35.6 SOL). Buy/sell ratio10 peak
2–5 (25.5%); ratio <0.5 → 5.9%; no-sell is weak (2.2%, mostly dead coins).
Mcap10: <40 SOL → 1.6%; 40–60 → 15.6%; 60–100 → 27.7%; 100–150 → 33.4%;
250+ → 15.9% inflow but 42% graduation (already nearly there). **Breadth
(unique buyers) beats size; net buy beats gross; mcap band 40–150 SOL is the
scanner visibility window.** Curve-% field in master tape is unreliable
(scale artifact) — not used.

Correlation vs manufacture: net/unique at t≤10 partly *is* the same bot flow
continuing (autocorrelation), not an exogenous trigger. The exogenous t=0
signals are dev buy/share, bundle, meta, creator history, universe hygiene —
precision only ~12% for inflow≥10. Everything stronger is flow predicting
flow. Anyone selling a "trigger" above ~15% precision at t=0 is selling
lookahead.

### C. December 2026 cohort (Astrolabe Dec 10–18, standard SOL non-Mayhem n=162,106, grad 2.22%)
Bundle share (bundled buys / supply): 0 → grad 0.07%; <2% 0.17%; 2–5% 0.74%;
5–10% 1.14%; 10–20% 1.77%; 20–35% 3.52%; **35%+ 16.07%** (n=12,631).
Bundle size: 1 → 1.58%; 2 → 5.62%; 3 → 3.79%; 4 → 2.87%; 5 → 5.06%.
Dev wallet balance: <1 SOL 0.46%; 1–10 1.29%; 10–25 3.03%; 25–50 4.78%;
50+ 6.81%. Creator priors: 0 → 4.09%; 1–4 1.54%; 5–20 1.23%; 21+ 0.99%.
Symbol priors: 0 → 1.14%; 1–5 2.51%; 6–50 2.73%; 51+ 3.07%.
Combo bundle-share 5–35% + creator priors ≤4 + symbol priors ≥6: grad 4.24%
(n=12,354) — still fails 96%. The 35%+ bundle-share graduation rate is
largely mechanical curve-filling, not bot love: at 40% supply the curve is
~51% depleted before any outsider buys.

### D. Dec 20 cluster buyer cohort (863 buyers, 12 launches)
Slot ≤+5 sniping = 3% of 60s SOL; t=11–60s = 63%. Median buy 0.20 SOL, p90
0.43, exact sizes 0.01/0.02/0.05/0.10. 67% of buyers hit ≥2 of 12 tokens.
95% flip inside 5 min, median hold-to-first-sell 15s. 80% of sell proceeds
exit via multi-signer fleet batch txs. No wash/rat layer detected; no winner
tail (top wallet +0.61 SOL total). Flow: momentum scanners 55–65%, snipers
15–25%, fleets ~15% of buys, humans <5%.

## Ranked signals (effect, evidence, capital to fake/earn it)
1. **Early net buy + unique-buyer breadth (t≤10s)** — strongest hazard
   (precision 35–47%, recall 28–75%). Earned by real community flow;
   faking it is wash/manufactured flow (excluded lane, legal risk).
2. **Dev buy 2–10 SOL / 5–20% share at t=0** — P(inflow≥10) ~21% vs 1–2%
   below 0.5 SOL. Capital: 2–10 SOL at risk/launch. Past 10 SOL, inflow flat.
3. **Live meta / symbol reuse** — grad 3.07% (51+ priors) vs 1.14% novel;
   top metas 6–12%. Free, but copycat saturation decays it (see unknowns).
4. **Fresh creator wallet** — 4.09% vs 0.99% serial. Free hygiene; rotation
   to evade history is the manipulation pattern, not a legit tactic.
5. **Bundle/coordinated first buys** — size 2 grad 5.62% vs 1.58% solo.
   Legit version = genuine community launch window; one-actor bundles =
   concealed concentration.
6. **Universe hygiene** — non-Mayhem, SOL quote, metadata/socials present.
   No-URL grad ~0.03%; Mayhem 1.21% vs standard 2.22%; non-SOL 0.2–0.9%.
7. **Mcap visibility band 40–150 SOL by t=10s** — scanner window, recall 82%.
8. **Funded dev wallet (10+ SOL balance)** — grad 3.0–6.8% vs 0.46% empty.
   Proxies operator experience/audience, not just buy size.
9. **Timing** — weak: master tape inflow peaks 10–14 UTC, Dec cohort grad
   peaks 00–04 UTC (4–8pm PT) 2.5–2.9% vs 16 UTC spam hour 1.31%. Regime/
   era dependent; do not overfit.
10. **Cleanliness caps (dev ≤5–10%, top10 ≤30–35%, bundle ≤15–25%)** — bind
    terminal humans, not bots. Cap-fail shapes pulled the largest bot flow
    observed. Passing caps predicts human visibility, not bot inflow.

Negative results: buy/sell ratio alone weak/non-monotonic; no-sell ≠ strength;
gross volume without breadth = dump fuel (vol60 ≥50 SOL post-grad rug 53%);
socials/image effect size unmeasured in held data (metadata URI only);
curve-% field unreliable; dollar thresholds in guides are SOL-price artifacts.

## Capital scenarios (Tyler scale)
- **Disclosed legit launch:** dev buy 2–5% (0.6–1.5 SOL) + audience. Bot
  inflow expectation low (P(≥10 SOL) ~2–8% by dev size alone); income =
  creator fees (median 0.073 SOL/earning mint) + disclosed allocation.
  EV negative without audience (prior: −0.38 SOL/launch legit).
- **Operator float 262 SOL / 12 launches (~22 SOL each):** observed cluster
  net +291.81 SOL/batch, but that required 39–42% concealed concentration,
  disposable wallets, scripted ladder into bot flow — manipulation pattern,
  excluded. Capital does not fix legality; it scales exposure.
- **Capital as signal only:** 2–10 SOL dev buy captures ~all the bot-inflow
  benefit (21% vs 11.5% at 10+). Deploying 20 SOL/launch buys curve
  position and graduation mechanics, not attention. Risk per launch if flow
  fails: dev position illiquid, median dev net ~0, adjusted mean −0.45
  SOL/launch market-wide; large-buy cohort losses are fat-tailed.
- **Detection/avoidance (defensive, immediate value):** dev >35% + fresh
  wallet + copycat + dev sell <15s = do not buy. Net10 ≤0 or uniq10 =0 →
  inflow≥10 probability ≤1.5%. These filters protect Tyler's manual trading
  today; GMGN trenches still don't cap dev holding %.

## Risks / unknowns
Era drift (Jun–Jul master vs Dec cohort base rates differ 0.71% vs 2.22%
graduation — regime, mayhem mix, SOL price); bundle wallets contaminate
"outside flow" (non-creator ≠ independent); unique counts across day-files
approximated by max (midnight-spanning mints); socials/image/holder-shape
not in held launch data; preset numbers mostly guide-convergent, not vendor
defaults. See unknowns companion for fleet fingerprints, Jito/tips, MEV,
failed-tx layer, meta lifecycle, launch-density competition.

## Unknown-unknowns additions (fresh Dec 10–18 queries, companion file)
- **Competing launch density:** grad ≤24h 2.14% at <20 launches/min → 0.73%
  at 65+/min (~2.9x monotone); ex-ante prior-10-min density <200 → 1.85% vs
  500+ → 1.13%. Survives saturation stratification at reduced size; partly
  spam composition (Dec 15 novel-symbol burst). State variable, not selector.
- **Symbol saturation inverted-U (all launches):** peak 10–19 priors 2.12%,
  50+ falls to 1.34%; same-symbol prior-24h peak 4–9 (2.15%), 25+ → 1.30%;
  time since last same-symbol peak 6–24h (2.49%), <5m clone cadence 1.48%.
  Standard universe does not turn down (51+ priors 2.97%) — downturn is
  mayhem/clone-spam composition.
- **Name/ticker:** ≤3-char names grad 2.17% (std 3.25%), 7–10 trough 1.35%;
  3-char symbols 1.93%. Meta proxy, not naming trick.
- **Hour:** best 00–09 UTC, worst 16 UTC (0.997% all / 1.22% std) = spam
  issuance peak, density wearing a clock. Day-of-week: no claim (9 days).
- **Unmeasurable in held data:** wallet-age/funding graph at scale, image/
  social content, failed-tx/no-transfer share of TX counts, MEV/sandwich
  incidence, SOL-price regime series. Fee/speed corrections are tiny
  (+0.0005x fees, +0.004–0.020x faster exits) vs expectancy gaps +0.09–0.26x.
- **Inverse rule:** every graduation predictor is an avoid marker for
  followers (bundle-following EV 0.36–0.79x). Bots buying ≠ buyers profiting.
