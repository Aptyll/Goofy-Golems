# The world is the landing page

> **Claude's synthesis.** This is an interpretation and refinement of Noah's notes, not Noah's words.
> Main source: [04 the world is the landing page](../raw/2026-12-05-04-world-is-the-landing-page.md).
> Connected notes: [01 the pitch](../raw/2026-12-05-01-the-pitch.md),
> [02 camera, combat, onboarding](../raw/2026-12-05-02-camera-combat-onboarding.md),
> [03 training ground, two front doors](../raw/2026-12-05-03-training-ground-two-doors.md).
> Research sources are linked inline and listed at the end.

## The idea in one line

There is no website around the game. The link opens straight into the world, your golem is
already standing in it, and everything you would normally find on a page (styling, fighting,
training, events) is a place you walk to. (04)

## What "refined" means here

Noah's definition: refined means making a lot of small changes until it becomes pure, by removing
the unwanted impurities. Inspired by WoW and Roblox, never copied. (04)

To make that usable while designing, this doc treats refinement as a repeatable pass:

1. **Name the purpose.** For this idea it is Noah's last line: *players always in a world, moving
   around, seeing the beauty of the game.* (04)
2. **List every element** the player meets in their first minutes.
3. **Ask of each one:** does it keep the player in the world, moving, and seeing something
   beautiful? If not, it is an impurity.
4. **Remove it, or turn it into the world.** A menu becomes a place, a button becomes something
   you stand on, a text label becomes a sign in the scene.
5. **Repeat with smaller and smaller things.** Big passes remove pages; late passes remove a
   word, a half second of loading, a click.

