# A living world

> **Claude's synthesis.** This is an interpretation and refinement of Noah's notes, not Noah's words.
> Main source: [08 shared world, knocks, health bars](../raw/2026-12-05-08-shared-world-knocks-health-bars.md).
> Also shaped by [09 parts, physics, player abilities](../raw/2026-12-05-09-parts-physics-player-abilities.md)
> (style is purely cosmetic; golems are parts and physics; abilities are programmed by players;
> a realistic simulation, not a fantasy MOBA).
> Connected notes: [01 the pitch](../raw/2026-12-05-01-the-pitch.md),
> [02 camera, combat, onboarding](../raw/2026-12-05-02-camera-combat-onboarding.md),
> [03 training ground, two front doors](../raw/2026-12-05-03-training-ground-two-doors.md),
> [04 the world is the landing page](../raw/2026-12-05-04-world-is-the-landing-page.md),
> [06 procedural means emergent](../raw/2026-12-05-06-procedural-means-emergent.md).
> Builds on [fights that emerge](fights-that-emerge.md) and [the world is the landing page](the-world-is-the-landing-page.md).
> Research sources are linked inline and listed at the end.

## The idea in one line

One shared world, full of golems that seem to have lives of their own. Today every other golem
is an AI; later some of them are people, and nothing about the world has to change when they
arrive. Fights happen right there in the open, nobody dies, and a losing golem just gets knocked
silly for a moment. (08)

## Four parts of note 08

| Noah said | What it means for design |
|---|---|
| Shared with live players, like Roblox or WoW | Build the game as if it were already online: one authoritative simulation, inputs in, state out. |
| Start single player with AI golems that feel alive | The AI golems are not decoration. They are stand-ins for players, so they use the exact same body and brain contract as a player's golem. |
| Ranked fights are live and open world; you get knocked, not killed | A fight is a moment in the world, not a trip to another screen. It needs clear consent, a fair space and a clean ending. |
| Stylized health bars, League and SC2 style | Bars must read instantly from the tabletop camera, stay out of the way, and look like they belong to a world of clay. |

## The refinement idea that ties it together

> **Every golem is a player slot.**

A player's golem, an AI golem in the yard and a training dummy are the same thing: a physical
body made of parts (09) driven by a brain that outputs intent and uses the same built in movement and
actuators (see the four layers and the minimal actuator API in [fights that emerge](fights-that-emerge.md)). The only difference is where the intent comes from:
a keyboard, an AI brain, or a player's JS brain during a fight.

This removes a whole class of impurities at once:

- No separate "NPC system" and "player system" to keep in sync.
- Going multiplayer means swapping some AI controllers for network controllers. The world does
  not notice.
- An empty server never feels empty: AI golems fill the slots real players have not taken yet.
- A player's own brain could one day run their golem while they are away, so a sleeping
  streamer's golem still wanders the yard. (A thought, not a proposal yet.)
- It respects Noah's pillar that the core is "just the golem interacting with the world": AI
  golems get no powers a player's golem could not have.

## Part 1: AI golems that feel alive

### What others teach us (research)

