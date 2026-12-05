# The sketch prompt: visual style demos

> **Claude's synthesis.** A prompt for Noah to paste into about five threads, each producing a
> playable visual sketch of one direction for Goofy Golems.
> Sources: [05 concept art stage](../raw/2026-12-05-05-concept-art-stage.md),
> [06 procedural means emergent](../raw/2026-12-05-06-procedural-means-emergent.md),
> [08 shared world, knocks, health bars](../raw/2026-12-05-08-shared-world-knocks-health-bars.md), and the research in
> [visual-style-lessons.md](visual-style-lessons.md). Results land in [`clay/sketches/`](../sketches/).

## How to use it

1. Copy the prompt below.
2. Replace the DIRECTION line with one name: KILN, QUARRY, LANTERN, TOYBOX, CARDBOARD, or WILD CARD.
3. Post it in the project chat and ask for a new thread that runs it word for word. One thread per
   direction. Running WILD CARD twice is a cheap way to get extra surprises.
4. Each thread replies with a playable link and four comparison shots taken from the same poses, so
   you can line them up.
5. When comparing, try G (grayscale) on each: the one whose golems still pop is the most readable.
   Try B (bones) to see the procedural rig.

## Assumptions

- The sketch threads run in this project's cloud sandbox, with Playwright and Chromium
  preinstalled. Checked on 2026-12-05: headless Chromium has WebGL 2 there; CDNs (jsdelivr, unpkg,
  cdnjs) are blocked but npm is allowed, so the prompt tells threads to route the CDN to a local
  npm copy for screenshots. That route trick was tested with three@0.170.0 and works.
- Artifacts allow scripts from cdn.jsdelivr.net/npm, so the published page loads Three.js from there.
- A thread may fall short on the procedural rig, which is the most ambitious part. The prompt says
  what to protect first (the hit and the launch).

## The prompt

