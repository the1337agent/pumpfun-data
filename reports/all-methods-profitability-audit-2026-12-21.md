# All-Methods Profitability Audit — 2026-12-21

Paper analysis only. No live trades, no un-pause, no parameter changes. Tyler question: audit all methods, is there a way to make them profitable to live trade?

## Bottom line

**No method is a live candidate today.** No memecoin fix clears the execution-realistic gate (+1s exit, 2x costs, ex-top3 >1.03x, n>=200, both halves >1.0). Non-memecoin lanes are either dead, beta sleeves (drawdown control, not alpha), or shadow tests with tiny/clustered samples. Live consideration for anything requires paper expectancy >1.03x realistic at n>=200 (memecoin) or net edge CI>0 at n>=200-300 independent units (other), plus Tyler explicit sign-off. Nothing meets it.

Detail reports: `~/workspace/research_notes/audit-ladder-quick2x-2026-12-21.md`, `audit-memecoin-other-2026-12-21.md`, `audit-nonmemecoin-2026-12-21.md`.

## Ranked table

| Rank | Method | Realistic expectancy | Verdict |
|---|---|---|---|
| 1 | ETF dual momentum A/B | Backtest 12.9/17.4%/yr, Sharpe 0.90/0.96, DD -15.5/-17%; 0 closed paper months; Sharpe-diff vs SPY CI includes 0 | Conditional live-candidate as beta sleeve only, after execution fix + 12 paper months |
| 2 | Vol-target SPY | 8.8%/yr, Sharpe 0.69, DD -13.3% vs SPY 13.0/0.69/-31.8; 0 closed weeks | Paper-fix-test, SPY replacement only |
| 3 | Kalshi W2 tail-maker | 8 settled, +12.75c, n tiny, ~33% likely under market prices | Paper-fix-test shadow |
| 4 | Kalshi W1 | Headline +8.12c fake: ex-Chicago -9.83c, deduped -5.55c, CI [-13.5,+23.3]c | Paper-fix-test new variant W1b only |
| 5 | CORE / G ladder | ex-top3 0.917 / 0.924 live; bundle-avoid subset 0.941 / 0.964 | Paper-fix-test shadow scoring only |
| 6 | Ladder A/C, G-WIN, BOT180 | ex-top3 0.914 / 0.906 / 0.907 / 0.853 | Dead |
| 7 | Quick2x B/V1/V2/bundle | ex-top3 0.771 / 0.781 / 0.822 subset / 0.540 subset | Dead |
| 8 | Band, grid/scalp, copy, New Pairs, Almost, sniper, dip, momentum, metadata entry | ex-top3 0.75-0.97, all OOS negative | Dead |
| 9 | Dev/launch legit | EV ~-0.38 SOL/launch, break-even 21% with stack vs 2.22% base | Dead at Tyler size; audience media business only |
| 10 | Crypto carry/trend/RV, equities leftovers | OOS negative; BIL ~3.9%/yr beats all | Dead, carry monitor-only |

## Memecoin ladder / quick2x

Live clean realistic ex-top3 / trial ex-top3: A 0.914/0.880 (n=3,526/669), C 0.906/0.904 (330/200), CORE 0.917/0.914 (737/169), G 0.924/0.899 (751/161), G-WIN 0.907/0.868, BOT180-WIN 0.853/0.775, quick2x B 0.771/0.696, V1/V2/bundle 0.781/0.672. Bootstrap CIs exclude 1.0 everywhere. Fair-trial projection: all 10 fail Jan 2 keep rule.

Root cause: stop gap-through in rugs dominant (fills 0.25-0.55 vs 0.8 trigger; screened variants rug more — screen selects manufactured velocity), entry selection second (raw zero-cost ex-top3 0.82-0.99, loses frictionless), costs third (median drag 0.04-0.05x; direct execution 0.79-0.94). Tape: anchor ex-top3 1.058 at 0s exit -> 0.955 at +1s. Entire modeled edge is first second of rug cascade.

