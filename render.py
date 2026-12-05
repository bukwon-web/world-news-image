#!/usr/bin/env python3
"""Render the 4 December 2026 world-news front page (1024x1024 PNG).

Pure local rendering with PIL + DejaVu fonts. No network, no randomness.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (18, 18, 18)
RED = (178, 34, 34)
GREY = (90, 86, 78)
RULE = (18, 18, 18)
LIGHT_RULE = (180, 174, 162)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap by pixel width."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def draw_center(draw, cx, y, text, fnt, fill):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 44  # margin

# ---------- masthead ----------
y = 30
f_small = font(SANS_B, 17)
draw_center(d, W // 2, y, "F R I D A Y  ·  4  D E C E M B E R  2 0 2 6", f_small, GREY)
y = 58
f_mast = font(SERIF_B, 74)
draw_center(d, W // 2, y, "THE WORLD TODAY", f_mast, INK)
y = 148
d.line([(M, y), (W - M, y)], fill=RULE, width=4)
y += 8
d.line([(M, y), (W - M, y)], fill=RULE, width=1)
y += 16
f_tag = font(SANS, 19)
draw_center(d, W // 2, y, "One day. One image. Everything that mattered.",
            f_tag, GREY)

# ---------- lead story ----------
y = 210
f_kick = font(SANS_B, 20)
d.text((M, y), "MIDDLE EAST", font=f_kick, fill=RED)
y += 30
f_head = font(SERIF_B, 58)
lead = "Houthi strike kills\nSyria's navy chief"
for line in lead.split("\n"):
    d.text((M, y), line, font=f_head, fill=INK)
    y += 66
y += 6
f_sub = font(SERIF, 25)
sub = ("Missile hits a Saudi military base: the commander and three "
       "Syrian officers dead, officials tell AP — the sharpest "
       "escalation yet in the widening Iran war.")
for line in wrap(d, sub, f_sub, W - 2 * M):
    d.text((M, y), line, font=f_sub, fill=INK)
    y += 33

# red accent bar under lead
y += 14
d.line([(M, y), (W - M, y)], fill=RED, width=5)
y += 16

# ---------- three columns ----------
col_w = (W - 2 * M - 2 * 24) // 3
col_x = [M, M + col_w + 24, M + 2 * (col_w + 24)]
stories = [
    ("RUSSIA",
     "Five dead in blaze at Sarov nuclear centre",
     "Fire erupts at the Federal Nuclear Center, one of Russia's most "
     "sensitive arms labs. Officials say radiation is normal."),
    ("EUROPE",
     "Kremlin's fake call transcript denounced",
     "Moscow reads out a bogus Burnham–Macron call to assail London and "
     "Paris. Both capitals call it fake."),
    ("UKRAINE",
     "Deadly strikes rock Kyiv as EU pays out",
     "Russia hits the capital again while the EU releases nearly "
     "€1.8 billion for Ukrainian air defence. Kyiv claims gains in "
     "its counteroffensive."),
]
f_ck = font(SANS_B, 17)
f_ch = font(SERIF_B, 25)
f_cb = font(SERIF, 18)
col_top = y
max_y = y
for x, (kick, head, body) in zip(col_x, stories):
    yy = col_top
    d.text((x, yy), kick, font=f_ck, fill=RED)
    yy += 26
    for line in wrap(d, head, f_ch, col_w):
        d.text((x, yy), line, font=f_ch, fill=INK)
        yy += 30
    yy += 6
    for line in wrap(d, body, f_cb, col_w):
        d.text((x, yy), line, font=f_cb, fill=INK)
        yy += 23
    max_y = max(max_y, yy)
    # vertical divider
    if x > M:
        d.line([(x - 12, col_top), (x - 12, max_y - 10)], fill=LIGHT_RULE, width=1)

y = max_y + 18
d.line([(M, y), (W - M, y)], fill=RULE, width=2)
y += 18

# ---------- markets & more strip ----------
f_mk = font(SANS_B, 18)
d.text((M, y), "MARKETS & MORE", font=f_mk, fill=RED)
y += 28
f_mi = font(SERIF, 21)
items = [
    "Bitcoin slides as Nvidia chief Huang testifies in Washington",
    "US economy sheds 6,000 jobs in November, missing forecasts",
    "Venezuela's González returns after two years in exile",
    "Kim Jong-un makes a state visit to Beijing",
    "100+ feared dead in migrant boat tragedy off West Africa",
    "Haiti raid breaches gang stronghold near Port-au-Prince",
]
for it in items:
    d.text((M + 18, y), "▪", font=f_mi, fill=RED)
    for line in wrap(d, it, f_mi, W - 2 * M - 30):
        d.text((M + 44, y), line, font=f_mi, fill=INK)
        y += 24
    y += 1

# ---------- footer ----------
fy = H - 44
d.line([(M, fy - 14), (W - M, fy - 14)], fill=RULE, width=1)
f_ft = font(SANS_B, 15)
draw_center(d, W // 2, fy, "THE WORLD IN ONE IMAGE  ·  FRIDAY 4 DECEMBER 2026",
            f_ft, GREY)

img.save("/home/hatch/workspace/makefun/newsimage/entry.png", "PNG", optimize=True)
print("saved entry.png")
