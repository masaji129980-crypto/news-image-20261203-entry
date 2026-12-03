#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news image (build-time only).

Stories verified from live news sources on 3 Dec 2026:
 1. Mauritania boat disaster - death toll reported at 224 (BBC via Senegalese officials)
 2. Trump demands $1.5 trillion defence budget for FY2027 (Truth Social, Wed 2 Dec US / reported 3 Dec)
 3. UN inquiry: reasonable grounds Israel may have committed war crimes in Lebanon
 4. Russian strikes on Kyiv damage UK ambassador's residence; 24 killed across Ukraine
 5. Storm threatens Southern California with flooding (Los Angeles area)
 6. World Chess Championship: Gukesh draws Game 7, Sindarov keeps two-point lead
Footer: International Day of Persons with Disabilities (3 Dec); SpaceX targets 4 Dec booster flight.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (18, 24, 38)
NAVY = (16, 34, 64)
RED = (178, 34, 34)
BLUE = (28, 84, 160)
TEAL = (14, 110, 110)
GOLD = (176, 124, 20)
GREY = (90, 96, 108)
LIGHT = (226, 232, 240)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.rectangle([0, 0, W, 128], fill=NAVY)
d.text((512, 30), "THE WORLD IN ONE DAY", font=font(FB, 30),
       fill=(255, 255, 255), anchor="ma")
d.text((512, 84), "Thursday  3  December  2026", font=font(FB, 36),
       fill=(255, 214, 90), anchor="ma")
d.line([24, 128, W - 24, 128], fill=RED, width=4)

# ---------- helpers ----------
def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def panel(x, y, w, h, accent):
    d.rounded_rectangle([x, y, x + w, y + h], radius=10, fill=(255, 255, 255),
                        outline=accent, width=3)
    d.rectangle([x, y, x + w, y + 8], fill=accent)


def headline(x, y, max_w, text, size=30):
    lines = wrap(d, text, font(FB, size), max_w)
    yy = y
    for ln in lines:
        d.text((x, yy), ln, font=font(FB, size), fill=INK)
        yy += size + 4
    return yy


def subtext(x, y, max_w, text, size=21):
    lines = wrap(d, text, font(FR, size), max_w)
    yy = y
    for ln in lines:
        d.text((x, yy), ln, font=font(FR, size), fill=(52, 58, 70))
        yy += size + 5
    return yy


def tag(x, y, text, color):
    f = font(FB, 18)
    tw = d.textlength(text, font=f) + 18
    d.rounded_rectangle([x, y, x + tw, y + 28], radius=5, fill=color)
    d.text((x + 9, y + 4), text, font=f, fill=(255, 255, 255))


# ---------- lead story: Mauritania boat ----------
LX, LY, LW, LH = 24, 144, 976, 268
panel(LX, LY, LW, LH, RED)
tag(LX + 16, LY + 20, "LEAD STORY  •  WEST AFRICA", RED)
# drawn sea + boat scene (left)
bx, by = LX + 16, LY + 62
d.rectangle([bx, by, bx + 250, by + 180], fill=(198, 222, 240))
d.ellipse([bx + 18, by + 8, bx + 66, by + 56], fill=(255, 236, 150))  # sun
for i, wy in enumerate([by + 96, by + 128, by + 160]):
    col = (28, 84, 160) if i % 2 == 0 else (52, 120, 190)
    for k in range(5):
        d.arc([bx + k * 52 - 12, wy, bx + k * 52 + 40, wy + 26],
              start=180, end=360, fill=col, width=5)
# boat hull + sail, tilted as if capsizing
d.polygon([(bx + 78, by + 128), (bx + 196, by + 96), (bx + 210, by + 122),
           (bx + 96, by + 150)], fill=(122, 62, 32))
d.polygon([(bx + 132, by + 92), (bx + 132, by + 26), (bx + 186, by + 88)],
          fill=(240, 240, 240))
d.line([bx + 132, by + 26, bx + 132, by + 96], fill=INK, width=4)
hx = LX + 300
yy = headline(hx, LY + 56, LW - 330, "224 FEARED DEAD AS MIGRANT BOAT CAPSIZES OFF MAURITANIA", 34)
subtext(hx, yy + 8, LW - 330,
        "Boat from Senegal, carrying about 395 people bound for Spain, overturns near Nouadhibou. Only 171 survive.", 22)

# ---------- 2x2 grid ----------
GX, GY = 24, 428
PW, PH, GAP = 480, 196, 16
GY2 = GY + PH + GAP

# A: Trump budget
panel(GX, GY, PW, PH, BLUE)
tag(GX + 14, GY + 16, "UNITED STATES", BLUE)
# capitol dome icon
cx, cy = GX + 66, GY + 108
d.polygon([(cx - 52, cy + 40), (cx - 52, cy + 8), (cx + 52, cy + 8), (cx + 52, cy + 40)],
          fill=(200, 208, 220))
d.pieslice([cx - 34, cy - 26, cx + 34, cy + 20], 180, 360, fill=(28, 84, 160))
d.rectangle([cx - 3, cy - 40, cx + 3, cy - 24], fill=(28, 84, 160))
d.ellipse([cx - 5, cy - 46, cx + 5, cy - 36], fill=(28, 84, 160))
yy = headline(GX + 150, GY + 48, PW - 168, "TRUMP DEMANDS $1.5TN DEFENCE BUDGET", 25)
subtext(GX + 150, yy + 6, PW - 168,
        "Urges Congress to approve record 2027 spending.", 18)

