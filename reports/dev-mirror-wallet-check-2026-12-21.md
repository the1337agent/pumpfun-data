# Mirror-wallet check — HiXyMY / HKK9L1 launches — Dec 21, 2026

Claim (Tyler, Dec 21): another wallet bought the same exact amount as the dev at the
same 2.75 mcap and sold when the dev sold, re HiXyMYwSdbtwPHf9s6T3QMxhM3vypDSUxPeyDPCZwUjV.

Method: Helius enhanced txs on each bonding curve PDA, launch → +300s, all token
transfers for the mint; buys = curve→wallet, sells = wallet→curve, SOL paid = native
wallet→curve in same tx. Cross-checked vs Dec 20 buyer forensics (no cluster buys,
0/223 cluster-funded, no winner tail).

## Verdict: NOT FOUND on either mint. No mirror wallet exists in the curve tape.

### HiXyMY — Satoshi is ALIVE, mint h8eriRV9tVNSnN7t1aoe3pxQAwLpYs15ETpea8Upump
Launch 2026-12-20 18:21:08 UTC, slot 483899324. Curve 7Xz7KU8fgxgKw9aYcrka6Q8wvYHkyLTK4MZinB98sAt9.
Window: 972 token transfers, 454 curve buys ex-dev, 414 unique buyers, 95.77 SOL to curve.

- Dev buy: 419,112,371 tokens (41.9% supply) for 19.23 SOL to curve (19.47 total delta).
  Avg price implies ~45.9 SOL mcap ≈ $2.75k — that is Tyler's "2.75 mcap": the post-dev-buy mcap.
- **Largest single outside buy: 5,473,209 tokens (0.55% supply), 0.436 SOL, t+8s,
  slot 483899362, Cztypi3LvnyDRoyXyHRfUpZQsoNYcCeuFcTrsJmXRoHz** — 77x smaller than dev
  in tokens, 44x smaller in SOL. No buy ≥5 SOL at all; nothing within 10% of dev size.
- Largest outside wallet total: 5ZtzVYRuF7sEhot31S68xHRCKDMkDdFtTp1iujTRjowV,
  1.97 SOL / 13.0M tokens across 4 buys (first t+56s), sold out t+87s. Next: 1.04, 1.00 SOL.
- Earliest buys t+0 slot 483899326: 0.099 / 0.074 / 0.020 / 0.020 / 0.010 SOL — sniper dust.
- Sell side: dev 70 sells t+9→66s (5%-remaining ladder, first 20.96M). Top non-dev seller
  by count: 4 sells. **No wallet mirrors the dev sell ladder**; outside exits are 1–4 flips,
  mostly batch-exit t+87s.
- Repeated exact token amounts >1M exist (e.g. 6,118,811 x5) — that's buy/sell round-trips
  of the same position printing twice, not a second dev-sized holder.

### HKK9L1 — Satoshi Coin, mint EKP4oAHEYxEV3AZzbotquBC5sySa8eFNtEopAV1ipump
Launch 18:24:16 UTC slot 483900187, graduated t+154s. Curve CgvY1pdP93UdeQ3cL2WZLf1FkKNoMgVvAVDZkqdDyc1t.
Window: 399 transfers, 161 curve buys ex-dev, 142 unique buyers.

- Dev buy: 394,062,910 tokens (39.4%) for 17.41 SOL to curve.
- Largest genuine outside buy: 52,064,379 tokens (5.2%), 6.84 SOL, t+153s slot 483900889,
  6DeSt1YSGBw7KoySKz1X2iUqSHMES6A4GDxuLQUH99dv — a graduation-push buy in the final second,
  7.6x smaller than dev tokens. Only 3 buys ≥5 SOL, all t+153s.
- The one dev-scale transfer, 206,900,000 tokens curve→H95au3y5tviRiuM1GaTALXNf6J7qjMwKJDGq4xmscsj3
  →DigTqAfrWjmnt6UQgXG6k5iUBngeoMYQxLxPQmkjButo at t+154s for 0 SOL, is the **migration
  liquidity move**, not a buy.
- Dev sells: 177, t+11→132s. Top non-dev seller: 4 sells. No mirror ladder.

## Interpretation
What Tyler likely saw on GMGN: dev holding % next to a holder whose %/amount matched a
dev *sell* tranche or a round-trip print, or the migration wallet on the graduated mint.
On-chain, outside flow on HiXyMY was 414 bot wallets at ~0.2 SOL median — nobody matched
the dev's 19.2 SOL / 41.9% at $2.75k mcap, and nobody sold in ladder sync with him.
Consistent with Dec 20 forensics: no wash/rat layer, buyers harvested (−410 SOL cluster-wide).
Funding-source trace not run: no candidate wallet exists to trace.

Caveats: bonding curve only (PumpSwap post-graduation excluded for HKK9L1; HiXyMY never
graduated so its tape is complete). SOL-paid per buy from native transfers in same tx;
multi-trade batch txs attribute per-wallet native legs correctly.
