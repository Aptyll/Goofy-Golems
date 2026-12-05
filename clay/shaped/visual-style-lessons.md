# Visual style lessons: Minecraft Dungeons, StarCraft II, League of Legends

> **Claude's synthesis.** Research and interpretation, not Noah's words.
> Main source: [05 concept art stage](../raw/2026-12-05-05-concept-art-stage.md).
> Connected notes: [02 camera, combat, onboarding](../raw/2026-12-05-02-camera-combat-onboarding.md)
> (isometric tabletop camera, funny physics, blocky style that is our own),
> [04 the world is the landing page](../raw/2026-12-05-04-world-is-the-landing-page.md) (good visuals, refined).
> Also: [06 procedural means emergent](../raw/2026-12-05-06-procedural-means-emergent.md) (motion computed by algorithms, emergent fights).
> The prompt built from this research is in [visual-demo-prompt.md](visual-demo-prompt.md).

## Why these three games

All three are watched from a high diagonal camera (02), all three are played in front of an
audience (streams, esports), and all three have to stay readable when the screen is full of
chaos. That is exactly Goofy Golems' problem: a viewer on a phone, watching a Twitch stream at
720p, must instantly understand which golem is which, who is winning, and enjoy a golem flying
across the arena.

**How sure we are.** Lines marked *(source)* are backed by developer statements linked at the end.
Lines marked *(observation)* are Claude's reading of how the games look, widely shared by players
and artists, but not confirmed by the developers in what was found. Several developer talks
(Minecraft Dungeons environment dev diaries, the StarCraft II art panels) exist only as video, so
their details could not be checked here.

## What each game teaches

### Minecraft Dungeons: the lit diorama

- **The world is a diorama seen from above.** Each level reads like a small built model with dark
  edges falling away, which makes the playable space feel precious and focused. *(observation)*
- **Light carries the mood and the beauty.** Torches, lava, glowing crystals and sunlight make simple
  blocky shapes look rich. The 2026 sequel was praised mainly for its "vibrant and dynamic" lighting
  giving "a strong sense of place". *(source: Xbox Wire)* Each room is made distinct "even if it's
  to have different lighting, shapes and objects". *(source: GamingBolt dev diary coverage)*
- **Keep the simplicity, then push the expression.** The VFX lead's goal: "take out what works and
  make it better without ruining the simplicity". Combat effects were made *more expressive* than the
  base game to sell an arcade feel. *(source: VFX Apprentice)*
- **Match the grain.** Effects used the same pixel density as the world, so nothing looked foreign.
  Round effects were translated into blocky friendly shapes (a shield became a hexagon), but true
  circles were kept for radial pushes because a circle reads best for "force goes outward".
  *(source: VFX Apprentice)*
- **Reuse shapes so players learn them.** The same effect shapes recur, so their meaning is learned.
  *(source: VFX Apprentice)*
- **Lesson they regret:** they faked glow with radial gradients instead of bloom for mobile and wished
  they had used bloom. *(source: VFX Apprentice)* For us: real glow matters; budget for it.
- **The top-down camera is cheap.** Fewer objects need rendering than first person, which frees budget
  for light and effects. *(source: VFX Apprentice)*

### StarCraft II: read the army at a glance

- **Nothing is subtle.** Art director Samwise Didier: "every character is over the top; every
  environment is either beautiful or battle scarred." *(source: GameSpot panel)*
- **Built for the overhead view.** Models were tuned to look right from the RTS camera, with strong
  silhouettes and exaggerated proportions so units are "easy to distinguish at a glance".
  *(source: GameSpot panel)*
- **Effects are "tight, fast, and quick"** so they never hide the action in competitive play.
  *(source: GameSpot panel)*
- **Varied animation.** Units got several move cycles so a group never moves in lockstep, which keeps
  a crowd alive. *(source: GameSpot panel)*
- **Color stays vivid on purpose:** "you can't have everybody just be brown and realistic." Team color
  is painted onto units and changes how the whole faction reads. *(source: PC Gamer interview)*
- **Each environment gets its own color scheme** so places are memorable. *(source: GameSpot)*
- **Don't let mood lighting eat readability.** Map makers warn that heavy lighting changes make units
  hard to tell apart. *(source: Tuts+ SC2 level design)*
- **Units pop, ground recedes.** Terrain is busy in detail but quiet in contrast and saturation, while
  units carry the bright team color. *(observation)*

### League of Legends: clarity as a rule

