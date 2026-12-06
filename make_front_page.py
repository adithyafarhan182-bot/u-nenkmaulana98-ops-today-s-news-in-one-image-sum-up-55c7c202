#!/usr/bin/env python3
"""Draw the Monday 7 December 2026 front page (1024x1024 PNG).

All stories are real reports from 5-6 Dec 2026 (Gaia is labelled
background, 2 Dec). Illustrations are simple vector scenes drawn
in code -- no photos, no real people.
"""
import math
import random
import textwrap

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (26, 24, 22)
MUTED = (92, 86, 78)
RED = (158, 32, 28)
NAVY = (24, 44, 74)
GOLD = (176, 124, 32)
TEAL = (18, 92, 96)
RULE = (60, 56, 50)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(draw, x, y, width, text, fnt, fill=INK, leading=None):
    leading = leading or int(fnt.size * 1.22)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, color=RED):
    draw.rectangle([x, y + 2, x + 26, y + 6], fill=color)
    draw.text((x + 34, y - 6), text, font=font(SANS_B, 15), fill=color)
    return y + 22


def source(draw, x, y, text):
    draw.text((x, y), text, font=font(SANS_B, 14), fill=MUTED)
    return y + 20


# ---- little vector scenes -------------------------------------------------

def scene_gaza(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(38, 46, 72))
    d.ellipse([x1 - 74, y0 + 16, x1 - 34, y0 + 56], fill=(238, 226, 190))
    rng = random.Random(7)
    for _ in range(46):
        sx, sy = rng.randint(x0 + 8, x1 - 8), rng.randint(y0 + 8, y0 + 70)
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(235, 235, 225))
    heights = [86, 118, 64, 132, 96, 58, 110, 78]
    bw = (x1 - x0) / len(heights)
    for i, h in enumerate(heights):
        bx = x0 + i * bw
        shade = (86, 88, 104) if i % 2 else (64, 66, 84)
        d.rectangle([bx + 3, y1 - h, bx + bw - 3, y1], fill=shade)
        for wy in range(int(y1 - h + 12), y1 - 14, 20):
            for wx in range(int(bx + 10), int(bx + bw - 12), 16):
                if rng.random() < 0.45:
                    d.rectangle([wx, wy, wx + 7, wy + 10], fill=(246, 205, 110))
    # one dark, broken tower in the middle
    mx = x0 + 3 * bw
    d.polygon([(mx + 3, y1 - 132), (mx + bw - 3, y1 - 104),
               (mx + bw - 3, y1), (mx + 3, y1)], fill=(30, 30, 38))
    d.rectangle(box, outline=RULE, width=2)


def scene_mine(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(232, 214, 180))
    d.ellipse([x0 + 18, y0 + 14, x0 + 58, y0 + 54], fill=(240, 178, 64))
    d.polygon([(x0, y1), (x0 + 120, y0 + 34), (x0 + 235, y1)], fill=(150, 108, 72))
    d.polygon([(x0 + 130, y1), (x0 + 235, y0 + 52), (x1, y1)], fill=(118, 82, 54))
    d.polygon([(x0 + 104, y0 + 52), (x0 + 120, y0 + 34), (x0 + 138, y0 + 54)],
              fill=(250, 248, 240))
    # headframe + shaft
    cx = x0 + 190
    d.line([(cx - 26, y1), (cx, y0 + 66), (cx + 26, y1)], fill=INK, width=4)
    d.line([(cx - 15, y1 - 34), (cx + 15, y1 - 34)], fill=INK, width=3)
    d.ellipse([cx - 9, y0 + 58, cx + 9, y0 + 76], outline=INK, width=3)
    d.rectangle([cx - 34, y1 - 16, cx + 34, y1], fill=(70, 60, 48))
    d.rectangle(box, outline=RULE, width=2)


def scene_tanker(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(196, 222, 232))
    d.rectangle([x0, y1 - 44, x1, y1], fill=(36, 96, 130))
    for wx in range(x0 + 10, x1 - 20, 34):
        d.arc([wx, y1 - 40, wx + 26, y1 - 22], 180, 360, fill=(210, 235, 245), width=3)
    hull_y = y1 - 62
    d.polygon([(x0 + 26, hull_y), (x1 - 30, hull_y), (x1 - 58, hull_y + 26),
               (x0 + 52, hull_y + 26)], fill=(52, 58, 66))
    d.rectangle([x0 + 44, hull_y - 16, x1 - 120, hull_y], fill=(120, 52, 44))
    d.rectangle([x1 - 104, hull_y - 40, x1 - 62, hull_y], fill=(240, 238, 230))
    d.rectangle([x1 - 96, hull_y - 32, x1 - 70, hull_y - 22], fill=NAVY)
    for fx, fh in [(x0 + 86, 34), (x0 + 122, 40), (x0 + 158, 30)]:
        d.polygon([(fx - 15, hull_y - 14), (fx, hull_y - 14 - fh),
                   (fx + 15, hull_y - 14)], fill=(232, 110, 34))
        d.polygon([(fx - 7, hull_y - 14), (fx, hull_y - 14 - fh * 0.55),
                   (fx + 7, hull_y - 14)], fill=(250, 196, 70))
    d.rectangle(box, outline=RULE, width=2)


