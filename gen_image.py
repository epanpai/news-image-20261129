#!/usr/bin/env python3
"""Draw the front page summing up the world news of Sunday 29 November 2026.

One 1024x1024 PNG, drawn from scratch with Pillow + DejaVu fonts.
Run: python3 gen_image.py  ->  writes assets/entry.png
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (178, 34, 34)
BLUE = (28, 68, 128)
GREY = (110, 108, 100)
LIGHT = (232, 226, 210)
DARKBAND = (24, 24, 24)

FDIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2, color=INK):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def kicker(draw, x, y, text, color=RED):
    draw.text((x, y), text, font=SANS_B(17), fill=color)
    return y + 24


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- outer frame ----
d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)
d.rectangle([18, 18, W - 19, H - 19], outline=INK, width=1)

# ---- masthead ----
d.text((W // 2, 34), "THE WORLD IN ONE DAY",
       font=SERIF_B(62), fill=INK, anchor="ma")
d.text((W // 2, 108), "SUNDAY, 29 NOVEMBER 2026  •  THE DAY'S WORLD NEWS IN ONE IMAGE",
       font=SANS_B(17), fill=GREY, anchor="ma")
rule(d, 40, 140, W - 40, 3)
rule(d, 40, 146, W - 40, 1)

# ---- LEAD: TAIWAN ----
y = 164
kicker(d, 40, y, "TAIWAN  •  ELECTION DAY")
d.text((40, 192), "TAIWAN VOTES", font=SERIF_B(64), fill=INK)
y = para(d, 40, 268,
         "KMT wins big; voters back nuclear power",
         SERIF(22), 560, 28)
y = para(d, 40, y + 8,
     "The opposition KMT won 11 of 22 mayor and county posts, against "
     "10 for the DPP and one independent, in Taiwan's local elections.",
     SERIF(20), 560, 26)
para(d, 40, y + 6,
     "The nuclear referendum PASSED: 7,434,677 voted yes against "
     "4,557,768 no — 62% in favour.",
     SERIF(20), 560, 26)

# ballot-box card, right of lead
gx, gy = 650, 168
d.rounded_rectangle([gx, gy, gx + 250, gy + 268], radius=8,
                    fill=(255, 255, 255), outline=INK, width=3)
d.rectangle([gx + 95, gy + 52, gx + 155, gy + 66], fill=INK)  # slot
d.rectangle([gx + 108, gy + 6, gx + 142, gy + 52], fill=(255, 255, 255),
            outline=INK, width=2)  # ballot paper in the slot
d.text((gx + 125, gy + 14), "✓", font=SANS_B(26), fill=RED, anchor="ma")
d.text((gx + 125, gy + 82), "BALLOT BOX", font=SANS_B(18),
       fill=INK, anchor="ma")
d.text((gx + 125, gy + 110), "11 of 22 posts", font=SERIF_B(22),
       fill=BLUE, anchor="ma")
d.text((gx + 125, gy + 140), "KMT  •  DPP 10  •  IND 1", font=SANS(15),
       fill=GREY, anchor="ma")
d.line([(gx + 20, gy + 172), (gx + 230, gy + 172)], fill=GREY, width=1)
d.text((gx + 125, gy + 184), "NUCLEAR REFERENDUM", font=SANS_B(15),
       fill=INK, anchor="ma")
d.rounded_rectangle([gx + 20, gy + 210, gx + 230, gy + 234], radius=6,
                    fill=(220, 214, 198), outline=INK, width=2)
d.rounded_rectangle([gx + 20, gy + 210, gx + 150, gy + 234], radius=6,
                    fill=RED)
d.text((gx + 125, gy + 242), "YES 62%",
       font=SANS_B(16), fill=RED, anchor="ma")
rule(d, 40, 452, W - 40, 2)

# ---- HORMUZ panel ----
y = 470
kicker(d, 40, y, "STRAIT OF HORMUZ  •  GULF TENSIONS")
d.text((40, 498), "TWO TANKERS HIT MINES", font=SERIF_B(44), fill=INK)
para(d, 40, 552,
     "Iran's Revolutionary Guard navy says two more tankers exploded "
     "and caught fire after striking mines near Khasab port — as two "
     "Italian technicians were killed in Kuwait by debris from "
     "intercepted drones.",
     SERIF(20), 620, 27)
# mine + ship graphic, right
mx, my = 700, 468
d.ellipse([mx + 90, my + 32, mx + 150, my + 92], fill=INK)
for ang in range(0, 360, 45):
    import math
    a = math.radians(ang)
    x0 = mx + 120 + int(28 * math.cos(a))
    y0 = my + 62 + int(28 * math.sin(a))
    x1 = mx + 120 + int(44 * math.cos(a))
    y1 = my + 62 + int(44 * math.sin(a))
    d.line([(x0, y0), (x1, y1)], fill=INK, width=5)
d.polygon([(mx, my + 122), (mx + 240, my + 122), (mx + 215, my + 157),
           (mx + 25, my + 157)], fill=BLUE)
d.rectangle([mx + 30, my + 90, mx + 80, my + 122], fill=RED)
d.rectangle([mx + 95, my + 90, mx + 145, my + 122], fill=(255, 255, 255),
            outline=INK, width=2)
d.rectangle([mx + 160, my + 90, mx + 210, my + 122], fill=RED)
rule(d, 40, 660, W - 40, 2)

# ---- three columns ----
col_w = 296
col_x = [40, 364, 688]
heads = [
    ("AFGHANISTAN", "SCHOOL BLAST\nKILLS 10",
     "An explosion at a mining-explosives depot beside a school in "
     "Asadabad, Kunar, killed 10 and wounded 110 — most of them "
     "children."),
    ("SPAIN  •  VOTES TODAY", "SPAIN GOES\nTO THE POLLS",
     "Snap general election: 38.7 million voters choose 350 seats; "
     "polls open 09:00–20:00 CET, with the conservative People's "
     "Party ahead."),
    ("GAZA", "MSF MOURNS\nITS DEAD",
     "Funerals in Gaza City for two MSF watchmen killed outside an "
     "MSF clinic on Friday night. MSF staff killed in Gaza now "
     "number 17."),
]
y = 672
for cx, (kick, head, body) in zip(col_x, heads):
    kicker(d, cx, y, kick)
    hy = y + 26
    for ln in head.split("\n"):
        d.text((cx, hy), ln, font=SERIF_B(30), fill=INK)
        hy += 34
    para(d, cx, hy + 4, body, SERIF(17), col_w, 22)
for cx in col_x[1:]:
    d.line([(cx - 14, 672), (cx - 14, 872)], fill=GREY, width=1)
rule(d, 40, 890, W - 40, 2)

# ---- ticker band ----
d.rectangle([40, 906, W - 40, 984], fill=DARKBAND)
d.text((56, 914), "THE WIRE", font=SANS_B(18), fill=(255, 210, 90))
ticker = ("DAVIS CUP: Spain 2–0 Britain, into the final  •  CHESS: "
          "Gukesh–Sindarov Game 4 drawn, 2–2  •  LA shaken by M5.0 quake  •  "
          "HACKERS breach US Air Force Cloud One  •  UKRAINE drones kill "
          "at least 10")
ty = 938
for line in wrap(d, ticker, SANS(15), W - 112):
    d.text((56, ty), line, font=SANS(15), fill=(240, 238, 230))
    ty += 19

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets",
                   "entry.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
img.save(out, "PNG")
print("wrote", out, os.path.getsize(out), "bytes")
