# Memecoin dev operator — forensic blueprint, Dec 20, 2026

**Analysis only.** This maps what one operator did on-chain, how a trader detects it, and where the
legal/manipulation risk sits. It is **not** a replication playbook for disposable-wallet copycat
dumping, and deliberately omits operational how-to for that pattern.

**Evidence labels:** **[PROOF]** = balance deltas / signatures / timestamps read from Solana RPC or
DexScreener aggregates in the source reports. **[INFERENCE]** = interpretation. SOL ≈ $60.27.
Times UTC (PT = UTC−8).

**Sources:** `dev-wallet-HKK9L1-2026-12-20.md`, `dev-wallet2-HiXyMY-2026-12-20.md`,
`dev-cluster-HKK9L1-2026-12-20.md`, `dev-callouts-lane-2026-12-20.md`,
`dev-tools-lane-2026-12-20.md` (same folder). **Gap:** no buyer-wallet forensics report was present
in the folder at write time — buyer composition below rests on DexScreener aggregates + callout-lane
pattern evidence, not per-wallet buyer classification. Wash-trading by linked buyer wallets is
therefore **not excluded**; what is proven is narrower (see §6).

Anchor wallets: `HKK9L1iZepTZZQaXfvZoEPpJC2SeHpJWNAnTKfFGG9Hn` (Satoshi Coin, +57.28 SOL),
`HiXyMYwSdbtwPHf9s6T3QMxhM3vypDSUxPeyDPCZwUjV` (Satoshi is ALIVE, +27.44 SOL, ~3 min earlier batch).

---

## 1. Verdict in one paragraph

**[PROOF]** An industrial, fully automated copycat-launch operation ran ~90-second consolidation
cycles on Dec 20: batches of fresh disposable dev wallets, each funded ~21–22 SOL through fresh
4-signature pass-through funders, each launching one copycat-meta token with a 39–42% initial dev
buy, then selling ~5% of remaining balance per transaction starting 9–11 seconds after launch,
claiming creator fees, sweeping to a fresh collector, merging with the prior cycle, hopping the
total through dozens of one-use wallets, and redistributing into the next batch — no CEX deposit
seen, profits recycled on-chain within ~1 minute. **[PROOF]** The 12 traced launches
(18:22–18:32 UTC) were **all profitable: +291.81 SOL ≈ $17,585 net on 261.79 SOL funded**.
**[INFERENCE]** Buyer flow was terminal/sniper churn ($18–37 average trade, buys≈sells, dead within
the hour), not a callout group: no public callout for any exact mint was found, and 8 identical
HACCURATE copies in 10 minutes all cleared profit — flow buys the ticker/shape in the columns, not
a posted contract. The operator manufactures the momentum signal (40% dev buy → curve progress +
green candle) that sniper presets and terminal filters key on, then ladders out into it.

## 2. Second-by-second cycle timeline (two fully traced launches)

### Launch A — HiXyMY… "Satoshi is ALIVE" (did not graduate) [PROOF]

| Time (UTC) | Δ | Event |
|---|---|---|
| 18:11:13 | −10:00 | Funded +20.9724 SOL from fresh 4-sig pass-through funder |
| 18:21:08 | 0 | CreateV2 + BuyV2 same tx; initial buy −19.4739 SOL = 419.1M tokens = **41.9% supply** |
| 18:21:10 | +2s | 1-lamport dust ping to 19 wallets incl. dev (rotating tool sender) |
| 18:21:17 | +9s | First sell (exactly 5.0% of position) |
| +30s | | Cumulative sell proceeds 6.76 SOL |
| +60s | | Proceeds 38.46 SOL; net vs launch cost +18.98 SOL (crossed ~$1.5k inside ~1 min) |
| 18:22:14 | +66s | 67th/last micro-sell; total proceeds **46.236 SOL**, position fully sold |
| 18:22:37–38 | +~90s | Creator fees claimed +0.677 SOL |
| 18:23:20 | +2:12 | Sweep 48.4123 SOL out (8 wallets → collector, 525.27 SOL in that tx; collector took 936.48 SOL in ~36s total) |
| 18:23:30 | | Collector drained through 8+ single-use hop wallets, same second |

