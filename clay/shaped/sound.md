# Sound: computed like the motion

> **Claude's synthesis.** Interpretation and research, not Noah's words.
> Main source: [22 sound and identity](../raw/2026-12-05-22-sound-and-identity.md).
> Builds on [06 procedural means emergent](../raw/2026-12-05-06-procedural-means-emergent.md),
> [12 tech stack](../raw/2026-12-05-12-tech-stack.md),
> [14 streamer questions are hard](../raw/2026-12-05-14-streamer-questions-are-hard.md),
> [16 train two ways, gray golems](../raw/2026-12-05-16-train-two-ways-gray-golems.md) and
> [18 golem memory persists](../raw/2026-12-05-18-golem-memory-persists.md).
> Companion doc: [identity](identity.md).

## The idea in one line

> **We write the rules of the sound, never the sound.**

Fights are emergent, not animated (06). Sound should be the same: every bump, punch and fall makes
a sound computed from what actually happened in the physics, so no two clips sound alike and the
audio is never out of sync with the body.

## Three layers

| Layer | What it is | Why it matters |
|---|---|---|
| **Impacts** | Contacts from the physics engine turned into sound | The single biggest reason a clip "lands" |
| **Voices** | Gibberish blips when a golem shows a thought bubble | Personality, comedy, and the living world (08) |
| **Music and ambience** | Original, owned outright, adaptive to state | Streamer safety and mood |

## 1. Impacts: physics in, sound out

**The rule.** Every contact event already carries what we need: impulse (how hard), the two
materials, and the mass involved. Map them:

| Physics value | Sound parameter |
|---|---|
| Impulse | Loudness, plus brightness (harder hits open a filter) |
| Mass or size | Pitch (bigger is lower) |
| Material (clay, stone, wood, ground) | Which resonant frequencies ring, and how fast they decay |
| Contact position on screen | Stereo pan and distance fade |

