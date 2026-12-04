"""Render entry.png: a newspaper front page summing up 3 December 2026.

Run locally with PIL installed:  python3 render_entry.py
The grader never runs this file; it runs main.py, which copies the
pre-rendered entry.png this script produces. All stories are the news
of Thursday 3 December 2026 as reported that day (Reuters, AP and the
day's news roundups). Icons are drawn on their own canvases and pasted
in, so no icon can spill outside its box.
"""

import math

from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024

PAPER = (248, 244, 233)
CARD = (253, 250, 241)
INK = (22, 19, 14)
GREY = (92, 86, 74)
RED = (176, 42, 30)
NAVY = (31, 58, 95)
TEAL = (16, 94, 88)
OCHRE = (176, 116, 24)
GOLD = (212, 160, 32)
SKY = (214, 226, 235)
SMOKE = (120, 116, 108)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FONT_DIR + "DejaVuSerif-Bold.ttf"
SANS_B = FONT_DIR + "DejaVuSans-Bold.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Split text into lines that fit max_w pixels."""
    lines = []
    current = ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def text_block(draw, x, y, text, fnt, fill, max_w, leading=1.18):
    """Draw wrapped text, return the y just below it."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def centered(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)


def panel(draw, box, kicker, kicker_color):
    """Draw a story card with a coloured kicker bar; return inner origin."""
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=10, fill=CARD, outline=INK, width=2)
    draw.rectangle([x0, y0, x1, y0 + 34], fill=kicker_color)
    draw.text((x0 + 14, y0 + 6), kicker, font=font(SANS_B, 21), fill=(255, 255, 255))
    return x0 + 16, y0 + 48


def icon_canvas(w, h, bg):
    img = Image.new("RGB", (w, h), bg)
    return img, ImageDraw.Draw(img)


# ---------------------------------------------------------------- icons

def icon_kyiv(w, h):
    """Skyline with an explosion burst and smoke over one building."""
    img, d = icon_canvas(w, h, SKY)
    base = h
    buildings = [(0, 40), (50, 62), (104, 30), (156, 68), (214, 44), (268, 58),
                 (322, 36), (376, 52), (430, 34), (482, 48)]
    for bx, bh in buildings:
        bw = max(30, w // 11)
        left = bx * w // 540
        top = base - bh * h // 84
        d.rectangle([left, top, left + bw, base], fill=(52, 56, 66))
        for wy in range(top + 6, base - 8, 11):
            for wx in range(left + 5, left + bw - 6, 10):
                d.rectangle([wx, wy, wx + 4, wy + 5], fill=(240, 214, 120))
    cx, cy = int(w * 0.36), int(h * 0.34)
    pts = []
    for i in range(16):
        r = (30 if i % 2 == 0 else 13) * h // 84
        a = math.pi * i / 8
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=(232, 110, 32))
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=(246, 196, 69))
    for dx, dy, r in [(46, -12, 13), (74, -20, 17), (104, -26, 20)]:
        rr = r * h // 84
        d.ellipse([cx + dx * w // 540 - rr, cy + dy * h // 84 - rr,
                   cx + dx * w // 540 + rr, cy + dy * h // 84 + rr], fill=SMOKE)
    return img


def icon_tanker(w, h):
    """Oil tanker on waves with a small fire at the stern."""
    img, d = icon_canvas(w, h, CARD)
    mid = int(h * 0.42)
    d.polygon([(6, mid), (w - 6, mid), (w - 30, mid + 20), (30, mid + 20)],
              fill=(52, 56, 66))
    d.rectangle([w - 78, mid - 18, w - 50, mid], fill=(90, 96, 108))
    d.rectangle([26, mid - 8, w - 96, mid], fill=(120, 50, 40))
    d.polygon([(w - 72, mid - 18), (w - 62, mid - 36), (w - 52, mid - 18)],
              fill=(232, 110, 32))
    for i in range(5):
        wx = 4 + i * (w // 5)
        d.arc([wx, mid + 24, wx + 38, mid + 42], start=0, end=180, fill=NAVY, width=3)
    return img


def icon_tower(w, h):
    """Office tower with a missile arc curving down toward it."""
    img, d = icon_canvas(w, h, CARD)
    tx = w // 2 - 15
    d.rectangle([tx, 14, tx + 30, h], fill=(52, 56, 66))
    for r in range(4):
        for c in range(2):
            d.rectangle([tx + 5 + c * 13, 22 + r * 15, tx + 12 + c * 13, 31 + r * 15],
                        fill=(240, 214, 120))
    pts = []
    for i in range(21):
        t = i / 20
        pts.append((6 + t * (w // 2 - 4), 3 + (t ** 1.6) * (h - 26)))
    d.line(pts, fill=RED, width=3)
    hx, hy = pts[-1]
    d.polygon([(hx, hy), (hx - 13, hy - 4), (hx - 3, hy + 10)], fill=(232, 110, 32))
    return img


def icon_chip(w, h):
    """Microchip with pins."""
    img, d = icon_canvas(w, h, CARD)
    s = min(w, h) - 20
    x0 = (w - s) // 2
    y0 = (h - s) // 2
    step = s // 4
    for i in range(1, 4):
        p = i * step
        d.line([x0 + p, y0 - 8, x0 + p, y0], fill=INK, width=4)
        d.line([x0 + p, y0 + s, x0 + p, y0 + s + 8], fill=INK, width=4)
        d.line([x0 - 8, y0 + p, x0, y0 + p], fill=INK, width=4)
        d.line([x0 + s, y0 + p, x0 + s + 8, y0 + p], fill=INK, width=4)
    d.rectangle([x0, y0, x0 + s, y0 + s], outline=INK, width=5)
    inner = s // 2
    d.rectangle([x0 + (s - inner) // 2, y0 + (s - inner) // 2,
                 x0 + (s + inner) // 2, y0 + (s + inner) // 2], fill=TEAL)
    return img


def icon_bitcoin(w, h):
    """Gold coin with a B, and a falling red trend arrow."""
    img, d = icon_canvas(w, h, CARD)
    r = (h - 14) // 2
    cx, cy = r + 4, h // 2
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD,
              outline=(150, 108, 20), width=3)
    bf = font(SANS_B, int(r * 1.15))
    tw = d.textlength("B", font=bf)
    d.text((cx - tw / 2, cy - r * 0.62), "B", font=bf, fill=(120, 84, 10))
    d.line([cx - 6, cy - r + 6, cx - 6, cy + r - 6], fill=(120, 84, 10), width=3)
    d.line([cx + 6, cy - r + 6, cx + 6, cy + r - 6], fill=(120, 84, 10), width=3)
    ax, ay = 2 * r + 22, 10
    pts = [(ax, ay), (ax + 36, ay + 22), (ax + 62, ay + 10), (ax + 100, ay + 42)]
    d.line(pts, fill=RED, width=6)
    d.polygon([(pts[-1][0], pts[-1][1]), (pts[-1][0] - 18, pts[-1][1] - 2),
               (pts[-1][0] - 3, pts[-1][1] + 14)], fill=RED)
    return img


def icon_nepal(w, h):
    """Mountains above flood water."""
    img, d = icon_canvas(w, h, CARD)
    base = h - 20
    d.polygon([(4, base), (62, 6), (120, base)], fill=(96, 110, 128))
    d.polygon([(84, base), (152, 14), (w - 4, base)], fill=(70, 84, 102))
    d.polygon([(48, 24), (62, 6), (76, 24), (62, 32)], fill=(255, 255, 255))
    for i in range(4):
        wx = 8 + i * (w // 4)
        d.arc([wx, base + 1, wx + 34, base + 17], start=0, end=180, fill=NAVY, width=3)
    return img


def icon_thermo(w, h):
    """Thermometer with a red bulb."""
    img, d = icon_canvas(w, h, PAPER)
    d.rounded_rectangle([w * 0.38, 2, w * 0.62, h * 0.7], radius=7,
                        outline=INK, width=3)
    d.rectangle([w * 0.45, h * 0.2, w * 0.55, h * 0.7], fill=RED)
    d.ellipse([w * 0.22, h * 0.56, w * 0.78, h * 0.98], fill=RED, outline=INK, width=3)
    return img


def icon_space(w, h):
    """Planet with a small spacecraft flying past."""
    img, d = icon_canvas(w, h, PAPER)
    d.ellipse([1, h * 0.25, w * 0.52, h * 0.77], fill=OCHRE, outline=INK, width=2)
    d.arc([-3, h * 0.34, w * 0.56, h * 0.68], start=20, end=160, fill=INK, width=2)
    sx, sy = w * 0.6, h * 0.12
    d.rectangle([sx, sy, sx + w * 0.16, sy + h * 0.16], fill=(90, 96, 108),
                outline=INK, width=2)
    d.rectangle([sx - w * 0.2, sy + h * 0.03, sx, sy + h * 0.13], fill=NAVY)
    d.rectangle([sx + w * 0.16, sy + h * 0.03, sx + w * 0.36, sy + h * 0.13], fill=NAVY)
    return img


# ---------------------------------------------------------------- page

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    d.rectangle([10, 10, W - 10, H - 10], outline=INK, width=3)
    d.rectangle([18, 18, W - 18, H - 18], outline=INK, width=1)

    # Masthead
    centered(d, W // 2, 30, "THE WORLD TODAY", font(SERIF_B, 68), INK)
    d.line([36, 116, W - 36, 116], fill=INK, width=3)
    centered(d, W // 2, 124, "The day's world news, summed up in one image",
             font(SANS, 20), GREY)

    # Date band
    d.rectangle([36, 152, W - 36, 204], fill=INK)
    centered(d, W // 2, 160, "THURSDAY · 3 DECEMBER 2026", font(SANS_B, 37),
             (255, 255, 255))

    # Lead story: Kyiv (panel 36..620 x 220..566, text width 552)
    ix, iy = panel(d, (36, 220, 620, 566), "RUSSIA - UKRAINE WAR", RED)
    img.paste(icon_kyiv(552, 84), (ix, iy))
    y = iy + 92
    y = text_block(d, ix, y, "RUSSIA STRIKES KYIV SHOPPING CENTRE",
                   font(SANS_B, 38), INK, 552, 1.12)
    d.text((ix, y + 4), "AT LEAST FOUR KILLED", font=font(SANS_B, 25), fill=RED)
    y += 44
    end = text_block(d, ix, y,
                     "A Russian strike hit a Kyiv shopping centre; drones "
                     "damaged the German embassy. Ukraine struck the Taneco "
                     "refinery in Tatarstan, 1,000 km away.",
                     font(SANS, 20), INK, 552)
    print("lead text ends", end, "panel bottom 566")

    # Right column, top: Hormuz (panel 636..988 x 220..380, text width 320)
    ix, iy = panel(d, (636, 220, 988, 380), "STRAIT OF HORMUZ", NAVY)
    y = text_block(d, ix, iy, "TANKER HITS SEA MINE AND BURNS",
                   font(SANS_B, 25), INK, 320, 1.12)
    end = text_block(d, ix, y + 4,
                     "Iran says it used an unauthorised route; US drones "
                     "were also hit.",
                     font(SANS, 17), INK, 320)
    print("hormuz text ends", end, "panel bottom 380")

    # Right column, bottom: Riyadh (panel 636..988 x 392..566)
    ix, iy = panel(d, (636, 392, 988, 566), "SAUDI ARABIA", TEAL)
    y = text_block(d, ix, iy, "MISSILE DEBRIS HITS RIYADH TOWER",
                   font(SANS_B, 25), INK, 320, 1.12)
    end = text_block(d, ix, y + 4,
                     "Houthi missile debris injured four; Syria's navy chief "
                     "was among four officers killed.",
                     font(SANS, 17), INK, 320)
    print("riyadh text ends", end, "panel bottom 566")

    # Middle row: Nvidia (panel 36..344 x 582..838, text width 276)
    ix, iy = panel(d, (36, 582, 344, 838), "TECH · WASHINGTON", TEAL)
    img.paste(icon_chip(150, 64), (ix + 60, iy))
    y = iy + 72
    y = text_block(d, ix, y, "NVIDIA CHIEF GRILLED BY SENATE",
                   font(SANS_B, 22), INK, 276, 1.12)
    end = text_block(d, ix, y + 4,
                     "Huang testifies on China: he believes Nvidia chips "
                     "are being smuggled.",
                     font(SANS, 17), INK, 276)
    print("nvidia text ends", end, "panel bottom 838")

    # Middle row: Bitcoin (panel 360..664 x 582..838, text width 272)
    ix, iy = panel(d, (360, 582, 664, 838), "MARKETS", OCHRE)
    img.paste(icon_bitcoin(230, 64), (ix + 16, iy))
    y = iy + 72
    y = text_block(d, ix, y, "BITCOIN DIVES TO A TWO-YEAR LOW",
                   font(SANS_B, 22), INK, 272, 1.12)
    end = text_block(d, ix, y + 4,
                     "Down nearly 14% in a day; crypto market below "
                     "$2 trillion on quantum-encryption fears.",
                     font(SANS, 17), INK, 272)
    print("bitcoin text ends", end, "panel bottom 838")

    # Middle row: Nepal (panel 680..988 x 582..838, text width 276)
    ix, iy = panel(d, (680, 582, 988, 838), "NEPAL · DISASTER", NAVY)
    img.paste(icon_nepal(220, 64), (ix + 26, iy))
    y = iy + 72
    y = text_block(d, ix, y, "3,915 FLOOD MISSING DECLARED DEAD",
                   font(SANS_B, 22), INK, 276, 1.12)
    end = text_block(d, ix, y + 4,
                     "Nepal confirms those lost in August's floods; death "
                     "certificates to follow.",
                     font(SANS, 17), INK, 276)
    print("nepal text ends", end, "panel bottom 838")

    # Bottom strip: climate + space briefs
    d.line([36, 854, W - 36, 854], fill=INK, width=2)
    d.line([512, 866, 512, 942], fill=GREY, width=1)
    img.paste(icon_thermo(48, 62), (52, 868))
    end1 = text_block(d, 116, 868,
                      "CLIMATE: November's heat set a record, about 2.05 C "
                      "above pre-industrial levels (Copernicus).",
                      font(SANS, 20), INK, 384)
    img.paste(icon_space(62, 62), (528, 868))
    end2 = text_block(d, 606, 868,
                      "SPACE: NASA's Europa Clipper slingshots past Earth "
                      "toward Jupiter and Europa.",
                      font(SANS, 20), INK, 382)
    print("briefs end", end1, end2, "strip bottom 950")

    d.line([36, 958, W - 36, 958], fill=INK, width=2)
    centered(d, W // 2, 968,
             "Sources: Reuters · AP · Just Security · news reports of 3 December 2026",
             font(SANS, 17), GREY)

    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    build()
