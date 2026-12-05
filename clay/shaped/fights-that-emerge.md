# Fights that emerge

> **Claude's synthesis.** This is an interpretation and refinement of Noah's notes, not Noah's words.
> Main sources: [06 procedural means emergent](../raw/2026-12-05-06-procedural-means-emergent.md) and
> [07 procedural animation transcript](../raw/2026-12-05-07-procedural-animation-transcript.md)
> (the video creator's words, pasted by Noah).
> Also: [visual style lessons](visual-style-lessons.md) (the look side of procedural motion).
> Connected notes: [01 the pitch](../raw/2026-12-05-01-the-pitch.md),
> [02 camera, combat, onboarding](../raw/2026-12-05-02-camera-combat-onboarding.md),
> [03 training ground, two front doors](../raw/2026-12-05-03-training-ground-two-doors.md).
> Research sources are linked inline and listed at the end.

![Chain of joints, then circles, then a living fish](../raw/attachments/2026-12-05-06-procedural-animation-fish.png)

## The idea in one line

A golem fight is never animated. It is what happens when a player's brain, a body made of
connected clay blocks, and the laws of the arena all push on each other at once. (06, 02)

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
| **Body shape** | A size at each point turns a spine into a body; the shape holds as it moves. | Each joint carries a clay block of a chosen size. Styling a golem *is* choosing block sizes, which fits "Style" in the core loop. (01) |
| **Angle constraint** | Limit how far each joint can bend so the body never folds into itself. | Joint limits: elbows bend one way, the waist only twists so far. This is also where personality lives (a stiff golem vs a floppy one). |
| **Curvature-driven fins** | Fin shape is computed from how curved the body is, so the fins react to motion. | Secondary motion computed from the body: ears flop, a cape swings, eyes widen when the golem is hit hard. Pure decoration, zero gameplay cost. |
| **FABRIK + step targets** | Pull a chain toward a target and back to its anchor until it settles. Feet stay planted until the body leaves them behind, then step. | Feet that plant and step on their own, hands that reach for a target the brain chose. |

## What others teach us (research)

| Source | What they do | What we take (refined, not copied) |
|---|---|---|
| **argonautcode, the fish video** | Distance and angle constraints, parametric outlines, FABRIK legs. Open source code. ([video](https://www.youtube.com/watch?v=qlfh_rv6khY), [code](https://github.com/argonautcode/animal-proc-anim)) A Hacker News commenter noted real animals push with muscles along the whole body; the reply was that procedural trades realism for simple, good enough results. ([discussion](https://hn.svelte.dev/item/41080570)) | The method: tiny rules, layered. Also the honesty: we want *alive*, not *realistic*. |
| **Thomas Jakobsen, Hitman ragdolls** | Particles joined by stick constraints, solved by repeating simple local fixes (relaxation) with Verlet integration. Angle limits stopped legs crossing. About 1 to 10 iterations per body, fast and stable. Hits changed how bodies fell. ([article](https://gamedeveloper.com/programming/advanced-character-physics)) | The fish's distance constraints scaled up to a full body that can be hit. Proof the math is cheap enough for the browser. |
| **Landfall (Totally Accurate Battle Simulator)** | Physics ragdolls kept alive by small, separate parts: torque on legs from animation curves (walk), a step handler, a standing handler that pushes the torso up based on head height, and a balance script that steps a foot back when the body tips. Units share code and differ mainly in what triggers their attack. "If everyone doesn't take the game so seriously we can have a lot more fun with it." ([interview](https://gamedeveloper.com/design/how-landfall-games-finds-the-fun-in-physics-engines)) | The closest proof of a goofy, viral, emergent fight game. And the structure: **small interchangeable motor components**, exactly Noah's "many interconnected parts". |
| **Active ragdolls (Gang Beasts, Human Fall Flat)** | Bodies driven by physical forces and joint motors instead of limp ragdolls or canned animation. ([overview](https://medium.com/@junk.u.spam/analysis-of-active-ragdolls-in-games-82c95f8ed7a5), [ragdoll physics](https://en.wikipedia.org/wiki/Ragdoll_physics)) | Muscles with limited strength are where comedy comes from: the golem *tries* and physics *answers*. |
| **NaturalMotion Euphoria (GTA IV, Red Dead, Backbreaker)** | Simulates body, muscles and motor nervous system; motion differs every time, even replaying the same scene. ([Wikipedia](https://en.wikipedia.org/wiki/Euphoria_(software))) | Big studio proof that synthesized motion beats canned reactions. We only need a small, blocky, goofy slice of it. |
| **Rain World** | Creatures built almost entirely in code. A slugcat body is two physics chunks; limbs and tail are drawn on top in code. Behavior comes from AI modules (prey, threat, friends, items, den) with priorities, and produced surprises like a predator obsessed with worms. ([Unity blog](https://unity.com/blog/exploring-procedural-design-rain-world)) | Split **intent** (AI modules) from **body** (code that moves limbs). The surprises are a feature to tune, not a bug to kill. |
| **Toribash** | A turn-based fighting game where you set each joint to relax, hold, contract or extend, and physics plays it out. ([Wikipedia](https://en.wikipedia.org/wiki/Toribash)) | Joint-level control is a real, beloved niche, but too deep for a 2 minute player. Useful as an optional "expert layer", not the default. |
| **David Rosen, Overgrowth (GDC 2014)** | Fluid interactive animation from very few keyframes plus simple procedural techniques. "We really need animation and code to work more closely together." ([talk](https://gamedeveloper.com/design/video-an-indie-approach-to-procedural-animation)) | A tiny indie can do this. Keep a handful of hand-made poses (a wind up, a victory flex) as targets the physics reaches toward, never as playback. |
| **Rapier physics (JS / WASM)** | A web physics engine whose JS version is "fully cross-platform deterministic": same version and same inputs give the same result on every browser and CPU. Caveat: `Math.sin` and friends are not guaranteed to match. ([docs](https://rapier.rs/docs/user_guides/javascript/determinism)) | Emergent **and** repeatable. A fight can be saved as seed + two brains and replayed exactly. See "Replays" below. |

## The golem as a system

Four layers, each simple, each only talking to its neighbours. Emergence happens where they meet.

```
  BRAIN    player's JS (or AI-written from plain language)   decides WHAT
    |      intent: move here, look there, punch, shove, grab, brace, dodge, say "PUNCH TIME"
  MOTOR    game code: step planner, reach (FABRIK), balance    decides HOW to try
    |      targets: where each foot steps, where each hand goes, how hard muscles pull
  BODY     physics: clay blocks + joints with limited strength  decides WHAT REALLY HAPPENS
    |      positions, collisions, knockback, falling over
  SKIN     decoration from body motion (curvature, speed, hits) makes it LOOK alive
           ears flop, cape swings, eyes go wide, dust puffs
```

1. **Brain (intent, never keyframes).** The brain runs on a fixed tick (for example 10 to 20
   times a second) and returns intent, not joint angles. Example shape of a brain output:
   `{ move: [x, z], look: enemy, action: "punch_left", stance: "low", say: "PUNCH TIME" }`.
   This keeps the brain readable for an AI to write from plain language (01) and keeps preset
   golems and builder golems on the same footing in ranked (03).
2. **Motor (the fish rules).** Game code turns intent into targets: FABRIK reaches a hand toward
   the punch target, the step planner places feet, the balance component leans the torso. These
   are Landfall style small components: walk, stand, balance, step, reach, grab.
3. **Body (where the story is written).** Blocky segments with joint motors of **limited
   strength**. The motor asks; physics decides. A punch that lands on a braced golem pushes the
   puncher back. A golem hit mid step falls over. Nobody wrote either outcome.
4. **Skin (free beauty).** Like the fish fins, this layer reads the body and adds motion that
   costs nothing in gameplay. It is where "good visuals" (04) meets procedural.

### Why blocky golems are a gift

- Boxes are the cheapest possible colliders and the easiest bodies to keep stable.
- A golem *is* a chain of clay blocks: the theme and the technique are the same thing.
- Block sizes double as stats and style: a huge fist hits harder but swings slower because it is
  heavier, with no special code. Styling becomes a real choice without breaking "looks never
  change power" (04) **only if** we decide mass is not cosmetic. This is an open question.

## Where the funny comes from

Comedy is the gap between **what the golem meant** and **what physics did**. To make that gap
readable and clippable:

- **Show the intent.** Thought bubbles (03) and a visible wind up tell the audience the plan, so
  the failure is a punchline. "PUNCH TIME" followed by a face plant is the clip.
- **Weak muscles, heavy blocks.** Strength just below what a move needs makes golems wobble,
  overreach and topple. One global "goofiness" dial (muscle strength vs mass) is the single most
  important tuning knob.
- **Hits drain strength.** After a big hit, muscles go soft for a moment (a stagger): the golem
  flops, then visibly pulls itself back together. Getting up is part of the show.
- **Exaggerate the right things.** Knockback can be bigger than real; joint limits can be
  looser than real. Alive, not realistic.
- **Same rules for everyone.** Brains cannot cheat physics. Every surprising moment is earned,
  which is what makes ranked feel fair and clips feel real.

## Replays, links and fairness

If the physics is deterministic (Rapier JS claims cross-platform determinism) and brains are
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
| Canned attack and hit animations | Same every time; the result is written, not emergent | Poses as *targets* the motors reach for |
| Brain sets joint angles directly | Too hard for presets and AI written brains; Toribash depth for everyone | Brain outputs intent; joint control is an optional expert layer later |
| Unlimited muscle strength | Golems become stiff robots; no comedy | Limited strength, drained by hits |
| Randomness without cause | Feels unfair; breaks replays | Seeded randomness only; surprise comes from interaction |
| Realism as a goal | Expensive and less funny | Alive and readable from the tabletop camera (02) |
| Many bespoke systems per golem | Every new golem costs new code | One shared set of motor components; golems differ in body and brain (Landfall's lesson) |

## Tensions and risks

1. **Active ragdolls are hard to tune.** Landfall rewrote their system three times. Budget for
   iteration, and start with the smallest body that can fall over.
2. **Readable from above.** Note 02's high tabletop camera hides some limb detail. Silhouettes,
   big fists, and the skin layer must carry the read.
3. **Determinism is fragile.** One unseeded `Math.random`, one different trig result, one change
   in body creation order, and replays drift. It has to be designed in from day one.
4. **Mass vs "looks never change power" (04).** Physical bodies make size matter. Either cosmetics
   are weightless shells over a standard body, or body shape becomes part of training.
5. **Performance on weak laptops (04).** Two golems of maybe 10 to 15 blocks each is light for
   Rapier; a hub full of golems is not. The hub may need the cheaper fish style chains (kinematic,
   no physics) and save full physics for fights.

## Open questions

1. Is body shape (block sizes, mass) cosmetic or part of a golem's power?
2. What is the intent vocabulary for brains v1? (Proposal: move, look, punch, shove, grab, brace,
   dodge, say.)
3. Should builders ever get joint-level control (a Toribash style expert layer), or is intent
   the permanent contract?
4. How goofy is the default? One global goofiness dial, per arena, or per event ("low gravity
   week")?
5. Do golems in the hub use full physics or the cheaper chain style animation?
6. Is deterministic replay a hard requirement for v1 (it shapes almost every technical choice),
   or a later upgrade?

## Recommendation

Make determinism and the four layer split the two non-negotiables, and prove them with the
smallest possible toy, in three small steps:

1. **One golem stands.** A blocky golem in the browser (three.js or similar, plus Rapier) with
   limited strength muscles, a balance component and stepping feet. It wobbles when shoved.
2. **One golem tries.** A stub brain that only says "walk to the dummy and punch it", feeding
   intent to the motor layer. Watch it fail in funny ways; tune the goofiness dial.
3. **Two golems fight, twice.** Two stub brains, one seed. Run the fight twice and confirm the
   replay matches exactly.

The test for the toy is not "does it look correct" but **"does an unscripted fight make us laugh
within 30 seconds, and does it replay the same way?"** Then refine in passes: watch, name one
impurity, remove it.

## Sources

- argonautcode: [A simple procedural animation technique (video)](https://www.youtube.com/watch?v=qlfh_rv6khY), [animal-proc-anim (code)](https://github.com/argonautcode/animal-proc-anim), [Hacker News discussion](https://hn.svelte.dev/item/41080570)
- Thomas Jakobsen: [Advanced Character Physics](https://gamedeveloper.com/programming/advanced-character-physics)
- Game Developer: [How Landfall Games finds the fun in physics engines](https://gamedeveloper.com/design/how-landfall-games-finds-the-fun-in-physics-engines)
- [Analysis of active ragdolls in games](https://medium.com/@junk.u.spam/analysis-of-active-ragdolls-in-games-82c95f8ed7a5); Wikipedia: [Ragdoll physics](https://en.wikipedia.org/wiki/Ragdoll_physics)
- Wikipedia: [Euphoria (software)](https://en.wikipedia.org/wiki/Euphoria_(software)), [Toribash](https://en.wikipedia.org/wiki/Toribash)
- Unity: [Exploring procedural design in Rain World](https://unity.com/blog/exploring-procedural-design-rain-world)
- Game Developer: [An indie approach to procedural animation (David Rosen)](https://gamedeveloper.com/design/video-an-indie-approach-to-procedural-animation)
- Rapier: [JavaScript determinism](https://rapier.rs/docs/user_guides/javascript/determinism)
