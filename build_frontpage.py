#!/usr/bin/env python3
"""Draw the front page for Sunday 6 December 2026 — make.fun news image.

Pure Pillow, no network, no timestamps: the render is deterministic, so
re-running this file always writes the same bytes.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (22, 22, 22)
NAVY = (20, 33, 61)
NAVY_SOFT = (38, 56, 92)
RED = (179, 32, 44)
GOLD = (201, 162, 39)
RULE = (120, 110, 88)
GREY = (84, 82, 76)
HERO_BG = (246, 232, 226)
CARD_BG = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_I = "/usr/share/fonts/truetype/liberation/LiberationSans-Italic.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width; returns a list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, width, fill, leading=None):
    """Draw a wrapped paragraph; returns the y just below it."""
    x, y = xy
    leading = leading or int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, color=RED):
    f = font(SANS_B, 19)
    draw.text((x, y), text, font=f, fill=color)
    return y + 26


def why(draw, x, y, width, text):
    f = font(SANS_I, 18)
    draw.text((x, y), "WHY IT MATTERS: ", font=font(SANS_B, 18), fill=RED)
    w0 = draw.textlength("WHY IT MATTERS: ", font=font(SANS_B, 18))
    lines = wrap(draw, text, f, width - w0)
    yy = y
    draw.text((x + w0, yy), lines[0], font=f, fill=INK)
    for line in lines[1:]:
        yy += 20
        draw.text((x, yy), line, font=f, fill=INK)
    return yy + 20


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.text((28, 14), "THE WORLD TODAY", font=font(SERIF, 58), fill=(255, 255, 255))
    d.text((28, 82), "The day's world news in one page", font=font(SERIF_REG, 20),
           fill=(210, 208, 196))
    date_txt = "SUNDAY 6 DECEMBER 2026"
    dw = d.textlength(date_txt, font=font(SANS_B, 24))
    d.text((W - 28 - dw, 22), date_txt, font=font(SANS_B, 24), fill=GOLD)
    d.text((W - 28 - dw, 58), "make.fun picture of the day",
           font=font(SANS_I, 18), fill=(210, 208, 196))
    d.rectangle([0, 118, W, 122], fill=GOLD)

    # ---- Stat strip ----------------------------------------------
    stats = [
        ("5", "TANKERS ABLAZE\nIN HORMUZ"),
        ("8", "KILLED AT THE\nREKO DIQ MINE"),
        ("26", "DEAD IN CHINA\nTUNNEL FIRE"),
        ("65", "YEARS SINCE THE LAST\nUS MILITARY EXECUTION"),
    ]
    cell = W // 4
    for i, (num, label) in enumerate(stats):
        x0 = i * cell
        d.text((x0 + 22, 128), num, font=font(SERIF, 40), fill=RED)
        nw = d.textlength(num, font=font(SERIF, 40))
        yy = 132
        for line in label.split("\n"):
            d.text((x0 + 22 + nw + 10, yy), line, font=font(SANS_B, 13), fill=INK)
            yy += 17
        if i:
            d.line([x0, 128, x0, 188], fill=RULE, width=1)
    d.line([0, 196, W, 196], fill=RULE, width=1)

    # ---- Hero: Gaza ----------------------------------------------
    d.rectangle([16, 204, W - 16, 464], fill=HERO_BG, outline=RED, width=2)
    d.rectangle([16, 204, W - 16, 238], fill=RED)
    d.text((32, 212), "GAZA  •  SUNDAY MORNING  •  THE DAY'S TOP STORY",
           font=font(SANS_B, 19), fill=(255, 255, 255))
    hx, hy = 32, 248
    hy = para(d, (hx, hy), "HAMAS MILITARY CHIEF",
              font(SERIF, 44), 560, INK, leading=48)
    hy = para(d, (hx, hy), "KILLED IN GAZA STRIKE",
              font(SERIF, 44), 560, INK, leading=48)
    hy += 6
    hy = para(d, (hx, hy),
              "Israel says Nafez Sabih, head of the Al-Qassam Brigades, died in an "
              "overnight strike on a Gaza City flat.",
              font(SANS, 19), 560, INK, leading=23)
    hy += 8
    d.text((hx, hy), "3 KILLED, 9 WOUNDED  •  5TH COMMANDER",
           font=font(SANS_B, 18), fill=RED)
    hy += 26
    why(d, hx, hy, 560, "A shaky ceasefire faces its sharpest test.")
    # Hero schematic: night skyline, blast burst, tally marks.
    sx0, sy0, sx1, sy1 = 640, 248, 976, 452
    d.rectangle([sx0, sy0, sx1, sy1], fill=NAVY)
    d.text((sx0 + 12, sy0 + 8), "GAZA CITY — OVERNIGHT STRIKE",
           font=font(SANS_B, 15), fill=(255, 255, 255))
    for bx, bw, bh in [(652, 46, 120), (706, 34, 88), (748, 52, 140),
                       (808, 38, 100), (854, 44, 128), (906, 36, 92)]:
        d.rectangle([bx, sy1 - bh, bx + bw, sy1], fill=(12, 20, 38))
        for wx in range(bx + 8, bx + bw - 6, 14):
            for wy in range(sy1 - bh + 10, sy1 - 8, 18):
                d.rectangle([wx, wy, wx + 5, wy + 7], fill=(232, 196, 90))
    cx, cy = 820, 330
    for r, col in [(56, GOLD), (40, (232, 120, 60)), (24, (255, 226, 150))]:
        pts = []
        for k in range(16):
            import math
            ang = math.pi * k / 8
            rr = r if k % 2 == 0 else r * 0.45
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        d.polygon(pts, fill=col)

    # ---- Leads: 2 x 2 --------------------------------------------
    leads = [
        ("HORMUZ", "FIVE TANKERS ABLAZE IN THE STRAIT",
         "Iran says five tankers were hit by explosions and caught fire. "
         "Britain's maritime agency confirmed three vessels struck off "
         "Fujairah; Iran's account is unverified.",
         "The world's busiest oil artery is now a shooting gallery."),
        ("REKO DIQ, PAKISTAN", "EIGHT KILLED AS GUNMEN STORM COPPER MINE",
         "Baloch separatists seized hostages at Barrick's Reko Diq mine. Three "
         "foreign workers and five Pakistanis were killed; 950+ were rescued. "
         "Barrick has halted all work.",
         "A blow to Pakistan's bid for foreign mining money."),
        ("FORT HOOD, USA", "FIRST US MILITARY EXECUTION IN 65 YEARS",
         "Nidal Hasan, who killed 13 at Fort Hood in 2009, was executed by a "
         "14-soldier firing squad — the first military execution since 1961.",
         "A 17-year case closes; the method itself made history."),
        ("FUJIAN, CHINA", "26 DEAD IN TUNNEL FIRE",
         "A truck tyre caught fire in the Jikeng tunnel late on Friday, trapping "
         "a bus of about 40. Twenty-two died at the scene, four more in hospital.",
         "The world's deadliest road tunnel fire in years."),
    ]
    gx, gy = 16, 476
    cw, ch = (W - 32 - 16) // 2, 224
    for idx, (kick, head, body, why_txt) in enumerate(leads):
        x0 = gx + (idx % 2) * (cw + 16)
        y0 = gy + (idx // 2) * (ch + 10)
        d.rectangle([x0, y0, x0 + cw, y0 + ch], fill=CARD_BG, outline=RULE, width=1)
        d.rectangle([x0, y0, x0 + cw, y0 + 4], fill=NAVY)
        yy = y0 + 12
        yy = kicker(d, x0 + 16, yy, kick)
        yy = para(d, (x0 + 16, yy), head, font(SERIF, 24), cw - 32, INK, leading=28)
        yy += 2
        yy = para(d, (x0 + 16, yy), body, font(SANS, 17), cw - 32, INK, leading=21)
        why(d, x0 + 16, y0 + ch - 48, cw - 32, why_txt)

    # ---- Also strip ----------------------------------------------
    ay = 942
    d.line([16, ay, W - 16, ay], fill=RULE, width=1)
    also = ("ALSO:  Gambia votes with marbles — results due today  •  US jobs fell "
            "6,000; unemployment 4.0%  •  UK spy chief: 600,000+ Russian troops "
            "killed  •  Australia's under-16 ban hits 1.5m accounts  •  3 killed "
            "in Malang market collapse")
    para(d, (16, ay + 8), also, font(SANS, 17), W - 32, GREY, leading=22)

    # ---- Footer ---------------------------------------------------
    d.line([16, 1000, W - 16, 1000], fill=RULE, width=1)
    d.text((16, 1006), "Sources: Al Jazeera · AP · Reuters · CCTV · Barrick Mining · US Army",
           font=font(SANS, 14), fill=GREY)
    ft = "Image: kingz247 for make.fun"
    fw = d.textlength(ft, font=font(SANS_B, 14))
    d.text((W - 16 - fw, 1006), ft, font=font(SANS_B, 14), fill=GREY)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()