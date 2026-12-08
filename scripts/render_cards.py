#!/usr/bin/env python3
"""Fill local SVG templates and rasterize them with librsvg."""

import argparse
import json
import shutil
import subprocess
import tempfile
import unicodedata
from pathlib import Path
from string import Template
from xml.sax.saxutils import escape

ASSETS = Path(__file__).resolve().parents[1] / "assets"
HEIGHTS = {"square": 1080, "portrait": 1350}
THEMES = {"light": "card-template.svg", "dark": "card-template-dark.svg"}
TEXT_WIDTH = 872
FONT_SIZES = (66, 60, 54, 48)
MAX_LINES = 6


def columns(text):
    """Estimate monospace width, allowing two cells for wide glyphs."""
    return sum(
        2 if unicodedata.east_asian_width(char) in {"W", "F"} else 1
        for char in text
        if unicodedata.category(char) not in {"Mn", "Me", "Cf"}
    )


def wrap(line, limit):
    lines = []
    for paragraph in line.splitlines():
        current = ""
        for word in paragraph.split():
            if columns(word) > limit:
                return []
            candidate = f"{current} {word}" if current else word
            if columns(candidate) > limit:
                lines.append(current)
                current = word
            else:
                current = candidate
        if current:
            lines.append(current)
    return lines


def text_layout(line, height):
    for size in FONT_SIZES:
        # DejaVu Sans Mono uses a 0.602-em advance. Leave room for rounding.
        lines = wrap(line, int(TEXT_WIDTH / (size * 0.62)))
        if 0 < len(lines) <= MAX_LINES:
            spacing = round(size * 1.24)
            first_baseline = height // 2 + size // 3 - spacing * (len(lines) - 1) // 2
            spans = "\n".join(
                f'<tspan x="104" y="{first_baseline + index * spacing}">{escape(text)}</tspan>'
                for index, text in enumerate(lines)
            )
            return size, spans
    raise ValueError("line cannot fit inside the card; use a shorter excerpt")


def required_text(card, field):
    value = card.get(field)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a nonempty string")
    if any(
        (unicodedata.category(char) in {"Cc", "Cs"} and char not in "\t\n\r")
        or char in "\ufffe\uffff"
        for char in value
    ):
        raise ValueError(f"{field} contains an unsupported control character")
    return value.strip()


def build_svg(card):
    if not isinstance(card, dict):
        raise ValueError("card must be an object")
    tweet = card.get("tweet")
    if type(tweet) is not int or not 1 <= tweet <= 999:
        raise ValueError("tweet must be an integer from 1 to 999")

    line = required_text(card, "line")
    credit = " ".join(required_text(card, "attribution").split())
    if columns(credit) > 48:
        raise ValueError("attribution is too wide; use a shorter credit")

    card_format = card.get("format", "square")
    theme = card.get("theme", "light")
    if not isinstance(card_format, str) or card_format not in HEIGHTS:
        raise ValueError("format must be square or portrait")
    if not isinstance(theme, str) or theme not in THEMES:
        raise ValueError("theme must be light or dark")

    height = HEIGHTS[card_format]
    size, spans = text_layout(line, height)
    template = Template((ASSETS / THEMES[theme]).read_text(encoding="utf-8"))
    svg = template.substitute(
        height=height,
        frame_height=height - 96,
        footer_rule=height - 146,
        footer_baseline=height - 100,
        font_size=size,
        line_spans=spans,
        attribution=escape(credit),
        tweet=f"{tweet:02d}",
    )
    return f"tweet-{tweet:02d}.png", svg


def write_png(path, data):
    # Replace an existing card only after writing its complete replacement.
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        temp_path = Path(temp.name)
        try:
            temp.write(data)
            temp.close()
            temp_path.replace(path)
        finally:
            temp_path.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="JSON file containing card entries")
    parser.add_argument("--out-dir", type=Path, default=Path("cards"), help="PNG directory")
    args = parser.parse_args()

    renderer = shutil.which("rsvg-convert")
    if renderer is None:
        parser.exit(1, "render_cards: install librsvg so rsvg-convert is on PATH\n")

    try:
        cards = json.loads(args.manifest.read_text(encoding="utf-8"))
        if not isinstance(cards, list) or not cards:
            raise ValueError("manifest must be a nonempty array of card objects")

        svgs = {}
        for index, card in enumerate(cards, start=1):
            try:
                name, svg = build_svg(card)
                if name in svgs:
                    raise ValueError(f"duplicate tweet number {card['tweet']}")
                svgs[name] = svg
            except ValueError as error:
                raise ValueError(f"card {index}: {error}") from error

        pngs = {
            name: subprocess.run(
                [renderer, "--format=png"],
                input=svg.encode("utf-8"),
                capture_output=True,
                check=True,
            ).stdout
            for name, svg in svgs.items()
        }
        args.out_dir.mkdir(parents=True, exist_ok=True)
        for name, png in pngs.items():
            path = args.out_dir / name
            write_png(path, png)
            print(path)
    except subprocess.CalledProcessError as error:
        detail = error.stderr.decode(errors="replace").strip()
        parser.exit(1, f"render_cards: rsvg-convert failed: {detail}\n")
    except (OSError, ValueError) as error:
        parser.exit(1, f"render_cards: {error}\n")


if __name__ == "__main__":
    main()
