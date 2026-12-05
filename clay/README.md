# clay

Every golem starts as a lump of clay. So does every idea in this game.

This folder is the Goofy Golems design notebook. Ideas move through three stages,
the same way a golem gets made:

| Stage | Folder | What lives here | Who writes it |
|---|---|---|---|
| Raw | [`raw/`](raw/) | Noah's notes, research and thoughts, saved word for word | Noah (Claude only transcribes) |
| Shaped | [`shaped/`](shaped/) | Themes, design explorations, solutions, open questions, decision log | Claude and Noah, always citing raw notes |
| Fired | [`fired/`](fired/) | Settled, hardened docs: Vision, GDD, design principles, goals | Promoted from shaped once Noah agrees |
| Sketches | [`sketches/`](sketches/) | Playable concept art: one folder per visual direction, made from [the sketch prompt](shaped/visual-demo-prompt.md) | Claude, one thread per direction |

## Rules of the notebook

1. **Raw is sacred.** Notes in `raw/` are verbatim. Typos, run-ons and all. Nobody edits
   them after capture. If an idea changes, write a new raw note; the old one stays as history.
2. **One note per capture.** File name: `YYYY-MM-DD-NN-short-slug.md`, where `NN` is the
   order within the day. A small front matter block records author, time and source.
3. **Shaped work cites its clay.** Anything in `shaped/` points back to the raw notes it
   came from, so every design choice can be traced to the thought that started it.
4. **Synthesis is labeled.** Claude's interpretations never sit inside Noah's words.
5. **Firing is a decision.** A doc moves to `fired/` only when Noah says it is settled.
   Fired docs can still be cracked open and re-shaped later; the change goes in the decision log.

## Workflow

1. Noah types notes or research in the project chat.
2. Claude saves them to `raw/` exactly as written.
3. Periodically, Claude updates [`shaped/themes.md`](shaped/themes.md) and works through
   open questions with Noah.
4. Patterns that keep holding up become principles; principles and solutions become the
   Vision and GDD in `fired/`.
