#!/usr/bin/env python3
"""Render entry.png for news-image-20261126.

One newspaper front page that sums up the world news of Thursday
26 November 2026. Everything is drawn with Pillow primitives and text,
so the page is deterministic: running this script twice gives the
identical file. No network access, no photos, no downloaded assets.

Usage: python3 draw.py   ->   writes entry.png (1024 x 1024, < 1 MiB)

The facts on the page were checked against Reuters reporting on
26 November 2026 (World News Summary; tariff story via Kitco /
Longbridge / EuropeSays): the U.S. tariff proposal covering 14 trading
partners; the Cairo ring-road tanker fire; the Houthi claims against
Saudi targets; the Ukrainian strike on Savasleyka airbase; the Gaza
strike that killed a Hamas security chief; and the four short items in
the footer strip.
"""

from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
MARGIN = 36
RIGHT = PAGE - MARGIN

# palette
PAPER = (247, 243, 234)
CARD = (255, 255, 255)
INK = (26, 26, 26)
BODY = (60, 60, 60)
RULE = (200, 192, 175)
DARK = (20, 33, 61)
DARK2 = (28, 48, 88)
CRIMSON = (178, 34, 34)
GOLD = (232, 163, 23)
AQUA = (18, 122, 110)
OLIVE = (110, 90, 20)
WHITE = (255, 255, 255)
FAINT = (90, 110, 150)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SANS_B = FONT_DIR + "DejaVuSans-Bold.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"
SERIF_B = FONT_DIR + "DejaVuSerif-Bold.ttf"


def face(path, size):
    """Load a truetype face at the requested point size."""
    return ImageFont.truetype(path, size)