**How to synthesize it.** Modal synthesis models an object as a few resonant frequencies that ring
and decay. Microsoft Research built exactly this for game impacts: model one recorded hit, then
synthesize endless variations in real time; with a small noise "residual" added, results were in
most cases "indistinguishable from recorded clips", using less memory than a pile of samples, and
it shipped in *Crackdown 2* ([Microsoft Research](https://www.microsoft.com/en-us/research/?p=186041)).
In Web Audio that is a few `OscillatorNode`s (or one short noise buffer through `BiquadFilterNode`
band passes) with `GainNode` envelopes. Cheap.

**Simplest first version.** [ZzFX](https://npmjs.com/package/zzfx) is a sound generator under 1 KB,
MIT licensed, where each sound is a list of 20 numbers; [jsfxr](https://www.Github.com/chr15m/jsfxr)
is a similar sfxr port under the Unlicense. One parameter list per material, with volume, pitch
and filter scaled by the impulse, is a day's work and fits "no external files". Upgrade to proper
modal synthesis later if it sounds too retro. *Synthesis, unverified: ZzFX's chiptune character may
clash with a clay look; test both against the winning art direction.*

**What makes a hit land on stream** (craft knowledge, partly sourced):

- **Layer every hit:** a sharp click (the transient), a body thump, and a short tail. Big hits add
  a low sub thump and a comic sweetener (a clay "splut" or a squeak) for launches.
- **Never the same twice:** small random pitch shifts on every play cut repetition, and stepping
  pitch up per hit makes combos feel longer ([Game Developer](https://gamedeveloper.com/audio/the-power-of-pitch-shifting)).
  Physics already varies the impulse; add about plus or minus one semitone on top.
- **Silence before the boom:** pair a tiny hit pause (hitstop) with a few milliseconds where other sounds duck, then the hit. Contrast is loudness.
- **Size equals sound:** loudness follows damage, so viewers *hear* who won the exchange.
- **The knock is a signature moment:** the soul light goes out (16), so the sound is a descending
  blip and a soft clay crumble; the relight on regen is a rising chime. Short, distinct, clippable.

**Budget.** Cap simultaneous impact voices (for example 24) and drop the quietest when over. Merge
contacts within a few milliseconds on the same pair into one sound, so a sliding golem does not
machine gun. *Numbers are starting guesses for a prototype.*

## 2. Voices: clay mumble

Animalese style speech plays a short blip per letter, sped up and pitched per character
([Nookipedia](https://nookipedia.com/wiki/Animalese)). Banjo style gibberish is the same family.
Both are Nintendo's and Rare's own sounds; the *technique* (text driven blips) is generic, the
*sound* must be ours.

**Proposal: every golem speaks in "clay mumble".**

- Thought bubbles (03, 08) already contain text. Each letter or syllable triggers a short blip, so
  bubbles speak themselves with no recordings and no voice actors.
- **The timbre is a clay vessel:** a hollow, breathy tone like blowing across a pottery jar or an
  ocarina (a clay instrument). That ties the voice to the material of the golem. Built from an
  oscillator plus noise through two band pass "formant" filters.
- **Each golem has its own voice**, seeded from its id: base pitch, speed and vowel color. Springbound's
  devlog does this with one looping tone, a per character pitch offset inside a 7 semitone range,
  a pitch slide at each new word, formant filters swinging between "ooo" and "aah", a low pass
  when the mouth closes, and light vibrato ([Springbound devlog](https://brycetown.substack.com/p/springbound-devlog-4-making-critters-talk)).
  Good recipe to borrow as principles.
- **The voice persists** with the golem record (18). Your golem sounds the same in every fight,
  and players will recognize famous golems by ear.
- **Punctuation shapes it:** "?" bends the last blip up, "!" makes it louder and faster, "..." trails off.
- **Safety bonus:** gibberish never says a word out loud, so chat written thoughts (14) cannot be
  heard as slurs. The text in the bubble still goes through the strict profanity filter.

## 3. Music and streamer safety

**The risk is real.** Twitch's guidelines say you may not include music you don't own in streams
or VODs; DMCA takedowns can bring 24 hour bans, three strikes can end a channel, and strikes stay
on the record ([Epidemic Sound summary of Twitch rules](https://www.epidemicsound.com/blog/twitch-streaming-and-music/)).
Big games ship toggles to mute licensed music for creators, like Fortnite's "Licensed Audio" option
under Creator Options ([Epic Games](https://www.epicgames.com/help/c-202300000001637/c-202300000001726/how-to-turn-off-licensed-audio-in-fortnite-a202300000010365))
and Guardians of the Galaxy's streamer mode ([GamesRadar](https://www.gamesradar.com/uk/guardians-of-the-galaxy-will-have-streamer-mode-that-turns-off-licensed-music/)).

**Rules for Goofy Golems:**

1. **No licensed music. Ever.** Every note is written by us, generated by the game, or bought with
   written rights that cover streaming and clips worldwide.
2. **Say so publicly:** a "streamer safe" line on the site and in the game's settings: all audio is
   owned by Goofy Golems and free to stream, clip and monetize.
3. **AI generated music:** hold off until rights are clear in writing; terms differ by service and
   change often. *Not legal advice; verify any service's terms before use.*
4. **Separate sliders:** master, effects, voices, music, UI. Many streamers play their own music,
   so music must turn off on its own without losing impacts.
5. **Adaptive by state:** a calm world bed while roaming, a light pulse on train pads (blue), a
   drum layer that fades in when a red fight starts. Web Audio supports synchronized intensity
   layers with equal power crossfades ([web.dev](https://web.dev/articles/webaudio-games)). If the
   music is generated by our own synth from rules, we own it completely and it fits "procedural".

## Mixing, ducking and loudness

- **Buses:** effects, voices, music and UI each into their own `GainNode`, all into a master gain,
  then a `DynamicsCompressorNode` as the last node before the output ([web.dev](https://web.dev/articles/webaudio-games),
  [MDN](https://developer.mozilla.org/en-US/docs/Web/API/DynamicsCompressorNode)). The compressor
  stops a pile up of hits from clipping.
- **Ducking:** the Web Audio compressor has no sidechain input, so duck with events instead: when a
  big hit or a voice plays, ramp the music bus down with `setTargetAtTime` and back up after.
  *Synthesis; a common pattern, not from a single source.*
- **Stream friendly by default:** streamers talk over the game. Keep the default game volume
  moderate, cap peaks with the limiter, avoid harsh high frequencies, and never ship a sudden loud
  sound. Test the mix on a real stream with a voice on top.
- **Space:** pan by screen position and fade with distance from the camera; offscreen golems fade
  out. A `PannerNode` is available for full 3D if needed ([web.dev](https://web.dev/articles/webaudio-games)).

## Browser facts (feasibility)

- **Vanilla JS works:** everything above is built into the Web Audio API, no library needed (12).
- **Autoplay:** the audio context stays suspended until the player interacts; calling `resume()`
  from a click or key press starts it ([Chrome Developers](https://developer.chrome.com/blog/web-audio-autoplay)).
  The world as landing page already plans its first click for this ([the world is the landing page](the-world-is-the-landing-page.md)).
- **Background tabs:** pause or quiet audio when the tab is hidden (Page Visibility API) ([web.dev](https://web.dev/articles/webaudio-games)).

## The sonic logo

The audio twin of the face mark: about one second, used in trailers, stream alerts, Discord joins
and the game's start. Proposal: a soft clay thunk (the golem lands), then two clay mumble blips
rising ("hup hoo?"), then the eyes light. Made with the in game synth, so it is also an asset of
the game (22).

## Impurities removed

| Impurity | Why | Replaced by |
|---|---|---|
| A library of recorded hit samples | Repeats, drifts from physics, heavy | Impacts computed from impulse, mass and material |
| Voice acting or text to speech | Cost, words can offend, breaks the goofy tone | Clay mumble blips from bubble text |
| Licensed or unclear music | DMCA risk for every streamer | Original, owned or rule generated music only |
| One volume slider | Streamers lose impacts when muting music | Five buses with their own sliders |
| Loud by default | Blasts viewers over the streamer's voice | Limiter, moderate default, ducking |
| Copying Animalese's sound | Nintendo's identity | Our own clay vessel timbre, same general technique |

## Recommendations

1. **Week one (Saturday demo):** two or three impact sounds from ZzFX style parameters, scaled by
   impulse, with random pitch. That covers the "one or two hit sounds" in the
   [milestone plan](first-milestone-saturday.md) and proves the physics to sound pipe.
2. **Next:** the knock and relight signature sounds, then clay mumble voices for thought bubbles,
   with each golem's voice saved in its record.
3. **Then:** buses, sliders, ducking and a limiter, before any public stream.
4. **Music last,** original and adaptive, plus the public "streamer safe" statement.
5. **Sonic logo** once the face mark is final, so they launch together.

## Asset checklist

- [ ] Material table: clay, stone, wood, ground (frequencies, decay, filter)
- [ ] Impact recipe: click plus thump plus tail, scaled by impulse
- [ ] Signature sounds: knock (soul out), relight (regen), fight start, fight win
- [ ] Clay mumble voice synth with per golem seed (pitch, speed, vowel color)
- [ ] Mixer: five buses, compressor or limiter, event ducking
- [ ] Settings: five sliders and a music off toggle
- [ ] Ambient world bed; train pad hum; fight drum layer
- [ ] Sonic logo (about 1 s)
- [ ] "Streamer safe audio" statement on site and in settings

## Open questions for Noah

1. Should the game have **music at all** in the first public build, or only world ambience and
   impacts (simplest and safest)?
2. Do you like the **clay vessel / ocarina** voice idea, or prefer something rougher, like stone
   grumbles?
3. Who makes the music later: you, a hired composer with full rights, or rule generated by the game?
4. Should players be able to **tune their golem's voice** as a cosmetic (pitch, speed), maybe a
   store item (13)?
5. Retro chiptune flavor (ZzFX) or soft physical sounds? This probably follows the art direction.

## Sources

- [Microsoft Research: sound synthesis for impact sounds in video games](https://www.microsoft.com/en-us/research/?p=186041)
- [ZzFX on npm](https://npmjs.com/package/zzfx), [jsfxr on GitHub](https://www.Github.com/chr15m/jsfxr)
- [Game Developer: the power of pitch shifting](https://gamedeveloper.com/audio/the-power-of-pitch-shifting)
- [Nookipedia: Animalese](https://nookipedia.com/wiki/Animalese)
- [Springbound devlog 4: making critters talk](https://brycetown.substack.com/p/springbound-devlog-4-making-critters-talk)
- [Epidemic Sound: Twitch streaming and music](https://www.epidemicsound.com/blog/twitch-streaming-and-music/)
- [Epic Games: turning off licensed audio in Fortnite](https://www.epicgames.com/help/c-202300000001637/c-202300000001726/how-to-turn-off-licensed-audio-in-fortnite-a202300000010365)
- [GamesRadar: Guardians of the Galaxy streamer mode](https://www.gamesradar.com/uk/guardians-of-the-galaxy-will-have-streamer-mode-that-turns-off-licensed-music/)
- [web.dev: developing game audio with the Web Audio API](https://web.dev/articles/webaudio-games)
- [MDN: DynamicsCompressorNode](https://developer.mozilla.org/en-US/docs/Web/API/DynamicsCompressorNode)
- [Chrome Developers: Web Audio, autoplay policy and games](https://developer.chrome.com/blog/web-audio-autoplay)