This lines up with two well known design ideas: Antoine de Saint-Exupery's line that perfection is
reached "not when there is nothing more to add, but when there is nothing left to take away"
([UX Magazine](https://uxmag.com/articles/when-theres-nothing-left-to-take-away)), and Dieter Rams'
"less, but better" ([Wikipedia](https://en.wikipedia.org/wiki/Dieter_Rams)). The difference in
Noah's version is the emphasis on *many small changes*: purity is reached by iteration, not by one
bold cut. A separate thread is turning this into a `/refine` skill.

## What others teach us (research)

| Source | What they do | What we take (refined, not copied) |
|---|---|---|
| **Roblox** | You join an experience and spawn in the world as your avatar. Roblox's own guidance: players "decide their interest in a game within minutes"; teach with in-world signs, highlights and glowing trails, contextual tips triggered by play, and timed hints only for players who are stuck; end onboarding on a designed "moment of joy". ([onboarding](https://create.roblox.com/docs/production/game-design/onboarding), [techniques](https://create.roblox.com/docs/production/game-design/onboarding-techniques)) | Spawn first, explain later. Teach through the world (trails, signs), never through a tutorial page. The first fight is our moment of joy. |
| **World of Warcraft** | Appearance (transmog) is split from power: you keep the look you like while gear stats change. The newest system saves looks per gear slot, lets you store many outfits, swap them for free, and even auto switch outfits by situation (town, dungeon, home). Customization still happens mostly in panels at vendors. ([Blizzard](https://news.blizzard.com/en-us/article/24223776/get-a-glow-up-with-transmog-updates-in-midnight), [barbershop](https://warcraft.wiki.gg/wiki/Barber_shop)) | Keep the big idea: **look never affects power.** Remove the impurity: no vendor panel. You restyle by walking up to things in the world and seeing the change on your golem instantly. |
| **Hub worlds** (Super Mario 64, Banjo-Kazooie, Spyro) | Mario 64's castle links worlds through paintings you jump into. Good hubs are "worth inhabiting, not merely worth visiting", low pressure, reveal secrets over time, and change as you progress. ([hub world essay](https://www.bosnan.net/essays/hub-world-design)) | Our hub is a real place with secrets, not a lobby. Portals are our paintings. The hub should visibly change over time (events, hall of fame, Golem of the Week statue). |
| **Fortnite Creative hub** | Players walked into rifts to travel to featured islands, a whole menu of games expressed as a space. ([Fortnite wiki](https://fortnite.fandom.com/wiki/Fortnite:_Creative), [rift docs](https://dev.epicgames.com/documentation/fortnite/rift)) | Proof that "portals instead of pages" works at huge scale for browsing content. |
| **Bruno Simon's portfolio** | A website with "no interface": you drive a toy car through a world, and each section (projects, contact) is an area you drive to. The camera tilts down to make content readable on arrival. About 2.8 MB total, baked shadows, matcap lighting, simple physics shapes. Mobile needed on-screen controls, the one place "no interface" broke. Audio needs a click, so the start button doubles as a loader. ([case study](https://medium.com/@bruno_simon/bruno-simon-portfolio-case-study-960402cc259b)) | The closest real proof of Noah's idea on the web, and it went viral. Copy the lessons, not the look: tiny download, baked light, camera that reframes per area, honest mobile controls. |
| **Web game load data** (Poki, CrazyGames, Slow Roads) | Poki's *Cannon Clash* got to a 2.4 MB, 76 request download and 81% "conversion to play" (above 80% is "exceptional"); they also **cut the intro animation** because playtesters wanted to start right away. CrazyGames measures load time to the first moment of *real gameplay*, not a loading screen, and notes attention wanders around 10 s. Slow Roads (procedural 3D in the browser) loads for over 60% of users in under 3 s, but only 52% of players reach 55+ FPS. ([Poki](https://poki.com/blog/how-we-made-cannon-clash-load-fast-and-boosted-conversion), [CrazyGames](https://docs.crazygames.com/resources/getting-to-the-first-frame/), [web.dev](https://web.dev/case-studies/slow-roads)) | Every second between the link and the world is the biggest impurity of all. Budget for it from day one, and design for weak laptops, not dev machines. |

## Impurities we remove

A traditional game site has these. Each one is replaced by the world. (04, 02)

| Traditional element | Why it is an impurity | What replaces it |
|---|---|---|
| Hero banner, trailer, "Play now" button | You see the game instead of playing it | The game *is* the first thing you see |
| Sign-up wall | Blocks the first fight (02 already says no sign-up to play) | Sign-in only when you step on the Ranked portal (02) |
| Character creation screen | A separate page before the world | Your golem drops into the world already made, from a random goofy preset; you restyle it in place |
| Navigation bar / menu pages | Pages break the feeling of a world | Portals you stand on (04) |
| Intro cinematic | Poki cut theirs for the same reason | The golem's landing *is* the intro: it falls from the sky and bounces (goofy physics, 02) |
| Loading screen | Time outside the world | A tiny first area that loads in seconds; other areas stream in while you walk |
| Tutorial text | Reading, not doing | Drills, glowing trails, signs in the world, thought bubbles (03) |
| Shop / wardrobe panel | Customization outside the world | Style stations you walk up to in the world (see below) |

## The first 60 seconds (proposal)

This connects note 04 (walk around in the world) with note 02 (instantly name and style, then
thrown into a fight you watch) and note 02's combat rule (when someone attacks your golem, combat
starts and you lose control).

1. **0 s, click a link.** A sky and a glowing patch of ground are visible almost at once.
2. **~2 s, your golem lands.** It falls from the sky, bounces, and gets up. It has a random silly
   preset look and a random silly name on a floating nameplate. You can move with WASD (or tap
   to move on mobile) right away.
3. **First tap or click.** Tapping the nameplate lets you rename it. That first tap also unlocks
   audio (browsers require a click), so we get it for free instead of a "start" button.
4. **~10 to 40 s, play in the yard.** A trail leads past a couple of style stations; each one
   changes your golem as you touch it. Nothing is required.
5. **The first fight comes to you.** Instead of a "Fight" button, a wild golem wanders up and
   bonks yours. Combat starts, the camera pulls into its tabletop angle, and you watch your golem
   fight (02). If you are idle, it happens anyway after a short time, so nobody misses the moment
   of joy.
6. **After the fight.** Your golem stands up in the same yard. Now the portals glow: Arena (ranked),
   Training Ground (builders, 03), Challenge a friend (02). A share prompt appears as a sign in the
   world: "Send this fight to a friend."

The player has played, customized, fought and been offered a share before they could have
finished reading a normal landing page.

## Customizing in the world (not copying transmog)

Proposals, to refine with Noah:

- **One rule from WoW, kept:** looks never change power. Cosmetics are for clips and identity;
  power comes from training and the brain (01). This also keeps Elo fair between preset players and
  builders (03).
- **Stations, not panels.** Walk into a paint puddle to recolor, bump a rack of hats to cycle hats,
  stand on a pedestal to try a whole look. The change happens on your golem in real time, in the
  world, where other players can see it.
- **Looks you can save and swap**, like WoW's saved outfits, but free and instant. A streamer can
  keep a "chat's choice" look.
- **Parts are blocky pieces** that snap onto the golem, which fits the original blocky style (02)
  and is cheap to render.
- **Escape hatch:** a small radial "quick wardrobe" for players who already know what they want.
  Purity is a goal, not a punishment; a returning player should not have to walk across the map to
  change a hat.

## Portals instead of pages

Noah's idea: pads people stand on that teleport them. "No pages, just game all the time." (04)

Refinements:

- **Stand, fill, go.** Standing on a portal fills a ring over about a second, then teleports. This
  stops accidental trips while walking past, and it reads clearly on stream.
- **Windows, not labels.** Each portal shows a live peek of the other side (a ranked fight in
  progress, someone's golem in the Training Ground) instead of a text label. This is the "good
  visuals" part of portals and makes the hub feel alive.
- **Every place still has a URL.** No pages, but links still matter for virality. Walking through a
  portal updates the address bar (for example `/arena`, `/training`). A challenge link (02) spawns
  you right in front of your friend's golem, ready to fight. A streamer can link chat straight to
  the Training Ground.
- **Starting set:** Arena (ranked, Elo), Training Ground (03), Challenge (friend links), Events
  (IronJam and later events, 03), Hall of Fame. Settings stay a small corner icon (see below).

## The UI that survives (honest list)

Some interface is not an impurity, it is a necessity. Keep it, and keep it small:

- **Settings and accessibility:** a small corner button. Graphics quality, sound, controls,
  reduced motion.
- **Mobile controls:** Bruno Simon found nothing better than an on-screen joystick on mobile. We
  likely won't either. Tap to move might be cleaner for a top-down camera; worth testing.
- **Text input:** renaming the golem, writing a prompt for the brain (01), signing in for ranked.
- **The Training Ground editor:** code beside the golem (03) is a real panel. It should feel like a
  workbench inside a place in the world, but it is still a code editor and should be a good one.

## Beauty on a budget

"We need good visuals" and "instant on a link" pull against each other. The way through:

- **Budget targets (proposal):** world visible in under about 3 s on a mid-range laptop over a
  normal connection; first download around 2 to 3 MB, the range where Poki's Cannon Clash and
  Bruno Simon's site landed; 60 FPS target with automatic quality drop on weak devices.
- **The blocky style is a gift.** Simple shapes, flat color, and procedural blocks are tiny to
  download and cheap to draw. Beauty comes from light, color, motion and composition, not polygon
  count.
- **Fake the expensive things.** Baked shadows and matcap style lighting (as Bruno Simon did), a
  strong sky, soft fog for depth.
- **Load the yard first, stream the rest.** Only the spawn area is in the first download; the
  Arena, Training Ground and event areas stream in while you play.
- **Measure from day one:** time to first real gameplay (not to a loading screen, per CrazyGames),
  FPS, and how many people reach the first fight.

## Tensions with earlier notes

1. **"World of Warcraft style" vs the isometric camera.** Note 04 says walk around WoW style; note
   02 sets a high diagonal tabletop camera with a polished default. Reading: "WoW style" means
   *freely walking between connected areas*, not WoW's over the shoulder camera. Keep the tabletop
   camera as default. (02, 04)
2. **Walk around first vs straight into a fight.** Note 02 throws you into a fight right after
   creation; note 04 wants you walking around. The "first fight comes to you" proposal does both.
3. **Shared world.** Seeing other players' golems in the hub makes it alive (Roblox, WoW) and
   answers open question 1 in [themes](themes.md), but it costs servers and moderation. A middle
   path: start with recorded ghost golems walking around, add live players later.

## Open questions

1. Is the hub shared with other live players from day one, or ghosts first?
2. Does the first fight trigger automatically (a wild golem bonks you) or does the player choose
   it? Recommendation below says automatic, with a short delay.
3. How "pure" should returning players' paths be? Is a quick wardrobe or quick portal list okay
   for people who have already seen everything?
4. What is the hub called, and what are portals called in Goofy Golems' own voice? (Noah likes
   original naming; clay inspired ideas: "the Yard", "the Quarry", "kiln gates".)
5. Can streamers' chats appear in the world, for example as small golems in the streamer's yard?
6. Mobile: joystick or tap to move with this camera?
7. What is the smallest first area that is still beautiful? It sets the load budget for everything.

## Recommendation

Build the smallest beautiful yard first: one spawn area, a golem that drops in with a bounce, two
style stations, one wild golem that starts the first fight, and three portals (Arena, Training
Ground, Challenge) that each update the URL. Hold it to a hard budget of about 3 s to the world and
about 3 MB. Then refine in passes: each pass, play the first 60 seconds, list what pulled you out of
the world, and remove one thing.

## Sources

- Roblox Creator Docs: [Onboarding](https://create.roblox.com/docs/production/game-design/onboarding), [Onboarding techniques](https://create.roblox.com/docs/production/game-design/onboarding-techniques)
- Blizzard: [Transmog updates in Midnight](https://news.blizzard.com/en-us/article/24223776/get-a-glow-up-with-transmog-updates-in-midnight); Warcraft Wiki: [Barber shop](https://warcraft.wiki.gg/wiki/Barber_shop)
- Bosnan: [Hub world design](https://www.bosnan.net/essays/hub-world-design)
- Fortnite: [Creative (wiki)](https://fortnite.fandom.com/wiki/Fortnite:_Creative), [Rift device docs](https://dev.epicgames.com/documentation/fortnite/rift)
- Bruno Simon: [Portfolio case study](https://medium.com/@bruno_simon/bruno-simon-portfolio-case-study-960402cc259b)
- Poki: [How we made Cannon Clash load fast](https://poki.com/blog/how-we-made-cannon-clash-load-fast-and-boosted-conversion)
- CrazyGames: [Getting to the first frame](https://docs.crazygames.com/resources/getting-to-the-first-frame/)
- web.dev: [Slow Roads case study](https://web.dev/case-studies/slow-roads)
- UX Magazine: [When there's nothing left to take away](https://uxmag.com/articles/when-theres-nothing-left-to-take-away); Wikipedia: [Dieter Rams](https://en.wikipedia.org/wiki/Dieter_Rams)