Fixes tested: 51 tape configs pre-stated, Dec 10-18 gate cohort, halves Dec 10-14/15-18, ~220 ledger split cells. Full-TP-1.2 best exit 0.910 gate; time stops +0.01; trailing/confirm/no-stop/wide/tight ~0; WIN exit worst. Best filters bundle_size=1 0.930, bundled_buys<2 0.928, hour 0-8 UTC 0.919. Best post-hoc combo 0.961 at n=117 — fails n and 1.03 wide. DSR 0.000 (K=41); PBO 0.063 because all configs lose consistently. Sizing/maker/direct-fee <=0.02x.

CORE/G shadow only: bundle-avoid lifts consistently but bundle data is Astrolabe-only ~1d lag, unknowable at entry. Prospective post-hoc scoring from Dec 22; continue only if n>=200 new subset, ex-top3 >1.00, both halves >0.98, 2x-drag ex-top3 >0.97; else permanently dead.

## Other memecoin lanes — all dead

- Band $15-28k: 0.934 Jun-Jul, 0.806 Oct OOS, Dec FAIL daily. Selects already-moved tokens.
- Grid/HF scalp: fees 4.5-4.9x gross, negative even at 0.3%/side; scalp median ~-5%/trade gap-through.
- Copy/smart-money: OOS ex-top3 0.838-0.919 n=2,912; no wallet profitable both halves; smart-money trigger avoid-signal only.
- New Pairs: no +EV subset in 940k launches; activity floors anti-signal.
- Almost/quick2x: modeled 1.157 -> live 0.7715 ex-top3; stop median 0.639x trigger.
- Sniper/bundle-follow: ex-top3 0.903-0.915; Dec 20 cluster buyers median 0.36x, -410 SOL/5min.
- Dip/momentum/velocity/metadata entry: negative or avoid-filter only.
- Dev: operator 261.79 SOL float, +291.81 SOL, 91% dump — extraction, not reproduced. Legit disclosed EV negative, audience-gated.

Reopen any dead lane only with pre-registered mechanism + ex-top3 >1.03, n>=200, both halves, +1s/2x costs, live-paper confirmation. Band/grid/copy not re-proposed without that new evidence.

## Non-memecoin

- Kalshi W1 headline fake (one day, 6 city-days, Chicago concentration, model mis-specified, code flaws: no per-ticker cap, expiry/cancel ignored in fills). W1b fix: dedupe/cap, recalibrate per city >=30 city-days, shrink fair, maker A/B. Promote >=300 fills AND >=60 city-days, >=+1.5c, cluster CI>0, ex-top-city-day>0. Then $25/city-day, ~$500 bankroll.
- Kalshi W2 on-spec, n tiny, kill-line bug (settlements never reach kill check — fix before trusting alerts). 300 fills ~41 days, proof 1,500 ~205 days. Promote >=300 fills, >=+0.8c, CI>0. Even proven ~$0.88/day at cap — research, not income.
- ETF momentum: drawdown control is product, alpha unproven. Fixable leak: tracker month-end close vs day-2 trade costs ~2.1%/yr. Fix MOC/first-open + book actual fills, 12 paper months. Live sizing if promoted $1k-5k split, expect 6-10%/yr, 15-25% DD years.
- Vol-target: keep frozen 10%/5pt, 52 paper weeks, Sharpe >=SPY and DD >=5pts shallower. Don't run VT + dual momentum both full size.
- Crypto carry dead monitor-only (trigger >=15% never on; lowering harmful). Trend/RV/equities leftovers dead OOS.

## Pre-registered live criteria

Memecoin: pre-registered spec, execution-realistic (+1s exit, 2x costs) ex-top3 >1.03x, n>=200 OOS, both halves >1.0, DSR >0.95, then live paper confirmation, then Tyler sign-off, micro size first. Kalshi: above per variant. Equities beta: execution fix + 12 paper months / 52 weeks as above + Tyler sign-off. No candidate survives today, so no live sizing authorized.

## What actually changes outcome

Not another filter. Memecoin taker entry after migration is structurally short the rug cascade; edge would need maker/latency infrastructure proven >1.03 first, or audience/capital for dev. Non-memecoin proof is calendar-bound (Kalshi city-days, equity months). Capital preservation stands.
