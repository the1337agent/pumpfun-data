# Buyer forensics — 12-launch dev cluster, Dec 20 2026

Operator: HKK9L1iZ… / HiXyMYwS… cluster (12 launches 18:22–18:32 UTC, dev net +291.81 SOL;
see dev-cluster-HKK9L1-2026-12-20.md). This lane: who bought, wash or not.
Method: Helius enhanced txs on each bonding curve (launch → +300s, pagination completed to t=0
for all 13 mints incl. HiXyMY), trades = mint tokenTransfers curve↔trader; sell proceeds from
raw RPC balance deltas (Helius omits sell-side native transfers); buy cost = native SOL out.
Scope: **bonding curve only** — PumpSwap trades after graduation excluded, so buyer PnL is
curve-window PnL with remaining tokens valued at 0. Analysis only.

## Verdict

**No wash trading by the dev cluster detected. The buyers are overwhelmingly third-party
sniper/momentum bots, and they got destroyed: aggregate buyer cash −410 SOL in 5 minutes,
median wallet-token return 0.36x, only 9.3% of buyer wallets profitable.** The operator does
not need wash volume or callouts — a 39–42% dev buy on a live copycat meta is itself the signal
that scanner/sniper bots chase, and the dev's 5%-remaining sell ladder liquidates into them.
The one artificial-activity layer found (21k no-transfer txs, below) moves no SOL and no tokens,
so it cannot be wash volume; if it does anything, it is tx-count/activity cosmetics or a
searcher no-op, and it is not operated by the dev wallets.

## Buyer flow, 12 tokens

| Window | Buys | Unique buyers | Buy SOL (to curve) | Sells (outside) | Unique sellers |
|---|---:|---:|---:|---:|---:|
| 0–60s | 2,454 | 863 | 636.2 | 2,380 | 725 |
| 0–300s | 2,512 | 894 | 709.9 | 2,507 | 815 |

- 90% of buy SOL lands in the first 60s; after 60s only 58 buys / 73.8 SOL across all 12.
  Per token buy SOL (60s): 11.2–117.2, median ~28. Activity is a ~1-minute bot frenzy, then dead.
- Buy size: median **0.20 SOL**, p90 0.43, max 10.14. 27% of buys <0.1 SOL, 71% 0.1–1 SOL,
  only 2.4% ≥1 SOL (17% of SOL). Most common exact sizes: 0.01 (57×), 0.02, 0.099/0.10, 0.05 —
  flat bot sizing, not human discretionary flow.
- Timing: first outside buy at slot +0/+1/+2 on every token. But block-0–5 sniping is small:
  slot ≤+5 = 71 buys / 18.6 SOL (3% of 60s SOL); t≤2s = 204 buys / 93.8 SOL (15%, and 57.9 of
  that is one token, 5fEuLJax SATOSHI). The bulk arrives t=11–60s (402.8 SOL, 63%) — momentum
  scanners reacting to price/volume, not pre-positioned insiders. A wash/rat layer pre-funded by
  the dev would show up in slot 0–5; it doesn't.
- Repeat buyers: 67% of buyers bought ≥2 of the 12 tokens (76% of buy SOL), 47% ≥3 (52% of SOL),
  25% ≥4, 70 wallets ≥5, top wallet in 11/12. These are launch-scanner bots sweeping every new
  meta token, not a callout audience (a call group would not hit 12 copycats in 10 minutes with
  0.2 SOL median size and 15-second flips).

## Flipping / bot signatures

- 2,147 of 2,272 wallet-token pairs (95%) both bought and sold inside 5 min; only 122 buy-only,
  3 sell-only. Median first-sell minus first-buy = **15 seconds** (p25 7s, p75 29s).
  1,865 pairs fully exited (~equal token qty in/out).
- Multi-signer fleet txs: 165 txs with ≥3 trades (one tx, up to 12+ signer wallets each selling
  via pump program — a single operator batching a wallet fleet). 80% of outside sell proceeds
  exit through these batch txs; only 14.8% of buy SOL enters that way. So the exit side is
  dominated by fleet operators running scripted ladders like the dev's; entries are more diffuse.
