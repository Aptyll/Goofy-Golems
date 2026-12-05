# Tech architecture

> **Claude's synthesis.** This is an interpretation and refinement of Noah's notes, not Noah's words.
> Main sources: [12 tech stack](../raw/2026-12-05-12-tech-stack.md) and
> [21 cheats, moderation, no mobile](../raw/2026-12-05-21-cheats-moderation-no-mobile.md) and
> [24 client side training, bring your own key](../raw/2026-12-05-24-client-side-training-byo-key.md).
> Builds on [a living world](a-living-world.md) (the sim is a server, even today; every golem is a
> player slot), [fights that emerge](fights-that-emerge.md) (determinism, the actuator API, replays),
> [damage and fight feel](damage-and-fight-feel.md) (the fight lab) and
> [free to play, paid shell](free-to-play-paid-shell.md) (browser only).
> Connected notes: [01 the pitch](../raw/2026-12-05-01-the-pitch.md) (brains are JS files),
> [03 training ground](../raw/2026-12-05-03-training-ground-two-doors.md) (live reload, replay),
> [08 shared world](../raw/2026-12-05-08-shared-world-knocks-health-bars.md),
> [11 ranked is 1v1](../raw/2026-12-05-11-ranked-is-1v1.md).
> Research sources are linked inline and listed at the end. Numbers marked **measured** come from
> throwaway benchmarks run in this thread's cloud sandbox on 2026-12-05 (Node 22, headless Chromium
> 158); nothing from them is committed.

## The idea in one line

**One simulation, written once in plain JavaScript, runs in three places:** in a browser worker
for single player and training, in Node on the server for the shared world and ranked, and in a
verifier that re-runs any fight. The page only draws and sends intent. Noah's stack (12) fits this
shape exactly, because the same language runs on both sides.

## What Noah decided (12, 21)

| Noah said | What it fixes | What it leaves open |
|---|---|---|
| HTML, CSS, JS, three.js; no frameworks on the frontend | Vanilla ES modules and three.js for rendering | Bundler or not (answered below: not) |
| Node.js, Express, WebSockets | One Node process serves HTTP and the socket | Which WebSocket library, message format |
| Railway for deployment | The server lives on Railway | Database, regions, how Pages fits in |
| Our own backend, multiplayer and networking | No Colyseus, Photon, Nakama or similar | Tick model, protocol, snapshots |
| Design against local cheats; ranked needs server side authority (21) | The client is never trusted for ranked | How brains reach the server (answered below) |
| Strict filtering: no profanity in chat or names (21) | Moderation is a server rule, not a client nicety | Which filter, appeals |
| Not designing for mobile now (21) | Desktop browser, keyboard and mouse | Nothing; this removes work |
| Simulate and train on the player's computer; save in localStorage; store nothing on a server (24) | The browser is home for golems, brains and training | How ranked and a leaderboard work (section 12) |
| No free AI quota; bring your own key for advanced AI; a good default foundation (24) | We never pay for AI calls and never proxy keys | How keys stay safe in the browser (section 12) |

## Assumptions

- **Desktop browsers only** (21): current Chrome, Edge, Firefox and Safari on laptops. Keyboard
  and mouse. WebGL 2. No touch controls, no phone layout, no battery tuning. Viewers who watch a
  stream on a phone are watching video, not running the game, so stream readability (02) still
  matters.
- The repo is the one the clay notebook lives in. GitHub Pages keeps deploying `main` from the
  root for static demos.
- "Our own networking" means we write the protocol, rooms and sync ourselves on top of plain
  libraries (`ws`, a physics engine). It does not mean writing a physics engine.
