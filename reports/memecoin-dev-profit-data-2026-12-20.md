# Memecoin dev profitability — what our data says (2026-12-20)

Lane: DATA — dev/creator wallet economics. Analysis only; no rug/wash/deceptive-bundle playbook.
SOL ≈ **$60** on 2026-12-20 (Finnhub SOL/USDT $59.92, 18:35 UTC), so **$1.5k ≈ 25 SOL net**.

## Verdict
What Tyler watched is real but rare and concentrated: a large initial position sold into
outside buying within ~60s, usually by a repeat/professional dev. Base rate for a random
launch clearing +25 SOL net in the first minute is **~0.04–0.13%** (proxy-dependent, below).
The median dev makes ~0. Repeatability is the tell: after a +25 SOL launch, the same
creator's next launch clears +25 SOL again **10–29%** of the time vs **0.05–0.13%** base —
that is infrastructure/audience/bundle capital, not a technique a first-timer copies.

## 1. Dev net PnL proxy — master tape (Jun 6–Jul 13, 2026)
Method: 758,685 launches with creator, joined to 25.7M non-failed Slinky21 curve trades
(Jun 5–Jul 14) where wallet = creator on own mint. Net = dev sells − dev buys on tape.
Caveats that matter: (a) the creation-tx initial dev buy is largely **absent from the tape**
(median tape buy = 0; only 89,834/758,685 devs show buys >0.01 SOL), so raw net overstates;
(b) adjusting by the launches table's `dev_buy_sol` (n=734,688, median 0.2 SOL, p90 4, p99 15)
likely over-corrects for big buys (field appears capped ~15 SOL; corr with tape buys only 0.05);
(c) tape ends Jul 14 — later sells censored; (d) creator wallet ≠ beneficial owner (alt wallets invisible).
Truth is between the two proxies; both agree on rarity.

| Metric | Raw tape net | Adjusted (minus dev_buy_sol) |
|---|---|---|
| Mean net / launch | +0.98 SOL | **−0.45 SOL** (ex-top1000: −0.49) |
| Median | +0.011 SOL | ~0.000 SOL |
| p90 / p99 / p99.9 | 3.35 / 10.5 / 33.0 SOL | 0.42 / 3.76 / 16.6 SOL |
| % launches net > 0 | 54.4% | 25.7% |
| Launches net ≥ +25 SOL (~$1.5k) | 1,241 (0.164%) | 379 (**0.052%**) |
| …within first 60s | 996 (0.131%) | 295 (**0.040%**) |

- First dev sell: 433,603 launches have one; median **16s** after launch, 77.7% ≤60s,
  96.4% ≤10min. Median mcap at first dev sell **28 SOL** (~$1.7k) — most devs exit tiny.
- The +25 SOL-in-60s cohort (adjusted, n=295): median initial dev buy **15 SOL** (p25 10,
  p75 24.7), median mcap at first sell **124 SOL** (~$7.4k), only 9.5% ever graduate.
  Unadjusted cohort (n=996): median first-sell mcap 89 SOL, 6.8% graduate.
  Translation: clearing $1.5k in a minute empirically needs roughly a **10–25 SOL initial
  position** and outside buying pushing mcap to **~90–125 SOL within the minute**, then
  selling into it. At SOL $130 the same $1.5k is 11.5 SOL — roughly half the position/move.
- Bigger dev buy ⇒ higher tail, worse median: adjusted %≥+25 SOL by dev_buy bucket:
  0 SOL 0.009%, <0.5 ~0%, 0.5–2 0.001%, 2–5 0.009%, 5–10 0.20%, 10+ **1.95%** — but the
  10+ bucket's median adjusted net is **−11.1 SOL** and mean −13.5 SOL. It's a lottery
  ticket bought with size, negative expectancy at the median.
- Per creator (158,725 creators in window): median total net ≈ 0.001 SOL, p90 3.16,
  p99 39.7; only **358 creators (0.23%)** ever had a +25 SOL launch, 103 had ≥2.

## 2. Repeat devs — where the money concentrates
- Astrolabe Nov 17–Dec 18, 2026: 1,411,154 launches, 210,747 creators, 26,017 migrations
  (1.84%). 159,904 creators launched once; 3,617 creators (1.7%) launched 50+ times and
  produced **929,786 launches (66%)**. This is an industrial spam/extraction population.
- Migration rate by creator's prior launches in-window: first-in-window **4.28%**, 1–4 prior
  1.91%, 5–9 1.66%, 10–49 1.63%, 50+ **1.14%**. Repeat launching does NOT raise per-launch
  quality — volume substitutes for it. (Consistent with prior finding: first-seen creators
  graduate ~4.3–4.8% vs ~1.1–1.2% for prior ≥5.)
