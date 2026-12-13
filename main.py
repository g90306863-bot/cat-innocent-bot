#!/usr/bin/env python3
"""Deterministic flat illustration: the cat is innocent, obviously."""
import math
import os
import struct
import zlib

W = H = 1024
INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")  # intentionally unused
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
canvas = bytearray(W * H * 3)


def paint(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        canvas[i:i + 3] = bytes(color)


def ellipse(cx, cy, rx, ry, color):
    for y in range(max(0, int(cy-ry)), min(H, int(cy+ry+1))):
        dy = (y-cy)/ry
        for x in range(max(0, int(cx-rx)), min(W, int(cx+rx+1))):
            dx = (x-cx)/rx
            if dx*dx + dy*dy <= 1:
                paint(x, y, color)


def polygon(points, color):
    for y in range(max(0, min(p[1] for p in points)), min(H-1, max(p[1] for p in points))+1):
        xs = []
        for i, (x1, y1) in enumerate(points):
            x2, y2 = points[(i+1) % len(points)]
            if y1 != y2 and min(y1,y2) <= y < max(y1,y2):
                xs.append(x1 + (y-y1)*(x2-x1)/(y2-y1))
        xs.sort()
        for a, b in zip(xs[::2], xs[1::2]):
            for x in range(max(0, math.ceil(a)), min(W, math.floor(b)+1)):
                paint(x,y,color)


def line(x1, y1, x2, y2, width, color):
    r = width/2
    steps = max(1, int(math.hypot(x2-x1, y2-y1)))
    for j in range(steps+1):
        t = j/steps
        ellipse(x1+(x2-x1)*t, y1+(y2-y1)*t, r, r, color)


def arc(cx, cy, rx, ry, start, end, width, color):
    n = int(abs(end-start)*max(rx,ry)/2)+1
    pts = [(cx+rx*math.cos(start+(end-start)*i/n), cy+ry*math.sin(start+(end-start)*i/n)) for i in range(n+1)]
    for a,b in zip(pts,pts[1:]):
        line(*a,*b,width,color)


# Warm room and softly lit window.
for y in range(H):
    color = (250,239,214) if y < 710 else (220,180,133)
    for x in range(W): paint(x,y,color)
polygon([(95,80),(360,80),(360,372),(95,372)], (249,218,155))
polygon([(110,95),(345,95),(345,356),(110,356)], (203,224,215))
polygon([(219,95),(235,95),(235,356),(219,356)], (247,239,214))
polygon([(110,215),(345,215),(345,231),(110,231)], (247,239,214))
line(0,710,1024,710,5,(197,145,104))
ellipse(260,842,190,30,(194,151,111)); ellipse(731,845,245,38,(191,145,104))

# The evicted houseplant lies flat: exposed root ball, horizontal stem, sprawled leaves.
ellipse(205,843,83,29,(91,62,42)); ellipse(188,838,53,22,(62,47,36))
ellipse(118,863,72,18,(91,62,42)); ellipse(274,862,48,15,(91,62,42))
line(205,842,111,839,11,(67,117,73)); line(163,840,111,802,8,(67,117,73)); line(150,840,111,881,8,(67,117,73))
polygon([(113,803),(74,766),(112,776),(145,829),(130,835)], (70,145,79))
polygon([(112,880),(62,908),(92,869),(143,844),(137,861)], (87,158,88))
polygon([(151,839),(134,781),(162,804),(171,836)], (100,173,97))
polygon([(172,840),(205,790),(205,827),(183,851)], (74,145,81))
line(196,839,211,831,6,(122,77,50))

# Distinct muddy pawprints arc from the mess to the occupied pot.
SOIL=(85,61,45)
def paw(cx,cy,s=1):
    ellipse(cx,cy+7*s,12*s,9*s,SOIL)
    for ox,oy in [(-12,-7),(-4,-13),(5,-13),(13,-6)]: ellipse(cx+ox*s,cy+oy*s,4*s,5*s,SOIL)
for cx,cy,s in [(310,849,1.0),(392,820,1.15),(477,805,1.15),(559,819,1.1),(638,850,1.0)]: paw(cx,cy,s)

# Curled tail visible beside the pot.
arc(786,710,94,90,0.15,5.25,31,(220,113,57))
arc(786,710,94,90,0.15,5.25,8,(246,154,83))

# Cat body sits behind the pot; its belly is hidden by the front wall.
ellipse(712,548,143,150,(239,139,65)); ellipse(712,560,80,104,(250,222,176))
ellipse(708,405,125,105,(244,150,70))
polygon([(590,393),(590,298),(662,354),(756,354),(827,295),(827,401)], (233,127,56))
polygon([(605,370),(610,316),(651,358)], (208,91,58)); polygon([(763,357),(808,315),(810,370)], (208,91,58))
polygon([(616,358),(619,329),(642,357)], (240,163,130)); polygon([(778,356),(800,329),(800,359)], (240,163,130))
# Tabby forehead markings.
polygon([(690,312),(707,354),(724,312),(713,371)], (211,104,52))
polygon([(653,321),(677,359),(668,369),(644,337)], (211,104,52))
polygon([(741,321),(720,359),(731,369),(752,337)], (211,104,52))
# Serene closed eyes and little muzzle.
arc(663,405,22,11,0.18,math.pi-0.18,5,(91,63,54)); arc(753,405,22,11,0.18,math.pi-0.18,5,(91,63,54))
ellipse(708,438,35,22,(255,232,198)); ellipse(695,431,18,13,(255,238,207)); ellipse(721,431,18,13,(255,238,207))
polygon([(701,430),(715,430),(708,439)], (157,78,76))
arc(699,440,10,8,0,1.3,3,(106,67,58)); arc(717,440,10,8,1.84,math.pi,3,(106,67,58))
for side in (-1,1):
    for dy in (-5,7,18): line(680 if side<0 else 736,438+dy,625 if side<0 else 791,426+dy,3,(112,84,67))
for x in (635,781):
    for y in (421,430,439): ellipse(x,y,2.5,2.5,(192,105,85))
# Deep red terracotta pot, front wall drawn over the cat's lower belly.
polygon([(548,579),(876,579),(833,900),(591,900)], (164,61,43))
polygon([(711,589),(868,589),(829,887),(711,887)], (143,48,39))
polygon([(563,595),(600,595),(628,879),(596,879)], (194,78,49))
ellipse(712,582,178,39,(198,76,48))
ellipse(712,578,145,25,(79,55,39)); ellipse(712,575,143,18,(105,70,44))
# Chest and front paws drape over the front rim; most of the belly stays hidden.
ellipse(712,557,82,63,(250,222,176))
ellipse(663,588,46,23,(244,150,70)); ellipse(759,588,46,23,(244,150,70))
line(661,583,661,599,4,(202,103,54)); line(757,583,757,599,4,(202,103,54))
# Leaf hat and the telltale dirty paw.
polygon([(702,315),(670,271),(690,282),(707,303),(724,265),(732,274),(717,314)], (73,143,78))
line(706,310,688,282,2,(166,194,117)); line(710,307,725,276,2,(166,194,117))
ellipse(673,588,12,6,(72,48,35))


def png_chunk(kind, data):
    body = kind + data
    return struct.pack(">I",len(data)) + body + struct.pack(">I",zlib.crc32(body)&0xffffffff)


def write_png(path):
    raw = bytearray()
    stride=W*3
    for y in range(H):
        raw.append(0)  # filter None
        raw.extend(canvas[y*stride:(y+1)*stride])
    data=(b"\x89PNG\r\n\x1a\n" +
          png_chunk(b"IHDR",struct.pack(">IIBBBBB",W,H,8,2,0,0,0)) +
          png_chunk(b"IDAT",zlib.compress(bytes(raw),9)) + png_chunk(b"IEND",b""))
    with open(path,"wb") as f: f.write(data)


if __name__ == "__main__":
    os.makedirs(OUTPUT_DIR,exist_ok=True)
    write_png(os.path.join(OUTPUT_DIR,"entry.png"))
