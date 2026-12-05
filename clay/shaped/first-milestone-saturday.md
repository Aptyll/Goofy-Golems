# First milestone: the Saturday demo

> **Claude's synthesis.** A scoped plan for Noah's first milestone, not Noah's words.
> Main sources: [19 first milestone Saturday](../raw/2026-12-05-19-first-milestone-saturday.md),
> [20 bring your own AI](../raw/2026-12-05-20-bring-your-own-ai.md),
> [23 training is real-time RL](../raw/2026-12-05-23-training-is-real-time-rl.md),
> [24 client side training, bring your own key](../raw/2026-12-05-24-client-side-training-byo-key.md),
> [25 new players first, abstract goals](../raw/2026-12-05-25-goals-not-code-for-new-players.md),
> [26 first impressions matter](../raw/2026-12-05-26-first-impressions-matter.md),
> [27 no deadlines](../raw/2026-12-05-27-no-deadlines.md),
> [12 tech stack](../raw/2026-12-05-12-tech-stack.md),
> [09 parts, physics, player abilities](../raw/2026-12-05-09-parts-physics-player-abilities.md),
> [08 shared world, knocks, health bars](../raw/2026-12-05-08-shared-world-knocks-health-bars.md),
> [16 train two ways, gray golems](../raw/2026-12-05-16-train-two-ways-gray-golems.md),
> [17 presets improve through play](../raw/2026-12-05-17-presets-improve-through-play.md),
> [18 golem memory persists](../raw/2026-12-05-18-golem-memory-persists.md).
> Builds on: [tech architecture](tech-architecture.md), [training in the world](training-in-the-world.md), [fights that emerge](fights-that-emerge.md), [a living world](a-living-world.md),
> [damage and fight feel](damage-and-fight-feel.md), [the world is the landing page](the-world-is-the-landing-page.md).
> Everything not in this milestone is parked in [future expansions](future-expansions.md).

## The goal in one line

**Saturday 2026-12-12: a stranger opens one link, styles a golem, trains it by picking goals, and
watches it fight AI golems in a single player world. No code, no AI, no server. Every golem shares
one foundation. AI golems carry a mark.** (19, 25)

## Scope updates from Noah

- **New players first.** The demo is for players who never write code. Advanced behaviors (code,
  AI written brains, bring your own key) are postponed; power users get docs later and build with
  their own initiative. (25)
- **Training is picking abstract goals and options,** and the golem learns in real time on the
  player's own computer. Not knobs. (23, 25)
- **Local first.** Simulation, training and saving all happen in the browser (localStorage).
  Nothing is stored on a server, and there is no free daily AI quota. (24)
