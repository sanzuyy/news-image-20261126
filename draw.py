#!/usr/bin/env python3
"""Draw entry.png: a one-page newspaper front page summing up world news
of Thursday 26 November 2026. Pure Pillow vector drawing + text, so every
word stays crisp and legible. Run: python3 draw.py -> writes entry.png
(1024x1024, well under 1 MiB).

Stories verified by web search on 26 Nov 2026 (Reuters via Kitco /
Longbridge / EuropeSays, Reuters World News Summary, Daily Summary):
Trump administration proposes new tariffs on 14 trading partners after a
Section 301 probe; Cairo fuel tanker fire kills 31; Houthis claim strikes
on Saudi ports and the Ras Tanura refinery; Ukraine hits Savasleyka
airbase, damaging 5 warplanes; Israeli strike kills a Hamas security
chief in Gaza; plus the strip items (Shenzhou-24, AI sell-off, Sudan,
Lebanon airport).
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
NAVY = (20, 33, 61)
NAVY2 = (28, 48, 88)
RED = (178, 34, 34)
AMBER = (232, 163, 23)
TEAL = (18, 122, 110)
GREY = (60, 60, 60)
LINE = (200, 192, 175)

B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(d, text, f, x, y, max_w, fill=INK, leading=None):
    lh = leading or int(f.size * 1.28)
    for ln in wrap(d, text, f, max_w):
        d.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.rectangle([0, 0, W, 148], fill=NAVY)
d.rectangle([0, 148, W, 154], fill=AMBER)
d.text((36, 26), "THE WORLD IN ONE DAY", font=font(B, 46), fill=(255, 255, 255))
d.text((36, 96), "THURSDAY  ·  26 NOVEMBER 2026", font=font(B, 30), fill=AMBER)
d.text((W - 36, 34), "ONE DAY.", font=font(B, 20), fill=(255, 255, 255), anchor="ra")
d.text((W - 36, 64), "ONE PAGE.", font=font(B, 20), fill=(255, 255, 255), anchor="ra")
d.text((W - 36, 94), "ONE IMAGE.", font=font(B, 20), fill=AMBER, anchor="ra")

# ---------- lead story: tariffs ----------
LX, LY, LW, LH = 36, 164, 952, 258
d.rectangle([LX, LY, LX + LW, LY + LH], fill=(255, 255, 255), outline=LINE, width=2)
d.rectangle([LX, LY, LX + LW, LY + 8], fill=RED)
d.text((LX + 24, LY + 22), "LEAD  ·  TRADE  ·  WASHINGTON", font=font(B, 22), fill=RED)
d.text((LX + 24, LY + 52), "Trump's tariff salvo hits", font=font(SB, 40), fill=INK)
d.text((LX + 24, LY + 98), "14 economies at once", font=font(SB, 40), fill=INK)
para(d, "The U.S. proposes new tariffs on 14 trading partners after a "
        "Section 301 probe into excess factory capacity. China faces 20%, "
        "rising to 40% if talks fail; the EU 15-20%.",
     font(R, 22), LX + 24, LY + 152, 620, fill=GREY, leading=27)

# bar-chart icon, right side of lead panel
cx, cy = LX + 800, LY + 150
bars = [(cx - 66, 46, NAVY2), (cx - 16, 74, RED), (cx + 34, 58, TEAL)]
for bx, bh, col in bars:
    d.rectangle([bx, cy + 60 - bh, bx + 34, cy + 60], fill=col)
d.line([(cx - 80, cy + 60), (cx + 86, cy + 60)], fill=INK, width=4)
d.text((cx, cy + 66), "CHINA 20%  ·  EU 15%", font=font(B, 18), fill=RED, anchor="ma")

# ---------- day in numbers ----------
stats = [
    ("31", "killed in Cairo fuel tanker fire"),
    ("14", "economies hit by U.S. tariffs"),
    ("5", "warplanes damaged at Savasleyka"),
    ("19", "civilians killed in RSF drone strike"),
]
SY, SH = 434, 66
d.rectangle([36, SY, 988, SY + SH], fill=NAVY2)
for i, (num, lab) in enumerate(stats):
    x0 = 36 + i * 238
    d.text((x0 + 14, SY + 6), num, font=font(B, 24), fill=AMBER)
    para(d, lab, font(R, 12), x0 + 14, SY + 36, 224, fill=(255, 255, 255), leading=15)
    if i:
        d.line([(x0, SY + 8), (x0, SY + SH - 8)], fill=(90, 110, 150), width=2)

# ---------- 2x2 grid ----------
panels = [
    ("CAIRO  ·  EGYPT", RED, "Fuel tanker fire kills",
     "31 on Cairo ring road",
     "A fuel tanker overturns and catches fire on Cairo's ring road at "
     "Warraq. At least 31 people are killed and about 21 injured, the "
     "health ministry says."),
    ("RIYADH  ·  YEMEN", NAVY2, "Houthis claim strikes on",
     "Saudi ports and refinery",
     "The Houthis claim attacks on Saudi ports and the Ras Tanura "
     "refinery and Riyadh's financial district. Blasts hit Sanaa after "
     "air strikes near the airport."),
    ("UKRAINE", TEAL, "Ukraine hits Savasleyka",
     "airbase, 5 jets damaged",
     "Ukraine strikes the Savasleyka airbase, damaging 5 aircraft: 3 "
     "MiG-31s and 2 Su-34s. Russia hits Ukraine's energy grid."),
    ("GAZA", (110, 90, 20), "Israeli strike kills",
     "Hamas security chief",
     "Mohammed Abu al-Ouf, Hamas internal security chief in northern "
     "Gaza, is killed in Gaza City with his wife and two children."),
]
PX, PY = 36, 512
PW, PH, GAP = 466, 172, 16
for i, (kicker, col, h1, h2, body) in enumerate(panels):
    x = PX + (i % 2) * (PW + GAP)
    y = PY + (i // 2) * (PH + GAP)
    d.rectangle([x, y, x + PW, y + PH], fill=(255, 255, 255), outline=LINE, width=2)
    d.rectangle([x, y, x + 8, y + PH], fill=col)
    d.text((x + 26, y + 14), kicker, font=font(B, 20), fill=col)
    d.text((x + 26, y + 40), h1, font=font(SB, 27), fill=INK)
    d.text((x + 26, y + 74), h2, font=font(SB, 27), fill=INK)
    para(d, body, font(R, 15), x + 26, y + 108, PW - 52, fill=GREY, leading=19)

# ---------- bottom strip ----------
BY = 880
d.rectangle([36, BY, 988, 988], fill=NAVY)
d.text((56, BY + 12), "ALSO ON 26 NOVEMBER", font=font(B, 20), fill=AMBER)
strip_left = [
    "Shenzhou-24: first Pakistani in orbit, on Tiangong.",
    "AI sell-off deepens; Nasdaq nears bear market.",
]
strip_right = [
    "Sudan: RSF drone strike kills 19 civilians in Blue Nile.",
    "Lebanon plans a second international airport next month.",
]
for j, item in enumerate(strip_left):
    d.text((56, BY + 44 + j * 26), "\u2022  " + item, font=font(R, 14),
           fill=(255, 255, 255))
for j, item in enumerate(strip_right):
    d.text((540, BY + 44 + j * 26), "\u2022  " + item, font=font(R, 14),
           fill=(255, 255, 255))

img.save("entry.png", optimize=True)
print("wrote entry.png", img.size)