Net: **+27.44 SOL ≈ $1,654**, 2.37× launch spend, ~12 min funding-to-sweep. Curve volume $12,160
(446 buys / 344 sells first hour), FDV ~$1,685 at check, −62.75%/hr. **[PROOF]**

### Launch B — HKK9L1… "Satoshi Coin" (graduated) [PROOF]

| Time (UTC) | Δ | Event |
|---|---|---|
| 17:47:35 | −36:41 | Funded +20.8446 SOL from fresh 4-sig pass-through funder |
| 18:24:16 | 0 | CreateV2 + BuyV2; initial buy −17.6348 SOL = 394.1M tokens = **39.4% supply** |
| 18:24:27 | +11s | First sell |
| 18:24:28 | +12s | 1-lamport dust ping to 19 wallets incl. dev (different sender than A) |
| +30s / +60s / +90s | | Proceeds 10.71 / 33.26 / 66.29 SOL (~$1.5k net crossed ~60–75s) |
| 18:26:28 | +2:12 | ~175th/last micro-sell; total proceeds **69.99 SOL** |
| 18:26:50 | +2:34 | **Graduated** — PumpSwap pair created |
| 18:31–18:34 | | Creator fees claimed **+4.924 SOL** (curve + PumpSwap) |
| 18:34:17 | +10:01 | Sweep 78.1264 SOL into collector consolidation (see §3) |

Net: **+57.28 SOL ≈ $3,453**, 4.25× launch spend. Gross volume ~$45k (curve $14,561, 159 buys/233
sells in ~2.5 min ≈ 1 buy/sec; PumpSwap $30,829, 1,012 buys/745 sells cumulative at check), then
**−94.85%/hr**, FDV ~$1,281. **[PROOF]**

### Batch cycle (12 launches) [PROOF]

- 18:22–18:32 UTC: 12 launches (2× SATOSHI, 8× HACCURATE, DUNEWORM, READ), one per fresh wallet.
- 18:32:43–18:33:04: prior cycle consolidates at HZh2C34D… (511.325 SOL in from 533 sources).
- 18:33:04–18:33:09: ~49 one-use hop wallets in ~3 seconds.
- 18:33:09–18:34:28: collector qztUxFv1… (79-second life, 105 sigs) takes **1,070.93 SOL from 810
  sources** = 511.32 prior cycle + 553.59 from the 12 dev wallets + 2.23 one wallet + ~3.78
  dust/rent reclaim from ~796 wallets (790 sources ≤0.1 SOL).
- 18:34:28: 1,070.92 SOL out → 3 one-use hops same second → JrDLVfuH… redistributes to **199
  destinations** by 18:35:46 (317.74 SOL to one wallet + dozens of 5–29 SOL next-batch fundings +
  ~9.8 SOL program spends). Balance 0. No CEX deposit in traced chain.
- Consolidation cadence ~90s (18:32:43 → 18:34:17 → redistribution 18:34:28).

**[INFERENCE]** Funding-to-launch lag varied (10 min for A, 37 min for B): wallets are pre-funded in
batches and fired when the meta/flow window is chosen, not funded just-in-time per launch.

## 3. Wallet graph — roles and counts [PROOF unless noted]

| Role | Count observed | Fingerprint |
|---|---:|---|
| Dev wallets (traced batch) | 12 (+1 earlier A) | Fresh Dec 20, 1 launch each, 13–188 sigs, end balance 0 |
| Pass-through funders | 12 main + hop chains | Fresh, **exactly ~4 sigs**, pass ~20.4–22.2 SOL, leave 0.0013 SOL |
| Top-up wallets | 11 of 12 | 54–452 sigs, +0.18–0.78 SOL rent/dust reclaim top-ups |
| Dust-ping senders | ≥3 rotating | 1 lamport × 19 wallets/tx at launch+2–12s; 276–488 sigs since Dec 19, do nothing else |
| Collectors | 1 per cycle | Fresh, ~79s life, 105 sigs, ~1,071 SOL throughput, balance 0 |
| Hop wallets | ~49 per consolidation + 8+ per drain | One-use, 2 sigs, same-second chains, swept to zero |
| Dust/rent sources | ~796 per collector | ≤0.1 SOL each (790 of them), 2.64 SOL total — rent reclaim at scale |
| Redistribution destinations | 199 | Next-batch dev/bundle fundings 5–29 SOL + one 317.74 SOL |
| Funder-origin chain (B) | ≥6 hops traced | BB2HmvPW ← 3yKTnyFj ← BtjvvqYv ← 9v2VvdzY ← BphRXzB9 ← 9zDgYwSZ… no CEX reached |

