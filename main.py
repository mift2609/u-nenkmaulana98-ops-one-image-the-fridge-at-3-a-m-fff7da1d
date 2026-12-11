#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M. — stdlib-only PNG scene.

The leftovers hold a secret meeting around a pickle-jar table while the
milk carton stands guard with a celery spear and the cake, missing one
slice, pretends it was never touched.
"""
import math
import os
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)


def put(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(c)


def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            put(x, y, c)


def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                put(x, y, c)


def circle(cx, cy, r, c):
    ellipse(cx, cy, r, r, c)


def line(x0, y0, x1, y1, c, w=6):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        x = x0 + (x1 - x0) * s // steps
        y = y0 + (y1 - y0) * s // steps
        circle(x, y, w // 2, c)


def poly(points, c):
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        nodes = []
        for i in range(len(points)):
            x0, y0 = points[i]
            x1, y1 = points[(i + 1) % len(points)]
            if (y0 <= y < y1) or (y1 <= y < y0):
                nodes.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            rect(int(nodes[i]), y, int(nodes[i + 1]) + 1, y + 1, c)


def eyes(cx, cy, gap=26, r=9, look=0):
    for s in (-1, 1):
        circle(cx + s * gap, cy, r + 5, (255, 255, 255))
        circle(cx + s * gap + look, cy, r, (25, 25, 35))


def smile(cx, cy, r=22, c=(60, 35, 25)):
    for a in range(20, 161, 4):
        t = math.radians(a)
        circle(int(cx + r * math.cos(t)), int(cy + r * 0.7 * math.sin(t)), 4, c)


# --- dark kitchen at 3 a.m. ---
for y in range(H):
    shade = 12 + y * 22 // H
    rect(0, y, W, y + 1, (shade, shade + 4, shade + 22))
circle(880, 110, 46, (240, 238, 210))          # moon through window
rect(790, 40, 975, 210, (30, 34, 60))
circle(880, 110, 42, (245, 242, 215))
circle(862, 96, 9, (220, 216, 190))
rect(0, 930, W, H, (24, 22, 34))               # floor
circle(80, 120, 52, (235, 238, 242))           # wall clock: 3 a.m.
circle(80, 120, 44, (250, 250, 248))
line(80, 120, 80, 88, (30, 30, 40), 7)         # minute hand up
line(80, 120, 108, 120, (30, 30, 40), 7)       # hour hand on three
circle(80, 120, 6, (200, 60, 60))

# --- open fridge, glowing ---
rect(150, 70, 760, 950, (205, 214, 224))      # body
rect(175, 95, 735, 925, (235, 244, 248))      # lit interior
rect(760, 70, 905, 950, (170, 182, 196))       # open door
rect(782, 110, 883, 900, (215, 226, 234))
for sy in (300, 520, 730):                     # door shelves + jars
    rect(782, sy, 883, sy + 14, (150, 164, 180))
    rect(800, sy - 72, 840, sy, (220, 90, 70))
    rect(846, sy - 56, 876, sy, (240, 190, 60))
# cold light spilling out
poly([(175, 925), (735, 925), (900, 1024), (60, 1024)], (70, 84, 96))
for sy in (330, 560, 790):                     # shelves
    rect(175, sy, 735, sy + 16, (170, 196, 210))

# top shelf: sleepy cheese + eggs in a carton bed
poly([(250, 330), (470, 330), (470, 215)], (250, 196, 60))
for hx, hy, hr in ((330, 300, 26), (410, 290, 18), (380, 245, 14)):
    circle(hx, hy, hr, (232, 168, 40))
eyes(360, 278, 30, 8, look=-4)
smile(360, 292, 20)
rect(520, 285, 700, 330, (196, 160, 120))
for ex in (555, 610, 665):
    ellipse(ex, 272, 30, 40, (252, 246, 232))
    eyes(ex, 266, 11, 4)
rect(520, 300, 700, 330, (176, 140, 100))

# middle shelf: the leftovers' secret meeting around a jar table
ellipse(455, 560, 190, 26, (90, 120, 140))    # table shadow
rect(420, 470, 490, 560, (120, 180, 90))       # pickle jar table
rect(412, 452, 498, 474, (70, 130, 60))
for px_ in (438, 462, 480):
    ellipse(px_, 515, 9, 30, (86, 160, 70))
ellipse(455, 452, 105, 20, (150, 110, 70))     # tabletop
circle(455, 440, 34, (255, 226, 140))          # candle glow
rect(447, 428, 463, 452, (250, 240, 210))
ellipse(455, 420, 9, 16, (255, 160, 40))
# chicken leg chairman, pointing
ellipse(275, 470, 62, 78, (196, 120, 62))
rect(258, 535, 292, 575, (250, 244, 228))
circle(258, 580, 20, (250, 244, 228))
circle(294, 580, 20, (250, 244, 228))
eyes(275, 455, 24, 8, look=5)
smile(275, 478, 18)
line(330, 480, 395, 445, (150, 88, 44), 14)    # pointing wing
# pizza slice secretary taking notes
poly([(600, 380), (690, 380), (645, 560)], (248, 205, 110))
rect(592, 362, 698, 392, (205, 140, 70))
for cx, cy in ((630, 425), (660, 460), (640, 500)):
    circle(cx, cy, 17, (200, 60, 50))
eyes(645, 430, 22, 7, look=-5)
smile(645, 452, 16)
rect(560, 500, 625, 560, (255, 255, 255))      # notepad
for ny in (515, 532, 549):
    rect(570, ny, 615, ny + 5, (120, 130, 160))
line(600, 490, 585, 520, (205, 140, 70), 12)

# bottom shelf: cake pretending it was never touched
ellipse(330, 790, 150, 28, (170, 190, 205))    # plate
rect(205, 660, 455, 785, (250, 205, 220))
rect(205, 660, 455, 700, (255, 240, 246))      # icing
poly([(455, 660), (455, 785), (385, 722)], (235, 244, 248))  # missing slice
for cx in (250, 320, 390):
    circle(cx, 648, 20, (215, 45, 70))
    line(cx, 632, cx + 12, 612, (70, 140, 70), 5)
eyes(300, 725, 28, 8, look=6)                  # guilty sideways glance
line(282, 758, 322, 752, (120, 60, 70), 6)     # flat innocent mouth
circle(500, 768, 7, (250, 205, 220))           # crumbs
circle(528, 780, 5, (250, 205, 220))

# milk carton standing guard with a celery spear
rect(585, 640, 705, 790, (250, 250, 252))
poly([(585, 640), (645, 585), (705, 640)], (70, 140, 220))
rect(585, 700, 705, 790, (70, 140, 220))
circle(645, 742, 30, (255, 255, 255))
eyes(645, 672, 24, 8, look=-6)
line(622, 696, 668, 696, (40, 60, 90), 6)      # stern mouth
line(612, 652, 636, 660, (40, 60, 90), 7)      # stern brows
line(678, 652, 654, 660, (40, 60, 90), 7)
line(725, 560, 725, 795, (90, 170, 80), 14)    # celery spear
poly([(725, 520), (705, 565), (745, 565)], (190, 200, 210))
line(700, 720, 725, 700, (220, 225, 230), 14)  # arm holding spear

# cold mist at the bottom
for mx, my, mr in ((260, 880, 90), (480, 905, 110), (650, 875, 80)):
    ellipse(mx, my, mr, 26, (225, 238, 246))


def chunk(tag, data):
    return (struct.pack(">I", len(data)) + tag + data
            + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff))


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3])
                   for y in range(H))
    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    path = os.path.join(out, "entry.png")
    with open(path, "wb") as f:
        f.write(png)
    os.chmod(path, 0o644)
    print(path, len(png))


if __name__ == "__main__":
    main()
