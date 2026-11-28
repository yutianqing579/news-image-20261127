#!/usr/bin/env python3
"""Draw the 27 November 2026 edition of THE WORLD TODAY as one 1024x1024 page.

Layout (my own design for this edition):
  * a solid black masthead band across the top, paper name in white serif,
    the date block right-aligned inside the band, a red rule beneath it;
  * the lead story as a split block: headline, standfirst and body in the
    left half, a drawn scene panel in the right half;
  * the second story as a full-width tinted strip, text in two columns;
  * the four briefs as one horizontal row of four narrow columns;
  * a black footer band carrying the ALSO TODAY lines.
Only Pillow is used. The drawing is fully deterministic: no randomness,
no clock, no network, no subprocesses.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W = 1024
H = 1024

PAPER = (247, 243, 234)
INK = (18, 18, 18)
RED = (163, 22, 33)
GREY = (92, 88, 80)
STRIP_BG = (236, 231, 218)
SKY = (206, 221, 233)
SLATE = (52, 66, 79)
GROUND = (43, 39, 34)

FONT_DIR = "/usr/share/fonts/truetype"
SERIF = os.path.join(FONT_DIR, "dejavu", "DejaVuSerif.ttf")
SERIF_B = os.path.join(FONT_DIR, "dejavu", "DejaVuSerif-Bold.ttf")
SERIF_I = os.path.join(FONT_DIR, "liberation", "LiberationSerif-Italic.ttf")
SANS = os.path.join(FONT_DIR, "dejavu", "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "dejavu", "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Split text into lines that fit width, breaking on word boundaries."""
    lines = []
    current = ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def block(draw, x, y, text, fnt, width, line_h, fill=INK):
    """Draw wrapped text starting at (x, y); return the y just past it."""
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += line_h
    return y


def dashed(draw, x0, y0, x1, y1, fill, dash=13, gap=9, width=3):
    """Draw a dashed straight line between two points."""
    import math

    total = math.hypot(x1 - x0, y1 - y0)
    ux = (x1 - x0) / total
    uy = (y1 - y0) / total
    pos = 0.0
    while pos < total:
        end = min(pos + dash, total)
        draw.line(
            [x0 + ux * pos, y0 + uy * pos, x0 + ux * end, y0 + uy * end],
            fill=fill,
            width=width,
        )
        pos += dash + gap


def burst(draw, cx, cy, r_long, r_short, fill):
    """Draw a simple explosion star centred on (cx, cy)."""
    import math

    pts = []
    for i in range(16):
        r = r_long if i % 2 == 0 else r_short
        a = math.pi * i / 8.0
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=fill)


