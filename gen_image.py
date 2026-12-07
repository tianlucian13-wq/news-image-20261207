#!/usr/bin/env python3
"""Draw the 7 December 2026 world-news picture (1024x1024 PNG).

Run:  python3 gen_image.py            (writes entry.png next to this file)
The entrypoint (main.py) only copies entry.png to the output directory, so
the graded program is deterministic and needs no network and no PIL.
This generator is kept in the repo so the picture can be rebuilt and
checked by anyone; it uses Pillow + DejaVu fonts, both present locally.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (20, 20, 22)
NAVY = (20, 33, 61)
RED = (178, 34, 34)
TEAL = (15, 118, 110)
GOLD = (212, 160, 23)
SEA = (28, 84, 120)
SKY = (214, 232, 240)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, fill, max_w, leading):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def flame(draw, cx, cy, s):
    """A stylised flame: layered teardrop polygons."""
    outer = [(cx - 0.55 * s, cy + 0.5 * s), (cx - 0.75 * s, cy - 0.1 * s),
             (cx - 0.35 * s, cy - 0.55 * s), (cx, cy - 1.05 * s),
             (cx + 0.30 * s, cy - 0.5 * s), (cx + 0.70 * s, cy - 0.05 * s),
             (cx + 0.55 * s, cy + 0.5 * s)]
    draw.polygon(outer, fill=(232, 90, 20))
    inner = [(cx - 0.30 * s, cy + 0.45 * s), (cx - 0.38 * s, cy - 0.05 * s),
             (cx - 0.15 * s, cy - 0.45 * s), (cx, cy - 0.75 * s),
             (cx + 0.18 * s, cy - 0.35 * s), (cx + 0.36 * s, cy + 0.05 * s),
             (cx + 0.28 * s, cy + 0.45 * s)]
    draw.polygon(inner, fill=(245, 190, 40))


def tanker(draw, x, y, w, h, hull=(52, 58, 64), deck=(120, 40, 32)):
    """A simple oil tanker side view inside box (x, y, w, h)."""
    draw.polygon([(x, y + 0.55 * h), (x + w, y + 0.55 * h),
                  (x + 0.92 * w, y + h), (x + 0.08 * w, y + h)],
                 fill=hull)
    draw.rectangle([x + 0.06 * w, y + 0.30 * h, x + 0.62 * w, y + 0.55 * h],
                   fill=deck)
    draw.rectangle([x + 0.66 * w, y + 0.18 * h, x + 0.86 * w, y + 0.55 * h],
                   fill=(226, 226, 216))
    draw.rectangle([x + 0.70 * w, y + 0.05 * h, x + 0.74 * w, y + 0.18 * h],
                   fill=(90, 90, 88))
    for i in range(3):
        cx = x + (0.16 + 0.16 * i) * w
        draw.rectangle([cx, y + 0.34 * h, cx + 0.10 * w, y + 0.51 * h],
                       outline=(247, 242, 231), width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------- masthead ----------
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 118, W, 124], fill=GOLD)
    d.text((32, 14), "THE WORLD IN ONE PICTURE",
           font=font(SERIF, 52), fill=(247, 242, 231))
    d.text((32, 82), "MONDAY, 7 DECEMBER 2026  •  THE DAY'S NEWS, IN A SINGLE FRAME",
           font=font(SANS_B, 20), fill=(212, 160, 23))

    # ---------- lead story: Strait of Hormuz ----------
    lx, ly, lw, lh = 24, 140, 976, 330
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=(255, 255, 255),
                outline=(180, 172, 150), width=2)
    # illustration panel (left)
    ix, iy, iw, ih = lx + 14, ly + 14, 400, 302
    d.rectangle([ix, iy, ix + iw, iy + ih], fill=SKY)
    d.rectangle([ix, iy + 190, ix + iw, iy + ih], fill=SEA)
    for k in range(4):  # waves
        wx = ix + 12 + k * 98
        d.arc([wx, iy + 232, wx + 84, iy + 268], 180, 360,
              fill=(255, 255, 255), width=4)
    tanker(d, ix + 28, iy + 118, 250, 84)
    tanker(d, ix + 190, iy + 138, 190, 64, hull=(70, 66, 60),
           deck=(96, 96, 92))
    flame(d, ix + 120, iy + 92, 46)
    flame(d, ix + 300, iy + 112, 34)
    for cx, cy, r in [(ix + 130, iy + 48, 26), (ix + 168, iy + 30, 32),
                      (ix + 296, iy + 66, 22), (ix + 322, iy + 46, 26)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 120, 118))
    d.text((ix + 12, iy + ih - 34), "STRAIT OF HORMUZ",
           font=font(SANS_B, 18), fill=(255, 255, 255))
    # lead text (right)
    tx = ix + iw + 26
    d.text((tx, ly + 22), "LEAD STORY  •  ENERGY & SECURITY",
           font=font(SANS_B, 19), fill=RED)
    y = para(d, (tx, ly + 56), "TANKERS ABLAZE IN THE STRAIT OF HORMUZ",
             font(SERIF, 40), INK, 528, 46)
    y = para(d, (tx, y + 12),
             "Iran says two tankers caught fire after striking mines in the "
             "world's most vital oil chokepoint.",
             font(SANS, 22), (60, 60, 62), 528, 30)
    para(d, (tx, y + 10),
         "Shipping and energy markets on edge as the Gulf flashpoint "
         "flares again.",
         font(SANS, 22), (60, 60, 62), 528, 30)

    # ---------- 2 x 2 grid ----------
    cells = [
        ("DR CONGO", "Fighting derails the Ebola response",
         "Deadly clashes in the east halt Ebola teams just as cases spread.",
         "virus", TEAL),
        ("ISRAEL", "Netanyahu's long reign on the brink",
         "Eisenkot moves to form a minority government; a Gaza strike kills "
         "the Hamas military chief.",
         "parliament", NAVY),
        ("PAKISTAN", "16 killed in mine-camp car bombing",
         "A massive car bomb hits a gold-mine camp; officials blame militants.",
         "blast", RED),
        ("THE GAMBIA", "An election voted with marbles",
         "Gambians cast presidential ballots with glass marbles, a "
         "six-decade-old tradition.",
         "marbles", GOLD),
    ]
    cw, ch, gx, gy = 482, 200, 24, 486
    for i, (tag, head, body, icon, color) in enumerate(cells):
        cx = gx + (i % 2) * (cw + 12)
        cy = gy + (i // 2) * (ch + 12)
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=(255, 255, 255),
                    outline=(180, 172, 150), width=2)
        d.rectangle([cx, cy, cx + cw, cy + 8], fill=color)
        # icon square
        ix2, iy2 = cx + 16, cy + 26
        d.rectangle([ix2, iy2, ix2 + 104, iy2 + 104], fill=(238, 234, 222))
        if icon == "virus":
            d.ellipse([ix2 + 30, iy2 + 30, ix2 + 74, iy2 + 74], fill=color)
            for k in range(8):
                import math
                a = k * math.pi / 4
                x0 = ix2 + 52 + 24 * math.cos(a)
                y0 = iy2 + 52 + 24 * math.sin(a)
                x1 = ix2 + 52 + 34 * math.cos(a)
                y1 = iy2 + 52 + 34 * math.sin(a)
                d.line([x0, y0, x1, y1], fill=color, width=5)
                d.ellipse([x1 - 5, y1 - 5, x1 + 5, y1 + 5], fill=color)
        elif icon == "parliament":
            d.polygon([(ix2 + 12, iy2 + 46), (ix2 + 52, iy2 + 14),
                       (ix2 + 92, iy2 + 46)], fill=color)
            for k in range(4):
                d.rectangle([ix2 + 16 + k * 21, iy2 + 50,
                             ix2 + 28 + k * 21, iy2 + 88], fill=color)
            d.rectangle([ix2 + 10, iy2 + 88, ix2 + 94, iy2 + 96], fill=color)
        elif icon == "blast":
            import math
            pts = []
            for k in range(16):
                a = k * math.pi / 8
                r = 46 if k % 2 == 0 else 20
                pts.append((ix2 + 52 + r * math.cos(a),
                            iy2 + 52 + r * math.sin(a)))
            d.polygon(pts, fill=color)
            d.ellipse([ix2 + 40, iy2 + 40, ix2 + 64, iy2 + 64],
                      fill=(245, 190, 40))
        else:  # marbles / ballot box
            d.rectangle([ix2 + 22, iy2 + 44, ix2 + 82, iy2 + 92], fill=color)
            d.rectangle([ix2 + 38, iy2 + 32, ix2 + 66, iy2 + 44], fill=INK)
            for mx, my, mc in [(ix2 + 34, iy2 + 26, (178, 34, 34)),
                                (ix2 + 52, iy2 + 18, (15, 118, 110)),
                                (ix2 + 70, iy2 + 26, (28, 84, 120))]:
                d.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=mc)
        tx2 = cx + 136
        d.text((tx2, cy + 24), tag, font=font(SANS_B, 18), fill=color)
        y2 = para(d, (tx2, cy + 50), head, font(SERIF, 25), INK, 330, 30)
        para(d, (tx2, y2 + 8), body, font(SANS, 19), (60, 60, 62), 330, 25)

    # ---------- bottom ticker ----------
    ty = 908
    d.rectangle([0, ty, W, ty + 84], fill=NAVY)
    d.text((24, ty + 16), "ALSO TODAY:",
           font=font(SANS_B, 20), fill=GOLD)
    para(d, (190, ty + 16),
         "China tunnel fire kills 26  •  Doha Forum: leaders warn over West "
         "Asia  •  Gukesh draws Game 10 of the World Chess final  •  "
         "Le Pen meets Meloni",
         font(SANS, 20), (247, 242, 231), 812, 26)
    d.text((24, 998), "7 December 2026 — one day, one picture.",
           font=font(SERIF_R, 17), fill=(110, 104, 88))

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
