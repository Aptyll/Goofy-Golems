# Training in the world

> **Claude's synthesis.** This is an interpretation and refinement of Noah's notes, not Noah's words.
> Main sources: [16 train two ways, gray golems](../raw/2026-12-05-16-train-two-ways-gray-golems.md) and
> [17 presets improve through play](../raw/2026-12-05-17-presets-improve-through-play.md) and
> [18 golem memory persists](../raw/2026-12-05-18-golem-memory-persists.md).
> Connected notes: [01 the pitch](../raw/2026-12-05-01-the-pitch.md),
> [02 camera, combat, onboarding](../raw/2026-12-05-02-camera-combat-onboarding.md),
> [03 training ground, two front doors](../raw/2026-12-05-03-training-ground-two-doors.md),
> [04 the world is the landing page](../raw/2026-12-05-04-world-is-the-landing-page.md),
> [08 shared world, knocks, health bars](../raw/2026-12-05-08-shared-world-knocks-health-bars.md),
> [09 parts, physics, player abilities](../raw/2026-12-05-09-parts-physics-player-abilities.md),
> [10 quick ranked fights](../raw/2026-12-05-10-quick-ranked-fights.md),
> [11 ranked is 1v1](../raw/2026-12-05-11-ranked-is-1v1.md),
> [12 tech stack](../raw/2026-12-05-12-tech-stack.md),
> [13 free to play, cosmetics, browser only](../raw/2026-12-05-13-free-to-play-cosmetics-browser.md).
> Builds on [fights that emerge](fights-that-emerge.md) (brain, abilities, actuators, determinism)
> and [a living world](a-living-world.md) (sim in a worker, every golem is a player slot).
> Research sources are linked inline and listed at the end.

## The idea in one line

You teach your golem two ways: **you write** its brain, and **it practices** on a train pad in the
world, glowing blue, until the numbers in your brain get better. (16)

## Two meanings of "train" (16)

| | **Write** (authoring) | **Practice** (in-world training) |
|---|---|---|
| Who changes the brain | You, or AI on your behalf (01) | The golem, by running the simulation |
| Where | The Training Ground code view (03) | A train pad in the world (04) |
| What changes | Anything: logic, abilities, thought bubbles | Only what you let it change (see "knobs" below) |
| What you see | Code beside golem, live reload (03) | Your golem glowing blue, sparring with ghost copies of itself |
| Speed | Instant | Minutes, like a montage |

They are one loop, not two features: **write a plan, let the golem practice it, read what it
learned, write the next plan.** That loop is the builder's whole game.

## The honest constraint: a golem cannot rewrite its own code

Noah's words are "improving the code by running the simulation in real time" (16). Taken literally,
having a learning algorithm write new JavaScript is not feasible in a browser today. There are three
things that *are* feasible, from cheapest to most ambitious:

1. **Tune numbers the code already has.** The brain marks some values as tunable. Training
   searches for better values by trying them in the simulation. Fast, cheap, readable, safe.
2. **Grow a small learned reflex.** The brain owns a tiny neural network (a few hundred numbers)
   and calls it for one job, like "which way to dodge". Training adjusts its weights. A black box,
   but a small, boxed one.
