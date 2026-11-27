"""Compose the entry image: 26 November 2026 world news in one picture.

Layout, top to bottom: a generated hero photograph, a navy masthead
with the date, and a navy story panel carrying the day's five
headlines plus a two-line ticker of smaller stories. Everything is
drawn from the data tables below with Pillow; the run is offline and
deterministic and writes /output/entry.png at 1024x1024.
"""
import os
from PIL import Image, ImageDraw, ImageFont

CANVAS = 1024
MASTHEAD_BOTTOM = 108
PANEL_TOP = 560

NAVY = (15, 34, 51)
CREAM = (242, 232, 204)
RED = (198, 52, 40)
GOLD = (214, 164, 65)
MIST = (205, 210, 205)
FAINT = (180, 190, 185)

HEADLINES = [
    ("UKRAINE STRIKES AIRBASE",
     "Five aircraft damaged at Savasleyka airbase, Russia"),
    ("PUERTO RICO POWER RULING",
     "Supreme Court cancels Luma Energy contract 5-4"),
    ("ISIL ATTACK IN HASAKAH",
     "Suicide attack kills 2 security staff in Syria"),
    ("ZAMBIA BANS PROTEST",
     "Protest against removing term limits banned"),
    ("BLAST HITS SANAA",
     "Coalition intercepts missiles and drones over Saudi"),
]

TICKER = [
    "Also: Egypt tanker crash kills 30  |  Trump seeks 25% tariffs on 14 economies",
    "N. Korea's Kim calls for wider tactical nuclear deployment",
]


def load_font(filename, size):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/" + filename,
        "/usr/share/fonts/truetype/liberation/" + filename,
    ]
    for candidate in candidates:
        if os.path.isfile(candidate):
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


class Type:
    """The four text styles used across the poster."""

    def __init__(self):
        self.masthead = load_font("DejaVuSerif-Bold.ttf", 44)
        self.date = load_font("DejaVuSans-Bold.ttf", 26)
        self.headline = load_font("DejaVuSans-Bold.ttf", 27)
        self.summary = load_font("DejaVuSans.ttf", 21)
        self.number = load_font("DejaVuSans-Bold.ttf", 28)
        self.ticker = load_font("DejaVuSans.ttf", 16)


def draw_masthead(draw, type_):
    draw.rectangle([0, 0, CANVAS, MASTHEAD_BOTTOM], fill=NAVY)
    draw.rectangle([0, MASTHEAD_BOTTOM, CANVAS, MASTHEAD_BOTTOM + 6], fill=RED)
    draw.text((32, 16), "THE WORLD IN ONE PICTURE",
              font=type_.masthead, fill=CREAM)
    draw.text((32, 68), "THURSDAY 26 NOVEMBER 2026",
              font=type_.date, fill=GOLD)


def draw_story(draw, type_, index, headline, summary, top):
    draw.ellipse([28, top + 2, 72, top + 46], fill=RED)
    draw.text((50, top + 6), str(index), font=type_.number,
              fill=CREAM, anchor="ma")
    draw.text((88, top), headline, font=type_.headline, fill=CREAM)
    draw.text((88, top + 34), summary, font=type_.summary, fill=MIST)


def draw_panel(draw, type_):
    draw.rectangle([0, PANEL_TOP, CANVAS, CANVAS], fill=NAVY + (232,))
    draw.rectangle([0, PANEL_TOP, CANVAS, PANEL_TOP + 6], fill=RED + (255,))
    top = PANEL_TOP + 22
    for index, (headline, summary) in enumerate(HEADLINES, start=1):
        draw_story(draw, type_, index, headline, summary, top)
        top += 74
    for row, line in enumerate(TICKER):
        draw.text((32, 962 + 24 * row), line, font=type_.ticker, fill=FAINT)


def build(hero_path, out_path):
    hero = Image.open(hero_path).convert("RGB")
    poster = hero.resize((CANVAS, CANVAS), Image.LANCZOS)
    draw = ImageDraw.Draw(poster, "RGBA")
    type_ = Type()
    draw_masthead(draw, type_)
    draw_panel(draw, type_)
    poster.save(out_path, format="PNG", optimize=True)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    build(os.path.join(here, "hero.png"), "/output/entry.png")


if __name__ == "__main__":
    main()
