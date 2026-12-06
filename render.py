#!/usr/bin/env python3
"""Render the front page for Saturday, 5 December 2026 as a 1024x1024 PNG.

Fresh, from-scratch drawing with Pillow: a newspaper front page with a
masthead, the date, and six dated stories in a single numbered column.
Run:  python3 render.py   -> writes news-frontpage.png beside this file.
"""

import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "news-frontpage.png")

W, H = 1024, 1024
PAPER = (247, 243, 234)      # warm newsprint
INK = (24, 24, 22)           # near-black
RED = (163, 29, 29)          # headline accent / numerals
GREY = (96, 92, 84)         # secondary text
RULE = (180, 172, 158)       # hairline rules

DEJAVU = "/usr/share/fonts/truetype/dejavu"
SERIF = os.path.join(DEJAVU, "DejaVuSerif-Bold.ttf")
SERIF_REG = os.path.join(DEJAVU, "DejaVuSerif.ttf")
SANS = os.path.join(DEJAVU, "DejaVuSans.ttf")
SANS_BOLD = os.path.join(DEJAVU, "DejaVuSans-Bold.ttf")


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except (OSError, IOError):
        return ImageFont.load_default()


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap of `text` to lines no wider than max_width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


STORIES = [
    ("F-16 DOWN NEAR STRAIT OF HORMUZ",
     "A U.S. F-16 crashed near the Strait of Hormuz and the pilot was "
     "rescued. Iran said another U.S. F-16 shot it down by mistake."),
    ("FORT HOOD GUNMAN EXECUTED BY FIRING SQUAD",
     "The U.S. military executed Fort Hood gunman Nidal Hasan by firing "
     "squad, the first such execution since 1961."),
    ("RUSSIAN STRIKES HIT KYIV AND DNIPRO DAM",
     "Russian air strikes hit Kyiv and the Dnipro River dam. Ukraine said "
     "at least 12 people were killed."),
    ("WALTZ NAMED WHITE HOUSE PRESS SECRETARY",
     "Trump named U.N. ambassador Mike Waltz as White House press "
     "secretary. He takes office on 1 January."),
    ("TIANWEN-2 COMPLETES FIRST ASTEROID SAMPLING",
     "China's Tianwen-2 completed its first asteroid sampling, at "
     "near-Earth asteroid 2016 HO3. The samples return in 2027."),
    ("AI MODELS FIND WEAKNESS IN INTERNET CRYPTO",
     "OpenAI and Anthropic said in a joint statement that their unreleased "
     "models found a weakness in the mathematics behind internet "
     "cryptography."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    masthead = font(SERIF, 62)
    dateline = font(SANS_BOLD, 25)
    kicker = font(SANS, 19)
    head_f = font(SERIF, 27)
    body_f = font(SANS, 20)
    foot_f = font(SANS, 16)
    num_f = font(SANS_BOLD, 24)

    # ---- Masthead -------------------------------------------------------
    title = "THE WORLD FRONT PAGE"
    tw = d.textlength(title, font=masthead)
    d.text(((W - tw) / 2, 34), title, font=masthead, fill=INK)
    d.line([(48, 118), (976, 118)], fill=INK, width=3)
    d.line([(48, 124), (976, 124)], fill=INK, width=1)

    date = "Saturday, 5 December 2026"
    dw = d.textlength(date, font=dateline)
    d.text(((W - dw) / 2, 140), date, font=dateline, fill=RED)

    kick = "SIX STORIES FROM AROUND THE WORLD  \u00b7  ONE DAY IN FULL"
    kw = d.textlength(kick, font=kicker)
    d.text(((W - kw) / 2, 176), kick, font=kicker, fill=GREY)

    d.line([(48, 208), (976, 208)], fill=RED, width=2)

    # ---- Six stories, one numbered column -------------------------------
    x_num = 48
    x_text = 116
    text_w = 976 - x_text
    y = 232
    row_h = 126

    for i, (headline, summary) in enumerate(STORIES, start=1):
        # Red numeral disc
        cx, cy = x_num + 22, y + 20
        d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=RED)
        num = str(i)
        nw = d.textlength(num, font=num_f)
        d.text((cx - nw / 2, cy - 15), num, font=num_f, fill=(255, 255, 255))

        head_lines = wrap(d, headline, head_f, text_w)[:2]
        hy = y
        for line in head_lines:
            d.text((x_text, hy), line, font=head_f, fill=INK)
            hy += 35
        body_lines = wrap(d, summary, body_f, text_w)[:2]
        by = hy + 6
        for line in body_lines:
            d.text((x_text, by), line, font=body_f, fill=(58, 56, 50))
            by += 27

        if i < len(STORIES):
            d.line([(x_text, y + row_h - 16), (976, y + row_h - 16)],
                   fill=RULE, width=1)
        y += row_h

    # ---- Footer ----------------------------------------------------------
    d.line([(48, 978), (976, 978)], fill=INK, width=2)
    footer = ("The World Front Page  \u00b7  Saturday, 5 December 2026  \u00b7  "
              "Sources: wire reports")
    fw = d.textlength(footer, font=foot_f)
    d.text(((W - fw) / 2, 992), footer, font=foot_f, fill=GREY)

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
