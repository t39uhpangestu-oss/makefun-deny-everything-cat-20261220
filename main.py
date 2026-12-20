import os, struct, zlib, math

W = H = 1024
px = bytearray(W * H * 3)

def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i+3] = bytes(c)

def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        row = y * W * 3
        for x in range(max(0, x0), min(W, x1)):
            i = row + x * 3
            px[i:i+3] = bytes(c)

def ellipse(x0, y0, x1, y1, c, outline=None, ow=5):
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    rx, ry = (x1 - x0) / 2, (y1 - y0) / 2
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            v = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
            if v <= 1:
                inner = ((x - cx) / max(1, rx - ow)) ** 2 + ((y - cy) / max(1, ry - ow)) ** 2
                set_px(x, y, outline if outline and inner > 1 else c)

def line(x0, y0, x1, y1, c, w=5):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    r = w // 2
    for s in range(steps + 1):
        x = int(x0 + (x1 - x0) * s / steps)
        y = int(y0 + (y1 - y0) * s / steps)
        rect(x - r, y - r, x + r + 1, y + r + 1, c)

def polygon(points, c):
    ys = [p[1] for p in points]
    for y in range(max(0, min(ys)), min(H, max(ys) + 1)):
        nodes = []
        for i in range(len(points)):
            x0, y0 = points[i]
            x1, y1 = points[(i + 1) % len(points)]
            if (y0 <= y < y1) or (y1 <= y < y0):
                nodes.append(int(x0 + (y - y0) * (x1 - x0) / (y1 - y0)))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            rect(nodes[i], y, nodes[i+1] + 1, y + 1, c)

FONT = {
 'A':"01110 10001 10001 11111 10001 10001 10001",'B':"11110 10001 10001 11110 10001 10001 11110",
 'C':"01110 10001 10000 10000 10000 10001 01110",'D':"11100 10010 10001 10001 10001 10010 11100",
 'E':"11111 10000 10000 11110 10000 10000 11111",'F':"11111 10000 10000 11110 10000 10000 10000",
 'G':"01110 10001 10000 10111 10001 10001 01111",'H':"10001 10001 10001 11111 10001 10001 10001",
 'I':"01110 00100 00100 00100 00100 00100 01110",'J':"00111 00010 00010 00010 00010 10010 01100",
 'K':"10001 10010 10100 11000 10100 10010 10001",'L':"10000 10000 10000 10000 10000 10000 11111",
 'M':"10001 11011 10101 10101 10001 10001 10001",'N':"10001 11001 10101 10011 10001 10001 10001",
 'O':"01110 10001 10001 10001 10001 10001 01110",'P':"11110 10001 10001 11110 10000 10000 10000",
 'Q':"01110 10001 10001 10001 10101 10010 01101",'R':"11110 10001 10001 11110 10100 10010 10001",
 'S':"01111 10000 10000 01110 00001 00001 11110",'T':"11111 00100 00100 00100 00100 00100 00100",
 'U':"10001 10001 10001 10001 10001 10001 01110",'V':"10001 10001 10001 10001 10001 01010 00100",
 'W':"10001 10001 10001 10101 10101 11011 10001",'X':"10001 01010 00100 00100 00100 01010 10001",
 'Y':"10001 01010 00100 00100 00100 00100 00100",'Z':"11111 00001 00010 00100 01000 10000 11111",
 '0':"01110 10001 10011 10101 11001 10001 01110",'1':"00100 01100 00100 00100 00100 00100 01110",
 '2':"01110 10001 00001 00110 01000 10000 11111",'3':"11111 00010 00100 00010 00001 10001 01110",
 '4':"00010 00110 01010 10010 11111 00010 00010",'5':"11111 10000 11110 00001 00001 10001 01110",
 '6':"00110 01000 10000 11110 10001 10001 01110",'7':"11111 00001 00010 00100 01000 01000 01000",
 '8':"01110 10001 10001 01110 10001 10001 01110",'9':"01110 10001 10001 01111 00001 00010 01100",
 ' ':"00000 00000 00000 00000 00000 00000 00000",'.':"00000 00000 00000 00000 00000 01100 01100",
 '!':"00100 00100 00100 00100 00100 00000 00100",';':"00000 01100 01100 00000 01100 01100 01000",
 ':':"00000 01100 01100 00000 01100 01100 00000",'-':"00000 00000 00000 01110 00000 00000 00000",
}

