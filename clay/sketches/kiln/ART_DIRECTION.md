# KILN: art direction

> Claude's sketch, made from [the sketch prompt](../../shaped/visual-demo-prompt.md) with DIRECTION = KILN.
> Written before any code, then logged pass by pass below.

## The direction in one paragraph

The yard is a potter's tabletop model, the kind you would find drying on a studio shelf at the end
of the day. Everything is made of the same stuff: warm unglazed terracotta for the world, and
glossy glaze for the things that matter. The golems are hand pressed ceramic: thick, soft edged
blocks with thumb dents, a glaze coat that catches the sun, and a kiln still burning inside them.
Their chests are cracked, and orange heat glows through the cracks. That glow is their life: it
flares when they wind up, sputters when they get knocked, and slowly comes back when they heal.
A low late afternoon sun rakes across the yard and throws long soft plum shadows; beyond the edge
of the slab the world drops away into warm darkness, so the model feels like it is floating on a
shelf. Hits are tactile: a dull thock, chips of fired clay skittering across the floor, a burst of
ember sparks, and a puff of clay dust where the loser lands.

## Palette

| Role | Hex | Notes |
|---|---|---|
| Floor (bare terracotta) | `#C08A62` | mid value, low saturation, matte. The quietest thing on screen. |
| Floor shadow / edge clay | `#7A4733` | slab sides and darker worn ring |
| Golem A, player (celadon glaze) | `#2E7A73` | dark, cool, glossy: separates from the floor by hue AND value (darker) |
| Golem B, rival (shino glaze) | `#EBDCC0` | pale cream glaze with oxblood `#8E2E2A` trim: separates by value (lighter) |
| Accent (kiln ember) | `#FF8A2B` | chest cracks, eyes, sparks, the portal ring. Used sparingly, always a light source |
| Light (low sun) | `#FFD3A1` | warm key from one side, low angle |
| Shadow / void | `#3B2233` / `#1C1217` | plum shadows, warm near black void (never pure black) |

## Value plan

- World: mid values only (floor about 55% grey, props 35 to 60%), matte, low contrast.
- Golems: one clearly darker than the floor (celadon), one clearly lighter (shino). Both glossy, so
  a bright specular edge outlines them against the matte floor.
- Effects: the brightest values in the frame (ember sparks, the impact flash), short lived.
- Interface: nameplates and bars small, on little fired tiles, below the golems in contrast.

## Shape language

- Rounded bevel blocks, thick and slightly uneven, like slabs cut with a wire and pressed by hand.
  Nothing has a sharp edge; nothing is a perfect cube.
- Proportions for the high camera: a huge head (a third of the height), huge fists, a barrel
  chest, short stubby legs, flat paddle feet.
- Faces are pressed into the clay: thumb dent eye sockets with ember light inside, and a carved
  mouth. The player golem is round eyed and hopeful; the rival has a heavy carved brow and a
  confident smirk.
- The motion is clay: blocks squash on landing and on hits, then spring back.

## The one feeling

Cozy and handmade: "someone made this little world by hand and it came alive on the table."

## Calls made without asking

- Health shows twice: on the nameplate bar, and in the body (chest glow tracks HP). The bar stays
  the readable truth, the glow is the style.
- Emoji are drawn in code as little glazed icons (heart, star, sweat drop, zzz, !, ?), so they look
  the same everywhere and match the direction.
- No post processing: glow is emissive material plus soft additive halos, grayscale is a CSS
  filter. This keeps it fast.

## Refinement log

- **Pass 0, rough build.** The whole brief works end to end: yard, two fighters, four ambient
  golems, Verlet ragdoll launch, knock, regen, get up, portal, presets, G and B. Impurities seen:
  golems too small (camera at 22 m), hit effects invisible during the hit pause, the player
  showed its back in the idle shot, labels unreadable, the portal's dark pad read as a hole, a
  stray green plant, the floor too orange.
- **Pass 1, composition and values.** Camera to 16.5 m; fighters placed on the axis across the
  view; bigger heads and fists; screen sized nameplates and bubbles; effects visible from their
  first frame; floor desaturated and darkened a step; portal moved to the left edge with a cream
  glazed pad; plant removed. New impurities: faces turned away during the wind up, bones view too
  thin to see, airborne golem flew into clutter.
- **Pass 2, readability of motion.** Head and torso face where the hips face, so the shoulder
  twist of the wind up no longer turns the face away; close camera picks the attacker's three
  quarter side; bones view became thick ember links over ghosted blocks; airborne dust trail and
  a contact shadow that stays under a flying golem; the defender sidesteps and the attacker curves
  in, so hit angles vary from fight to fight.
- **Pass 3, exact replays and framing.** Found that a pose replay could differ (state that reset
  missed, and idle facing read the live camera); fixed, so a seed now replays identically. Picked
  seed 22 for the poses because its launch tumbles upside down toward the camera across open floor.
  Impact flash made smaller and the body flash warm instead of white, so the struck golem keeps
  its shape. The fight camera now follows the action, so the knocked heap stays in frame.
- **Pass 4, small things.** Nameplates nudge apart when two golems overlap on screen; mode label
  moved to the top corner so it never collides with the key hint. Stopped here: the next ideas
  (see below) would add, not remove.

## What I would explore next

- A real "glaze dip" line on each block (glazed top, bare clay bottom) and thumb print dents.
- Chips that stay on the floor for the whole session, so a yard collects the history of its fights.
- A kiln firing ritual as the regen: the knocked golem's cracks fill back up with light from the
  bottom, like a kiln coming up to temperature.
