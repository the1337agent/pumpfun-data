# Memecoin dev/launch mechanics — Dec 20, 2026

Lane: mechanics + external research. Legitimate launch technique + risk analysis only. No rug/wash/deception instructions.

## Verdict first

**$1.5k in ~1 minute, repeated, is not creator fees. It is a dev-position dump into outside flow.**
Creator fees need $500k of bonding-curve volume to pay $1,500 at 0.30%, or ~$158k of PumpSwap volume at the peak 0.95% rate. Nobody does that in a minute on a fresh launch except a coin already exploding. What Tyler watched is almost certainly: dev buys a large % of supply at launch (often split across wallets so it doesn't read as one dev holding), snipers/bots/retail chase the green candle and the meta, dev sells into that inflow within the first minute, repeats with a fresh ticker. The profit is a transfer from the buyers who arrived after him — minus the launches where nobody showed up, which you don't see on a stream/screen share.

Repeatability is the tell: it works when the dev has (a) launch-block positioning, (b) a meta/ticker that gets instant bot + retail flow, and (c) an audience or call channel feeding buys. Without flow, the same launch loses the initial buy to fees/slippage and dies. Base rate: ~99% of pump.fun coins never graduate; recent studies put graduation at 0.2–0.9% depending on period/sample (see below). Our own data Nov 17–Dec 18: ~2.2% graduation — higher because that window/sample differs, still ~98% die.

## 1. Pump.fun mechanics (current, Dec 2026)

### Bonding curve
- 1B supply, 793.1M for sale on curve, 206.9M reserved for PumpSwap pool.
- Virtual reserves at launch: 30 SOL / 1.073B tokens, constant product x·y=k. Starting mcap ≈28 SOL.
- MCap (SOL) = (30 + SOL raised)² / 32.19. Price grows with the square of SOL in.
- Graduation: all 793.1M sold ≈ **85 SOL net buying, ~411 SOL mcap**, 0.015 SOL migration fee, pool moves to PumpSwap (LP burned). Sources: pumpfyi bonding-curve guide updated Nov 4, 2026 (on-chain Global settings read); Blackroom Alpha updated Dec 16, 2026.

Initial buy → supply (before fees, first trade):
| Dev buy | Tokens | % supply | MCap after |
|---|---|---|---|
| 0.5 SOL | 17.6M | 1.8% | 28.9 SOL |
| 1 SOL | 34.6M | 3.5% | 29.9 |
| 2 SOL | 67.1M | 6.7% | 31.8 |
| 3 SOL | 97.5M | 9.8% | 33.8 |
| 5 SOL | 153M | 15.3% | 38.1 |
| 10 SOL | 268M | 26.8% | 49.7 |
| 20 SOL | 429M | 42.9% | 77.7 |

Note how cheap supply is early: 5 SOL = 15% of the coin. That's the whole game. A disclosed 2–5% dev buy is normal community-launch territory; 15–40% concealed across wallets is the extractive pattern (and what GMGN bundle/concentration filters exist to catch — our trenches data: bundle/concentration caps bind hard).

### Fees
- Curve trade fee 1.25%: **0.30% creator, 0.95% protocol** (pump.fun fee page, updated Oct 17 / Dec 7, 2026 per secondary reads).
- PumpSwap canonical pool: creator 0.30% below 420 SOL mcap, **peak 0.95% at 420–1,470 SOL**, stepping down to 0.05% above 98,240 SOL. Non-canonical pools pay creator 0%.
- Holder Rewards option at launch: creator fee redirected to holders ≥$20 pro-rata; permanent choice.
- Create cost: no platform fee, ~0.007 SOL rent/network measured Oct 2026. Graduation 0.015 SOL.
- **Block0 fee (new, Dec 4, 2026):** 1% extra on creation-block trades by anyone except creator wallet, aimed at bundlers/snipers; non-creator launch-block buying fell 26.3%→19.2% in week one, bundlers shifted to block 1 (TradingView/Blockworks, Dec 10, 2026). Creator wallet exempt — which structurally advantages the dev's own first buy over everyone else's.

### Other launchpads
- **Bags.fm:** default 2% trade fee, **1% to creator/earners** (split up to 100 wallets), fee modes 0.25–10%, graduation ~85 SOL. Best creator-fee rate; smaller flow than pump.fun. (Bags docs read Nov 6, 2026; note newer configs may cut deployer share — verify at launch.)
- **LetsBonk (Raydium LaunchLab):** 1.25% curve fee, creator ~0% on curve per LaunchLab config reads Sep 2026; graduation to Raydium. Worse dev economics, BONK-community flow.
- **Axiom/GMGN:** terminals, not launchpads per se — they route launches to pump.fun etc. and take their own trade fees (~1% class). Launching through a terminal doesn't change curve math; it changes execution speed/fees.

Creator-fee reality check: a coin that graduates with zero selling generates ~86 SOL curve volume → creator earns ~0.26 SOL. Fees only matter if the coin lives and trades $100k+ volume post-graduation. For a legitimate community coin that's the sustainable income; for the 1-minute flip it's irrelevant.

## 2. Modeling $1.5k in 1 minute

Assumptions: dev buys B SOL as first trade, outside net buying X SOL arrives, dev sells entire position into curve (constant-product, before 1.25% fees each side + priority; fees add ~2.5% friction). Solved for profit = $1,500.

At SOL = $100 (scale: at $58 multiply SOL amounts ~1.7x; at $130 ~0.77x):

| Dev initial buy | Supply | Outside net buy needed | MCap at exit |
|---|---|---|---|
| 1 SOL | 3.5% | ~99 SOL | ~527 SOL (post-grad) |
| 2 SOL | 6.7% | ~67 SOL | ~306 SOL |
| 3 SOL | 9.8% | ~54 SOL | ~233 SOL |
| 5 SOL | 15.3% | ~41 SOL | ~177 SOL |
| 10 SOL | 26.8% | ~29 SOL | ~147 SOL |
| 20 SOL | 42.9% | ~22 SOL | ~159 SOL |

Read: with a 5–10 SOL dev buy (15–27% of supply), you need **~30–40 SOL of outside net buying in that minute** — i.e., the coin has to catch real flow (snipers + bots + retail chasing), roughly half-way to graduation, fast. With a small honest dev buy (1–2 SOL), you need near/over graduation flow. Either way the $1.5k comes out of later buyers' SOL. If outside flow is only ~5 SOL, a 5 SOL dev position exits at roughly breakeven-to-small-loss after fees and its own sell impact; if flow is ~0, dev eats most of the buy (sell back into own curve ≈ recover ~85–90% before fees at small size, worse at 10+ SOL because his own buy moved price).

Partial sells change shape, not substance: selling half at peak and riding rest needs even more flow for same realized $1.5k.

### Repeat-launch economics / break-even hit rate
Per-launch fixed costs if done "properly": create ~0.01 SOL, priority/Jito tips variable, DexScreener Enhanced Info $299, boost 10x $99 / 30x $249 / 100x $899 (Nov 2026 prices), volume-bot campaigns 1.2 SOL per $50k fake volume up to 18 SOL per $1M (vendor list; wash — see legal), bundler tools e.g. flat 5 SOL/launch (one vendor), comment/favorite bots bundled into volume runs at ~2% of target volume. KOL posts: nano $50–500, micro $500–3,000, mid $2,000–10,000 per post (agency rate cards Nov 2026; leaked real quotes mostly $2–10k top end).

Break-even hit rate p where p·win = (1−p)·cost-per-failed-launch:
| Cost burned per failed launch | Win = $1,500 | Win = $500 |
|---|---|---|
| $20 (bare launch, small dev buy mostly recovered) | 1.3% | 3.8% |
| $100 | 6.2% | 16.7% |
| $400 (Dex paid + small boost) | 21% | 44% |
| $1,000 (KOL/boost stack) | 40% | 67% |

This is why serial devs launch bare and cheap, many times: at ~$20–100 true cost per attempt, a 1-in-10 to 1-in-20 hit rate printing $1.5k is profitable — **if** they can manufacture the flow on hits. The flow source is the moat: an audience, a call group that buys his launches, bot snipers that auto-buy anything with the right early pattern, or a hot meta. A no-audience dev launching bare has the base rate: ~98%+ die, and "hits" need 30–40 SOL outside flow in a minute, which organic discovery almost never delivers. Top-250 deployers extracted an estimated $79M over six months launching 194k tokens between them (Protos via MEXC, reported 2026) — industrial scale, not a guy with a good ticker.

Also survivorship in what Tyler saw: two wins in a row on screen ≠ two launches total. Serial devs' losing launches are invisible unless you track the wallet. Check: dev wallet launch count, % that ever passed ~50 SOL mcap, net SOL across all launches. That's the real stat.

## 3. Legitimate community-launch playbook (the non-extractive version)

What actually correlates with survival in studies: pre-existing community. 832,941-launch study (May–Jun 2026): tokens advertising a Telegram graduated 1.485% vs 0.166% without (~9x; authors warn it weakened out-of-sample). CoinGecko Jan 2024–Jun 2026: 68.7% of 18.67M tokens last traded on launch day.

Legit version that can still make money:
1. **Audience first, coin second.** Build the X/TG community around a meme/character/content before launch; launch is an event for existing people, not a discovery mechanism. This is the only reliable flow source that isn't bought or faked.
2. **Meta timing:** ride a live narrative (news event, viral post, animal/character of the week) within hours, original art/name — avoid trademarked IP and impersonation (legal + takedown + our trench data shows impersonation coins are rug-dense).
3. **Transparent dev buy:** disclosed wallet, modest % (2–5%), stated hold/lock/vest intention, creator fees split to community/holder-rewards if that's the pitch. Concealed multi-wallet supply is the line between launch and scheme.
4. **Launch window:** US daytime/evening hours when retail + bots are active; have socials, banner, pinned CA post ready at minute zero; reply/comment genuinely (fake comment bots = fake social proof, FTC exposure).
5. **Spend after proof, not before:** DexScreener Enhanced Info $299 only once organic volume/holders exist; boosts multiply existing trending score, they don't create it (DexScreener docs). $398 Dex-paid + 10x boost on a dead coin is the standard bonfire.
6. **KOLs:** cash fee, disclosed #ad, vetted past promos, never unlocked-token payment (that's a scheduled dump). Nano/micro only at this scale; one mid-tier post costs more than the entire plausible fee income.
7. **Income model:** creator fees (0.30% curve / up to 0.95% PumpSwap; Bags 1% if flow suffices) + disclosed dev allocation appreciation. Slow, volume-dependent, but it's the version that compounds instead of burning wallets/reputation.
8. **Day-two plan:** content, spaces, holder rewards, CTO-proofing. Two-thirds of coins die day one because launch was the only event.

## 4. Legal risk (CA/US) — not legal advice

- **Securities:** SEC staff statement Feb 27, 2025: typical memecoins (no yield, no rights, no promised managerial efforts) generally not securities offers. Limits: staff statement isn't law/court-proof; promises of roadmap/buybacks/listings/utility, pooled funds, or large concealed promoter allocation can pull it back toward Howey. Commissioner Crenshaw dissent flagged exactly promoter supply control.
- **Fraud/manipulation survive regardless:** wire fraud, commodities fraud/manipulation (CFTC treats many tokens as commodities), state consumer-protection law. Deceptive launch + concealed dump, wash volume to fake demand, fake comments/holders, undisclosed paid promotion — that's the fact pattern prosecutors and plaintiffs use. FTC: paid posts disclosed in-post ("ad"); fake social indicators banned under Consumer Reviews Rule (Oct 2024). Securities Act §17(b) anti-touting if token is a security.
- **California:** DFAL licensing (DFPI, live Jul 1, 2026) targets digital-asset businesses serving CA residents — a one-off personal launch is generally not the licensing target, but running a launch business/promotion operation at scale changes analysis. CA consumer-protection (UCL) applies to deceptive promotion regardless.
- **Tax:** creator fees = ordinary income at FMV when received/claimable; token sales = capital gain/loss disposals (Form 8949); CA taxes gains as ordinary income. Serial launching = likely business activity, records per wallet/launch matter. 1099-DA broker reporting phasing in from 2025 transactions.
- Practical risk gradient: disclosed community launch, no promises, no fake volume = low. Concealed bundle + wash + undisclosed KOL + dump in a minute, repeated = the extractive pattern with real exposure, and on-chain permanence makes it provable later.

## 5. Bottom line for Tyler

- The $1.5k/minute repeat is a flow-manufacturing business: cheap bare launches, big early supply, dump into manufactured/chased flow, eat the many small losses. Economics only work with an audience/call channel/bot flow or industrial launch volume.
- Without an audience, expected value of copying it bare is negative at base rates; with Dex/KOL spend it's deeply negative (needs 21–40% hit rate vs ~1–2% graduation base rate).
- The legitimate version — audience-first, transparent dev buy, creator-fee income, spend after proof — is a content/community business that happens to have a coin, timeline weeks, not minutes.
- If evaluating that dev: pull his wallet's full launch history and net SOL. Two green minutes tells you nothing; net across 50 launches tells you everything.

## Sources (accessed Dec 20, 2026)
- Pump.fun fees/creator rates: soltidy.com/blog/pump-fun-creator-fees-explained (Nov 5, 2026); pumpfyi.com/learn/creator-fees + /guides/how-to-create-a-coin-on-pump-fun (Nov 4, 2026, citing pump.fun Fees page Oct 17, 2026); belphor.com/learn/pumpfun-creator-fees-explained.html (Oct 3, 2026).
- Curve math/graduation: pumpfyi.com/learn/bonding-curve (Nov 4, 2026); blackroomalpha.com/pump-fun-bonding-curve (Dec 16, 2026); shrine.trade/blog/pump-fun-bonding-curve; pumpcrate.com/guides/pump-fun-bonding-curve-explained.
- Block0 fee: tradingview.com news Dec 10, 2026 (Blockworks data).
- Tools pricing: smithii.io/en/pump-fun-bots (Dec 2026); solanavolumebot.com/pumpfun-volume-bot; openliquid.io/tools/bundle-bot; solvolume.com/pricing + /comment-bot.
- DexScreener: dxttools.trade/dexscreener/paid-services (Nov 22, 2026); solforger.io DexScreener Enhanced Token Info (Nov 26, 2026).
- Launchpads: jumpbit.io/en/resources/alternatives/pump-fun (Nov 6, 2026 checks); memefees.com/learn/creator-fees (checked Dec 7, 2026); solbotrank.com/best/best-solana-launchpad (Oct 2026).
- Base rates: ankhlabs.co/articles/pump.fun-token-launches (CoinGecko + 832,941-launch study); slotdropapp.com/pumpfun-odds-explained.html (Aug 21, 2026); dev.to house-always-wins (2026, Protos/CoinGecko figures).
- KOL: halforange.world/blog/find-crypto-kols-token-launch (Nov 2026 rate cards, Sep 2025 leaked quotes); fmax.io crypto influencer playbook (2026).
- Legal: SEC staff statement on meme coins Feb 27, 2025 (via NYU Compliance & Enforcement Mar 24, 2025; JD Supra 2025); sutterlegal.com California crypto regulations (Dec 2026); dfpi.ca.gov DFAL FAQ.
- Modeling: own constant-product calculation on published curve constants; SOL=$100 scenario, fees excluded then noted.
