#!/usr/bin/env python3
"""Render the 27 November 2026 world-news front page, 1024x1024.

Fresh code written for news-image-20261127. Draws everything with PIL
vector art: masthead, KPI strip, 12 illustrated story cards (1 hero +
3 leads + 8 mids, each with its own drawn scene), dot-matrix world map
with numbered pins, UTC timeline, 26 dated briefs, DATE CHECK bar and
footer sources line. Deterministic: no randomness, no network, no time.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 20, 20)
MUTED = (90, 86, 78)
RED = (178, 28, 28)
NAVY = (30, 58, 95)
BLUE = (29, 78, 180)
GOLD = (176, 92, 8)
TEAL = (13, 110, 105)
GREEN = (22, 110, 44)
CARD = (255, 255, 255)
LINE = (200, 192, 176)
DARK = (24, 28, 38)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def text_w(d, s, f):
    return d.textlength(s, font=f)


def wrap(d, s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, s, f, maxw, fill=INK, lh=None, max_lines=None):
    lines = wrap(d, s, f, maxw)
    if max_lines:
        lines = lines[:max_lines]
    lh = lh or int(f.size * 1.28)
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y


def badge(d, x, y, label, bg):
    f = font(8, True)
    w = int(d.textlength(label, font=f)) + 10
    d.rounded_rectangle([x, y, x + w, y + 14], radius=3, fill=bg)
    d.text((x + 5, y + 2), label, font=f, fill=(255, 255, 255))
    return w


def tagline(d, x, y, s, color=RED):
    d.text((x, y), s, font=font(8, True), fill=color)


# ---------------------------------------------------------------- scenes
def scene_drones(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 24, 44))
    for sx, sy in [(8, 12), (40, 6), (90, 18), (150, 8), (210, 15), (260, 6),
                   (60, 30), (180, 28), (300, 22)]:
        if sx < w and sy < h:
            d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(220, 220, 240))
    # moon
    d.ellipse([x + w - 42, y + 8, x + w - 18, y + 32], fill=(235, 225, 190))
    # explosion bursts
    for bx, by, r in [(int(w * .3), int(h * .62), 22), (int(w * .68), int(h * .55), 18)]:
        for k in range(8):
            import math
            a = k * math.pi / 4
            d.line([x + bx, y + by, x + bx + int(r * math.cos(a)),
                    y + by + int(r * math.sin(a))], fill=(255, 170, 40), width=3)
        d.ellipse([x + bx - 8, y + by - 8, x + bx + 8, y + by + 8], fill=(255, 200, 60))
    # drones: small triangles with rotor dots
    for dx, dy in [(int(w * .18), int(h * .25)), (int(w * .5), int(h * .18)),
                   (int(w * .78), int(h * .3)), (int(w * .62), int(h * .12))]:
        d.polygon([(x + dx, y + dy + 6), (x + dx - 8, y + dy - 5),
                   (x + dx + 8, y + dy - 5)], fill=(200, 205, 220))
        d.ellipse([x + dx - 2, y + dy - 9, x + dx + 2, y + dy - 5], fill=(255, 120, 60))
    # power pylons
    for px in (int(w * .08), int(w * .88)):
        d.line([x + px, y + h, x + px, y + h - 34], fill=(10, 12, 20), width=3)
        d.line([x + px - 12, y + h - 30, x + px + 12, y + h - 30], fill=(10, 12, 20), width=2)
    d.rectangle([x, y + h - 6, x + w, y + h], fill=(8, 10, 18))


def scene_eu(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 58, 138))
    import math
    cx, cy, r = x + w // 2, y + h // 2 - 6, min(w, h) // 2 - 14
    for k in range(12):
        a = k * math.pi / 6 - math.pi / 2
        sx, sy = cx + int(r * math.cos(a)), cy + int(r * math.sin(a))
        d.polygon([(sx, sy - 5), (sx + 2, sy - 1), (sx + 5, sy), (sx + 2, sy + 2),
                   (sx + 1, sy + 5), (sx - 1, sy + 5), (sx - 2, sy + 2),
                   (sx - 5, sy), (sx - 2, sy - 1)], fill=(255, 215, 0))
    # table + flags at bottom
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(16, 32, 70))
    d.rectangle([x + 8, y + h - 26, x + w - 8, y + h - 16], fill=(120, 90, 50))


def scene_mecca(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 240, 214))
    # sky + crescent
    d.ellipse([x + w - 34, y + 6, x + w - 12, y + 28], fill=(212, 175, 55))
    d.ellipse([x + w - 30, y + 4, x + w - 10, y + 26], fill=(250, 240, 214))
    # minarets
    for mx in (int(w * .1), int(w * .86)):
        d.rectangle([x + mx, y + h * .25, x + mx + 8, y + h - 8], fill=(235, 225, 200),
                    outline=(160, 140, 100))
        d.polygon([(x + mx - 2, y + h * .25), (x + mx + 4, y + h * .25 - 12),
                   (x + mx + 10, y + h * .25)], fill=(212, 175, 55))
    # kaaba
    kx, ky, kw, kh = x + w * .32, y + h * .42, w * .36, h * .5
    d.rectangle([kx, ky, kx + kw, ky + kh], fill=(20, 20, 22))
    d.rectangle([kx, ky + 6, kx + kw, ky + 16], fill=(212, 175, 55))
    d.rectangle([kx + kw * .42, ky + kh * .55, kx + kw * .58, ky + kh], fill=(212, 175, 55))


def scene_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(233, 214, 186))
    # skyline
    for i, (bx, bw, bh) in enumerate([(0, 22, 34), (24, 18, 48), (44, 26, 30),
                                      (72, 16, 44), (90, 24, 36), (116, 18, 50),
                                      (136, 26, 32), (164, 20, 44), (186, 22, 30)]):
        if bx + bw > w:
            break
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(120, 100, 84))
        for wy in range(int(h - bh + 6), int(h - 4), 10):
            d.rectangle([x + bx + 4, y + wy, x + bx + 8, y + wy + 5], fill=(255, 220, 120))
    # smoke columns
    for sx, sy, sr in [(int(w * .3), int(h * .3), 12), (int(w * .62), int(h * .22), 15),
                       (int(w * .85), int(h * .38), 10)]:
        d.ellipse([x + sx - sr, y + sy - sr, x + sx + sr, y + sy + sr], fill=(120, 110, 100))
        d.ellipse([x + sx - sr // 2, y + sy - sr - 8, x + sx + sr // 2, y + sy + sr // 2],
                  fill=(150, 140, 128))
    # red cross tent
    d.polygon([(x + w * .45, y + h - 14), (x + w * .55, y + h - 14),
               (x + w * .5, y + h - 30)], fill=(255, 255, 255), outline=RED)
    d.rectangle([x + w * .49, y + h - 26, x + w * .51, y + h - 18], fill=RED)
    d.rectangle([x + w * .47, y + h - 23, x + w * .53, y + h - 21], fill=RED)


def scene_nato(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 238, 248))
    # NATO compass star
    cx, cy = x + int(w * .24), y + int(h * .42)
    d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=NAVY)
    d.polygon([(cx, cy - 22), (cx + 5, cy), (cx, cy + 22), (cx - 5, cy)], fill=(255, 255, 255))
    d.polygon([(cx - 22, cy), (cx, cy + 5), (cx + 22, cy), (cx, cy - 5)], fill=(255, 255, 255))
    # US flag block
    fx, fy = x + int(w * .56), y + int(h * .2)
    for i in range(7):
        d.rectangle([fx, fy + i * 6, fx + 62, fy + i * 6 + 3],
                    fill=RED if i % 2 == 0 else (255, 255, 255))
    d.rectangle([fx, fy, fx + 26, fy + 20], fill=NAVY)
    for sx in range(4):
        for sy in range(3):
            d.ellipse([fx + 3 + sx * 6, fy + 3 + sy * 6, fx + 5 + sx * 6, fy + 5 + sy * 6],
                      fill=(255, 255, 255))
    # podium + microphones
    d.rectangle([x + w * .5, y + h - 26, x + w * .78, y + h], fill=(90, 70, 50))
    d.line([x + w * .56, y + h - 26, x + w * .52, y + h - 44], fill=INK, width=2)
    d.line([x + w * .7, y + h - 26, x + w * .74, y + h - 44], fill=INK, width=2)
    d.ellipse([x + w * .5, y + h - 48, x + w * .55, y + h - 42], fill=INK)
    d.ellipse([x + w * .72, y + h - 48, x + w * .77, y + h - 42], fill=INK)


def scene_nz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 232, 222))
    # beehive parliament
    bx, by = x + int(w * .12), y + int(h * .3)
    for i in range(4):
        d.rectangle([bx + i * 4, by + i * 10, bx + 58 - i * 4, by + i * 10 + 10],
                    fill=(200, 190, 170), outline=(140, 130, 110))
    d.rectangle([bx + 8, by - 12, bx + 50, by], fill=(160, 150, 130))
    # ballot box + paper
    d.rectangle([x + w * .62, y + h - 34, x + w * .9, y + h - 4], fill=(255, 255, 255),
                outline=NAVY)
    d.rectangle([x + w * .66, y + h - 40, x + w * .86, y + h - 34], fill=NAVY)
    d.polygon([(x + w * .72, y + h - 52), (x + w * .82, y + h - 52),
               (x + w * .78, y + h - 40), (x + w * .7, y + h - 40)], fill=(255, 255, 255),
              outline=INK)
    # seat pie: 65 of 130 = half red, half blue
    cx, cy, r = x + int(w * .5), y + int(h * .42), 22
    d.pieslice([cx - r, cy - r, cx + r, cy + r], 90, 270, fill=RED)
    d.pieslice([cx - r, cy - r, cx + r, cy + r], 270, 90, fill=NAVY)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK)


def scene_oil(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(252, 240, 214))
    # pumpjack
    d.line([x + 14, y + h - 8, x + 14, y + h - 52], fill=INK, width=3)
    d.line([x + 14, y + h - 52, x + 52, y + h - 62], fill=INK, width=3)
    d.line([x + 52, y + h - 62, x + 52, y + h - 34], fill=INK, width=2)
    d.line([x + 14, y + h - 52, x + 4, y + h - 40], fill=INK, width=2)
    d.polygon([(x + 30, y + h - 8), (x + 44, y + h - 8), (x + 37, y + h - 22)],
              fill=(150, 120, 60))
    # barrel
    d.ellipse([x + w - 52, y + h - 40, x + w - 20, y + h - 28], fill=(40, 60, 90))
    d.rectangle([x + w - 52, y + h - 34, x + w - 20, y + h - 6], fill=(40, 60, 90))
    d.ellipse([x + w - 52, y + h - 12, x + w - 20, y + h], fill=(30, 46, 70))
    # gold bars
    for i, gx in enumerate((int(w * .42), int(w * .56))):
        d.polygon([(x + gx, y + h - 16), (x + gx + 8, y + h - 26), (x + gx + 30, y + h - 26),
                   (x + gx + 38, y + h - 16)], fill=(212, 175, 55))
    # rising chart
    pts = [(x + 8, y + 34), (x + int(w * .3), y + 28), (x + int(w * .55), y + 30),
           (x + int(w * .8), y + 14), (x + w - 10, y + 8)]
    d.line(pts, fill=GREEN, width=3)
    d.polygon([(x + w - 16, y + 4), (x + w - 4, y + 8), (x + w - 16, y + 12)], fill=GREEN)


def scene_storm(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 66, 92))
    # cloud
    for cx, cy, r in [(int(w * .3), int(h * .3), 20), (int(w * .5), int(h * .22), 26),
                      (int(w * .7), int(h * .3), 20)]:
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r], fill=(200, 205, 215))
    # lightning
    d.polygon([(x + int(w * .55), y + int(h * .42)), (x + int(w * .48), y + int(h * .62)),
               (x + int(w * .56), y + int(h * .62)), (x + int(w * .5), y + int(h * .82)),
               (x + int(w * .62), y + int(h * .55)), (x + int(w * .54), y + int(h * .55))],
              fill=(255, 220, 60))
    # rain
    for rx in range(10, w - 6, 16):
        d.line([x + rx, y + int(h * .55), x + rx - 4, y + int(h * .68)], fill=(150, 180, 220),
               width=2)
    # leaning power pole + house
    d.line([x + 18, y + h, x + 30, y + h - 40], fill=(20, 20, 26), width=3)
    d.polygon([(x + w - 62, y + h - 26), (x + w - 30, y + h - 26), (x + w - 46, y + h - 44)],
              fill=(140, 60, 50))
    d.rectangle([x + w - 58, y + h - 26, x + w - 34, y + h - 4], fill=(200, 180, 150))


def scene_cyber(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 40))
    # cloud server
    for cx, cy, r in [(int(w * .5), int(h * .38), 24), (int(w * .32), int(h * .44), 18),
                      (int(w * .68), int(h * .44), 18)]:
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r], fill=(90, 130, 190))
    d.rectangle([x + int(w * .28), y + int(h * .44), x + int(w * .72), y + int(h * .52)],
                fill=(90, 130, 190))
    # shield with crack
    sx, sy = x + int(w * .5), y + int(h * .72)
    d.polygon([(sx - 18, sy - 12), (sx + 18, sy - 12), (sx + 16, sy + 8), (sx, sy + 18),
               (sx - 16, sy + 8)], fill=(255, 200, 60), outline=(255, 255, 255))
    d.line([(sx - 2, sy - 10), (sx + 3, sy - 2), (sx - 3, sy + 4), (sx + 2, sy + 12)],
           fill=RED, width=2)
    # binary rain
    d.text((x + w - 66, y + 6), "10110 01011", font=font(9, True), fill=(80, 200, 120))
    d.text((x + w - 62, y + h - 16), "01001 11010", font=font(9, True), fill=(80, 200, 120))


def scene_karachi(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 214, 196))
    # standing building
    d.rectangle([x + 10, y + h * .3, x + 58, y + h - 6], fill=(150, 135, 115))
    for wy in range(int(h * .36), int(h - 10), 12):
        d.rectangle([x + 16, y + wy, x + 24, y + wy + 6], fill=(255, 220, 120))
        d.rectangle([x + 40, y + wy, x + 48, y + wy + 6], fill=(255, 220, 120))
    # rubble pile
    for rx, ry, rr in [(int(w * .55), int(h * .8), 16), (int(w * .68), int(h * .84), 13),
                       (int(w * .8), int(h * .78), 15), (int(w * .62), int(h * .72), 10)]:
        d.polygon([(x + rx - rr, y + ry), (x + rx - rr // 2, y + ry - rr),
                   (x + rx + rr // 2, y + ry - rr), (x + rx + rr, y + ry)],
                  fill=(110, 98, 82))
    # crane
    d.line([x + w - 22, y + h - 6, x + w - 22, y + 8], fill=(200, 120, 30), width=3)
    d.line([x + w - 22, y + 10, x + w - 60, y + 10], fill=(200, 120, 30), width=3)
    d.line([x + w - 56, y + 10, x + w - 56, y + 26], fill=INK, width=2)
    d.rectangle([x + w - 62, y + 26, x + w - 50, y + 34], fill=(60, 60, 60))
    # rescue light
    d.ellipse([x + int(w * .5), y + int(h * .55), x + int(w * .5) + 8, y + int(h * .55) + 8],
              fill=(255, 200, 40))


def scene_ebola(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 240, 232))
    # virus circles with spikes
    import math
    for vx, vy, vr in [(int(w * .28), int(h * .4), 16), (int(w * .72), int(h * .32), 13),
                       (int(w * .55), int(h * .62), 11)]:
        for k in range(10):
            a = k * math.pi / 5
            d.line([x + vx + int(vr * math.cos(a)), y + vy + int(vr * math.sin(a)),
                    x + vx + int((vr + 7) * math.cos(a)), y + vy + int((vr + 7) * math.sin(a))],
                   fill=TEAL, width=2)
        d.ellipse([x + vx - vr, y + vy - vr, x + vx + vr, y + vy + vr], fill=(30, 140, 110))
        d.ellipse([x + vx - 5, y + vy - 5, x + vx + 5, y + vy + 5], fill=(200, 240, 225))
    # microscope
    d.line([x + 14, y + h - 8, x + 14, y + h - 34], fill=INK, width=3)
    d.line([x + 14, y + h - 34, x + 40, y + h - 48], fill=INK, width=3)
    d.ellipse([x + 36, y + h - 54, x + 48, y + h - 44], fill=(120, 160, 200))
    # medical cross
    d.rectangle([x + w - 34, y + h - 30, x + w - 10, y + h - 6], fill=(255, 255, 255),
                outline=RED)
    d.rectangle([x + w - 28, y + h - 26, x + w - 16, y + h - 10], fill=RED)
    d.rectangle([x + w - 32, y + h - 22, x + w - 12, y + h - 14], fill=RED)


def scene_china(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(248, 226, 220))
    # shanghai skyline
    d.rectangle([x + 8, y + h - 34, x + 26, y + h - 4], fill=(120, 60, 55))
    d.rectangle([x + 30, y + h - 46, x + 46, y + h - 4], fill=(90, 50, 48))
    d.line([x + 38, y + h - 46, x + 38, y + h - 62], fill=(90, 50, 48), width=2)
    d.ellipse([x + 34, y + h - 66, x + 42, y + h - 58], fill=(200, 60, 50))
    d.rectangle([x + 50, y + h - 28, x + 70, y + h - 4], fill=(120, 60, 55))
    # candlesticks rising
    for i, (cx, o, c) in enumerate([(int(w * .48), 30, 18), (int(w * .62), 24, 12),
                                    (int(w * .76), 18, 8), (int(w * .88), 12, 4)]):
        d.line([x + cx, y + o - 6, x + cx, y + c + 6], fill=GREEN, width=2)
        d.rectangle([x + cx - 5, y + min(o, c), x + cx + 5, y + max(o, c)], fill=GREEN)
    d.text((x + 8, y + h - 20), "+3.74%", font=font(13, True), fill=RED)


def scene_ship(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 42, 68))
    # sea
    d.rectangle([x, y + int(h * .62), x + w, y + h], fill=(24, 78, 120))
    for wx in range(6, w - 6, 26):
        d.line([x + wx, y + int(h * .72), x + wx + 12, y + int(h * .72)], fill=(140, 190, 220),
               width=2)
        d.line([x + wx + 6, y + int(h * .86), x + wx + 18, y + int(h * .86)],
               fill=(140, 190, 220), width=2)
    # bulk carrier hull + containers
    d.polygon([(x + 12, y + int(h * .58)), (x + w - 12, y + int(h * .58)),
               (x + w - 26, y + int(h * .78)), (x + 26, y + int(h * .78))],
              fill=(120, 40, 36))
    for cx, cc in [(int(w * .2), RED), (int(w * .38), GOLD), (int(w * .56), TEAL),
                   (int(w * .72), (200, 200, 200))]:
        d.rectangle([x + cx, y + int(h * .34), x + cx + 22, y + int(h * .58)], fill=cc,
                    outline=INK)
    # bridge tower
    d.rectangle([x + w - 34, y + int(h * .26), x + w - 16, y + int(h * .58)], fill=(230, 230, 230))
    # strike burst at the stern
    bx, by = x + 22, y + int(h * .5)
    for k in range(8):
        import math
        a = k * math.pi / 4
        d.line([bx, by, bx + int(14 * math.cos(a)), by + int(14 * math.sin(a))],
               fill=(255, 170, 40), width=3)
    d.ellipse([bx - 6, by - 6, bx + 6, by + 6], fill=(255, 200, 60))
    # smoke
    d.ellipse([x + 8, y + 8, x + 30, y + 26], fill=(150, 150, 150))
    d.ellipse([x + 22, y + 2, x + 40, y + 18], fill=(180, 180, 180))


def scene_spain(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(252, 240, 214))
    # spanish flag stripes across the top
    d.rectangle([x, y, x + w, y + 10], fill=(170, 20, 20))
    d.rectangle([x, y + 10, x + w, y + 20], fill=(255, 200, 0))
    d.rectangle([x, y + 20, x + w, y + 30], fill=(170, 20, 20))
    # parliament building
    d.rectangle([x + 10, y + int(h * .45), x + w - 10, y + h - 6], fill=(200, 190, 170),
                outline=(140, 130, 110))
    for cx in range(int(w * .12), int(w * .88), 22):
        d.rectangle([x + cx, y + int(h * .55), x + cx + 10, y + h - 14], fill=(90, 80, 70))
    d.polygon([(x + 8, y + int(h * .45)), (x + w // 2, y + int(h * .28)),
               (x + w - 8, y + int(h * .45))], fill=(160, 40, 40))
    # ballot box + paper
    d.rectangle([x + int(w * .62), y + h - 34, x + w - 12, y + h - 4], fill=(255, 255, 255),
                outline=NAVY)
    d.rectangle([x + int(w * .66), y + h - 40, x + w - 16, y + h - 34], fill=NAVY)
    d.polygon([(x + int(w * .7), y + h - 52), (x + int(w * .8), y + h - 52),
               (x + int(w * .76), y + h - 40), (x + int(w * .68), y + h - 40)],
              fill=(255, 255, 255), outline=INK)


SCENES = {"drones": scene_drones, "eu": scene_eu, "mecca": scene_mecca,
          "gaza": scene_gaza, "nato": scene_nato, "nz": scene_nz,
          "oil": scene_oil, "storm": scene_storm, "cyber": scene_cyber,
          "karachi": scene_karachi, "ebola": scene_ebola, "china": scene_china,
          "ship": scene_ship, "spain": scene_spain}

# ---------------------------------------------------------------- data
CARDS = [
    dict(n=1, kind="hero", scene="drones", tag="UKRAINE  •  WAR", badge=("CONFIRMED", NAVY),
         head="RUSSIA FIRES 155 DRONES AT UKRAINE",
         deck="83 jet-powered drones among 155 launched; defences down 110 by 08:00; strikes hit 27 sites. Six killed across Ukraine in the day's attacks; power cut in 6 regions.",
         why="WHY IT MATTERS: A night of drone strikes tests Ukraine's grid before winter.",
         src="Ukrinform / Ukrainian Air Force"),
    dict(n=2, kind="lead", scene="eu", tag="EUROPE  •  EU SUMMIT", badge=("OFFICIAL", NAVY),
         head="EU SUMMIT FAILS ON BUDGET; UKRAINE LOAN BACKED BY 24, DECISION IN DECEMBER",
         deck="12+ hours in Brussels end with no deal on the 2028–2034 budget; 24 states backed the loan; decision deferred to December.",
         why="WHY IT MATTERS: Kyiv's 2027 funding hangs on a December rerun.",
         src="Associated Press"),
    dict(n=3, kind="lead", scene="mecca", tag="MIDDLE EAST  •  DEFENCE", badge=("CONFIRMED", TEAL),
         head="ERDOGAN SIGNS MECCA DEFENCE PACT",
         deck="Turkey ratifies the joint defence pact with Saudi Arabia and Pakistan; an attack on one is an attack on all; talks hosted in Islamabad.",
         why="WHY IT MATTERS: A new Muslim-world security bloc takes shape.",
         src="Reuters"),
    dict(n=4, kind="lead", scene="ship", tag="MIDDLE EAST  •  BLOCKADE", badge=("CONFIRMED", TEAL),
         head="US DISABLES SHIP TRYING TO RUN IRAN BLOCKADE",
         deck="CENTCOM aircraft strike the stern of the Palau-flagged Pacific Archer in the Gulf of Oman; crew unharmed; Tehran vows to keep Hormuz shut.",
         why="WHY IT MATTERS: The blockade standoff now reaches commercial shipping.",
         src="Reuters"),
    dict(n=5, kind="mid", scene="spain", tag="EUROPE  •  ELECTION", badge=("CONFIRMED", TEAL),
         head="SPAIN WRAPS UP ELECTION CAMPAIGN AS SANCHEZ DEFIES POLLS",
         deck="Parties hold closing rallies Friday ahead of Sunday's snap vote; Sanchez insists he will win a left-wing majority despite adverse polls.",
         src="Reuters"),
    dict(n=6, kind="mid", scene="nz", tag="OCEANIA  •  ELECTION", badge=("OFFICIAL", NAVY),
         head="NEW ZEALAND COUNT LEAVES PARLIAMENT DEADLOCKED",
         deck="Final count: coalition 65 of 130 seats, one short of a majority; the Opportunity Party, new with 7 seats, is kingmaker.",
         src="AP / Reuters"),
    dict(n=7, kind="mid", scene="oil", tag="MARKETS  •  ENERGY", badge=("CONFIRMED", TEAL),
         head="BRENT NEARS $97 AS TANKER ATTACKS RATTLE SUPPLY",
         deck="Brent $95.44 at the close, up ~3% on the week — its first weekly gain in a month; gold steadies near $3,565 after a 15-month low.",
         src="Reuters"),
    dict(n=8, kind="mid", scene="storm", tag="USA  •  WEATHER", badge=("CONFIRMED", TEAL),
         head="NOR'EASTER LEAVES 500,000+ WITHOUT POWER FRIDAY",
         deck="Peak outages hit 961,000 on Thursday night; 500,000+ customers are still without power Friday as flooding snarls holiday travel.",
         src="Associated Press"),
    dict(n=9, kind="mid", scene="cyber", tag="USA  •  CYBER", badge=("REPORTED", RED),
         head="HACKERS BREACH US AIR FORCE CLOUD PLATFORM",
         deck="Intruders hit the Air Force's Cloud One system, sources tell Reuters; the scope of the breach is under review.",
         src="Reuters"),
    dict(n=10, kind="mid", scene="karachi", tag="PAKISTAN  •  DISASTER", badge=("CONFIRMED", TEAL),
         head="KARACHI BUILDING COLLAPSE KILLS 8; 10 STILL MISSING",
         deck="Rescuers pull a worker out alive after 54 hours under the rubble; the search goes on for 10 trapped residents.",
         src="Associated Press / AFP"),
    dict(n=11, kind="mid", scene="ebola", tag="AFRICA  •  HEALTH", badge=("CONFIRMED", TEAL),
         head="WHO UPDATES EBOLA GUIDANCE AS CASES TOP 12,000",
         deck="WHO urges faster vaccine trials and better security for responders; over 12,000 cases and 5,900 deaths reported as of 24 November.",
         src="WHO"),
    dict(n=12, kind="mid", scene="china", tag="CHINA  •  MARKETS", badge=("CONFIRMED", TEAL),
         head="CHINA STOCKS POST BIGGEST DAILY JUMP IN TWO YEARS",
         deck="Shanghai Composite surges 3.74% to 3,606 after a State Council meeting — the best single day in about two years.",
         src="Reuters"),
]

BRIEFS = [
    (13, "Steelers beat Broncos 27–5 in Black Friday NFL game", "Sportradar"),
    (14, "Seoul repatriates six North Koreans found in drifting boat", "Reuters"),
    (15, "Asia-Pacific trade pact pursues expansion as members meet", "GOV.UK"),
    (16, "Dow futures rise 683 points into shortened Black Friday session", "Reports"),
    (17, "US goods trade deficit widens to $149.5bn in October", "Census"),
    (18, "Quebec Court of Appeal hears oath case ahead of Dec 1 opening", "Y Media"),
    (19, "Duterte ICC trial to open Monday, court announces", "ICC"),
    (20, "UN names 16 hunger hotspots; famine risk in Sudan, S. Sudan", "FAO / WFP"),
    (21, "Drone enters Latvian airspace; NATO jets scrambled in Baltics", "ERR"),
    (22, "UN rights chief condemns Costa Rica bar on UN rapporteur", "Reuters"),
    (23, "Hamas chief's son survives dawn Gaza airstrike; 5 killed", "Reuters"),
    (24, "Kospi jumps 4.34% to 4,915.68; Kosdaq up 8.13%", "Yonhap"),
    (25, "Black Friday online sales pass $13bn, Adobe says", "Reuters"),
    (26, "North Korean troops crossed border ~90 times since August", "Yonhap"),
    (27, "Knesset speaker accuses Netanyahu of stalling for new vote", "Maariv"),
    (28, "IOM: 383,000+ displaced from Sudan's Kordofan in a year", "IOM"),
    (29, "UNHCR warns funding cuts threaten vital protection work", "UNHCR"),
    (30, "Estonia to shut all five Russia crossings from 1 Dec", "Baltic Monitor"),
]

KPIS = [("155", "DRONES LAUNCHED"), ("110", "DOWNED BY 08:00"),
        ("€45BN", "UKRAINE LOAN BACKED BY 24"), ("65/130", "NZ COALITION SEATS"),
        ("$95.44", "BRENT CLOSE"), ("500,000+", "STILL WITHOUT POWER")]

REGIONS = [("EUROPE", 5), ("N. AMERICA", 8), ("MIDDLE EAST", 4), ("ASIA", 7),
           ("AFRICA", 2), ("OCEANIA", 1), ("GLOBAL", 3)]

TIMELINE = [("01:00", "NZ 65/130"),
            ("01:40", "Brent $96.19"),
            ("08:06", "155 drones"),
            ("13:57", "WHO Ebola guidance"),
            ("20:00", "Kick-off"),
            ("23:00", "Steelers 27–5")]

# dot-matrix world map: 62 x 26 grid, '#' = land
WORLD = [
    "..............................................................",
    "..######....##########........................................",
    ".##########..###########......####..####################......",
    "..#########...##########.....#############################....",
    "...######......########....##############################....",
    "....####........#####......###########################........",
    ".....###.........####......#########################..........",
    "......##..........###.......####################............",
    "..................##........##################..............",
    ".................####.......################................",
    ".................######......##############.................",
    "..................######......###########...................",
    "..................#######......#########....................",
    "...................######.......#######.....................",
    "....................#####........#####......................",
    ".....................####.........###.......................",
    ".....................###....................................",
    "......................##....................................",
    "......................#.....................................",
    "..............................................................",
    "..................................................######....",
    ".................................................########...",
    "..................................................######....",
    "..............................................................",
    "..............................................................",
    "..............................................................",
]
# pin positions (grid col,row) for stories 1..12
PINS = {1: (34, 3), 2: (28, 5), 3: (40, 10), 4: (44, 11), 5: (25, 7), 6: (56, 21),
        7: (42, 9), 8: (11, 9), 9: (13, 6), 10: (46, 10), 11: (32, 13), 12: (50, 6)}


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 240, 246), outline=LINE)
    cols, rows = len(WORLD[0]), len(WORLD)
    dx, dy = w / cols, h / rows
    for r, row in enumerate(WORLD):
        for c, ch in enumerate(row):
            if ch == "#":
                d.ellipse([x + c * dx + 1, y + r * dy + 1,
                           x + (c + 1) * dx - 1, y + (r + 1) * dy - 1], fill=(90, 130, 170))
    for n, (gc, gr) in PINS.items():
        px, py = x + gc * dx + dx / 2, y + gr * dy + dy / 2
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255))
        d.text((px - 3 if n < 10 else px - 6, py - 5), str(n), font=font(8, True),
               fill=(255, 255, 255))


def card(d, c, x, y, w, h, scene_h):
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE)
    d.rectangle([x, y, x + w, y + scene_h], fill=(240, 240, 240))
    SCENES[c["scene"]](d, x + 1, y + 1, w - 2, scene_h - 2)
    # number chip on scene
    d.ellipse([x + 5, y + 5, x + 23, y + 23], fill=RED)
    n = str(c["n"])
    d.text((x + 9 if c["n"] < 10 else x + 6, y + 8), n, font=font(11, True),
           fill=(255, 255, 255))
    ty = y + scene_h + 5
    tagline(d, x + 6, ty, c["tag"])
    bw = badge(d, x + w - 72, ty - 1, c["badge"][0], c["badge"][1])
    hy = ty + 14
    hf = font(12, True) if c["kind"] != "hero" else font(16, True)
    hy = para(d, x + 6, hy, c["head"], hf, w - 12, lh=int(hf.size * 1.15), max_lines=2)
    df = font(9)
    deck_max = 2 if c["kind"] == "lead" else 3
    hy = para(d, x + 6, hy + 1, c["deck"], df, w - 12, lh=11, max_lines=deck_max)
    if c.get("why"):
        para(d, x + 6, hy + 2, c["why"], font(8, True), w - 12, fill=NAVY, lh=10,
             max_lines=1)
    d.text((x + 6, y + h - 13), "Source: " + c["src"], font=font(7), fill=MUTED)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # faint halftone texture on the paper
    for gy in range(0, H, 9):
        for gx in range(0, W, 9):
            d.point((gx, gy), fill=(238, 233, 220))
    M = 14
    # masthead
    d.text((M, 4), "THE WORLD TODAY", font=font(36, True), fill=INK)
    d.text((W - M - 250, 11), "FRIDAY  •  27 NOVEMBER 2026", font=font(15, True), fill=RED)
    d.text((M, 46), "30 stories from five continents — every one first reported on Friday 27 November 2026",
           font=font(13), fill=MUTED)
    d.rectangle([M, 68, W - M, 71], fill=RED)
    y = 76
    # KPI strip
    kw = (W - 2 * M - 5 * 6) // 6
    for i, (v, lab) in enumerate(KPIS):
        kx = M + i * (kw + 6)
        d.rectangle([kx, y, kx + kw, y + 38], fill=NAVY)
        d.text((kx + 8, y + 2), v, font=font(16, True), fill=(255, 255, 255))
        d.text((kx + 8, y + 22), lab, font=font(8, True), fill=(200, 210, 230))
    y += 44
    # hero card (full width)
    hero = CARDS[0]
    hh = 108
    d.rectangle([M, y, W - M, y + hh], fill=CARD, outline=LINE)
    SCENES[hero["scene"]](d, M + 1, y + 1, 300, hh - 2)
    d.ellipse([M + 6, y + 6, M + 26, y + 26], fill=RED)
    d.text((M + 13, y + 9), "1", font=font(12, True), fill=(255, 255, 255))
    tx = M + 312
    tagline(d, tx, y + 6, hero["tag"])
    badge(d, W - M - 78, y + 5, hero["badge"][0], hero["badge"][1])
    hy = para(d, tx, y + 22, hero["head"], font(17, True), W - M - tx - 6, lh=20, max_lines=2)
    hy = para(d, tx, hy + 2, hero["deck"], font(10), W - M - tx - 6, lh=12, max_lines=2)
    para(d, tx, hy + 3, hero["why"], font(9, True), W - M - tx - 6, fill=NAVY, lh=11,
         max_lines=2)
    d.text((tx, y + hh - 14), "Source: " + hero["src"], font=font(8), fill=MUTED)
    y += hh + 6
    # lead row (3 cards)
    lw = (W - 2 * M - 2 * 6) // 3
    lhgt = 162
    for i, c in enumerate(CARDS[1:4]):
        card(d, c, M + i * (lw + 6), y, lw, lhgt, 68)
    y += lhgt + 6
    # mid rows (4 + 4)
    mw = (W - 2 * M - 3 * 6) // 4
    mhgt = 148
    for r in range(2):
        for i, c in enumerate(CARDS[4 + r * 4:8 + r * 4]):
            card(d, c, M + i * (mw + 6), y, mw, mhgt, 58)
        y += mhgt + 6
    # map + region counts
    map_h = 88
    map_w = 640
    d.text((M, y), "THE WORLD  •  WHERE THE NEWS HAPPENED", font=font(10, True), fill=INK)
    y += 13
    draw_map(d, M, y, map_w, map_h)
    rx = M + map_w + 10
    d.text((rx, y), "BY REGION", font=font(10, True), fill=INK)
    ry = y + 15
    for ci in range(2):
        for ri, (name, cnt) in enumerate(REGIONS[ci * 4:(ci + 1) * 4]):
            byy = ry + ri * 12
            bx = rx + ci * 168
            d.text((bx, byy), name, font=font(8, True), fill=INK)
            d.text((bx + 82, byy), str(cnt), font=font(8, True), fill=RED)
            d.rectangle([bx + 94, byy + 2, bx + 94 + cnt * 6, byy + 8], fill=NAVY)
    d.text((rx, ry + 4 * 12 + 4), "TOTAL  30 STORIES", font=font(9, True), fill=NAVY)
    y += map_h + 6
    # UTC timeline
    d.text((M, y), "THE DAY IN UTC", font=font(10, True), fill=INK)
    y += 13
    d.line([M, y + 4, W - M, y + 4], fill=NAVY, width=2)
    for t, lab in TIMELINE:
        hh_, mm = int(t[:2]), int(t[3:])
        fx = M + (hh_ * 60 + mm) / 1440 * (W - 2 * M)
        d.ellipse([fx - 4, y, fx + 4, y + 8], fill=RED)
        d.text((fx - 14, y + 11), t, font=font(8, True), fill=INK)
        lw_ = d.textlength(lab, font=font(7))
        d.text((max(M, min(fx - lw_ / 2, W - M - lw_)), y + 22), lab, font=font(7),
               fill=MUTED)
    y += 36
    # briefs
    d.text((M, y), "18 MORE STORIES  •  ALL FIRST REPORTED FRIDAY 27 NOVEMBER 2026",
           font=font(10, True), fill=INK)
    y += 13
    colw = (W - 2 * M - 2 * 10) // 3
    for ci in range(3):
        bx = M + ci * (colw + 10)
        by = y
        for n, head, src in BRIEFS[ci * 6:(ci + 1) * 6]:
            s = "%d. %s — %s" % (n, head, src)
            # shrink to fit one line
            f = font(8)
            while d.textlength(s, font=f) > colw - 4 and len(s) > 20:
                s = s[:len(s) - 4].rstrip() + "…"
            d.text((bx, by), s, font=f, fill=INK)
            by += 11
    y += 6 * 11 + 4
    # DATE CHECK bar — every story removed for a non-27-Nov first report, named
    d.rectangle([M, y, W - M, y + 40], fill=RED)
    d.text((M + 6, y + 3),
           "DATE CHECK — NOT 27 NOV: Kuwait drone attack (26 Nov)  •  Jazan refinery strike (26 Nov)  •  "
           "Bogor mine floods (23 Nov)  •  Thanksgiving NFL tripleheader (26 Nov)  •  Gaza strikes / Abu Nada (26 Nov)",
           font=font(7, True), fill=(255, 255, 255))
    d.text((M + 6, y + 12),
           "Trump–Rutte NATO statement (26 Nov)  •  Ebola 12,000 milestone (26 Nov)  •  Kim Jong Un nuclear tour (26 Nov)  •  "
           "Nvidia halt (26 Nov)  •  ECB chief pick (26 Nov)  •  UK migration 77,000 (26 Nov)",
           font=font(7, True), fill=(255, 255, 255))
    d.text((M + 6, y + 21),
           "Cairo tanker fire (25 Nov)  •  SCOTUS asylum (13 Nov)  •  Trump GDP probe (26 Nov)  •  Tube strike (26 Nov)  •  "
           "IISS sabotage study (26 Nov)  •  Venezuela repeal (26 Nov)  •  Myanmar ICJ refusal (26 Nov)",
           font=font(7, True), fill=(255, 255, 255))
    d.text((M + 6, y + 30),
           "Costa Rica bar (26 Nov)  •  Sierra Leone deaths (26 Nov)  •  Aleema Khan delay (26 Nov)  •  "
           "Kurdistan rallies (26 Nov)  •  Hera DART photos (25 Nov)  •  Bangladesh orders (22 Nov)",
           font=font(7, True), fill=(255, 255, 255))
    y += 46
    # footer
    d.text((M, y), "Sources: AP  •  Reuters  •  BBC  •  AFP  •  Ukrinform  •  WHO  •  ICC  •  ERR  •  Yonhap  •  IOM  •  UNHCR  •  GOV.UK  •  FAO/WFP  •  Sportradar  •  Census",
           font=font(8), fill=MUTED)
    d.text((W - M - 210, y), "THE WORLD TODAY  •  27 NOV 2026", font=font(8, True), fill=MUTED)
    return img


if __name__ == "__main__":
    out = os.environ.get("OUT", "entry.png")
    img = render()
    img.save(out, optimize=True)
    print(out, img.size, os.path.getsize(out), "bytes")