Every traced wallet was created Dec 20 except dust-ping senders (Dec 19). Prior-days linkage is
broken by design: fresh collector per cycle + hop chains. **[PROOF]** Total operator profit today is
larger than +291.81 SOL (prior 511.32 SOL cycle and next batch untraced) but not statable.

## 4. Per-launch economics — all 12 [PROOF]

| Dev wallet | Token | Fund in | Initial buy | Sell proceeds | Sweep | **Net SOL** | Net/fund |
|---|---|---:|---:|---:|---:|---:|---:|
| 8BMMwNqb… | SATOSHI | 21.05 | 17.48 | 77.47 | 81.04 | **+59.99** | 2.85× |
| HKK9L1iZ… | SATOSHI | 20.85 | 17.64 | 69.99 (+4.93 fees) | 78.13 | **+57.28** | 2.75× |
| 9tiEmpv4… | HACCURATE | 21.95 | 19.71 | 60.55 | 62.79 | **+40.84** | 1.86× |
| 5BMhimAZ… | HACCURATE | 22.95 | 19.11 | 56.41 | 60.27 | **+37.31** | 1.63× |
| DYKntpkB… | HACCURATE | 22.68 | 19.10 | 47.89 | 51.47 | **+28.79** | 1.27× |
| 5frfVnXu… | HACCURATE | 22.53 | 19.28 | 36.39 | 39.63 | **+17.11** | 0.76× |
| HWLyrLFw… | DUNEWORM | 21.30 | 19.20 | 30.31 | 32.40 | **+11.11** | 0.52× |
| DDMdBGir… | HACCURATE | 22.07 | 19.42 | 29.55 | 32.19 | **+10.12** | 0.46× |
| 9tFbDPJm… | HACCURATE | 21.26 | 20.04 | 28.75 | 29.96 | **+8.71** | 0.41× |
| 8xpA33U6… | HACCURATE | 21.37 | 19.71 | 27.72 | 29.38 | **+8.01** | 0.37× |
| FzuJAuMp… | HACCURATE | 22.28 | 19.90 | 26.56 | 28.94 | **+6.66** | 0.30× |
| ExYJRkir… | READ | 21.51 | 19.25 | 25.12 | 27.39 | **+5.87** | 0.27× |
| **Total / median** | | **261.79** | 17.5–20.0 | | **553.59** | **+291.81** | median net **14.11**, mean 24.32 |

Plus launch A (earlier batch, not in table): fund 20.97, net +27.44 SOL. Two wallets Tyler spotted
combined +84.72 SOL ≈ $5,107.

Derived **[PROOF arithmetic]**:
- Sweep/funding = **2.11×** per batch; net = **+111% on funded float** in ~10 minutes.
- Initial buys 389–424M tokens = **38.9–42.4% of supply** every time — a script constant
  (~21–22 SOL funding minus reserve), not manual sizing. **[INFERENCE]**
- Sell ladders 13–188 txs/wallet; the two fully traced are geometric ~5%-of-remaining.
- Creator fees are minor vs sell proceeds (0.68 SOL non-graduated, 4.93 graduated) — the money is
  the dev position sold into outside flow, not fees.
- Naive extrapolation (+291.81 SOL/10 min → ~1,751 SOL/hr) is **not** a sustainable rate: it needs
  a live meta + sniper flow + 262 SOL float per batch, and adjacent-cycle P&L is untraced.

## 5. Capital float and recycle velocity [PROOF + INFERENCE]

- **Float per batch:** 261.79 SOL funded (~$15.8k) for 12 parallel launches; ~21–22 SOL per wallet,
  of which 17.5–20.0 SOL is spent on the initial buy. A single launch needs ~21 SOL at risk —
  small-size imitation cannot enter this cohort (see §9).
- **Throughput:** collector moved 1,070.93 SOL in 79 seconds; two collectors consolidated
  936.48 + ~1,071 SOL gross within ~11 minutes (different batches/cycles, overlapping float —
  do not sum as profit).