- **Silhouette first.** "The single most important thing for champion recognition." Silhouettes also
  signal role (bulky reads as tank) and facing direction. *(source: Riot, Clarity in League)*
- **Attention matches importance.** "The amount of attention an ability grabs should match its level
  of importance." Visual impact should equal gameplay impact. *(source: Riot clarity and VFX guide)*
- **Noise kept minimal**, effects linger briefly "to reduce visual noise". *(source: Riot)*
- **The map frames, never competes.** The Summoner's Rift update simplified "shapes and values to make
  for easy visual reads" so the map can "sit behind and frame" the champions. Layers: environment at
  the bottom, characters and effects above, a slim UI on top. *(source: PCGamesN on the Rift update)*
- **Concrete VFX rules** *(source: Riot VFX style guide PDF)*:
  - Every effect has one focal point: high value range, opacity, clean silhouette. Secondary parts are
    lower value, softer, smaller.
  - Higher value range and higher saturation draw the eye; avoid pure black and pure white, which read
    as UI or environment.
  - Effects have a wider value and saturation range than the character model.
  - Prefer analogous colors; if complementaries meet, one must clearly be secondary.
  - Mix soft and sharp shapes; no photographic textures or noisy detail.
  - Every effect has anticipation and dissipation; outros are dimmer and quieter.
  - Visual size must match the gameplay area exactly.
- **Painterly, timeless world.** Hand painted, softly lit, stylized forms that age well instead of
  chasing realism. *(observation, supported by "timelessness" in the Rift update coverage)*

## Shared principles (the part we keep)

These show up in all three games, so they are the strongest candidates for Goofy Golems.

1. **A value hierarchy: world quiet, characters loud, effects loudest, UI smallest.** Squint at a
   screenshot: the golems should be the first thing you see, the hit effects the brightest thing.
2. **Silhouette over detail.** At stream resolution, shape and color identify a golem, not texture.
3. **Exaggeration tuned for the high camera.** Bigger heads, hands, weapons and hits than "realistic",
   because the camera is far away.
4. **Light makes simple shapes beautiful.** Warm key light, cool shadow, glowing sources, soft depth.
5. **Effects are short, shaped and honest.** Anticipation, impact, dissipation; size equals effect.
6. **Each place has its own palette**, so a clip tells you where it happened.
7. **Restraint.** Every element earns its place, which is Noah's "refined": remove impurities until
   pure (04).

## What Goofy Golems adds that none of them have

- **Comedy physics as a visual feature.** Golems tumbling across the arena (02) need ragdoll like
  motion, squash and stretch, impact frames, dust puffs and a camera that loves a big launch.
- **Golems built from blocks you style.** Silhouette must survive any combination of parts, like
  League's rule that skins never break the core silhouette.
- **Thought bubbles** (03) are part of the picture, so the style needs a place for readable text in
  the world.
- **The world is the landing page** (04), so the first frame is the marketing. Beauty in the first
  three seconds matters more than in any of the three references.

## Motion: procedural, not canned (06)

Noah's meaning of procedural: "the emergent behavior at the end of a system with many interconnected
parts working. Like an emergent fight." His reference image builds a creature in three layers: a
chain of joints held at fixed distances, circles of different sizes along it, then a body skinned
around the circles. (06)

