# QUARRY: art direction

> **Claude's sketch.** One of five parallel visual directions made from
> [the sketch prompt](../../shaped/visual-demo-prompt.md). Not a decision; concept art to compare.

## The direction in one paragraph

Golems are carved, not built. Each one is a chunky block of chiseled granite, cut with honest flat
facets and soft chamfered edges, then painted like a sports kit: bright bands on the shoulders and
fists, a jersey number on the chest, a stripe of team color across the face. The yard is a working
quarry floor bleached almost white by the noon sun: big cut limestone slabs, chalk lines like a
pitch, stacked blocks and a wooden derrick at the edges, and terraces stepping down into haze where
the world falls away. Everything that is not a golem is pale, warm and low in contrast, so the dark
stone bodies and their team paint are the loudest things in the frame. Hits are tight and fast:
a frame freeze, a cream shockwave ring, a spray of granite shards, done in a quarter second. It
should look like a sport you could follow from across the room.

## Palette

| Role | Hex | Notes |
|---|---|---|
| Floor (sun bleached limestone) | `#E9E2D3` | Lightest large area, about 88% value |
| Floor seams and terraces | `#C9BCA4` | Barely darker, keeps the ground quiet |
| Golem stone (granite) | `#7E7A76` | Mid dark, about 45% value: separates from the floor in grayscale |
| Golem A team paint (warm) | `#F0532A` | Vermilion |
| Golem B team paint (cool) | `#2189E0` | Cobalt |
| Accent (hit, portal) | `#FFD447` | Sun yellow, used only for things that matter right now |
| Light | `#FFF3DE` | Warm white noon sun |
| Shadow | `#9FB6E6` | Cool sky fill, so shadows read blue lavender, never black |

Ambient golems wear softer, less saturated paint (green, mustard, pink, chalk) so the two fighters stay on top.

## Value plan

World light and quiet (floor 85 to 90%, props 70 to 80%), golems mid dark (granite 40 to 50%) with
saturated paint, hit effects brightest (cream and yellow at 95%+), interface smallest: thin nameplates
and bars, dark stone plaques with team color fill.

## Shape language

Chiseled blocks with a single chamfer, slightly irregular so no two faces are perfectly parallel.
Proportions are an athlete carved by a stonemason: big head, huge fists, a wedge torso wider at the
shoulders, short thick legs. Painted parts are the swappable parts: shoulder pads, fist cuffs, belt,
head crest. Motion is heavy and snappy: feet plant hard, the body leans into a walk, arms swing with
lag, and a hit is an impulse that turns the body into loose blocks on joints.

## The one feeling

"I could watch this like a match." Sporty, legible, a little proud, then very funny when a granite
athlete flies across the pitch and lands in a pile.

## Refinement log

Captured with Playwright at 1280 by 720 from `window.sketch.pose(name)` (seed 7), plus grayscale and a 480 wide phone test.

1. **Pass 1, composition and values.** Granite read as charcoal, close to black, so facets and faces
   were lost; softened the speckle and lifted the stone to mid gray. A far quarry wall looked like gray
   concrete in close shots: removed it, added a haze gradient sky and a warm haze fog so the terraces
   simply fade away. Default camera was too far for the phone test: moved in from 25 to 19.5. Ambient
   golems that sat on the frame edge were moved inward. Shards read as tiny flies: fewer, larger, lighter.
2. **Pass 2, the launch.** The loser only rose about 1 m, so "airborne" did not read: split the impulse
   into horizontal and vertical parts for a 2.5 m arc. The flying golem passed through bystanders:
   bystanders are now solid, the ragdoll bounces off them and they stagger with a "!!" (a free extra gag).
   Made fist cuffs taller so the team color reads on the fists at stream size. The opponent says a
   warm-up thought at the start so the idle frame shows the bubbles.
3. **Pass 3, the hit frame.** A pure white flash made the loser vanish into the pale floor in grayscale:
   the flash is now a shorter, yellow tinted glow that keeps the paint visible. Rings advance faster
   during hit stop so the shockwave shows in the freeze frame. Impact camera raised so the background is
   floor, not a crowd of nameplates; airborne camera lowered so the arc is seen against the sky.
4. **Pass 4, checks.** Ran 50 s of simulation headless: four fights, four knocks, regen and stand-up all
   cycle, no NaN; WASD walking and the portal teleport verified. Stopped here: the next ideas would add
   things, not remove impurities.