def split_lines(canvas, text, fnt, width):
    """Greedy word wrap: returns the lines that fit inside `width`."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = (current + " " + word).strip()
        if canvas.textlength(trial, font=fnt) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def block(canvas, text, fnt, x, y, width, colour=INK, gap=None):
    """Draw a wrapped paragraph starting at (x, y); return the y below it."""
    step = gap if gap is not None else int(fnt.size * 1.28)
    for line in split_lines(canvas, text, fnt, width):
        canvas.text((x, y), line, font=fnt, fill=colour)
        y += step
    return y


def card(canvas, x, y, w, h, accent):
    """A white panel with a coloured spine on its left edge."""
    canvas.rectangle([x, y, x + w, y + h], fill=CARD, outline=RULE, width=2)
    canvas.rectangle([x, y, x + 8, y + h], fill=accent)


canvas_img = Image.new("RGB", (PAGE, PAGE), PAPER)
pen = ImageDraw.Draw(canvas_img)

# ---- masthead ----
pen.rectangle([0, 0, PAGE, 148], fill=DARK)
pen.rectangle([0, 148, PAGE, 154], fill=GOLD)
pen.text((MARGIN, 26), "THE WORLD IN ONE DAY", font=face(SANS_B, 46), fill=WHITE)
pen.text((MARGIN, 96), "THURSDAY  ·  26 NOVEMBER 2026", font=face(SANS_B, 30), fill=GOLD)
for i, word in enumerate(("ONE DAY.", "ONE PAGE.", "ONE IMAGE.")):
    shade = GOLD if i == 2 else WHITE
    pen.text((RIGHT, 34 + i * 30), word, font=face(SANS_B, 20), fill=shade, anchor="ra")

# ---- lead story: the tariff proposal ----
lead_x, lead_y, lead_w, lead_h = MARGIN, 164, 952, 258
pen.rectangle([lead_x, lead_y, lead_x + lead_w, lead_y + lead_h],
              fill=CARD, outline=RULE, width=2)
pen.rectangle([lead_x, lead_y, lead_x + lead_w, lead_y + 8], fill=CRIMSON)
pen.text((lead_x + 24, lead_y + 22), "LEAD  ·  TRADE  ·  WASHINGTON",
         font=face(SANS_B, 22), fill=CRIMSON)
pen.text((lead_x + 24, lead_y + 52), "Trump's tariff salvo hits",
         font=face(SERIF_B, 40), fill=INK)
pen.text((lead_x + 24, lead_y + 98), "14 economies at once",
         font=face(SERIF_B, 40), fill=INK)
block(pen,
      "The U.S. proposes new tariffs on 14 trading partners after a "
      "Section 301 probe into excess factory capacity. China faces 20%, "
      "rising to 40% if talks fail; the EU 15-20%.",
      face(SANS, 22), lead_x + 24, lead_y + 152, 620, colour=BODY, gap=27)

# small bar chart on the right of the lead panel
chart_cx, chart_cy = lead_x + 800, lead_y + 150
for off, tall, shade in ((-66, 46, DARK2), (-16, 74, CRIMSON), (34, 58, AQUA)):
    pen.rectangle([chart_cx + off, chart_cy + 60 - tall,
                   chart_cx + off + 34, chart_cy + 60], fill=shade)
pen.line([(chart_cx - 80, chart_cy + 60), (chart_cx + 86, chart_cy + 60)],
         fill=INK, width=4)
pen.text((chart_cx, chart_cy + 66), "CHINA 20%  ·  EU 15%",
         font=face(SANS_B, 18), fill=CRIMSON, anchor="ma")

# ---- the day in numbers ----
figures = [
    ("31", "killed in Cairo fuel tanker fire"),
    ("14", "economies hit by U.S. tariffs"),
    ("5", "warplanes damaged at Savasleyka"),
    ("19", "civilians killed in RSF drone strike"),
]
band_y, band_h = 434, 66
pen.rectangle([MARGIN, band_y, RIGHT, band_y + band_h], fill=DARK2)
for idx, (number, label) in enumerate(figures):
    cell_x = MARGIN + idx * 238
    pen.text((cell_x + 14, band_y + 6), number, font=face(SANS_B, 24), fill=GOLD)
    block(pen, label, face(SANS, 12), cell_x + 14, band_y + 36, 224,
          colour=WHITE, gap=15)
    if idx:
        pen.line([(cell_x, band_y + 8), (cell_x, band_y + band_h - 8)],
                 fill=FAINT, width=2)

# ---- four story panels in a 2 x 2 grid ----
stories = [
    ("CAIRO  ·  EGYPT", CRIMSON, "Fuel tanker fire kills",
     "31 on Cairo ring road",
     "A fuel tanker overturns and catches fire on Cairo's ring road at "
     "Warraq. At least 31 people are killed and about 21 injured, the "
     "health ministry says."),
    ("RIYADH  ·  YEMEN", DARK2, "Houthis claim strikes on",
     "Saudi ports and refinery",
     "The Houthis claim attacks on Saudi ports and the Ras Tanura "
     "refinery and Riyadh's financial district. Blasts hit Sanaa after "
     "air strikes near the airport."),
    ("UKRAINE", AQUA, "Ukraine hits Savasleyka",
     "airbase, 5 jets damaged",
     "Ukraine strikes the Savasleyka airbase, damaging 5 aircraft: 3 "
     "MiG-31s and 2 Su-34s. Russia hits Ukraine's energy grid."),
    ("GAZA", OLIVE, "Israeli strike kills",
     "Hamas security chief",
     "Mohammed Abu al-Ouf, Hamas internal security chief in northern "
     "Gaza, is killed in Gaza City with his wife and two children."),
]
grid_x, grid_y = MARGIN, 512
cell_w, cell_h, cell_gap = 466, 172, 16
for pos, (tag, accent, head_a, head_b, body) in enumerate(stories):
    px = grid_x + (pos % 2) * (cell_w + cell_gap)
    py = grid_y + (pos // 2) * (cell_h + cell_gap)
    card(pen, px, py, cell_w, cell_h, accent)
    pen.text((px + 26, py + 14), tag, font=face(SANS_B, 20), fill=accent)
    pen.text((px + 26, py + 40), head_a, font=face(SERIF_B, 27), fill=INK)
    pen.text((px + 26, py + 74), head_b, font=face(SERIF_B, 27), fill=INK)
    block(pen, body, face(SANS, 15), px + 26, py + 108, cell_w - 52,
          colour=BODY, gap=19)

# ---- footer strip: four more stories ----
strip_y = 880
pen.rectangle([MARGIN, strip_y, RIGHT, 988], fill=DARK)
pen.text((56, strip_y + 12), "ALSO ON 26 NOVEMBER",
         font=face(SANS_B, 20), fill=GOLD)
left_items = [
    "Shenzhou-24: first Pakistani in orbit, on Tiangong.",
    "AI sell-off deepens; Nasdaq nears bear market.",
]
right_items = [
    "Sudan: RSF drone strike kills 19 civilians in Blue Nile.",
    "Lebanon plans a second international airport next month.",
]
for row, item in enumerate(left_items):
    pen.text((56, strip_y + 44 + row * 26), "\u2022  " + item,
             font=face(SANS, 14), fill=WHITE)
for row, item in enumerate(right_items):
    pen.text((540, strip_y + 44 + row * 26), "\u2022  " + item,
             font=face(SANS, 14), fill=WHITE)

canvas_img.save("entry.png", optimize=True)
print("wrote entry.png", canvas_img.size)