def draw_scene(draw, x0, y0, x1, y1):
    """Flat-drawn scene: Kuwait towers, a military compound, a drone strike."""
    draw.rectangle([x0, y0, x1, y1], fill=SKY)
    # pale sun, top left of the panel
    draw.ellipse([x0 + 26, y0 + 22, x0 + 74, y0 + 70], fill=(240, 226, 160))
    # distant skyline blocks
    for bx, bw, bh in ((8, 34, 74), (52, 26, 52), (392, 30, 64), (428, 22, 44)):
        draw.rectangle(
            [x0 + bx, y1 - 78 - bh, x0 + bx + bw, y1 - 78], fill=(148, 165, 178)
        )
    # the Kuwait Towers: two masts with their spheres
    tx = x0 + 120
    draw.rectangle([tx, y0 + 96, tx + 9, y1 - 78], fill=SLATE)
    draw.ellipse([tx - 25, y0 + 118, tx + 34, y0 + 177], fill=SLATE)
    draw.ellipse([tx - 14, y0 + 66, tx + 23, y0 + 103], fill=SLATE)
    tx2 = x0 + 196
    draw.rectangle([tx2, y0 + 140, tx2 + 8, y1 - 78], fill=SLATE)
    draw.ellipse([tx2 - 19, y0 + 158, tx2 + 27, y0 + 204], fill=SLATE)
    # ground
    draw.rectangle([x0, y1 - 78, x1, y1], fill=GROUND)
    # the compound: a long low block with a gatehouse and windows
    cx0, cy0 = x0 + 238, y1 - 128
    draw.rectangle([cx0, cy0, x0 + 430, y1 - 78], fill=(74, 68, 60))
    draw.rectangle([cx0 + 74, cy0 - 26, cx0 + 128, cy0], fill=(74, 68, 60))
    for wx in range(cx0 + 14, x0 + 416, 34):
        draw.rectangle([wx, cy0 + 14, wx + 16, cy0 + 28], fill=(214, 196, 140))
    draw.rectangle([cx0 + 84, cy0 + 30, cx0 + 118, y1 - 78], fill=(30, 28, 25))
    # smoke rising off the compound roof
    for sx, sy, sr in ((cx0 + 30, cy0 - 34, 20), (cx0 + 58, cy0 - 52, 26),
                       (cx0 + 92, cy0 - 66, 31)):
        draw.ellipse([sx - sr, sy - sr // 2, sx + sr, sy + sr // 2],
                     fill=(168, 164, 158))
    # explosion where the projectile landed, at the compound's left edge
    burst(draw, cx0 + 6, cy0 + 6, 34, 13, (232, 120, 30))
    burst(draw, cx0 + 6, cy0 + 6, 20, 8, (246, 196, 64))
    # the drone, top right, and its dashed path down to the impact point
    dx, dy = x1 - 66, y0 + 52
    dashed(draw, dx - 8, dy + 26, cx0 + 10, cy0 + 2, RED)
    draw.ellipse([dx - 17, dy - 8, dx + 17, dy + 8], fill=(16, 16, 16))
    for ax, ay in ((-30, -20), (30, -20), (-30, 20), (30, 20)):
        draw.line([dx, dy, dx + ax, dy + ay], fill=(16, 16, 16), width=4)
        draw.ellipse([dx + ax - 8, dy + ay - 3, dx + ax + 8, dy + ay + 3],
                     outline=(16, 16, 16), width=3)
    draw.rectangle([x0, y0, x1, y1], outline=INK, width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # page frame: heavy outer line, hairline inside it
    draw.rectangle([16, 16, W - 16, H - 16], outline=INK, width=3)
    draw.rectangle([25, 25, W - 25, H - 25], outline=INK, width=1)

    # ---- masthead: black band, name in white, date block on the right ----
    draw.rectangle([40, 40, 984, 148], fill=(12, 12, 12))
    draw.rectangle([62, 62, 76, 112], fill=RED)
    draw.text((90, 58), "THE WORLD TODAY", font=font(SERIF_B, 46),
              fill=(250, 248, 242))
    draw.text((92, 126), "ALL THE DAY'S NEWS ON ONE PAGE",
              font=font(SANS, 13), fill=(178, 174, 166))
    f_date = font(SANS_B, 20)
    date_txt = "FRIDAY 27 NOVEMBER 2026"
    draw.text((960 - draw.textlength(date_txt, font=f_date), 64), date_txt,
              font=f_date, fill=(250, 248, 242))
    f_vol = font(SANS, 13)
    vol_txt = "WORLD EDITION · VOL. I · NO. 331"
    draw.text((960 - draw.textlength(vol_txt, font=f_vol), 94), vol_txt,
              font=f_vol, fill=(178, 174, 166))
    draw.rectangle([40, 148, 984, 156], fill=RED)

    # ---- lead story: split block, text left / scene right ----
    lx, lw = 40, 452
    y = 176
    draw.text((lx, y), "LEAD STORY — KUWAIT / IRAN", font=font(SANS_B, 16),
              fill=RED)
    y += 26
    y = block(draw, lx, y,
              "KUWAIT SUMMONS IRAN'S ENVOY AFTER DRONE ATTACK KILLS TWO",
              font(SANS_B, 34), lw, 41)
    y += 6
    draw.line([lx, y, lx + lw, y], fill=INK, width=2)
    y += 12
    y = block(draw, lx, y,
              "Kuwait summoned Iran's ambassador after a drone strike on a "
              "Kuwaiti military site killed two Italian technicians and "
              "injured four others.",
              font(SERIF_I, 18), lw, 25)
    y += 8
    y = block(draw, lx, y,
              "Several governments blamed Tehran; Iran denied any "
              "involvement and offered a joint investigation, while "
              "Washington said victory in the Iran war was near.",
              font(SERIF, 15), lw, 22)

    draw_scene(draw, 516, 176, 984, 496)
    draw.text((516, 506),
              "A drone strike on a Kuwaiti military site killed two "
              "Italian technicians.",
              font=font(SERIF_I, 13), fill=GREY)
    draw.line([40, 532, 984, 532], fill=INK, width=2)

    # ---- second story: full-width tinted strip, two text columns ----
    draw.rectangle([40, 544, 984, 712], fill=STRIP_BG)
    draw.line([40, 544, 984, 544], fill=INK, width=3)
    draw.line([40, 712, 984, 712], fill=INK, width=3)
    draw.text((56, 556), "UKRAINE WAR", font=font(SANS_B, 14), fill=RED)
    draw.text((56, 578), "ZELENSKYY WARNS OF NEW RUSSIAN MASS STRIKE",
              font=font(SANS_B, 24), fill=INK)
    second_left = (
        "Ukraine says Russia is preparing another mass strike in the "
        "coming days. Overnight ballistic missiles wounded seven people "
        "in Kyiv, and a barrage of 155 Russian drones killed one man in "
        "Zaporizhzhia."
    )
    second_right = (
        "President Trump said he had pressed President Putin to pull "
        "back, and Russia and Ukraine exchanged the remains of fallen "
        "soldiers — 250 returned to Ukraine, 22 to Russia."
    )
    block(draw, 56, 614, second_left, font(SERIF, 14), 440, 20)
    block(draw, 520, 614, second_right, font(SERIF, 14), 440, 20)

    # ---- four briefs in one horizontal row ----
    boxes = [
        ("EU DEADLOCK OVER UKRAINE LOAN",
         "EU leaders ended a Brussels summit without agreeing the bloc's "
         "long-term budget or a €45 billion loan for Ukraine. Twenty-four "
         "of the 27 backed the loan; talks resume on 17 December."),
        ("GTA VI SMASHES LAUNCH RECORD",
         "Grand Theft Auto VI took $3.8 billion in day-one sales, "
         "becoming the biggest entertainment launch in history."),
        ("OPENAI SUES APPLE OVER SECRETS",
         "OpenAI has accused Apple of stealing its trade secrets and "
         "blocking its access to hardware suppliers, the Financial Times "
         "reported."),
        ("NIGER GUARDS KILLED IN ATTACK",
         "At least 13 members of Niger's National Guard were killed and "
         "20 wounded in an armed attack on their compound in Sanam, near "
         "the Mali border."),
    ]
    by = 728
    col_w = 218
    for i, (head, body) in enumerate(boxes):
        bx = 40 + i * 236
        if i:
            draw.line([bx - 9, by, bx - 9, 892], fill=GREY, width=1)
        draw.rectangle([bx, by, bx + col_w, by + 4], fill=RED)
        yy = block(draw, bx, by + 14, head, font(SANS_B, 16), col_w, 20)
        block(draw, bx, yy + 5, body, font(SERIF, 12), col_w, 17)

    # ---- footer: black band with the ALSO TODAY lines ----
    draw.rectangle([40, 900, 984, 984], fill=(12, 12, 12))
    draw.text((56, 916), "ALSO", font=font(SANS_B, 15), fill=(250, 248, 242))
    draw.text((56, 938), "TODAY", font=font(SANS_B, 15), fill=RED)
    also = (
        "Putin unveils a new nuclear submarine · Kenya cult leader found "
        "guilty over 123 followers' deaths · Colombia supermarket siege "
        "ends with all hostages freed · Spain votes Sunday in a snap "
        "election · Argentina bars its central bank from funding the "
        "government · Congo Ebola cases pass 12,000."
    )
    block(draw, 140, 914, also, font(SERIF, 13), 828, 18,
          fill=(238, 235, 228))

    img.save(OUT, format="PNG")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
