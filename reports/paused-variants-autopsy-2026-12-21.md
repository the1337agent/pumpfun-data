# Paused variants autopsy — C_entry350-500 and quick2x_B (2026-12-21)

Paper analysis only. No live orders, no parameter changes, neither variant un-paused.
Both remain paused in engine state at writing: C (rolling-200 clean realistic
mean **0.9229x**, paused Dec 20 15:50 PT) and quick2x_B (rolling-100 clean
realistic mean **0.7221x** at pause, Dec 20 17:07 PT; the ledger has since
recorded closes already in flight, rolling-100 now 0.7394x — still ≤1.0).

## Verdicts up front

- **C_entry350-500: dead edge (as executed).** Live clean mean 0.9176x,
  ex-top3 0.9062x, n=330, negative every active day and in both trial and
  pre-trial windows. The Dec 8–9 modelled retest (1.0871x, ex-top3 1.0755x)
  used tick fills at the crossing trade; the Dec 19 paper-method audit shows
  filling at that tick is physically impossible in rugs and realistic speed
  recovers only +0.015x for C. The gap is exit fills in rugs plus costs, not
  the Dec 4 fee change and not measurable entry-latency decay.
- **quick2x_B: dead edge (as executed), worse.** Live clean mean 0.7930x,
  ex-top3 0.7715x, n=188, versus modelled test 1.170x / ex-top3 1.157x
  (Dec 6–9). Stop fills median 0.639× the 0.7x trigger level — the modelled
  exact-multiple stop is the main fiction. No fill-latency field exists in
  its ledger, so latency decay is **insufficient data** as a sub-question;
  the entry-age proxy shows no monotone latency gradient that rescues it.

Neither verdict is "regime change" as primary cause: both were already
below 1.0x on their first live days (Dec 11: C 0.9080x, B 0.7326x), before
any later regime could be blamed, and the modelled windows that passed
(Dec 6–9 / Dec 8–9) are *after* Dec 4.

## Data and definitions

- Ledgers: `hidden_files/paper-trading/ledger.jsonl` (C) and
  `ledger_quick2x.jsonl` (B), read 2026-12-21.
- **Clean** = `gap_affected == false` (feed-gap-flagged closes excluded,
  matching kill-criteria accounting). C: 411 closes total, 330 clean,
  10 gap-flagged, 71 early closes with no gap field (excluded from clean,
  counted here, not estimated). B: 201 total, 188 clean, 0 gap-flagged,
  13 with no gap field.
- Realistic multiple = engine's fully-loaded figure (GMGN 1%/side, modeled
  pool impact incl. 1.235% pool fee, priority, failed-tx allowance).
  Raw multiples (0.3%/side, no slippage) for reference: C clean raw mean
  0.9749x, B clean raw mean 0.8425x — **both below 1.0x before realistic
  costs**, so cost modeling alone cannot explain either pause.
- Live windows: C closes Dec 11–20 UTC (paused Dec 13–18, fair-trial unpause
  Dec 19 09:39 PT); B closes Dec 11–21 UTC (same pause pattern). Fair trial
  runs to Jan 2, 2027 04:36 PT; keep rule ex-top3 >1.0x at n≥200.

## December 4 fee-change split (hypothesis test)

The Dec 4 change is pump.fun's **Block0 fee**: 1% on bonding-curve trades
in a coin's creation block, creator exempt (verified in the Dec 21
fee-corrected report against pump.fun's official fees page).

| Variant | Live closes before Dec 4 | Live closes on/after Dec 4 (clean) |
|---|---|---|
| C | **n=0** — live paper started Dec 11 | n=330, mean 0.9176x, ex-top3 0.9062x, median 0.7433x |
| quick2x_B | **n=0** — live paper started Dec 11 | n=188, mean 0.7930x, ex-top3 0.7715x, median 0.6037x |

There is no pre-Dec-4 live sample; the split cannot be estimated from live
data and no values are invented for it. The hypothesis is instead tested
mechanically and against the modelled tape:

1. **Mechanism:** C enters ≥77s post-migration on PumpSwap — Block0 never
   applies to any leg (0 trades affected, per fee-corrected report). B
   enters ~60s after creation on the curve and exits minutes later — no
   leg is in the creation block either. Block0 cannot directly tax either
   variant's fills.
2. **Modelled tape after Dec 4 still passed:** C Dec 8–9 retest 1.0871x;
   B Dec 6–9 test 1.170x. If the fee change had killed the edge, the
   post-change modelled windows would not have printed those numbers.
3. **Live was negative from day one** (Dec 11), a week after the change,
   with no pre-change live baseline showing a drop.

Conclusion: Dec 4 fee change is **rejected as the cause** for both. An
indirect regime effect (sniper behavior shifting after Block0) cannot be
excluded from these data, but it is not needed to explain the gap — fill
mechanics already do (below).

## Fill-latency split

### C — latency_shadow coverage 330/330 clean (0 missing)

