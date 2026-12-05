# Free to play, paid shell

> **Claude's synthesis.** This is research and a light refinement of Noah's note, not Noah's words.
> Main source: [13 free to play, cosmetics, browser only](../raw/2026-12-05-13-free-to-play-cosmetics-browser.md).
> Also shaped by [09 parts, physics, player abilities](../raw/2026-12-05-09-parts-physics-player-abilities.md)
> (style is purely cosmetic), [02 camera, combat, onboarding](../raw/2026-12-05-02-camera-combat-onboarding.md)
> (no signup to play, signup for ranked), [01 the pitch](../raw/2026-12-05-01-the-pitch.md) and
> [03 training ground, two front doors](../raw/2026-12-05-03-training-ground-two-doors.md)
> (streamers, chat, Golem of the Week), [04 the world is the landing page](../raw/2026-12-05-04-world-is-the-landing-page.md),
> [10 quick ranked fights](../raw/2026-12-05-10-quick-ranked-fights.md), [11 ranked is 1v1](../raw/2026-12-05-11-ranked-is-1v1.md).
> Sources are linked inline and listed at the end. Researched 2026-12-05; prices, fees and laws change.

## The idea in one line

Everyone plays the whole game for free. What you can buy is the shell: how your golem looks, never
how it moves, thinks or hits. You pay with Stripe in the browser, and you pay because you love the
golem, not because the game made you feel behind. (13, 09)

## What Noah decided

| Noah said | What it means for design |
|---|---|
| Free to play | The game, ranked, the Training Ground, brains and abilities are all free. Money never buys power. |
| Buy cosmetics with Stripe (battle pass, etc.) | We sell directly on the web, no app store in between. We own the checkout, refunds, taxes and trust. |
| Browser only for now | One codebase, one link. Purchases live on an account, so buying needs a signup, like ranked does. |

## Part 1: the shell is the store