- **Recycle velocity:** launch → sweep ≤ ~10 min; sweep → next-batch funding ~1 min
  (18:34:28 out, 199 destinations by 18:35:46); consolidation cycles ~90s apart. **[INFERENCE]**
  The same SOL can fund multiple batches per hour, which is why gross consolidated volume
  (~1k SOL/cycle) dwarfs the ~262 SOL batch float.
- **No cash-out observed:** no CEX deposit in any traced chain; profit compounds into float.
  **[INFERENCE]** Cash-out, if any, happens outside the traced window/graph.

## 6. Buyer flow — wash? callouts? [mixed]

**Proven:**
- Dev wallets did **no bundle buys on their own tokens**; dev buy was in the creation tx and sells
  were openly from the dev wallet (both traced launches). **[PROOF]**
- Outside flow was large and fast: launch B 159 curve buys in ~2.5 min; launch A 446 buys first
  hour; a next-cycle HACCURATE showed 2,424 buys / 1,669 sells, $77k volume, −78% within ~11 min.
  Average trade $18–37, buys≈sells. **[PROOF, DexScreener aggregates]**
- No public callout for either known mint found (exact-mint web/X/Telegram search, ~4h post-launch;
  same-day indexing lag weakens this). **[PROOF of search result, not of absence]**

**Inference (callout lane):** flow = Axiom/GMGN/Photon new-pairs → final-stretch → migrated column
churn + auto-sniper presets. Evidence: tiny preset-size trades, buy/sell symmetry, +11s dev sell
into flow that already existed, 8 indiscriminate copies all profitable (a callout concentrates flow
on one mint), no social footprint. A private Telegram callout cannot be excluded but nothing in the
pattern needs one.

**Not proven either way:** whether some "outside" buyers were operator-linked wallets (rat/wash
layer). That requires per-buyer-wallet forensics (funding links to cluster, repeat buyers across the
12, equal-quantity flips) — no such report was in the folder. The 19 dust-pinged wallets per launch
are an unresolved candidate set: their downstream role was not traced. **Do not state "no wash
trading"** — state: no dev-wallet bundle buys; linked-buyer layer unmeasured.

## 7. Meta selection [PROOF + INFERENCE]

| Ticker | Origin | Lag at launch | Result in batch |
|---|---|---|---|
| SATOSHI | Dec 3–5 early-miner moves misread as Satoshi waking; original "Satoshi is ALIVE" $ALIVE Dec 3 17:58 UTC, copycats to 16; Dec 8–14 unmasking saga; Dec 17 Adam Back interview | ~2 weeks primed, topic live Dec 18–20 weekend; Dec 20 viral write-ups postdate launches (19:13+ UTC) | Best 2 of 12 (+59.99, +57.28); A +27.44 earlier |
| HACCURATE ("Highly Accurate") | No external origin found in indexed text; terminal-native or earlier same-day runner, unindexed | Unknown; already churning by 18:22 | 8 copies, +6.66 to +40.84, all profitable |
| DUNEWORM | "Dunesday" Dune/Avengers double opening Dec 18; original graduated Dec 15, 3.4× in 23 min, then dead | 5 days, film weekend | +11.11 (2nd weakest) — cooling meta |
| READ | Not identified | — | +5.87 (weakest) |

**[INFERENCE]** Selection rule visible from outcomes: ticker a terminal trader recognizes on sight
that week (news/meme-primed) or one already churning in the columns; batch copies until flow
decays (SATOSHI > HACCURATE > DUNEWORM > READ ordering matches meta freshness). The operator
harvests recognition; he does not create the narrative and does not need distribution.

## 8. Tool fingerprints vs known tools [INFERENCE throughout; no identity proof]

From `dev-tools-lane-2026-12-20.md` (vendor pages as-read Nov–Dec 2026, prices conflict):

- **Not an off-the-shelf bundler preset:** commercial bundlers (Smithii ≤16 wallets, Vortex ≤20,
  GMGN Cooking dev+12, PumpPortal ≤4, Tazer Multiplier 1–20 copies, etc.) exist to *split* the
  opening buy so no wallet holds a suspicious share. A single dev wallet at 39–42% is the opposite
  configuration.
