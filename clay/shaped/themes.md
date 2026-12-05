# Themes

> **Claude's synthesis.** This is an interpretation of the raw notes, not Noah's words.
> Each line cites the note it came from. Raw notes: [01 the pitch](../raw/2026-12-05-01-the-pitch.md),
> [02 camera, combat, onboarding](../raw/2026-12-05-02-camera-combat-onboarding.md),
> [03 training ground, two front doors](../raw/2026-12-05-03-training-ground-two-doors.md),
> [04 the world is the landing page](../raw/2026-12-05-04-world-is-the-landing-page.md),
> [05 concept art stage](../raw/2026-12-05-05-concept-art-stage.md),
> [06 procedural means emergent](../raw/2026-12-05-06-procedural-means-emergent.md),
> [07 procedural animation transcript](../raw/2026-12-05-07-procedural-animation-transcript.md) (third party, pasted by Noah),
> [08 shared world, knocks, health bars](../raw/2026-12-05-08-shared-world-knocks-health-bars.md),
> [09 parts, physics, player abilities](../raw/2026-12-05-09-parts-physics-player-abilities.md),
> [10 quick ranked fights](../raw/2026-12-05-10-quick-ranked-fights.md),
> [11 ranked is 1v1](../raw/2026-12-05-11-ranked-is-1v1.md),
> [12 tech stack](../raw/2026-12-05-12-tech-stack.md),
> [13 free to play, cosmetics, browser only](../raw/2026-12-05-13-free-to-play-cosmetics-browser.md),
> [14 streamer questions are hard](../raw/2026-12-05-14-streamer-questions-are-hard.md),
> [15 first game Elo number](../raw/2026-12-05-15-first-game-elo-number.md),
> [16 train two ways, gray golems](../raw/2026-12-05-16-train-two-ways-gray-golems.md),
> [17 presets improve through play](../raw/2026-12-05-17-presets-improve-through-play.md),
> [18 golem memory persists](../raw/2026-12-05-18-golem-memory-persists.md),
> [21 cheats, moderation, no mobile](../raw/2026-12-05-21-cheats-moderation-no-mobile.md),
> [24 client side training, bring your own key](../raw/2026-12-05-24-client-side-training-byo-key.md),
> [22 sound and identity](../raw/2026-12-05-22-sound-and-identity.md).

## Product framing
- Goofy Golems is the product. Events (IronJam first, then weekly tournaments, themed
  challenges like "no punching, only shoving") are things the site hosts, not what it is. (03)
- New players and developers both matter; community is what keeps them. (03)

## Two front doors, one game
- **Players:** style, watch a fight, share a clip. Done in 2 minutes, no code. (02, 03)
- **Builders:** Training Ground, AI prompt kit, clear rulebook. Hours deep. (01, 03)
- They meet in ranked: a preset golem can face a carefully trained one. (01, 03)

## Core loop
- **Style, Train, Fight.** The three verbs of the game. (01)
- The first session runs the loop in miniature: name and customize, then straight into a
  fight you watch, then back to the client to style, train, upgrade and climb. (02)

## Watching, not controlling
- In combat you lose control and watch your golem fight on its own. (02)
- You can walk your golem around a world with WASD outside of combat. (02)
- This makes training the real skill: what you taught the golem is what plays. (01, 02)

## Brains you can program
- Golems run a "brain" JS file. Players can ask AI to write one in plain language (NLP). (01)
- The game provides the environment, engine, framework and language for training. (01)
- Aimed squarely at the hacker, bot and scripting crowd, while presets keep it easy to start. (01)

## The Training Ground (heart of the site)
- Code beside golem, live reload on save. (03)
- Debug overlays: vision range, aim, tracked enemy. (03)
- Thought bubbles the brain can trigger ("PUNCH TIME"). Debug tool and likely the most
  clippable feature. (03)
- Slow motion, pause, step-by-step. (03)
- Training dummies with fixed behaviors (still, runner, charger, dodger). (03)
- Drills double as the tutorial: learn by doing. (03)
- Flagged by Noah as a real chunk of work. (03)

## Community
- Open brains: opt-in sharing, fork and remix, credit chains. (03)
- Golem of the Week (site and YouTube), hall of fame for event winners. (03)

