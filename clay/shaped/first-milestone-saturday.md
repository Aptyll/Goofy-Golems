# First milestone: the Saturday demo

> **Claude's synthesis.** A scoped plan for Noah's first milestone, not Noah's words.
> Main sources: [19 first milestone Saturday](../raw/2026-12-05-19-first-milestone-saturday.md),
> [20 bring your own AI](../raw/2026-12-05-20-bring-your-own-ai.md),
> [12 tech stack](../raw/2026-12-05-12-tech-stack.md),
> [09 parts, physics, player abilities](../raw/2026-12-05-09-parts-physics-player-abilities.md),
> [08 shared world, knocks, health bars](../raw/2026-12-05-08-shared-world-knocks-health-bars.md),
> [16 train two ways, gray golems](../raw/2026-12-05-16-train-two-ways-gray-golems.md),
> [17 presets improve through play](../raw/2026-12-05-17-presets-improve-through-play.md),
> [18 golem memory persists](../raw/2026-12-05-18-golem-memory-persists.md).
> Builds on: [training in the world](training-in-the-world.md), [fights that emerge](fights-that-emerge.md), [a living world](a-living-world.md),
> [damage and fight feel](damage-and-fight-feel.md), [the world is the landing page](the-world-is-the-landing-page.md).
> Everything cut from this week is parked in [future expansions](future-expansions.md).

## The goal in one line

**Saturday 2026-12-12: a stranger opens one link, styles a golem, trains it, and watches it fight
AI golems in a single player world. Every golem shares one foundation. AI golems carry a mark.** (19)

## Assumptions

- Noah builds alone, with Claude threads writing most of the code. Roughly six build days
  (Sunday to Friday) and a ship morning on Saturday. I do not know Noah's daily hours; the plan
  assumes full days and has a cut line for each day if they are shorter.
- Single player only, so the demo is a static site on GitHub Pages from `main`. No Node, no
  Railway, no accounts this week. (12)
- Locked stack: HTML, CSS, vanilla JS, Three.js. No frontend frameworks. (12) Libraries that are
  not frameworks (a physics engine) are allowed only if Decision 1 picks them.
- Desktop browsers with a keyboard. Mobile is parked.
- Art direction is not picked yet; sketch threads are running. The demo is built in gray clay first
  so the style can be applied late without blocking anything.
- A tech architecture doc is being drafted in another thread. Where this plan and that doc
  disagree on code layout, the architecture doc wins; this plan owns scope and order.
- Players bring their own AI for brains: we give them a prompt to paste into the AI they already
  use, and they paste the code back. No API keys, no backend. (20)

## Refined: the slice, cut until pure

Noah's "refined" is many small cuts until only the pure thing is left. (04) Every feature below
had to answer one question: **does a stranger need this to style, train and fight in their first
five minutes?** If not, it is parked.

### Must have (the demo fails without it)

| # | Piece | The smallest honest version |
|---|---|---|
| 1 | **Land in the world** | Open the link, your gray golem drops from the sky onto one small yard, bounces, gets up. WASD to walk. Tabletop camera with orbit and zoom. No menu, no landing page. (04) |
| 2 | **One shared foundation** | One standard frame for every golem: same parts, sizes, masses, muscle strength, HP. Constants live in one frozen file. Style and brain are the only differences. (19, 09) |
| 3 | **Style** | Matte cosmetics on a weightless shell: paint color, one hat slot, one face slot, and a name. Changed at two stations in the yard (a paint puddle and a hat rack) plus clicking your nameplate to rename. (04, 09) |
| 4 | **Brain you can edit** | A code panel beside the world. Edit the brain, press save, the golem changes right away with no reload. A syntax error keeps the old brain and the golem says "my brain hurts". (03) |
| 5 | **Brain from your own AI** | A "Copy AI prompt" button copies the rulebook, the API, your current brain and a line for what you want. Paste it into any AI chat, paste the answer back into the panel. (20) |
| 6 | **Default abilities as player code** | Punch, shove and block ship as plain functions inside the default brain, written only against the actuators. Players can read and change them. (09) |
| 7 | **Train pad** | Stand on the pad: your golem lights blue and a few blue ghost copies spar a dummy, each trying slightly different values of the knobs your brain declares. The best values survive each round. Step off and see the change as a small diff ("punch range 1.2 to 1.45"), then keep or discard it. The default brain ships with knobs, so a player who never codes can still train. (16, 17) |
| 8 | **Fight AI golems** | Step onto the fight ring and a challenger walks in. 1v1, you watch, no control. A few AI fighters with different preset brains (a brawler, a turtle, a runner). Fights aim for 15 to 30 s. (02, 10, 11) |
| 9 | **Damage** | One model only: IMPACT plus falls, the recommended first prototype. All numbers in one tuning file. At 30 s, higher HP wins and the loser is knocked. (10) |
| 10 | **Knock and regen** | Hit to 1 HP: go limp, lie dizzy for about 3 s, pull back together while HP refills, short "set" window. Nobody dies, you get up where you fell. (08) |
| 11 | **HP bars and nameplates** | Name and a segmented bar above every golem, constant screen size, never bouncing with the body. The bar chunks on a hit and refills during regen. (08) |
| 12 | **The AI mark** | AI golems' bars use a different frame style from players' bars, so it reads by shape, not only color. Proposal: player bars have square clay ends; AI bars have rounded ends and a small stamped mark before the name. Final look follows the art direction. (19) |
| 13 | **Your golem persists** | One golem record (look, name, brain, knobs, win count) saved in the browser, so the golem you come back to is the one you trained. The first step toward the persistent golem of note 18. (18) |
| 14 | **A yard that feels alive** | Four to six AI golems with three behaviors only: wander, gather to watch a fight, react with a bubble at big hits and knocks. Same frame, same brain API as yours. (08) |

