#!/usr/bin/env python3
"""World's Worst Guard Dog: The Snack Heist.

Draws one wordless comedic scene with Pillow primitives only:
a proud guard dog (cap, badge, headlamp) cheerfully handing a giant
cookie to a smug raccoon who is stuffing a sack on the kitchen counter.
No text, letters, labels or signage anywhere in the picture.
Output: /output/entry.png, 1024x1024 (falls back to ./entry.png locally).
"""
import math
import os

from PIL import Image, ImageDraw

S = 2                      # render scale factor, downscaled at the end
W = H = 1024
img = Image.new("RGB", (W * S, H * S), (24, 62, 74))
d = ImageDraw.Draw(img, "RGBA")

INK = (43, 28, 20, 255)    # warm near-black outline


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def ell(x0, y0, x1, y1, fill, outline=INK, width=7):
    d.ellipse(box(x0, y0, x1, y1), fill=fill, outline=outline, width=sc(width))


def rrect(x0, y0, x1, y1, r, fill, outline=INK, width=7):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=sc(r), fill=fill,
                        outline=outline, width=sc(width))


def poly(points, fill, outline=INK, width=7):
    pts = [(sc(x), sc(y)) for x, y in points]
    d.polygon(pts, fill=fill)
    if outline:
        d.line(pts + [pts[0]], fill=outline, width=sc(width), joint="curve")


def line(points, fill=INK, width=7):
    pts = [(sc(x), sc(y)) for x, y in points]
    d.line(pts, fill=fill, width=sc(width), joint="curve")


def arc(x0, y0, x1, y1, a0, a1, fill=INK, width=8):
    d.arc(box(x0, y0, x1, y1), a0, a1, fill=fill, width=sc(width))


def circle(cx, cy, r, fill, outline=INK, width=6):
    ell(cx - r, cy - r, cx + r, cy + r, fill, outline, width)


def heart(cx, cy, r, fill):
    ell(cx - r, cy - r * 0.75, cx, cy + r * 0.35, fill, None, 1)
    ell(cx, cy - r * 0.75, cx + r, cy + r * 0.35, fill, None, 1)
    poly([(cx - r * 0.92, cy), (cx + r * 0.92, cy), (cx, cy + r * 1.25)], fill, None)


def sparkle(cx, cy, r, fill=(255, 214, 90, 255)):
    poly([(cx, cy - r), (cx + r * 0.28, cy - r * 0.28), (cx + r, cy),
          (cx + r * 0.28, cy + r * 0.28), (cx, cy + r),
          (cx - r * 0.28, cy + r * 0.28), (cx - r, cy),
          (cx - r * 0.28, cy - r * 0.28)], fill, None)


def cookie(cx, cy, r):
    circle(cx, cy, r, (222, 160, 84, 255), INK, 6)
    circle(cx - r * 0.12, cy - r * 0.12, r * 0.82, (238, 183, 106, 255), None, 1)
    for dx, dy, cr in [(-0.42, -0.3, 0.16), (0.3, -0.45, 0.14), (0.45, 0.25, 0.17),
                       (-0.25, 0.42, 0.15), (0.05, 0.02, 0.13), (-0.55, 0.18, 0.11)]:
        circle(cx + dx * r, cy + dy * r, cr * r, (96, 52, 30, 255), None, 1)


# ---------------------------------------------------------------- kitchen
# wall: warm night teal with a soft vignette glow behind the pair
for i in range(28, 0, -1):
    t = i / 28
    col = (int(24 + 46 * (1 - t)), int(62 + 52 * (1 - t)), int(74 + 40 * (1 - t)), 255)
    ell(512 - 620 * t, 470 - 560 * t, 512 + 620 * t, 470 + 560 * t, col, None, 1)

# window with moon + stars, top-left
rrect(48, 52, 300, 330, 26, (16, 34, 64, 255), INK, 9)
circle(228, 128, 42, (255, 238, 170, 255), None, 1)
circle(210, 114, 36, (16, 34, 64, 255), None, 1)
for sx, sy, sr in [(96, 110, 7), (150, 190, 5), (92, 262, 6), (250, 250, 5), (180, 96, 4)]:
    sparkle(sx, sy, sr * 2.2, (255, 244, 190, 255))
line([(174, 52), (174, 330)], INK, 9)
line([(48, 191), (300, 191)], INK, 9)
rrect(36, 322, 312, 348, 10, (122, 78, 48, 255), INK, 7)