def scene_dam(d, box):
    x0, y0, x1, y1 = box
    h = y1 - y0
    d.rectangle(box, fill=(206, 224, 238))
    d.rectangle([x0, y1 - 30, x1, y1], fill=(52, 116, 156))
    d.rectangle([x0 + 18, y0 + 34, x1 - 18, y1 - 26], fill=(128, 130, 134))
    for i in range(5):
        ax = x0 + 40 + i * 52
        d.pieslice([ax, y0 + 42, ax + 36, y1 - 16], 180, 360, fill=(88, 92, 98))
        d.rectangle([ax, y0 + 56, ax + 36, y1 - 26], fill=(88, 92, 98))
        d.line([(ax + 18, y1 - 28), (ax + 18, y1 - 4)], fill=(220, 240, 250), width=5)
    d.rectangle([x0 + 18, y0 + 26, x1 - 18, y0 + 36], fill=(70, 72, 78))
    for px in range(x0 + 30, x1 - 30, 22):
        d.line([(px, y0 + 26), (px, y0 + 15)], fill=INK, width=2)
    d.line([(x0 + 26, y0 + 15), (x1 - 26, y0 + 15)], fill=INK, width=2)
    d.rectangle(box, outline=RULE, width=2)


def scene_phone(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(238, 230, 214))
    cx = (x0 + x1) // 2
    ph = y1 - y0 - 14
    pw = int(ph * 0.52)
    top = y0 + 7
    d.rounded_rectangle([cx - pw // 2, top, cx + pw // 2, top + ph], 9,
                        fill=(30, 32, 38))
    d.rounded_rectangle([cx - pw // 2 + 5, top + 8, cx + pw // 2 - 5,
                         top + ph - 10], 5, fill=(214, 232, 240))
    for i, col in enumerate([(196, 70, 90), (70, 130, 196), (80, 170, 110),
                             (232, 160, 60), (140, 100, 190), (60, 180, 190)]):
        ix = cx - 17 + (i % 3) * 13
        iy = top + 14 + (i // 3) * 16
        d.rounded_rectangle([ix, iy, ix + 10, iy + 10], 3, fill=col)
    r = ph // 2 - 4
    cy = (y0 + y1) // 2
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=RED, width=6)
    d.line([(cx - r * 0.72, cy + r * 0.72), (cx + r * 0.72, cy - r * 0.72)],
           fill=RED, width=6)
    d.text((cx + r + 26, cy - 11), "UNDER-16s", font=font(SANS_B, 19), fill=RED)
    d.text((cx - r - 118, cy - 11), "NO ENTRY", font=font(SANS_B, 19), fill=INK)
    d.rectangle(box, outline=RULE, width=2)


def scene_galaxy(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(12, 16, 34))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    rng = random.Random(11)
    for arm in range(2):
        for t in range(150):
            ang = arm * math.pi + t * 0.055
            r = 4 + t * 0.62
            px = cx + r * math.cos(ang) * 1.55 + rng.gauss(0, 3.2)
            py = cy + r * math.sin(ang) * 0.52 + rng.gauss(0, 2.4)
            if x0 + 4 < px < x1 - 4 and y0 + 4 < py < y1 - 4:
                s = 2 if t < 90 else 3
                col = (250, 230, 180) if t < 40 else (205, 220, 250)
                d.ellipse([px, py, px + s, py + s], fill=col)
    d.ellipse([cx - 13, cy - 8, cx + 13, cy + 8], fill=(255, 240, 200))
    for _ in range(50):
        sx, sy = rng.randint(x0 + 6, x1 - 6), rng.randint(y0 + 6, y1 - 6)
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(230, 235, 250))
    d.rectangle(box, outline=RULE, width=2)


# ---- the page ---------------------------------------------------------------