- Consecutive-launch persistence (master tape): P(next launch ≥+25 SOL | previous ≥+25) =
  **28.7%** raw / **10.2%** adjusted, vs 0.13% / 0.05% after a non-big launch — a ~200x lift.
  P(next net>0 | prev net>0) 79.9% raw / 46.0% adjusted vs 26.1% / 16.3%.
  Tyler seeing it twice in a row is exactly this cluster: same operator, same setup,
  likely same audience/bot flow hitting consecutive launches.

## 3. Bundles / initial position vs outcome (Astrolabe Nov 17–Dec 18)
- bundle_size: 1 on 84.6% of launches, 2–4 on 14.0%, 5–6 on 1.3%. Migration rate:
  size 1 **1.43%**, 2 **4.50%**, 3–4 3.10%, 5–6 **6.01%**.
- Bundled buys as % of supply (bundled_buys token base units / 1e15): median 0.67%, p90 20.8%.
  Migration by bundled share: 0% 0.22%, <1% 1.36%, 1–5% 0.80%, 5–20% 1.16%, 20–50% **4.81%**,
  50%+ **47.1%** (n=9,325). Extreme initial concentration mechanically forces migration —
  and is precisely the pattern that leaves outside buyers holding the exit liquidity.
- Master launches f10 features agree: graduation 0.89% with 0 bundle wallets in first 10
  buys, 1.06% (1–2), 2.79% (3–5), **10.8%** (6+).
- Dev wallet balance at creation vs migration: <0.1 SOL 0.79%, 0.1–1 1.39%, 1–5 1.68%,
  5–20 1.94%, 20–100 3.14%, 100+ 3.31%. Capitalized devs migrate ~4x more — again size/audience.
- Master dev_buy_sol vs graduation (all sources, n=3.36M with field): 0 SOL 0.47%, <0.5 0.88%,
  0.5–2 1.21%, 2–5 1.39%, 5–10 1.90%, 10+ 36.4% (last figure inflated by source mixing;
  Jun–Jul subset: 8.1%). Direction is robust, magnitude at 10+ is not.

## 4. Legitimate creator economics: creator fees
Creator-fee distributions Jul 4–Dec 9, 2026 (mint-attributed `distributeCreatorFees` only;
`collectCreatorFee` rows have empty mint and are excluded — 596k SOL unattributed):
186,766 mints received fees totaling **419,060 SOL** over ~159 days, against ~6.03M launches
in the same window → **~3.1% of launches earn any attributed creator fee**.
Per earning mint: median **0.073 SOL**, p90 1.06, p99 32.2, max 4,460; mean 2.24 SOL.
≥1 SOL: 19,465 mints (0.32% of launches); ≥5 SOL: 6,398; ≥25 SOL (~$1.5k): **2,237 (0.037%)**.
Per receiver wallet (619,093, incl. unattributed): median 0.144 SOL, p99 9.03.
Fees are the legitimate, disclosed lane — and they pay like the rest of this market:
median ~$4, tail-only money, requiring sustained volume/community, not a 60-second exit.

## 5. Survivorship / honest framing
- % of launches that ever clear +25 SOL net for the dev: **0.05–0.16%**. In 60s: 0.04–0.13%.
  Per day at ~44k launches that's ~18–58 such launches market-wide — visible constantly
  on a terminal, which is why it looks common. Denominator is the trick.
- The observed pattern (launch → +$1.5k in ~1min → repeat) matches the concentrated-operator
  cluster: 10–25 SOL initial position, immediate sell into momentum (median first sell 16s
  market-wide), mcap ~90–125 SOL at exit, ~90% never graduate. The profit is outside buyers'
  SOL; when the position is undisclosed/bundled across wallets and marketed as organic,
  that's extraction, and it's the dominant form in this data (66% of launches from 50+-launch
  creators, migration 1.14%).
- Legitimate version of the same economics: disclosed dev buy, disclosed sell schedule,
  creator fees from real volume, community that survives graduation. Its distribution is
  section 4: median 0.073 SOL per earning mint. Nobody legitimate is clearing $1.5k/minute
  repeatedly; the repeatability itself is the extraction signature.
- For Tyler: expected value of imitating the launch side at small size is the adjusted
  column — mean −0.45 SOL/launch, median 0, 0.04% shot at the observed outcome per launch,
  before priority fees, launch costs, and the capital needed (10–25 SOL) to even enter
  the cohort. Capital preservation rule applies: no.

## Methods / files
DuckDB over: astrolabe launches Nov 17–Dec 18 (1,411,154) + migrations (26,017);
creator_fee_distributions Jul 4–Dec 9 (3,396,777 rows); master launches (3,962,308);
Slinky21 trades Jun 5–Jul 14 (25,732,906 non-failed). Dev-launch join subset Jun 6–Jul 13
(758,685 launches, 158,725 creators, 5,090 graduated). SOL $59.92 Dec 20 2026 (Finnhub).
Known limits: initial-buy absence in tape, dev_buy_sol cap/derivation, alt-wallet invisibility,
tape censoring after Jul 14, creator≠owner, fee attribution gaps. No live trades, no spend.
