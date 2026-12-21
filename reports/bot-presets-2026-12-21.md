# Bot preset configs that signal pump.fun buys — 2026-12-21

Analysis only. Question: what preset/filter thresholds do GMGN / Axiom / BullX /
Photon users and external sniper/scanner bots likely key on, how solid is the
evidence for each number, and what launch shape passes or fails each screen?
No manipulation playbook; pass/fail is stated for detection and filter design.

Held sources: `gmgn-overlay/AXIOM-TO-GMGN.md` (live read-backs Dec 10–19),
`goals/strategy-finding-lab/files/trench-{filter-derivation,optimal-filters}-2026-12-19.md`,
`trench-settings-signals-2026-12-10.md`, `research_notes/dev-cluster-buyers-2026-12-20.md`
(on-chain buyer forensics, 12 launches). Web sources at end; most terminal
"preset" numbers online are third-party guides, not vendor defaults — graded below.

## Headline

1. **Terminal filters ≠ auto-buy.** GMGN Trenches / Axiom Pulse / Photon Memescope /
   BullX Pump Vision filters are a *visibility* layer for humans with Quick Buy
   presets; they do not place trades. The automated flow that actually buys in
   slot 0–60s is mostly external snipers/scanners plus terminal Quick Buy clicks.
   Any ranking that treats a filter cap as a bot trigger is wrong.
2. **The binding bot signal is early curve velocity, not cleanliness.** Held
   Dec 20 forensics: a 39–42% dev buy (~18–20 SOL) on a live copycat ticker —
   a shape that fails *every* published dev/top10/bundle cap — still pulled
   863 unique buyers / 636 SOL in 60s, median buy 0.20 SOL, median flip 15s.
   63% of buy SOL arrived at t=11–60s (momentum scanners), only ~3% at slot ≤+5.
   Caps bind human columns; velocity binds bots.
3. **Dev-buy size is non-monotonic across bot classes.** Zero-block snipers want
   a dev-buy *band* (floor for skin-in-game, ceiling vs dump). Momentum
   scanners respond to the mcap/curve jump a large dev buy creates, with no
   observed ceiling in held data. Terminal "clean" filters want dev ≤5–10%.
   These three screens cannot all be satisfied by the same launch shape
   except in a narrow window (below).
4. **Dollar thresholds in guides are SOL-price artifacts.** A pump.fun coin
   starts at ~28 SOL mcap. At SOL $58 that is ~$1.6k; at $130, ~$3.6k.
   Guide floors like "mcap ≥$5–9k, vol ≥$10k" were calibrated at higher SOL
   prices. The SOL-denominated screen is the real one; $ floors must scale.

## Curve math (the ruler every threshold sits on)

Virtual reserves 30 SOL / 1.073B tokens, 793.1M sold on curve, graduation at
~85 SOL net in / ~411 SOL mcap (documented program parameters, multiple
independent derivations agree). Initial dev buy → shape at t=0 (fees ignored):

| Dev buy | % supply | Curve % | Mcap (SOL) | Mcap @$58 | Mcap @$130 |
|---:|---:|---:|---:|---:|---:|
| 0 | 0.0 | 0.0 | 28.0 | $1.6k | $3.6k |
| 0.5 SOL | 1.8 | 2.2 | 28.9 | $1.7k | $3.8k |
| 1.0 | 3.5 | 4.4 | 29.9 | $1.7k | $3.9k |
| 1.5 | 5.1 | 6.4 | 30.8 | $1.8k | $4.0k |
| 3.0 | 9.8 | 12.3 | 33.8 | $2.0k | $4.4k |
| 5.0 | 15.3 | 19.3 | 38.1 | $2.2k | $4.9k |
| 10 | 26.8 | 33.8 | 49.7 | $2.9k | $6.5k |
| 18 | 40.2 | 50.7 | 71.6 | $4.2k | $9.3k |
| 25 | 48.8 | 61.5 | 94.0 | $5.5k | $12.2k |
| 85 (grad) | 79.3 | 100 | 410.8 | $23.8k | $53.4k |

