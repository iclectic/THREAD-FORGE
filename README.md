# Thread Forge

**An agent skill for turning an article into an X thread worth sharing.**

Give your agent an article, blog post, or talk transcript. Get a numbered thread in your voice and matching quote cards you can attach as you post.

[Sample article](examples/article.md) · [Paste-ready thread](examples/thread.md) · [Portrait card](examples/cards/tweet-05.png) · [MIT licence](LICENSE)

<a href="examples/cards/tweet-03.png"><img src="examples/cards/tweet-03.png" width="46%" alt="Keep the caveat next to the claim. Credit to Thread Forge, post 3."></a>
<a href="examples/cards/tweet-04.png"><img src="examples/cards/tweet-04.png" width="46%" alt="Match the writer's rhythm. Keep the source's claims. Credit to Thread Forge, post 4."></a>

## Try it with an article

Open the repo in a coding agent. Ask it to follow [SKILL.md](SKILL.md), or place the entire folder in your agent's skills directory for repeated use. On GitHub, use **Code** to clone the repo or download it as a ZIP.

Install Python 3.9+, librsvg, and DejaVu Sans Mono for PNG rendering. On Debian or Ubuntu, use `sudo apt install python3 librsvg2-bin fonts-dejavu-core fonts-dejavu-mono`. On macOS with Homebrew, use `brew install python librsvg` and `brew install --cask font-dejavu`. Rendering uses local fonts and SVGs and needs no API key.

With the repo open in your agent, try this prompt.

> Use Thread Forge on `examples/article.md`. Use the default voice and save the numbered thread and dark square cards to `output/`.

Replace the sample file with pasted text, a path, or an article URL. Add two or three of your own posts to match your voice. You’ll get `output/thread.md` and a `output/cards/` folder. Each PNG’s filename tells you which post it belongs with.

## How the sample was made

[Every post has a job](examples/article.md) is the original article behind the [seven-post thread](examples/thread.md). The cards show three excerpts from that thread. The sample mixes layouts to show the options.

| Post | Card | Layout |
| --- | --- | --- |
| 3 | [Keep the caveat next to the claim.](examples/cards/tweet-03.png) | Light square |
| 4 | [Match the writer's rhythm. Keep the source's claims.](examples/cards/tweet-04.png) | Dark square |
| 5 | [Write the thread first. Then pick the card lines.](examples/cards/tweet-05.png) | Dark portrait |

To recreate the sample PNGs locally from the [card manifest](examples/cards.json), run this from the repo root.

```sh
python3 scripts/render_cards.py examples/cards.json --out-dir output/cards
```

The [thread craft](references/thread-craft.md), [voice](references/voice.md), and [card design](references/card-design.md) guides define the writing and design decisions your agent follows. Edit the JSON manifest and rerun the renderer to change a card.
