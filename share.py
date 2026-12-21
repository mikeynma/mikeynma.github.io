#!/usr/bin/env python3
"""Draw the 1200x630 pictures a link to the hub shows (og:image): share.png for the front page,
share-next.png and share-spectrum.png for its two sections, from the games' own shots in the *-site
folders (catalogue.json). Rerun when the games on them change, and look at the result."""
import json
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = Path(__file__).resolve().parent
SITES = Path(os.environ.get("NEXT_GAMES", Path.home() / "www/next-games"))
SHOTS = {g["name"]: g["shot"] for g in json.loads((HERE / "catalogue.json").read_text())}
CARDS = {
    "share": (("Free games", "for the", "Spectrum"), "ZX Spectrum Next, 48K and 128K",
              ["Hex Appeal", "INKWRIGHT", "Shardstorm", "Quazadroid", "The Affairs of Wizards", "PILOT TONE"]),
    "share-next": (("Free games", "for the ZX", "Spectrum Next"), "Written from scratch in Z80",
                   ["Hex Appeal", "Quazadroid", "The Affairs of Wizards", "Down and Back Again", "The Unsung", "Stargosy"]),
    "share-spectrum": (("Free games", "for the classic", "Spectrum"), "48K and 128K, on tape",
                       ["INKWRIGHT", "Shardstorm", "PILOT TONE", "PRISM", "Borders & Loaders", "Spectrum Sound Lab"]),
}
W, H = 1200, 630


def font(weight, size):
    return ImageFont.truetype(str(HERE / f"fonts/geist-{weight}.woff2"), size)


for name, (lines, under, games) in CARDS.items():
    img = Image.new("RGB", (W, H), "#09090b")
    d = ImageDraw.Draw(img)
    cw, ch, gap = 300, 202, 8            # two across, three down, to the edges
    for i, g in enumerate(games):
        path, _, rest = SHOTS[g].partition("/")
        shot = ImageOps.fit(Image.open(SITES / f"{path}-site" / rest).convert("RGB"), (cw, ch), Image.LANCZOS, centering=(0.5, 0))
        img.paste(shot, (W - 2 * cw - gap + (i % 2) * (cw + gap), 4 + (i // 2) * (ch + gap)))
    for i, c in enumerate(("#e5262b", "#f5d10a", "#1fae3d", "#19b5e6")):    # the Spectrum's stripes
        x = 56 + i * 26
        d.polygon([(x + 18, 120), (x + 44, 120), (x + 26, 160), (x, 160)], fill=c)
    y = 196
    for line in lines:
        d.text((56, y), line, font=font(600, 66), fill="#fafafa")
        y += 74
    d.text((56, y + 22), under, font=font(400, 30), fill="#a1a1aa")
    img.save(HERE / f"{name}.png", optimize=True)
    print(f"{name}.png")