Read-off: dev ≤5% ⟺ dev buy ≤~1.47 SOL; dev ≤10% ⟺ ≤~3.1 SOL;
curve ≥61% (held GMGN Almost split) ⟺ ≥~24 SOL net in; mcap 40–65 SOL
(held Dec 19 New sweet spot) ⟺ ~5.9–15.7 SOL net in.

## Three buyer classes, three clocks

| Class | Timing (held + documented) | What it can see | Size signature |
|---|---|---|---|
| Zero-block snipers | Slot 0 to +2 (~0–0.8s; slot ≈400ms). Dec 20: first outside buy slot +0/+1/+2 on every token, but slot ≤+5 was only 3% of 60s SOL | Create-tx only: dev buy SOL/%, socials in metadata, creator wallet history/age, keyword, launchpad/quote, tip/priority of create tx | Flat preset sizes; one reverse-engineered bot ~1.25 SOL median (weak evidence, below) |
| Momentum scanners | t≈11–60s = 63% of Dec 20 buy SOL; 90% of 5-min buy SOL inside 60s | Velocity: mcap/curve jump, vol, txns, unique buyers, buy share, net buy in first seconds; meta/keyword match | Median 0.20 SOL, p90 0.43, exact sizes 0.01/0.02/0.05/0.10 common; 67% of buyers hit ≥2 of 12 copycats |
| Terminal Quick Buy (human + hotkey) | Seconds–minutes, column-dependent | Full filter set: caps, holders, age, socials, audit toggles | Quick-buy presets 0.1/0.25/0.5/1 SOL typical |

Exit clock matters for signal decay: median first-sell minus first-buy 15s
(p25 7s, p75 29s) in held data; 95% of wallet-token pairs flipped inside
5 min. A shape that only becomes visible at minute 3 has missed the bot bid.

## Ranked thresholds bots/users likely key on

Evidence grades: **A** = vendor-documented default or live read-back in held
reports · **B** = held on-chain / large-sample derivation · **C** = convergent
third-party guide presets (not vendor defaults) · **D** = single-source or
inferred, treat as hypothesis.

### 1. Dev buy in create tx — floor, and (for snipers) ceiling [B/C/D]
- Documented sniper defaults: Reaper Auto Sniper default dev-buy floor **3 SOL**
  (≈9.8% supply, ~12% of launches pass per its UI), preset floors 0.1–5 SOL,
  ceilings 1–20 SOL. SOLTidy sniper default band **0.1–5 SOL** + socials
  required + seen within 8s + no Mayhem. One Kaggle reverse-engineering
  writeup infers a **≥1.5 SOL** floor for a single high-volume bot — grade D:
  claimed PR-AUC 1.0000 on its own feature set is not credible as stated;
  use the threshold only because it sits inside the documented band.
- Pass: dev buy roughly **1.5–5 SOL (5–15% supply)** satisfies sniper floors
  and most ceilings. Fail low: <0.1–0.5 SOL (no skin, most floors reject;
  held data: bundled_buys_count=0 migration 0.05%). Fail high *for snipers
  with ceilings*: >5–20 SOL. But fail-high does **not** fail momentum
  scanners — 18–20 SOL is the held proof they still pile in.
- Tension: the sniper pass band (≥1.5 SOL = ≥5.1%) already breaches the
  common terminal dev cap ≤5%. Only ~1.5 SOL sits on both lines.

### 2. Universe hygiene: non-Mayhem, SOL quote, socials present [A/B]
- Held: Mayhem = ~53% of launches by Dec 10–18, median pool 0.236 SOL;
  no-URL graduation ~0.03%. GMGN/Axiom/Photon all expose launchpad + quote +
  socials toggles; held live config = Pump.fun + SOL only, Original
  Avatar/Socials where flow allows. Sniper docs make ≥1 social (X/TG/web) a
  hard binary filter.
- Pass: standard pump.fun, SOL quote, ≥1 working social, original avatar.
  Fail: Mayhem, alt-quote, no socials — near-zero bot bid regardless of curve.

### 3. Early velocity within an age cap [B]
- Held derivation (New @180–600s): net buy is the strongest single field
  (netbuy ≥$1k @600s: 18.3% graduation precision, 39× lift; all-five activity
  floors 34.3% precision, 27% recall). Optimal-filter pass: mcap band
  **40–65 SOL**, netbuy >0 (2–9 SOL best), TXs ≥20, holders ≥10, vol ≥~17 SOL
  is the knee. Buy/sell ratio ≤0.5 → clean 0.4%; ratio is not a GMGN field,
  proxied by netbuy ≥0 + buys floor.
