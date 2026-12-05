# Damage and fight feel

> **Claude's synthesis.** Concepts to try, not decisions. Noah's words are in the raw notes.
> Main sources: [10 quick ranked fights](../raw/2026-12-05-10-quick-ranked-fights.md) and
> [11 ranked is 1v1](../raw/2026-12-05-11-ranked-is-1v1.md).
> Builds on: [08 shared world, knocks, health bars](../raw/2026-12-05-08-shared-world-knocks-health-bars.md),
> [09 parts, physics, player abilities](../raw/2026-12-05-09-parts-physics-player-abilities.md),
> [fights that emerge](fights-that-emerge.md) (frame and shell, actuators, determinism) and
> [a living world](a-living-world.md#part-4-live-ranked-fights-in-the-open-world) (rings, first knock ends it, clay health bars).
> Research sources are linked inline and listed at the end.

## What Noah asked for

- Ranked is **1v1**, the main mode, with a ladder and a leaderboard. (11)
- A ranked fight is **quick: 15 to 30 seconds.** (10)
- The damage system is hard, so: **several concepts, iterated and refined inside the demos,
  until the best feel wins.** No single answer up front. (10)

So this doc does not pick a damage system. It gives five candidates that can all run in the same
demo, a way to switch between them live, and a way to measure them against the 15 to 30 second
target. The demos decide.

## Constraints every concept must respect

From earlier notes. A concept that breaks one of these is out.

1. **Honest physics.** Damage comes from what the simulation did, never from an ability's damage
   number. No fake knockback multipliers. (09)
2. **No death.** Losing means knocked: stunned at 1 HP, then regen to full. In ranked, the first
   knock ends the fight. (08, a living world)
3. **A health bar that reads.** Stylized LoL or SC2 style bar over each golem; on a stream it must
   be obvious who is winning at a glance. (08)
4. **Player written brains.** Every rule will be attacked by code that never gets tired, written
   by players and AI. If a rule can be farmed, it will be. (09)
5. **Deterministic.** Damage must be a pure function of the simulation state, so replays and
   server re-checks give the same winner. (fights that emerge)
6. **15 to 30 seconds**, with a hard stop at 30. (10)

## A fact that shapes every concept: Newton's third law

When a fist hits a head, the head pushes back on the fist with exactly the same impulse. Physics
alone cannot say who got hurt. So every impact based concept needs a rule that makes contacts
**asymmetric**. Options, simplest first:

- **Hard parts and soft parts.** Fists, forearms and shins are hard (they deal, they take little).
  Head and torso are soft (they take a lot). Real boxing works this way: you hit with your hardest
  part on their weakest.
- **The mover pays less.** The part that was moving faster into the contact deals more than it
  takes (relative velocity along the contact normal, split by who brought it).
- **Ground hits count.** The floor is the hardest object in the arena. Being slammed into it is
  damage, which rewards throws and knockdowns for free.

All five concepts below use **hard and soft parts** as the baseline, because it is easy to
explain on stream ("he hit you in the head") and hard to farm.

## The 15 to 30 second budget

Rough arithmetic for tuning, to replace with measured numbers from the demo:

- A golem lands a clean hit every 2 to 3 seconds once in range (wind up, reach, recover, plus
  the other golem defending).
- Closing in takes 2 to 4 seconds from opposite sides of a ring pad.
- So a 20 second fight has room for **about 6 to 9 clean exchanges in total.** Any concept should
  end a fight between equal brains in roughly **4 to 6 decisive events** for the winner.
- Hard stop at 30 seconds: if nobody is knocked, a **sudden death** rule (below) ends it. Ranked
  needs a winner every time.

## The five concepts

Each one names its feel, the numbers it starts from, how it reads on stream, how it hits the
time target, and how a player brain would try to break it.

### 1. IMPACT: hard hits drain HP

**Rule.** Every contact between golems (and between a golem and the floor or walls) produces an
impulse. Damage = (impulse above a threshold) x the struck part's softness. Small bumps do nothing;
a committed punch to the head takes a big chunk. HP starts at 100.

**Starting numbers.** Threshold so that walking into someone does 0. A clean default punch to the
head about 18, to the torso about 10, to a limb about 4. A hard floor slam after a throw about 15.

**Feel.** Like boxing, or the hit reactions in [Euphoria](https://en.wikipedia.org/wiki/Euphoria_(software)):
weight and commitment matter. A sloppy flail barely registers; a planted, wound up punch is huge.
The closest to the "realistic simulation" pillar. (09)

**On stream.** Excellent. The bar chunk matches the size of the hit the viewer just saw, and the
crumbling clay segments from [a living world](a-living-world.md) show it. Big hits can get hit
pause scaled to the damage.

**Time target.** Tunes with one knob: HP (or the softness of the head). 100 HP at about 18 per
head hit is 6 head hits: right in budget.

**Cheese risks.**
- *Flailing:* spin the arms at full torque all the time. Muscle torque limits, stamina cost of
  `tone`, and the threshold make this weak, but it needs testing.
- *Self launch:* throw your own body as a battering ram. Fine if the mover also takes damage
  (the mover pays less, not nothing).
- *Turtle:* crouch, block, wait for the timer. Sudden death handles it.

**Risk.** Damage numbers will feel noisy at first (two similar looking punches doing 12 and 21).
Rounding damage to bar segments helps.

### 2. CRACKS: damage lives in the part that was hit

**Rule.** Each frame part (head, torso, arms, legs) has its own integrity. Hits crack the part
that was struck. A cracked part keeps working but its **muscles get weaker**: a cracked arm punches
softer, a cracked leg makes the stance wobbly and easier to topple. The golem is knocked when the
**core** (head plus torso) breaks. The overhead bar shows the core; the cracks show the rest.

**Feel.** The most "clay golem" of all, and inspired by [Toribash](https://en.wikipedia.org/wiki/Toribash),
where strong enough strikes tear limbs off and the fighter carries on. A limping golem with one
floppy arm still trying its default punch is a clip by itself. Honest physics: weaker muscles are
a real cause, not a fake debuff. (09)

**On stream.** Visual cracks and chips read very well on a big blocky golem from a tabletop
camera. The health bar is slightly less clear because limb damage is not on it.

**Time target.** Riskier. Weakened golems hit softer, so fights can drag at the end (a slow
"death spiral" where both are crippled). Knocking only on core damage keeps it bounded. Limb
cracks should be a side effect that changes the fight, not a second health bar.

**Cheese risks.**
- *Limb shield:* hold an arm in front of the head forever, sacrificing it. That is a real block,
  and it should be allowed, but it must cost stamina to hold.
- *Leg sweeps:* farm the legs until the opponent cannot stand, then wail on them. Probably fun to
  watch; tune so it is one strategy, not the only one.

**Risk.** More complex to explain. Best as a layer on top of IMPACT rather than alone.

### 3. TOPPLE: the floor is the finisher

**Rule.** No damage from hits at all. Hits and shoves only push golems off balance. What costs HP
is **going down**: any part other than the feet touching the floor with force. Inspired by sumo
(a bout is lost by touching the ground with anything but the soles of the feet,
[Britannica](https://www.britannica.com/sports/sumo-sport)) and Toribash's disqualification rule.
Each fall costs about a third of the bar; **three falls is a knock.** Staying down too long
(longer than the get up reflex needs) costs a bit more.

A **balance meter** under the HP bar shows how close a golem is to falling, in the spirit of
Sekiro's posture bar, which fills from attacks, blocked or not, and recovers more slowly as health
drops ([Activision](https://support.activision.com/sekiro/articles/sekiro-shadows-die-twice-game-mechanics)),
and For Honor's stamina, where running out makes your attacks slower and throws knock you down
([Ubisoft](https://www.ubisoft.com/en-us/game/for-honor/news-updates/6XEM2qUiwcokp753uCzgkz/for-honor-terminology-guide)).
In our case the meter is not a game number: it is read straight from the physics (how far the
center of mass is from the feet, and how fast it is moving).

**Feel.** Wrestling and sumo. Every fall is a punchline and every fall matters. It rewards shoves,
grabs, throws and footwork as much as punches, which suits Noah's ability list. (09)

**On stream.** Very strong. Falls are big, readable events. "Three falls" is easy to count, like
stocks or rounds. The balance meter adds tension before a fall.

**Time target.** Three falls at one fall per 5 to 8 seconds is 15 to 24 seconds. Knob: falls to
knock (2, 3 or 4).

**Cheese risks.**
- *Wide stance turtle:* crouch, brace at max tone, never fall. Bracing must drain stamina, and
  sudden death must punish it.
- *Suicide dive:* tackle that takes both golems down. Both lose a fall; the one who falls harder
  or gets up slower loses more. Needs testing.
- *Ground fighting:* once both are down, nothing counts. Probably fine; the get up reflex ends it.

**Risk.** Hits that do not fell someone do nothing, which may feel unrewarding for clean punching.
A small HP cost per big hit (a pinch of IMPACT) may be needed.

### 4. RING OUT: position is health

**Rule.** The fight happens on the ring pad from [a living world](a-living-world.md). **Being
forced out of the ring costs a big chunk of HP, not an instant knock** (Noah's decision, below).
Hits also cost a little HP, and lost HP is the **give**: the lower your bar, the softer your
reflexes (lower balance strength, weaker grip, lower max tone), so the same push sends you
further. One bar, two meanings that agree: low health means easy to push out.

**Decided (Noah, 2026-12-05, by picking an option on a card in the project chat):** in ranked, a
ring out costs a big chunk of HP; it does not end the fight on its own.

**Proposal for how that plays.** A ring out costs about 40 HP of 100. The golem that went out
walks back in (its get up and step reflexes do this), and the fight carries on; nothing is reset,
so the winner of the push keeps the center. Two ring outs plus a few hits is a knock, which fits
the 15 to 30 second budget. A ring out that brings HP to 0 is a knock like any other, so the
dramatic "threw him out to win" moment still exists, it just has to be earned first.

This is the physical, honest version of Smash Bros. percent. In Smash, knockback grows with the
target's damage percent and shrinks with weight
([SmashWiki](https://www.ssbwiki.com/KB)): a fake multiplier on the launch, which breaks our
"realistic simulation" rule (09). In RING OUT, the hit stays exactly as strong; what changes is
how hard the victim's muscles can resist. Weary golems get pushed around, which is real.

**Feel.** Sumo, Gang Beasts and Party Animals: knock them silly, then toss them out. In Gang Beasts,
players punch an opponent until they are knocked out, then try to toss them over the stage's
hazards ([Wikipedia](https://en.wikipedia.org/wiki/Boneloaf)); in Party Animals, heavy hits,
throws into walls and falls knock players out for a few seconds
([Ludo guide](https://www.ludo.guide/guide/party-animals/universal-combat-techniques/status-effects-debuffs)).
Sumo bouts often last only a few seconds (Britannica, above).

**On stream.** The best of all five for the tabletop camera: anyone can see who is near the edge.
Big comeback moments ("he was at the edge, then threw him out!").

**Time target.** Tunes with ring size, the ring out cost and how fast give builds. Because a ring
out is a chunk and not a knock, a lucky shove at 3 seconds no longer ends a fight, which removes
the "too quick" risk this concept had as an instant knock.

**Cheese risks.**
- *Center camping:* stay in the middle with max tone. Give builds anyway, and sudden death shrinks
  the ring.
- *Edge dodge:* sidestep at the edge so a charging opponent runs out. That is a real, skillful,
  clippable move. Keep it.
- *Walk back slowly:* stay outside to avoid being hit. The ring out cost is charged once on
  leaving; staying outside should drain HP steadily, so coming back is always better.

**Risk.** It only works inside a ring. Open world casual scuffles without a ring need another
end condition (fall back to TOPPLE or IMPACT). With ring outs costing HP, the bar stays a
normal HP bar (note 08); give is a side effect of low HP, so viewers only learn one bar.

### 5. CLAY: one bar, three sources (hybrid)

**Rule.** One HP bar, fed by the best part of each concept, each source small:

| Source | Cost | Borrowed from |
|---|---|---|
| A hard hit to a soft part | small to medium chunk | IMPACT |
| Going down (non foot part slams the floor) | big chunk | TOPPLE |
| Forced out of the ring | big chunk (about 40%) | RING OUT (Noah: a chunk, not a knock) |
| Cracked limbs | weaker muscles, no HP | CRACKS (optional layer) |

**Feel.** Every action matters a little, and the big moments matter a lot. Punchers, wrestlers
and edge players can all win, which is good for a ladder where the meta is player code.

**On stream.** Good, if the bar shows the source: a hit crumbles a block or two, a fall drops a
whole row with a thud, a ring out breaks off a big slab.

**Time target.** Three knobs, which is both its power and its danger.

**Cheese risks.** Whatever the best source is will be farmed. Easier to balance once each pure
concept has been played alone.

**Risk.** It is the obvious "right answer" on paper and the hardest to tune. Prototype it last,
from what the pure versions teach.

## Comparison

| | Honest physics | Stream read | Hits 15 to 30 s | Cheese resistance | Build cost | Clay theme |
|---|---|---|---|---|---|---|
| 1 IMPACT | high | high | easy (one knob) | medium | low | medium |
| 2 CRACKS | high | medium | hard (drags) | medium | high | very high |
| 3 TOPPLE | high | high | easy | medium | low | medium |
| 4 RING OUT | high | very high | easy | high | low (needs ring) | low |
| 5 CLAY hybrid | high | high | medium | depends on mix | medium | high |

These are judgments before any playtest. The demo replaces this table.

## Shared rules for all concepts

- **Sudden death at 30 seconds (proposal).** If nobody is knocked, the ring starts shrinking and
  the floor gets slightly slippery, for everyone equally. A world rule, not a golem power (09), so
  physics stays honest. Turtles get pushed into each other. If somehow still no knock at 40 s, the
  higher HP wins, then the golem who dealt more.
- **Never a draw on the ladder.** Tiebreaks are fixed and shown on screen, like the judges'
  decision in robot combat, where a match that does not end in an elimination goes to points for
  damage, control and aggression
  ([SPARC judging guidelines](https://sparc.tools/SPARC_Judging_Guidelines_v1.3.pdf)).
- **Brains see the bars.** Both golems' HP and balance are in the senses (fights that emerge), so
  a brain can play safe when ahead. Fair, because both see the same.
- **Damage is rounded to bar segments** for display, so the read stays clean even when the
  physics is noisy.
- **No damage while knocked.** The knock ends ranked anyway, and in casual play it stops
  pile ons from being farmed.

## How the demos test it: the fight lab

A small, separate demo from the visual sketches: two golems with the default brains on a ring pad,
and every concept running on the same physics. Its job is feel, not looks.

1. **Switch models live.** Key `M` cycles IMPACT, CRACKS, TOPPLE, RING OUT, CLAY. A small label
   names the model in use. Switching restarts the fight on the **same seed**, so the only thing that
   changes is the damage rule.
2. **Replay the same fight.** `R` reruns the current seed; `N` picks a new seed. Because fights are
   deterministic, Noah can watch one fight under five rules back to back.
3. **Measure the time target.** A tiny readout after each fight: duration, number of clean hits,
   falls, ring outs, winner, and what ended it (knock, ring out, sudden death, tiebreak).
   `window.lab.batch(model, 50)` runs 50 seeded fights headless and returns the duration spread,
   so we can see if a model really lands in 15 to 30 seconds, not just in one lucky fight.
4. **Tune live.** A few sliders per model (HP, threshold, falls to knock, ring size, give rate).
   Values are printed so a good setting can be copied into the notes.
5. **Cheese brains.** Besides the default brain, three dumb test brains: **flailer** (max torque,
   always), **turtle** (crouch and brace forever), **kamikaze** (charge and tackle). A good model
   beats all three with the default brain and still finishes in time.

What to watch for, per fight: did I understand why someone won, did it make me laugh, did it end
in time, and did it feel earned?

## Refinement pass: impurities removed

Noah's "refined": many small changes that remove impurities until pure. (04)

| Impurity | Why impure | Replaced by |
|---|---|---|
| Smash style knockback multiplier | Fake force; breaks the simulation (09) | RING OUT's "give": damage weakens the victim's muscles, the push stays honest |
| Damage numbers on abilities | The ability would write the result (09) | Damage read from impulses and falls |
| Symmetric impact damage | Newton's third law makes puncher and target take the same hit | Hard and soft parts |
| A separate stamina bar for show | A game number the viewer must learn | Balance read from the physics; stamina only as the cost of bracing |
| A draw or a timeout loss | A ladder needs winners; timeouts reward turtles | Sudden death as a world rule, then fixed tiebreaks |
| One damage system picked on paper | Noah asked for concepts tested in demos (10) | Five models behind one key, measured on the same seeds |

## Recommendation

**Prototype IMPACT first, with TOPPLE's falls as its second source, then add RING OUT.**

- IMPACT is the smallest honest system: one rule, one knob, a bar that matches what you just saw.
  It also forces the hard and soft part rule, which every other concept needs anyway.
- Falls are the funniest moments in a physics brawler, and they cost almost nothing to detect.
  Adding them early tells us quickly whether falls or hits carry the fight feel.
- RING OUT needs the ring pad, which ranked already has (a living world). It is likely the best
  stream read, and testing it third shows whether position beats health for clarity.
- CRACKS is the most on theme and the most expensive; try it as a layer once the core feels right.
- CLAY (the hybrid) is where this probably ends, but it should be assembled from what the pure
  versions teach, not designed up front.

## Open questions

1. ~~Is a ring out a full knock, or just a big chunk of HP?~~ **Answered (Noah, 2026-12-05):** a
   big chunk of HP. Still open: how big (40% proposed), and whether staying outside drains HP.
2. Should open world casual scuffles, which have no ring, use the same model as ranked, or a
   simpler one?
3. Is three falls (TOPPLE) the right number, or should it scale so that ranked lasts 15 to 30 s
   and casual is shorter?
4. Should limb cracks (CRACKS) heal between fights, or carry over until a golem rests? (Carry over
   would add a lot of world story, but hurts ranked fairness.)
5. Should the overhead bar show balance as well as HP, or is two bars too many for a phone screen?
6. Are 30 s plus sudden death acceptable, or must every ranked fight be over by 30 s exactly?
7. Which golem is "the mover" in a head on collision? Needs a precise rule to stay deterministic.

## Sources

- SmashWiki: [Knockback](https://www.ssbwiki.com/KB)
- Activision support: [Sekiro game mechanics (posture)](https://support.activision.com/sekiro/articles/sekiro-shadows-die-twice-game-mechanics)
- Ubisoft: [For Honor terminology guide (stamina, out of stamina)](https://www.ubisoft.com/en-us/game/for-honor/news-updates/6XEM2qUiwcokp753uCzgkz/for-honor-terminology-guide)
- Wikipedia: [Toribash](https://en.wikipedia.org/wiki/Toribash), [Gang Beasts / Boneloaf](https://en.wikipedia.org/wiki/Boneloaf), [Euphoria (software)](https://en.wikipedia.org/wiki/Euphoria_(software)); TV Tropes: [Toribash](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/ToriBash)
- Ludo guide: [Party Animals status effects](https://www.ludo.guide/guide/party-animals/universal-combat-techniques/status-effects-debuffs)
- Britannica: [Sumo](https://www.britannica.com/sports/sumo-sport)
- SPARC: [Robot combat judging guidelines v1.3](https://sparc.tools/SPARC_Judging_Guidelines_v1.3.pdf)
