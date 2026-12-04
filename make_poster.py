#!/usr/bin/env python3
"""Draw the front page for Friday 4 December 2026.

A single 1024x1024 newspaper front page summarising the day's world
news, drawn with Pillow from the day's reported stories. Run:

    python3 make_poster.py

which writes entry.png next to this script. Requires Pillow and the
DejaVu fonts (both present on the build machine).
"""

import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (24, 24, 28)
NAVY = (26, 42, 74)
RED = (178, 34, 34)
GREY = (90, 90, 96)
LIGHT = (232, 226, 210)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to fit `width` pixels using the real font metrics."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, xy, text, fnt, width, fill, leading=None):
    x, y = xy
    leading = leading or int(fnt.size * 1.22)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def panel(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    return x + 14, y + 12, w - 28


def kicker(draw, x, y, text, fill=RED):
    f = font(SANS_B, 19)
    draw.text((x, y), text, font=f, fill=fill)
    return y + 26


def headline(draw, x, y, text, size, width, fill=INK):
    f = font(SERIF_B, size)
    return draw_wrapped(draw, (x, y), text, f, width, fill)


def deck(draw, x, y, text, size, width, fill=(52, 52, 56)):
    f = font(SANS, size)
    return draw_wrapped(draw, (x, y), text, f, width, fill)


def sea_scene(draw, x, y, w, h):
    """Tanker on a strait, explosion and mines: the Hormuz lead art."""
    sky = (176, 208, 226)
    sea = (44, 92, 130)
    draw.rectangle([x, y, x + w, y + int(h * 0.55)], fill=sky)
    draw.rectangle([x, y + int(h * 0.55), x + w, y + h], fill=sea)
    # sun
    draw.ellipse([x + w - 78, y + 16, x + w - 26, y + 68], fill=(240, 196, 90))
    # tanker hull
    hy = y + int(h * 0.58)
    draw.polygon(
        [(x + 18, hy), (x + w - 30, hy), (x + w - 58, hy + 52),
         (x + 44, hy + 52)],
        fill=(30, 30, 36),
    )
    # deck + funnel
    draw.rectangle([x + 60, hy - 42, x + 150, hy], fill=(140, 40, 36))
    draw.rectangle([x + w - 120, hy - 58, x + w - 88, hy], fill=(200, 60, 44))
    draw.rectangle([x + 170, hy - 26, x + w - 140, hy], fill=(90, 90, 96))
    # explosion burst over the bow
    cx, cy = x + w - 90, y + 78
    for r, col in ((52, (232, 120, 30)), (36, (246, 178, 60)),
                   (20, (252, 226, 120))):
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    # smoke puffs
    for sx, sy, sr in ((x + 60, y + 40, 20), (x + 96, y + 26, 26),
                       (x + 138, y + 44, 18)):
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(70, 70, 76))
    # mines in the water
    for mx, my in ((x + 52, y + h - 34), (x + w - 150, y + h - 26)):
        draw.ellipse([mx - 12, my - 12, mx + 12, my + 12], fill=(20, 20, 24))
        for dx, dy in ((-14, 0), (14, 0), (0, -14), (0, 14)):
            draw.line([(mx, my), (mx + dx, my + dy)], fill=(20, 20, 24),
                      width=3)
    # waves
    for wy in (y + h - 58, y + h - 44):
        for wx in range(x + 10, x + w - 10, 46):
            draw.arc([wx, wy, wx + 34, wy + 14], 180, 360, fill=(210, 225, 238),
                     width=3)


def plane_scene(draw, x, y, w, h):
    """Airliner landing under a sun: the return from exile."""
    draw.rectangle([x, y, x + w, y + h], fill=(196, 222, 238))
    draw.ellipse([x + w - 56, y + 6, x + w - 18, y + 44], fill=(240, 196, 90))
    # runway
    draw.rectangle([x, y + h - 8, x + w, y + h - 4], fill=(60, 60, 66))
    # plane body
    py = y + h // 2 - 2
    draw.ellipse([x + 30, py - 13, x + w - 40, py + 13], fill=(250, 250, 250))
    draw.polygon([(x + w - 96, py - 2), (x + w - 34, py - 2),
                  (x + w - 46, py + 18), (x + w - 100, py + 12)],
                 fill=(200, 60, 44))
    draw.polygon([(x + 92, py + 6), (x + 148, py + 6), (x + 128, py + 26),
                  (x + 84, py + 24)], fill=(200, 60, 44))
    draw.polygon([(x + w - 54, py - 12), (x + w - 34, py - 12),
                  (x + w - 34, py + 4), (x + w - 62, py + 4)],
                 fill=(26, 42, 74))
    for wx in range(x + 62, x + w - 112, 26):
        draw.ellipse([wx, py - 5, wx + 10, py + 3], fill=NAVY)


