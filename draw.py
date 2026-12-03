#!/usr/bin/env python3
"""Build entry.png: a one-day front page for Thursday 3 December 2026.

Draws the whole image with Pillow only. No network, no clock, no randomness:
the same script always writes the same bytes.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 34)
NAVY = (18, 32, 62)
NAVY2 = (28, 48, 88)
GOLD = (198, 158, 62)
CREAM = (244, 238, 222)
RED = (178, 34, 34)
CARD = (255, 255, 255)
CARD_LINE = (210, 204, 190)
MUTED = (90, 86, 76)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, f, max_w, fill=INK, leading=1.28):
    lines = wrap(d, text, f, max_w)
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += int(f.size * leading)
    return y


def kicker(d, x, y, text, color):
    f = font(SANS_B, 15)
    d.text((x, y), text.upper(), font=f, fill=color)
    return y + 20


def card(d, x, y, w, h, tag, tag_color, headline, body, head_size=25,
         body_size=18):
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=CARD,
                        outline=CARD_LINE, width=1)
    pad = 16
    cy = y + 12
    cy = kicker(d, x + pad, cy, tag, tag_color)
    cy = para(d, x + pad, cy + 2, headline, font(SERIF_B, head_size),
              w - 2 * pad, leading=1.15)
    para(d, x + pad, cy + 6, body, font(SANS, body_size), w - 2 * pad)
    return y + h


def draw_scene(d, x, y, w, h):
    """Beijing welcome: dusk sky, Great Hall, red carpet, armoured train."""
    # dusk sky gradient
    top = (24, 38, 74)
    bot = (214, 132, 74)
    for i in range(h):
        t = i / max(h - 1, 1)
        col = tuple(int(top[c] + (bot[c] - top[c]) * t) for c in range(3))
        d.line([(x, y + i), (x + w, y + i)], fill=col)
    # sun disc
    d.ellipse([x + w - 118, y + 18, x + w - 58, y + 78], fill=(246, 196, 110))
    # Great Hall silhouette: base + columns + roof
    hx, hy = x + 24, y + h - 118
    hw, hh = 250, 118
    d.rectangle([hx, hy + 26, hx + hw, hy + hh], fill=(112, 26, 26))
    d.polygon([(hx - 10, hy + 28), (hx + hw / 2, hy - 6), (hx + hw + 10, hy + 28)],
              fill=(88, 18, 18))
    for i in range(7):
        cx = hx + 14 + i * 34
        d.rectangle([cx, hy + 40, cx + 14, hy + hh], fill=(232, 214, 180))
    d.rectangle([hx, hy + 26, hx + hw, hy + 34], fill=(198, 158, 62))
    # red carpet from hall door to the train
    d.polygon([(hx + hw - 60, hy + hh), (hx + hw + 30, hy + hh),
               (x + w - 40, y + h), (x + w - 150, y + h)], fill=(150, 22, 22))
    # armoured train (dark green) bottom right
    tx, ty = x + w - 330, y + h - 62
    d.rounded_rectangle([tx, ty, tx + 320, ty + 52], radius=10,
                        fill=(30, 74, 44))
    d.rounded_rectangle([tx, ty, tx + 320, ty + 16], radius=8,
                        fill=(44, 96, 60))
    for i in range(6):
        wx = tx + 18 + i * 50
        d.rounded_rectangle([wx, ty + 22, wx + 34, ty + 40], radius=3,
                            fill=(250, 214, 130))
    d.ellipse([tx + 296, ty + 40, tx + 312, ty + 54], fill=(255, 236, 160))
    # rails
    d.line([(x, y + h - 6), (x + w, y + h - 6)], fill=(60, 52, 44), width=4)
    # two flags on poles above the hall
    for fx, cols in ((hx + 6, [(178, 34, 34)]),
                     (hx + hw - 34, [(36, 68, 160), (255, 255, 255),
                                      (178, 34, 34)])):
        d.line([(fx, y + 6), (fx, hy + 26)], fill=(220, 210, 190), width=3)
        fy = y + 6
        if len(cols) == 1:
            d.rectangle([fx, fy, fx + 34, fy + 22], fill=cols[0])
            d.ellipse([fx + 8, fy + 8, fx + 14, fy + 14], fill=(250, 214, 60))
        else:
            d.rectangle([fx, fy, fx + 34, fy + 7], fill=cols[0])
            d.rectangle([fx, fy + 7, fx + 34, fy + 15], fill=cols[1])
            d.rectangle([fx, fy + 15, fx + 34, fy + 22], fill=cols[2])
            d.ellipse([fx + 13, fy + 8, fx + 21, fy + 16], fill=(178, 34, 34))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 118, W, 122], fill=GOLD)
    d.text((W // 2, 14), "THE WORLD IN ONE DAY", font=font(SERIF_B, 56),
           fill=CREAM, anchor="ma")
    d.text((W // 2, 82), "T H U R S D A Y   3   D E C E M B E R   2 0 2 6",
           font=font(SANS_B, 22), fill=GOLD, anchor="ma")

    # ---- lead panel ----
    lx, ly, lw, lh = 24, 138, 616, 372
    d.rounded_rectangle([lx, ly, lx + lw, ly + lh], radius=6, fill=CARD,
                        outline=CARD_LINE, width=1)
    draw_scene(d, lx + 12, ly + 12, lw - 24, 150)
    ty = ly + 176
    ty = kicker(d, lx + 16, ty, "Lead — Beijing", RED)
    ty = para(d, lx + 16, ty + 2,
              "Kim ends first state visit to China with Xi's "
              "\u201cunwavering support\u201d",
              font(SERIF_B, 29), lw - 32, leading=1.12)
    para(d, lx + 16, ty + 8,
         "Kim Jong Un wraps up a three-day state visit — the first by a "
         "North Korean leader since 1982 — and heads home. "
         "(CCTV / CNN / WSJ)",
         font(SANS, 18), lw - 32)

    # ---- right column ----
    rx, rw = 656, 344
    card(d, rx, 138, rw, 178, "Ukraine", (120, 40, 40),
         "Russian strikes hit Kyiv opera house",
         "Civilians killed as missiles hit the capital; the UK "
         "ambassador's residence and German Embassy damaged. "
         "(NYT / DW)", head_size=24)
    card(d, rx, 332, rw, 178, "Middle East", (120, 60, 10),
         "UN: Israel committed war crimes in Lebanon",
         "A UN report finds reasonable grounds that Israeli forces "
         "committed war crimes in Lebanon. (UN / Reuters)", head_size=24)

    # ---- middle row: 3 cards ----
    my, mh, mw, gap = 526, 216, 320, 16
    card(d, 24, my, mw, mh, "US – Iran", (120, 40, 40),
         "Iran used Starlink in attacks on US forces",
         "Washington Post reports Tehran routed strikes on US forces "
         "through SpaceX's Starlink network.", head_size=23)
    card(d, 24 + mw + gap, my, mw, mh, "NATO", NAVY2,
         "Rubio: Ukraine war could spill over",
         "US warns NATO ministers in Brussels as Estonia closes its "
         "border after an arson attack it blames on Moscow.", head_size=23)
    card(d, 24 + 2 * (mw + gap), my, mw, mh, "Mexico", (20, 90, 70),
         "Magnitude 6.8 quake rattles Mexico",
         "Strong tremor shakes the south and is felt in the capital; "
         "no immediate deaths reported.", head_size=23)

    # ---- bottom row: 3 cards ----
    by, bh = 758, 196
    card(d, 24, by, mw, bh, "Myanmar", (120, 60, 10),
         "Bus crash kills at least 24",
         "Students and staff among the dead in a road crash in "
         "Myanmar. (AP)", head_size=23)
    card(d, 24 + mw + gap, by, mw, bh, "Gaza", (120, 40, 40),
         "Two MSF staff killed in Gaza clinic strike",
         "Médecins Sans Frontières says two of its staff died in an "
         "Israeli strike on a Gaza clinic.", head_size=23)
    card(d, 24 + 2 * (mw + gap), by, mw, bh, "Farewells", (90, 86, 76),
         "World mourns Buffett, 96, and Caine, 93",
         "Tributes pour in for the investor and the Oscar-winning "
         "actor, both dead on 1 December.", head_size=23)

    # ---- footer ----
    d.rectangle([0, 972, W, H], fill=NAVY)
    d.text((W // 2, 984),
           "Sources: Reuters · AP · AFP · Al Jazeera · CNN · Washington Post · "
           "NYT · DW · CCTV — 3 December 2026",
           font=font(SANS, 16), fill=CREAM, anchor="ma")

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