What this means for the look *(Claude's interpretation)*:

- **Motion is part of the style.** None of the three reference games rely on this, so it is a place
  where Goofy Golems can look unlike its references. A golem that steps, stumbles and tumbles by
  simulation reads as alive and makes every fight clip different.
- **The layers map onto golems:** joints, then blocks hung on the joints, then the styled surface.
- **Common techniques** that fit a small web demo: distance constraint chains (a point follows the
  one before it at a fixed length; an EA technical artist's undulating fish works this way, with
  spring driven tips constrained back to bone length, *source: 80.lv*), springs and damping for
  follow through, two bone or FABRIK IK for limbs, feet that step only when the body drifts too far,
  and a ragdoll on hit that springs back to standing. David Rosen's GDC talk on Overgrowth is the
  classic case for "very few key frames" with code doing the rest. *(source: Game Developer)*
- **Readability still rules.** Simulated motion must still have clear anticipation and impact, so
  the brain's wind up and the hit pause are authored beats inside the simulation.
- **It links to the Training Ground** (03): a bones overlay that shows the rig is both a debug view
  and a beautiful thing to watch.

## Staying original (Mojang and other IP)

"Inspired by, never copied: name the principles, not the assets." Blocky is a genre (voxel games
long predate and follow Minecraft); the risk is in specific trade dress. Guardrails for every demo:

- No 16 by 16 pixel art textures on cubes, no grass block (green top, dirt sides), no Minecraft mobs,
  characters, items, fonts, logos or UI, and nothing that looks like Steve, a Creeper or a Minecraft
  golem.
- Nothing from StarCraft or League either: no races, units, champions, map layouts, or their UIs.
- Our golems are our own: blocky but with a different grain (bevels, clay, stone, toy plastic, glaze),
  proportions, and faces.
- When in doubt, describe the principle ("dark diorama edges", "team color on the shoulders") and
  never the asset.

*Not legal advice.* Before launch, a real IP review of the final style is worth doing.

## How to prompt an AI agent for visual work

From Anthropic's prompting guidance and frontend design research, applied to this task:

- **Models drift to the average.** Without direction they produce the most common, "on distribution"
  look. Name the defaults to avoid, and ask for committed, specific choices. *(source: Anthropic
  cookbook and skills blog)*
- **Explain why, not only what.** Context and motivation produce more targeted results than bare
  rules. *(source: Anthropic best practices)* So the prompt explains the game, the audience and why
  readability matters.
- **Be explicit about ambition.** Ask directly for more than the minimum. *(source: Anthropic)*
- **Lock what should match, vary what should differ.** Locked themes give consistency; varied
  inspiration gives diversity. *(source: Anthropic cookbook)* For five comparable demos: one fixed
  brief (same scene, camera, beat) plus one direction slot.
- **Ask for a stated direction before code.** Committing to one aesthetic, written down first, beats
  hedging. *(source: Anthropic cookbook)*
- **Give the agent eyes.** Long visual tasks need a way to check the result: screenshots in a browser,
  cropping and zooming to inspect. *(source: Anthropic best practices, Opus 5.5 guide)*
- **Name the patterns to avoid, then extend the list** after seeing the first result.
  *(source: Opus 5.5 guide)*
- **Keep a checklist and a log** for multi pass work. *(source: Opus 5.5 guide)*

## Sources

- Riot Games: [Clarity in League](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/), [League's VFX style guide](https://nexus.leagueoflegends.com/en-us/2017/10/dev-leagues-vfx-style-guide/) ([PDF](https://nexus.leagueoflegends.com/wp-content/uploads/2017/10/VFX_Styleguide_final_public_hidpjqwx7lqyx0pjj3ss.pdf))
- PCGamesN: [How Riot's Summoner's Rift update is improving clarity](https://www.pcgamesn.com/how-riots-summoners-rift-update-is-improving-clarity-in-league-of-legends)
- GameSpot: [Blizzard talks StarCraft II art design](https://www.gamespot.com/articles/blizzard-talks-starcraft-ii-art-design/1100-6171176/), [HotS artists color in unit design](https://www.gamespot.com/articles/starcraft-ii-heart-of-the-swarm-artists-color-in-unit-design/1100-6341883/)
- PC Gamer: [SC2 Week: Zerg art style](https://www.pcgamer.com/sc2-week-brand-new-zerg-art-style-revealed)
- Tuts+: [StarCraft II level design: aesthetic design](https://code.tutsplus.com/starcraft-ii-level-design-aesthetic-design-and-editor-tips--gamedev-3312t)
- VFX Apprentice: [How Mojang reimagined Minecraft VFX for Minecraft Dungeons](https://www.vfxapprentice.com/blog/mojang-vfx-of-minecraft-dungeons)
- GamingBolt: [Minecraft Dungeons dev diary on environmental design](https://gamingbolt.com/?p=432698)
- Xbox Wire: [Minecraft Dungeons II details](https://news.xbox.com/en-us/2026/06/10/minecraft-dungeons-2-arpg-details-demo-xbox-games-showcase-2026/)
- 80.lv: [This fish moves using simple physics math](https://80.lv/articles/this-fish-moves-using-simple-physics-math); Game Developer: [An indie approach to procedural animation](https://gamedeveloper.com/design/video-an-indie-approach-to-procedural-animation) (David Rosen, GDC 2014)
- Anthropic: [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), [Prompting Claude Opus 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5), [Prompting for frontend aesthetics](https://platform.claude.com/cookbook/coding-prompting-for-frontend-aesthetics), [Improving frontend design through skills](https://claude.com/blog/improving-frontend-design-through-skills)
