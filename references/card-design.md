# Card design

Choose the most useful standalone lines in the thread. Use the same wording on the post and card. Move a needed qualifier into the line before selecting it. Give exact quotes quotation marks and credit the original speaker. Credit a thread excerpt to the thread author or a supplied project name. Use a short, accurate credit such as `Thread excerpt` if the user's handle is unknown.

## Visual system

| Token | Light | Dark |
| --- | --- | --- |
| Background | `#F7F5EE` | `#18231D` |
| Main text | `#172118` | `#F8F6EE` |
| Footer text | `#4F5B50` | `#BDCABD` |
| Accent | `#CAEF55` | `#CAEF55` |
| Rules | `#CDD4C7` | `#46584B` |

Both foreground colours in each theme exceed the WCAG AA 4.5:1 contrast threshold for text on their background. The accent and rules are decorative.

- Use the same layout in both themes. The line sits in the main field in bold DejaVu Sans Mono. A small credit and matching post number sit below the footer rule.
- Use the **1080 × 1080** square as the default for X. The **1080 × 1350** portrait gives the same content more vertical room. Keep the text measure and margins consistent across sizes. Use one theme and size per thread unless the user asks to mix them.
- Prefer a short sentence that fits in two to five lines. The renderer wraps at word boundaries and steps down in size for longer lines. Supply an intentional line break with `\n` in JSON if it improves the read.
- Preview the final PNG at phone-feed size. Check that the line stays comfortably inside the frame, any fallback glyphs render, and the footer is legible. Use the exact card wording and meaningful credit as its X alt text.

## Render locally

Install Python 3.9+, `rsvg-convert` from librsvg, and DejaVu Sans Mono. Use [card-template.svg](../assets/card-template.svg) for light and [card-template-dark.svg](../assets/card-template-dark.svg) for dark. The script fills in dimensions, laid-out text, and credit before rasterizing. The templates use local fonts and vector shapes.

The manifest is an array with one entry per selected post. `tweet` is a unique integer from 1 to 999. `format` and `theme` default to `square` and `light`. Use `portrait` and `dark` to override them.

```json
[
  {
    "tweet": 3,
    "line": "Match the writer's rhythm. Keep the source's claims.",
    "attribution": "Thread Forge",
    "format": "square",
    "theme": "dark"
  }
]
```

```sh
python3 scripts/render_cards.py cards.json --out-dir cards
```

The entry above renders to `cards/tweet-03.png`. Use the filenames to match cards to the thread. Use a fresh output directory when rendering a different thread.