`latency_shadow` records signal→next-poll drift, not an actual fill; paper
books entry at the signal tick with zero delay, so this measures how stale
the booked entry price is. Median dt 4.85s (p25 3.82s, p75 5.88s; one
577.7s outlier). All 411 closes: 374 have the field, 37 missing (early
rows, excluded from clean anyway).

| Entry dt bucket | n | mean | ex-top3 | median | missing |
|---|---|---|---|---|---|
| <3.5s | 32 | 0.8665x | 0.8039x | 0.9976x | 0 |
| 3.5–4.5s | 104 | 0.9081x | 0.8785x | 0.7412x | 0 |
| 4.5–5.5s | 66 | 0.8840x | 0.8436x | 0.7251x | 0 |
| ≥5.5s | 128 | 0.9555x | 0.9397x | 0.9606x | 0 |
| ≤5s combined | 178 | 0.9206x | 0.9005x | 0.7470x | 0 |
| >5s combined | 152 | 0.9141x | 0.9000x | 0.7337x | 0 |

No latency gradient: slowest bucket is not worse; ≤5s vs >5s ex-top3 is
identical (0.9005 vs 0.9000). Entry drift split agrees — drift 0–5% is the
best bucket (0.9321x, n=198), negative drift 0.9052x (n=103), drift 5–15%
0.8133x (n=24, small n). **Latency decay: not supported for C entry.**
Exit latency is the real cost, and it is mostly uncontestable: paper-method
audit (Dec 19) decomposes C's stop gap-through as 26% instantaneous
crossing dump + 58% same/next-slot cascade + 15% poll residual; +0.5–1.0s
exit counterfactual lifts C ex-top3 only 0.879→0.894x on the covered
window. C stop fills: median 0.834× the 0.8x trigger level, mean 0.594×
(n=195 clean stops) — the mean is dragged by near-zero rug fills.

### quick2x_B — no fill-latency field (188/188 clean missing)

The quick2x ledger records no latency or drift field; coverage is 0/188
clean (0/201 total). Missing values are reported, not estimated. The only
timing proxy is entry age (signal at 60s; entry age = when the engine
actually booked entry):

| Entry age bucket | n | mean | ex-top3 | median | latency missing |
|---|---|---|---|---|---|
| 60–61s | 49 | 0.8400x | 0.7618x | 0.5990x | 49 |
| 61–63s | 73 | 0.7633x | 0.7085x | 0.6154x | 73 |
| 63–66s | 57 | 0.7622x | 0.6959x | 0.5992x | 57 |
| ≥66s | 9 | 0.9733x | 0.5134x | 0.6444x | 9 |

Weak, non-monotone, every bucket ex-top3 ≤0.77x. Even the fastest bucket
(60–61s, closest to modelled entry) is 0.8400x mean — latency cannot
explain a 1.170→0.793 gap. Modelled delay sensitivity (Dec 11 grid: entry
at 90s instead of 60s costs test 1.170→1.115x) is an order of magnitude
smaller than the live shortfall. B stop fills median 0.639× the 0.7x
trigger (mean 0.620×, n=132 clean stops): modelled stops paid exactly
0.7x; live stops pay ~0.45x of entry. That, plus TP fills below the exact
2.0x print, is the autopsy finding. **Latency decay: insufficient data to
measure directly; proxy evidence says it is not the main cause.**

## Live by day and trial window (clean)

| Day (UTC) | C n / mean / ex-top3 | B n / mean / ex-top3 |
|---|---|---|
| Dec 11 | 59 / 0.9080 / 0.8743 | 27 / 0.7326 / 0.5794 |
| Dec 12 | 71 / 0.9107 / 0.8837 | 60 / 0.9199 / 0.8567 |
| Dec 19 | 45 / 0.9618 / 0.8822 | 30 / 0.5943 / 0.4540 |
| Dec 20 | 155 / 0.9116 / 0.8975 | 61 / 0.7732 / 0.7118 |
| Dec 21 | — (paused) | 10 / 0.9122 / 0.5076 |

Trial window (from Dec 19 09:39 PT) clean: C n=200, mean 0.9229x,
ex-top3 0.9041x, PnL −7.71 SOL at 0.5 SOL size. B n=101, mean 0.7338x,
ex-top3 0.6963x, PnL −6.72 SOL at 0.25 SOL size. Pre-trial clean: C
n=130, 0.9095x / 0.8945x; B n=87, 0.8618x / 0.8168x. B deteriorated in
the trial window; C was flat-negative throughout. Neither shows a
recovery trend that more sample obviously rescues.

## Reconciliation vs December 11 modelled retest

| | Modelled (Dec 11 reports) | Live clean paper | Gap |
|---|---|---|---|
| C | Dec 8–9 fresh tape: n=304, mean 1.0871x, ex-top3 1.0755x, median 1.034x, win 53.3% (0.3%/side); at 1.25%/side 1.0665 / 1.0551; +2% slip 1.0604 / 1.0488. Baseline Dec 3–7: n=849, 1.073 / 1.070 | n=330, mean 0.9176x, ex-top3 0.9062x, median 0.7433x, win 39.7% | −0.17x mean |
| B | Dec 6–9 test: n=180, mean 1.170x, ex-top3 1.157x, halves 1.184/1.158 (net = gross × 0.975, 1.25%/side). Train Dec 1–5: 1.211x | n=188, mean 0.7930x, ex-top3 0.7715x, median 0.6037x, win 25.0% | −0.38x mean |