- Pass shape: reaches ~40+ SOL mcap with positive net buy and double-digit
  unique buyers inside ~1–3 min. Fail: flat curve after 60s, sells ≥ buys,
  or velocity that arrived >10 min ago (cumulative floors + long age cap
  admit moved-then-died coins — the Dec 19 dead-column problem; GMGN has
  **no** 1m/5m vol, price-change, or last-trade-recency field, live-verified).
- Note the asymmetry: activity floors enrich graduation 15–100× and destroy
  entry EV (held, split-half). They predict *bot attention*, not buyer profit.

### 4. Stage bands: Almost / Migrated entry points [A/B/C]
- Almost/Final Stretch: curve **≥60–70%** is the convergent guide line
  (Axiom guides ≥60; held GMGN split New ≤60 / Almost ≥61, duplicates 0);
  holders ≥50–75, vol ≥$5–10k, TXs ≥40–100, age ≤15–25m. Held data: 200 SOL
  mcap ≈29–32% graduation, 300 SOL ≈56%; crowd >250 holders at cross-200 is
  toxic (0% graduate in held subset).
- Migrated: holders ≥100–250, vol ≥$25–50k in guides — but held CORE signal
  is the opposite on volume: mcap **400–500 SOL**, first-60s vol **<100 SOL**,
  buy share ≥0.5, unique ≥50. Guide vol floors select the crowd CORE avoids.
- Pass: fast arrival at curve ≥61% with holders 50–250. Fail: slow drift to
  Almost over hours (stale), or migration with huge first-minute volume
  (dump fuel; vol60 >250 SOL mean <1 in held tape).

### 5. Concentration caps — human visibility, weak bot signal [A/C, B against]
Convergent guide caps (Axiom/GMGN/Photon/BullX guides agree within a band;
no vendor publishes recommended filter values — grade C for numbers, A for
field existence):

| Cap | Strict | Common | Degen/loose |
|---|---:|---:|---:|
| Dev holding | ≤1–5% | ≤5–10% | ≤20% (held live) |
| Top 10 | ≤15–25% | ≤30–35% | ≤40–50% |
| Snipers | ≤5–10% | ≤10–20% | ≤35% |
| Insiders | ≤10–15% | ≤15–25% | ≤35–50% |
| Bundle/bundlers | ≤10–15% | ≤15–25% | ≤30–50% |

- Held live lesson: Axiom-spec caps (top10 30 / dev 5 / snipers 10 /
  insiders 25 / bundle 15) applied to GMGN Dec 10 → 0/0/0 columns; Dec 19
  bisect: wash toggles zero New, caps bind hard at dead-hour flow, final
  live config cleared caps entirely. Held outcome data: cap-pass returns
  *less* than cap-fail for top10/dev/insiders/bundle (they delete funded
  runners; bundle ≥3 at launch graduates more in every recent period);
  only snipers ≤10% helped (+0.02).
- Pass/fail: caps decide whether a *human* sees the coin in a tight column.
  They do not predict scanner flow — Dec 20 shape failed all of them and
  got the largest bot bid in held data. For detection, dev >35% + fresh
  wallet + copycat + dev sell <15s remains the cheapest operator screen.

### 6. Creator history [B, D conflict]
- Held large-sample: first-seen creator graduates 4.3–4.8% vs prior ≥5
  launches 1.1–1.2%; **Dev Launched ≤4** is the strongest missing GMGN filter;
  creator launched <1m ago / ≥10 in 24h halves migration; blacklist exclusion
  replicates (0.41% vs 2.55%).
- Conflicting D-grade claim: the reverse-engineered sniper allegedly prefers
  deployers with 2–15 prior tokens, wallet age ≥12h, rug rate ≤15%. Wallet-age
  and rug-rate gates are plausible sniper features; the 2–15 band contradicts
  held first-seen enrichment and should not be generalized.
- Pass: first-seen or ≤4 prior, funded wallet, no cadence spam. Fail:
  serial launcher (≥5 prior, no migration), blacklisted funder.