# B: UN Lebanon report
panel(GX + PW + GAP, GY, PW, PH, TEAL)
tag(GX + PW + GAP + 14, GY + 16, "UNITED NATIONS", TEAL)
# scales of justice icon
sx, sy = GX + PW + GAP + 66, GY + 108
d.line([sx, sy - 52, sx, sy + 44], fill=TEAL, width=5)
d.line([sx - 44, sy - 44, sx + 44, sy - 44], fill=TEAL, width=5)
d.polygon([(sx - 58, sy + 6), (sx - 30, sy + 6), (sx - 44, sy - 44)], fill=(14, 110, 110))
d.polygon([(sx + 30, sy + 6), (sx + 58, sy + 6), (sx + 44, sy - 44)], fill=(14, 110, 110))
d.rectangle([sx - 34, sy + 44, sx + 34, sy + 52], fill=TEAL)
yy = headline(GX + PW + GAP + 150, GY + 48, PW - 168,
              "UN: ISRAEL MAY HAVE COMMITTED WAR CRIMES", 25)
subtext(GX + PW + GAP + 150, yy + 6, PW - 168,
        "Inquiry finds 'reasonable grounds' over the Lebanon conflict.", 18)

# C: Kyiv strikes
panel(GX, GY2, PW, PH, RED)
tag(GX + 14, GY2 + 16, "UKRAINE", RED)
# skyline + blast icon
kx, ky = GX + 66, GY2 + 108
for bx2, bw, bh in [(kx - 56, 30, 74), (kx - 20, 26, 96), (kx + 12, 30, 64), (kx + 44, 22, 84)]:
    d.rectangle([bx2, ky + 44 - bh, bx2 + bw, ky + 44], fill=(90, 96, 108))
d.polygon([(kx + 8, ky - 40), (kx + 22, ky - 12), (kx + 36, ky - 40), (kx + 22, ky - 18),
           (kx + 44, ky - 26), (kx + 26, ky - 4), (kx + 34, ky + 12), (kx + 12, ky + 2),
           (kx + 2, ky + 14), (kx + 12, ky - 2), (kx - 6, ky - 8), (kx + 12, ky - 16)],
          fill=(255, 170, 40))
d.ellipse([kx + 8, ky - 34, kx + 36, ky - 6], fill=(255, 214, 90))
yy = headline(GX + 150, GY2 + 48, PW - 168, "KYIV HIT: UK ENVOY'S HOME DAMAGED", 25)
subtext(GX + 150, yy + 6, PW - 168,
        "Russian missile and drone strikes kill 24 across Ukraine.", 18)

# D: California storm
panel(GX + PW + GAP, GY2, PW, PH, (60, 90, 140))
tag(GX + PW + GAP + 14, GY2 + 16, "UNITED STATES  •  WEATHER", (60, 90, 140))
# rain cloud icon
rx, ry = GX + PW + GAP + 66, GY2 + 100
d.ellipse([rx - 52, ry - 22, rx - 6, ry + 22], fill=(90, 96, 108))
d.ellipse([rx - 28, ry - 38, rx + 26, ry + 16], fill=(120, 126, 138))
d.ellipse([rx + 6, ry - 20, rx + 52, ry + 22], fill=(90, 96, 108))
d.rectangle([rx - 46, ry + 6, rx + 48, ry + 24], fill=(90, 96, 108))
for dx in (-36, -12, 12, 36):
    d.line([rx + dx, ry + 34, rx + dx - 6, ry + 58], fill=(28, 84, 160), width=5)
yy = headline(GX + PW + GAP + 150, GY2 + 48, PW - 168,
              "STORM THREATENS SOUTHERN CALIFORNIA", 25)
subtext(GX + PW + GAP + 150, yy + 6, PW - 168,
        "Heavy rain brings flood fears to the Los Angeles area.", 18)

# ---------- bottom strip: chess + footer ----------
BY = GY2 + PH + GAP  # 836
panel(24, BY, 976, 104, GOLD)
tag(40, BY + 14, "SPORT  •  CHESS", GOLD)
# mini chessboard
cx0, cy0 = 40, BY + 48
for r in range(2):
    for c in range(4):
        col = INK if (r + c) % 2 == 0 else (255, 255, 255)
        d.rectangle([cx0 + c * 22, cy0 + r * 22, cx0 + c * 22 + 22, cy0 + r * 22 + 22],
                    fill=col, outline=INK)
d.ellipse([cx0 + 26, cy0 + 4, cx0 + 62, cy0 + 40], fill=RED)  # highlighted piece
d.text((cx0 + 35, cy0 + 8), "K", font=font(FB, 26), fill=(255, 255, 255))
yy = headline(170, BY + 40, 976 - 200, "CHESS: GUKESH DRAWS GAME 7", 27)
subtext(170, yy + 6, 976 - 200,
        "World Championship: Sindarov keeps a two-point lead.", 20)

# footer line
d.line([24, 962, W - 24, 962], fill=GREY, width=2)
d.text((512, 978), "Also today: International Day of Persons with Disabilities  •  SpaceX targets 4 Dec for 15th booster flight",
       font=font(FR, 17), fill=GREY, anchor="ma")

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