## Streamers and their chat
- Built for Twitch streamers playing with their communities. (01)
- Chat co-writes the prompt that trains the streamer's golem. (02)
- Noah finds the streamer questions hard and has no answers yet, so they were researched. (14)
- Working rule (synthesis): chat shapes the golem between fights and reacts during them; it never
  steers. Fights are watched, not controlled (02), so stream delay stops mattering.
- Explored in depth in [streamers and chat](streamers-and-chat.md): co-prompting, the moment chat
  loses it, viewer golems, safety for chat written prompts, clip principles.

## Virality
- No sign-up to play; sign-up only for ranked. (02)
- Ranked ladder with Elo, easy to share. (01)
- "My golem vs yours" challenge links. (02)
- Built for clips: goofy physics, golems flying across the arena, silly names and looks. (02)

## The world is the landing page
- No traditional landing page: the link drops players straight into the world with their
  character. (04)
- Walk between areas WoW style; portals you stand on replace pages. "Just game all the time." (04)
- Customize in real time in the world (gear, transmog style), inspired by WoW and Roblox, not
  copied. (04)
- Players should always be in the world, moving, seeing its beauty. Good visuals matter. (04)
- Refined means many small changes that remove impurities until it is pure. (04)
- Explored in depth in [the world is the landing page](the-world-is-the-landing-page.md).

## Procedural means emergent
- "Procedural" is Noah's word for the emergent behavior at the end of a system of many
  interconnected parts. Fights are emergent, not animated. (06)
- Beauty from math: every movement computed by an algorithm, like the procedural fish built
  from a chain of constraints, circles and IK legs. (06, 07)
- Working rule (synthesis): we write the rules, never the result. Brain gives intent, motors
  try, physics decides, decoration reacts.
- Explored in depth in [fights that emerge](fights-that-emerge.md).

## Parts, physics and player-built abilities
- Golems are built from parts and physics. Style is purely cosmetic. (09)
- Built in: only basic movement and interactions. Punch, shove, grab, throw and block are
  abilities players program; the game ships defaults; players customize them and can build
  their own ability UI with AI. (09)
