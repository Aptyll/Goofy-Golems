# First milestone: the Saturday demo

> **Claude's synthesis.** A scoped plan for Noah's first milestone, not Noah's words.
> Main sources: [19 first milestone Saturday](../raw/2026-12-05-19-first-milestone-saturday.md),
> [20 bring your own AI](../raw/2026-12-05-20-bring-your-own-ai.md),
> [23 training is real-time RL](../raw/2026-12-05-23-training-is-real-time-rl.md),
> [24 client side training, bring your own key](../raw/2026-12-05-24-client-side-training-byo-key.md),
> [25 new players first, abstract goals](../raw/2026-12-05-25-goals-not-code-for-new-players.md),
> [26 first impressions matter](../raw/2026-12-05-26-first-impressions-matter.md),
> [12 tech stack](../raw/2026-12-05-12-tech-stack.md),
> [09 parts, physics, player abilities](../raw/2026-12-05-09-parts-physics-player-abilities.md),
> [08 shared world, knocks, health bars](../raw/2026-12-05-08-shared-world-knocks-health-bars.md),
> [16 train two ways, gray golems](../raw/2026-12-05-16-train-two-ways-gray-golems.md),
> [17 presets improve through play](../raw/2026-12-05-17-presets-improve-through-play.md),
> [18 golem memory persists](../raw/2026-12-05-18-golem-memory-persists.md).
> Builds on: [tech architecture](tech-architecture.md), [training in the world](training-in-the-world.md), [fights that emerge](fights-that-emerge.md), [a living world](a-living-world.md),
> [damage and fight feel](damage-and-fight-feel.md), [the world is the landing page](the-world-is-the-landing-page.md).
> Everything cut from this week is parked in [future expansions](future-expansions.md).

## The goal in one line

**Saturday 2026-12-12: a stranger opens one link, styles a golem, trains it by picking goals, and
watches it fight AI golems in a single player world. No code, no AI, no server. Every golem shares
one foundation. AI golems carry a mark.** (19, 25)

## Scope update (Noah, notes 23 to 25)

The first version of this plan let players edit the brain and paste code from their own AI. Noah
narrowed it:

- **Week one is for new players who never write code.** Advanced behaviors (code, AI written
  brains, bring your own key) are postponed; power users get docs later and build with their own
  initiative. (25)
- **Training is picking abstract goals and options,** and the golem learns in real time on the
  player's own computer. Not knobs. (23, 25)
- **Local first.** Simulation, training and saving all happen in the browser (localStorage).
  Nothing is stored on a server, and there is no free daily AI quota. (24)