```text
Make a visual style sketch for Goofy Golems: an interactive 3D mockup that shows what the game could look like.

DIRECTION: [paste one direction name from the list at the end, or write WILD CARD]

<why>
Noah is in the concept art stage. He is running this same prompt in about five threads, each with a different DIRECTION, and will compare the results side by side to pick the visual direction of the game. Your sketch has two jobs: be the most convincing version of its direction, and be easy to compare with the others. It is concept art you can walk around in, not a game. Spend your effort on look and motion. Skip game systems such as menus, stats and saving.
</why>

<the_game>
Goofy Golems is a viral web game for Twitch streamers and their chat. Loop: style your golem, train it, fight other golems. Golems fight on their own with an AI written brain, so players mostly watch. Clips come from funny physics: golems tumbling and flying across the arena. Viewers often watch on a phone at stream resolution, so golems must read instantly. The world will be shared with live players later; for now it is filled with AI golems that feel alive. The camera is a tabletop view: a high diagonal angle looking down on the world like a board game, free to orbit and zoom, with a polished default. There is no landing page: the link drops you into the world, and portals you stand on replace pages. The style is blocky, but it must be our own.

For background, skim these in the repo: clay/shaped/visual-style-lessons.md (the research behind this prompt), clay/shaped/themes.md, clay/shaped/the-world-is-the-landing-page.md, clay/shaped/fights-that-emerge.md (procedural golem motion). This prompt wins where they differ.
</the_game>

<fixed_brief>
Every sketch shows the same scene, so only the style differs:
1. A small arena yard, about eight golem heights across, with a clear fighting floor, a few props at the edges, and the world falling away or fading beyond them.
2. Two golems of the same build with different styling. They are made of chunky blocks (head, torso, arms, fists, legs) so parts could be swapped later, and each has a face with personality.
3. The player golem walks with WASD. Its feet plant and step on their own, its body leans into the motion and its arms swing with lag (see <motion>).
4. The fight, which starts on its own every 12 seconds and on Space: the two golems close in, one winds up, a big hit lands (a few frames of hit pause, flash, shockwave, debris, small camera shake), and the other launches across the arena tumbling, bounces and lands in a heap. Nobody dies in the open world: the loser is knocked, sits stunned at 1 HP for a few seconds (dizzy effect over its head), then regenerates to full and scrambles back up. The flow is always the same, but the details (where the hit lands, how the loser spins, how it lands) come out of the simulation, so no two fights look identical. This is the money shot. Make it funny and make it read.
5. Thought bubbles that the golem's brain says as it changes state, for example "PUNCH TIME" and then "ow".
6. A floating nameplate with a silly name over each golem, with a stylized health bar under it, in the spirit of League of Legends and StarCraft II bars but drawn in your direction's own style. It drains with a satisfying chunk on the hit, shows the knocked state at 1 HP, and visibly refills during the regen. Keep bars small and clean so they stay below the golems in the value hierarchy.
7. Three or four ambient AI golems around the yard edges, so the world feels alive and populated, as if other players were there. Each has a personality (curious, lazy, show off, nervous) shown through how it moves. They wander, notice each other, and react with small emoji or thought bubbles: cheering or wincing at the big hit, waving, getting bored. Keep them simple and cheap; they are atmosphere, but they should make you smile.
8. One portal at the edge of the yard. Walking onto it fills a ring for about a second and plays a teleport effect.
9. Camera: the default view is your best tabletop shot. Drag to orbit, wheel to zoom, keys 1, 2 and 3 jump to the presets default, close and wide.
10. G toggles a grayscale view for checking values. B toggles a bones view that draws each golem's joints and links over the model, like a debug overlay.
11. Interface: only a small, quiet key hint that fades after a few seconds. Nameplates, health bars and bubbles live in the world above the golems. The world is the interface.
</fixed_brief>

<motion>
Noah loves procedural animation: every movement computed by an algorithm, characters brought to life with math, and fights that emerge from many small interconnected parts rather than from canned clips. His reference is a creature built in three layers: a chain of joints held at fixed distances, circles of different sizes along the chain, and a body skinned around the circles. For a golem the layers are joints, then blocks hung on the joints, then the styled surface. Apply that spirit:
- No keyframed animation clips. Each golem is a small rig of joints driven by code: springs and damping for follow through, distance constraints for chains, simple IK (two bone or FABRIK) for legs and arms.
- Feet stay planted and take a step only when the body drifts too far from them, so walking, turning and stumbling come out of the same rule.
- Hits are impulses. The loser becomes a loose ragdoll of its blocks held together by joint constraints, tumbles under gravity, then blends back to standing with springs. Write the small physics yourself; no physics library is needed.
- A tiny brain per golem (approach, wind up, strike, recover) picks targets and timing with some randomness. Seed the randomness so a fight can be replayed exactly.
- The style should shape the motion too: a clay golem might squash, a stone one might grind, a cardboard one might flap.
</motion>

<principles>
Distilled from Minecraft Dungeons, StarCraft II and League of Legends. Apply the principles, never the assets.
- Value hierarchy: the world is quiet, golems are loud, hit effects are loudest, interface is smallest. In grayscale the golems must still separate from the floor.
- Silhouette over detail: each golem is recognizable by shape and color alone at a quarter of the screen width. Big heads, hands and fists: exaggerate for the high camera.
- Light makes simple shapes beautiful: a clear key light, colored shadows, glowing sources, soft depth. Real glow beats faked gradients, used with restraint.
- Effects are short, shaped and honest: anticipation, impact, dissipation. One focal point per effect, size matched to the hit, nothing lingers.
- Avoid pure black and pure white except as deliberate accents. Prefer analogous colors with one sharp accent.
- Nothing is subtle in the motion: snappy timing, squash and stretch, overshoot. Because motion is simulated, the two golems never move in lockstep.
- Refined means many small changes that remove impurities until the thing is pure. Every element must earn its place.
</principles>

<originality>
The style must be ours. Do not use or imitate 16 by 16 pixel art textures on cubes, grass blocks with a green top and dirt sides, or any Minecraft mob, character, golem, item, font, logo or interface. Nothing from StarCraft or League of Legends either. Blocky is a shape language, not permission to copy: find a different grain through bevels, material, proportion and faces.

Also avoid the generic AI 3D look: a gray checkerboard or flat green plane under a default sky, untextured gray materials, capsule characters, neon cyberpunk, purple gradients, bloom on everything, orbit controls around a box. If your first result looks like a tech demo, it is not done.
</originality>

<tech>
- Stack: plain HTML, CSS and JavaScript (ES modules) plus Three.js, the game's locked frontend stack. No frameworks (React, Vue, Svelte and the like), no bundler or build step, no TypeScript.
- One self contained index.html. Load Three.js from cdn.jsdelivr.net/npm through an import map, pinned to an exact version (three@0.170.0 is known to work). Build every model, texture and sound in code: no other external files. Sound is optional; if you add it, start it on the first click.
- Smooth 60 fps on a mid range laptop. Prefer cheap tricks (vertex colors, gradient ramps, fake contact shadows) to heavy post processing; use at most two post effects.
- Soften camera shake under prefers-reduced-motion.
- Expose window.sketch.pose(name) with names idle, impact, airborne and close. Each replays a seeded fight, freezes at that moment and sets the matching camera, so shots are repeatable.
- The cloud sandbox blocks CDNs but allows npm. For local screenshots, npm install the same three version and serve it to the page with Playwright's page.route for the jsdelivr URLs. The published Artifact keeps the CDN import map, which Artifacts allow.
</tech>

<process>
1. Before any code, write ART_DIRECTION.md: the direction in one paragraph in your own words, a palette of 5 to 7 hex values with roles (floor, golem A, golem B, accent, light, shadow), the value plan, the golems' shape language, and the one feeling a viewer should have. Commit to it. Do not hedge between styles.
2. Build the whole fixed brief roughly first, then make it beautiful. If something has to give, keep the hit and the launch great and simplify the walk.
3. Look at your work. Use Playwright (preinstalled) at 1280 by 720 to capture the four poses: idle, impact, airborne, close. Also capture impact in grayscale, and idle scaled to 480 wide as the phone stream test. Inspect them closely, cropping and zooming where needed.
4. Refine in at least three passes. Each pass: list the impurities you see (anything muddy, noisy, generic, unreadable, unfunny or off direction), fix the biggest, recapture, and compare with the last pass. Early passes fix composition, values and silhouettes. Late passes fix small things: a timing curve, an edge highlight, a particle count. Log each pass in ART_DIRECTION.md in a line or two.
5. Stop when another pass would only add, not remove or sharpen.
</process>

<deliver>
1. Put the sketch in clay/sketches/<direction-name>/ (lowercase): index.html, ART_DIRECTION.md and the PNG shots. Touch no other files, so the parallel threads never conflict.
2. Publish index.html as an Artifact so Noah can play it in one click.
3. Open a pull request from a feature branch and merge it yourself without waiting for review (project rule). After the merge, the sketch should also be live on the project's GitHub Pages site at https://aptyll.github.io/Goofy-Golems/clay/sketches/<direction-name>/ ; check it loads and include that link too.
4. Reply to Noah with the Artifact link, the idle shot, and three lines: the direction in one sentence, what works best, and what you would explore next. Do not stop to ask him questions; make the calls yourself and note them.
</deliver>

<directions>
Only the DIRECTION named at the top applies. The others are listed so you can stay clearly distinct from them. Each is a starting point: interpret it, push it, make it yours.

KILN: Fired clay and glaze. Golems are terracotta and glazed ceramic blocks with soft bevels, kiln-orange light glowing through cracks in the chest. The yard is a warm clay diorama whose edges drop into darkness, lit by a low late afternoon sun with long soft shadows. Hits throw clay chips and ember sparks. Feeling: handmade and cozy, a living tabletop model.

QUARRY: Carved stone and bold team color. Chunky chiseled granite golems with bright painted bands on shoulders and fists, one team warm, one cool. The yard is a sun bleached quarry floor, pale and low in contrast, so the golems pop. Clear midday light, crisp shadows. Hits are tight and fast: stone shards and a clean shockwave ring. Feeling: sporty and legible, built to be watched like an esport.

LANTERN: Night garden of moss and runes. Golems of dark mossy stone with glowing rune cores and eyes, each in its own glow color. The yard is a twilight garden lit by hanging lanterns, with soft fog, fireflies and strong rim light. Hits burst in the golem's glow color. Feeling: magical and moody. The challenge is staying readable in the dark.

TOYBOX: Saturday morning toy shelf. Golems are glossy vinyl toys with thick ink outlines, cel shading, candy colors and big googly faces. The yard is a bright playmat world. Motion is pure cartoon: heavy squash and stretch, smear frames, comic impact shapes, confetti. Feeling: loud, silly, made for clips.

CARDBOARD: Kitchen table craft project. Golems are built from cardboard boxes, tape and marker drawn faces, with paper fasteners at the joints. The yard is a craft mat on a big wooden table, with oversized everyday objects at the edges (a mug, pencils) for scale. Warm window light. Hits pop paper scraps and cardboard dust, and flying golems flap. Feeling: homemade, charming, instantly funny.

WILD CARD: Invent a direction clearly different from all five above in material, palette and light. Name it, and state in ART_DIRECTION.md why it suits Goofy Golems, before you build.
</directions>
```

