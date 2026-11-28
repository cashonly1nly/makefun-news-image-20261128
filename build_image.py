#!/usr/bin/env python3
"""Draw entry.png: a newspaper-style infographic summing up the world news
of Saturday 28 November 2026. Output: 1024x1024 PNG, under 1 MiB.

Run:  python3 build_image.py   (writes entry.png next to this script)
All text is short, plain English, drawn with DejaVu fonts at sizes that stay
legible when the image is shown at about 300 px across.
"""

import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (24, 24, 28)
NAVY = (26, 42, 74)
RED = (178, 34, 34)
TEAL = (14, 110, 110)
GOLD = (176, 124, 16)
SLATE = (84, 88, 96)
CARD = (255, 255, 255)
RULE = (180, 172, 152)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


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


def draw_icon(draw, kind, x, y, s, color):
    """Small flat pictogram, s = box size."""
    if kind == "blast":  # starburst
        cx, cy = x + s // 2, y + s // 2
        pts = []
        import math
        for i in range(16):
            r = s // 2 if i % 2 == 0 else s // 5
            a = math.pi * i / 8 - math.pi / 2
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        draw.polygon(pts, fill=color)
        draw.ellipse([cx - s // 8, cy - s // 8, cx + s // 8, cy + s // 8], fill=PAPER)
    elif kind == "vote":  # ballot box + tick
        draw.rectangle([x + 2, y + s // 3, x + s - 2, y + s - 2], outline=color, width=4)
        draw.rectangle([x + s // 4, y + 2, x + 3 * s // 4, y + s // 3], fill=color)
        draw.line([(x + s // 4, y + 2 * s // 3), (x + s // 2, y + 5 * s // 6),
                   (x + 3 * s // 4, y + s // 3)], fill=color, width=5)
    elif kind == "drone":  # quadcopter
        cx, cy = x + s // 2, y + s // 2
        draw.rectangle([cx - s // 5, cy - s // 8, cx + s // 5, cy + s // 8], fill=color)
        for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            px, py = cx + dx * s // 3, cy + dy * s // 4
            draw.ellipse([px - s // 6, py - s // 12, px + s // 6, py + s // 12], fill=color)
            draw.line([cx, cy, px, py], fill=color, width=3)
    elif kind == "govt":  # parliament columns
        draw.rectangle([x + 2, y + 2, x + s - 2, y + s // 5], fill=color)
        for i in range(3):
            bx = x + 4 + i * (s // 3)
            draw.rectangle([bx, y + s // 4, bx + s // 6, y + 4 * s // 5], fill=color)
        draw.rectangle([x + 2, y + 4 * s // 5, x + s - 2, y + s - 2], fill=color)
    elif kind == "gavel":  # gavel
        draw.line([(x + s // 5, y + 4 * s // 5), (x + 4 * s // 5, y + s // 5)],
                  fill=color, width=6)
        draw.rectangle([x + s // 2, y + 2, x + s - 2, y + s // 3], fill=color)
        draw.rectangle([x + 2, y + 2 * s // 3, x + s // 2, y + s - 2], fill=color)
    elif kind == "missile":  # rocket / missile
        cx, cy = x + s // 2, y + s // 2
        draw.polygon([(cx, y + 2), (cx + s // 5, cy), (cx - s // 5, cy)], fill=color)
        draw.rectangle([cx - s // 5, cy, cx + s // 5, cy + s // 3], fill=color)
        draw.polygon([(cx - s // 5, cy + s // 3), (cx - s // 3, cy + s // 2),
                      (cx - s // 5, cy + s // 3)], fill=color)
        draw.polygon([(cx + s // 5, cy + s // 3), (cx + s // 3, cy + s // 2),
                      (cx + s // 5, cy + s // 3)], fill=color)
        draw.polygon([(cx - s // 8, cy + s // 3), (cx + s // 8, cy + s // 3),
                      (cx, cy + s // 2 + 6)], fill=(232, 120, 40))


STORIES = [
    ("AFGHANISTAN", RED, "blast",
     "Blast beside Afghan school kills 7 pupils",
     "A depot blast beside a middle school in Kunar killed seven students and hurt about 97 people on Saturday morning."),
    ("TAIWAN", TEAL, "vote",
     "Taiwan votes; nuclear power to return",
     "Voters backed scrapping the nuclear-free policy 7.4m to 4.6m; the KMT won 11 of 22 races, the DPP 10, as China flew warplanes nearby."),
    ("UKRAINE WAR", NAVY, "drone",
     "Record drone night; Kyiv offers Black Sea truce",
     "Russia said it downed 1,246 Ukrainian drones overnight, a record claim. Kyiv proposed a Black Sea ceasefire for grain exports."),
    ("AUSTRALIA", GOLD, "govt",
     "Victoria swings: Labor out after 12 years",
     "The conservatives won a landslide in Victoria, ending 12 years of Labor rule. Jess Wilson becomes the state's first elected woman premier."),
    ("MYANMAR", RED, "blast",
     "School airstrike kills at least 30, reports say",
     "Opposition sources said on Saturday a military strike on a school in Magway Region killed at least 30 people, including children."),
    ("KENYA", TEAL, "gavel",
     "Cult leader guilty over 123 starvation deaths",
     "A Mombasa court convicted preacher Paul Mackenzie of manslaughter for 123 followers told to fast to death in Shakahola forest."),
]

ALSO = [
    "Spain votes Sunday in snap election; right leads polls",
    "Germany passes record \u20ac556bn budget for 2027",
    "Netanyahu offers unity deal to rival Eisenkot",
    "Gaza: strike kills two Doctors Without Borders guards",
    "US disables ship 'trying to breach Iran blockade'",
    "Uganda starts Africa's first mRNA Ebola vaccine trial",
    "Peru helicopter crash kills eight in rescue mission",
    "Sport: Russell on Qatar GP pole; Man Utd lose 4-0",
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.text((32, 14), "THE WORLD IN ONE DAY", font=font(SERIF, 44), fill=(255, 255, 255))
    d.text((32, 74), "Saturday 28 November 2026", font=font(SERIF, 40), fill=(255, 214, 90))
    d.text((32, 122), "Six stories that defined the day  \u00b7  from Kabul to Taipei",
           font=font(SANS, 20), fill=(210, 216, 230))
    d.rectangle([0, 148, W, 152], fill=(255, 214, 90))

    # ---- Story grid: 2 columns x 3 rows ----
    gx, gy = 24, 162
    cw, ch, gap = 476, 212, 20
    head_f = font(SANS_B, 27)
    body_f = font(SANS, 18)
    tag_f = font(SANS_B, 17)
    for i, (tag, color, icon, headline, body) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = gx + col * (cw + gap)
        y = gy + row * (ch + gap)
        d.rectangle([x, y, x + cw, y + ch], fill=CARD, outline=RULE, width=2)
        d.rectangle([x, y, x + cw, y + 6], fill=color)
        draw_icon(d, icon, x + 14, y + 22, 44, color)
        d.text((x + 70, y + 22), tag, font=tag_f, fill=color)
        lines = wrap(d, headline, head_f, cw - 28)
        ly = y + 66
        for ln in lines[:2]:
            d.text((x + 14, ly), ln, font=head_f, fill=INK)
            ly += 32
        blines = wrap(d, body, body_f, cw - 28)
        by = y + 66 + 32 * min(2, len(lines))
        for ln in blines[:3]:
            d.text((x + 14, by), ln, font=body_f, fill=(52, 52, 58))
            by += 24

    # ---- "Also" strip ----
    ay = gy + 3 * ch + 2 * gap + 8
    d.rectangle([24, ay, W - 24, ay + 140], fill=(238, 232, 214), outline=RULE, width=2)
    d.text((40, ay + 10), "ALSO ON 28 NOVEMBER", font=font(SANS_B, 20), fill=NAVY)
    item_f = font(SANS, 16)
    for i, item in enumerate(ALSO):
        col, row = i % 2, i // 2
        ix = 40 + col * 480
        iy = ay + 42 + row * 24
        d.text((ix, iy), "\u2022  " + item, font=item_f, fill=(40, 40, 46))

    # ---- Footer ----
    fy = H - 28
    d.text((24, fy), "Sources: Reuters, AP, The Hindu, Focus Taiwan, Al Jazeera, One Turn  \u00b7  28 Nov 2026",
           font=font(SANS, 16), fill=SLATE)
    d.text((W - 24, fy), "make.fun  \u00b7  news-image-20261128",
           font=font(SANS, 16), fill=SLATE, anchor="ra")

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
