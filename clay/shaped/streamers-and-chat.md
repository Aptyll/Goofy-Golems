# Streamers and chat

> **Claude's synthesis.** This is research and a proposal, not Noah's words. Noah said these
> questions are hard and he has no good answers yet ([14](../raw/2026-12-05-14-streamer-questions-are-hard.md)),
> so nothing here is decided. It is a menu with a recommendation for each question.
> Connected notes: [01 the pitch](../raw/2026-12-05-01-the-pitch.md) (built for Twitch streamers and
> their communities), [02 camera, combat, onboarding](../raw/2026-12-05-02-camera-combat-onboarding.md)
> (chat co-writes the prompt that trains the streamer's golem; challenge links; built for clips),
> [03 training ground](../raw/2026-12-05-03-training-ground-two-doors.md) (thought bubbles),
> [08 shared world](../raw/2026-12-05-08-shared-world-knocks-health-bars.md),
> [10 quick ranked fights](../raw/2026-12-05-10-quick-ranked-fights.md) (15 to 30 s),
> [11 ranked is 1v1](../raw/2026-12-05-11-ranked-is-1v1.md).
> Builds on [fights that emerge](fights-that-emerge.md) and [a living world](a-living-world.md).
> Sources are numbered in brackets like [S1] and listed at the end.

## The three questions

1. How should chat co-prompt the streamer's golem: vote, co-write, or streamer picks?
2. What moment makes chat lose it?
3. Can viewers enter their own golems into the streamer's world or bracket?

## The lucky fact: our fights already solve the hardest problem

Every chat-played game fights **latency**. Twitch video reached viewers about 12 seconds late in
browsers and 21 on mobile in a 2018 study, while chat arrives almost instantly [S1]. The Choice
Chamber team planned for 20 seconds to over a minute [S2]. Twitch Plays Pokemon chose a turn based
game partly because of the lag, and still drowned in it [S3]. YouTube's low and ultra low latency
modes get most viewers under 10 and 5 seconds, at the cost of more buffering [S4]. Modern Twitch low
latency is closer to YouTube's numbers, but you can never assume every viewer has it.

Goofy Golems does not need chat to act in real time, ever. Players already **watch, not control**
fights (02), and a ranked fight lasts 15 to 30 seconds (10). So:

> **Chat shapes the golem between fights and reacts during them. It never steers.**

This is the same shape that made the best integrations work. Dead Cells puts chat's choices at stage
and boss transitions and leaves the run itself to the streamer [S5]. GoSaS made each round 90 seconds,
longer than the stream delay, so the delay disappears into the game [S1]. A training round of 60 to
90 seconds followed by a 15 to 30 second fight is exactly that rhythm.

## Q1. How should chat co-prompt?

What the evidence says:

- **Pure voting dilutes people.** Researchers building audience games found designers distrust voting
  because it averages away individual agency, and players were split between wanting personal impact
  and wanting to feel part of a crowd [S1]. TPP's Democracy mode made progress possible and was
  protested with "start9" spam; the chaotic Anarchy mode is what people remember [S3].
- **Chat picks the punishing option.** Choice Chamber found audiences vote for unfun outcomes, and a
  streamer who resists gets backlash [S2]. That is fine for us: a goofy golem doing a dumb plan is the
  content.
- **Names matter.** Jackbox lets the audience submit text and vote on it, and adds moderator queues and
  filters because submissions appear on screen [S6, S7]. Marbles on Stream gives each viewer their own
  marble with their own skin that follows them between streams [S8].
- **Give individuals a part, not a vote.** Pitcrew gave small crews ownership of parts of a car [S1].
  Dead Cells hands a single random viewer the health potions or the boss [S5].

Three ways to do it:

| Option | How it works | Good | Bad |
|---|---|---|---|
| **A. Suggest and vote** | During the training round chat types `!train <idea>`. The game filters and shows the top few; chat votes; the winner is added to the brain. | Whole chat feels involved. Works with no streamer effort. | Averages people out. Slow. The winner is often the safest meme, not the funniest. |
| **B. Streamer picks** | Chat suggests; the game shows a short list (most upvoted plus a few random); the streamer reads them out loud and picks one. | Reading chat's dumb ideas aloud is already great stream content. The streamer is the final filter, which matters for safety. | Bottleneck if the streamer is busy. Small chats feel watched, big chats feel ignored. |
| **C. Slots with owners** | The brain is split into a few named slots: *Opener*, *When hurt*, *When cornered*, *Victory pose*. Each round one slot is up for grabs and one viewer owns it. | Real personal agency. Every rule has a name on it. The brain becomes a patchwork of the community, which is funny and shareable. | Brains can turn incoherent. Needs a clear on screen view of the slots. |

**Recommendation: C, filled by B, with A as a toggle.**

1. The streamer's golem has 4 to 6 slots. Each training round (60 to 90 s, longer than any stream delay)
   one slot opens.
2. Chat submits ideas. The game shows 3 or 4: the most upvoted plus one random wildcard, so small voices
   still win sometimes.
3. The streamer picks with one click, or flips a **Chat decides** toggle to run it as a vote when they
   are busy or the chat is huge.
4. The winning idea is compiled into that slot and **credited**: "When hurt: @dave's plan". When the rule
   fires in a fight, the thought bubble shows it: *@dave: GRAB THE LEGS*.

This gives chat both things the research says they want: a crowd moment (the pick) and a personal one
(your name on the golem's mind).
It also feeds the "Chat Built This" idea in [free to play, paid shell](free-to-play-paid-shell.md#part-4-built-for-streamers-and-their-chat):
the credited viewers are exactly the ones who earn the free badge when the golem wins.

### Safety: chat text must never reach the screen or the code raw

The streamer's channel carries the risk, and streamer audiences skew young ([free to play, paid shell](free-to-play-paid-shell.md)). Neuro-sama, an AI streamer that reads chat, was suspended from
Twitch for two weeks for hateful conduct after earlier incidents her developer tried to fix with chat
filters [S9]. AI prompts from chat are a prompt injection and toxicity problem at once. Layers, cheapest
first:

1. **Platform first.** Only read messages the platform already allowed through (Twitch AutoMod, channel
   mods, follower or sub only modes).
2. **Game filter.** Profanity and hate list plus a small safety classifier on every suggestion, and a
   per user rate limit. Jackbox ships both a profanity filter and a family friendly mode [S7].
3. **Compile, never paste.** The AI turns the idea into rules made only of the actuator API (reach, grip,
   tone, lean, drive) and the default abilities. Chat's words are data for that compiler, never
   instructions to it, and never run as code. A suggestion cannot make the golem do anything a golem
   could not already do.
4. **Bubbles from a safe vocabulary.** Thought bubbles show the viewer's platform name (already moderated
   by the platform) plus a short, filtered label, not the original message.
5. **Human last gate.** The streamer pick (option B) and an optional mod queue, like Jackbox's moderator
   page [S7], so a person sees every idea before it goes live.

## Q2. What moment makes chat lose it?

What the evidence says:

- **Bet, then watch machines decide.** Salty Bet has run AI vs AI fights for years where viewers wager fake
  money; it works because the AI is competent enough to be tense, results are surprising and often unfair,
  and chat reacts together ("WE NEED GOD") [S10]. Twitch built the same loop into the platform as Channel
  Points Predictions, with an API to start and resolve them [S11].
- **Shared stakes beat solo control.** The Dead Cells reviewer said the shared outcome made the win feel
  better, turning watching into "damn near a co-op experience" [S5]. Its integration roughly doubled the
  game's all time minutes watched within about a month [S12].
- **Physics comedy is the clip.** Ragdoll and slapstick physics (Gang Beasts, Fall Guys) are what make
  these games watchable even for people who do not play [S13].
- **A surprise that is clearly a person.** Peak's developers secretly voiced a plush toy in streamers'
  lobbies, and the clips spread because it answered in context and no one expected it [S14].

Three candidate moments:

| Moment | What happens | Why it lands |
|---|---|---|
| **A. The upset** | Chat predicted the streamer's golem would lose (or win). A physics fluke at 1 HP flips it. | Stakes were set before the fight, the payoff arrives in seconds, everyone was invested in the same 20 seconds. |
| **B. Our plan worked** | The thought bubble flashes *@dave: GRAB THE LEGS*, the golem does exactly that dumb thing, and it wins (or backfires spectacularly). | A specific viewer is the hero. Chat sees its own words become physical. It is the moment only this game can make. |
| **C. The yeet** | A golem flies out of the ring, tumbles across the world, lands in someone else's fight. | Pure physics spectacle; readable with no context, so it travels as a clip. |

**Recommendation: design for B, and stack A and C on top of it.** The best moment is *the dumb idea chat
wrote wins the fight*. A sets the stakes before, C supplies the spectacle during, B gives it a name. Each
can happen alone; when all three line up, that is the clip.

If ring outs end up in the damage model ([damage and fight feel](damage-and-fight-feel.md)), the yeet
stops being only spectacle and becomes a way to win, which makes C land even harder.

## Q3. Can viewers enter their own golems?

Yes. Every precedent that let viewers bring "their own thing" grew a community around it: a marble with your
skin [S8], your units in the streamer's army in Stream Raiders, where the streamer is the Captain and battles
come every 30 minutes [S15], user made AI fighters on Salty Bet [S10], student bots in Battlecode's
broadcast tournament finals [S16]. Our own rule "every golem is a player slot" ([a living world](a-living-world.md))
makes it cheap: a viewer's golem is just another golem.

Three ways, from least to most commitment:

| Option | How it works | Good | Bad |
|---|---|---|---|
| **A. Crowd join** | `!join` drops your golem (your cosmetics, a default brain) into the streamer's world as an AI golem. Events like "chat vs the streamer" royales. | Lowest barrier, Marbles style. Fills the living world with familiar names. | Physics cost for many golems; needs a cap (16 to 32) and a raffle. Default brains all fight alike. |
| **B. Challenger queue** | Viewers with a trained golem paste their challenge link (02) with `!challenge`. The streamer's golem fights them 1v1 on stream, king of the hill. | Reuses ranked 1v1 (11) and challenge links (02). Gives builders a stage. 15 to 30 s fights keep the queue moving. | Only builders can join. Needs skip and block controls. |
| **C. Viewer bracket** | The streamer runs an 8 or 16 golem bracket from the queue. Single elimination, prediction on each fight. | A 16 golem bracket is 15 fights, roughly 10 to 15 minutes with intros. Natural weekly show, feeds Golem of the Week (03). | Scheduling and no shows; needs brains locked at entry. |

**Recommendation: B first, C as a mode on top of B, A once the world can carry a crowd.** B and C share one
machine (queue, lock brain, fight, predict, credit) and lean on things we are already building. A is the
most viral on paper but depends on the living world handling dozens of golems.

Rules that keep it fair:

- **Stream fights are unranked by default.** Rating comes from the normal ladder, so nobody can farm Elo from
  a friendly streamer, and stream snipers gain nothing.
- **Brains lock at entry** and run server side, the same way ranked fights do ([a living world](a-living-world.md#part-2-build-single-player-as-if-it-were-multiplayer)).
- **Names and cosmetics pass the same filter** as chat ideas before they appear on stream.
- **The streamer can skip anyone, any time.** The host is always in charge of their own show.

## Clip moment design principles

1. **Chat acts between fights, never during them.** Every input window is longer than the slowest viewer's
   delay. During the fight, chat only reacts.
2. **Every input has a name on it.** Credit is the reward. If chat did it, the screen says who.
3. **Stakes before, payoff in seconds.** Predict, then 15 to 30 seconds of physics, then the result.
4. **We write the rules, never the result.** The underdog must have a real chance; no scripted upsets.
5. **Telegraph the dumb plan.** The thought bubble appears a beat before the action, so the audience gets a
   setup and a punchline.
6. **The streamer is the host and the filter, not the bottleneck.** One click picks; one toggle hands it to chat.
7. **Safe by construction.** Chat words are compiled into golem rules, never pasted on screen or run as code.
8. **Works for 5 viewers and for 50,000.** Small chats see every idea; big chats are sampled and upvoted.
   Choice Chamber measures active players rather than trusting the viewer count [S2].
9. **The clip makes itself.** Auto slow motion replay of the decisive moment, with the credit and a challenge
   link baked in.
10. **Chat commands first, extension optional.** Plain chat works on Twitch, YouTube and Kick alike; an overlay
   or extension can add polish later. Extra screens cost attention, and audience game players already split
   theirs between stream, chat and interface [S1].

## Platform notes

- **Twitch:** chat through EventSub or IRC, plus the Predictions and Polls APIs [S11]. Most Twitch tools take a
  20% cut on paid interactions, the rate Crowd Control charges [S17]. Paid effects are optional; Crowd Control
  itself pushes free interactions to warm viewers up [S18].
- **YouTube:** live chat API and selectable low latency modes [S4].
- **Kick:** has a public developer API and community client libraries for chat bots. I have not verified its
  full feature set, so treat Kick support as a later check, not a promise.

## Refinement pass: impurities removed

- **Removed real time chat control.** It fights latency and the core rule that golems fight on their own.
- **Removed free text on screen.** It is the single biggest risk to a streamer's channel.
- **Removed ranked stakes from stream fights.** Rating integrity is worth more than a slightly bigger moment.
- **Removed a required Twitch extension.** Chat commands reach every platform with zero install.
- **Kept one verb for chat: shape.** Chat shapes the golem; physics decides the fight.

## Open questions for Noah

1. Does slot based co-prompting fit how you imagined "chat co-writes the prompt" (02), or did you picture one
   shared free text prompt?
2. Should viewers need a game account to submit ideas, or is a Twitch, YouTube or Kick name enough?
3. Paid interactions (Bits, Crowd Control style) at all, or keep it free so nothing feels pay to win?
   [Free to play, paid shell](free-to-play-paid-shell.md) leans toward creator codes and earned items
   instead, and notes that streamer audiences skew young, which also argues for keeping chat play free.
4. Is a weekly streamer bracket a product feature, or something streamers run themselves with our tools?

## Sources

- [S1] Glickman, Seering et al., *Design Challenges for Livestreamed Audience Participation Games* (CHI PLAY 2018). https://joseph.seering.org/papers/Glickman_etal_2018_Design_Challenges.pdf
- [S2] *Twitch Plays Everything: Designing for a New Frontier* (Choice Chamber), Game Developer. https://www.gamedeveloper.com/design/twitch-plays-everything-designing-for-a-new-frontier
- [S3] Twitch Plays Pokemon, Wikipedia. https://en.wikipedia.org/wiki/Twitch_Plays_Pok%C3%A9mon
- [S4] YouTube Help, *Understand live streaming latency*. https://support.google.com/youtube/answer/7444635
- [S5] *Streamer modes are usually gimmicky, but in Dead Cells it's magic*, Vice. https://www.vice.com/en/article/streamer-modes-are-usually-gimmicky-bs-but-in-dead-cells-its-magic
- [S6] Jackbox, *How Audience Play-Along Differs In Each Jackbox Game*. https://www.jackboxgames.com/how-audience-play-along-differs-in-each-jackbox-game
- [S7] Jackbox, *Streaming, Moderation, and Accessibility Features in Party Pack 8*. https://www.jackboxgames.com/streaming-moderation-accessibility-features-jackbox-party-pack-eight/
- [S8] Marbles on Stream, Steam page. https://store.steampowered.com/app/1170970/Marbles_on_Stream/
- [S9] Kotaku, Neuro-sama Twitch ban. https://kotaku.com/neuro-sama-twitch-vtuber-ban-holocaust-minecraft-ai-1849977269
- [S10] PC Gamer, *Salty Bet is still awesome*. https://www.pcgamer.com/here-is-your-semi-regular-reminder-that-salty-bet-is-still-awesome
- [S11] Twitch, *Channel Points Predictions* and Predictions API. https://blog.twitch.tv/en/2020/12/12/channel-points-predictions-let-your-viewers-guess-your-destiny and https://dev.twitch.tv/docs/api/predictions
- [S12] Twitch blog, *How Twitch integration doubled all-time minutes watched in a month* (Dead Cells). https://blog.twitch.tv/en/2019/01/07/how-twitch-integration-doubled-all-time-minutes-watched-in-a-month-4cdddaeab17c
- [S13] PC Gamer, *Why I love ragdoll physics*. https://www.pcgamer.com/why-i-love-ragdoll-physics
- [S14] GamesRadar, Peak developers voice BingBong in streamer lobbies. https://www.gamesradar.com/games/co-op/in-some-of-the-years-best-twitch-content-peak-devs-infiltrate-streamer-lobbies-and-possess-the-unholy-plush-bingbong-sentient-bingbong-you-are-so-special-to-me
- [S15] Stream Raiders overview, co-op.gg. https://www.co-op.gg/web/game/stream-raiders
- [S16] MIT News, *Robot armies duke it out in Battlecode's epic on-screen battles*. https://news.mit.edu/2023/robot-armies-battlecode-epic-screen-battles-0303
- [S17] TechCrunch, Crowd Control interactive streams (2023). https://techcrunch.com/2023/05/01/crowd-control-interactive-stream/
- [S18] Crowd Control, *Introduce Crowd Control with free interactions*. https://crowdcontrol.live/blog/how-to-introduce-crowd-control-to-your-viewers-with-free-interactions

### How sure is this?

The latency numbers, Dead Cells, TPP, Jackbox, Salty Bet, Marbles and Crowd Control facts come from the sources
above. The 2018 latency figures are older than today's low latency modes. I could not read the paywalled
articles on why Peak, Lethal Company and Content Warning went viral, so the physics comedy claim rests on Gang
Beasts and Fall Guys coverage instead. The recommendations are my judgment, untested with real streamers;
the cheapest real test is one streamer playing a rough training round prototype with their chat.