Why modelled ≠ live, in order of size:

1. **Stop fills.** Modelled stops fill at the first tick crossing the
   trigger (C 0.8x, B 0.7x) or exact multiple. That tick is the rug dump
   itself. Live C stop mean ratio 0.424x of entry on covered stops
   (audit), B live stop median ~0.45x of entry. This is the dominant term
   for both, larger for B because its stop is the majority exit (132/188
   clean closes) and curve rugs gap harder than PumpSwap rugs.
2. **Costs.** Modelled C headline used 0.3%/side; even its 1.25%/side
   sensitivity (1.0665x) sits above live because it keeps tick fills.
   Live raw means (0.9749x C, 0.8425x B) show the strategies lose before
   realistic costs — costs widen, not create, the gap. Fee-corrected
   repricing (Dec 21, CORE/G/G-WIN) moved expectancy +0.0005x; honest
   fees do not rescue this family.
3. **Selection/expectation inflation.** B was the train-best cell of a
   grid; C was carried by the Dec 3–9 window. Both modelled windows are
   one regime, Dec 1–9, and neither is a proven live edge — they are
   modelled fills on held tape.
4. **Entry drift / poll latency.** ~0.01–0.02x, and paper books entries
   optimistically (zero fill delay), so live-real would be slightly worse
   than paper, not better.

## Pre-registered criteria (distinct per variant)

Both stay paused unless Tyler separately decides otherwise. These criteria
govern any future un-pause, tweak, or kill decision; meeting a tweak
criterion creates a *new* variant that must paper-prove itself, it does not
revive the paused one.

### C_entry350-500 — verdict: dead edge as executed

- **Un-pause (same parameters):** only if a pre-registered, execution-
  realistic retest on tape *not* used for selection (≥14 consecutive days,
  n≥400 C-eligible entries) shows ex-top3 realistic mean **>1.03x** with
  +1s exit latency and 2× modeled costs, both halves >1.0x. Anything less
  keeps it paused; the current 0.9062x ex-top3 at n=330 is the estimate to
  beat, not a small-sample fluke to wait out.
- **Tweak (new variant):** permitted only as a pre-registered change with
  a stated mechanism targeting stop gap-through (e.g. pre-positioned
  conditional exit, different exit structure), paper-only, kill line
  rolling-200 clean mean ≤1.0x, promotion bar ex-top3 >1.03x at n≥200.
  Parameter nudges to entry band/age alone do not qualify — entry latency
  and drift splits show no gradient to exploit.
- **Kill:** if the Jan 2 fair-trial verdict shows trial ex-top3 ≤1.0x
  (currently 0.9041x at n=200, already at full rolling window), recommend
  permanent cut unless the un-pause retest above is run and passes. No
  live-money consideration at any point without paper ex-top3 >1.03x and
  Tyler's explicit sign-off.

### quick2x_B — verdict: dead edge as executed; latency sub-question insufficient data

- **Un-pause (same parameters):** only if (a) fill-latency instrumentation
  is added first (signal, submit, and fill timestamps per leg — currently
  0/188 coverage), and (b) a pre-registered execution-realistic retest on
  unseen tape (≥14 days, n≥400) with stop fills modeled at next-slot-or-
  worse prices shows ex-top3 realistic mean **>1.03x**, both halves >1.0x.
  The 0.7715x live ex-top3 is too far below 1.0 for sample size alone to
  be the explanation.
- **Tweak (new variant):** exit-structure variants (e.g. TP2.5/stop0.8,
  the Dec 11 grid winner) are already papered as V1/V2/bundle-stack
  shadows — judge those on their own ledgers and kill lines; do not
  re-label them as B revived. Any new B-family tweak needs the latency
  instrumentation above plus rolling-150 clean mean ≤1.0x kill line.
- **Kill:** if Jan 2 trial ex-top3 ≤1.0x (currently 0.6963x at n=101;
  trial n will not reach 200 while paused — that itself is the outcome),
  recommend permanent cut of B as specified. B's modelled 1.170x must not
  be cited as evidence of edge in any future proposal without the live
  0.7930x beside it.

## Caveats

- Clean excludes 71 C and 13 B early closes lacking the gap field; all-
  closes means (C 0.9017x n=411, B 0.8235x n=201) do not change verdicts.
- C latency_shadow is poll drift, not fill latency; B has no latency field.
  Exit-latency decomposition relies on the Dec 19 audit's tape join
  (C covered stops n=124), not re-derived here.
- Modelled figures are from the Dec 10 ladder retest and Dec 11 quick2x
  grid reports; their windows (Dec 1–9) predate live paper and overlap the
  Dec 4 fee change, which is why they can test the fee hypothesis only
  jointly with the mechanism argument.
- Paper fills are optimistic vs real fills (zero entry delay, no MEV, no
  partial fills). Real-money expectancy would be ≤ paper.