- Buyer wallet sample (top-30 by SOL + 50 random): median 38–62 signatures, 11–23% hit the
  1,000-sig cap (hyperactive bots), and a large share are same-day fresh wallets with 20–40 sigs —
  disposable sniper wallets, mirroring the dev side. Old wallets in sample go back 200–700 days.
- Buy-sell cycles (BSB pattern, wash-like round trips): only 56/2,272 wallet-token pairs (2.5%).
  No equal-quantity flip farming at scale; flow is one buy → ladder out.

## Buyer PnL (curve window, remaining tokens = 0)

- Aggregate: buy cost 721.4 SOL (incl. fees/rent/tips; 709.9 to curve), sell proceeds 311.5 SOL,
  **net −409.9 SOL** over 300s (−369.2 in first 60s). Dev sell proceeds in same window: 565.7 SOL
  (493.5 in 60s) — the dev ladder alone absorbs most of the buy flow; fees/curve residual/
  remaining bags account for the rest of the gap vs dev net +291.81.
- Per wallet-token (n=2,240): median PnL −0.093 SOL, **median return 0.36x**, 13.4% profitable,
  p90 return 1.08x, max 2.77x.
- Per wallet across 12 (n=881): median −0.30 SOL, **9.3% profitable**. Top winner wallet made
  +0.61 SOL total; top loser −11.52 SOL (18.73 cost). Nobody on the buy side made real money —
  inconsistent with an operator-linked rat layer taking the other side of its own dev sells
  (that layer would show concentrated winners; the winner tail is empty).

## Wash / rat checks

- Known cluster addresses (12 devs, HiXyMY, both collectors, both pass-through funders, dust-ping
  senders) buying any of the 12: **none**.
- Funding links: rebuilt buyer set for 4 tokens (309 buyers); first-funder traced for 223
  sub-1,000-sig wallets: **0 funded by any dev/collector/funder address**. Funders are almost all
  unique (largest shared funder: 4 buyers — a small sniper fleet, not the dev cluster).
- No-transfer noise: 21,028 of 24,748 curve-referencing txs (85%) are UNKNOWN-type calls to
  program `GcKJeQNPbM1TmLo5EYj3bLanbnHWHgvTZjfbzK5VgjNc` with zero token and zero native
  transfers, fee-paid by two wallets (AKsZjK21… 9,804 txs, 5HnPQ27C… 9,799, plus CuhPqmcw… 910).
  They reference many mints/curves per tx and move nothing — not wash trades (no volume prints),
  not buys. Whatever they are (activity cosmetics / searcher probes), the fee payers never buy
  these tokens and are not cluster wallets. Flagged as unexplained, not as wash evidence.
- Caveat: funding check covers first-funder only on a 4-token subset; a rat layer funded through
  ≥2 hops before launch day would not be caught. But the PnL distribution (no winner tail),
  slot timing (no early concentration), and repeat-scanner pattern all point the same way.

## Flow classification (share of 60s buy SOL, evidence-based estimate)

| Source | Share | Evidence |
|---|---:|---|
| Momentum/launch-scanner bots | ~55–65% | 11–60s arrival, repeat across ≥3 tokens = 52% of SOL, flat 0.1–0.4 SOL sizing |
| Sniper bots (slot ≤+20 / t≤5s) | ~15–25% | 365 buys / 128.2 SOL by slot+20; first buy slot 0–2 every token |
| Multi-wallet fleet operators | ~15% of buys, 80% of sell proceeds | multi-signer batch txs |
| Humans / callout audience | <5% (residual) | median flip 15s, 95% flip rate, exact flat sizes leave little room |
| Dev-cluster own wallets (wash/rat) | **0% detected** | no known-address buys, 0/223 cluster-funded, no winner tail |

## How he gets buyers

He doesn't bring them. A ~18–20 SOL initial buy (39–42% supply) on a ticker already running
(SATOSHI/HACCURATE copycats) creates instant mcap/volume/velocity that launch scanners and
sniper bots are programmed to chase; ~860 unique bot wallets pile in within a minute at
0.2 SOL median, and the dev ladder sells into them starting at +9–11s. The buyers are the
product being harvested — aggregate −410 SOL — which is why the same operator can repeat
every ~90 seconds: the bot flow is a renewable resource that re-arms on every new meta token.