### 7. Keyword / meta match [B/C]
- All terminals expose keyword include/exclude; held Dec 20 flow was copycats
  of a live meta (8 identical tickers all drew flow — callouts concentrate on
  one mint, scanners buy the shape). Held metadata dig: most name features
  dead; ticker clone ≤1m is worst for graduation, name==symbol slightly +.
- Pass: ticker/name matches a meta running *now*. Fail: clone of a dead meta
  or ≤1m-old clone (competing copies split the bid).

## Execution presets (documented defaults, grade A unless noted)

These decide fill speed/cost once a human or bot decides to buy; they are not
entry signals, but their defaults explain observed trade sizes and tip levels.

| Platform | Presets | Slippage | Priority fee | Bribe/tip | MEV |
|---|---|---|---|---|---|
| GMGN | P1/P2/P3 per column + Quick Buy amounts | Auto manual; 30–35% auto orders; **50%+ brand-new** (GMGN guidance) | Default **0.006 SOL**; guidance 0.002–0.005 normal, ≥0.006 auto | 0.0001–2 SOL user-set | Anti-MEV needs prio ≥0.002 + tip ≥0.0001; off/reduced/secure |
| Axiom | P1/P2/P3 buy+sell | No official number; guides 15–30% curve, 1–5% liquid (C) | Default **0.001 SOL** | Default **0.001 SOL** | Off / Reduced (Jito) / Secure; Auto Fee / Katana predictive fees |
| Photon | S1/S2/S3 | Guides 10–20% new (C) | User-set; guides 0.0001 normal → 0.005–0.01 snipe (C) | Routing threshold: Fast <0.001 → Jito, above → bloXroute; Secure threshold 0.002 | Smart-MEV Fast/Secure; auto-buy/sell triggers are mcap-%-change per preset |
| BullX Neo | Quick Buy 0.1/0.25/0.5 (C) | Guides 10–15% new, 5–8% established (C) | Default **0.01 SOL** (C) | Default 0.01 + auto-added 0.002 in MEV-Only (C) | MEV-Only = Jito routing. **Trading paused since 2026-06-01** per Aug 2026 update — all BullX numbers are historical |

