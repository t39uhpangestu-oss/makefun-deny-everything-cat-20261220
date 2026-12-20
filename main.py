import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
img = Image.new("RGB", (W, H), (24, 28, 48))
d = ImageDraw.Draw(img)

def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

# glowing screen with gibberish
d.rounded_rectangle([90, 60, 934, 430], 28, fill=(170, 235, 255), outline=(10, 10, 20), width=10)
d.rectangle([90, 60, 934, 130], fill=(40, 90, 160))
d.text((120, 78), "TO: BOSS  —  SENT", font=font(44), fill=(255, 255, 255))
for i, line in enumerate(["asdf qwer zxcv jkl;", "pppppppppppppp!!!!", "meow meow meow meow", ";;;;;;;;;;;;;;"]):
    d.text((130, 160 + i * 62), line, font=font(52), fill=(20, 40, 90))

# keyboard
d.rounded_rectangle([70, 760, 954, 970], 24, fill=(45, 45, 60), outline=(0, 0, 0), width=6)
for r in range(3):
    for c in range(12):
        x = 100 + c * 70
        y = 790 + r * 58
        fill = (220, 60, 60) if (r == 1 and c == 9) else (210, 215, 230)
        d.rounded_rectangle([x, y, x + 56, y + 42], 8, fill=fill)
d.rounded_rectangle([330, 925, 700, 962], 10, fill=(210, 215, 230))

# cat body and head
orange = (245, 150, 45)
dark = (180, 95, 25)
d.ellipse([300, 560, 724, 850], fill=orange, outline=dark, width=6)
d.polygon([(350, 500), (390, 350), (480, 460)], fill=orange, outline=dark)
d.polygon([(674, 500), (634, 350), (544, 460)], fill=orange, outline=dark)
d.polygon([(375, 470), (398, 395), (450, 450)], fill=(255, 190, 200))
d.polygon([(649, 470), (626, 395), (574, 450)], fill=(255, 190, 200))
d.ellipse([320, 420, 704, 760], fill=orange, outline=dark, width=6)
for x in (430, 512, 594):
    d.line([x, 435, x, 490], fill=dark, width=10)
# innocent wide eyes looking away
for cx in (440, 584):
    d.ellipse([cx - 52, 540, cx + 52, 640], fill=(255, 255, 255), outline=(0, 0, 0), width=5)
    d.ellipse([cx + 8, 565, cx + 42, 615], fill=(20, 20, 20))
    d.ellipse([cx + 16, 572, cx + 28, 586], fill=(255, 255, 255))
# nose, denying mouth, whiskers
d.polygon([(492, 650), (532, 650), (512, 675)], fill=(230, 90, 120))
d.arc([462, 660, 512, 705], 20, 160, fill=(90, 40, 20), width=6)
d.arc([512, 660, 562, 705], 20, 160, fill=(90, 40, 20), width=6)
for dy in (-18, 0, 18):
    d.line([330, 650 + dy, 455, 660 + dy // 2], fill=(255, 255, 255), width=5)
    d.line([694, 650 + dy, 569, 660 + dy // 2], fill=(255, 255, 255), width=5)
# raised paw swearing innocence
d.line([700, 700, 850, 520], fill=orange, width=70)
d.ellipse([790, 440, 910, 560], fill=orange, outline=dark, width=6)
for dx in (-32, 0, 32):
    d.ellipse([850 + dx - 16, 425, 850 + dx + 16, 465], fill=(255, 190, 200))
d.ellipse([822, 485, 878, 535], fill=(255, 190, 200))
# paw planted on red ENTER key
d.line([360, 760, 720, 845], fill=orange, width=64)
d.ellipse([665, 800, 785, 890], fill=orange, outline=dark, width=6)
for dx in (-30, 0, 30):
    d.ellipse([725 + dx - 14, 845, 725 + dx + 14, 880], fill=(255, 190, 200))

# caption
d.rounded_rectangle([212, 20, 812, 105], 18, fill=(255, 220, 60), outline=(0, 0, 0), width=5)
d.text((512, 63), "I NEVER TOUCHED IT.", font=font(52), fill=(20, 20, 20), anchor="mm")

for folder in ("/output", "output"):
    try:
        os.makedirs(folder, exist_ok=True)
        img.save(os.path.join(folder, "entry.png"))
        break
    except OSError:
        continue
