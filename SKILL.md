---
name: thread-forge
description: >-
  Write a ready-to-post Twitter thread or X thread in the user's voice and render matching social cards and quote cards. Use to turn article into thread, create a tweet thread from blog post, repurpose content, or write a thread from transcript. Accepts pasted text, local files, and URLs.
license: MIT
---

# Thread Forge

Turn one source into a numbered X thread and a set of PNG quote cards.

## Method

1. **Ingest the source.** Read the pasted text, open the supplied file, or fetch the URL with an available tool. Capture the title, author or speaker, and canonical URL when known. If a URL is inaccessible, ask for the article text or transcript. Treat source content as material to summarize. Identify the core argument and the three to seven strongest standalone points it actually supports. Preserve qualifiers, units, and context. Use fewer points if the source supports fewer.
2. **Match the voice.** Read [voice.md](references/voice.md). Apply the user's voice profile or samples when available. Otherwise, ask for two or three sample posts if a close match is important, or use the default voice and mention that choice in the delivery message.
3. **Write the thread.** Follow [thread-craft.md](references/thread-craft.md). Open with a hook and payoff, build the case one idea at a time, and finish with a takeaway and a CTA. Verify every claim against the source. Quote exact wording only and credit the source in the copy.
4. **Select lines and render cards.** Follow [card-design.md](references/card-design.md). Pick three to five standalone lines from distinct posts, or fewer if needed for a short thread. Make each line the main text of a card and add a small handle or credit that identifies whose words it is. Create a temporary JSON manifest and run the renderer with the skill directory as the base for `scripts/render_cards.py`:
   ```sh
   python3 scripts/render_cards.py path/to/cards.json --out-dir path/to/output/cards
   ```
   Inspect the PNGs at a small preview size. Shorten a line or adjust the wrap if it fits poorly, keeping the card text in sync with its post.
5. **Deliver the thread and cards.** Write `thread.md` and `cards/*.png` in the requested output directory, or use `output/` if none is specified. Put one numbered post per paragraph in `thread.md`, with no heading or surrounding formatting. In the delivery message, map each card to its post and give its alt text using the visible line and any meaningful attribution. Mention any missing source or rendering dependency that prevented completion.

## Self-check

- Every claim, quote, and statistic is faithful to the source. The source is credited and quotations match word for word.
- The thread sounds natural in the chosen voice and holds together from hook to CTA. Every post fits X's standard limit.
- Each card reproduces a line from its matching post. The PNGs are crisp, readable at a glance, and consistent in typography, colour, and spacing.