| Source | What they do | What we take (refined, not copied) |
|---|---|---|
| **The Sims** | Objects advertise what needs they satisfy (a fridge advertises hunger, a bed tiredness), inspired by SimAnt's pheromones. Will Wright: early autonomy was "too good", so each Sim picks randomly from its *top few* options instead of the best one, which produced the quirky behavior people love. ([PC Gamer](https://www.pcgamer.com/games/the-sims/will-wright-says-the-original-sims-ai-was-actually-too-good-almost-anything-the-player-did-was-worse-than-the-sims-running-on-autopilot)) | The world tells golems what it offers, so new things in the world create new behavior with no new AI code. And **imperfection is a feature:** pick from the top few, never the best. |
| **Utility AI and personality** (Miguel Nieves, Battle of the Bulge) | Each option is scored by small 0 to 1 functions that each measure one thing; personalities (Coward, Psycho, Comedian) are just different weights in a data file. "Focusing on archetypes over win conditions." ([Game Developer](https://www.gamedeveloper.com/programming/artificial-intelligence-utility-builds-character); background: [utility systems](https://en.wikipedia.org/wiki/Utility_system), Dave Mark's [IAUS](https://gameai.com/iaus.php)) | Personality = a handful of weights. One AI, many characters, tuned in data. |
| **Ambient AI** (David Graham, The Sims team, GDC 2012) | Looping background characters make a place feel dead. Ultima 7 gave NPCs schedules in 1992. Simple utility AI gave office workers their own agendas, and ambient AI "can be done simply and cheaply". ([Game Developer](https://gamedeveloper.com/programming/gdc-2012-i-sims-i-team-s-graham-says-ambient-ai-tells-better-stories)) | Cheap is allowed. A golem with a small agenda beats a golem with a big brain and nothing to do. |
| **Animal Crossing** | Eight personality types. Villagers talk to each other, play hide and seek, start group activities (singing, exercising) that neighbors join, and comment on objects and on gossip about the player. ([Animal Crossing wiki](https://animalcrossing.fandom.com/wiki/Villager)) | Small social moments *between AI characters*, not just toward the player, are what make a place feel inhabited. Group activities are contagious. |
| **Red Dead Redemption 2** | Townsfolk have routines (farmers carrying sacks, hunters tracking prey), comment on the weather, and remember what you did, scolding you on later visits. ([PC Gamer](https://pcgamer.com/red-dead-redemption-2-npcs-lead-interesting-lives)) | A tiny memory makes a character feel persistent. Remember who knocked you. |
| **Rain World** | Creatures "exist there for themselves", with no patrol routes, competing for food and territory, and keep living off screen. Designers steer them through the environment ("room attractiveness"), not scripts. ([Game Developer](https://gamedeveloper.com/design/crafting-the-complex-chaotic-ecosystem-of-i-rain-world-i-)) | Golems are not there for the player. Shape behavior by placing attractive things in the world. Accept some chaos. |

### The golem life loop (proposal)

Every AI golem runs one small utility loop a few times a second, above the motor and body layers:

1. **Feel.** A few drives rise over time: *social* (wants company), *curious* (wants something
   new), *restless* (wants to move), *show off* (wants an audience), *scrappy* (wants a scuffle),
   *tired* (wants to sit).
2. **Look.** Nearby things advertise what they offer, Sims style: a bench offers rest, a style
   station offers novelty, a crowd offers social, a fight ring offers spectacle, another golem
   offers social or scrap depending on how the two feel about each other.
3. **Score.** Each option gets `drive x offer x personality weight x distance`.
4. **Pick from the top three,** weighted, never always the best (Wright's lesson). This is where
   the goofy comes from.
5. **Act like a player would:** walk there, face that, then use the same default abilities every
   new golem ships with (wave, sit, shove), built from the same actuators (09). Bubbles go
   through the brain's `say`. Physics answers the same way it would for a player.

### Personality is six numbers

Each AI golem gets weights for the six drives plus one *nerve* value (how it reacts to danger and
big hits). That is enough for very different characters from one AI:

- High curious, low social: wanders off to inspect portals and new golems.
- High show off, high scrappy: struts near crowds, picks friendly scuffles.
- High social, low nerve: follows groups around, flinches and hides at a big hit.
- High tired, high social: sits on the bench and watches the fights, cheering.

Named personalities in the game's own voice (rather than Animal Crossing's eight) are an open
question below.

### Reactions: the shared emote vocabulary

Note 08 asks for "small interactions/reactions to each other, like the chat emojis/thought
bubbles". The refinement: **AI golems and players use one emote set.** Bubbles are a world
element above the golem, never a UI panel (04).

Event driven reactions, so the world answers what happens in it:

| Event nearby | Typical reactions (personality picks which) |
|---|---|
| A big hit or a knock | Crowd turns to look; cheer, wince, laugh, "OOF" |
| A fight starts | Some golems walk over and form a loose ring of spectators; the timid back away |
| A golem changes its look | A neighbor notices: heart, "ooh", or a copycat change |
| Two golems pass | Wave, nod, ignore, or a rival glare, depending on their relationship |
| A golem falls over by itself | Laughter bubble from whoever saw it |
| Someone stands on a portal | Curious golems drift over to look |

Two rules keep this from becoming noise:

- **Only golems that could see it react,** and only one bubble per golem at a time.
- **Contagion with a cap:** one cheer makes neighbors more likely to cheer (Animal Crossing's
  group activities), but a crowd never all reacts on the same frame.

The spectator ring matters most. Fights that automatically draw a little crowd make every fight
feel like an event and give clips an audience, even when the only real person in the world is
you.

### A tiny memory

Each golem keeps a short relationship list: up to about eight other golems, each with one number
(friend to rival) and the last thing that happened ("knocked me", "cheered for me"). That gives
RDR2 style persistence for almost no cost: a golem that got knocked by yours glares and shows a
grudge bubble next time, and a golem you cheered for waves.

### Cheap enough for a weak laptop

Following the budget in [the world is the landing page](the-world-is-the-landing-page.md):

- **Level of detail for thinking.** Golems near the camera think a few times a second; far ones
  once a second; off screen golems only move along a rough schedule (Rain World's "still alive"
  without the cost).
- **Physics only where it is needed.** As [fights that emerge](fights-that-emerge.md) already
  flags, the hub may use cheaper chain style bodies and switch a golem to full physics when it is
  near the camera or in a fight.

## Part 2: build single player as if it were multiplayer

The goal is that going online later is a plumbing change, not a rewrite.

### What others teach us (research)

| Source | What they say | What we take |
|---|---|---|
| **Gabriel Gambetta, Fast-Paced Multiplayer** | "Don't trust the player." The server owns the game state; clients are dumb and only send *inputs* ("move right"), never *state* ("I'm at 10,10"). Latency is the cost, solved with client prediction and server reconciliation. ([part 1](https://gabrielgambetta.com/client-server-game-architecture.html), [part 2](https://gabrielgambetta.com/client-side-prediction-server-reconciliation.html), [part 3](https://gabrielgambetta.com/entity-interpolation.html)) | Our brains already output intent. Intent *is* input. |
| **Glenn Fiedler, Gaffer on Games** | Run the simulation on a fixed timestep and interpolate rendering. With deterministic lockstep you send only inputs, but floating point differences across machines are the hard part. ([fix your timestep](https://gafferongames.com/post/fix_your_timestep/), [deterministic lockstep](https://gafferongames.com/post/deterministic_lockstep/)) | Fixed tick sim, smooth render, inputs as the only thing that crosses the boundary. |
| **Overwatch (Tim Ford, GDC 2017)** | An entity component system kept netcode in only 3 of about 46 client systems. Fixed 16 ms command frames; on a misprediction the client snaps to the server snapshot and replays its inputs. ([GDC Vault](https://gdcvault.com/play/1024001), [summary](https://edgegap.com/blog/game-backend-deep-dive-overwatch-2016-netcode-architecture-rollback)) | Keep game state as plain data, and keep the parts that care about networking few and small. |

### Five rules for the code (proposal)

1. **The sim is a server, even today.** The simulation runs in a Web Worker and the page only
   draws. They talk through messages: intents go in, snapshots come out. Later the worker becomes
   a real server and the message channel becomes a WebSocket. The page code barely changes.
2. **Everything is a controller.** Keyboard, AI golem, network player and fight brain all produce
   the same intent messages. Your own golem is just controller zero.
3. **Fixed ticks.** The sim steps at a fixed rate (for example 30 per second); rendering
   interpolates between steps. No logic depends on frame rate.
4. **State is plain data.** Golems, drives, relationships, health and knock timers are plain
   serializable records keyed by id, not objects pointing at each other. Saving, snapshots,
   replays and network sync all fall out of this.
5. **No hidden randomness.** One seeded random generator owned by the sim, no `Math.random` or
   clock reads inside it. Same as the determinism rules in [fights that emerge](fights-that-emerge.md).

### The lucky break: you watch your fights

Note 02 says that in combat you lose control and watch. That makes multiplayer much easier than
in a normal action game:

- **Fights need no client prediction.** Nobody is pressing buttons mid fight, so a fight can run
  entirely on the server (brains locked at the start) and every viewer just watches the result a
  fraction of a second later. Nobody feels the delay.
- **Only walking needs prediction,** and walking is the simplest case in Gambetta's articles.
- **The world and the fight can use two different models:** the open world syncs state with
  interpolation (many golems, low precision is fine); a ranked fight is a deterministic replayable
  simulation (seed + arena + two brains), which also gives ranked its proof (see below).

## Part 3: the knock

Noah's rule: in the open world you do not die. You are knocked: stunned for a few seconds at 1 HP,
then you regenerate back to full. (08)

### The knock as a physical event

Note 09 says this is a realistic simulation, so the knock should be the body, not a
status icon. Proposal:

1. **Hit to 1 HP.** The hit that would take the last point instead leaves 1 HP. The game forces
   muscle tone to limp (the `tone` actuator, overriding the brain) and the golem ragdolls, which is already the funniest frame in the
   game.
2. **Knocked (about 3 s).** The golem lies there, wobbling, dizzy effect above it (stars or
   orbiting clay crumbs). It cannot be damaged and cannot act. Other golems react (Part 1).
3. **Pull together (about 2 s).** Muscle strength returns gradually and the built in get up
   reflex takes over, so the golem visibly scrambles up, the same "getting up is part of the show" idea from [fights that emerge](fights-that-emerge.md).
   HP refills during this time.
4. **Set (about 3 s).** Back on its feet at full HP, with a short window where it cannot be
   challenged or hit by a new attacker. Clay that has just been reshaped needs a moment to set.

All timings are guesses to tune in play.

### Impurities removed from the knock

| Problem | Fix |
|---|---|
| Chain knocking: knock someone the moment they stand up | The "set" window, plus the fight is over once someone is knocked |
| Kicking a golem while it is down | Knocked golems take no damage and cannot be grabbed into a new fight |
| Dying would send you to a respawn screen, out of the world | Nobody leaves the world; you get up where you fell (04) |
| A knock feels like losing everything | It costs only a few seconds; in ranked the loss is Elo, not time |
| "1 HP" is an abstraction in a realistic sim | It is the last sliver of the bar, shown as a barely held together golem; the body tells the story, the bar confirms it |

## Part 4: live ranked fights in the open world

This is the hardest part of note 08, because "open world" and "fair ranked" pull against each
other. The open world wants anything to happen anywhere; ranked wants identical conditions, no
interference and no way to farm rating.

### What others teach us (research)

| Source | What they do | What we take |
|---|---|---|
| **WoW War Mode** | World PvP is a personal opt-in toggle set in a capital city, with sanctuary zones and bonus rewards for opting in, so PvP and PvE players share realms. ([Blizzard](https://worldofwarcraft.blizzard.com/en-us/news/21901729/)) | Consent is per player, not per server. |
| **Old School RuneScape skulls** | Attacking someone unprovoked in the Wilderness marks you with a skull for 30 minutes, a visible sign that you are a fair target and risk more. ([OSRS wiki](https://oldschool.runescape.wiki/w/Skull_(status))) | Aggression should be visible on the aggressor. |
| **Glicko-2** | Each rating carries a rating deviation (how sure we are), which grows with inactivity, plus a volatility value. ([Wikipedia](https://en.wikipedia.org/wiki/Glicko_rating_system)) | Better than plain Elo for a casual population that plays in bursts. |
| **Anti win trading** (Riot, VALORANT, an open source RTS design doc) | Win trading is bannable; rating gains from repeat opponents shrink with each rematch; leaderboards require several distinct opponents. ([Riot](https://support.riotgames.com/en-us/wild-rift/account/bannable-offenses-win-trading), [VALORANT](https://playvalorant.com/en-us/news/announcements/playing-fair-anti-boosting-and-other-smurfing-countermeasures), [Iron Curtain design doc](https://iron-curtain-engine.github.io/iron-curtain-design-docs/security/vulns-ranked.html)) | Two friends challenging each other 50 times should not climb the ladder. |

### How a ranked fight starts (proposal)

1. **Bonk to challenge.** Walk up to a golem and bonk it (one gentle shove). That sends a
   challenge: a ring of light appears on the ground between you. Note 02's "someone attacks your
   golem and combat starts" survives, but as an invitation.
2. **Bonk back to accept.** The other player accepts by bonking back or stepping into the ring,
   and declines by walking away. Silence is a no. Both must be signed in (ranked sign in rule, 02).
3. **The ring sets.** The ground inside becomes a standard, flat fight pad of fixed size. Outside
   golems are gently pushed out and become spectators. Terrain, other players and the weather
   can no longer touch the fight, so the conditions match any other ranked fight.
4. **Brains lock.** Both brains are fingerprinted at the start. The fight runs on the
   authoritative sim and is recorded as seed + pad + two brains, so it can be replayed exactly and
   re-checked if reported.
5. **First knock ends it.** The knocked golem loses. Both golems end up back in the open world in
   the same spot, the crowd reacts, and the share prompt appears (04).

Proposed variant to test: **Rings as places.** Instead of a ring appearing anywhere, the world has
fixed fight circles (stone rings, kiln pads) where challenges happen. More readable, gives the
world landmarks and natural crowds, and keeps fights off portals and spawn points. Possibly both:
casual scuffles anywhere, ranked only at rings.

### Casual scuffles

Not every bonk needs to be ranked. Casual scuffles (no rating) can use the same knock rules, and
are where AI golems come in: a scrappy AI golem might challenge you, and that is the "first fight
comes to you" moment from [the world is the landing page](the-world-is-the-landing-page.md). A
personal "rowdy" toggle (War Mode style) decides whether strangers can start a scuffle with you
without asking.

### Keeping the ladder honest

- **One number, from the first game (Noah, [15](../raw/2026-12-05-15-first-game-elo-number.md)).**
  Unranked until your first ranked fight, then you are on the ladder with a plain number. No
  tiers, no brackets, no Silver. See "The number" below.
- **Glicko-2 under the hood, shown as that one number,** so a new or returning player's number
  moves fast until we are sure, then settles. Players never see the deviation.
- **No rating from AI golems.** Fights against AI are always casual. Ranked means people.
- **Rating window.** A challenge counts as ranked only if the two ratings are within a band;
  outside it, it is a casual scuffle. This stops high rated players farming beginners in the yard,
  and stops cherry picking.
- **Diminishing rematches.** Each rematch against the same opponent in a rolling window counts
  less. You are on the ladder after one game, but farming one opponent barely moves your number.
- **A queue as well as challenges.** Open world challenges are the fun, social path; a "find me a
  fight" portal (Arena) is the fair matchmaking path. Both feed one ladder.
- **Replays as proof.** Because fights are deterministic, any reported result can be re-run on the
  server.
- **Griefing tools:** block (blocked players cannot challenge you or bonk you), a short cooldown
  after declining, and the "set" window after a knock.

### The number (Noah, 15)

Noah: after your first game you go from unranked to your first Elo number; no brackets, no
Silver, just a number. ([15](../raw/2026-12-05-15-first-game-elo-number.md))

*Claude's recommendation:* keep Glicko-2's math and show only its rating, as a whole number.

- **Why not plain Elo.** Plain Elo moves everyone by the same step size, so a new player needs
  many fights to reach their real level, and a returning player's old number is trusted as if it
  were fresh. Glicko-2 tracks how sure it is about each player (the rating deviation) and moves
  unsure players faster. ([Wikipedia](https://en.wikipedia.org/wiki/Glicko_rating_system))
- **Why it still looks like Elo.** Players and streamers only see one number, which goes up when
  you win and down when you lose, starting from the same value for everyone. People will call
  it Elo, and that is fine.
- **Where we differ from others.** Lichess also uses Glicko-2 with everyone starting at 1500, but
  marks a rating with a question mark while its deviation is above 110, and only lists players on
  leaderboards after 30 rated games and a deviation below 75
  ([Lichess FAQ](https://lichess.org/faq)). Noah's rule is simpler: **no question mark, and on the
  ladder after one game.** The deviation still works silently: your first few numbers jump a lot,
  then settle.
- **Starting point.** Everyone starts at 1500 (the Glicko default). After the first ranked fight
  the number is shown, for example 1662 after a win. The first fight against a strong opponent
  moves it most.
- **No tiers anywhere.** No names, colors or badges for rating bands. Rank position (#4,512) and
  the number itself are the only status. Season resets, if any, are an open question.

## Part 5: stylized health bars

### What others teach us (research)

| Source | What they do | What we take |
|---|---|---|
| **League of Legends** | Champion bars have a small tick every 100 HP and a divider every 1,000, so you read health in chunks, not percent. Recently lost health stays as a grey section before fading. Riot's bar update aimed at "huge clarity gains when spectating and watching streams", and pinned a boss bar in place "rather than bouncing all over". ([League wiki](https://wiki.leagueoflegends.com/en-us/Health), [Comicbook](https://comicbook.com/gaming/news/league-of-legends-health-bar-update-199335)) | Segments for chunk reading. A damage trail. Bars that never jitter. Streams are an explicit goal, as for us. |
| **StarCraft II** | A "Show Unit Status Bars" setting: bars on Alt by default, or for selected units, or always; a color blind mode swaps player colors. ([Gaming Q&A](https://gamingqna.blogspot.com/2011/12/how-do-i-have-health-bars-displayed-at.html), [GameSpot](https://gamespot.com/articles/starcraft-ii-hots-patch-adds-color-blind-mode-and-new-esports-features/1100-6412187/)) | Clutter control by state. Never rely on color alone. |
| **Health bar UI practice** | The main fill drops instantly while a lighter "ghost" layer shrinks over about 0.5 to 1 s, so each hit's size is visible. Color is never the only signal; add pulsing or shape at low health. For many bars in 3D, draw them as sprites, not DOM. ([Abratabia](https://www.abratabia.com/game-ui-design/health-bars-indicators.php)) | Damage trail, redundant low health signal, GPU drawn bars. |

### The clay bar (proposal)

A bar built from the same material as the golems:

- **Segments are clay blocks.** The bar is a row of small blocks (for example 10). Readable as
  chunks, like League's ticks, and on theme.
- **The damage trail is crumbling.** On a hit, the lost blocks crack and crumble off the bar,
  falling a little way before fading. That is League's grey section and the ghost layer, told in
  clay, and it gives each hit a satisfying, clippable chunk.
- **Team color on the frame, not the fill.** Your golem, friends, rivals and AI golems differ by
  frame color and nameplate; the fill stays one readable color. A color blind palette is an option
  from day one, and the frame shape differs too, so color is never the only signal.
- **The knocked state.** One cracked sliver remains, the bar wobbles, and a dizzy mark sits beside
  it. During "pull together" the blocks re-form one by one, like clay being pressed back into shape.
- **Stack above the head:** bubble on top, then name, then bar. Constant screen size at every zoom
  level, fixed offset from the head, never bouncing with the ragdoll (Riot's Baron lesson).
- **Show only when it matters** (SC2's lesson, needed in a crowded yard): bars appear when a golem
  is damaged, in a fight, knocked, or hovered, and fade out a few seconds after full health.
  Nameplates can stay. A setting can force all bars on.
- **Small and below the golems in importance,** as the sketch prompt already says. The golem is
  the star; the bar confirms what the body already shows.
- **Drawn on the GPU** as instanced sprites, so a yard of 50 golems costs almost nothing.

## Refinement pass: impurities removed

Applying Noah's definition (many small changes, removing impurities until pure, 04):

| Impurity | Replaced by |
|---|---|
| Separate NPC and player systems | Every golem is a player slot |
| AI golems with special powers or scripted animations | Same body, same actuators, same physics as players (09) |
| Perfectly sensible AI | Pick from the top three; goofy by design |
| Looping idle crowds | Drives, advertised objects, event reactions, a tiny memory |
| A UI panel for emotes | Bubbles in the world, shared by players and AI |
| Death and respawn screens | The knock: you get up where you fell |
| Fights as a separate screen | Rings in the world with a live crowd |
| Attacks without consent on a ranked ladder | Bonk to challenge, bonk back to accept |
| Rating farmable by friends or smurfs | Glicko-2, rating window, diminishing rematches, replays |
| Generic floating bars | Clay block bars that crumble and re-form |
| Bars over every head all the time | Bars that appear when health matters |
| A single player codebase that would need a rewrite | Sim in a worker, intents in, snapshots out |

## Tensions and risks

1. **Should AI golems pass as people?** Making the world feel full of players is the goal, but
   once real players exist, letting someone believe an AI golem is a person can feel like a
   trick, especially if they "beat a player". Ranked never uses AI, which protects the important
   case. For the open world, a subtle nameplate mark is the honest default; see open questions.
2. **Open world vs fair ranked.** The ring that sets into a standard pad is the compromise, but it
   does take a little of the "anything can happen" out of open world fights. Casual scuffles keep
   the wild side.
3. **Crowd cost.** Many golems with physics and AI on a weak laptop (04) is the real risk. LOD for
   thinking and cheaper bodies far away are required, not optional.
4. **Regen vs realism.** Regenerating to full is a game rule, not physics. It is cheap to justify
   in clay ("the clay re-forms"), but it is the one place the simulation bends on purpose.
5. **Knock length on stream.** Three to eight seconds of downtime is great comedy for a viewer but
   could feel long to a player. Tune with real sessions.

## Open questions

1. Should AI golems be marked as AI once real players exist (subtle nameplate mark), or blend in?
2. Do ranked fights happen anywhere (ring appears where you bonk) or only at fixed rings in the
   world? Or both: casual anywhere, ranked at rings?
3. Is "bonk to challenge, bonk back to accept" the right consent gesture, or should accepting be
   a clearer action for new players?
4. Should the "rowdy" toggle exist for casual scuffles, or are casual scuffles always opt in per
   fight?
5. What are the personalities called in Goofy Golems' own voice? (Clay flavored ideas: Crumbly,
   Lumpy, Glazed, Kilnborn, Pebble. Noah likes original naming.)
6. Can AI golems use player shared brains (open brains, 03) as their personalities, so community
   brains literally populate the world?
7. How many golems should the first yard hold? It sets the performance budget.
8. Is a ranked loss in the open world public (the crowd sees it, the knock is visible), or can a
   player choose to fight ranked privately at the Arena portal?

## Recommendation

Adopt **"every golem is a player slot"** and the **sim in a worker** rule now, before any more
code exists, because both are nearly free today and very expensive later. Then build in this
order:

1. **A yard of six AI golems** with the six drive utility loop, top three picking, and the shared
   emote set. Success test: watching the yard for one minute with no input makes you smile at
   least once.
2. **The knock** on top of the existing fight toy from [fights that emerge](fights-that-emerge.md):
   limp, dizzy, pull together, set. Plus the clay bar with crumble and re-form.
3. **Spectator crowds:** AI golems walk over to watch fights and react to knocks. This is where
   the world first feels alive.
4. **Rings and bonk to challenge,** first casual against AI golems only. Ranked rules (sign in,
   Glicko-2, rating window) come with multiplayer.

Then refine in passes: watch the yard, name one thing that felt fake or noisy, remove it.

## Sources

- PC Gamer: [Will Wright on Sims AI being too good](https://www.pcgamer.com/games/the-sims/will-wright-says-the-original-sims-ai-was-actually-too-good-almost-anything-the-player-did-was-worse-than-the-sims-running-on-autopilot)
- Game Developer: [Utility builds character (Miguel Nieves)](https://www.gamedeveloper.com/programming/artificial-intelligence-utility-builds-character); Wikipedia: [Utility system](https://en.wikipedia.org/wiki/Utility_system); gameai.com: [Infinite Axis Utility System](https://gameai.com/iaus.php)
- Game Developer: [GDC 2012, Sims team's Graham says ambient AI tells better stories](https://gamedeveloper.com/programming/gdc-2012-i-sims-i-team-s-graham-says-ambient-ai-tells-better-stories)
- Animal Crossing wiki: [Villager](https://animalcrossing.fandom.com/wiki/Villager)
- PC Gamer: [Red Dead Redemption 2 NPCs lead interesting lives](https://pcgamer.com/red-dead-redemption-2-npcs-lead-interesting-lives)
- Game Developer: [Crafting the complex, chaotic ecosystem of Rain World](https://gamedeveloper.com/design/crafting-the-complex-chaotic-ecosystem-of-i-rain-world-i-)
- Gabriel Gambetta: [Client-server architecture](https://gabrielgambetta.com/client-server-game-architecture.html), [Client-side prediction and server reconciliation](https://gabrielgambetta.com/client-side-prediction-server-reconciliation.html), [Entity interpolation](https://gabrielgambetta.com/entity-interpolation.html)
- Gaffer on Games: [Fix your timestep](https://gafferongames.com/post/fix_your_timestep/), [Deterministic lockstep](https://gafferongames.com/post/deterministic_lockstep/)
- GDC Vault: [Overwatch gameplay architecture and netcode](https://gdcvault.com/play/1024001); Edgegap: [Overwatch netcode deep dive](https://edgegap.com/blog/game-backend-deep-dive-overwatch-2016-netcode-architecture-rollback)
- Blizzard: [Battle for Azeroth preview, War Mode](https://worldofwarcraft.blizzard.com/en-us/news/21901729/)
- Old School RuneScape wiki: [Skull (status)](https://oldschool.runescape.wiki/w/Skull_(status))
- Wikipedia: [Glicko rating system](https://en.wikipedia.org/wiki/Glicko_rating_system)
- Riot: [Win trading](https://support.riotgames.com/en-us/wild-rift/account/bannable-offenses-win-trading); VALORANT: [Anti-boosting and smurfing countermeasures](https://playvalorant.com/en-us/news/announcements/playing-fair-anti-boosting-and-other-smurfing-countermeasures); Iron Curtain: [Ranked vulnerabilities design doc](https://iron-curtain-engine.github.io/iron-curtain-design-docs/security/vulns-ranked.html)
- League of Legends wiki: [Health](https://wiki.leagueoflegends.com/en-us/Health); Comicbook: [League health bar update](https://comicbook.com/gaming/news/league-of-legends-health-bar-update-199335)
- GameSpot: [StarCraft II color blind mode](https://gamespot.com/articles/starcraft-ii-hots-patch-adds-color-blind-mode-and-new-esports-features/1100-6412187/); Gaming Q&A: [SC2 health bar display setting](https://gamingqna.blogspot.com/2011/12/how-do-i-have-health-bars-displayed-at.html)
- Abratabia: [Health bars and indicators](https://www.abratabia.com/game-ui-design/health-bars-indicators.php)
