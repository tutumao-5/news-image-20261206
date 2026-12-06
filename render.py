#!/usr/bin/env python3
"""Render the 6 December 2026 world-news front page (1024x1024 PNG).

Drawn from scratch in this session with Pillow. All six stories were
first reported on Sunday 6 December 2026 (NYT, AP, Reuters, ESA,
Anadolu). Layout: masthead, one lead story, a 2x2 grid, one science
story, and a sources footer.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (253, 252, 248)
INK = (17, 17, 17)
RED = (176, 42, 30)
GREY = (90, 88, 84)
RULE = (200, 198, 190)
FD = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FD + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap, returns list of lines that fit max_w."""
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


def para(draw, x, y, text, fnt, max_w, leading, fill=INK):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def centred(draw, y, text, fnt, fill=INK):
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return y


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 44  # side margin

# ---- masthead ----
centred(d, 26, "THE WORLD TODAY", SERIF_B(64), INK)
centred(d, 108, "SUNDAY  \u00b7  6 DECEMBER 2026", SANS_B(29), RED)
centred(d, 146, "Six stories from around the world", SANS(20), GREY)
d.line([(M, 182), (W - M, 182)], fill=INK, width=3)
d.line([(M, 188), (W - M, 188)], fill=INK, width=1)

# ---- lead story: Schumer ----
y = 206
d.text((M, y), "UNITED STATES  \u00b7  POLITICS", font=SANS_B(19), fill=RED)
y += 30
y = para(d, M, y, "SCHUMER TO RETIRE IN 2028",
         SERIF_B(52), W - 2 * M, 60)
y += 4
y = para(d, M, y,
         "The Senate\u2019s top Democrat will not seek another term, "
         "closing a career in Congress of nearly fifty years.",
         SANS(23), W - 2 * M, 31, GREY)
d.line([(M, 372), (W - M, 372)], fill=RULE, width=2)

# ---- 2x2 grid: stories 2-5 ----
stories = [
    ("MIDDLE EAST  \u00b7  DEFENCE",
     "F-16 DOWN OVER STRAIT OF HORMUZ",
     "A US fighter jet went down near Iran and its pilot was "
     "rescued. Washington is investigating whether friendly "
     "fire brought it down."),
    ("CHINA  \u00b7  DISASTER",
     "TUNNEL FIRE KILLS 26 IN FUJIAN",
     "A vehicle caught fire inside a highway tunnel in eastern "
     "China \u2014 the world\u2019s deadliest road tunnel fire."),
    ("PAKISTAN  \u00b7  SECURITY",
     "GUNMEN KILL 8 HOSTAGES AT REKO DIQ MINE",
     "Separatist militants attacked a major copper-and-gold "
     "mining project in Balochistan."),
    ("AFRICA  \u00b7  ELECTION",
     "GAMBIANS VOTE AS BARROW SEEKS THIRD TERM",
     "Polls closed in the presidential election; the country "
     "awaits the official results."),
]
col_w = (W - 2 * M - 28) // 2
row_tops = [392, 588]
for i, (kick, head, body) in enumerate(stories):
    cx = M + (i % 2) * (col_w + 28)
    cy = row_tops[i // 2]
    if i % 2 == 1:
        d.line([(M + col_w + 14, cy), (M + col_w + 14, cy + 168)],
               fill=RULE, width=1)
    d.text((cx, cy), kick, font=SANS_B(16), fill=RED)
    yy = para(d, cx, cy + 26, head, SANS_B(25), col_w, 30)
    para(d, cx, yy + 4, body, SANS(19), col_w, 25, GREY)

d.line([(M, 784), (W - M, 784)], fill=RULE, width=2)

# ---- bottom story: Gaia ----
y = 802
d.text((M, y), "SCIENCE  \u00b7  SPACE", font=SANS_B(19), fill=RED)
y += 30
y = para(d, M, y, "GAIA MAPS TWO BILLION STARS",
         SERIF_B(34), W - 2 * M, 42)
para(d, M, y + 4,
     "ESA released half of the Gaia mission\u2019s 11-year dataset, "
     "mapping about two billion stars and extending our picture "
     "of the Milky Way.",
     SANS(21), W - 2 * M, 28, GREY)

# ---- footer ----
d.line([(M, 968), (W - M, 968)], fill=INK, width=2)
centred(d, 978,
        "Sources: The New York Times \u00b7 AP \u00b7 Reuters \u00b7 ESA \u00b7 "
        "Anadolu \u2014 all first reported 6 December 2026",
        SANS(15), GREY)

out = "/home/hatch/workspace/makefun/entries/news-image-20261206/entry.png"
img.save(out, "PNG", optimize=True)
print("saved", out)