The physics design already does most of the work. A golem is a physical frame with a weightless
cosmetic shell (09, see [fights that emerge](fights-that-emerge.md#frame-and-shell-cosmetic-and-physical-at-once)).
That gives one rule that is easy to check:

**If it changes the simulation, it is not for sale.**

- For sale: shell parts, colors and materials, hats, faces, thought bubble styles, emote icons,
  health bar skins, knock and victory flourishes, footprint trails, nameplates.
- Never for sale: frame, parts that have mass or collide, abilities, brain slots, Training Ground
  features, rating, matchmaking priority, faster progress in ranked.
- Brains read the frame, not the shell. A golem's brain sees positions, velocities and contacts,
  never paint. So a cosmetic cannot help a brain win even in theory. This is rare and worth saying
  out loud to players: in Goofy Golems, pay to win is not banned, it is impossible.
- One limit for spectators: shells must not hide what viewers need to read (health bars, which
  golem is which, knock state). A readability check per item, not a power check.

## Part 2: no loot boxes, no fake money

- **No paid randomness.** You always see exactly what you buy. Paid random boxes are under legal
  pressure in Europe (Belgium treats them as gambling; the Netherlands has pushed for a ban) and are
  what players hate most. [PC Gamer](https://www.pcgamer.com/the-netherlands-moves-toward-an-outright-loot-box-ban).
  Rocket League removed paid crates in 2019 for a direct shop and blueprints, a known path, though
  players disliked the higher per-item prices that came with it.
  [Engadget](https://www.engadget.com/2019/12/05/rocket-league-removes-loot-boxes), [PC Gamer](https://www.pcgamer.com/rocket-league-players-arent-happy-with-loot-boxes-being-replaced-by-a-shop).
- **Prices in real money, no premium currency at first.** A coin layer hides prices, leaves odd
  leftover balances, and complicates refunds and tax. Stripe also lists the sale of in-game currency
  as a restricted business (allowed for the game's own operator, with more review).
  [Stripe restricted businesses](https://stripe.com/us/restricted-businesses/). A $4 hat that costs $4
  is the honest version. Free play can still earn a soft, non-purchasable currency (clay, say) for
  some items.
- **Try before you buy, in the world.** The world is the landing page (04). Trying a shell should
  happen on your golem, walking around, next to other golems, before any checkout opens.

## Part 3: a pass that respects players

The model to learn from is Deep Rock Galactic's Performance Pass: 100 levels earned by playing,
about an hour per level, no paid tier, no hard currency, and unclaimed items come back later instead
of vanishing. Players and press praised it as a live service that does not punish you for having a
life. [DRG Season 01 FAQ](https://www.deeprockgalactic.com/season01-faq),
[Vice](https://www.vice.com/en/article/i-wish-every-live-service-game-was-like-deep-rock-galactic).
DRG later let players replay old seasons whenever they want.
[PC Gamer](https://www.pcgamer.com/games/fps/deep-rock-galactic-is-rolling-out-a-feature-to-let-you-play-old-seasons).

Noah wants a paid pass, so the refined version keeps DRG's respect and adds one paid track:

1. **A real free track.** Every player gets a good golem's worth of items for free, so a free
   player still looks loved on stream.
2. **One paid track, one price.** No level skips for sale, no tiers of passes.
3. **Passes never expire.** Buy a past pass any time and keep earning it at your own pace. Kills
   the fear of missing out, which is the core of player respect. Season-exclusive items can still
   exist as a badge of "I was there" (free, time-limited, never paid).
4. **Progress from anything fun.** Walking the world, casual scuffles, training drills, watching a
   friend's fight, ranked. Not ranked-only, which would push people to farm the ladder and hurt
   rating quality. With 15 to 30 second fights (10), progress per fight must be small and steady.
5. **A theme per season,** told through the world (a new area, a new AI golem personality), so the
   pass feels like content, not a chore list.

Name idea, to fit the clay theme: the **Kiln Pass** (what you fire in a season). Only a suggestion.

## Part 4: built for streamers and their chat

Streamers are the growth engine (01), so the store should give them reasons to show it off.

- **Creator codes.** A viewer enters a streamer's code; a share of their purchases goes to the
  streamer. Fortnite's Support-A-Creator paid about 5% and warned of "modest results".
  [PC Gamer](https://pcgamer.com/fortnite-support-a-creator-program-lets-fans-donate-to-fortnite-content-creators).
  A small indie can afford to be far more generous (a guess: 10 to 20%) and make that the headline.
- **Chat-earned cosmetics.** When a streamer's chat co-writes a brain (02) and that golem wins, the
  viewers who helped earn a small free item, like a "Chat Built This" badge. Free, earned, clippable.
- **Twitch Drops.** Twitch lets developers reward viewers for watching a game's category, as long as
  the game supports account linking and grants items. [Twitch Drops campaign guide](https://dev.twitch.tv/docs/drops/campaign-guide/).
  Requires a Twitch login linked to the game account; does not say anything against browser games.
- **Golem of the Week shells.** The featured golem (03) gets a free, named shell that anyone can
  equip for a week, credited to its maker. Fame as the reward, not money.
- **Gifting.** Buying a pass or item for a viewer mirrors Twitch gift subs. Strong for community,
  but a fraud risk with stolen cards, so it needs limits.
- **Creator-designed shells,** with a revenue share, later. Fortnite now shares 40% of net shop
  revenue with island creators, a sign of where creator economies are heading.
  [PC Gamer](https://www.pcgamer.com/epic-will-share-40-of-item-shop-revenues-with-fortnite-island-creators-theres-no-need-to-design-cunning-monetization-loops-anymore).

## Part 5: Stripe for a web game

- **Use Stripe Checkout (hosted or embedded),** not a custom card form. Least security scope, and it
  unlocks local payment methods.
- **Regional prices.** Adaptive Pricing shows local currency in 150+ countries; the customer pays a
  2 to 4% conversion fee, we pay nothing extra. It is not available with Elements plus Payment
  Intents, another reason for Checkout. For key markets we can set hand-picked prices with
  `currency_options`, which override Adaptive Pricing for those currencies.
  [Stripe Adaptive Pricing](https://docs.stripe.com/payments/checkout/localize-prices/adaptive-pricing).
- **Taxes: Managed Payments vs Stripe Tax.** Digital goods owe VAT or GST where the buyer lives, so a
  worldwide web store has tax duties in many countries from early on.
  [Stripe digital product tax](https://docs.stripe.com/tax/digital-products). Two options:
  - Stripe Tax calculates and collects; we still register and file.
  - Stripe Managed Payments makes Stripe the merchant of record: it files and remits tax, handles
    disputes and fraud, and offers buyer support, for 3.5% on top of normal fees. It is built for
    digital goods and "virtual goods"; games are not named, so eligibility needs a check with Stripe.
    [Stripe Managed Payments](https://stripe.com/en-se/managed-payments).
- **Never charge entry for prize fights.** Stripe prohibits processing payments for skill
  competitions with prizes, which includes video game tournaments, and for entry fees with a
  promised prize. [Stripe restricted businesses](https://stripe.com/us/restricted-businesses/).
  Ranked and events like IronJam stay free to enter.

## Part 6: trust, refunds, kids

- **No accidental purchases.** Epic paid $245 million in refunds after the FTC found Fortnite's
  button layout charged players with one press, including while previewing items.
  [PBS](https://www.pbs.org/newshour/nation/fortnite-maker-epic-games-to-settle-ftc-case-pay-520-million-in-penalties-and-refunds).
  So: buy buttons never near game controls, always a confirm step showing the real price, and a
  receipt in the game.
- **Easy refunds keep the card networks calm.** Visa flags a merchant from a 0.5% dispute and fraud
  ratio (with as few as 5 cases a month); refunds made before a dispute do not count.
  [Stripe monitoring programs](https://docs.stripe.com/disputes/monitoring-programs). A simple
  self-serve refund for recent purchases is cheaper than fighting chargebacks, and kinder.
- **Kids are in the audience.** Streamer viewers skew young. The FTC's updated COPPA rule took full
  effect April 22, 2026, with stricter rules on children's data, retention and third-party sharing.
  [Hunton](https://www.hunton.com/privacy-and-cybersecurity-law-blog/ftc-publishes-final-coppa-rule-amendments).
  Simplest safe start: guests play freely with no personal data; accounts (ranked, purchases,
  Twitch linking) are 13+ behind a neutral age question. Epic's privacy penalty ($275 million, same
  source) shows the cost of getting this wrong. A lawyer should confirm before launch.

## Part 7: what browser only means for money

- **Accounts own purchases.** No signup to play, signup to buy, same as ranked (02). A guest's golem
  and progress carry into the new account at signup so nothing is lost.
- **Entitlements live on the server,** never in the browser. The client only renders what the
  server says you own. With the planned stack ([12 tech stack](../raw/2026-12-05-12-tech-stack.md): Node,
  Express, Railway, no frontend framework), the Express server creates each Checkout Session and a
  Stripe webhook grants the item; the vanilla client just redirects to Checkout and back. This also keeps the door open for Steam or mobile later.
- **No app store cut** for now. If we ship on a store later, its payment rules apply there; plan
  entitlements per account so a later port is a policy choice, not a rewrite.
- **Shells must be light.** Every visible golem's shell downloads to every viewer. Favor
  parameterized shells (shapes, colors, materials from a shared kit) over unique heavy meshes, and
  load other players' items lazily. Keeps the first load fast, which is the free-to-play funnel.
- **Installable web app.** A PWA install gives a home screen icon and full screen without a store.

## Recommendation

1. Sell only the shell. "If it changes the simulation, it is not for sale" becomes a design principle.
2. Direct purchase in real money; no loot boxes, no premium currency for now; try on in the world.
3. One seasonal pass with a real free track, a single paid track, and no expiry.
4. Launch with creator codes and chat-earned items; add Twitch Drops once account linking exists.
5. Stripe Checkout with Adaptive Pricing; ask Stripe whether Managed Payments covers game cosmetics,
   and prefer it if so, because a solo team should not be filing VAT in dozens of countries.
6. Accounts 13+, guests anonymous, one-tap refunds for recent purchases, a confirm step on every buy.

This is all far from build time. Nothing here needs code until the core loop is fun.

## Open questions for Noah

1. **Pass expiry.** Is "passes never expire" right, or do you want some urgency?
2. **Premium currency.** Fine to skip coins and price items in real money?
3. **Creator share.** What cut should streamers get from their code: 5%, 10%, 20%?
4. **Soft currency.** Should free play earn a currency (clay) to buy some items, or only the pass?
5. **Kids.** Accounts 13+ at launch, or is a younger audience a goal worth the extra work?
6. **Pass name.** Kiln Pass, or something else?

## Sources

- Deep Rock Galactic, [Season 01 FAQ](https://www.deeprockgalactic.com/season01-faq); [Vice](https://www.vice.com/en/article/i-wish-every-live-service-game-was-like-deep-rock-galactic); [PC Gamer, old seasons](https://www.pcgamer.com/games/fps/deep-rock-galactic-is-rolling-out-a-feature-to-let-you-play-old-seasons)
- Rocket League crates removed: [Engadget](https://www.engadget.com/2019/12/05/rocket-league-removes-loot-boxes), [PC Gamer](https://www.pcgamer.com/rocket-league-players-arent-happy-with-loot-boxes-being-replaced-by-a-shop)
- Loot box law: [PC Gamer (2022, status may have moved)](https://www.pcgamer.com/the-netherlands-moves-toward-an-outright-loot-box-ban)
- Fortnite creators: [Support-A-Creator](https://pcgamer.com/fortnite-support-a-creator-program-lets-fans-donate-to-fortnite-content-creators), [40% creator share](https://www.pcgamer.com/epic-will-share-40-of-item-shop-revenues-with-fortnite-island-creators-theres-no-need-to-design-cunning-monetization-loops-anymore)
- FTC and Epic: [PBS](https://www.pbs.org/newshour/nation/fortnite-maker-epic-games-to-settle-ftc-case-pay-520-million-in-penalties-and-refunds)
- COPPA amendments: [Hunton](https://www.hunton.com/privacy-and-cybersecurity-law-blog/ftc-publishes-final-coppa-rule-amendments)
- Stripe: [Adaptive Pricing](https://docs.stripe.com/payments/checkout/localize-prices/adaptive-pricing), [Managed Payments](https://stripe.com/en-se/managed-payments), [Tax for digital products](https://docs.stripe.com/tax/digital-products), [Restricted businesses](https://stripe.com/us/restricted-businesses/), [Monitoring programs](https://docs.stripe.com/disputes/monitoring-programs)
- Twitch: [Drops campaign guide](https://dev.twitch.tv/docs/drops/campaign-guide/)