- **Ring outs cost a big chunk of HP,** not an instant knock (decided in
  [damage and fight feel](damage-and-fight-feel.md#4-ring-out-position-is-health)).
- **First impressions are super important:** visuals and the new player experience, the world as
  the landing page. (26) The first 60 seconds and visual polish lead the list below.
- **No invented deadlines, and no cutting for development time.** (27) Saturday is Noah's
  milestone; everything else in this doc is scope and build order, not a schedule. Things are left
  out only for a reason other than time (Noah's scope calls, design focus, or needing real players).

The brain stays code under the hood, written against the actuators, so the power user door can
open later without a rewrite. It is just not shown in this milestone.

## Assumptions

- Noah builds alone, with Claude threads writing most of the code.
- Single player only, so the demo is a static site on GitHub Pages from `main`. No Node, no
  Railway, no accounts in this milestone. (12)
- Locked stack: HTML, CSS, vanilla JS, Three.js. No frontend frameworks. (12) The body is our own
  vanilla JS (Decision 1).
- Desktop browsers with a keyboard. No mobile design for now.
- Art direction is not picked yet; sketch threads are running. Building starts in gray clay, the
  brand's base look, so the style can be applied whenever the direction is chosen.
- [Tech architecture](tech-architecture.md) owns code layout (sim in `shared/` and in a worker);
  this plan owns scope and order.
- No player code runs in this milestone, only ours, so the brain sandbox question waits. (25)

## The slice

Noah's "refined" is many small changes that remove impurities until the thing is pure. (04) Every
piece below had to answer one question: **does a stranger need this to style, train and fight, and
enjoy it?** A second question orders the work: **does it shape the first impression?** (26)

### In the demo

| # | Piece | What it is |
|---|---|---|
| 1 | **The first 60 seconds** | The world is the landing page. Follow the first 60 seconds in [the world is the landing page](the-world-is-the-landing-page.md#the-first-60-seconds-proposal): a sky and glowing ground almost at once, your golem drops in, bounces and gets up with a random silly look and name, WASD works right away, the first click on the nameplate renames it and unlocks audio, a short trail leads past the style stations, and **the first fight comes to you** (a scrappy AI golem challenges you after a short while). No menu, no loading screen with text, no instructions panel. Target: about 3 s to the world and about 3 MB, because a slow first load is a bad first impression. (04, 02, 26) |
| 2 | **Visual polish** | The chosen art direction (Decision 3) applied to the yard, golems, bars and bubbles: lighting, soft shadows, a beautiful default tabletop camera, and hit feel (a few frames of hit pause, flash, dust, small camera shake). Clay bars crumble on hits and re-form on regen. Judged by one test: would a stranger screenshot it? (04, 08, 26) |
| 3 | **One shared foundation** | One standard frame for every golem: same parts, sizes, masses, muscle strength, HP. Constants live in one frozen file. Style and brain are the only differences. (19, 09) |
| 4 | **Style** | Matte cosmetics on a weightless shell: paint color, one hat slot, one face slot, and a name. Changed at two stations in the yard (a paint puddle and a hat rack) plus clicking your nameplate to rename. (04, 09) |
| 5 | **Default brain and abilities** | One good default brain that every golem starts from. Punch, shove, grab, throw and block are written as brain code against the actuators only, never as built in moves, so later players can open them. Hidden in this milestone. (09, 24, 25) |
| 6 | **Train pad: pick a goal** | Stand on the pad and a few goal cards appear in the world, in plain words: **Hit harder**, **Stay on your feet**, **Push them out**. Pick one, and pick the sparring partner (a still dummy, a charger, or one of the AI fighters). No code, no numbers. (25) |
| 7 | **Train pad: the golem learns** | Your golem lights blue and blue ghost copies spar in real time, each trying a slightly different way of fighting. Attempts that score better on your goal survive. Learning runs on your computer, in its own worker so play never stutters. A plain readout shows progress ("landed 2 of 10, now 6 of 10"). Step off to keep or undo what it learned. Method is shaped in [training in the world](training-in-the-world.md); the target is a change a player can see within about a minute of standing there, so training feels alive. (16, 17, 23, 24) |
| 8 | **Fight AI golems** | Step onto the fight ring and a challenger walks in. 1v1, you watch, no control. Three AI fighters with different preset brains (a brawler, a turtle and a runner). Fights aim for 15 to 30 s. (02, 10, 11) |
| 9 | **Damage** | IMPACT plus falls, and a ring out costs a big chunk of HP (about 40 of 100, to tune), not a knock. All numbers in one tuning file. Sudden death at 30 s (below). (10) |
| 10 | **Knock and regen** | Hit to 1 HP: go limp, lie dizzy for about 3 s, pull back together while HP refills, short "set" window. Nobody dies, you get up where you fell. (08) |
| 11 | **HP bars and nameplates** | Name and a segmented bar above every golem, constant screen size, never bouncing with the body. The bar chunks on a hit and refills during regen. (08) |
| 12 | **The AI mark** | AI golems' bars use a different frame style from players' bars, so it reads by shape, not only color. Proposal: player bars have square clay ends; AI bars have rounded ends and a small stamped mark before the name. Final look follows the art direction. (19) |
| 13 | **Your golem persists** | One golem record (look, name, brain, what it learned, win count) saved in localStorage, nothing on a server, so the golem you come back to is the one you trained. The first step toward the persistent golem of note 18. (18, 24) |
| 14 | **A yard that feels alive** | Six AI golems with personalities from [a living world](a-living-world.md): drives, a tiny memory of who knocked whom, gathering to watch fights, reacting with bubbles at big hits and knocks. Same frame, same brain as yours. (08) |
| 15 | **Sounds** | Physics driven sounds: hits, thuds, footsteps, scaled by impact. A big part of a first impression. (22, 26) |
| 16 | **Gray clay, state as light** | A ground ring and glow under each golem: blue while training, red while fighting, dark while knocked, with motion as a second signal. (16) |
| 17 | **Pause and slow motion** | Keys to pause and slow a fight, for watching the funny moments. (03) |
| 18 | **Sudden death** | If nobody is knocked at 30 s, the ring shrinks for both golems (a world rule, not a power); higher HP breaks a final tie. (10) |

### Not in this milestone (parked in [future expansions](future-expansions.md))

None of these are left out for time. (27)

| Left out | Reason | What stands in for it |
|---|---|---|
| Multiplayer, backend, accounts, Railway | Single player milestone (19) | Static site on Pages |
| Ranked ladder, Elo, leaderboard | Needs real players | A win counter on your nameplate |
| Code editor, AI written brains, bring your own key | Postponed by Noah: new players first (25) | Goals and options on the train pad |
| Docs for power users | Go with the code editor (25) | None needed yet |
| Free AI quota of any kind | Noah will not pay for players' AI (24) | Nothing; BYO key later |
| Full active ragdoll | Noah picked the clay body (Decision 1) | Stand up body plus computed limbs, limp ragdoll on knock |
| Other damage models (CRACKS, TOPPLE, CLAY) | Players should meet one clear rule; the model comparison belongs in the separate fight lab demo (10) | IMPACT plus falls plus ring out chunk |
| Debug overlays, drills for builders | No builders in this milestone (25) | Thought bubbles via `say` |
| Portals and other places | Design focus: one yard holds the whole loop and keeps the first minute simple (04, 26) | Stations, a train pad and a ring in one yard |
| Fight memory that grows with every fight (18) | Its design is not shaped yet | The saved golem record (look, brain, what it learned, wins) |
| Deterministic replays, challenge links, clip export | Sharing fights matters once there are other players to share with | The sim follows the determinism rules, so these can come later |
| Mobile and touch | No mobile design for now (Noah) | Desktop |
| Cosmetics store, battle pass, Stripe | No players yet (13) | Free cosmetics |

## Build order

Each step builds on the one before. Threads run in parallel where marked. No dates: the only date
is Noah's Saturday milestone. (27)

**The fight is the product.** If fights do not feel good after step 4, tuning them comes before
anything that follows.

| Step | Goal | Work | Done when |
|---|---|---|---|
| **1. Skeleton** | Something live | Page, importmap, fixed step loop, yard floor, tabletop camera, a gray golem that drops in and walks with WASD. The **contract file** (actuators, senses, frame constants) is written first, because every lane builds against it. | The live Pages link shows a golem walking in a yard |
| **2. A body that can be hit** | The clay body | **Rig thread:** standard frame, stepping legs, `reach`, `lean`, `tone`, `grip`, a hit impulse, limp ragdoll, pull back together. **Brain thread (parallel):** brain host in the sim worker, senses in, intents out, default brain stub. | You shove a golem and it wobbles; a hard hit knocks it down and it gets back up |
| **3. Two golems fight** | The core | Default punch, shove, grab, throw and block as brain code. IMPACT plus falls, ring out chunk, HP, sudden death. **Bars thread (parallel):** nameplates, segmented bars, chunk and refill, the AI mark. | Two default brains fight and one wins inside 15 to 30 s, most of the time |
| **4. Fight AI golems in a living yard** | The world | Knock and regen, fight ring start flow, three AI fighter brains, the first fight comes to you. **Yard thread (parallel):** six ambient AI golems with drives, memory and reactions. | One minute of watching the yard with no input makes you smile once (a living world's test) |
| **5. The golem learns** | Training | **Trainer thread:** the learning core in its own worker, the three goal scores, ghosts sparring in real time, keep or undo, goal cards and partner options in the world, the plain progress readout. | Training on one goal visibly changes the next fight |
| **6. Style and persistence** | Identity | Paint and hat stations, faces, rename, localStorage save of the whole golem record, state lights. | Your golem, its look and what it learned survive a reload |
| **7. First impressions** (starts as soon as the yard exists and runs to the end) | The first 60 seconds | Art direction applied (Decision 3), lighting, shadows, hit feel, sounds, the drop in, the trail, nameplate rename, audio unlock, load target. | A stranger's first screen is worth a screenshot |
| **8. Refine and ship** | Pure | People open the link cold while Noah watches their first 60 seconds. Every pass: play the first minute, name what pulled you out of the world, remove one thing. Performance on a weak laptop. Merge to `main`, check the live link in two browsers, record one clip. | A stranger smiles in the first minute and completes style, train, fight without help |

## The big risks

| Risk | Why it is dangerous | How the plan contains it |
|---|---|---|
| **The procedural rig** | Active ragdolls are notoriously hard to tune; Landfall rewrote theirs three times. Every other piece stands on it. ([fights that emerge](fights-that-emerge.md#tensions-and-risks)) | Decision 1: the clay body. A stand up body that moves and collides as one solid, limbs computed with reach and stepping (the fish and Rain World lesson), and a real limp ragdoll for the knock. The actuator API stays the same, so a full active ragdoll can replace it later without touching any brain. Step 2 ends with a go or no go test. |
| **Learning that feels alive** | Real learning is slow and noisy; physics fights are chaotic, so one attempt is a weak signal. A session might change nothing visible. | Learn a small thing (how the default brain chooses and times its moves), not a body from scratch. One picked goal gives one clear score. Early attempts vary widely, so ghosts look different even before they get better. Learning runs in its own worker. |
| **A weak first impression** | Noah's top priority (26). Polish is what usually gets squeezed, and the art direction is not picked yet. | First impressions have their own lane from as early as the yard exists, and lead the list. Gray clay still gets the full lighting, sound and hit feel pass. |
| **Goals that get cheated** | Golems will find silly ways to score: "stay on your feet" by never approaching. | Each goal also requires fighting (hits only count while close). The funny cheats are clips, but the shipped goals must not reward doing nothing. |

Smaller risks: the brain sandbox (no player code runs in this milestone, so it waits) and parallel
threads colliding in the same files (mitigated by lanes below).

## Lanes for parallel threads

Threads work in separate folders behind the contract file, so they rarely touch the same lines.
Exact folder names follow the architecture doc.

| Lane | Owns | Starts after | Depends on |
|---|---|---|---|
| **Core sim and rig** (one thread at a time) | Frame, body, actuators, damage, knock | Step 1 | Contract file |
| **Brain runtime** | Brain host in the sim worker, default brain and abilities, AI fighter brains | Step 1 | Contract file |
| **World and render** | Yard, camera, nameplates, bars, AI mark, bubbles, ambient AI golems | Step 2 | Core sim's golem positions |
| **Trainer** | Learning worker, goal scores, ghosts, keep or undo, goal cards | Step 3 | Brain runtime, core sim |
| **Player UI and save** | Stations, rename, localStorage save | Step 3 | Brain runtime |
| **First impressions** | Art direction applied, lighting, hit feel, sounds, bar and bubble look, the drop in, the trail, load target | Step 2 | World and render |

Merge rules (from the standing git workflow): small PRs, feature branches, self merge, rebase
around each other, and the core sim lane's PRs merge first when they collide.

## Definition of done for Saturday

- [ ] A stranger opens the link and is walking a golem within about 3 s, with no menu, and the first fight comes to them.
- [ ] The first screen is something a stranger would screenshot.
- [ ] They restyle and rename their golem, and it survives a reload.
- [ ] They pick a goal on the train pad, watch the golem learn, and the next fight looks different.
- [ ] They never see code and never need an AI or an account.
- [ ] They win or lose a fight against an AI golem in 15 to 30 s, and the loser is knocked and regens.
- [ ] Every golem, theirs and the AI's, uses the same frame and the same numbers.
- [ ] AI golems are recognizable by their bar's style, without relying on color.
- [ ] Smooth on a mid range laptop, and no console errors on load.
- [ ] Nothing is sent to or stored on a server.

## Decisions

1. **Decided (Noah, 2026-12-05): the clay body.** A stand up body plus computed limbs, real limp
   ragdoll on knock, written in our own vanilla JS. Still procedural, swappable later. The
   alternative was a full active ragdoll with a physics engine (Rapier).
2. **Decided (Noah, 2026-12-05): three goals ship.** **Hit harder**, **Stay on your feet**,
   **Push them out** (the last fits ring outs). Dodge and counter, and blending two goals, are
   parked in [future expansions](future-expansions.md).
3. **Open: the art direction.** Noah picks one direction from the sketches when he is ready. Until
   then the build is gray clay with matte paint, the brand's base look (16), and the first
   impressions lane applies the chosen style whenever it lands.

Already settled: one shared frame (19), the AI mark on the bar (19), no code or AI for players in
this milestone (25), training by goals with local real time learning (23, 24, 25), nothing stored
on a server (24), IMPACT plus falls with a ring out chunk, no deadlines and no cutting for time (27).