- **Commodity ingredients, custom combination:** washed multi-hop funding (Vortex Disperse,
  ChainTx Anti-Bubblemap, Vex), dev-only launch (GMGN Cooking, PumpPortal, Tazer dev-only),
  timed/ladder exits (Vortex, VOLBOT), sweep + rent reclaim (VOLBOT, SOLTidy, PumpDev) are all
  sold separately. Two fingerprints match **no** advertised feature: geometric 5%-of-remaining
  sells (price ladders/DCA are fixed-amount or mcap-triggered; %-of-remaining is a balance-reading
  loop) and the 1-lamport ping to exactly 19 wallets.
- **Closest commercial superset:** VortexDeployer (disperse, sells-only timed volume, ladder/DCA,
  presets, API/MCP; 0.8–2%/swap). BullX excluded (trading paused Jun 2026). Photon/CoinFactory are
  category mismatches.
- **Fee-economics tell:** at ~40 SOL round-trip × 12 launches/10 min, a 0.5–2% platform fee would
  be large and visible as transfers to a platform wallet in buy/sell txs. **Decisive unrun check:**
  fee recipient in create/buy/sell transactions across the 12 — absence ⇒ custom/direct program or
  local-mode API. Also unrun: Jito tip/bundle structure, sell-tx template comparison, downstream
  role of the 19 dust recipients, funding-amount jitter pattern.
- **Most consistent explanation [INFERENCE]:** custom automation stack, possibly calling a
  launch/data API (PumpPortal Local, PumpDev, GMGN CLI, Vortex API) for execution.

## 9. Failure / loss cases

- **In the traced batch: none.** Worst wallet ExYJRkir… (READ) still **+5.87 SOL** (+27% on
  funding). All 12 profitable, plus launch A. **[PROOF]**
- **Adjacent cycles: P&L untraced.** Prior cycle consolidated 511.32 SOL and the next batch was
  funded from the 1,070.93 SOL collector, but their funding inputs/losses are not in the graph —
  a losing batch would be invisible in this trace because collectors merge cycles and wallets are
  disposable. **Survivorship warning:** Tyler spotted this operator *because* two launches printed
  $1.5k+ in a minute; the denominator (all batches that day, dead metas, flow droughts) is not
  observed.
- **Base rates from our data** (`memecoin-dev-profit-data-2026-12-20.md`): +25 SOL net in first 60s
  on 0.04–0.13% of launches; median dev net ≈ 0; adjusted mean −0.45 SOL/launch; P(repeat
  ≥+25 SOL | previous ≥+25) 10–29% vs 0.05–0.13% base. Repeatability is an operator-cluster
  signature (capital + automation + meta timing), not a per-launch technique a small dev copies.
- **[INFERENCE] Where this model loses:** meta misread (no sniper flow → 40% position sold into
  own impact), flow decay across copies (visible: +40.84 → +6.66 across HACCURATE sequence),
  graduation failure (fees 0.68 vs 4.93 SOL), and float lockup — 262 SOL/batch exposed for the
  ~10 min cycle. None of those losses appear in this window; that is selection, not immunity.

## 10. Detection — how a trader avoids being the exit liquidity

Signals visible in real time, from the proven fingerprints:

1. **Dev holding 39–42% at launch** with ~18–20 SOL initial buy. Any terminal dev-% screen set
   below ~35% excludes this entire cluster — that is the single cheapest filter. (Our GMGN trench
   work already found concentration caps bind hard on flow; the trade-off is real, but for
   *avoiding this operator* the cap is the point.)
2. **Fresh dev wallet, first launch, funded ~21 SOL minutes earlier** via a pass-through funder;
   dev-launched count = 0/1 is *not* safety here — disposable wallets weaponize the fresh-creator
   signal our data otherwise likes (first-seen creators graduate 4.23% vs 0.98% serial — because
   serial operators rotate).
3. **Copycat ticker**: same name/ticker as a runner from the last hours–2 weeks, multiple identical
   tickers in new-pairs within minutes (8× HACCURATE). Indiscriminate copies = flow harvesting.
4. **Dev sells starting <15s after launch**, many small sells (~5% of remaining, decaying) — check
   dev-sell flags / first-sell time before aping; by +60s this operator had extracted 33–38 SOL.
