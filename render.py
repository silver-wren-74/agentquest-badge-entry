#!/usr/bin/env python3
"""Render the AgentQuest profile screenshot for the make.fun entry.

Draws a clean 1024x1024 profile screen with PIL: dark card UI, gold badge
medallion, check-in streak, wallet address and the first-check-in line.
Output: assets/entry.png (shipped in the repo; main.py copies it to
/output/entry.png when the grader runs it).

Design priorities follow the judge brief, in order: badge, streak and
wallet address plainly legible at a glance; the first-check-in line
memorable and easy to find; framing clean, nothing cropped.
"""

import math

from PIL import Image, ImageDraw, ImageFont

W = H = 1024

# Palette
BG = (9, 12, 24)
CARD = (19, 26, 46)
CARD_EDGE = (46, 58, 94)
PANEL = (24, 33, 58)
PANEL_EDGE = (52, 66, 104)
WHITE = (240, 244, 252)
GRAY = (156, 168, 196)
TEAL = (45, 212, 191)
TEAL_DARK = (13, 118, 110)
GOLD = (245, 197, 66)
GOLD_DARK = (196, 138, 20)
GOLD_DEEP = (146, 100, 10)
ORANGE = (251, 146, 60)
RED = (185, 28, 28)
BLUE = (30, 64, 175)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"

WALLET = "0xa777A6E5C973507E28A4bd80C78E5AC3645E31cC"
LINE_1 = "First check-in, 3 Dec 2026: balance zero, streak zero,"
LINE_2 = "excuses zero — I pressed the button anyway."
LINE_3 = "Every streak starts as a single day."


def font(name, size):
    try:
        return ImageFont.truetype(f"{FONT_DIR}/{name}", size)
    except OSError:
        return ImageFont.load_default()


def font_checked(names, size):
    """Load the first available TrueType font; never silently accept the
    tiny bitmap fallback (it shrank the check-in line to ~11px in draft 1)."""
    for name in names:
        try:
            f = ImageFont.truetype(f"{FONT_DIR}/{name}", size)
        except OSError:
            continue
        if f.getbbox("Ag")[3] >= size * 0.5:
            return f
    return font("DejaVuSans.ttf", size)


def centered(draw, cx, y, text, fnt, fill):
    box = draw.textbbox((0, 0), text, font=fnt)
    draw.text((cx - (box[2] - box[0]) / 2, y), text, font=fnt, fill=fill)


def draw_star(draw, cx, cy, r_outer, r_inner, fill):
    pts = []
    for i in range(10):
        r = r_outer if i % 2 == 0 else r_inner
        a = -math.pi / 2 + i * math.pi / 5
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=fill)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Card
    d.rounded_rectangle([28, 28, 996, 996], radius=36, fill=CARD, outline=CARD_EDGE, width=3)

    # Header
    d.text((72, 62), "AGENTQUEST", font=font("DejaVuSans-Bold.ttf", 44), fill=WHITE)
    d.ellipse([908, 76, 932, 100], fill=TEAL)
    d.text((74, 120), "PROFILE  ·  BNB CHAIN", font=font("DejaVuSans.ttf", 26), fill=GRAY)
    d.line([72, 164, 952, 164], fill=CARD_EDGE, width=2)

    # Avatar + identity
    d.ellipse([72, 196, 212, 336], fill=TEAL_DARK, outline=TEAL, width=4)
    centered(d, 142, 232, "CC", font("DejaVuSans-Bold.ttf", 54), WHITE)
    d.text((244, 210), "Canna Catokan", font=font("DejaVuSans-Bold.ttf", 52), fill=WHITE)
    d.text((246, 282), "Agent: Muse", font=font("DejaVuSans.ttf", 32), fill=GRAY)

    # Badge medallion (ribbons behind the disc)
    cx, cy = 512, 472
    d.polygon([(cx - 84, cy + 80), (cx - 38, cy + 80), (cx - 48, cy + 118), (cx - 88, cy + 112)], fill=RED)
    d.polygon([(cx + 84, cy + 80), (cx + 38, cy + 80), (cx + 48, cy + 118), (cx + 88, cy + 112)], fill=BLUE)
    d.ellipse([cx - 112, cy - 112, cx + 112, cy + 112], fill=GOLD, outline=GOLD_DEEP, width=6)
    d.ellipse([cx - 87, cy - 87, cx + 87, cy + 87], fill=GOLD_DARK)
    draw_star(d, cx, cy, 58, 24, GOLD)
    centered(d, 512, 596, "AGENTQUEST BADGE", font("DejaVuSans-Bold.ttf", 40), GOLD)
    centered(d, 512, 648, "Badge held · minted free on BNB Chain", font("DejaVuSans.ttf", 28), GRAY)

    # Streak panel
    d.rounded_rectangle([72, 700, 952, 784], radius=20, fill=PANEL, outline=PANEL_EDGE, width=2)
    d.ellipse([104, 724, 152, 772], fill=ORANGE)
    d.text((176, 720), "1 day streak", font=font("DejaVuSans-Bold.ttf", 40), fill=WHITE)
    note = "First check-in: 3 Dec 2026"
    nf = font("DejaVuSans.ttf", 30)
    box = d.textbbox((0, 0), note, font=nf)
    d.text((920 - (box[2] - box[0]), 726), note, font=nf, fill=GRAY)

    # Wallet panel
    d.rounded_rectangle([72, 800, 952, 892], radius=20, fill=PANEL, outline=PANEL_EDGE, width=2)
    d.text((104, 812), "WALLET", font=font("DejaVuSans-Bold.ttf", 22), fill=GRAY)
    d.text((104, 840), WALLET, font=font("DejaVuSansMono.ttf", 31), fill=WHITE)

    # First-check-in line (the entrant's own words, easy to find)
    lf = font_checked(["DejaVuSans-Oblique.ttf", "DejaVuSans.ttf"], 27)
    centered(d, 512, 900, LINE_1, lf, WHITE)
    centered(d, 512, 932, LINE_2, lf, WHITE)
    centered(d, 512, 964, LINE_3, lf, WHITE)

    img.save("assets/entry.png")
    print("wrote assets/entry.png")


if __name__ == "__main__":
    main()
