"""Render five user-supplied palettes as a standalone PNG."""
import argparse
import json
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def main():
    parser = argparse.ArgumentParser(
        description="Render the five palettes in the input file as one PNG swatch sheet."
    )
    parser.add_argument(
        "palettes", type=Path,
        help="UTF-8 JSON file containing an array of five objects. "
             "Each object has a name and a colors array with one or more "
             "#RRGGBB values in display order.",
    )
    parser.add_argument("output", type=Path, help="Path for the output PNG")
    parser.add_argument("--latin-font", type=Path, help="Local Latin font file for HEX values")
    parser.add_argument("--name-font", type=Path, help="Local font file for palette names, including Chinese")
    args = parser.parse_args()
    choices = json.loads(args.palettes.read_text(encoding="utf-8"))
    if not isinstance(choices, list) or len(choices) != 5:
        parser.error("Provide exactly five palettes.")
    for row in choices:
        if not isinstance(row, dict) or not isinstance(row.get("name"), str) or not row["name"].strip():
            parser.error("Each palette needs a nonempty name.")
        colors = row.get("colors")
        if not isinstance(colors, list) or not colors or not all(
            isinstance(c, str) and re.fullmatch(r"#[0-9a-fA-F]{6}", c) for c in colors
        ):
            parser.error("Each palette needs one or more colors in #RRGGBB format.")

    fonts = Path(__file__).resolve().parent.parent / "assets/fonts/noto-sans-sc"
    caption = ImageFont.truetype(str(args.latin_font or fonts / "NotoSansSC-Regular.otf"), 22)
    title = ImageFont.truetype(str(args.name_font or fonts / "NotoSansSC-Bold.otf"), 32)
    letter = ImageFont.truetype(str(args.latin_font or fonts / "NotoSansSC-Bold.otf"), 24)
    pad, gutter, row_height = 45, 14, 132
    name_width = round(max(title.getlength(p["name"]) for p in choices)) + 58
    band_x = pad + name_width + 28
    band_width = max(950, max(len(row["colors"]) for row in choices) * 144)
    canvas = Image.new("RGB", (band_x + band_width + pad, 2 * pad + 5 * row_height - 24), "white")
    draw = ImageDraw.Draw(canvas)
    for row_index, row in enumerate(choices):
        y = pad + row_index * row_height
        option = "ABCDE"[row_index]
        draw.text((pad, y + 32), option, font=letter, fill="#62676A", anchor="lm")
        draw.text((pad + 44, y + 32), row["name"], font=title, fill="#272828", anchor="lm")
        color_count = len(row["colors"])
        tile_width = (band_width - (color_count - 1) * gutter) / color_count
        for column, color in enumerate(row["colors"]):
            x = round(band_x + column * (tile_width + gutter))
            bounds = (x, y, x + round(tile_width) - 1, y + 64)
            draw.rounded_rectangle(bounds, radius=6, fill=color)
            draw.text((x + tile_width / 2, y + 91), color.upper(),
                      font=caption, anchor="mm", fill="#373A3B")
    canvas.save(args.output, format="PNG", optimize=True)


if __name__ == "__main__":
    main()
