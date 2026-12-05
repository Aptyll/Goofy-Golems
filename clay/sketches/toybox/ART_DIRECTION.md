# TOYBOX: art direction

> **Claude's synthesis.** A visual sketch made from [the sketch prompt](../../shaped/visual-demo-prompt.md)
> with DIRECTION = TOYBOX. Concept art you can walk around in, not a game.

## The direction in one paragraph

Golems are fresh-out-of-the-blister-pack vinyl toys sitting on a kid's playmat on a sunny Saturday
morning. Every part is a soft, glossy, rounded block with a thick plum ink outline and two flat
cel bands, so a golem reads like a sticker of itself from any angle. Faces are big googly eyes whose
pupils really rattle under gravity and inertia, plus a drawn mouth that changes with the brain's mood.
The world is pale and quiet (butter playmat, peach table, sky haze) so the candy colored toys are the
loudest thing in it, and the hits are louder still: a lemon starburst with a comic word, a ring, a
burst of confetti. Motion is rubber-hose cartoon computed by code: arms stretch on the punch, bodies
squash on the windup and stretch on the launch, eyes spin when dazed.

## Palette

| Role | Hex | Notes |
|---|---|---|
| Floor (playmat) | `#F7E7B4` | Butter, high value, low saturation. Prints on it are one step darker. |
| Table and haze | `#F4CDB8` / `#CFE6F2` | Peach table fading into a pale sky. Quiet. |
| Golem A (player) | `#EE3D52` | Cherry red, mid-dark value. |
| Golem B (rival) | `#2F6BF0` | Grape blue, dark value. |
| Accent (hits) | `#FFD23F` | Lemon. Reserved for impacts, the portal and the dizzy stars. |
| Light | `#FFF4E0` | Warm key light, also the gloss highlight. Never pure white. |
| Shadow and ink | `#8E7BD6` / `#2B1D3D` | Lilac colored shadows; plum ink outlines. Never pure black. |

Ambient golems get their own candy colors (lime, tangerine, bubblegum, grape) but always with the
same ink and the same light, so the cast feels like one toy line.

## Value plan

1. World (lightest, flattest): playmat and table between 75% and 90% value, prints barely visible.
2. Golems: saturated mid to dark bodies inside a dark ink line. The ink line is what separates them
   from the floor in grayscale, so it is never thinner than about 2 px at the default camera.
3. Hit effects: the brightest, most saturated thing on screen, short lived.
4. Interface: small nameplates and pill bars, ink outlined, under the golems in size.

## Shape language

Chunky rounded boxes, never sharp cubes and never capsules. Big head (about a third of the height),
oversized fists and boots, short stubby limbs. Bevels are big enough to catch a gloss highlight, which
is what says "vinyl". Each golem gets one silhouette accessory (crest, antenna, party hat, ears) so it
is recognizable by shape alone. The playmat props are toys too: lettered blocks, a ring stacker, giant
crayons, a bouncy ball.

## The feeling

"Ha! Again!" Loud, silly, made for clips.

## Calls made without asking

- One hit takes the loser from full to 1 HP (knocked). The damage model is undecided and is tested in
  the fight lab, so the sketch only needs a readable chunk.
- No shadow maps: soft lilac blob shadows that shrink with height read better for toys and sell the
  airborne moment.
- Grayscale uses a CSS filter on the whole view, so it costs nothing and covers the nameplates too.

## Refinement log
- **Pass 1 (composition, values).** First render read well (ink lines carry the golems in grayscale) but
  the camera was too close and too high, cropping the yard, and the close shot looked at the loser's
  back. Pulled the default camera back and lower (45 degrees), scaled nameplates with the viewport so
  the phone shot is not mostly UI, grounded the playmat with a soft table shadow, quieted the ring print.
- **Pass 2 (faces and crowding).** Faces were hidden in the idle shot: the player golem now starts
  facing the camera and the rival looks around before staring it down. Bystanders kept walking in front
  of the dazed golem, so they now give a knocked golem room and stop waving at it; the close camera picks
  an unblocked angle in front of the face. Dizzy stars were olive in shadow, so they got a warm shade.
- **Pass 3 (the hit).** Old bubbles ("PUNCH TIME", "!?") hung over the impact, splitting the focus: both
  clear on contact so the starburst is the one focal point. The flash is 80% so the loser keeps a hint of
  its color, the launch is higher and longer with thicker speed lines, and the next fight now starts 12 s
  after the last one began instead of 12 s after it ended.
- **Stopped here** because the next changes would add (more props, more effects) rather than remove.

## What I would explore next

A real smear: stretch the whole flying body along its velocity for two frames, and let the googly
pupils fly loose and pop back on landing. Also a test on a real GPU for frame rate: the sandbox only has
a software renderer (about 9 fps there, which says nothing about a laptop).
