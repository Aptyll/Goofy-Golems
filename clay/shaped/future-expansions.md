# Future expansions: parked, not lost

> **Claude's synthesis.** A parking lot for what the first milestone cut, not Noah's words.
> Sources: [20 bring your own AI](../raw/2026-12-05-20-bring-your-own-ai.md),
> [19 first milestone Saturday](../raw/2026-12-05-19-first-milestone-saturday.md),
> [24 client side training, bring your own key](../raw/2026-12-05-24-client-side-training-byo-key.md),
> [25 new players first, abstract goals](../raw/2026-12-05-25-goals-not-code-for-new-players.md), and the cut list in
> [first milestone: the Saturday demo](first-milestone-saturday.md).
> Order inside each group is a rough guess at value, not a commitment.

Noah: the milestone is about making sure players can play and do the basics. Advanced behaviors
are postponed: new players who just want to enjoy the game come first, and players who want more
build it with their own initiative, helped by docs. (20, 25) Nothing is stored on a server and
there is no free AI quota; players who want advanced AI behaviors bring their own key. (24)

## Advanced behaviors (the power user door)

- **The brain editor.** A code panel beside the world: edit the brain, save, the golem changes with
  no reload; a syntax error keeps the old brain and the golem says "my brain hurts". Postponed by
  note 25. (03)
- **Docs and explanation.** A rulebook for the brain (actuators, senses, abilities, how training
  writes into the brain), written for people who build on their own initiative. (25)
- **Open the default abilities.** Punch, shove and block are already brain code; let players read,
  fork and change them. (09)
- **Prompt your own AI.** A "Copy AI prompt" button with the rulebook, the API and your current
  brain; paste the answer back. The cheapest AI path, with no key and no cost to us. (20)
- **Bring your own API key.** A player pastes a key for the AI provider they use, and AI help
  happens inside the game. (20, 24) Since we store nothing and pay for no AI (24), the browser would call
  the provider directly. Keys in a browser are exposed to any code on the page, so this waits until
  player brains run in the QuickJS sandbox from [tech architecture](tech-architecture.md).
  Never a free daily quota paid by us. (24)
- **A public brain API.** The rulebook, versioned, so any AI or person can write brains. (01, 03)
- **Open brains.** Share a brain, fork it, credit chains. Needs the sandbox. (03)
- **Chat co-writes the brain** for streamers. (02)
- ~~AI code coach on a server~~: dropped by Noah (23). Any AI help runs on the player's own key.

## Training, later

- More goals and options on the train pad, blending two goals, and drills that double as a
  tutorial. (03, 25)
- Longer sessions and heavier learning (bigger networks), still on the player's own computer. (23, 24)
- Training dummies (runner, charger, dodger) and debug overlays: vision range, aim, tracked enemy. (03)

## Bodies and fights

- Full active ragdoll, replacing the clay body Noah picked for the first milestone.
- `drive`: expert joint control. (Grab and throw are in the first milestone.) (09)
- The fight lab: the other damage models (CRACKS, TOPPLE, RING OUT, CLAY) behind one key. (10)
- A slippery floor added to sudden death. (The shrinking ring is in the first milestone.) (10)
- Deterministic replays, challenge links and clip export. (02)

## Training Ground

- Ghost leagues and offline "dreaming" (training while away). (16)

## World and people

- Multiplayer on our own Node, Express and WebSockets backend, deployed to Railway. (08, 12)
- Ranked 1v1 with a ladder and leaderboard; accounts only for ranked. (01, 02, 11)
- Portals and more places: Arena, Training Ground, Challenge, Events, Hall of Fame. (04)
- A bigger living world: more golems and spectator crowds that grow. (08)
- A golem memory that grows with every fight and goes wherever the golem goes, kept in the
  player's browser (18, 24).
- Mobile and touch controls; settings and a color blind palette. (04, 08)
- Saved outfits and a quick wardrobe. (04)

## Business

- Cosmetics store and battle pass via Stripe; free to play stays free. (13) See
  [free to play, paid shell](free-to-play-paid-shell.md).