- **Ring outs cost a big chunk of HP,** not an instant knock (decided in
  [damage and fight feel](damage-and-fight-feel.md#4-ring-out-position-is-health)).

- **First impressions are super important:** visuals and the new player experience, the
  world as the landing page. (26) So the first 60 seconds and visual polish are must haves with
  their own days, and other scope was cut to pay for them (see "What was cut to make room" below).

The brain stays code under the hood, written against the actuators, so the power user door can
open later without a rewrite. It is just not shown this week.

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
- [Tech architecture](tech-architecture.md) owns code layout (sim in `shared/` and in a worker);
  this plan owns scope and order.
- No player code runs this week, only ours, so the brain sandbox question waits. (25)

## Refined: the slice, cut until pure

Noah's "refined" is many small cuts until only the pure thing is left. (04) Every feature below
had to answer one question: **does a stranger need this to style, train and fight in their first
five minutes?** If not, it is parked. A second question ranks the survivors: **does it shape the
first impression?** If yes, it gets polish time before anything else does. (26)

### Must have (the demo fails without it)

| # | Piece | The smallest honest version |
|---|---|---|
| 1 | **The first 60 seconds** | The world is the landing page. Follow the first 60 seconds in [the world is the landing page](the-world-is-the-landing-page.md#the-first-60-seconds-proposal): a sky and glowing ground almost at once, your golem drops in, bounces and gets up with a random silly look and name, WASD works right away, the first click on the nameplate renames it and unlocks audio, a short trail leads past the style stations, and **the first fight comes to you** (a scrappy AI golem challenges you within about a minute). No menu, no loading screen with text, no instructions panel. Budget: about 3 s to the world and about 3 MB. (04, 02, 26) |
| 2 | **Visual polish** | The chosen art direction (Decision 3) applied to the yard, golems, bars and bubbles: lighting, soft shadows, a beautiful default tabletop camera, and hit feel (a few frames of hit pause, flash, dust, small camera shake). Clay bars crumble on hits and re-form on regen. Judged by one test: would a stranger screenshot it? (04, 08, 26) |
| 3 | **One shared foundation** | One standard frame for every golem: same parts, sizes, masses, muscle strength, HP. Constants live in one frozen file. Style and brain are the only differences. (19, 09) |
| 4 | **Style** | Matte cosmetics on a weightless shell: paint color, one hat slot, one face slot, and a name. Changed at two stations in the yard (a paint puddle and a hat rack) plus clicking your nameplate to rename. (04, 09) |
| 5 | **Default brain and abilities** | One good default brain that every golem starts from. Punch, shove and block are written as brain code against the actuators only, never as built in moves, so later players can open them. Hidden this week. (09, 24, 25) |
| 6 | **Train pad: pick a goal** | Stand on the pad and a few goal cards appear in the world, in plain words: **Hit harder**, **Stay on your feet**, **Push them out**. Pick one, and pick the sparring partner (a still dummy or one of the AI fighters). No code, no numbers. (25) |
| 7 | **Train pad: the golem learns** | Your golem lights blue and blue ghost copies spar in real time, each trying a slightly different way of fighting. Attempts that score better on your goal survive. Learning runs on your computer, in its own worker so play never stutters. A plain readout shows progress ("landed 2 of 10, now 6 of 10"). Step off to keep or undo what it learned. Method is shaped in [training in the world](training-in-the-world.md); this plan only needs a visible change within about a minute. (16, 17, 23, 24) |
| 8 | **Fight AI golems** | Step onto the fight ring and a challenger walks in. 1v1, you watch, no control. Two AI fighters with different preset brains (a brawler and a turtle). Fights aim for 15 to 30 s. (02, 10, 11) |
| 9 | **Damage** | IMPACT plus falls, and a ring out costs a big chunk of HP (about 40 of 100, to tune), not a knock. All numbers in one tuning file. At 30 s, higher HP wins and the loser is knocked. (10) |
| 10 | **Knock and regen** | Hit to 1 HP: go limp, lie dizzy for about 3 s, pull back together while HP refills, short "set" window. Nobody dies, you get up where you fell. (08) |
| 11 | **HP bars and nameplates** | Name and a segmented bar above every golem, constant screen size, never bouncing with the body. The bar chunks on a hit and refills during regen. (08) |
| 12 | **The AI mark** | AI golems' bars use a different frame style from players' bars, so it reads by shape, not only color. Proposal: player bars have square clay ends; AI bars have rounded ends and a small stamped mark before the name. Final look follows the art direction. (19) |
| 13 | **Your golem persists** | One golem record (look, name, brain, what it learned, win count) saved in localStorage, nothing on a server, so the golem you come back to is the one you trained. The first step toward the persistent golem of note 18. (18, 24) |
| 14 | **A yard that feels alive** | Four AI golems with three behaviors only: wander, gather to watch a fight, react with a bubble at big hits and knocks. Same frame, same brain API as yours. (08) |

### Should have (do it only if the day's must haves are green)

- Gray clay with state as light: a ground ring under each golem, blue while training, red while
  fighting, dark while knocked. Cheap and on brand, but cut first if behind. (16)
- A few physics driven sounds (hits, thuds, footsteps). Sound is a big part of a first
  impression, so this is the first should have to promote if there is time. (22, 26)

### What was cut to make room for first impressions (26)

| Cut | Saves |
|---|---|
| Third AI fighter (the runner) | Half a day of brain tuning |
| Charger as a training partner | One fewer partner to balance; dummy and AI fighter remain |
| Ambient yard down from six golems to four | Performance headroom for lighting and shadows |
| Pause and slow motion keys | A small feature nobody sees in the first minute |
| Most of Friday's open refinement | Now spent on the first 60 seconds |

### Cut or faked for week one (all parked in [future expansions](future-expansions.md))

| Cut | Why it is safe to cut now | What stands in for it |
|---|---|---|
| Multiplayer, backend, accounts, Railway | Single player demo | Static site on Pages |
| Ranked ladder, Elo, leaderboard | Needs real players | A win counter on your nameplate |
| Code editor, AI written brains, bring your own key | Postponed by Noah: new players first (25) | Goals and options on the train pad |
| Docs for power users | Nobody can write a brain yet | Parked with the code editor (25) |
| Full active ragdoll (Decision 1 picked the clay body) | Highest risk in the plan | Stand up body plus computed limbs, limp ragdoll on knock |
| Grab, throw, `grip`, `drive` | Hardest physics, not needed for a first fight | Punch, shove, block |
| Five damage models and the fight lab | One good model is enough to ship | IMPACT plus falls, tunable in one file |
| Deterministic replays, challenge links, clip export | Large design cost; nobody shares fights in a single player demo yet | Written so the sim can become deterministic later |
| Heavy learning methods (deep networks, long sessions) | Must show a change in a minute on a weak laptop | Small, fast learning toward one picked goal |
| Portals and other places | One yard holds everything | Stations, a train pad and a ring in the same yard |
| Six drive AI life loop, relationship memory | The yard only has to look alive for five minutes | Three behaviors plus reactions |
| Fight memory that grows with every fight (18) | Needs the memory design first | The saved golem record (look, brain, what it learned, wins) |
| Debug overlays beyond bubbles | Builders can wait | Thought bubbles via `say` |
| Drills and tutorial | Three goals are enough to train with | The train pad's goal cards |
| Mobile and touch | Keyboard first | Desktop only notice |
| Settings and color blind palette | AI mark already reads by shape | Defaults only |
| Sudden death ring shrink | A world rule we can add later | 30 s tiebreak on HP |
| Free AI quota of any kind | Noah will not pay for players' AI (24) | Nothing; BYO key later |
| Cosmetics store, battle pass, Stripe | No players yet | Free cosmetics |
| Saved outfits, quick wardrobe | Two stations are enough | Stations only |

## The week, day by day

One rule over the whole week: **the fight is the product.** If fights do not feel good by
Wednesday, everything else waits and the train pad gets simpler.

| Day | Goal | Work (threads in parallel where marked) | Done when |
|---|---|---|---|
| **Sat 5 (tonight)** | Decide and start | Noah makes Decisions 1 and 2 below. A skeleton thread starts: page, importmap, fixed step loop, yard floor, tabletop camera, a gray golem that drops in and walks with WASD. The **contract file** (actuators, senses, frame constants) is written first, because every lane builds against it. | The live Pages link shows a golem walking in a yard |
| **Sun 6** | A body that can be hit | **Rig thread:** standard frame, stepping legs, `reach`, `lean`, `tone`, a hit impulse, limp ragdoll, pull back together. **Brain thread (parallel):** brain host in the sim worker, senses in, intents out, default brain stub. | You shove a golem and it wobbles; a hard hit knocks it down and it gets back up |
| **Mon 7** | Two golems fight | Default punch, shove and block as brain code. IMPACT plus falls, ring out chunk, HP, 30 s tiebreak. **Bars thread (parallel):** nameplates, segmented bars, chunk and refill, the AI mark. | Two default brains fight and one wins inside 15 to 30 s, most of the time |
| **Tue 8** | Fight AI golems in a living yard | Knock and regen states, fight ring start flow, two AI fighter brains, the first fight comes to you. **Yard thread (parallel):** ambient AI golems wander, gather around fights, react with bubbles. | One minute of watching the yard with no input makes you smile once (a living world's test) |
| **Wed 9** | The golem can learn | **Trainer thread:** the learning core in its own worker, the three goal scores, ghosts sparring in real time, keep or undo. **First impressions thread (parallel, runs to Saturday):** art direction applied (Decision 3, due Tuesday night), lighting, shadows, hit feel, the drop in. **Checkpoint:** are fights fun? If not, today becomes fight tuning. | A minute of training on one goal makes the next fight look different |
| **Thu 10** | Train and style | **Trainer thread:** goal cards and partner options in the world, the plain progress readout, saving what was learned. **Style thread (parallel):** paint and hat stations, faces, rename, localStorage save, state lights. **First impressions thread:** the trail, nameplate rename, audio unlock, load budget. | A new player trains without reading anything; the golem, its look and what it learned survive a reload |
| **Fri 11** | Freeze and polish the first minute | Feature freeze at noon. Two or three people open the link cold while Noah watches their first 60 seconds. Every pass: play the first minute, name what pulled you out of the world, remove one thing. Performance and load time check on a weak laptop. | A stranger smiles in the first minute and completes style, train, fight without help |
| **Sat 12** | Ship | Merge the last fixes to `main`, check the live Pages link in two browsers, record one clip. No new features today. | The link is live and shared |

**Every evening from Wednesday,** play the first 60 seconds of the live link and fix the worst
thing in it first. (26)

**If a day runs short,** cut in this order: state lights, sounds, the train pad's ghosts (show one
ghost instead of several), hats (keep paint only), the yard's reactions. Never cut the first 60
seconds, visual polish, the fight, the knock, the AI mark or the shared frame.

## The big risks

| Risk | Why it is dangerous | How the plan contains it |
|---|---|---|
| **The procedural rig** | Active ragdolls are notoriously hard to tune; Landfall rewrote theirs three times. It sits on the critical path of every other piece. ([fights that emerge](fights-that-emerge.md#tensions-and-risks)) | Decision 1, decided: the clay body. Week one body: a stand up body that moves and collides as one solid, limbs computed with reach and stepping (the fish and Rain World lesson), and a real limp ragdoll only for the knock. The actuator API stays the same, so a full active ragdoll can replace it later without touching any brain. Sunday ends with a go or no go test. |
| **Real time learning in a minute** | Real learning is slow and noisy; physics fights are chaotic, so one attempt is a weak signal. A 60 second session on a weak laptop might change nothing visible. | Learn a small thing (how the default brain chooses and times its moves), not a body from scratch. One picked goal gives one clear score. Early attempts vary widely, so ghosts look different even before they get better. Learning runs in its own worker. If it is not visible by Wednesday night, the pad shows one ghost and keeps a simple best so far. |
| **A weak first impression** | Noah's top priority (26). Polish is usually what gets squeezed when engineering runs late, and the art direction is not picked yet. | The first 60 seconds and visual polish are must haves with their own lane from Wednesday. Art direction is due Tuesday night. Gray clay is the fallback, but it still gets the full lighting and hit feel pass. |
| **Goals that get cheated** | Golems will find silly ways to score: "stay on your feet" by never approaching. | Each goal also requires fighting (hits only count while close). The funny cheats are clips, but the shipped goals must not reward doing nothing. |

Smaller risks: the brain sandbox (no player code runs this week, so it waits), parallel threads colliding in the same files (mitigated by lanes below), and solo
fatigue (mitigated by Friday's freeze; Saturday is for shipping, not building).

## Lanes for parallel threads

Threads work in separate folders behind the contract file, so they rarely touch the same lines.
Exact folder names follow the architecture doc.

| Lane | Owns | Starts | Depends on |
|---|---|---|---|
| **Core sim and rig** (critical path, one thread at a time) | Frame, body, actuators, damage, knock | Sat 5 | Contract file |
| **Brain runtime** | Brain host in the sim worker, default brain and abilities, AI fighter brains | Sun 6 | Contract file |
| **World and render** | Yard, camera, nameplates, bars, AI mark, bubbles, ambient AI behaviors | Mon 7 | Core sim's golem positions |
| **Player UI and save** | Stations, rename, goal cards, localStorage save | Wed 9 | Brain runtime |
| **Trainer** | Learning worker, goal scores, ghosts, keep or undo | Wed 9 | Brain runtime, core sim |
| **First impressions** | Art direction applied, lighting, hit feel, bar and bubble look, the drop in, the trail, load budget | Wed 9 | Decision 3, world and render |

Merge rules (from the standing git workflow): small PRs, feature branches, self merge, rebase
around each other, and the core sim lane's PRs merge first when they collide.

## Definition of done for Saturday

- [ ] A stranger opens the link and is walking a golem within about 3 s, with no menu, and the first fight comes to them within about a minute.
- [ ] The first screen is something a stranger would screenshot.
- [ ] They restyle and rename their golem, and it survives a reload.
- [ ] They pick a goal on the train pad, watch the golem learn for about a minute, and the next fight looks different.
- [ ] They never see code and never need an AI or an account.
- [ ] They win or lose a fight against an AI golem in 15 to 30 s, and the loser is knocked and regens.
- [ ] Every golem, theirs and the AI's, uses the same frame and the same numbers.
- [ ] AI golems are recognizable by their bar's style, without relying on color.
- [ ] Smooth on a mid range laptop, and no console errors on load.
- [ ] Nothing is sent to or stored on a server.

## The 3 decisions Noah should make soonest

1. **Decided (Noah, 2026-12-05): the clay body.** ~~The body for week one (tonight, before the rig work starts).~~ Option A, picked: the
   clay body (stand up body plus computed limbs, real limp ragdoll on knock), written in our own
   vanilla JS. Lower risk, still procedural, swappable later. Option B: a full active ragdoll
   with a physics engine (Rapier) from day one. Truest to "realistic physics simulation", but it
   could eat the whole week.
2. **Decided (Noah, 2026-12-05): three goals ship.** ~~Which goals ship on Saturday (by Tuesday, before the trainer starts).~~ Picked:
   **Hit harder**, **Stay on your feet**, **Push them out** (the last fits ring outs). Fewer goals
   means each one can be tuned until it feels good. Dodge and counter, and blending two goals, are
   parked in [future expansions](future-expansions.md).
3. **Art direction deadline (now Tuesday night, moved up from Wednesday morning because visuals are
   a must have, 26).** Pick one direction from the sketches by then, or ship the demo in gray clay
   with matte paint and full lighting. Recommended: set the deadline now and accept gray clay as
   the fallback, since gray clay is already the brand's base look (16).

Already settled for this week, so not on the list: one shared frame (19), the AI mark on the bar
(19), no code or AI for players this week (25), training by goals with local real time learning
(23, 24, 25), nothing stored on a server (24), IMPACT plus falls with a ring out chunk.
