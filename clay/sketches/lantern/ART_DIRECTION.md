# LANTERN: art direction

> **Claude's sketch.** Written before any code, per [the sketch prompt](../../shaped/visual-demo-prompt.md).
> Direction: LANTERN. Playable file: [index.html](index.html).

## The direction

A walled night garden where old mossy stones wake up. The golems are dark carved stone with a rune
core in the chest that glows like a lantern, and each golem owns one glow color: its eyes, its
runes, the light it throws on the flagstones and the burst it makes when it lands a hit are all
that color. The yard is a pool of warm lantern light in a cool blue night: paper lanterns on posts,
strings of little bulbs sagging over the walls, a low moon behind the scene that rims every edge,
fog that swallows the trees, a few fireflies. Darkness is the frame, never the subject: the fight
floor is the brightest ground, and the golems are brighter still, so the scene reads like a stage
under one lamp. The glow is the personality. A golem's core charges up as it winds up, flares on the
hit, gutters out when it is knocked, and visibly relights as it regenerates.

## Palette

| Role | Hex | Notes |
|---|---|---|
| Floor (lit flagstone) | `#3b4a42` | Mid-dark moss gray. The brightest ground, in the key light pool |
| Night, fog, shadow | `#13212c` | Blue-teal. Shadows are tinted this, never black |
| Golem A stone + glow | `#7b776b` + `#ffa040` | Warm gray stone, amber core. The player |
| Golem B stone + glow | `#6c777c` + `#4ff0d2` | Cool gray stone, aqua core |
| Accent (lanterns) | `#ffc477` | Warm paper light: the key, the bulbs, the UI ink |
| Light (moon rim) | `#c6d6ff` | Cool rim from behind the default camera |
| Moss | `#6e8b3d` | On every upward face: golems, curbs, boulders |

Analogous base (blue, teal, green), one warm accent family (lantern and amber). Ambient golems get
dimmer glows (lime, rose, gold, ice) so the two fighters stay the loudest things in the yard.

## Value plan

1. Darkest: fog and the trees beyond the wall (value about 10 to 15 percent).
2. Dark: the moss ring outside the curb, props in shadow (15 to 25).
3. Mid: the flagstone fight floor in the warm key pool (30 to 40).
4. Light: golem stone, lit by the key from above and rimmed by the moon from behind (45 to 60).
5. Brightest: glow cores, eyes, hit bursts (the only things allowed to bloom).
6. UI: small nameplates on dark slabs, so they sit below the golems in the hierarchy.

Rule for the grayscale check: the golem stone must be clearly lighter than the floor it stands on,
without the glow. The glow is a bonus, not a crutch.

## Shape language

Chunky carved blocks with soft chamfers, like garden stones that were cut and then weathered.
Big square head, big fists, a barrel torso, short stumpy legs. Moss grows on every top face, so the
silhouette reads "old stone" even in grayscale. Faces are glowing slots cut into the stone: eyes and
a mouth that change shape with mood. Each golem carries one hanging thing that swings on a little
procedural chain (a moss beard, a tiny lantern on an antenna), the direct descendant of the fish's
joint chain. Stone does not squash much: it lurches and grinds, so motion weight comes from lean,
lag and heavy foot plants, and the comedy comes from the ragdoll tumble.

## The feeling

"Magical and moody, and then a rock gets bonked across the garden." Cozy wonder first, slapstick
second, and the slapstick is funnier because the place is so pretty.

## Refinement log

Each pass: capture the poses at 1280 by 720 (plus grayscale and a 480 wide phone shot), list the
impurities, fix the biggest, recapture.

0. **Rough build.** Whole brief in place: joint rigs with step planting and two bone IK, springy
   hands, Verlet ragdoll of 15 particles, seeded fight brain, four ambient personalities, portal,
   nameplates, bubbles, bones and gray views.
1. **Pass 1, composition and values.** Impurities: the impact pose froze far too late (the hit flag
   was cleared before the check), golems were tiny (camera 18.5 away), moss on curbs and props was a
   loud yellow green that outshouted the golems, the floor rune circle competed, and in grayscale
   the golems barely separated from the floor. Fixes: hit counter for the pose, camera to 14.5,
   moss desaturated and thinned on the world, floor darkened, golem stone lightened, rune circle
   halved, ragdoll friction lowered so the loser slides and bounces instead of stopping dead.
2. **Pass 2, the hit.** Impurities: the hit flash and ground ring blew out a third of the screen,
   the old "BONK MODE" bubble hung around after the hit, the close shot was blocked by a lantern
   post, two ambients stood on top of each other, the moss tuft on Mossbert read as a flat green
   screen. Fixes: flash and rings shrunk to match the hit, bubbles cut on contact, close camera
   framed side on from the yard side, curious golem moved to the portal side, tuft split into three
   small clumps.
3. **Pass 3, small things.** Impurities: the struck golem flashed pure white (lost its shape),
   ambients vanished in the dark outside the key pool, the paper lanterns read as flat tan cards,
   floor moss spots looked like polka dots. Fixes: the struck golem flashes in the attacker's glow
   color, every golem now pools its own glow on the ground (cheap additive disc), brighter moon rim,
   cylindrical lanterns with a hotter glow, moss spots thinned.
4. **Stopped.** The next ideas (sharper faces on knocked golems, a smear on the strike) would add
   rather than remove.

## Calls I made without asking

- The player golem is taken over by the fight brain during a fight, then handed back.
- A fight is a seeded sequence: approach, an optional cheeky jab by the defender, wind up, strike,
  ragdoll launch, knocked at 1 HP with dizzy wisps, regen while lying down, scramble up.
- AI nameplates carry a small hollow rune diamond; the player's carries a flame.
- The portal sends you back to the middle of the yard, since there is no page behind it yet.
- `window.sketch.replay(seed)` replays any fight; seeds are logged to the console.