### Should have (do it only if the day's must haves are green)

- Gray clay with state as light: a ground ring under each golem, blue while training, red while
  fighting, dark while knocked. Cheap and on brand, but cut first if behind. (16)
- Pause and slow motion keys, for watching fights and debugging brains. (03)
- One or two hit sounds.
- The first fight comes to you: a scrappy AI golem wanders up and challenges you after a minute
  if you have not stepped on the ring yet. (04)

### Cut or faked for week one (all parked in [future expansions](future-expansions.md))

| Cut | Why it is safe to cut now | What stands in for it |
|---|---|---|
| Multiplayer, backend, accounts, Railway | Single player demo | Static site on Pages |
| Ranked ladder, Elo, leaderboard | Needs real players | A win counter on your nameplate |
| Bring your own API key, in game AI generation | Needs a backend and key safety | Copy prompt, paste code (20) |
| Full active ragdoll (Decision 1 picked the clay body) | Highest risk in the plan | Stand up body plus computed limbs, limp ragdoll on knock |
| Grab, throw, `grip`, `drive` | Hardest physics, not needed for a first fight | Punch, shove, block |
| Five damage models and the fight lab | One good model is enough to ship | IMPACT plus falls, tunable in one file |
| Deterministic replays, challenge links, clip export | Large design cost; nobody shares fights in a single player demo yet | Written so the sim can become deterministic later |
| Deep or reinforcement learning | Too heavy and fiddly for a week | Simple search over a few declared knobs |
| Portals and other places | One yard holds everything | Stations, a train pad and a ring in the same yard |
| Six drive AI life loop, relationship memory | The yard only has to look alive for five minutes | Three behaviors plus reactions |
| Fight memory that grows with every fight (18) | Needs the memory design first | The saved golem record (look, brain, knobs, wins) |
| Debug overlays beyond bubbles | Builders can wait a week | Thought bubbles via `say` |
| Drills and tutorial | One dummy is enough to train against | The train pad's single drill |
| Mobile and touch | Keyboard first | Desktop only notice |
| Settings and color blind palette | AI mark already reads by shape | Defaults only |
| Sudden death ring shrink | A world rule we can add later | 30 s tiebreak on HP |
| Cosmetics store, battle pass, Stripe | No players yet | Free cosmetics |
| Saved outfits, quick wardrobe | Two stations are enough | Stations only |

## The week, day by day

One rule over the whole week: **the fight is the product.** If fights do not feel good by
Wednesday, everything else waits and the train pad gets simpler.

| Day | Goal | Work (threads in parallel where marked) | Done when |
|---|---|---|---|
| **Sat 5 (tonight)** | Decide and start | Noah makes Decisions 1 and 2 below. A skeleton thread starts: page, importmap, fixed step loop, yard floor, tabletop camera, a gray golem that drops in and walks with WASD. The **contract file** (actuators, senses, frame constants) is written first, because every lane builds against it. | The live Pages link shows a golem walking in a yard |
| **Sun 6** | A body that can be hit | **Rig thread:** standard frame, stepping legs, `reach`, `lean`, `tone`, a hit impulse, limp ragdoll, pull back together. **Brain thread (parallel):** brain worker sandbox with a tick timeout, senses in, intents out, default brain stub. | You shove a golem and it wobbles; a hard hit knocks it down and it gets back up |
| **Mon 7** | Two golems fight | Default punch, shove and block as brain code. IMPACT plus falls damage, HP, 30 s tiebreak. **Bars thread (parallel):** nameplates, segmented bars, chunk and refill, the AI mark. | Two default brains fight and one wins inside 15 to 30 s, most of the time |
| **Tue 8** | Fight AI golems in a living yard | Knock and regen states, fight ring start flow, three AI fighter brains. **Yard thread (parallel):** ambient AI golems wander, gather around fights, react with bubbles. | One minute of watching the yard with no input makes you smile once (a living world's test) |
| **Wed 9** | Brains you can change | Code panel, save to hot reload, error handling, Copy AI prompt button and the brain rulebook. Pause and slow motion. **Art direction lands** (Decision 3); a style thread starts on materials, bars and bubbles. **Checkpoint:** are fights fun? If not, today becomes fight tuning. | You change one number in the brain and the next fight looks different |
| **Thu 10** | Train and style | **Trainer thread:** `knob()` in the brain API, a few blue ghosts with a simple keep the best search, diff and keep or discard. **Style thread (parallel):** paint and hat stations, faces, rename, browser save, state lights. | Sixty seconds on the pad produces a visible change you can accept; your look survives a reload |
| **Fri 11** | Freeze and refine | Feature freeze at noon. Two or three people play cold while Noah watches. Refinement passes: play the first five minutes, name one impurity, remove it. Performance check on a weak laptop. | A stranger completes style, train, fight without help |
| **Sat 12** | Ship | Merge the last fixes to `main`, check the live Pages link in two browsers, record one clip. No new features today. | The link is live and shared |

**If a day runs short,** cut in this order: state lights, sounds, the train pad's ghosts (show one
ghost instead of several), the yard's reactions, hats (keep paint only). Never cut the fight, the
knock, the AI mark or the shared frame.

