# Fights that emerge

> **Claude's synthesis.** This is an interpretation and refinement of Noah's notes, not Noah's words.
> Main sources: [06 procedural means emergent](../raw/2026-12-05-06-procedural-means-emergent.md) and
> [07 procedural animation transcript](../raw/2026-12-05-07-procedural-animation-transcript.md)
> (the video creator's words, pasted by Noah), and
> [09 parts, physics, player abilities](../raw/2026-12-05-09-parts-physics-player-abilities.md).
> Also: [visual style lessons](visual-style-lessons.md) (the look side of procedural motion).
> Connected notes: [01 the pitch](../raw/2026-12-05-01-the-pitch.md),
> [02 camera, combat, onboarding](../raw/2026-12-05-02-camera-combat-onboarding.md),
> [03 training ground, two front doors](../raw/2026-12-05-03-training-ground-two-doors.md),
> [04 the world is the landing page](../raw/2026-12-05-04-world-is-the-landing-page.md),
> [08 shared world, knocks, health bars](../raw/2026-12-05-08-shared-world-knocks-health-bars.md).
> Research sources are linked inline and listed at the end.

![Chain of joints, then circles, then a living fish](../raw/attachments/2026-12-05-06-procedural-animation-fish.png)

## The idea in one line

A golem fight is never animated. It is what happens when a player's brain and abilities, a body
made of connected clay parts, and honest physics all push on each other at once. (06, 09, 02)

## What "procedural" means in Goofy Golems

Not the dictionary word (generated content). Noah's meaning: *the emergent behavior at the end
of a system with many interconnected parts working.* (06) The fish is the picture of it: a few
points, a few simple rules, and something that looks alive comes out the other end. (06, 07)

So note 02's "you just watch him fight a procedural" now reads: **you watch an emergent fight.**
Nobody, not even the person who wrote the brain, knows exactly how it will look.

Working definition, for use in every later design choice:

> **Procedural = we write the rules, never the result.**

## The fish lesson, step by step

The video (07) builds a living creature from five small ideas. Each one maps to a golem.

| Step in the video | What it does | Golem version |
|---|---|---|
| **Distance constraint** | Keep a point a set distance from an anchor. Move the anchor and the point "follows" on its own: behavior emerges from one rule. | Every block of the golem stays a fixed distance from the block it is attached to. |
| **Chained constraints** | Many constraints in a row become a spine that follows its head. | Arms, tails, antennae, a dangling hat strap, a moss beard: chains that trail behind motion for free. |
| **Body shape** | A size at each point turns a spine into a body; the shape holds as it moves. | Each joint carries a physical clay part (the frame). Style is a weightless shell dressed over it, so looks never change the body (09). |
| **Angle constraint** | Limit how far each joint can bend so the body never folds into itself. | Joint limits: elbows bend one way, the waist only twists so far. This is also where personality lives (a stiff golem vs a floppy one). |
| **Curvature-driven fins** | Fin shape is computed from how curved the body is, so the fins react to motion. | Secondary motion computed from the body: ears flop, a cape swings, eyes widen when the golem is hit hard. Pure decoration, zero gameplay cost. |
| **FABRIK + step targets** | Pull a chain toward a target and back to its anchor until it settles. Feet stay planted until the body leaves them behind, then step. | Feet that plant and step on their own, hands that reach for a target the brain chose. |

## What others teach us (research)

| Source | What they do | What we take (refined, not copied) |
|---|---|---|
| **argonautcode, the fish video** | Distance and angle constraints, parametric outlines, FABRIK legs. Open source code. ([video](https://www.youtube.com/watch?v=qlfh_rv6khY), [code](https://github.com/argonautcode/animal-proc-anim)) A Hacker News commenter noted real animals push with muscles along the whole body; the reply was that procedural trades realism for simple, good enough results. ([discussion](https://hn.svelte.dev/item/41080570)) | The method: tiny rules, layered. The fish's chains suit decoration and hub crowds; fights need real muscles and physics, since Noah wants a realistic simulation (09). |
| **Thomas Jakobsen, Hitman ragdolls** | Particles joined by stick constraints, solved by repeating simple local fixes (relaxation) with Verlet integration. Angle limits stopped legs crossing. About 1 to 10 iterations per body, fast and stable. Hits changed how bodies fell. ([article](https://gamedeveloper.com/programming/advanced-character-physics)) | The fish's distance constraints scaled up to a full body that can be hit. Proof the math is cheap enough for the browser. |
| **Landfall (Totally Accurate Battle Simulator)** | Physics ragdolls kept alive by small, separate parts: torque on legs from animation curves (walk), a step handler, a standing handler that pushes the torso up based on head height, and a balance script that steps a foot back when the body tips. Units share code and differ mainly in what triggers their attack. "If everyone doesn't take the game so seriously we can have a lot more fun with it." ([interview](https://gamedeveloper.com/design/how-landfall-games-finds-the-fun-in-physics-engines)) | The closest proof of a goofy, viral, emergent fight game. And the structure: **small interchangeable motor components**, exactly Noah's "many interconnected parts". |
| **Active ragdolls (Gang Beasts, Human Fall Flat)** | Bodies driven by physical forces and joint motors instead of limp ragdolls or canned animation. ([overview](https://medium.com/@junk.u.spam/analysis-of-active-ragdolls-in-games-82c95f8ed7a5), [ragdoll physics](https://en.wikipedia.org/wiki/Ragdoll_physics)) | Muscles with limited strength are where comedy comes from: the golem *tries* and physics *answers*. |
| **NaturalMotion Euphoria (GTA IV, Red Dead, Backbreaker)** | Simulates body, muscles and motor nervous system; motion differs every time, even replaying the same scene. ([Wikipedia](https://en.wikipedia.org/wiki/Euphoria_(software))) | Big studio proof that synthesized motion beats canned reactions. We only need a small, blocky, goofy slice of it. |
| **Rain World** | Creatures built almost entirely in code. A slugcat body is two physics chunks; limbs and tail are drawn on top in code. Behavior comes from AI modules (prey, threat, friends, items, den) with priorities, and produced surprises like a predator obsessed with worms. ([Unity blog](https://unity.com/blog/exploring-procedural-design-rain-world)) | Split **intent** (AI modules) from **body** (code that moves limbs). The surprises are a feature to tune, not a bug to kill. |
| **Toribash** | A turn-based fighting game where you set each joint to relax, hold, contract or extend, and physics plays it out. ([Wikipedia](https://en.wikipedia.org/wiki/Toribash)) | Joint-level control is a real, beloved niche, but too deep for a 2 minute player. Useful as an optional "expert layer", not the default. |
| **David Rosen, Overgrowth (GDC 2014)** | Fluid interactive animation from very few keyframes plus simple procedural techniques. "We really need animation and code to work more closely together." ([talk](https://gamedeveloper.com/design/video-an-indie-approach-to-procedural-animation)) | A tiny indie can do this. Keep a handful of hand-made poses (a wind up, a victory flex) as targets the physics reaches toward, never as playback. |
| **Rapier physics (JS / WASM)** | A web physics engine whose JS version is "fully cross-platform deterministic": same version and same inputs give the same result on every browser and CPU. Caveat: `Math.sin` and friends are not guaranteed to match. ([docs](https://rapier.rs/docs/user_guides/javascript/determinism)) | Emergent **and** repeatable. A fight can be saved as seed + two brains and replayed exactly. See "Replays" below. |

## Built in vs player built (09)

Noah's rule: the game itself only provides **basic movement and interactions**. Punch, shove,
grab, throw and block are **abilities that players program**. The game ships defaults, players
customize them or build their own, ideally with AI. The core foundation is just *the golem
interacting with the world*. (09)

This is the cleanest possible version of "we write the rules, never the result": not even the
punch is ours.

### What "realistic simulation" means here

Noah: a realistic simulation, not a fantasy MOBA, so no unique abilities that go against reality
or the simulation. (09) *Claude's reading:*

- **Realistic means consistent, not lifelike.** Every golem obeys the same physics. No ability
  can do something a body could not do: no teleports, no fireballs, no force at a distance, no
  setting your own speed. If a golem flies across the arena, something hit it hard enough.
- **Goofy still fits.** The comedy comes from clumsy blocky bodies, limited muscles and dumb
  brains inside honest physics, not from cheating physics. (02)
- **Variety lives in rules, not powers.** Events change the world, never the golem: note 03's
  "no punching, only shoving" week, or a slippery arena. Same laws for everyone in the match.
- **Health and knocks come from impacts.** Note 08's HP bars fit if damage is computed from how
  hard parts are hit (impulse above a threshold), not from an ability's damage number. A knocked
  golem's muscles go limp for a few seconds, then the built in get up reflex runs. (08)

## The golem as a system

Five layers. Two belong to the player, three to the game. Each only talks to its neighbours, and
emergence happens where they meet.

```
  PLAYER   BRAIN       decides WHAT       "he's close and off balance: shove"
           ABILITIES   decides HOW        shove = crouch, both hands to chest, step in
  ---------------------------------------------------------------- the actuator API
  GAME     ACTUATORS   bounded muscles    reach, grip, tone, lean, step, joint drive
           BODY        decides WHAT       clay parts, joints, gravity, collisions, HP
                       REALLY HAPPENS
           SKIN        makes it LOOK      shell cosmetics, flop, dust, thought bubbles
                       alive
```

1. **Brain (player).** Reads the senses and picks what to do, on a fixed tick (for example 10 to
   20 times a second). Can be AI written from plain language. (01)
2. **Abilities (player, with shipped defaults).** Small programs that turn "shove" into a
   sequence of actuator calls over time. This is where the fish lesson lives for players: chain a
   few simple actions and a move appears. Open brains (03) become open abilities too: fork a
   famous punch.
3. **Actuators (game).** The fixed, small set of verbs below. Every call is bounded by the body's
   muscles and stamina. This line is the contract between player code and the simulation.
4. **Body (game).** Physics decides the outcome. A punch into a braced golem pushes the puncher
   back. A golem hit mid step falls. Nobody wrote either.
5. **Skin (game).** The cosmetic shell and decoration that reads the body's motion, like the
   fish's fins. (06, 07)

## The minimal actuator API (proposal)

Design goal: the **fewest verbs** from which every move in Noah's list can be composed, each
one physically honest. Everything below is a v0 proposal, names included.

### Built in, always on (the foundation)

- **Locomotion:** `move(direction, speed)` and `face(target)`. Walking, turning, stepping feet
  (FABRIK legs with step targets, 07) are handled by the game. This is the WASD layer too (02).
- **Reflexes:** balance (stay upright when possible), step to recover, get up after a fall or a
  knock (08). Landfall style small components. A brain can lower them (go limp) but not exceed
  physics.
- **Basic interactions:** bumping into things, and using world objects such as portals and
  style stations (04).

### Actuators (the only verbs abilities can use)

| Verb | What it does | Physical limit |
|---|---|---|
| `reach(limb, target, {speed, strength})` | Moves a hand or foot toward a point; FABRIK picks the joint angles, muscles try to get there | Limb length, max muscle torque, stamina |
| `grip(hand, on)` | Hand holds whatever it is touching right now; does nothing if touching nothing | Breaks when pulled harder than grip strength |
| `tone(amount)` | Overall muscle stiffness, from limp to fully braced | Bracing costs stamina over time |
| `lean(direction, amount)` and `crouch(amount)` | Shifts the center of mass | Can tip you over; balance reflex fights back |
| `drive(joint, {angle, stiffness})` | Direct control of one joint, for experts | Joint limits, max torque |
| `say(text)` | Thought bubble (03) | Cosmetic only |

### Senses (read only)

`self` (part poses and velocities, balance margin, contacts, what each hand grips, HP, stamina),
`nearby()` (golems and objects inside a vision cone), `ray(from, to)`, the tick number, and a
seeded `rng`. Also what the debug overlays in note 03 draw: vision range, aim, tracked enemy.

### Never available

Setting positions or velocities, forces at a distance, reading another golem's brain, the real
clock, unseeded randomness. These would break reality (09) or deterministic replays.

### Noah's five moves, composed

| Ability | Composed from |
|---|---|
| **Punch** | lean back + reach hand behind (wind up), then lean forward + fast strong reach to target, then reach back to guard |
| **Shove** | crouch + both hands reach the target's chest + move forward + tone up |
| **Grab** | reach hand to a part of the target + grip on |
| **Throw** | grab + lean and twist the torso (drive) + grip off at the right moment |
| **Block** | both forearms reach between self and threat + tone up + crouch |

A shipped default might look like this (illustrative only; the real shape of the API is open):

```js
// Default punch. Every golem starts with it; players fork and tune it.
export function* punch(g, target, hand = "right") {
  g.lean(g.awayFrom(target), 0.3);                         // weight back
  yield* g.reach(hand, g.behind(hand), { speed: 0.5 });    // wind up
  g.say("PUNCH TIME");
  g.lean(g.toward(target), 0.6);                           // weight forward
  yield* g.reach(hand, target.head, { speed: 1, strength: 1 });
  yield* g.reach(hand, g.guard(hand), { speed: 0.6 });     // recover
}
```

The wind up is not an animation: it is a lean and a reach, so a golem shoved mid wind up loses
its balance for real, and the thought bubble tells the audience what it *meant* to do.

### "Build their own UI with AI" (09)

*Claude's reading:* in the Training Ground (03), a player asks AI to build a small panel for
their golem's abilities: sliders for wind up length or grip strength, buttons to test a move on
a dummy, custom readouts (stamina, balance). Since a fighting golem is not player controlled
(02), this UI is for building, tuning and watching, not for pressing buttons mid fight. Whether
players can trigger their own abilities while roaming outside combat is an open question.

## Frame and shell: cosmetic and physical at once

Noah wants style to be purely cosmetic (09) **and** golems built from parts and physics (09).
Those only conflict if the parts you style are the parts that collide. Recommendation: split
every golem in two.

| | **Frame** (physics) | **Shell** (style) |
|---|---|---|
| What | The parts: torso, head, arms, legs, hands, joints | Colors, materials, hats, faces, decals, trims, the visible surface |
| Has mass and collision | Yes | Never |
| Affects power | Yes, it is the body physics simulates | Never |
| Who chooses | A standard frame for everyone in v1 (see open questions) | The player, freely, in the world (04) |

Rules that keep style honest:

- **Shells weigh nothing and never collide.** A huge hat cannot block a punch.
- **What you see is what gets hit.** A shell must stay within a small margin of the frame's
  silhouette, so a cosmetic cannot hide or fake a hitbox.
- **The frame is still a chain of blocky parts**, so the fish lesson, the clay theme and cheap
  colliders all still hold. Styling stops being "choose block sizes" and becomes "dress the
  blocks".

Open: whether frames stay standard forever, or become something players build within a budget
(for example weight classes, or a fixed number of mass and strength points). Either way it is
training, never style.

## Where the funny comes from

Comedy is the gap between **what the golem meant** and **what physics did**. Honest physics
makes that gap real; the job is to make it readable and clippable:

- **Show the intent.** Thought bubbles (03) and a visible wind up tell the audience the plan, so
  the failure is a punchline. "PUNCH TIME" followed by a face plant is the clip.
- **Clumsy bodies, limited muscles.** Blocky parts and muscles just strong enough make golems
  wobble, overreach and topple without any fake force. Muscle strength against part mass is the
  most important tuning knob, and it applies to everyone equally.
- **Player code is funny.** Abilities written by players and AI will be wrong in creative ways.
  A throw that releases a tick too late throws the thrower. That is content, not a bug.
- **Knocks are a show.** At 1 HP the golem goes limp, then visibly pulls itself back together
  (08). Getting up is part of the clip.
- **Same rules for everyone.** No ability can cheat physics (09), so every surprising moment is
  earned. That makes ranked feel fair and clips feel real.

## Replays, links and fairness

If the physics is deterministic (only Rapier's `-deterministic` build guarantees cross-platform determinism; see [tech architecture](tech-architecture.md#3-physics-engine)) and brains are
deterministic too (seeded random provided by the game, no clock access, our own trig instead of
`Math.sin`), then **a whole fight is just: engine version + arena + seed + two brains.**

That one property pays for several notes at once:

- **Challenge links (02):** a link carries a fight, and every viewer sees the exact same fight.
- **Clips and slow motion (03):** replay any moment, frame by frame, from any camera angle.
- **Ranked fairness (01):** a server can re-run a reported fight and check the result.
- **Training Ground (03):** change one line of the brain and re-run the same fight to see the
  difference. That is the best debugger a builder could ask for.

This partly answers open question 3 in [themes](themes.md) (where the brain runs): it can run in
the browser for play and be re-run on a server for ranked. Not verified yet; needs a prototype.

## Refinement pass: impurities removed

Applying Noah's definition (many small changes, removing impurities until pure, 04):

| Impurity | Why it is impure | Replaced by |
|---|---|---|
| Canned attack and hit animations | Same every time; the result is written, not emergent | Abilities that compose actuator calls |
| Built in punch, shove, grab, throw, block | The game would be writing the result (09) | Player programmed abilities, with shipped defaults (09) |
| Unique or fantasy abilities | Breaks the simulation (09) | Only physically bounded actuators |
| Fake forces and exaggerated knockback | Cheats physics; "realistic simulation" (09) | Clumsy bodies and limited muscles inside honest physics |
| Cosmetics with mass or collision | Style would change power (09) | Weightless shell over a physical frame |
| Brains forced to drive every joint | Too hard for presets and AI written code | `reach` and reflexes by default; `drive` for experts |
| Unlimited muscle strength | Golems become stiff robots; no comedy | Bounded torque and stamina |
| Randomness without cause | Feels unfair; breaks replays | Seeded randomness only; surprise comes from interaction |
| Many bespoke systems per golem | Every new golem costs new code | One shared set of actuators and reflexes (Landfall's lesson) |

## Tensions and risks

1. **Active ragdolls are hard to tune.** Landfall rewrote their system three times. Budget for
   iteration, and start with the smallest body that can fall over.
2. **Readable from above.** Note 02's high tabletop camera hides some limb detail. Silhouettes,
   big fists, and the skin layer must carry the read.
3. **Determinism is fragile.** One unseeded `Math.random`, one different trig result, one change
   in body creation order, and replays drift. It has to be designed in from day one.
4. **Defaults decide the meta.** Most players never edit an ability, so the shipped punch is what
   most fights look like. Defaults must be good, readable and forkable, but not optimal.
5. **The actuator API is the hardest thing to change later.** Every player ability depends on
   it. Keep it tiny, version it, and add verbs only when a real ability cannot be built without one.
6. **Performance on weak laptops (04).** Two golems of maybe 10 to 15 parts each is light for
   Rapier; a hub full of golems (08) is not. The hub may need the cheaper fish style chains
   (kinematic, no physics) and save full physics for fights.

## Open questions

1. ~~Is body shape cosmetic or part of a golem's power?~~ **Answered (09):** style is purely
   cosmetic; golems are built from parts and physics. Recommended split: physical frame,
   weightless shell. New question: **is the frame standard for everyone, or built by players
   within a budget** (weight classes, mass and strength points)?
2. ~~What is the intent vocabulary for brains?~~ **Reframed by 09:** punch, shove, grab, throw and
   block are player abilities. The open question is now **whether the actuator list above is
   the right minimal set**, and how abilities are written (generators over ticks, a timeline, or
   something friendlier for AI).
3. ~~Should builders ever get joint level control?~~ **Proposed:** yes, through `drive`, inside
   the same physical limits. Confirm.
4. ~~How goofy is the default?~~ **Partly answered (09):** realistic simulation, same laws for all.
   Still open: who tunes muscle strength against mass, and can events change world rules
   (gravity, friction) for everyone in a match?
5. Do golems in the hub use full physics or the cheaper chain style animation?
6. Is deterministic replay a hard requirement for v1 (it shapes almost every technical choice),
   or a later upgrade?
7. Can players trigger their own abilities while roaming outside combat (WASD, 02), or only
   their brain uses them?
8. How is HP damage computed from impacts so it feels fair and readable (08)? **Explored in**
   [damage and fight feel](damage-and-fight-feel.md): five concepts to test live in a fight lab demo.

## Recommendation

Make three things non negotiable: **determinism**, the **frame and shell split**, and a **tiny,
versioned actuator API** that the game's own default abilities must use too (if our punch needs
a hidden verb, players are cheated). Then prove it with the smallest toy, in three steps:

1. **One golem stands.** A standard blocky frame in the browser (three.js or similar, plus Rapier)
   with bounded muscles, balance and stepping reflexes, and `move`. It wobbles when shoved.
2. **One golem punches.** Implement `reach`, `lean`, `tone` and `grip`, then write the default
   punch and shove *as player code* against those verbs only. If they cannot be written without
   a new verb, the API is wrong; fix the API, not the ability.
3. **Two golems fight, twice.** Two stub brains using the default abilities, one seed. Run the
   fight twice and confirm the replay matches exactly.

The test for the toy is not "does it look correct" but **"does an unscripted fight make us laugh
within 30 seconds, does it replay the same way, and could a player have written every move?"**
Then refine in passes: watch, name one impurity, remove it.

## Sources

- argonautcode: [A simple procedural animation technique (video)](https://www.youtube.com/watch?v=qlfh_rv6khY), [animal-proc-anim (code)](https://github.com/argonautcode/animal-proc-anim), [Hacker News discussion](https://hn.svelte.dev/item/41080570)
- Thomas Jakobsen: [Advanced Character Physics](https://gamedeveloper.com/programming/advanced-character-physics)
- Game Developer: [How Landfall Games finds the fun in physics engines](https://gamedeveloper.com/design/how-landfall-games-finds-the-fun-in-physics-engines)
- [Analysis of active ragdolls in games](https://medium.com/@junk.u.spam/analysis-of-active-ragdolls-in-games-82c95f8ed7a5); Wikipedia: [Ragdoll physics](https://en.wikipedia.org/wiki/Ragdoll_physics)
- Wikipedia: [Euphoria (software)](https://en.wikipedia.org/wiki/Euphoria_(software)), [Toribash](https://en.wikipedia.org/wiki/Toribash)
- Unity: [Exploring procedural design in Rain World](https://unity.com/blog/exploring-procedural-design-rain-world)
- Game Developer: [An indie approach to procedural animation (David Rosen)](https://gamedeveloper.com/design/video-an-indie-approach-to-procedural-animation)
- Rapier: [JavaScript determinism](https://rapier.rs/docs/user_guides/javascript/determinism)