- Determinism is treated as a hard requirement from day one (open question 6 in
  [fights that emerge](fights-that-emerge.md#open-questions)), because note 21 makes ranked
  server authority non negotiable and replays are the cheapest proof.

## Five decisions at a glance

| # | Decision | Recommendation | Why, in a phrase |
|---|---|---|---|
| 1 | Shape | One `shared/` sim, hosted by a browser worker or by Node | Single player is the server already |
| 2 | Physics | Rapier, `@dimforge/rapier3d-deterministic-compat` | The only option here that promises and passed cross platform identical results |
| 3 | Brain sandbox | QuickJS compiled to WASM (`quickjs-emscripten`), same engine on both sides | Empty world by construction, deterministic budgets, identical math |
| 4 | Networking | `ws` on the Express server; snapshots with interpolation for the world; fights run server side and stream to watchers | Nobody steers a fight, so nobody needs prediction in it |
| 5 | Frontend | No build step: ES modules, an import map, vendored pinned libraries | Edit, save, refresh. Works on Pages, Railway and offline |

The rest of this doc earns each line.

## 1. The shape: one sim, three hosts

```
                         shared/  (plain ES modules, no DOM, no Node APIs)
                ┌──────────────────────────────────────────────────────┐
                │ sim: fixed tick, world state as plain data, rng       │
                │ physics adapter (Rapier)   actuators, reflexes, knock │
                │ brain host (QuickJS)       damage models, rules       │
                │ protocol: message shapes, versions, encode/decode     │
                └──────────────────────────────────────────────────────┘
                     ▲                    ▲                     ▲
        browser Worker host        Node room host          Node verifier
        (solo yard, Training       (shared world, live      (re-runs a fight record,
         Ground, fight lab)         ranked, spectators)       checks the result hash)
                     ▲                    ▲
                     │ postMessage        │ WebSocket
                     └──────┐     ┌───────┘
                          client/ (page)
                 three.js render, input, UI, interpolation
```

The page never knows which host it talks to. It sends intent messages and receives snapshots,
through a `link` object that is either a Worker or a WebSocket. This is rule 1 of
[a living world](a-living-world.md#five-rules-for-the-code-proposal) made concrete: going online
swaps the link, not the game.

What runs where:

| Code | Browser worker | Node server | Page |
|---|---|---|---|
| Physics, actuators, reflexes, damage, knock | yes | yes | no |
| Player and AI brains | yes | yes | no |
| Rendering, camera, nameplates, bubbles, sound | no | no | yes |
| Input to intent | no | no | yes |
| Golem record, brain, training results | yes (localStorage) | no (24) | no |
| Filtering, ranked referee, ladder (see section 12) | no | yes | no |

## 2. Repo layout

```
client/            the page: index.html, css/, js/ (render, input, ui, link), vendor/
  sim-worker.js    hosts shared/sim inside a module Worker
shared/            the sim and the protocol; imported by client and server alike
  sim/             tick loop, state, physics adapter, actuators, reflexes, knock, damage/
  brain/           QuickJS host, the brain API surface, budgets
  net/             message types, versions, binary snapshot codec
  math/            deterministic sin, cos, atan2, sqrt helpers, seeded rng
server/            Node: Express app, ws rooms, accounts, ladder, moderation, verifier
demos/             static toys for Pages (fight lab, yard), each a folder with index.html
clay/              the design notebook (unchanged)
package.json       "type": "module"; server dependencies; a vendor copy script
```

Three rules keep `shared/` honest:

1. **No platform APIs.** No `window`, `document`, `fs`, `process`, timers or `Date`. If the sim
   needs something from the world, the host passes it in.
2. **Relative imports only.** Import maps do not work inside workers in any browser today
   (**measured** in Chromium: a bare import that works on the page fails to load in a module
   worker; MDN and the [interop request](https://github.com/web-platform-tests/interop/issues/715)
   agree it is main thread only). So `shared/` uses `./` paths, and the physics engine is
   **injected**: `createSim({ physics: RAPIER, seed, ... })`. Each host imports Rapier its own way
   and hands it over. This also keeps the engine swappable behind one adapter.
3. **Plain data state.** Golems, parts, drives, HP and timers are serializable records keyed by
   id (rule 4 of a living world), so snapshots, saves, replays and the protocol share one shape.

## 3. Physics engine

### Options

| Engine | Runs in browser and Node | Cross platform determinism | Fit |
|---|---|---|---|
| **Rapier, deterministic build** (`@dimforge/rapier3d-deterministic`, v0.21.0) | Yes (WASM; `-compat` embeds the WASM for easy loading) | **Guaranteed** by the README: "cross-platform deterministic execution", "less optimized" ([README](https://cdn.jsdelivr.net/npm/@dimforge/rapier3d-deterministic@0.19.3/README.md)). Conditions: same Rapier version, same initial conditions, bodies added and removed in the same order ([guide](https://rapier.rs/docs/user_guides/javascript/determinism)) | Joints, motors, snapshots (`takeSnapshot`) built in |
| Rapier, default build (`@dimforge/rapier3d`) | Yes | **Not guaranteed**; only "locally deterministic on the same machine" | Faster, but breaks replays across machines |
| Jolt (`jolt-physics`, v1.1.2) | Yes (WASM) | The C++ engine has a `CROSS_PLATFORM_DETERMINISTIC` build flag, but the npm README does not say the published builds enable it ([README](https://unpkg.com/jolt-physics@1.1.0/README.md)) | Excellent engine; we would likely build our own WASM to be sure |
| cannon-es (v0.20.0) | Yes (pure JS) | No: uses `Math.sin` and friends, which the JS spec leaves "implementation-approximated", and a similar pure JS engine was shown to diverge even between two V8 versions ([Bounce issue 8](https://codeberg.org/perplexdotgg/bounce/issues/8)) | Last published 2022 |
| Our own engine | Yes | Whatever we make it | Active ragdolls are hard (Landfall rewrote theirs three times); not where our time should go |

### Measured

A toy scene with two "golems" of 12 boxes each joined by spherical joints, shoved and stepped
900 times at Rapier's default 1/60 s:

- Deterministic build: **0.17 ms per step**; default build 0.14 ms. About 20% slower.
- **Same snapshot hash in Node 22 and headless Chromium 158** for the deterministic build.
  Both are V8, so this is a smoke test, not proof; Firefox and Safari are still to check
  (Rapier claims "different browsers, operating systems, and processors").
- So a whole 30 s ranked fight at 60 Hz costs about **0.3 s of CPU** to simulate on the server
  for this toy body. Real golems with motors and more contacts will cost more; the order of
  magnitude says one server core can run many live fights and verify fights in under a second.

### Recommendation

**Rapier deterministic-compat everywhere.** It costs about a fifth of the speed and buys the
property every other system leans on: a fight is `engine version + arena + seed + two brains`.

A correction to the notebook: [fights that emerge](fights-that-emerge.md#replays-links-and-fairness)
says "Rapier JS claims cross-platform determinism". Only the `-deterministic` build guarantees it;
the default package does not.

### Determinism rules for `shared/`

1. Fixed timestep. The sim never reads a clock; time is the tick number.
2. No `Math.sin`, `cos`, `tan`, `atan2`, `exp`, `pow`, `log` in the sim. Use `shared/math`
   (fdlibm style kernels built only from exactly specified operations, the fix that made Bounce
   match across engines). `Math.sqrt` and basic arithmetic are exact and safe.
3. One seeded rng owned by the sim. No `Math.random`.
4. Create, remove and iterate bodies in a fixed order (sorted ids, never object key order from
   untrusted input, never `Set` order built from network arrival).
5. Every replay and fight record stores the **engine version and sim version**. Old replays need
   the old sim; keep each released sim version loadable (versioned folders or a git tag per
   season).
6. A **determinism check in CI** once code exists: run a fixed fight in Node and in a headless
   browser and compare hashes. One line of red beats a week of drifting replays.

## 4. Brains: sandboxing player code

### The threat

Brains and abilities (09) are code written by strangers, shared (open brains, 03), run on other
people's machines (AI golems using community brains, a living world open question 6) and run on
our server (ranked, 21). Every brain must be:

- **Unable to reach anything:** no network, no DOM, no storage, no clock, no other golem's brain.
- **Bounded:** a CPU budget per think and a memory cap, so `while(true){}` only hurts its owner.
- **Deterministic:** the same brain, seed and senses give the same intent on every machine,
  or replays and ranked verification break.

### Options

| Option | Where | Isolation | Determinism | Verdict |
|---|---|---|---|---|
| Plain Web Worker running the brain | Browser | Weak: workers have `fetch`, `WebSocket`, `importScripts`; locking them down relies on CSP, which has leaked before (Firefox [CVE-2023-23602](https://bugzil.la/1800890): `connect-src` did not apply to worker WebSockets) | No: native `Math.sin` differs across engines; time budgets are wall clock | No |
| Node `vm` | Server | None: the docs state it "is not a security mechanism" ([Node docs](https://nodejs.org/download/release/v24.17.0/docs/api/vm.html)) | No | No |
| vm2 | Server | Discontinued after repeated escapes ([Semgrep](https://semgrep.dev/blog/2023/discontinuation-of-node-vm2), [heise](https://heise.de/-11158187)) | No | No |
| isolated-vm (v7.0.2) | Server only | Real V8 isolates, but the project is in **maintenance mode**, memory limits are soft (an attacker may use 2 to 3 times the limit) and it advises running isolates in a separate process ([README](https://github.com/laverdet/isolated-vm)) | No (V8 math) | Fast, but server only and different from the browser |
| **QuickJS in WASM** (`quickjs-emscripten`, v0.32.0) | **Browser and Node, same engine** | The brain sees only what we put in its global object; no host API exists unless we add it. Memory limit, stack limit and an interrupt handler built in ([README](https://github.com/justjake/quickjs-emscripten)). Not audited, says the author | **Yes, in principle:** its math library is compiled into the WASM, so `Math.sin` is the same code on every host; budgets can count interrupts, not milliseconds | **Recommended** |

### Measured

With the sync release build, a 4 MB memory cap and a 256 KB stack:

- A toy brain (find the nearest of six golems, 2,000 trig calls, return an intent) costs
  **0.34 ms per think**. At 15 thinks per second that is about 5 ms of CPU per golem per second.
- `while(true){}` was **stopped in 1.7 ms** by the interrupt budget, and the host carried on.
- In a fresh context, `fetch` and `setTimeout` do not exist. **`Date.now` and `Math.random` do**,
  so the brain host must delete or replace them (seeded `rng`, tick number) before any brain runs.

QuickJS is an interpreter, much slower than V8's JIT for heavy code. For brains that read senses
and pick an ability ten to twenty times a second, the measured cost is small. A brain that wants
heavy math is the case to watch.

### The brain host (proposal)

1. **One QuickJS runtime per golem**, created by `shared/brain`, inside the sim host (the
   browser Worker, or a Node `worker_thread` on the server as a second wall).
2. **The global object holds only the brain API:** senses (`self`, `nearby`, `ray`, tick,
   `rng`), the actuator verbs and `say` from [fights that emerge](fights-that-emerge.md#the-minimal-actuator-api-proposal),
   and ability helpers. Nothing else.
3. **Budget in interrupts, not milliseconds.** Each think gets a fixed number of interrupt
   polls. Over budget, the think is cut and the golem keeps its last intent for that tick. Because
   the cut happens at the same point on every machine, the rule is deterministic and replays hold.
   (To verify: the poll interval must not depend on host speed. It should not, since QuickJS
   counts bytecode operations, but a test must prove it.)
4. **Data crosses as plain JSON** (or a typed array) both ways. No object handles leak in.
5. **Same engine in the Training Ground.** No faster "dev mode" with native JS: a brain that
   behaves differently in training and in ranked is the worst bug a builder can meet.

## 5. Ranked and local cheats (21)

Note 21: design against local cheats; ranked needs server side authority. The watch-not-steer
design (02) makes this unusually clean, because a ranked fight has **no live input at all**.

| Cheat | Why it fails |
|---|---|
| Edit the local sim to make my golem stronger | The ranked fight runs on the server. The client only draws what the server sends |
| Report a fake win | Clients never report results. The server decides and writes the rating |
| Swap my brain mid fight | Brains are uploaded and fingerprinted (hash) when the fight starts; the server runs that exact code |
| Read the opponent's brain to counter it | Brains go only to the referee for the length of the fight and are not kept (24); opponents see behavior, never source, unless the owner shares it (open brains, 03) |
| Freeze the opponent's machine with a heavy brain | Each brain runs under its own interrupt and memory budget on the server |
| Speed hacks or teleport while walking in the world | The world server is authoritative; it accepts intents ("walk north"), never positions, and clamps them to what a golem can do (Gambetta's "don't trust the player") |
| Bots that farm casual fights | Not a cheat in a game about bots, but casual fights give no rating (a living world, Part 4) |

**How a ranked fight runs:**

1. Both players accept (bonk to challenge, a living world). The server freezes both brains
   (source plus hash) and both ability sets.
2. The server builds a **fight record**: sim version, engine version, pad, seed, brain hashes.
3. The server runs the fight at real time in its room and streams snapshots to the two players
   and the spectators.
4. At the end, the server updates the ladder and hands the **fight record** (small: versions,
   seed, both brains) back to both players' browsers, where it becomes a replay and a challenge
   link. The server forgets the brains (24); see section 12.
5. Anyone, including a later audit job, can re-run the record in the verifier and must get the
   same hash.

Clients may still run fights locally for practice, replays and the Training Ground. Only
server-run fights count.

## 6. Networking

### Two kinds of sync

| | The shared world | A ranked fight |
|---|---|---|
| Who acts | Players walk with WASD; AI golems live | Brains only, locked at the start |
| Authority | Server | Server |
| Client prediction | Only for your own walking ([Gambetta](https://gabrielgambetta.com/client-side-prediction-server-reconciliation.html)) | None needed |
| What the client gets | Snapshots of nearby golems, interpolated ([Gambetta](https://gabrielgambetta.com/entity-interpolation.html)) | Snapshots of the two fighters, interpolated |
| Delay you can afford | Small (it is your own walking that must feel snappy) | Larger: a fight is watched, so 200 ms behind real time is invisible |

### Tick rates (starting values, to tune)

- **Physics: 60 Hz.** Rapier's default step; ragdolls and contacts get unstable with big steps.
- **Brains: 15 Hz** (every fourth tick), inside the 10 to 20 range from fights that emerge.
- **Snapshots to clients: 20 Hz.** Source engine games interpolate behind the newest update by
  default ([Valve](https://developer.valvesoftware.com/wiki/Interpolation)); Gaffer's rule of thumb
  is a buffer of about three snapshot intervals so two lost packets do not show
  ([snapshot interpolation](https://gafferongames.com/post/snapshot_interpolation)). At 20 Hz,
  start at **150 ms** for fights and tune the world down.
- **Rendering:** whatever the monitor does, interpolating between the two snapshots around
  "now minus buffer". Hermite interpolation with velocities removes the jitter linear blending
  shows; slerp is fine for rotations (Gaffer). No extrapolation for bodies: it sends them through
  floors.

### WebSockets are TCP

Gaffer recommends UDP for snapshots because a lost TCP packet stalls everything behind it. Noah
chose WebSockets, which are TCP, and that is a sound choice here because:

- Fights are watched, not steered, so a bigger buffer hides stalls at no cost to feel.
- Walking is the only latency sensitive action, and it is predicted locally.
- Browsers have no plain UDP. WebTransport (QUIC datagrams) is the future upgrade path; it was
  not researched in depth for this doc, and nothing in the design blocks adding it later.

### Protocol (v0 proposal)

- **Library:** [`ws`](https://www.npmjs.com/package/ws) (v8.23.1) attached to the same HTTP
  server as Express, one port. Railway supports WebSockets with no setup, and they "are exempt
  from request timeouts", but they "can still drop" on deploys, so clients reconnect with backoff
  ([Railway](https://railway.com/guides/sse-vs-websockets)). A ping every ~20 s finds dead sockets.
- **Envelope:** every message is `{ t: type, v: protocolVersion, ...}`. The first message is
  `hello` with the client's protocol and sim versions; a mismatch gets a polite "refresh" message.
- **Start with JSON for everything.** Switch only snapshots to a binary codec in `shared/net`
  once we measure a need: quantized positions, smallest-three quaternions and deltas against an
  acknowledged snapshot, as in [Gaffer's snapshot compression](https://www.gafferongames.com/post/snapshot_compression/).

| Client to server | Server to client |
|---|---|
| `hello`, `auth` | `welcome` (your golem id, world seed, server tick) |
| `intent` (move, face, emote) with input sequence number | `snap` (tick, golems in view, last processed input seq) |
| `style` (cosmetic change) | `event` (bonk, knock, fight start, fight end, bubble) |
| `challenge`, `accept`, `decline` | `fight` (fight record header, then streamed `snap`s) |
| `brain.upload` (source, for ranked) | `brain.ok` or `brain.rejected` (reason) |
| `chat` (text or emote) | `chat` (filtered text), `notice` |

### Rooms

One Node process runs one or more **rooms** (a yard of the world, or a fight pad). A room owns a
sim instance and its tick loop. Ranked fights inside the world are a child sim of that room with
its own record, so the fight is identical to an Arena fight (a living world, rings). Scaling past
one process is phase 4 and not designed here.

## 7. Moderation (21)

Strict, server enforced, everywhere players type:

- **Names** (golem names, account names) are checked when set; a rejected name never reaches
  anyone. Stricter than chat: no near misses, no numbers standing in for letters.
- **Chat** is filtered on the server before it is broadcast. Strict mode replaces the whole
  message rather than starring words, so nobody plays "guess the stars".
- **Brain `say` bubbles** are text that other players see, so they go through the same filter.
  Since a bubble is created inside the sim, the filter runs as the bubble leaves the server (and
  in the client for local play). Brains could also spell words across several bubbles; strict
  mode limits bubble length and rate. Brain **source** shared publicly (open brains) gets the
  name filter on its title and comments.
- **One filter module in `shared/`**, so the client can warn while you type and the server has
  the final word. The client check is a courtesy; the server check is the rule.
- **Library candidate:** [`obscenity`](https://unpkg.com/obscenity@0.4.3/README.md) (v0.4.6)
  matches variants such as stretched letters, look-alike Unicode and leetspeak from one pattern,
  and supports allow lists for false positives. Its datasets are English; other languages are an
  open question. A small hand list of our own goes on top.
- **Reporting and mute** come with multiplayer (phase 3): report a name, a message or a brain;
  mute a player locally. Streamer tools (chat co-prompting) are covered in
  [streamers and chat](streamers-and-chat.md) and pass through the same filter.

## 8. Frontend without a build step

Noah: no frameworks (12). Refinement: **no bundler either**, until a measured need appears.

- **ES modules and one import map** on the page, mapping `three` and its addons to
  `client/vendor/`. This is how the three.js manual itself shows a no-build setup
  ([three.js installation](https://threejs.org/manual/en/installation)). Import maps work in all
  current desktop browsers ([web.dev](https://web.dev/blog/import-maps-in-all-modern-browsers)).
- **Workers use relative imports** (import maps do not reach them; see section 2).
- **Vendor pinned copies, do not load from a CDN at runtime.** A tiny `npm run vendor` script
  copies `three` and Rapier from `node_modules` into `client/vendor/`. Versions stay pinned in
  `package.json`, the game works on Pages, on Railway and offline, and our sandbox (where CDNs are
  blocked, see [visual demo prompt](visual-demo-prompt.md#assumptions)) can test it.
- **Types without a compiler:** optional `// @ts-check` and JSDoc in editors. No TypeScript build.
- **Single thread WASM only.** GitHub Pages cannot send the COOP and COEP headers that
  `SharedArrayBuffer` needs ([GitHub discussion](https://github.com/orgs/community/discussions/13309)),
  so multithreaded WASM builds are out for Pages demos. The packages chosen above are single
  thread anyway.
- **When to add a build:** if load time on a cold cache becomes a real problem (many small module
  requests), add a minifying bundle step for production only. Development stays edit, save, refresh.

## 9. GitHub Pages and Railway together

| | GitHub Pages | Railway |
|---|---|---|
| What | Static demos, the fight lab, sketches, early solo builds | The game server: Express, `ws`, accounts, ladder; also serves `client/` |
| Cost | Free | Hobby is $5 a month including $5 of usage ([Railway pricing](https://docs.railway.com/pricing/plans.md)) |
| Can run brains | Yes, in the visitor's browser | Yes, authoritatively |
| Headers | Fixed (no COOP, COEP) | Ours |

**Proposal:**

- **Phases 0 to 1:** everything is static and lives on Pages, as today. Demos go in `demos/`,
  the real client in `client/`, both reachable at `aptyll.github.io/Goofy-Golems/...`.
- **From phase 2:** Railway serves the game page and the socket from **one origin**. Same origin
  means no CORS, simple cookies for sign in, and one deploy for client and server that can never
  disagree on protocol version. Pages stays the free gallery for demos, which can still open the
  socket on Railway when a demo wants live data.
- **Persistent data lives in the player's browser** (24): golems, brains, training results,
  fight records. The server keeps only what section 12 says it must. Room state is in memory and
  may be lost on a deploy; that is acceptable because nobody dies and every golem's record is in
  its owner's browser anyway.
- Secrets (Stripe keys, the ladder's signing key) live in Railway variables, never in the repo, because
  Pages publishes the repo root.

## 10. Phased path from single player to multiplayer

| Phase | Build | Host | Done when |
|---|---|---|---|
| **0 and 1. The Saturday demo** (12 Dec) | `shared/sim` in a worker, one frame, IMPACT plus falls, knocks, AI fighters, a living yard, brain editing, train pad, browser save; see section 11 | Browser worker, Pages | The milestone's definition of done |
| **1b. Proof of determinism** | Rapier deterministic (if not already in), `shared/math`, the CI hash check, QuickJS brain host, the fight lab | Browser worker, Pages | One fight gives the same hash in Node, Chromium, Firefox and Safari; a runaway brain is cut at the same point everywhere |
| **2. The mirror** | The same `shared/` sim in a Node room; the page connects over `ws`; snapshots, interpolation, walking prediction | Railway | Two browsers see each other walk; the solo worker still works offline |
| **3. Ranked** | Sign in, brain upload for the fight only, server run fights, the smallest ladder store (section 12), strict filter, report and mute | Railway | Two players fight ranked; the record re-runs to the same hash; a profane name is refused |
| **4. Scale** | Several rooms per process, then several processes; regions if needed | Railway | Measured first; not designed now |

The determinism CI check (section 3) starts in phase 1b. The profanity filter starts as soon as
names exist (phase 1), even before chat.

## 11. Fitting the Saturday milestone

[First milestone: the Saturday demo](first-milestone-saturday.md) owns scope and order for the
week; this doc owns code layout. Where they meet:

| The milestone plan says | This doc's answer for week one | Later |
|---|---|---|
| Static site on Pages, no Node, no Railway (19) | Agreed: phases 0 and 1 only | Phase 2 brings Railway |
| Decision 1: Noah picked the clay body, in our own vanilla JS (A), over a Rapier ragdoll (B) | Fits the shape, because physics is injected behind one adapter. The clay body lives in `shared/sim` and still follows the determinism rules (no native trig, seeded rng, fixed tick), so it can be replayed and run on the server later | Rapier deterministic replaces or joins it behind the same adapter |
| Brains in a Web Worker with a tick timeout; brains load only from your own browser | **Agreed for week one.** The only code that runs is your own or ours, so the threat in section 4 does not exist yet, and a plain worker is the fastest thing to build | **QuickJS becomes mandatory the day a brain leaves its owner's browser:** challenge links, open brains, community AI golems, ranked |
| Deterministic replays cut | Cut the replay *features*, keep the *rules*. They cost almost nothing while the code is small and a rewrite later | Replays, challenge links, verifier |
| Golem record in the browser (18, 24) | Store it as one plain data record (look, brain source, training results, wins) with a version field, so phase 3 can send it to a fight unchanged | Stays in the browser for good (24); sent to the referee only for a ranked fight |
| Contract file written first | It belongs in `shared/` (frame constants, actuators, senses), since server and client will both import it | Versioned with the sim |

So the week one cost of this architecture is small: put the sim in `shared/` and in a worker,
inject physics, keep state as plain data, and never call `Math.random`, `Date` or native trig
inside the sim.

## 12. Local first: nothing stored on a server (24)

Noah (24): the player's computer simulates and trains; training writes code into the golem's
brain script; it saves in localStorage; we store nothing on a server. No free AI quota: players
bring their own key for advanced AI behavior, on top of a good default.

### What fits without any change

Almost everything. The sim already runs in a browser worker (section 1), the golem record is
already one plain data object (section 11), and the Saturday demo is static on Pages.

- **Training runs locally,** in its own worker so play never stutters while the golem learns.
  How training works (real time learning, note 23) is shaped in
  [training in the world](training-in-the-world.md); this doc only needs it to run inside
  `shared/sim` on the player's machine and to write its result into the brain record.
- **localStorage** holds the golem record. It is small (a few MB per site in current browsers)
  and synchronous, which is fine for a brain script and settings. If fight records and replays pile
  up, IndexedDB is the larger store for those; same idea, still local.
- **Export and import a golem file.** Clearing the browser deletes the golem. A one click
  "download my golem" and "drop a golem file here" is the backup, and also how a golem moves to
  another computer. No account needed.
- **Bring your own key, called from the browser.** The key stays in the player's localStorage and
  calls the AI provider straight from the page, never through our server, so we pay nothing and
  hold no keys. Anthropic's API allows this from browsers with an explicit opt in header
  ([Simon Willison](https://simonwillison.net/2024/Aug/23/anthropic-dangerous-direct-browser-access));
  other providers vary and need checking. The risk is that anything running in the page can read
  the key, which is one more reason brains and anything an AI writes run in the sandbox (section 4),
  never in the page.
- **The default without a key** is the shipped brain and abilities plus local training. It has to
  be good enough alone (24); the key only adds AI written code.

### What it changes: ranked and the leaderboard

A leaderboard is shared data by definition, and server authority (21) needs a referee. Note 24
says store nothing. These pull against each other, so here are the honest options:

| Option | What the server keeps | Cheat resistance | Cost |
|---|---|---|---|
| **A. Stateless referee, signed results** | Nothing but a signing key. Players upload their golem for the fight; the server runs it, signs the result ("Lumpy beat Pebble, new rating 1,240") and forgets everything. Each browser keeps its own signed rating | **Weak.** A player can restore an older, higher signed rating from a backup, and nobody can see a leaderboard because nobody holds the list | Cheapest; no database |
| **B. Referee plus the smallest ladder (recommended)** | One row per ranked player: id, name, rating, games played. A few dozen bytes. No brains, no golems, no replays | **Strong.** Fights are run by the server and the rating lives where players cannot edit it. A real leaderboard exists | A tiny table; Railway can host it next to the server |
| **C. Trust the clients** | Nothing | **None.** Each browser reports its own wins | Free, but note 21 rules it out for ranked |
| **D. Defer ranked** | Nothing for now | Not needed yet | Free; ranked waits until Noah picks A or B |

**Decided (Noah, 2026-12-05, on a decision card in the project chat): D now, B when ranked
arrives.** Nothing is stored on a server today. When ranked ships, the server stores only id, name
and rating per ranked player, and checks fights without keeping brains. The original reasoning: The Saturday demo and the single player world
need no server storage at all, so note 24 holds fully. When ranked comes, B keeps everything Noah
cares about local (golems, brains, training, replays) and stores only the ladder itself, because a
ladder nobody can see or trust is not a ladder. This is a tradeoff for Noah, not a technical
detail, so it is open question 1.

Two related points:

- **Sign in** (ranked only) can be a third party login such as Twitch, so we keep an id and a
  name, not passwords or emails.
- **Purchases** (13) need someone to remember who owns what. Stripe already keeps customers and
  payments, so the game can ask Stripe instead of storing it ourselves; worth confirming when the
  store is built.

## Refinement pass: impurities removed

| Impurity | Why it is impure | Replaced by |
|---|---|---|
| Separate single player and multiplayer code | Two games to keep in sync | One `shared/` sim with two hosts |
| A different sandbox in browser and server | A brain could pass training and fail ranked | QuickJS on both sides |
| Wall clock CPU budgets | A slow laptop cuts brains at different points; replays drift | Budgets counted in interrupts |
| Native `Math.sin` in the sim | Differs across engines | `shared/math` kernels |
| Default Rapier build | Only same machine determinism | The deterministic build |
| Client reported results | Trivial to fake (21) | Server run fights, verifier |
| A bundler on day one | A build step between save and see | ES modules and an import map |
| Runtime CDN loads | Unpinned, blocked in our sandbox, fails offline | Vendored pinned copies |
| Binary protocol on day one | Optimizing before measuring | JSON first, binary snapshots when measured |
| Filtering in the client | Bypassed by anyone with dev tools | Server is the rule; client only warns |
| Mobile layouts and touch | Not a goal now (21) | Desktop only |

## Tensions and risks

1. **Determinism is only as strong as the weakest line.** One `Math.random`, one object key order,
   one native trig call and replays drift. The CI hash check is the guard; Firefox and Safari still
   need checking.
2. **QuickJS speed.** Fine for the measured toy; a heavy brain may hit the budget. If real brains
   need more, the budget grows or abilities move common heavy work (pathing, ray casts) into the
   sim where it runs native.
3. **QuickJS is not audited.** Defense in depth: the brain runs in a QuickJS runtime, inside a
   worker thread, inside a server process with no secrets in its environment. Keep the package
   updated.
4. **Sim version lock in.** Every released sim version must stay runnable for its replays. This is
   a real maintenance cost; a policy (replays expire after a season, or old versions stay
   archived) is needed before ranked launches.
5. **TCP stalls** on bad connections show as freezes in the world. The buffer handles fights;
   walking may need tuning, and WebTransport is the escape hatch.
6. **Server cost of ranked.** Every ranked fight runs on our CPU. The measured toy suggests this is
   cheap; real numbers come in phase 3.
7. **Strict filters create false positives** (the classic town names problem). An allow list and a
   way to appeal a rejected name are needed.

## Recommendation

Adopt the shape now, before code exists: **one `shared/` sim with injected physics, Rapier's
deterministic build, QuickJS brains on both sides, no build step, and server run ranked fights
with a re-runnable record.** Everything a player owns lives in their browser (24); ranked, when it comes,
stores only the ladder (section 12). For the Saturday demo, take only the cheap parts (section 11): the
`shared/` folder, the worker, injected physics, plain data and the determinism rules. Right after
Saturday, prove the riskiest claims, in this order:

1. **Same hash everywhere.** One fixed fight in Node, Chromium, Firefox and Safari. If any
   differs, stop and fix before building more.
2. **Brain budget is deterministic.** A brain that hits its interrupt budget cuts at the same
   tick on a fast and a slow machine.
3. **The fight lab on top.** Damage models and stub brains, as the
   [damage doc](damage-and-fight-feel.md#how-the-demos-test-it-the-fight-lab) specifies.

Then refine in passes: watch, name one impurity, remove it.

## Open questions

1. ~~**Ranked under "store nothing" (24):** keep a tiny ladder, or defer?~~ **Decided:** defer now;
   when ranked ships, store only id, name and rating; fights are checked without keeping brains.
   See section 12.
2. **Sign in:** which provider (email link, Twitch login for streamers, Google)? Twitch login
   would fit the audience (01).
3. **Replay lifetime:** do fight records live forever (every old sim version stays runnable) or
   expire after a season?
4. **Brain size and budget:** how big can a brain be, and how many interrupts per think? Set from
   real brains in phase 1b.
5. **Filter languages:** English only at first, or more from day one? Twitch audiences are
   international.
6. **Rejected brains:** if an uploaded ranked brain fails to load or crashes every tick, does the
   golem stand still (and likely lose) or is the challenge cancelled?
7. **Pages after phase 2:** keep `client/` on Pages too as an offline solo build, or only on
   Railway?
8. **One world or many:** is the shared world one room for everyone (with a cap) or several
   copies (shards) once it fills? Shapes phase 4.

## Sources

- Rapier: [JavaScript determinism guide](https://rapier.rs/docs/user_guides/javascript/determinism), [rapier3d-deterministic README](https://cdn.jsdelivr.net/npm/@dimforge/rapier3d-deterministic@0.19.3/README.md)
- Jolt: [jolt-physics README](https://unpkg.com/jolt-physics@1.1.0/README.md)
- Codeberg: [Bounce issue 8, simulation diverges between JS engines (Math.sin/cos)](https://codeberg.org/perplexdotgg/bounce/issues/8)
- quickjs-emscripten: [README](https://github.com/justjake/quickjs-emscripten)
- isolated-vm: [README](https://github.com/laverdet/isolated-vm)
- Node.js: [vm module docs](https://nodejs.org/download/release/v24.17.0/docs/api/vm.html)
- Semgrep: [Discontinuation of vm2](https://semgrep.dev/blog/2023/discontinuation-of-node-vm2); heise: [vm2 critical sandbox escape](https://heise.de/-11158187)
- Mozilla: [Bug 1800890, connect-src not applied to worker WebSockets (CVE-2023-23602)](https://bugzil.la/1800890)
- Web platform: [Import maps for workers request](https://github.com/web-platform-tests/interop/issues/715), [import maps in all modern browsers](https://web.dev/blog/import-maps-in-all-modern-browsers)
- three.js: [Installation manual](https://threejs.org/manual/en/installation)
- GitHub: [COOP and COEP headers on Pages discussion](https://github.com/orgs/community/discussions/13309)
- Railway: [SSE vs WebSockets](https://railway.com/guides/sse-vs-websockets), [Pricing plans](https://docs.railway.com/pricing/plans.md)
- ws: [npm package](https://www.npmjs.com/package/ws)
- Gabriel Gambetta: [Client-side prediction and server reconciliation](https://gabrielgambetta.com/client-side-prediction-server-reconciliation.html), [Entity interpolation](https://gabrielgambetta.com/entity-interpolation.html)
- Gaffer on Games: [Snapshot interpolation](https://gafferongames.com/post/snapshot_interpolation), [Snapshot compression](https://www.gafferongames.com/post/snapshot_compression/)
- Valve Developer Community: [Interpolation](https://developer.valvesoftware.com/wiki/Interpolation)
- obscenity: [README](https://unpkg.com/obscenity@0.4.3/README.md)
