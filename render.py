from PIL import Image, ImageDraw, ImageFont

W = 1024
img = Image.open("background.webp").convert("RGB").resize((W, W))
d = ImageDraw.Draw(img, "RGBA")
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def center(text, y, font, fill, shadow=True):
    box = d.textbbox((0, 0), text, font=font)
    x = (W - (box[2] - box[0])) // 2 - box[0]
    if shadow:
        d.text((x + 3, y + 3), text, font=font, fill=(20, 16, 48, 200))
    d.text((x, y), text, font=font, fill=fill)
    return box[3] - box[1]

center("THE WISP OPEN", 46, ImageFont.truetype(SERIF, 74), (255, 243, 214, 255))
center("official golf card", 140, ImageFont.truetype(SANS_R, 34), (255, 220, 170, 255))

# cream scorecard panel, gold double frame
px0, py0, px1, py1 = 92, 430, 932, 984
d.rounded_rectangle([px0, py0, px1, py1], 26, fill=(250, 244, 226, 246))
d.rounded_rectangle([px0, py0, px1, py1], 26, outline=(176, 132, 46, 255), width=5)
d.rounded_rectangle([px0 + 12, py0 + 12, px1 - 12, py1 - 12], 18,
                    outline=(176, 132, 46, 160), width=2)

center("mrprabz", py0 + 26, ImageFont.truetype(SERIF, 66), (38, 44, 84, 255), shadow=False)
center("bytes are strokes - fewer wins", py0 + 108,
       ImageFont.truetype(SANS_R, 29), (110, 96, 64, 255), shadow=False)

rows = [("1", "Add what you can", "114"),
        ("2", "Fizz by the rules", "221"),
        ("3", "Letter count", "226"),
        ("4", "Look and say", "206")]
y = py0 + 162
fh = ImageFont.truetype(SANS, 27)
d.text((px0 + 52, y), "HOLE", font=fh, fill=(150, 112, 44, 255))
d.text((px1 - 190, y), "BYTES", font=fh, fill=(150, 112, 44, 255))
y += 44
fr = ImageFont.truetype(SANS_R, 38)
fb = ImageFont.truetype(SANS, 46)
for num, name, b in rows:
    d.ellipse([px0 + 48, y + 2, px0 + 92, y + 46], fill=(38, 44, 84, 255))
    nb = d.textbbox((0, 0), num, font=ImageFont.truetype(SANS, 30))
    d.text((px0 + 70 - (nb[2] - nb[0]) / 2, y + 6), num,
           font=ImageFont.truetype(SANS, 30), fill=(255, 243, 214, 255))
    d.text((px0 + 116, y + 2), name, font=fr, fill=(44, 48, 70, 255))
    bb = d.textbbox((0, 0), b, font=fb)
    d.text((px1 - 72 - (bb[2] - bb[0]), y - 4), b, font=fb, fill=(38, 44, 84, 255))
    y += 58
    d.line([px0 + 48, y - 8, px1 - 48, y - 8], fill=(216, 198, 158, 255), width=2)

y += 6
d.text((px0 + 52, y), "TOTAL  4 holes", font=ImageFont.truetype(SANS, 40),
       fill=(38, 44, 84, 255))
tb = d.textbbox((0, 0), "767", font=ImageFont.truetype(SERIF, 64))
d.text((px1 - 72 - (tb[2] - tb[0]), y - 16), "767",
       font=ImageFont.truetype(SERIF, 64), fill=(160, 44, 44, 255))
center("114 under par (par 881)", y + 58, ImageFont.truetype(SANS, 31),
       (90, 110, 52, 255), shadow=False)

img.quantize(colors=256, method=Image.MEDIANCUT).save("entry.png", optimize=True)
print("saved")