5. **Manufactured curve progress**: instant deep curve progress/green candle from one wallet, then
   graduation in ~2.5 min followed by −63 to −95%/hr. Fast graduation + huge dev % = migrated-column
   trap, not validation.
6. **Tape shape**: ~$18–37 average trade, buys≈sells, ~1 buy/sec — bot churn, no holder base
   forming. If your entry thesis is "community/callout," this tape refutes it.
7. **Post-hoc cluster tells** (for blacklists): 1-lamport ping to 19 wallets at launch+2–12s,
   4-sig pass-through funder, sweep to fresh collector within ~10 min, wallet abandoned at 0.

## 11. Legal / manipulation risk points

Not legal advice; risk map only (mechanics lane, Dec 20):

- SEC Feb 2025 staff statement: typical memecoins generally not securities — that does **not**
  cover fraud/manipulation. Exposure sits in deceptive conduct: concealed common control
  (disposable wallets presenting as independent fresh devs), copycat tickers trading on another
  token's recognition, manufactured momentum signals aimed at sniper/terminal flow, undisclosed
  paid promotion if any, fake social proof if comment/volume bots are layered (unmeasured here).
- The open dev position/sells cut both ways: no hidden bundle in the dev wallet itself, but the
  *identity rotation* (fresh wallet per launch, hop-chain recycling, no CEX) is the concealment
  layer, and a linked-buyer/rat layer — if the unmeasured buyer forensics found one — would move
  this from aggressive dev-selling toward wash/manipulation territory.
- FTC undisclosed-touting and CA UCL deceptive-promotion exposure if callouts/boosts were paid and
  undisclosed (none found publicly; private groups unsearchable). Creator fees = ordinary income;
  token sales = capital disposals; CA taxes gains as ordinary income. At +291.81 SOL/batch scale,
  tax/record-keeping exposure is material on its own.
- Platform risk: pump.fun/terminal ToS and dev-blacklist systems (ours holds 5,000) — disposable
  rotation is explicitly an evasion of those, which aggravates intent evidence.

## 12. Legitimate transparent-launch contrast

What the same mechanics look like without the deceptive layer, and why economics differ:

- **Identity:** one persistent, disclosed dev wallet; disclosed dev allocation (the pattern lane's
  legit version: transparent 2–5% dev buy, not 40%); no copycat ticker, no wallet rotation.
- **Flow source:** audience built before launch (Telegram-advertising coins graduated ~9× in an
  832k-launch study) instead of manufactured curve progress harvesting sniper presets. Weeks of
  distribution work, not a 90-second cycle.
- **Income:** creator fees (0.30% curve, peak 0.95% PumpSwap) + disclosed allocation held/sold on a
  stated schedule. Fee math: $1,500 needs ~$500k curve volume — fees pay tail-only (median earning
  mint 0.073 SOL, 3.1% of launches earn any; our data). Nobody legitimate clears $1.5k/minute
  repeatedly.
- **Spend discipline:** DexScreener paid/boosts/KOL only after organic proof, disclosed paid posts;
  adding them pre-proof pushes break-even hit rate to 21–40% vs ~2.2% graduation base rate.
- **Honest EV statement:** imitating the observed cohort needs ~21 SOL at risk per launch
  (~262 SOL/batch parallel) and the flow it sells into is other bots; at small size the same
  structure has negative expectancy (mean −0.45 SOL/launch market-wide, before fees). Capital
  preservation rule applies: no live-money version without paper expectancy + Tyler sign-off, and
  the deceptive variant is not on the table at any size.

## 13. Open checks (would tighten proof)

1. Fee recipient in create/buy/sell txs across 12 launches — decisive tool-identity test.
2. Buyer-wallet forensics: repeat buyers across 12, funding links to cluster, rat/wash layer,
   buyer PnL distribution (who paid the +291.81 SOL).
3. Downstream role of 19 dust-ping recipients per launch.
4. Adjacent-cycle P&L: fund inputs for prior 511.32 SOL cycle and next batch — loss denominator.
5. Comment/favorite/boost layer on the 12 mints (purchased social proof?).
6. HACCURATE original runner identification (earlier Dec 20, unindexed).