# shelf with plain jars (no labels), top-right
rrect(628, 196, 982, 224, 8, (122, 78, 48, 255), INK, 7)
for jx, jw, jh, jc in [(648, 62, 92, (240, 178, 92, 255)), (728, 54, 74, (214, 96, 84, 255)),
                       (800, 66, 100, (150, 196, 140, 255)), (884, 58, 80, (238, 214, 130, 255))]:
    rrect(jx, 196 - jh, jx + jw, 196, 14, jc, INK, 6)
    rrect(jx - 4, 196 - jh - 18, jx + jw + 4, 196 - jh + 4, 8, (92, 58, 38, 255), INK, 6)
    ell(jx + 8, 196 - jh + 16, jx + 22, 196 - 24, (255, 255, 255, 70), None, 1)

# hanging pans
for px, pr in [(380, 40), (478, 32)]:
    line([(px, 0), (px, 66)], INK, 7)
    circle(px, 66 + pr, pr, (70, 84, 96, 255), INK, 7)
    circle(px, 66 + pr, pr * 0.68, (104, 122, 138, 255), None, 1)

# fridge, far right, shape magnets only
rrect(884, 300, 1012, 668, 18, (110, 148, 156, 255), INK, 8)
line([(884, 452), (1012, 452)], INK, 7)
line([(902, 470), (902, 540)], INK, 9)
circle(930, 356, 13, (232, 84, 84, 255), INK, 5)
heart(972, 402, 15, (240, 120, 150, 255))
sparkle(934, 418, 15, (250, 190, 70, 255))

# checkered floor
d.rectangle(box(0, 880, 1024, 1024), fill=(52, 44, 54, 255))
for row in range(3):
    y0 = 880 + row * 48
    for col in range(9):
        if (row + col) % 2 == 0:
            x0 = col * 128 - row * 22
            poly([(x0, y0), (x0 + 128, y0), (x0 + 106, y0 + 48), (x0 - 22, y0 + 48)],
                 (86, 72, 84, 255), None)

# cabinets under the counter
rrect(-10, 668, 1034, 896, 6, (46, 104, 110, 255), INK, 8)
for cx0 in (40, 300, 560, 800):
    rrect(cx0, 700, cx0 + 210, 856, 14, (58, 122, 128, 255), INK, 6)
    circle(cx0 + 105, 726, 9, (250, 196, 84, 255), INK, 5)

# counter slab
rrect(-10, 626, 1034, 680, 10, (240, 222, 192, 255), INK, 8)
line([(0, 642), (1024, 642)], (214, 190, 156, 255), 5)

# spilled cookies rolling across the counter toward the thief
cookie(648, 612, 27)
cookie(596, 636, 21)
cookie(540, 616, 17)

# cheese wedge + cupcake waiting on the counter, clear of the dog
poly([(24, 626), (118, 626), (118, 556)], (250, 196, 70, 255), INK, 7)
for hx, hy, hr in [(92, 604, 12), (106, 580, 8), (62, 616, 7)]:
    circle(hx, hy, hr, (232, 164, 44, 255), None, 1)
poly([(126, 626), (196, 626), (186, 566), (136, 566)], (214, 96, 120, 255), INK, 7)
ell(120, 518, 202, 578, (255, 178, 198, 255), INK, 7)
circle(161, 514, 16, (216, 48, 72, 255), INK, 5)

# ---------------------------------------------------------------- dog
# tail wagging hard behind the body, motion arcs
arc(20, 640, 190, 860, 100, 220, (255, 226, 160, 200), 10)
arc(-6, 610, 214, 896, 100, 220, (255, 226, 160, 120), 9)
poly([(214, 830), (104, 826), (52, 762), (76, 714), (156, 742), (226, 776)],
     (196, 124, 62, 255), INK, 8)
ell(52, 702, 122, 766, (246, 226, 190, 255), INK, 7)

# hind legs + big feet planted proudly
poly([(252, 800), (330, 800), (326, 946), (240, 946)], (214, 142, 74, 255), INK, 8)
poly([(404, 800), (482, 800), (494, 946), (408, 946)], (214, 142, 74, 255), INK, 8)
ell(196, 922, 356, 986, (246, 226, 190, 255), INK, 8)
ell(386, 922, 546, 986, (246, 226, 190, 255), INK, 8)
for tx in (248, 292, 438, 482):
    arc(tx - 16, 930, tx + 16, 968, 200, 340, INK, 6)

# round body + cream belly
ell(178, 452, 548, 884, (226, 156, 82, 255), INK, 9)
ell(252, 560, 474, 868, (250, 232, 196, 255), INK, 7)
# spot on the flank
ell(452, 520, 540, 636, (196, 124, 62, 255), None, 1)

# left arm: big clear thumbs-up to the viewer, clear of the ear
poly([(240, 580), (140, 500), (88, 420), (156, 382), (256, 486)],
     (226, 156, 82, 255), INK, 8)