Held live GMGN presets (tyler's, read-back Dec 19) for scale: P1 slip 5/10%,
prio 0.003, tip 0.001; P2 10/15%, 0.002/0.0005; P3 25/25%, 0.003/0.0003;
all Anti-MEV Secure; TP +30%→50%, +80%→50%, SL −20%→100%. Note these are
far below GMGN's own 50%+ new-token slippage guidance — a fill-rate vs
price-protection trade, not a signal.

Auto-buy triggers that actually exist in terminals: GMGN auto-buy (known CA,
buys when tradable) and migrated-snipe (buys at migration); Photon per-preset
auto-buy/sell on mcap % change; limit/DCA/TP/SL everywhere. None of the four
documents a filter-driven auto-buy ("buy anything passing my trench filters")
— that function lives in external sniper bots (dev-buy band + socials +
keyword, §1–2) and copy-trading (own filter set; held data: copy-trading and
smart-money presence tested negative/avoid OOS).

## Jito bundles, tips, slot timing [A/B/C]

- Bundle = ≤5 txs, same slot, ordered, atomic; only Jito validators land them.
  Jito minimum tip 0.000001 SOL in protocol terms; practical floors:
  terminal bribe defaults 0.001 (Axiom/Photon routing), sniper bid ceilings
  0.00115–0.0028 SOL (Reaper x1–x3, priced against live block), launch-bundle
  tips 0.005 standard / 0.01–0.05 contested / 0.1+ extreme (guide consensus, C).
  PumpDev advertises tip default 0.01–0.03 (held tools lane).
- Slot ≈400ms. Zero-block entry requires bundle/shred-level access; +1 slot
  ≈ +12.5% entry price, +2 slots ≈ +32% in the D-grade replica sim — direction
  is right even if magnitudes are modeled. Held Dec 20: bulk flow at 11–60s
  shows most "bots" are *not* zero-block; they are scanners reacting to prints.
- Bundle shape is itself a filter input: bundle % / bundlers % caps (§5) and
  first-70-buyers sniper panels (GMGN/BullX) classify launch-block buys.
  A large single-wallet dev buy reads as dev %, not bundle % — different cap,
  same concentration; screens that cap only one miss the other.

## Launch-shape pass/fail summary

| Shape | Zero-block snipers | Momentum scanners | Tight terminal column |
|---|---|---|---|
| Dev 0–0.5 SOL, socials, flat curve | Fail (floor) | Fail (no velocity) | Pass caps, fail activity floors → invisible |
| Dev 1.5–3 SOL, socials, first-seen | **Pass** (band) | Weak–moderate (mcap only ~31–34 SOL) | Borderline: dev 5–10% vs ≤5% cap |
| Dev 3–5 SOL + fast unique-buyer inflow | Pass most, fail strict ceilings | **Pass** if netbuy/holders follow in <60s | Fail dev cap; pass degen/loose |
| Dev 10–20 SOL copycat of live meta | Fail ceilings | **Pass — strongest held flow** | Fail every cap; visible only loose/cleared |
| Slow organic: curve 61%+ at 10–25m, holders 50–250 | n/a (late) | Moderate (Almost screens) | **Pass** balanced Almost |
| Migration 400–500 SOL, low vol60, buy share ≥0.5 | Migrated-snipe pass | Pass (CORE shape, held) | Pass; guide vol floors would hide it |
| Mayhem / alt-quote / no socials / serial dev | Fail | Fail | Fail (universe toggles) |

## Caveats

- No vendor publishes recommended filter values; every "best filters" number
  above is guide convergence (C), and guides copy each other. Defaults that
  are documented are execution defaults (fees/tips), not filter defaults.
- BullX figures predate its June 2026 trading pause. Photon docs are largely
  2024-vintage. GMGN/Axiom fields change; held read-backs are Dec 10–19, 2026.
- The single-bot reverse-engineering (Kaggle) is D-grade: perfect discrimination
  claims, one wallet, no held replication. Its dev-buy floor is used only as
  corroboration inside documented bands.
- Held outcome data says passing these screens predicts attention/graduation,
  not buyer EV: New/Almost have no +EV entry subset net of fees in held tests,
  and Dec 20 scanner flow lost −410 SOL aggregate in 5 minutes. Bot presets
  are a flow signal to read, not a strategy to copy.

## Sources

Held: `~/workspace/gmgn-overlay/AXIOM-TO-GMGN.md`;
`~/workspace/goals/strategy-finding-lab/files/trench-filter-derivation-2026-12-19.md`;
`~/workspace/goals/strategy-finding-lab/files/trench-optimal-filters-2026-12-19.md`;
`~/workspace/goals/strategy-finding-lab/files/trench-settings-signals-2026-12-10.md`;
`~/workspace/research_notes/dev-cluster-buyers-2026-12-20.md`;
`~/workspace/research_notes/dev-tools-lane-2026-12-20.md`.

Web (accessed 2026-12-21):
- https://gmgnaiapp.com/guides/gmgn-filters/
- https://gmgnaiapp.com/guides/gmgn-trenches-sniper/
- https://gmgnaiapp.com/guides/how-to-use-gmgn/
- https://gmgnguide.com/guides/trading/gmgn-trenches-sniper
- https://www.axiompro.app/filters/
- https://axiompedia.com/guides/trading/axiom-pulse-filter-presets
- https://solanaguides.com/best-axiom-settings
- https://axiomtradeapp.com/settings/
- https://photonguides.com/guides/trading/photon-memescope-guide
- https://photonguides.com/guides/trading
- https://tradingbotfees.com/blog/photon-sol-fees
- https://coincodecap.com/best-settings-for-bullx-bot
- https://reapersniper.io/docs/auto-sniper
- https://soltidy.com/tools/solana-token-sniper
- https://www.kaggle.com/competitions/solana-sniper-bot-reverse-engineering/writeups/reverse-engineering-on-chain-solana-sniper-bot
- https://www.coinforgesol.fun/docs
- https://www.solz.app/docs/guides/what-is-jito
- https://madeonsol.com/blog/solana-bundling-explained
- https://pumpfyi.com/learn/bonding-curve/
- https://soltidy.com/blog/pump-fun-graduation-explained