def flags_scene(draw, x, y, w, h):
    """Two flags and a disputed document: the transcript row."""
    draw.rectangle([x, y, x + w, y + h], fill=(228, 222, 206))
    # UK flag (simplified)
    fx, fy, fw, fh = x + 18, y + 6, 92, 48
    draw.rectangle([fx, fy, fx + fw, fy + fh], fill=(18, 40, 96))
    draw.rectangle([fx, fy + fh // 2 - 8, fx + fw, fy + fh // 2 + 8],
                   fill=(255, 255, 255))
    draw.rectangle([fx + fw // 2 - 8, fy, fx + fw // 2 + 8, fy + fh],
                   fill=(255, 255, 255))
    draw.rectangle([fx, fy + fh // 2 - 4, fx + fw, fy + fh // 2 + 4],
                   fill=(200, 40, 40))
    draw.rectangle([fx + fw // 2 - 4, fy, fx + fw // 2 + 4, fy + fh],
                   fill=(200, 40, 40))
    # French flag
    gx = x + 128
    for i, col in enumerate(((36, 72, 160), (255, 255, 255), (220, 40, 40))):
        draw.rectangle([gx + i * 31, fy, gx + (i + 1) * 31, fy + fh], fill=col)
    # document
    dx, dy, dw, dh = x + w - 150, y + 6, 128, 50
    draw.rectangle([dx, dy, dx + dw, dy + dh], fill=(255, 255, 255),
                   outline=INK, width=2)
    for ly in range(dy + 10, dy + dh - 8, 10):
        draw.line([(dx + 10, ly), (dx + dw - 10, ly)], fill=GREY, width=3)
    draw.text((dx + dw - 22, dy + 2), "?", font=font(SERIF_B, 22),
              fill=RED)


def mall_scene(draw, x, y, w, h):
    """Shopping centre with smoke: the Kyiv strike."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 214, 208))
    # building
    bx, by, bw, bh = x + 40, y + h - 34, w - 80, 28
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(120, 118, 110))
    draw.rectangle([bx, by - 8, bx + bw, by], fill=(90, 88, 82))
    for wx in range(bx + 12, bx + bw - 12, 34):
        draw.rectangle([wx, by + 8, wx + 20, by + 20], fill=(240, 220, 140))
    # fire + smoke
    fx, fy = bx + bw // 2, by - 6
    for r, col in ((22, (232, 120, 30)), (14, (246, 178, 60)),
                   (7, (252, 226, 120))):
        draw.ellipse([fx - r, fy - r, fx + r, fy + r], fill=col)
    for sx, sy, sr in ((bx + 30, y + 12, 12), (bx + 70, y + 6, 15),
                       (bx + 116, y + 14, 10)):
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(70, 70, 76))


def court_scene(draw, x, y, w, h):
    """Courthouse columns: the Yoon sentence."""
    draw.rectangle([x, y, x + w, y + h], fill=(228, 222, 206))
    # pediment
    draw.polygon([(x + 20, y + 30), (x + w // 2, y + 8),
                  (x + w - 20, y + 30)], fill=NAVY)
    draw.rectangle([x + 20, y + 30, x + w - 20, y + 36], fill=NAVY)
    # columns
    for cx in range(x + 36, x + w - 36, 52):
        draw.rectangle([cx, y + 36, cx + 22, y + h - 10], fill=(250, 248, 240),
                       outline=INK, width=1)
    draw.rectangle([x + 20, y + h - 10, x + w - 20, y + h - 4], fill=NAVY)
    draw.text((x + w // 2, y + 14), "23", font=font(SERIF_B, 18),
              fill=(255, 255, 255), anchor="ma")


def train_scene(draw, x, y, w, h):
    """Train and two flags: Kim's China visit ends."""
    draw.rectangle([x, y, x + w, y + h], fill=(196, 222, 238))
    # flags
    draw.rectangle([x + 24, y + 4, x + 68, y + 20], fill=(222, 40, 36))
    draw.ellipse([x + 36, y + 8, x + 56, y + 16], fill=(252, 226, 120))
    draw.rectangle([x + 84, y + 4, x + 128, y + 20], fill=(36, 72, 160))
    draw.ellipse([x + 96, y + 8, x + 116, y + 16], fill=(255, 255, 255))
    # train
    ty = y + h - 32
    draw.rectangle([x + 24, ty, x + w - 24, ty + 22], fill=(26, 42, 74))
    draw.rectangle([x + w - 66, ty - 10, x + w - 24, ty], fill=(26, 42, 74))
    for wx in range(x + 38, x + w - 78, 34):
        draw.rectangle([wx, ty + 5, wx + 18, ty + 16], fill=(240, 220, 140))
    for cx in range(x + 44, x + w - 30, 40):
        draw.ellipse([cx, ty + 22, cx + 16, ty + 30], fill=INK)
    draw.line([(x, ty + 30), (x + w, ty + 30)], fill=INK, width=3)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)

    # ---- Masthead ----
    d.rectangle([24, 24, W - 24, 108], fill=NAVY)
    d.text((W // 2, 30), "THE WORLD TODAY", font=font(SERIF_B, 54),
           fill=(255, 255, 255), anchor="ma")
    # ---- Date line ----
    rule(d, 24, 122, W - 24, 2)
    d.text((W // 2, 128), "FRIDAY, DECEMBER 4, 2026",
           font=font(SANS_B, 40), fill=RED, anchor="ma")
    rule(d, 24, 176, W - 24, 2)

    # ---- Lead story: Hormuz tankers ----
    lx, ly, lw = 24, 192, 596
    kicker(d, lx, ly, "THE GULF  •  STRAIT OF HORMUZ")
    y = headline(d, lx, ly + 30, "THREE TANKERS HIT MINES IN STRAIT OF HORMUZ",
                 38, lw)
    deck(d, lx, y + 6,
         "Iran says the ships caught fire and exploded after striking "
         "mines in the vital shipping lane; Tehran courts neighbours "
         "for relief from the US blockade.",
         21, lw)
    sea_scene(d, 644, 192, 356, 248)

    rule(d, 24, 452, W - 24, 2)

    # ---- Row 2: two panels ----
    y2, h2, w2 = 466, 202, 476
    px, py, pw = panel(d, 24, y2, w2, h2)
    plane_scene(d, px, py, pw, 60)
    y = headline(d, px, py + 68, "GONZÁLEZ RETURNS TO VENEZUELA", 25, pw)
    deck(d, px, y + 4,
         "Exiled opposition leader lands home after two years in Spain; "
         "crowds chant “elections now”.",
         17, pw)

    px, py, pw = panel(d, 524, y2, w2, h2)
    flags_scene(d, px, py, pw, 60)
    y = headline(d, px, py + 68, "RUSSIA SUMMONS UK, FRENCH ENVOYS", 25, pw)
    deck(d, px, y + 4,
         "Moscow calls a purported Macron–Burnham transcript authentic; "
         "London and Paris call it a fake.",
         17, pw)

    rule(d, 24, 682, W - 24, 2)

    # ---- Row 3: three panels ----
    y3, h3, w3 = 696, 188, 309
    px, py, pw = panel(d, 24, y3, w3, h3)
    mall_scene(d, px, py, pw, 60)
    y = headline(d, px, py + 68, "KYIV MALL STRUCK, 5 KILLED", 22, pw)
    deck(d, px, y + 4,
         "Russian strikes hit a Kyiv shopping centre and other sites.",
         16, pw)

    px, py, pw = panel(d, 358, y3, w3, h3)
    court_scene(d, px, py, pw, 60)
    y = headline(d, px, py + 68, "YOON'S TERM CUT TO 23 YEARS", 22, pw)
    deck(d, px, y + 4,
         "Court cuts the ex-president's term in the North Korea drone "
         "case.",
         16, pw)

    px, py, pw = panel(d, 691, y3, w3, h3)
    train_scene(d, px, py, pw, 60)
    y = headline(d, px, py + 68, "KIM ENDS RARE CHINA VISIT", 22, pw)
    deck(d, px, y + 4,
         "North Korea's leader wraps up a state visit and returns home.",
         16, pw)

    rule(d, 24, 898, W - 24, 2)

    # ---- Bottom strip: four briefs ----
    y4 = 906
    briefs = [
        ("GAZA", "500 troops due within 60 days"),
        ("PAPUA", "Unrest death toll rises to 62"),
        ("SPACE", "Gaia maps Milky Way, finds 23 black holes"),
        ("MARKETS", "Bitcoin's sharpest fall in four years"),
    ]
    bw = 238
    for i, (kick, text) in enumerate(briefs):
        bx = 24 + i * (bw + 6)
        d.text((bx, y4), kick, font=font(SANS_B, 18), fill=RED)
        draw_wrapped(d, (bx, y4 + 26), text, font(SANS_B, 18), bw, INK,
                     leading=22)

    # ---- Footer ----
    rule(d, 24, 984, W - 24, 2)
    d.text((W // 2, 990),
           "One day's world news  •  Friday, December 4, 2026  •  "
           "Reports: AP, Reuters, BBC, Euronews",
           font=font(SANS, 16), fill=GREY, anchor="ma")

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    build()
