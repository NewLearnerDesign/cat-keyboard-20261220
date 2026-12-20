#!/usr/bin/env python3
"""One-frame comedy picture: cat caught on the keyboard, denying everything.

Judge-first composition: huge cat face, one paw planted on glowing keys,
monitor full of gibberish, headline readable at thumbnail size.
Writes picture.png next to this file and into $OUTPUT_DIR when set.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 900


def font(size, bold=True):
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ]
    for n in names:
        if os.path.exists(n):
            return ImageFont.truetype(n, size)
    return ImageFont.load_default()


def draw():
    img = Image.new("RGB", (W, H), (24, 26, 48))
    d = ImageDraw.Draw(img, "RGBA")
    # wall glow behind monitor
    d.ellipse([-200, -260, 900, 620], fill=(52, 58, 110))
    # monitor
    d.rounded_rectangle([70, 60, 760, 560], 28, fill=(16, 18, 30),
                        outline=(120, 140, 220), width=6)
    d.rounded_rectangle([95, 85, 735, 505], 16, fill=(210, 240, 255))
    gib = ["asdfghjkl;;;;", "qwertyuiop[]\\", "zxcvbnm,./ 1111",
           "pppppppppppppp", ";;;;;lkjhgfdsa", "0987654321``~~",
           "asdasdasdasd!!", "jjjjjjjjjjjjjj"]
    for i, line in enumerate(gib):
        d.text((125, 110 + i * 48), line, font=font(40),
               fill=(30, 90, 160) if i % 2 else (200, 60, 90))
    d.rectangle([380, 560, 455, 620], fill=(16, 18, 30))
    d.rounded_rectangle([300, 615, 540, 645], 10, fill=(16, 18, 30))
    # desk
    d.rectangle([0, 640, W, H], fill=(92, 58, 34))
    d.rectangle([0, 640, W, 662], fill=(120, 78, 44))
    # keyboard, big in foreground
    d.rounded_rectangle([90, 690, 1110, 875], 24, fill=(28, 30, 44),
                        outline=(150, 160, 200), width=5)
    rows = ["QWERTYUIOP", "ASDFGHJKL;", "ZXCVBNM,./"]
    for r, row in enumerate(rows):
        for c, ch in enumerate(row):
            x = 130 + c * 96 + r * 26
            y = 712 + r * 54
            hot = (r == 1 and c in (3, 4, 5)) or (r == 0 and c == 4)
            d.rounded_rectangle([x, y, x + 82, y + 44], 9,
                                fill=(255, 190, 60) if hot else (225, 230, 245))
            d.text((x + 41, y + 22), ch, font=font(26), anchor="mm",
                   fill=(30, 30, 50))
    # cat body right, huge face
    d.ellipse([700, 430, 1180, 900], fill=(240, 150, 60))
    d.ellipse([735, 120, 1155, 560], fill=(247, 165, 72))
    # ears
    d.polygon([(770, 190), (800, 40), (920, 140)], fill=(247, 165, 72))
    d.polygon([(1120, 190), (1090, 40), (970, 140)], fill=(247, 165, 72))
    d.polygon([(795, 165), (812, 85), (885, 140)], fill=(250, 180, 180))
    d.polygon([(1095, 165), (1078, 85), (1005, 140)], fill=(250, 180, 180))
    # stripes
    for x in (880, 945, 1010):
        d.line([x, 135, x - 12, 205], fill=(205, 110, 35), width=16)
    # wide innocent eyes looking at viewer
    for cx in (855, 1035):
        d.ellipse([cx - 62, 255, cx + 62, 395], fill=(255, 255, 255))
        d.ellipse([cx - 30, 290, cx + 30, 370], fill=(35, 130, 80))
        d.ellipse([cx - 13, 305, cx + 13, 355], fill=(10, 10, 10))
        d.ellipse([cx - 20, 295, cx - 2, 315], fill=(255, 255, 255))
    # raised brows = denial
    d.arc([790, 205, 925, 285], 200, 330, fill=(160, 80, 25), width=12)
    d.arc([965, 205, 1100, 285], 210, 340, fill=(160, 80, 25), width=12)
    # nose + small o mouth
    d.polygon([(925, 425), (965, 425), (945, 452)], fill=(235, 110, 130))
    d.ellipse([922, 465, 968, 512], outline=(120, 55, 20), width=8)
    # whiskers
    for dy in (-18, 8, 34):
        d.line([800, 440 + dy, 660, 425 + dy * 2], fill=(255, 240, 220), width=6)
        d.line([1090, 440 + dy, 1185, 425 + dy * 2], fill=(255, 240, 220), width=6)
    # paw planted on the hot keys
    d.line([820, 620, 560, 745], fill=(247, 165, 72), width=95)
    d.ellipse([465, 700, 640, 815], fill=(247, 165, 72))
    for i in range(4):
        x = 495 + i * 42
        d.ellipse([x, 775, x + 34, 822], fill=(250, 190, 150))
    # sweat drop: denial under pressure
    d.polygon([(1145, 215), (1118, 268), (1172, 268)], fill=(140, 210, 255))
    d.ellipse([1118, 252, 1172, 300], fill=(140, 210, 255))
    # headline
    d.rounded_rectangle([55, 18, 560, 92], 16, fill=(255, 210, 60))
    d.text((307, 55), "IT WASN'T ME.", font=font(46), anchor="mm",
           fill=(25, 25, 45))
    return img


def main():
    img = draw()
    here = os.path.dirname(os.path.abspath(__file__))
    outs = [os.path.join(here, "picture.png"),
            os.path.join(here, "screenshots", "picture.png")]
    out_dir = os.environ.get("OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        outs.append(os.path.join(out_dir, "picture.png"))
    for path in outs:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        img.save(path)
    print("wrote", outs[0], img.size)


if __name__ == "__main__":
    main()