3. **Have an AI propose code edits and let the sim judge them.** This is the literal version of
   Noah's sentence. DeepMind's AlphaEvolve does exactly this for algorithms: a language model
   proposes changes to code, automated evaluators score each one, and the best survive and get
   mutated again ([DeepMind](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/),
   [paper](https://arxiv.org/abs/2506.13131)). For us the evaluator is a fight. Powerful and
   funny, but it needs a server and paid model calls per attempt.

**Recommendation:** ship 1, add 2 when players outgrow it, and treat 3 as the premium "coach"
that grows out of the existing "ask AI to write my brain" feature (01). All three share the same
pad, the same blue glow and the same ghosts, so the player never sees the seams.

## Knobs: how learning writes back into a readable brain

The refinement that makes everything else work:

> **The golem does not rewrite your code. It turns your knobs.**

A brain declares its knobs with a range. Training only ever moves knobs inside their ranges.

```js
// Knobs are numbers the golem is allowed to practice.
const windup   = knob("windup",   0.35, { min: 0.1, max: 0.8 });  // seconds
const keepAway = knob("keepAway", 1.6,  { min: 0.8, max: 3.0 });  // meters
const greed    = knob("greed",    0.5,  { min: 0,   max: 1 });    // how often it commits

export function think(g, foe) {
  if (g.distanceTo(foe) > keepAway) return g.move(g.toward(foe), 1);
  if (g.rng() < greed) return g.ability("punch", foe, { windup });
  g.say("waiting for an opening");
}
```

When practice ends, the result is shown as a **diff**, the same way a builder reads any change:

```diff
- const windup   = knob("windup",   0.35, ...
+ const windup   = knob("windup",   0.22, ...   // learned: 41 rounds vs Charger
- const greed    = knob("greed",    0.5,  ...
+ const greed    = knob("greed",    0.81, ...
```

You accept it, reject it, or keep it as a branch. **Training proposes, you commit.** That keeps
the brain readable forever, makes every learned change explainable ("it learned to punch sooner
and commit more"), and keeps open brains (03) forkable: a famous golem's knob values are part of
what you fork.

Learned reflexes (option 2) follow the same rule: they live in a separate, named file the brain
calls (`g.reflex("dodge", inputs)`), shown in the Training Ground as a small heatmap, with a fixed
size so nobody can hide a whole brain inside one.

## What learning is feasible in the browser (research)

| Method | What it is | Fit for golems |
|---|---|---|
| **Evolution strategies (ES)** | Jitter the parameters with noise, score each variant, move toward the better ones. Only needs forward runs, no gradients, and workers share only a few scores. OpenAI found it rivals standard RL on MuJoCo and Atari, is simpler, and is less sensitive to settings, though up to about 10x less sample efficient ([OpenAI](https://openai.com/index/evolution-strategies), [paper](https://arxiv.org/abs/1703.03864)). | **Best fit.** A fight is a black box that returns a score. ES does not care that physics is not differentiable. |
| **CMA-ES** | An ES that learns which directions in parameter space are promising. A standard default population is 4 + 3 ln(n), so about 10 tries per generation for 10 knobs ([Hansen tutorial](https://arxiv.org/abs/1604.00772)). | **Best fit for knobs** (roughly up to a few dozen numbers). Small, robust, tiny code. |
| **Neuroevolution / NEAT** | Evolve network weights and also the network's shape. SethBling's MarI/O learned a Super Mario World level in 34 generations, with the network drawn on screen ([Engadget](https://www.engadget.com/2015/06/17/super-mario-world-self-learning-ai), [Vice](https://www.vice.com/en/article/this-ai-used-neuroevolution-to-teach-itself-how-to-play-super-mario-world)). JS libraries exist, such as Neataptic ([README](https://unpkg.com/neataptic1.4.0/README.md)); its maintenance status needs checking. | Wonderful to watch. Growing topology is harder to bound for ranked; a **fixed size** net trained by ES gets most of the value. Later. |
| **Deep RL (PPO etc.) with TensorFlow.js** | Gradient based learning from rewards on every step. TF.js can train inside a Web Worker so the page stays smooth ([TF.js guide](https://tensorflow.org/js/tutorials/training/web_worker)). | Poor fit for v1. Sample hungry, fiddly to tune, a heavy dependency, and GPU backends can break determinism (see fairness). |
| **AI code edits judged by the sim** | AlphaEvolve style: model proposes code, evaluator scores it ([DeepMind](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)). | The literal dream. Server side, costs money per attempt. Later, as a "coach". |

### Can it run in real time? A rough budget (estimate, needs a prototype)

- A ranked fight is 15 to 30 seconds (10). Say one practice round is 20 seconds.
- CMA-ES on 10 knobs wants about 10 attempts per generation.
- If the pad shows **8 ghost pairs sparring at once** (ghosts do not touch each other), one
  generation takes about one or two rounds, so about **2 to 3 generations a minute** in real time.
- A noticeable improvement on a few knobs plausibly takes **tens of generations: roughly 10 to 30
  minutes.** That suits "leave it on the pad while you stream" and is too slow for "watch it get
  good in 30 seconds".
- Option: a **fast forward** toggle runs extra rounds headless in the worker, faster than real
  time, while the pad keeps showing the best ones. How much faster depends on Rapier's cost for
  ~16 ragdolls on a weak laptop. Unverified.

Real time is the show; fast forward is the work. Both use the same simulation.

## What does it practice against? Drills are the reward

Learning needs a score. Note 03 already designed them: **drills and dummies.**

- **Drills become rewards.** "Land 3 punches", "dodge for 10 seconds", "corner a runner" (03) are
  each a scoring rule. Standing on a pad means picking a drill.
- **Dummies become opponents.** Still, runner, charger, dodger (03).
- **Your past selves become sparring partners.** OpenAI's sumo agents learned tackling, ducking
  and faking from self-play, and trained against older copies of themselves so they did not
  over-fit one rival ([OpenAI](https://openai.com/index/competitive-self-play)). Unity ML-Agents
  keeps a buffer of past snapshots for the same reason and tracks progress with an Elo score
  ([Unity](https://unity.com/blog/engine-platform/training-intelligent-adversaries-using-self-play-with-ml-agents)).
  For us: a **ghost league** of your golem's last few committed versions, with a practice Elo
  that never touches the real ladder.
- **Real golems' recordings,** later. Forza's Drivatars learn from how a player actually drives,
  live in the cloud as small weight sets, and fill races when the player is offline
  ([Game Developer](https://gamedeveloper.com/design/how-forza-s-drivatar-actually-works)). A
  willing opponent's committed brain (open brains, 03) can be a pad opponent the same way.

## The funniest part: golems will cheat the drill

When a learner satisfies the letter of a goal instead of the intent, researchers call it
**specification gaming**. DeepMind's list includes a boat that circles forever hitting reward
blocks instead of finishing the race, and a simulated walker that hooks its legs together and
slides along the ground ([DeepMind](https://deepmind.google/discover/blog/specification-gaming-the-flip-side-of-ai-ingenuity/)).

For a research lab this is a bug. **For Goofy Golems it is the best content we have.** "Dodge for
10 seconds" will produce a golem that learns to lie face down in the corner. That is a clip. And
fixing it (adding "and stay standing" to the drill, or narrowing a knob's range) is the craft that
separates a builder from a player. Because physics is honest (09), every cheat is a real
discovery, never a glitch.

## Presets learn too (17)

Noah: presets should be able to improve through play and training. (17) Knobs make this almost
free, because **every preset brain ships with its knobs already declared.** A player who never
opens code still owns a golem that gets better.

- **Train pad, no code.** A preset player stands on a pad, picks a drill from a short list
  ("hit harder", "stop falling over", "chase runners"), and watches the blue ghosts. The result
  is shown as plain words and a before and after replay ("punches sooner, keeps more distance"),
  not a diff. One button: keep or undo.
- **Learning through play.** Every casual scuffle and AI fight is also a practice round. After
  each one, the preset takes one small, bounded step on its knobs toward what worked (one
  evolution strategy step per fight, with the fight as the score). Your golem slowly develops a
  style from how it has been fighting, the way a Drivatar picks up its driver's habits
  ([Game Developer](https://gamedeveloper.com/design/how-forza-s-drivatar-actually-works)).
- **Cheer and boo** (see watchability) are the feeling based door: they nudge the score toward
  what the player liked, so a preset can be taught to be bold or careful without words.
- **Ranked stays clean.** Learning happens between fights, never during one; the brain still locks
  at the ring. Ranked results may count as practice rounds for the player's own golem, since the
  knobs stay inside the same bounds as everyone else's.
- **Always reversible.** A history of knob versions with a "go back to yesterday's golem" button,
  because learning through play can also learn bad habits.
- **Graduation.** When a preset player opens the code view, they find their own golem's knobs
  already tuned by their fights. Learning through play is the bridge from the player door to the
  builder door (03).

This also helps open question 4 in [themes](themes.md) (presets vs scripting on one ladder):
presets are no longer frozen, so the gap to builders is the *plan*, not whether the golem improves.

## A golem that remembers (18)

Noah: a golem's memory is kept and improved with every fight, its brain goes with it wherever you
go, and the whole thing is a persistent world, like an MMO. (18)

### What travels with the golem

One golem is one record, the same everywhere: in the yard, on a pad, in a scuffle, in ranked.

| Part | What it is | Changes when |
|---|---|---|
| **Code** | Brain and abilities, written by you or AI (01, 09) | You commit |
| **Knobs** | The tunable numbers (see above) | Pad sessions and every fight (17) |
| **Reflexes** | Small learned networks, later | Pad sessions |
| **Memory** | A small notebook the brain can read and write: rivals and their habits, what worked, scars and streaks | After every fight |
| **History** | Every committed version, lineage, fight log | Always, append only |

Memory is plain data the brain uses, for example:

```js
// After a fight, the brain writes what it learned about this rival.
export function afterFight(g, foe, result) {
  const note = g.memory.rivals[foe.id] ?? { fights: 0, charges: 0 };
  note.fights += 1;
  if (result.foeChargedFirst) note.charges += 1;
  g.memory.rivals[foe.id] = note;
}

// Next time, it remembers.
export function think(g, foe) {
  const note = g.memory.rivals[foe.id];
  if (note && note.charges / note.fights > 0.6) g.say("he always charges. not today.");
  // ...
}
```

Preset brains ship with good memory habits built in, so a no-code golem also "remembers that guy".
A thought bubble that recalls a past fight is a story the audience gets for free.

### Every fight improves it

After each fight (scuffle, AI fight or ranked) two things happen: the knobs take one small,
bounded step toward what worked (the learning through play from note 15, now for every golem),
and the brain's `afterFight` writes to memory. Builders who want full control can switch the
automatic knob step off and train only on pads; memory writes are their own code anyway.

### Where it lives: now and later

The same plain data, in three homes over time (rule 4 of
[a living world](a-living-world.md#five-rules-for-the-code-proposal): state is plain data):

1. **Now, single player:** the golem record lives in the browser's IndexedDB, with export and
   import as a file, so nothing is lost if the browser is cleared. No sign-in needed (02).
2. **On sign-in:** the anonymous golem is claimed and copied to the server, which becomes the owner.
3. **Later, MMO:** the Node backend on Railway (12) stores every golem record. The server runs
   ranked fights and writes the memory and knob updates from the result itself, so they cannot be
   forged. The browser keeps a cache.

### Fairness of persistent learning in ranked

- **Bounded memory.** A fixed size (for example a few kilobytes), so persistence cannot become an
  unbounded advantage. Old entries fade or get overwritten, the way Drivatars weight older data less
  ([Game Developer](https://gamedeveloper.com/design/how-forza-s-drivatar-actually-works)).
- **Memory is part of the brain.** At the ring the fingerprint covers code, knobs, reflexes and
  memory. A replay is now seed + pad + two full golem records, still exactly reproducible.
- **Remembering rivals is fair.** People remember opponents too. Because ranked rewards distinct
  opponents and discounts rematches ([a living world](a-living-world.md#keeping-the-ladder-honest)),
  rival memory helps a story more than a rating.
- **Same principle as knobs:** anything inside the bounds is legal. Before the server exists,
  someone could edit their local memory; that only produces values a legal golem could hold.
- **Undo.** Persistent learning can learn bad habits, so the history keeps every version and
  memory can be rolled back with the knobs.

## Making training watchable on stream

| Element | What it looks like | Why |
|---|---|---|
| **Blue ghosts** | Translucent blue clay copies of your golem fill the pad, each trying different knob values against its own ghost opponent | You *see* a population. Keiwan's Evolution, inspired by Karl Sims' evolved block creatures, is compelling exactly because you watch generations of creatures fail and improve ([GitHub](https://github.com/keiwando/evolution), [Karl Sims](https://karlsims.com/evolved-virtual-creatures.html), [TNW](https://thenextweb.com/news/this-neural-network-lets-you-build-and-evolve-little-ai-creatures)) |
| **Generation counter and best line** | A small clay tablet: "Gen 14, best 7 hits", a sparkline climbing | MarI/O's on-screen fitness and network made learning legible ([Vice](https://www.vice.com/en/article/this-ai-used-neuroevolution-to-teach-itself-how-to-play-super-mario-world)) |
| **Knob sliders moving live** | Your knobs drift on screen as the search finds better values | The audience watches the golem "change its mind" |
| **Thought bubbles from ghosts** | "what if... I just fall over?" on the ghost about to discover a cheat | Note 03's most clippable feature, now narrating the search |
| **Best fail of the generation** | The worst flop gets a quick replay | Comedy, and replays are free with determinism |
| **Lineage** | A tiny family tree: today's champion and the ghosts it came from | Pride and story; "my golem is gen 212" |
| **Chat picks the drill** | Viewers vote on the drill or bet on which ghost wins a round | Streamers and chat (01, 02) without chat touching code |
| **Dreaming** | Optional: when you log off, your golem keeps practicing on its pad, eyes glowing blue | Creatures' Norns consolidated learning while asleep ([Alan Zucconi](https://www.alanzucconi.com/2020/07/27/the-ai-of-creatures/)); a living world (08) shows golems on pads all night |

Two classic creature games teach the same lesson from the other side: in **Creatures**, players
pat or slap Norns to reward or punish them ([Alan Zucconi](https://www.alanzucconi.com/2020/07/27/the-ai-of-creatures/));
in **Black & White** the creature learns from observation, practice and reinforcement, including
the player's praise and punishment ([TechBloat](https://www.techbloat.com/how-black-whites-creature-learning-ai-and-morality-system-work.html),
[Richard Evans](https://wikipedia.com/wiki/Richard_Evans_(AI_researcher))). A possible no-code
door for players: **cheer or boo a ghost** and that nudges the score. Players train by feeling;
builders train by writing drills.

## Fairness for ranked

Ranked is 1v1 and the main mode (11). Training is the skill (01, 02), so it must not become a
"who has the best GPU" contest.

**Recommendation: limit the search space, not the clock.**

- **No compute limit.** Training runs in the player's own browser and could run all night, or
  offline in another language. Trying to stop that is a losing fight.
- **Instead, cap what a brain can contain:** a maximum number of knobs, every knob bounded by its
  declared range, reflex networks of one fixed small size, and a brain size limit. With few
  bounded numbers, returns fall off fast: a few hours of practice finds most of what a week would.
- **Everything a valid brain contains is legal.** Values found on the pad, by hand, or by a Python
  script are just numbers inside bounds. Nothing to detect, nothing to ban.
- **Brains lock at the ring.** The committed version is fingerprinted when a ranked fight starts
  and re-run on the server if reported ([a living world](a-living-world.md#keeping-the-ladder-honest)).
- **Determinism stays intact.** Training itself does not need to be deterministic, only fights do.
  Learned reflexes must run on the CPU with our own math (no GPU inference, and no `Math.tanh`
  and friends, which Rapier warns are not guaranteed to match across browsers
  ([Rapier docs](https://rapier.rs/docs/user_guides/javascript/determinism))). Simple functions
  such as ReLU are safe.
- **Practice Elo is not ladder Elo.** The ghost league and pad scores never feed ranked.

## Gray golems, colored behavior (16)

Noah's second idea: every golem is gray, and color shows what it is doing: red for fighting, blue
for training. (16)

### Why it is strong

- **Instant read from the high camera (02).** Across a crowded yard you see *where the action
  is* before you see any detail: a red pair is a fight worth walking to, a blue cluster is a
  training pad.
- **A living world you can read (08).** AI golems glow too, so the world tells its own story.
- **Identity.** A world of gray clay golems is a strong, ownable look, and fits the clay notebook
  itself: every golem starts as a lump of clay.

### The tension

Style is a pillar: players customize in the world, transmog style (04), and style is purely
cosmetic (09). If golems must stay gray, styling loses its biggest tool, color. If players can
paint golems red or blue, the state language breaks.

### Options

| Option | How | Verdict |
|---|---|---|
| A. Gray always, whole body tints by state | Body turns red or blue | Clearest read, but kills color styling. Too costly. |
| B. Free paint, state in UI only | Icons or nameplates | Keeps style, loses the at-a-glance world read Noah wants. |
| C. **Gray clay base, state is light** | Everyone starts gray. Paint, patterns and accessories are allowed but matte. **Only behavior emits light:** glowing eyes, glowing cracks or runes, a rim light, and a ground ring | Keeps both. Recommended. |

### Recommendation: gray is the clay, color is the soul

> **Only the soul glows.**

- **Every golem starts as gray clay.** It is the default look, the brand, and what a fresh
  golem looks like in the first minute (02).
- **Styling is matte.** Paint, patterns, hats and trims in any hue. Nothing cosmetic may glow,
  emit or tint the rim. This is the one style rule.
- **Behavior is light.** Eyes, inner cracks and a rim light carry the state. From the high camera
  the strongest carrier is a **ground ring** under the golem, which League style cameras already
  teach players to read.
- **The palette stays tiny.** Proposal:

| State | Light | Motion (second signal) |
|---|---|---|
| Roaming | None, or a faint warm ember in the eyes | Still |
| Training | **Blue** | Slow breathing pulse; ghosts share the blue |
| Fighting | **Red** | Fast flicker, like a kiln flame |
| Knocked (08) | **Light goes out** | Flickers back on as it regenerates to full |

The knocked state is the nicest fit: the soul literally dims at 1 HP and relights during the regen,
which says "not dead, just knocked" without a word.

**Accessibility.** Red and green confusion affects roughly 8 to 10 percent of males, and the
guidance is to never rely on color alone and to offer presets
([Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/?p=91)). Red against blue
is a far safer pair than red against green, and the motion column above is the redundant signal.
A color blind palette option ships from day one, as already planned for health bars
([a living world](a-living-world.md#the-clay-bar-proposal)).

### Impurities removed

| Impurity | Why it is impure | Replaced by |
|---|---|---|
| Learning that rewrites code invisibly | The brain stops being readable or forkable | Knobs inside declared ranges, shown as a diff |
| Training as a menu or a timer | Breaks "just game all the time" (04) | A pad in the world you stand on |
| Deep RL in v1 | Heavy, fiddly, threatens determinism | CMA-ES over knobs; small ES-trained reflexes later |
| Compute caps for fairness | Unenforceable, punishes enthusiasm | Bound the search space instead |
| Gray-only golems | Removes color from styling (04, 09) | Gray base, matte paint, state as light |
| Color as the only signal | Fails color blind players | Light plus motion plus ground ring |
| Presets frozen at their defaults | Non-coders never see their golem grow (17) | Preset knobs learn on the pad and through play |
| A golem that forgets between sessions | Breaks the persistent, MMO feel (18) | One golem record with bounded memory that travels everywhere |
| Fixing reward hacks silently | Throws away the funniest moments | Clip them; let players fix drills |

## Tensions and risks

1. **Real time is slow.** Honest learning takes minutes. If the pad must feel rewarding in
   30 seconds, early generations need to be visibly different (big knob ranges, a fun first
   drill) even before they are better.
2. **Bad brains do not get good by tuning.** Knobs polish a plan; they cannot invent one. That is
   by design (writing is the skill), but players may expect magic from "train".
3. **Noise.** Physics fights are chaotic, so one round is a noisy score. Each attempt may need
   several seeds, which multiplies cost.
4. **Red already means enemy** in League style health bars. If relationship colors (you, friend,
   rival) use red, state and relationship collide. One of them must own red.
5. **Matte-only styling** is a real limit on cosmetics (no glowing swords, no neon), and the game
   sells cosmetics (13), where glowing items are often the most wanted. Paid shells can still
   differ in shape, pattern, material and shine; see [free to play, paid shell](free-to-play-paid-shell.md).
   It may need loosening for rare rewards without touching the state hues.
6. **Server cost** if the AI code coach (option 3) becomes popular.

## Open questions

1. How big is a golem's memory, and what may it hold: only facts from its own fights, or also
   things it sees others do in the world (18)?
2. For presets learning through play (17): does every casual fight nudge the knobs
   automatically, or only when the player opts in, and should ranked fights count?
3. Does "train" in Noah's mind need to produce **new behavior** (needs the AI coach) or is
   **getting better at a plan** (knobs) enough for v1?
4. How long should a satisfying pad session be: a 2 minute montage or a 30 minute "leave it
   running"?
5. Can players' golems keep training while they are offline ("dreaming"), and does that run on
   their machine or ours?
6. Which color owns red: fighting state, or enemy relationship in nameplates and bars?
7. Are training pads fixed places in the world (like ranked rings) or something you can place?
8. Can a no-code player train by cheering or booing ghosts, and does that count as real training?
9. Can glowing cosmetics ever exist, as rare rewards, without breaking "only the soul glows"?

## Recommendation

1. **Knobs first.** Add `knob(name, value, {min, max})` to the brain API, a CMA-ES trainer in the
   sim worker, and the accept/reject diff. Smallest version that delivers Noah's "stand on the
   button and it improves".
2. **Presets learn too** (17): preset brains ship with knobs, the pad works without code, and
   casual fights nudge preset knobs one small step at a time, always undoable.
3. **One golem record that remembers** (18): code, knobs, memory and history in IndexedDB now,
   server owned later; every fight writes memory and nudges knobs; all of it bounded and fingerprinted.
4. **One pad, one drill, one dummy,** with 8 blue ghosts sparring in real time and a generation
   counter. Prove it is watchable before adding fast forward or reflex networks.
5. **Gray clay base with state as light** (eyes, cracks, rim, ground ring; blue train, red fight,
   dark when knocked). Test it in the sketch threads from above at the real camera angle.
6. **Limit the search space, not the clock,** for ranked fairness.
7. **Stays inside the locked stack** (12): CMA-ES and a small fixed size network are each about a
   hundred lines of vanilla JS in the sim worker, no library needed. The AI code coach would run on
   our own Node backend.
8. Later: fixed size reflex networks trained by ES, the ghost league, and the AI code coach.

## Sources

- DeepMind: [AlphaEvolve](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/), [AlphaEvolve paper](https://arxiv.org/abs/2506.13131), [Specification gaming](https://deepmind.google/discover/blog/specification-gaming-the-flip-side-of-ai-ingenuity/)
- OpenAI: [Evolution strategies](https://openai.com/index/evolution-strategies), [ES paper (Salimans et al. 2017)](https://arxiv.org/abs/1703.03864), [Competitive self-play](https://openai.com/index/competitive-self-play)
- N. Hansen: [The CMA Evolution Strategy: A Tutorial](https://arxiv.org/abs/1604.00772)
- Unity: [Training adversaries with self-play in ML-Agents](https://unity.com/blog/engine-platform/training-intelligent-adversaries-using-self-play-with-ml-agents)
- TensorFlow.js: [Train a model in a web worker](https://tensorflow.org/js/tutorials/training/web_worker)
- Neataptic: [README](https://unpkg.com/neataptic1.4.0/README.md)
- MarI/O: [Engadget](https://www.engadget.com/2015/06/17/super-mario-world-self-learning-ai), [Vice](https://www.vice.com/en/article/this-ai-used-neuroevolution-to-teach-itself-how-to-play-super-mario-world)
- Keiwan's Evolution: [GitHub](https://github.com/keiwando/evolution), [itch.io](https://keiwan.itch.io/evolution), [The Next Web](https://thenextweb.com/news/this-neural-network-lets-you-build-and-evolve-little-ai-creatures)
- Karl Sims: [Evolved Virtual Creatures](https://karlsims.com/evolved-virtual-creatures.html)
- Creatures: [Alan Zucconi, The AI of Creatures](https://www.alanzucconi.com/2020/07/27/the-ai-of-creatures/)
- Black & White: [TechBloat explainer](https://www.techbloat.com/how-black-whites-creature-learning-ai-and-morality-system-work.html), [Richard Evans](https://wikipedia.com/wiki/Richard_Evans_(AI_researcher))
- Forza Drivatar: [Game Developer](https://gamedeveloper.com/design/how-forza-s-drivatar-actually-works)
- Rapier: [Determinism](https://rapier.rs/docs/user_guides/javascript/determinism)
- [Game Accessibility Guidelines: colour](https://gameaccessibilityguidelines.com/?p=91)