rrect(64, 282, 126, 384, 30, (246, 226, 190, 255), INK, 8)    # thumb up
ell(44, 356, 172, 462, (246, 226, 190, 255), INK, 8)          # paw fist
for fy in (392, 420):
    line([(104, fy), (158, fy - 4)], INK, 6)                  # curled fingers

# right arm stretched out, handing over a GIANT cookie
poly([(500, 540), (604, 500), (656, 492), (662, 562), (540, 622)],
     (226, 156, 82, 255), INK, 8)
cookie(682, 472, 88)
ell(592, 522, 678, 584, (246, 226, 190, 255), INK, 8)         # paw cupping cookie
for fx in (618, 646):
    arc(fx - 13, 528, fx + 13, 564, 20, 160, INK, 6)

# floppy ears
poly([(238, 252), (160, 300), (150, 478), (222, 512), (268, 380)],
     (160, 96, 50, 255), INK, 8)
poly([(486, 252), (560, 306), (566, 470), (498, 506), (456, 380)],
     (160, 96, 50, 255), INK, 8)

# head
ell(208, 196, 520, 540, (236, 170, 94, 255), INK, 9)
ell(300, 210, 428, 330, (246, 196, 128, 255), None, 1)        # forehead shine
# eye patch spot
ell(408, 268, 500, 382, (196, 124, 62, 255), None, 1)

# guard cap, worn proudly (slightly askew)
poly([(226, 262), (268, 168), (470, 150), (512, 252), (420, 286), (300, 290)],
     (38, 74, 110, 255), INK, 8)
poly([(206, 268), (528, 240), (556, 282), (232, 316)], (28, 56, 86, 255), INK, 8)
circle(372, 196, 17, (250, 196, 84, 255), INK, 6)              # cap button star-ish
sparkle(372, 196, 12, (255, 240, 180, 255))

# headlamp on the cap, beam aimed at the thief: lookout duty, inverted
poly([(452, 252), (900, 340), (900, 652), (470, 330)], (255, 240, 170, 92), None)
circle(486, 272, 34, (70, 84, 96, 255), INK, 7)
circle(486, 272, 22, (255, 246, 190, 255), INK, 5)
circle(493, 264, 7, (255, 255, 255, 255), None, 1)

# dopey proud face: squeezed-shut happy eyes, raised brows
arc(262, 322, 340, 386, 195, 345, INK, 13)
arc(398, 322, 476, 386, 195, 345, INK, 13)
arc(266, 292, 336, 336, 205, 335, INK, 9)
arc(402, 292, 472, 336, 205, 335, INK, 9)
# rosy cheeks
ell(238, 410, 312, 462, (244, 150, 130, 170), None, 1)
ell(424, 410, 498, 462, (244, 150, 130, 170), None, 1)
# muzzle, huge grin, tongue lolling
ell(282, 382, 452, 528, (250, 236, 204, 255), INK, 8)
ell(330, 382, 404, 436, (52, 34, 30, 255), INK, 6)
ell(344, 390, 378, 408, (255, 255, 255, 160), None, 1)
arc(288, 414, 446, 540, 14, 166, INK, 11)
poly([(330, 494), (394, 490), (394, 562), (344, 568)], (240, 120, 140, 255), INK, 7)
line([(363, 500), (364, 552)], (206, 84, 108, 255), 6)

# collar with a gold star badge, clear of the tongue
arc(252, 506, 480, 626, 22, 158, (200, 52, 62, 255), 26)
sparkle(366, 602, 32, (250, 196, 84, 255))
circle(366, 602, 12, (255, 228, 140, 255), INK, 5)

# ---------------------------------------------------------------- raccoon
# huge striped tail curling up behind
poly([(852, 580), (952, 486), (972, 322), (900, 282), (842, 420), (806, 556)],
     (150, 154, 166, 255), INK, 8)
for tx, ty, tw in [(888, 462, 68), (912, 380, 60), (914, 306, 46)]:
    arc(tx - tw, ty - 32, tx + tw, ty + 46, 300, 80, (70, 72, 84, 255), 22)

# body sitting on the counter, leaning into the loot
ell(712, 404, 920, 652, (168, 172, 184, 255), INK, 9)
ell(752, 492, 882, 644, (234, 236, 240, 255), INK, 6)
ell(722, 606, 806, 654, (104, 106, 118, 255), INK, 7)         # foot
ell(834, 606, 918, 654, (104, 106, 118, 255), INK, 7)