- The core foundation is the golem interacting with the world. (09)
- A realistic simulation, not a fantasy MOBA: no unique abilities that go against reality. (09)
- Synthesis: a physical frame with a weightless cosmetic shell, and a tiny actuator API
  (reach, grip, tone, lean, drive) that every ability, including our defaults, is built from.
  See [fights that emerge](fights-that-emerge.md#the-minimal-actuator-api-proposal).

## A living world
- Shared with live players eventually, like Roblox or WoW; single player with AI golems first. (08)
- AI golems feel alive: personality, small reactions to each other, emoji and thought bubbles. (08)
- Ranked fights are live and in the open world. Nobody dies: a loser is knocked, stunned at 1 HP
  for a few seconds, then regenerates to full. (08)
- Stylized overhead health bars, League and StarCraft II style. (08)
- Working rule (synthesis): every golem is a player slot. AI golems use the same body, intent and
  physics as players, so going multiplayer swaps controllers, not systems.
- Explored in depth in [a living world](a-living-world.md).

## Ranked fights
- Ranked is 1v1, the main mode, with a ladder and leaderboard. (11)
- Ranked fights are quick: 15 to 30 seconds. (10)
- On the ladder after your first game: unranked, then straight to a plain Elo number. No brackets,
  no tiers like Silver. (15) Synthesis: Glicko-2 math shown as that one number, no question mark;
  see [a living world](a-living-world.md#the-number-noah-15).
- Decided by Noah (2026-12-05, decision card in project chat): in ranked, being pushed out of the
  ring costs a big chunk of HP, not an instant knock. See
  [damage and fight feel](damage-and-fight-feel.md#4-ring-out-position-is-health).
- The damage system is hard: try several concepts, iterate and refine them inside demos until
  the best feel wins. (10)
- Synthesis: five candidate models (IMPACT, CRACKS, TOPPLE, RING OUT, CLAY hybrid), a fight lab
  that switches them live on the same seed, and sudden death at 30 s. See
  [damage and fight feel](damage-and-fight-feel.md).

## Free to play, paid shell
- Free to play. Cosmetics are bought with Stripe: battle pass and more. Browser only for now. (13)
- Working rule (synthesis): if it changes the simulation, it is not for sale. Brains read the frame,
  never the shell, so cosmetics cannot help a golem win. (09, 13)
- Synthesis: no loot boxes, real-money prices, a pass with a real free track that never expires,
  creator codes and chat-earned items for streamers, Stripe Checkout with local prices, accounts 13+.
- Explored in depth in [free to play, paid shell](free-to-play-paid-shell.md).

## Training in the world
- "Train" means two things: adding to your golem's brain script, and standing on a train button
  in an in-game area so the golem enters a training mode in the world and improves its code by
  running the simulation in real time (reinforcement or machine learning). (16)
- Synthesis: a golem cannot rewrite its own code, but it can **turn your knobs**. Brains declare
  bounded tunable numbers; the pad runs CMA-ES with blue ghost copies sparring live; the result
  comes back as a diff you accept or reject. Drills and dummies (03) become the rewards and
  opponents. Small learned reflexes and an AI code coach come later.
- Presets should improve through play and training too. (17) Synthesis: preset brains ship
  with knobs, so the pad works without code and casual fights nudge them one undoable step at a time.
- A golem's memory persists and improves with every fight; its brain goes wherever it goes; a
  persistent, MMO-like experience. (18) Synthesis: one golem record (code, knobs, bounded memory,
  history), in IndexedDB now and server owned later, fingerprinted as a whole at the ring.
- Synthesis: for ranked, limit the search space (knob count, ranges, reflex size), not the clock.
- Golems are all gray; color shows behavior: red for fights, blue for training. (16)
- Synthesis: **gray is the clay, color is the soul.** Gray base for everyone, cosmetics are
  matte, only behavior glows (eyes, cracks, rim light, ground ring). Knocked golems go dark,
  then relight as they regen. Sold cosmetics (13) follow the same rule.
- Explored in depth in [training in the world](training-in-the-world.md).

## First milestone (Saturday 2026-12-12)
- Noah builds alone. First milestone: a single player demo where people train and style their
  golem and fight AI golem fighters. (19)
- Every golem shares one foundation, for balance. (19) This answers open question 9 for now:
  one standard frame.
- AI golems carry a subtle mark: a differently styled HP bar or nameplate. (19)
- Players prompt their own AI for brains; bring your own API key is a later idea. Basics first. (20)
- New players first: week one has no code and no AI for players. Training is picking abstract
  goals and options, and the golem learns on the player's computer; advanced behaviors and docs
  for power users come later. (25)
- Visuals and the new player experience (the world as the landing page) are super important:
  first impressions. (26) The milestone plan makes the first 60 seconds and visual polish must haves.
- Synthesis: scoped plan in [first milestone: the Saturday demo](first-milestone-saturday.md);
  everything cut is parked in [future expansions](future-expansions.md). Raw notes:
  [19](../raw/2026-12-05-19-first-milestone-saturday.md), [20](../raw/2026-12-05-20-bring-your-own-ai.md).

## Tech architecture
- Stack: HTML, CSS, vanilla JS and three.js on the frontend, no frameworks; Node.js, Express and
  WebSockets on the backend; Railway for deployment; our own multiplayer and networking. (12)
- Design against local cheats; ranked needs server side authority. (21)
- Strict moderation: no profanity in chat or names. (21)
- Not designing for mobile now: desktop browsers only. (21)
- Simulation and training run on the player's computer and save in localStorage; store nothing
  on a server. No free AI quota: bring your own key for advanced AI, on a good default. (24)
- Synthesis: golems, brains, training and replays stay local with export and import; keys are
  called from the browser, never proxied. **Decided (Noah):** ranked deferred; when it
  ships, store only id, name and rating, and check fights without keeping brains. See [tech architecture](tech-architecture.md#12-local-first-nothing-stored-on-a-server-24).
- Synthesis: one `shared/` sim in plain JS runs in a browser worker (solo, training) and in Node
  (world, ranked, verifier). Rapier's deterministic build; brains sandboxed in QuickJS WASM on both
  sides with deterministic budgets once brains travel; ranked fights run only on the server from a
  re-runnable fight record; `ws` with snapshots and interpolation; no build step; server side
  profanity filter. For Saturday, only the cheap parts: `shared/`, the worker, plain data, the
  determinism rules. See [tech architecture](tech-architecture.md).

## Look and camera
- High diagonal 3D overhead camera, "tabletop board game" view. Players call it isometric,
  though it is really an angled perspective camera. (02)
- Polished default, with freedom to change zoom and angle. (02)
- References: League of Legends, StarCraft II, Minecraft Dungeons cameras. (02)
- Blocky look, but an original visual style that avoids Mojang's IP. (02)

## Look and motion
- Concept art stage: Noah wants interactive visual sketches of the end goal, several
  directions side by side, to pick from and build a vision. (05)
- Learn from the styles of Minecraft Dungeons, StarCraft II and League of Legends. (05)
  Research: [visual-style-lessons.md](visual-style-lessons.md). Prompt for the sketch threads:
  [visual-demo-prompt.md](visual-demo-prompt.md).
- Motion is procedural: computed by algorithms, beautiful because it is math bringing
  characters to life; fights are emergent. (06)
- Stylized health bars above characters, League and StarCraft II style. (08)
- The world should feel alive and populated: AI golems with personality, small reactions,
  emoji and thought bubbles. (08)

## Sound and identity
- The logo, PFPs and banners come from the game's own assets on a clean background color: our
  own golem face as the PFP, the world environment as the banner. (22)
- Synthesis: the golem face is the one mark (gray clay head, two glowing eyes, no text), on one
  brand color that is neither red nor blue, exported from a "photo booth" page that renders the
  real models. Explored in [identity](identity.md).
- Synthesis: sound is computed like motion. Impacts come from physics impulse and material, golems
  speak in "clay mumble" blips seeded per golem, and all music is owned outright so streams stay
  DMCA safe. Explored in [sound](sound.md).

## Open questions
Things the notes leave open or that pull against each other. To work through with Noah.

1. **Combat trigger in the world.** If anyone can attack your golem while you walk around,
   is the world shared with other players, or is WASD roaming a solo or hub space? (02)
   **Answered (08):** shared with live players eventually, like Roblox or WoW. Start single
   player with AI golems that feel alive and react to each other. Ranked fights are live and
   open world; nobody dies, a loser is knocked (stunned at 1 HP, then regens to full).
   Consent, fair rings, knock timing and rating integrity are worked through in
   [a living world](a-living-world.md#part-4-live-ranked-fights-in-the-open-world).
2. ~~**"Fight a procedural."** Does this mean a procedurally generated arena, a procedural
   fight driven by the brain script, or a procedurally generated opponent? (02)~~
   **Answered by Noah (06):** none of these exactly. Procedural means emergent: the fight comes
   out of a system of many interconnected parts (brain, body, physics), and every movement is
   computed by an algorithm, not canned animation. Follow up questions live in
   [fights that emerge](fights-that-emerge.md).
3. **Where does the AI brain run?** Client-side JS, server-side sandbox, or both? This shapes
   cheating, fairness in ranked, and how replays and challenge links work. (01)
   Partial lead: deterministic physics would let brains run in the browser and be re-run on a
   server for ranked. See [fights that emerge](fights-that-emerge.md#replays-links-and-fairness).
   Note 09 raises the stakes: abilities are player code too, so they run wherever brains run.
   Further lead (08 synthesis): since players watch rather than control fights, a ranked fight
   can run fully on an authoritative server with brains locked at the start, with no client
   prediction needed. See [a living world](a-living-world.md#part-2-build-single-player-as-if-it-were-multiplayer).
   **Answered (12, 21 plus synthesis):** both, with one engine. Brains run in QuickJS compiled to
   WASM in the browser for play and training, and on the server for ranked, which is server
   authoritative (21): brains are uploaded and locked at the start, clients never report results.
   See [tech architecture](tech-architecture.md#5-ranked-and-local-cheats-21).
4. **Presets vs scripting.** How does a no-code player and a script author compete on the
   same Elo ladder? Note 03 says they meet in ranked; open brains could make presets
   forkable starter brains. Is one ladder fair enough? (01, 03)
   Note 09 helps: everyone gets the same default abilities and, if frames are standard, the
   same body. Presets differ from builders only in brain and ability code.
   Note 17 helps further: presets improve through play and training, so the gap is the plan, not
   whether the golem grows. See [training in the world](training-in-the-world.md#presets-learn-too-17).
5. **Chat training mechanics.** How does a whole chat agree on one prompt: voting, a
   queue, the streamer picks? (02)
   Proposal (14 research, not decided): the brain has a few named slots (Opener, When hurt...).
   Each 60 to 90 s training round opens one; chat suggests, the streamer picks from a short list
   (or toggles a chat vote), and the winner is credited by name in the golem's thought bubble.
   Chat text is compiled into actuator rules, never pasted on screen or run as code.
   See [streamers and chat](streamers-and-chat.md#q1-how-should-chat-co-prompt).
6. **First fight opponent.** Who does a brand new golem fight right after creation: a bot,
   a recorded real player golem, or a live player? (02)
   Partial lead (08 synthesis): an AI golem with a scrappy personality starts a casual scuffle,
   which fits "the first fight comes to you". AI fights never affect rating.
7. **"v1" and IronJam.** Note 03 mentions practice fights "from v1" and an IronJam event.
   Is there an earlier version or jam doc worth capturing as a raw note? (03)
8. **Training Ground scope.** It is the heart of the site and a big build. What is the
   smallest version that still feels like the heart? (03)
9. **Frame: standard or built?** Style is cosmetic and golems are built from parts (09). Is the
   physical frame the same for everyone, or built within a budget (weight classes, points)?
   Recommendation in [fights that emerge](fights-that-emerge.md#frame-and-shell-cosmetic-and-physical-at-once):
   one standard frame in v1.
10. **Live ability use.** Can players trigger their own abilities while roaming outside combat,
   or only their brain uses them? (02, 09)
11. **Which damage model?** IMPACT, CRACKS, TOPPLE, RING OUT or a CLAY hybrid; decided by
   playing them in the fight lab, not on paper. (10) Recommendation in
   [damage and fight feel](damage-and-fight-feel.md#recommendation): IMPACT plus falls first.
12. **Money and respect.** Do passes expire, are items priced in real money or coins, what cut do
   streamers get from creator codes, and are accounts 13+? (13) Recommendations in
   [free to play, paid shell](free-to-play-paid-shell.md#open-questions-for-noah).
13. **The moment chat loses it.** Which moment do we design around? (14)
   Proposal: "the dumb idea chat wrote wins the fight": a credited plan fires in a thought bubble,
   stacked on a prediction upset and a physics yeet.
   See [streamers and chat](streamers-and-chat.md#q2-what-moment-makes-chat-lose-it).
14. **Viewer golems on stream.** Can viewers enter their golems into the streamer's world or a
   bracket? (14) Proposal: yes. First a challenger queue using challenge links (1v1, unranked on
   stream, brains locked), then streamer brackets on the same machine, then a `!join` crowd once
   the world can carry dozens of golems.
   See [streamers and chat](streamers-and-chat.md#q3-can-viewers-enter-their-own-golems).
15. **What should training produce?** Better values for a plan you wrote (knobs), or brand new
   behavior (needs an AI code coach on a server)? And how long is a satisfying pad session? (16)
   See [training in the world](training-in-the-world.md#open-questions).
16. **Gray golems vs styling.** Golems are gray with state colors (16), but players style freely
   and buy cosmetics (04, 09, 13). Recommendation in
   [training in the world](training-in-the-world.md#recommendation-gray-is-the-clay-color-is-the-soul):
   gray base, matte cosmetics, only behavior glows. Also open: does red belong to the fighting
   state or to "enemy" on health bars?
17. **Tech choices left open.** (Ranked storage is decided: a tiny ladder later, nothing now.)
   Still open: sign in provider (Twitch login?),
   how long replays live (each old sim version must stay runnable), filter languages, and one
   world or shards. (12, 21, 24) See [tech architecture](tech-architecture.md#open-questions).
18. **Brand color and voice.** Which background color family for the face mark (violet, marigold,
   teal), and does the "clay vessel" voice fit? (22) See [identity](identity.md#open-questions-for-noah)
   and [sound](sound.md#open-questions-for-noah).