## The three big risks

| Risk | Why it is dangerous | How the plan contains it |
|---|---|---|
| **The procedural rig** | Active ragdolls are notoriously hard to tune; Landfall rewrote theirs three times. It sits on the critical path of every other piece. ([fights that emerge](fights-that-emerge.md#tensions-and-risks)) | Decision 1, decided: the clay body. Week one body: a stand up body that moves and collides as one solid, limbs computed with reach and stepping (the fish and Rain World lesson), and a real limp ragdoll only for the knock. The actuator API stays the same, so a full active ragdoll can replace it later without touching any brain. Sunday ends with a go or no go test. |
| **The brain sandbox** | Player code can freeze the page with an endless loop or crash on bad input. | Brains run in a Web Worker with no page access. If a brain misses its tick deadline, the worker is restarted with the last good brain and the golem says so. Brains load only from your own browser this week (no brains from links), so nobody can run code on someone else's machine. |
| **Training feasibility** | Real learning is slow and noisy; a 60 second pad session might not change anything visible. | Train only a few declared knobs inside set ranges, which is cheap and readable. Wide ranges early so ghosts look different even before they get better. The drill is short and fixed. If Thursday runs out, the pad shows one ghost and keeps a simple best so far. |

Smaller risks: art direction landing late (mitigated by building in gray clay, the brand base
anyway), parallel threads colliding in the same files (mitigated by lanes below), and solo
fatigue (mitigated by Friday's freeze; Saturday is for shipping, not building).

## Lanes for parallel threads

Threads work in separate folders behind the contract file, so they rarely touch the same lines.
Exact folder names follow the architecture doc.

| Lane | Owns | Starts | Depends on |
|---|---|---|---|
| **Core sim and rig** (critical path, one thread at a time) | Frame, body, actuators, damage, knock | Sat 5 | Contract file |
| **Brain runtime** | Worker sandbox, brain API, default brain, AI fighter brains, rulebook, Copy AI prompt | Sun 6 | Contract file |
| **World and render** | Yard, camera, nameplates, bars, AI mark, bubbles, ambient AI behaviors | Mon 7 | Core sim's golem positions |
| **Player UI and save** | Code panel, stations, rename, browser save | Wed 9 | Brain runtime |
| **Trainer** | Knobs, ghosts, search, diff | Thu 10 | Brain runtime, core sim |
| **Style pass** | Materials, colors, bar and bubble look | Wed 9 | Decision 3 |

Merge rules (from the standing git workflow): small PRs, feature branches, self merge, rebase
around each other, and the core sim lane's PRs merge first when they collide.

## Definition of done for Saturday

- [ ] A stranger opens the link and is walking a golem within a few seconds, with no menu.
- [ ] They restyle and rename their golem, and it survives a reload.
- [ ] They change one line of the brain, or paste code from their own AI, and see the difference.
- [ ] They stand on the train pad for about a minute and keep a knob change.
- [ ] They win or lose a fight against an AI golem in 15 to 30 s, and the loser is knocked and regens.
- [ ] Every golem, theirs and the AI's, uses the same frame and the same numbers.
- [ ] AI golems are recognizable by their bar's style, without relying on color.
- [ ] Smooth on a mid range laptop, and no console errors on load.

## The 3 decisions Noah should make soonest

1. **Decided (Noah, 2026-12-05): the clay body.** ~~The body for week one (tonight, before the rig work starts).~~ Option A, picked: the
   clay body (stand up body plus computed limbs, real limp ragdoll on knock), written in our own
   vanilla JS. Lower risk, still procedural, swappable later. Option B: a full active ragdoll
   with a physics engine (Rapier) from day one. Truest to "realistic physics simulation", but it
   could eat the whole week.
2. **What the train pad has to prove (by Sunday).** Recommended: training tunes the numbers your
   brain exposes (it makes your plan better). The alternative, training that invents new behavior,
   needs an AI writing code on a server, which is parked with bring your own key (20).
3. **Art direction deadline (by Wednesday morning).** Pick one direction from the sketches by then,
   or ship the demo in gray clay with matte paint. Recommended: set the deadline now and accept
   gray clay as the fallback, since gray clay is already the brand's base look (16).

Already settled for this week, so not on the list: one shared frame (19), the AI mark on the bar
(19), players bring their own AI by copy and paste (20), IMPACT plus falls as the only damage model
(recommended in [damage and fight feel](damage-and-fight-feel.md#recommendation)).
