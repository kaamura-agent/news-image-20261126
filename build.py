"""Sum up 26 November 2026 world news in one image.

Deterministic, offline: reads hero.png next to this file, overlays
exact headline text with Pillow, writes /output/entry.png (1024x1024).
No network, no randomness, no timestamps in the output.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NAVY = (15, 34, 51)
CREAM = (242, 232, 204)
RED = (198, 52, 40)
GOLD = (214, 164, 65)

STORIES = [
    ("1", "UKRAINE STRIKES AIRBASE",
     "Five aircraft damaged at Savasleyka airbase, Russia"),
    ("2", "PUERTO RICO POWER RULING",
     "Supreme Court cancels Luma Energy contract 5-4"),
    ("3", "ISIL ATTACK IN HASAKAH",
     "Suicide attack kills 2 security staff in Syria"),
    ("4", "ZAMBIA BANS PROTEST",
     "Protest against removing term limits banned"),
    ("5", "BLAST HITS SANAA",
     "Coalition intercepts missiles and drones over Saudi"),
]

FOOTER = ("Also: Egypt tanker crash kills 30  |  Trump seeks 25% "
          "tariffs on 14 economies")
FOOTER2 = "N. Korea's Kim calls for wider tactical nuclear deployment"


def font(name, size):
    for path in (
        f"/usr/share/fonts/truetype/dejavu/{name}",
        f"/usr/share/fonts/truetype/liberation/{name}",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    hero_path = os.path.join(here, "hero.png")
    if os.path.exists(hero_path):
        hero = Image.open(hero_path).convert("RGB")
    else:
        # Text-only mirror: hero.png travels as base64 in hero_data.py.
        import base64
        import io
        try:
            from hero_data import HERO_PNG_B64
        except ImportError:
            from hero_data_1 import HERO_PNG_B64_1
            from hero_data_2 import HERO_PNG_B64_2
            from hero_data_3 import HERO_PNG_B64_3
            HERO_PNG_B64 = HERO_PNG_B64_1 + HERO_PNG_B64_2 + HERO_PNG_B64_3
        hero = Image.open(io.BytesIO(base64.b64decode(HERO_PNG_B64))).convert("RGB")
    hero = hero.resize((W, H), Image.LANCZOS)
    img = hero.copy()
    draw = ImageDraw.Draw(img, "RGBA")

    # Header bar
    draw.rectangle([0, 0, W, 108], fill=NAVY + (255,))
    draw.rectangle([0, 108, W, 114], fill=RED + (255,))
    draw.text((32, 16), "THE WORLD IN ONE PICTURE",
              font=font("DejaVuSerif-Bold.ttf", 44), fill=CREAM)
    draw.text((32, 68), "THURSDAY 26 NOVEMBER 2026",
              font=font("DejaVuSans-Bold.ttf", 26), fill=GOLD)

    # Bottom story panel
    panel_top = 560
    draw.rectangle([0, panel_top, W, H], fill=NAVY + (232,))
    draw.rectangle([0, panel_top, W, panel_top + 6], fill=RED + (255,))
    y = panel_top + 22
    for num, title, summary in STORIES:
        # number circle
        draw.ellipse([28, y + 2, 72, y + 46], fill=RED + (255,))
        draw.text((50, y + 6), num, font=font("DejaVuSans-Bold.ttf", 28),
                  fill=CREAM, anchor="ma")
        draw.text((88, y), title, font=font("DejaVuSans-Bold.ttf", 27),
                  fill=CREAM)
        draw.text((88, y + 34), summary,
                  font=font("DejaVuSans.ttf", 21), fill=(205, 210, 205))
        y += 74

    draw.text((32, 962), FOOTER, font=font("DejaVuSans.ttf", 16),
              fill=(180, 190, 185))
    draw.text((32, 986), FOOTER2, font=font("DejaVuSans.ttf", 16),
              fill=(180, 190, 185))

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    img.save(os.path.join(out_dir, "entry.png"), format="PNG",
             optimize=True)


if __name__ == "__main__":
    main()