def text(x, y, s, scale, c):
    for ch in s.upper():
        glyph = FONT.get(ch, FONT[' ']).split()
        for gy, row in enumerate(glyph):
            for gx, bit in enumerate(row):
                if bit == '1':
                    rect(x + gx * scale, y + gy * scale, x + (gx + 1) * scale, y + (gy + 1) * scale, c)
        x += 6 * scale

def save():
    raw = b''.join(b'\x00' + bytes(px[y*W*3:(y+1)*W*3]) for y in range(H))
    def chunk(tag, data):
        return struct.pack('>I', len(data)) + tag + data + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff)
    png = (b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
           + chunk(b'IDAT', zlib.compress(raw, 6)) + chunk(b'IEND', b''))
    for folder in ('/output', 'output'):
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, 'entry.png'), 'wb') as f:
                f.write(png)
            return
        except OSError:
            continue

rect(0, 0, W, H, (24, 28, 48))
# glowing screen with gibberish
rect(90, 60, 934, 430, (170, 235, 255))
rect(90, 60, 934, 130, (40, 90, 160))
text(120, 82, "TO: BOSS - SENT", 6, (255, 255, 255))
for i, s in enumerate(["ASDF QWER ZXCV JKL;", "PPPPPPPPPPPP!!!!", "MEOW MEOW MEOW", ";;;;;;;;;;;;"]):
    text(130, 165 + i * 62, s, 7, (20, 40, 90))
# keyboard
rect(70, 760, 954, 970, (45, 45, 60))
for r in range(3):
    for c in range(12):
        x, y = 100 + c * 70, 790 + r * 58
        rect(x, y, x + 56, y + 42, (220, 60, 60) if (r == 1 and c == 9) else (210, 215, 230))
rect(330, 925, 700, 962, (210, 215, 230))
# cat
orange, dark, pink = (245, 150, 45), (180, 95, 25), (255, 190, 200)
ellipse(300, 560, 724, 850, orange, dark)
polygon([(350, 500), (390, 350), (480, 460)], orange)
polygon([(674, 500), (634, 350), (544, 460)], orange)
polygon([(375, 470), (398, 395), (450, 450)], pink)
polygon([(649, 470), (626, 395), (574, 450)], pink)
ellipse(320, 420, 704, 760, orange, dark)
for x in (430, 512, 594):
    line(x, 435, x, 490, dark, 10)
for cx in (440, 584):
    ellipse(cx - 52, 540, cx + 52, 640, (255, 255, 255), (0, 0, 0))
    ellipse(cx + 8, 565, cx + 42, 615, (20, 20, 20))
    ellipse(cx + 16, 572, cx + 28, 586, (255, 255, 255))
polygon([(492, 650), (532, 650), (512, 675)], (230, 90, 120))
for dy in (-18, 0, 18):
    line(330, 650 + dy, 455, 660 + dy // 2, (255, 255, 255), 5)
    line(694, 650 + dy, 569, 660 + dy // 2, (255, 255, 255), 5)
line(700, 700, 850, 520, orange, 70)
ellipse(790, 440, 910, 560, orange, dark)
for dx in (-32, 0, 32):
    ellipse(850 + dx - 16, 425, 850 + dx + 16, 465, pink)
ellipse(822, 485, 878, 535, pink)
line(360, 760, 720, 845, orange, 64)
ellipse(665, 800, 785, 890, orange, dark)
for dx in (-30, 0, 30):
    ellipse(725 + dx - 14, 845, 725 + dx + 14, 880, pink)
# caption
rect(205, 18, 820, 108, (255, 220, 60))
text(262, 38, "I NEVER TOUCHED IT.", 7, (20, 20, 20))
save()
