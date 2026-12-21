# Memecoin dev patterns — what gets outside volume in minute one
2026-12-20. Lane: PATTERN. Analysis + legitimate community-launch factors only.

## Data
- Fresh own query: Astrolabe launches Dec 10–18, 2026 (470,901) joined to migrations;
  creator/symbol/name prior counts from Nov 17–Dec 18 window (1.41M launches).
  Standard = non-mayhem, SOL-quote: **n=162,106, graduation 2.218%**.
- Prior: trench derivation/optimal reports Dec 19 (master Jun–Jul stage features,
  687k non-mayhem; recent cohort Nov 17–Dec 18), memecoin topic file.
- Caveat: socials/image quality are NOT in held launch data (`url` = metadata URI).
  Anything on socials below is prior-report/GMGN-field level, not fresh-measured.

## Base rates (the denominator Tyler didn't see)
- All launches Dec 10–18: graduation **1.57%** (7,406/470,901).
- Standard SOL-quote: **2.22%**. Mayhem SOL-quote: 1.21% (249,127 launches, 53% of flow).
  Non-SOL quotes: 0.2–0.9% — universe hygiene is the biggest free win.
- 62% of graduations happen ≤5m, 72% ≤10m. So P(graduate ≤5m) ≈ **1.4%** unconditional.
- P(dev nets +$1.5k inside ~1 minute): **estimate <1% unconditional** (subset of
  fast graduations / large early net-buy; netbuy ≥$1k by 600s passes only 0.8% of
  launches at 18.3% precision, master data). Two in a row at random ≈ 0.01–0.05%.
  **Inference:** a repeat operator is not drawing from the base rate — he brings
  distribution, capital, or coordinated buyers. That is the pattern, not the ticker.

## What distinguishes launches that get outside volume

### 1. Dev capital / initial buy present — strongest launch-observable split (fresh)
Creator wallet balance at launch (std SOL, Dec 10–18):
| dev_balance | n | grad% |
|---|---|---|
| <1 SOL | 62,589 | **0.46%** |
| 1–10 SOL | 48,028 | 1.29% |
| 10+ SOL (median ~47 SOL) | 51,290 | **5.24%** |
No/near-no dev initial buy (bundled_buys = 0): grad **0.07%** (n=31,276) vs
large initial buy present: **2.84%** (n=125,601). A launch with no skin in the
curve essentially never graduates. Capital in the wallet = 11x the grad rate of
an empty wallet. (Correlation: funded wallet also proxies operator experience/
audience; not proof the buy itself causes outside flow.)

### 2. Fresh creator wallet, not a serial launcher (fresh, matches prior)
Creator prior launches in-window: first-seen **4.23%** (n=54,516) · 1–4: 1.64% ·
5–20: 1.22% · 21+: **0.98%** (n=54,834). Prior periods: first-seen 4.3–4.8% vs
prior ≥5 at 1.1–1.2%, stable. Serial dev wallets are a negative signal — repeat
operators rotate to fresh wallets (inference consistent with the split).
Blacklist evidence: 5,000 zero-graduation devs migrate 0.42% vs 2.03% others.

### 3. Riding a live meta beats novel (fresh)
Symbol seen before in-window: novel **1.08%** (n=47,443) · 1–5 prior: 2.35% ·
6–50: 2.74% · 51+: **2.92%**. Name: novel 1.21% · 1–5: 2.16% · 6+: **3.42%**.
Top graduating symbols Dec 10–18 (n≥200): AMC 11.8%, Starknet 10.2%, Doomsday
10.0%, Fight 9.8%, Anthropic 9.6% (n=604), Claude AI 8.7%, Santa 6.5% —
i.e. whatever narrative is already moving that week. Copycat/meta-riding is
~2.7x novel-name graduation. Short names/tickers also skew better (name ≤4
chars 2.93%, symbol 3 chars 3.22%, symbol 1 char 0.79%) — likely meta proxy,
not a naming trick.
Legitimate read: launch into an existing conversation/community that already
exists; a name nobody is searching for starts at ~1%.

