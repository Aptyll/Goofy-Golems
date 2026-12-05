# CARDBOARD: art direction

> **Claude's synthesis.** A visual style sketch made from [the sketch prompt](../../shaped/visual-demo-prompt.md)
> with DIRECTION = CARDBOARD. Written before any code, then kept as a log of refinement passes.

## The direction in one paragraph

A rainy Saturday, a kitchen table, a kid with a box of scraps. The golems are what came out of
it: boxes held together with tape, faces drawn on in thick marker, arms and legs pinned on with
brass paper fasteners so they swing. They fight on a green cutting mat with a giant coffee mug,
pencils and a roll of masking tape looming at the edges, so the world is instantly toy sized.
Warm light from a window falls across the table and you can see the window frame in the
shadows. Everything is a little crooked and a little scuffed, nothing is glossy, and every
interface element is something you could make with the same scraps: names on torn masking
tape, health in marker scribble, thoughts on paper cutouts. When a golem gets hit, its box
flaps flap, paper scraps fly, and it tumbles like an empty box would, light and hollow.

## Palette

| Role | Hex | Notes |
|---|---|---|
| Floor: cutting mat | `#4E6A62` | Deep sage cutting mat, grid lines `#8FB0A2`. The quiet base, mid-dark value |
| Table and props | `#B07A48` | Warm oak, darker than the golems, fades to a dark room `#2A1F1A` |
| Golem A body / tape | `#C8955A` / `#E2483A` | Kraft corrugated box with tomato red tape. The player |
| Golem B body / tape | `#EEE3CC` / `#3F7FCC` | Box painted cream, blue painter's tape. The AI opponent |
| Accent: marker ink | `#23283A` | Faces, outlines, handwriting. Never pure black |
| Light: window sun | `#FFE1B5` | One warm key light from the front left, window frame gobo |
| Shadow: cool fill | `#5B6497` | Hemisphere ground color and back rim light, so shadows read blue |

## Value plan

- Darkest: the room beyond the table (`#2A1F1A`), then the cutting mat (luminance about 0.40).
- Middle: the oak table and props, kept a step below the golems and lower in saturation.
- Bright: golem A (kraft, about 0.62) and golem B (cream, about 0.89). In grayscale both separate
  from the mat by value alone; A from B by value too (mid vs light), not only by hue.
- Brightest: hit effects (cream paper scraps, a warm white flash) and the flash on the hit golem.
- Interface: small cream tape and paper labels, lower contrast than the golems' faces.

## Shape language

- Boxes, honestly: crisp edges, slightly crooked proportions, visible flaps on the torso top.
  Big head box (about a third of the height), chunky fist boxes wrapped in tape, flat foot boxes.
- Joints are brass paper fasteners, so limbs pivot like a paper puppet.
- Golem A: squat kraft box with four open top flaps and two flappy ear flaps on the head.
- Golem B: taller cereal box head with a bendy straw antenna that wobbles on its own chain.
- Ambient golems: smaller, pastel printed boxes (mint, coral, sky, dark kraft), each with a
  scrap of notebook paper as a nameplate, which quietly marks them (and B) as AI.
- Motion: light and hollow. Flaps spring open on landings and flap in flight, bodies bounce, and
  everything settles with a wobble.

## The one feeling

"A kid made this, and it is alive." Homemade, charming, instantly funny.

## Calls made without asking

- Golem A is the player; B is an AI opponent, so B gets the AI style nameplate (paper scrap).
- One big hit per fight, from full health to knocked at 1 HP, to keep the fight short and clear.
- The portal leads to a hand lettered "RANKED" sign and drops you back into the yard, since the
  sketch has only one scene.
- No sound, to spend the time on look and motion.

## Refinement log

Each pass: impurities seen in the captured poses, then what was fixed.

1. **Pass 1 (composition and correctness).** The hit flashed every golem white instead of only the
   loser; the camera sat so far back that golems were about 40 px tall in the phone test; the
   ragdoll's paper scraps cast a rash of black square shadows; `pose()` was not repeatable (step
   timer and ambient minds were not reset). Fixed all four; default camera moved from 25 to 19.5
   units away; scraps no longer cast shadows.
2. **Pass 2 (values and the money shot).** The launched golem flew off the mat and out of frame; the
   window frame shadows cut black stripes across the fight floor and out-shouted the golems; the oak
   table was as orange as golem A; the mat grid was too bright; shadows were neutral gray. Launch
   speed lowered and the camera now follows the fight; window bars moved so the whole mat sits in
   one sunny pane with the frame shadows on the table around it; table darkened and desaturated;
   grid lines dimmed by a third; hemisphere light turned cool sky over warm bounce so shadows read
   blue.
3. **Pass 3 (faces and the close shot).** In the close shot the attacker's angry face turned away
   from the camera, because the head followed the torso's wind up twist. Now the head keeps its eyes
   on the target while the shoulders twist (a small procedural rule, and it reads as intent). The
   close camera is chosen from the fight line so the attacker shows a three quarter face; flash
   fades on a curve so the hit golem keeps its identity; mouths drawn thicker.
4. **Pass 4 (small things).** Brass fasteners rendered as dark dots (metal with nothing to
   reflect); made them a warm low-metal brass so the joints read. Stopped here: the next pass would
   add things rather than remove or sharpen them.

## Known limits

- Frame rate was only measured in the sandbox's software renderer (about 20 fps there). It has not
  been checked on a real GPU; the scene is small (about 120 meshes, one shadow map, no post
  effects), so 60 fps on a mid range laptop is likely but unverified.
- The fight is one scripted brain sequence with seeded variety (who attacks, aim, wind up length,
  launch angle, spin). The physics is a small verlet ragdoll written for the sketch, not the game's
  planned engine.