## Fight feel is tested elsewhere

The sketches script one fight so the styles can be compared; their hit and knock are a stand-in.
Which damage system feels best (Noah, notes 10 and 11: 1v1 ranked, 15 to 30 second fights) is
tested in a separate fight lab demo where `M` switches damage models live on the same seed. See
[damage and fight feel](damage-and-fight-feel.md#how-the-demos-test-it-the-fight-lab). This
prompt is unchanged so sketches already running stay comparable.

## How the prompt was refined

Noah's definition of refined is many small changes that remove impurities. The prompt went through
these passes; each line names the impurity removed.

1. **v1, the naive prompt** (about 120 words): "Build a Three.js arena with two golems, apply what
   Minecraft Dungeons, SC2 and LoL do well, make it beautiful, take screenshots." Impurities:
   "beautiful" means nothing to a model, which drifts to the average; asking it to study the games
   itself would give five different, unchecked readings; no reason why; no fixed scene, so five
   results could not be compared; no definition of done.
2. **v2, structure:** added the why (concept art stage, compare five), the game, a fixed scene.
   Impurities: principles and process were still placeholders; directions undefined; nothing about
   IP beyond "don't infringe".
3. **v3, substance:** distilled principles from the research into rules a model can check (value
   hierarchy, silhouette at a quarter of the screen, effect timing); a concrete IP do-not list; a
   list of generic AI 3D defaults to avoid; an art direction file written before code; a capture,
   inspect, refine loop of at least three passes; five directions that differ in material, palette
   and light, plus a wild card.
4. **v4, comparability and reality:** tested the sandbox and found CDNs blocked, so added the npm
   route trick; added repeatable poses so all five threads shoot the same moments; a grayscale key
   and a phone size shot as built in readability tests; "touch only your folder" so parallel PRs
   never conflict; "only your DIRECTION applies" so threads don't blend directions; no questions to
   Noah mid way.
5. **v5, motion (note 06):** replaced the scripted fight with procedural motion: joint rigs, springs,
   IK stepping, ragdoll on hit, a tiny seeded brain, and a bones view. Fights keep the same flow but
   differ in detail, which is what makes clips.
6. **v6, contradictions removed:** "not on systems" clashed with the motion system, so it now names
   the systems to skip (menus, stats, saving); thought bubbles now come from the brain; the fish's
   three layers are translated for golems (joints, blocks, surface); a priority rule for when time
   runs short.
7. **v7, a living world (note 08):** added three or four ambient AI golems with personalities that
   react to each other with emoji and thought bubbles, stylized health bars in the spirit of League
   and StarCraft II, and the knock rule (no death: stunned at 1 HP, then regen to full). Nameplates,
   bars and bubbles are named as world elements so the "world is the interface" rule still holds.
8. **v8, locked stack:** Noah fixed the frontend as vanilla HTML, CSS, JS and Three.js with no
   frameworks, so the prompt now says so explicitly.