def card(d, x, y, w, kick, headline, body, src, scene, color=RED, scene_h=82):
    """One small story: scene on top, then kicker/headline/body/source."""
    scene(d, (x, y, x + w, y + scene_h))
    cy = kicker(d, x, y + scene_h + 14, kick, color)
    cy = block(d, x, cy, w, headline, font(SERIF_B, 23), leading=26)
    cy = block(d, x, cy + 3, w, body, font(SERIF, 16), leading=20)
    source(d, x, cy + 4, src)
    return cy


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    L, R = 38, W - 38

    # masthead
    title = "THE WORLD TODAY"
    tf = font(SERIF_B, 64)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 24), title, font=tf, fill=INK)
    d.line([(L, 104), (R, 104)], fill=INK, width=4)
    d.line([(L, 112), (R, 112)], fill=INK, width=1)
    d.text((L, 120), "MONDAY 7 DECEMBER 2026", font=font(SANS_B, 19), fill=RED)
    right = "Overnight world reports  ·  One page, one day"
    rf = font(SANS, 16)
    d.text((R - d.textlength(right, font=rf), 122), right, font=rf, fill=MUTED)
    d.line([(L, 150), (R, 150)], fill=RULE, width=1)

    # lead story
    y = kicker(d, L, 166, "LEAD STORY  ·  GAZA CITY")
    y = block(d, L, y, 560, "Hamas military chief killed in Gaza strike",
              font(SERIF_B, 42), leading=45)
    scene_gaza(d, (632, 166, R, 356))
    d.text((632, 362), "Gaza City skyline at night (illustration).",
           font=font(SANS, 13.5), fill=MUTED)
    y = block(d, L, y + 6, 560,
              "An Israeli airstrike before dawn on Sunday killed Nafiz Sobaih, "
              "head of Hamas's military wing, in a Gaza City apartment building. "
              "Hamas confirmed his death and three other commanders'; Gaza's "
              "health ministry said six people died, including two children. "
              "Israel said Hamas was rebuilding despite the October 2025 ceasefire.",
              font(SERIF, 17.5), leading=22)
    source(d, L, y + 6, "Reuters and NPR  ·  6 December 2026")
    d.line([(L, 448), (R, 448)], fill=RULE, width=1)

    # middle row: three stories
    col_w, gap = 300, 26
    xs = [L, L + col_w + gap, L + 2 * (col_w + gap)]
    card(d, xs[0], 460, col_w, "PAKISTAN  ·  BALOCHISTAN",
         "Mine attack kills 8; Barrick halts work",
         "Militants stormed Reko Diq mine, killed eight hostages "
         "(5 Pakistanis, 2 South Africans, 1 Australian). Barrick "
         "halted work; 1,300+ staff rescued.",
         "AP and CNN  ·  6 December 2026", scene_mine, NAVY)
    card(d, xs[1], 460, col_w, "STRAIT OF HORMUZ",
         "Iran: five tankers ablaze in the strait",
         "The Guard said five tankers caught fire after explosions "
         "on unauthorised routes — unverified. UKMTO reported "
         "vessels struck near Fujairah.",
         "AP via TBS News  ·  6 December 2026", scene_tanker, TEAL)
    card(d, xs[2], 460, col_w, "UKRAINE  ·  DNIPRO RIVER",
         "Russian strikes kill 12; Kaniv dam hit",
         "Missiles hit Kyiv and the Kaniv dam, closing its only road "
         "crossing. Russia fired 25 cruise missiles and 123 drones; "
         "most were intercepted.",
         "Reuters  ·  5–6 December 2026", scene_dam, GOLD)
    for x in xs[1:]:
        d.line([(x - gap // 2, 460), (x - gap // 2, 752)], fill=(190, 182, 168), width=1)
    d.line([(L, 764), (R, 764)], fill=RULE, width=1)

    # bottom row: two wider stories
    bw = 462
    card(d, L, 776, bw, "AUSTRALIA  ·  TECHNOLOGY",
         "Teen ban hits 1.5m accounts",
         "Meta removed 1.5m+ Australian under-16 accounts in year "
         "one of the world's first such ban.",
         "Reuters  ·  6 December 2026", scene_phone, RED, scene_h=72)
    # shrink scene height effect: redraw caption-free (card already placed)
    card(d, L + bw + 28, 776, bw, "BACKGROUND  ·  SCIENCE",
         "Gaia maps two billion stars in 3D",
         "ESA's Gaia released 1.5 trillion observations of nearly two "
         "billion stars, plus 23 new dormant black holes.",
         "ESA and Nature  ·  2 December 2026", scene_galaxy, NAVY, scene_h=72)
    d.line([(L + bw + 14, 776), (L + bw + 14, 972)], fill=(190, 182, 168), width=1)

    # footer
    d.line([(L, 984), (R, 984)], fill=INK, width=2)
    foot = ("Sources named on each story. Edition of Monday 7 December 2026, "
            "from reports filed 5–6 December; Gaia labelled background.")
    ff = font(SANS, 13.5)
    d.text(((W - d.textlength(foot, font=ff)) / 2, 992), foot, font=ff, fill=MUTED)

    img.save("assets/front-page.png", optimize=True)
    print("wrote assets/front-page.png", img.size)


if __name__ == "__main__":
    main()