### 4. Coordinated first buys / bundle present (fresh + prior)
bundle_size 0–1: **1.58%** (n=123,006) · =2: **5.62%** (n=13,741) · 3–5: 3.47% ·
6–10: 4.38%. Prior: bundle ≥3 grad 3.5–5.1% every period; concentration
(top10/dev/sniper share high) marks funded runners at discovery, caps delete
them. Interpretation, labeled: launches where multiple wallets buy in the
launch bundle graduate 2–3.5x. That signature = pre-arranged buyers (team/
community/call group) or one operator across wallets — data cannot separate
legit community coordination from one-actor bundles. Either way, outside
volume in minute one is usually arranged before launch, not discovered after.

### 5. First-minutes flow thresholds (prior stage data)
- Net buy ≥$1k by ~600s: pass 0.8%, precision **18.3%**, 39x lift, 30% recall —
  strongest single field. Netbuy ≤0 at 180s: clean ~1–2%; netbuy 2–5 SOL:
  clean 25.2%. Positive early net-buy IS the event; everything else is proxy.
- Buy/sell ratio ≤0.5: clean 0.4%, rug 98%. Ratio 1–1.5: clean 12.3%.
- Unique traders carry post-grad edge (CORE: uniq60 ≥50, buy share ≥0.5,
  first-60s vol <100 SOL); for graduation, holders/uniq ≥15 = 2.9x lift.
- Too much early volume is also bad post-grad: vol60 ≥50 SOL → moving 23.5%/
  rug 53.3% vs <50 SOL better. A minute-one vertical that is one wallet is
  dump fuel; breadth (many unique buyers, moderate vol) is the healthy shape.

### 6. Metadata present; socials unmeasured here
No-URL launches grad **0.03%** (all launches, prior). Fresh: metadata URI
present on ~99.96% of std launches (ipfs 2.37% vs other-host 2.02% — small).
Original avatar/socials toggles were kept in trench config from prior digs,
but held data cannot price socials. Do not claim a socials effect size.

### 7. Timing (fresh, weak)
Hour UTC grad%: 00–04 UTC (4–8pm PT) **2.5–2.9%** vs 16 UTC (8am PT) **1.31%**
on the day's highest launch count (14,126 vs ~4–7k/hr overnight) — spam-hour
dilution. Evening US hours ≈ 2x the morning spam hour. Day-of-week in a
9-day window is confounded; no claim.

## Best observable combo still fails 95% of the time
Metadata + bundle ≥3 + creator prior ≤4: **4.80%** grad (n=12,029) vs
metadata, no bundle, serial creator: **0.81%** (n=67,332). Even stacking every
launch-observable positive gets ~1-in-20 graduation, and graduation ≠ dev
+$1.5k in a minute. The residual is distribution the chain data only sees
after it buys.

## What the repeat operator Tyler watched likely had (inference vs proof)
- **Proof-level signatures in data:** funded dev wallet (10+ SOL → 5.24%),
  fresh creator wallet (4.23%), bundle/coordinated first buys (5.62% at
  size 2), meta name already moving (2.9–3.4%, top metas 6–12%).
- **Inference:** an audience or call group that buys on post, and/or his own
  capital across wallets seeding the curve so scanners/trenches surface it,
  then outside momentum flow pays the exit. Twice in a row at <1% base rate
  is not luck; it is brought flow. Whether that flow is a real community or
  manufactured cannot be told from launch data alone — and the manufactured
  version is exactly the deceptive-manipulation lane excluded here.
- **Legitimate version of the same pattern:** build/join the community first,
  launch into a live meta with real socials, seed with disclosed dev buy,
  coordinate a genuine community launch window (evening US), fresh wallet
  hygiene, and expect ~5% graduation even doing everything right. The
  profitable dev technique is distribution-before-launch; the coin is the
  last step, not the first.

## Numbers to quote
Base 2.22% grad (std SOL) · 1.57% all · mayhem 53% of flow at 1.21% ·
dev wallet 10+ SOL 5.24% vs <1 SOL 0.46% · no dev buy 0.07% · first-seen
creator 4.23% vs 21+ priors 0.98% · bundle=2 5.62% vs 0–1 1.58% ·
meta symbol 51+ priors 2.92% vs novel 1.08% · netbuy ≥$1k 18.3% precision
39x lift · best combo 4.80% · P(+$1.5k in ~1m) est. <1% unconditional.