# head: light face, mask is only a band across the eyes
poly([(742, 322), (714, 244), (786, 276)], (150, 154, 166, 255), INK, 7)
poly([(882, 322), (914, 244), (840, 276)], (150, 154, 166, 255), INK, 7)
poly([(740, 306), (730, 266), (768, 288)], (244, 186, 196, 255), None)
poly([(886, 306), (898, 266), (858, 288)], (244, 186, 196, 255), None)
ell(700, 272, 926, 500, (196, 200, 210, 255), INK, 9)
ell(742, 292, 884, 380, (220, 224, 232, 255), None, 1)        # pale brow
poly([(702, 372), (762, 338), (864, 338), (924, 372), (902, 424), (724, 424)],
     (56, 58, 72, 255), INK, 6)                                # mask band
# smug half-lidded eye + big wink, readable at thumbnail size
ell(748, 356, 798, 410, (255, 255, 255, 255), INK, 5)
circle(776, 388, 12, INK, None, 1)
circle(781, 382, 4, (255, 255, 255, 255), None, 1)
line([(742, 364), (804, 356)], INK, 12)
arc(824, 350, 884, 404, 195, 345, INK, 13)                     # wink
# pointy muzzle, toothy pleased grin
poly([(762, 414), (864, 414), (844, 492), (782, 492)], (246, 246, 248, 255), INK, 7)
ell(796, 414, 832, 444, (40, 36, 40, 255), INK, 5)
ell(804, 420, 820, 432, (255, 255, 255, 170), None, 1)
arc(766, 436, 860, 506, 14, 166, INK, 10)
poly([(796, 476), (822, 476), (809, 504)], (255, 255, 255, 255), INK, 5)  # one fang
ell(714, 430, 764, 466, (244, 150, 150, 160), None, 1)
ell(862, 430, 912, 466, (244, 150, 150, 160), None, 1)

# one paw gripping the giant cookie, other clutching the sack
poly([(742, 486), (692, 452), (656, 470), (668, 522), (738, 538)],
     (168, 172, 184, 255), INK, 8)
ell(630, 438, 700, 506, (120, 122, 134, 255), INK, 7)
for fx, fy in [(644, 450), (666, 440), (686, 450)]:
    line([(fx, fy + 18), (fx - 5, fy - 10)], INK, 7)
poly([(862, 500), (908, 556), (872, 592), (822, 532)], (168, 172, 184, 255), INK, 8)

# overflowing loot sack in front of the raccoon, snacks big and clear
poly([(752, 650), (772, 548), (902, 548), (928, 650)], (176, 132, 82, 255), INK, 8)
poly([(800, 586), (856, 586), (856, 634), (800, 634)], (196, 152, 100, 255), INK, 5)  # patch
arc(766, 530, 908, 588, 180, 360, INK, 8)
cookie(790, 540, 32)
circle(896, 522, 32, (232, 168, 104, 255), INK, 6)            # donut
circle(896, 522, 25, (244, 128, 168, 255), None, 1)
circle(896, 522, 10, (250, 240, 220, 255), INK, 5)
for sx, sy in [(838, 508), (864, 494)]:                       # sausage links
    ell(sx - 16, sy - 27, sx + 16, sy + 27, (200, 96, 74, 255), INK, 6)
poly([(756, 556), (816, 556), (816, 502)], (250, 196, 70, 255), INK, 6)  # cheese
circle(798, 540, 9, (232, 164, 44, 255), None, 1)
circle(776, 496, 19, (240, 110, 150, 255), INK, 5)            # candy swirl
arc(762, 482, 790, 510, 0, 300, (255, 255, 255, 255), 6)
ell(852, 540, 918, 598, (120, 122, 134, 255), INK, 7)         # clutching paw on sack
for fx in (872, 894):
    arc(fx - 12, 550, fx + 12, 584, 20, 160, INK, 6)

# crumbs + trail of dropped snacks toward the edge
for cx, cy, cr in [(700, 640, 9), (736, 652, 7), (664, 656, 6), (930, 644, 8), (958, 628, 6)]:
    circle(cx, cy, cr, (222, 160, 84, 255), INK, 4)

# affection + triumph marks (shapes only, no lettering)
heart(596, 300, 26, (244, 110, 140, 255))
heart(660, 238, 18, (244, 140, 160, 255))
heart(150, 180, 16, (244, 140, 160, 220))
sparkle(620, 392, 20)
sparkle(700, 330, 15)
sparkle(934, 238, 17)
sparkle(96, 500, 15)

out = img.resize((W, H), Image.LANCZOS)
os.makedirs("/output", exist_ok=True)
try:
    out.save("/output/entry.png", optimize=True)
    print("wrote /output/entry.png", out.size)
except OSError:
    out.save("entry.png", optimize=True)
    print("wrote entry.png", out.size)
