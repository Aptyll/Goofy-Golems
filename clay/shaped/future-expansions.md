# Future expansions: parked, not lost

> **Claude's synthesis.** A parking lot for what the first milestone cut, not Noah's words.
> Sources: [20 bring your own AI](../raw/2026-12-05-20-bring-your-own-ai.md),
> [19 first milestone Saturday](../raw/2026-12-05-19-first-milestone-saturday.md), and the cut list in
> [first milestone: the Saturday demo](first-milestone-saturday.md).
> Order inside each group is a rough guess at value, not a commitment.

Noah: for now players prompt their own AI; the milestone is about making sure they can play and do
the basics. Later we can consider an API that lets players bring their own key. (20)

## Brains and AI

- **Bring your own API key.** A player pastes a key for the AI provider they use, and brain writing
  happens inside the game panel instead of a copy and paste round trip. (20) Open: keep the key only
  in the player's browser and call the provider directly, or relay it through our Node backend. Keys
  in someone's browser are exposed to any code that runs on our page, so this waits until brains
  never share a page with untrusted code.
- **A public brain API and rulebook.** A versioned, documented API (actuators, senses, knobs) with a
  stable rulebook page, so any AI or any person can write a brain against it. The milestone's copy
  prompt is version zero of this. (01, 03, 16)
- **AI code coach.** Training that invents new behavior: an AI reads a fight and proposes a code
  change, shown as a diff to accept. Needs the backend. (16)
- **Open brains.** Share a brain, fork it, credit chains. Needs a safe way to run other people's code. (03)
- **Chat co-writes the brain** for streamers. (02)

## Bodies and fights

- Full active ragdoll, if the milestone ships the simpler clay body.
- `grip` and `drive`: grab, throw and expert joint control. (09)
- The fight lab: the other damage models (CRACKS, TOPPLE, RING OUT, CLAY) behind one key. (10)
- Sudden death as a world rule (shrinking ring, slippery floor). (10)
- Deterministic replays, challenge links and clip export. (02)

## Training Ground

- Debug overlays: vision range, aim, tracked enemy. (03)
- Training dummies (runner, charger, dodger) and drills that double as the tutorial. (03)
- Reflex networks trained by evolution, ghost leagues, offline "dreaming". (16)

## World and people

- Multiplayer on our own Node, Express and WebSockets backend, deployed to Railway. (08, 12)
- Ranked 1v1 with a ladder and leaderboard; accounts only for ranked. (01, 02, 11)
- Portals and more places: Arena, Training Ground, Challenge, Events, Hall of Fame. (04)
- The full living world: six drives, relationship memory, spectator crowds that grow. (08)
- A golem memory that grows with every fight and goes wherever the golem goes, owned by the
  server once the world is shared. (18)
- Mobile and touch controls; settings and a color blind palette. (04, 08)
- Saved outfits and a quick wardrobe. (04)

## Business

- Cosmetics store and battle pass via Stripe; free to play stays free. (13) See
  [free to play, paid shell](free-to-play-paid-shell.md).
