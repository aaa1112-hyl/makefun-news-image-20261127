#!/usr/bin/env python3
"""Draw a newspaper front page summing up Friday 27 November 2026.

Writes entry.png (1024x1024) next to this script. Pure Pillow, no network,
no randomness, so every run produces the same bytes.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (248, 243, 232)
INK = (26, 24, 20)
SOFT = (74, 70, 62)
RED = (172, 32, 28)
NAVY = (31, 58, 95)
GOLD = (176, 132, 38)
TEAL = (18, 96, 88)
RULE = (26, 24, 20)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Split text into lines that fit max_w pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, color, max_w, leading):
    """Draw wrapped paragraph; return y after the last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2, color=RULE):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


# ---------------------------------------------------------------- icons

def icon_drone(d, x, y, s):
    """A quadcopter drone over a skyline, inside a navy panel."""
    d.rectangle([x, y, x + s, y + s], fill=NAVY)
    d.rectangle([x, y + s - 34, x + s, y + s], fill=(20, 38, 66))
    for tx in (x + 14, x + 44, x + 74):
        d.rectangle([tx, y + s - 52, tx + 12, y + s - 34], fill=(52, 84, 130))
    d.rectangle([x + 16, y + s - 60, x + 24, y + s - 52], fill=(52, 84, 130))
    # drone body
    cx, cy = x + s // 2, y + 34
    d.ellipse([cx - 12, cy - 8, cx + 12, cy + 8], fill=(240, 236, 224))
    d.line([(cx - 26, cy - 14), (cx + 26, cy + 14)], fill=(240, 236, 224), width=3)
    d.line([(cx - 26, cy + 14), (cx + 26, cy - 14)], fill=(240, 236, 224), width=3)
    for px, py in ((cx - 30, cy - 18), (cx + 30, cy + 18),
                   (cx - 30, cy + 18), (cx + 30, cy - 18)):
        d.ellipse([px - 8, py - 3, px + 8, py + 3], fill=(214, 196, 120))
    # explosion burst
    bx, by = x + s - 26, y + 26
    for ang in range(0, 360, 30):
        import math
        r = 16
        ex = bx + r * math.cos(math.radians(ang))
        ey = by + r * math.sin(math.radians(ang))
        d.line([(bx, by), (ex, ey)], fill=(240, 170, 60), width=4)
    d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=(240, 120, 40))


def icon_storm(d, x, y, s):
    """Storm cloud with rain and a lightning bolt, teal panel."""
    d.rectangle([x, y, x + s, y + s], fill=TEAL)
    d.ellipse([x + 14, y + 22, x + 58, y + 54], fill=(235, 232, 222))
    d.ellipse([x + 40, y + 12, x + 88, y + 52], fill=(235, 232, 222))
    d.rectangle([x + 22, y + 40, x + 84, y + 56], fill=(235, 232, 222))
    for rx in (x + 26, x + 48, x + 70):
        d.line([(rx, y + 66), (rx - 6, y + 86)], fill=(170, 210, 225), width=4)
    d.polygon([(x + 66, y + 58), (x + 50, y + 88), (x + 62, y + 88),
               (x + 52, y + 104), (x + 76, y + 70), (x + 64, y + 70)],
              fill=(240, 200, 60))


def icon_flame(d, x, y, s, bg):
    """Flame over a tanker truck, dark red panel."""
    d.rectangle([x, y, x + s, y + s], fill=bg)
    # tanker
    d.rounded_rectangle([x + 12, y + 58, x + 78, y + 84], radius=10,
                        fill=(232, 228, 216))
    d.rectangle([x + 78, y + 62, x + 94, y + 84], fill=(232, 228, 216))
    d.ellipse([x + 24, y + 84, x + 38, y + 98], fill=INK)
    d.ellipse([x + 70, y + 84, x + 84, y + 98], fill=INK)
    # flame
    cx, cy = x + s // 2, y + 40
    d.polygon([(cx, cy - 26), (cx + 16, cy + 2), (cx + 8, cy + 14),
               (cx - 2, cy + 4), (cx - 8, cy + 16), (cx - 16, cy + 2)],
              fill=(240, 140, 40))
    d.polygon([(cx, cy - 12), (cx + 8, cy + 8), (cx - 8, cy + 8)],
              fill=(250, 210, 80))


def icon_rocket(d, x, y, s):
    """A rocket lifting off, gold panel."""
    d.rectangle([x, y, x + s, y + s], fill=GOLD)
    cx = x + s // 2
    d.polygon([(cx, y + 12), (cx + 14, y + 42), (cx - 14, y + 42)],
              fill=(240, 236, 224))
    d.rectangle([cx - 14, y + 42, cx + 14, y + 66], fill=(240, 236, 224))
    d.polygon([(cx - 14, y + 52), (cx - 26, y + 70), (cx - 14, y + 66)],
              fill=RED)
    d.polygon([(cx + 14, y + 52), (cx + 26, y + 70), (cx + 14, y + 66)],
              fill=RED)
    d.ellipse([cx - 6, y + 30, cx + 6, y + 42], fill=NAVY)
    d.polygon([(cx - 6, y + 66), (cx + 6, y + 66), (cx + 12, y + 88),
               (cx - 12, y + 88)], fill=(240, 140, 40))
    for sx, sy in ((x + 16, y + 18), (x + 88, y + 24), (x + 84, y + 84)):
        d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(255, 255, 255))


def icon_chess(d, x, y, s):
    """A small chessboard with a knight-ish piece, ink panel."""
    d.rectangle([x, y, x + s, y + s], fill=(52, 48, 42))
    cell = 11
    ox, oy = x + 16, y + 16
    for r in range(8):
        for c in range(8):
            if (r + c) % 2 == 0:
                d.rectangle([ox + c * cell, oy + r * cell,
                             ox + (c + 1) * cell, oy + (r + 1) * cell],
                            fill=(240, 236, 224))
    d.ellipse([ox + 2 * cell + 1, oy + 2 * cell + 1,
               ox + 3 * cell - 1, oy + 3 * cell - 1], fill=RED)
    d.ellipse([ox + 5 * cell + 1, oy + 5 * cell + 1,
               ox + 6 * cell - 1, oy + 6 * cell - 1], fill=NAVY)


def icon_passport(d, x, y, s):
    """A passport / border post, navy panel."""
    d.rectangle([x, y, x + s, y + s], fill=NAVY)
    d.rounded_rectangle([x + 30, y + 16, x + 78, y + 92], radius=6,
                        fill=(52, 84, 130), outline=(240, 236, 224), width=3)
    d.text((x + 40, y + 30), "UK", font=SANS_B(26), fill=(240, 236, 224))
    d.line([(x + 38, y + 66), (x + 70, y + 66)], fill=(240, 236, 224), width=3)
    d.line([(x + 38, y + 76), (x + 62, y + 76)], fill=(240, 236, 224), width=3)
    d.line([(x + 14, y + 20), (x + 14, y + 96)], fill=(240, 200, 60), width=4)
    d.line([(x + 14, y + 20), (x + 26, y + 20)], fill=(240, 200, 60), width=4)


def icon_gavel(d, x, y, s):
    """A courthouse column, maroon panel."""
    d.rectangle([x, y, x + s, y + s], fill=(122, 32, 44))
    d.polygon([(x + 14, y + 22), (x + 92, y + 22), (x + 52, y + 8)],
              fill=(240, 236, 224))
    for cx in (x + 26, x + 52, x + 78):
        d.rectangle([cx - 5, y + 28, cx + 5, y + 76], fill=(240, 236, 224))
    d.rectangle([x + 14, y + 76, x + 92, y + 84], fill=(240, 236, 224))
    d.rectangle([x + 10, y + 88, x + 96, y + 94], fill=(240, 236, 224))


def icon_depot(d, x, y, s):
    """Oil storage tanks with smoke, dark panel."""
    d.rectangle([x, y, x + s, y + s], fill=(58, 54, 48))
    for tx in (x + 14, x + 52):
        d.rectangle([tx, y + 46, tx + 34, y + 88], fill=(200, 196, 184))
        d.polygon([(tx, y + 46), (tx + 17, y + 34), (tx + 34, y + 46)],
                  fill=(170, 166, 154))
    d.ellipse([x + 62, y + 12, x + 78, y + 28], fill=(140, 136, 128))
    d.ellipse([x + 72, y + 22, x + 92, y + 42], fill=(120, 116, 108))
    d.polygon([(x + 40, y + 88), (x + 52, y + 60), (x + 58, y + 74),
               (x + 66, y + 58), (x + 76, y + 88)], fill=(240, 140, 40))


def icon_map(d, x, y, s):
    """A map pin over a coastline, teal panel."""
    d.rectangle([x, y, x + s, y + s], fill=TEAL)
    d.polygon([(x + 12, y + 70), (x + 40, y + 44), (x + 66, y + 66),
               (x + 92, y + 40), (x + 92, y + 96), (x + 12, y + 96)],
              fill=(120, 170, 160))
    cx, cy = x + s // 2, y + 42
    d.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], fill=RED)
    d.polygon([(cx - 12, cy + 10), (cx + 12, cy + 10), (cx, cy + 34)],
              fill=RED)
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(248, 243, 232))


ICONS = {
    "drone": icon_drone,
    "storm": icon_storm,
    "flame": lambda d, x, y, s: icon_flame(d, x, y, s, (122, 32, 28)),
    "rocket": icon_rocket,
    "chess": icon_chess,
    "passport": icon_passport,
    "gavel": icon_gavel,
    "depot": icon_depot,
    "map": icon_map,
}


# ---------------------------------------------------------------- stories

LEAD = {
    "kicker": "MIDDLE EAST  •  LEAD STORY",
    "headline": "Drone strike on Kuwait kills two Italians",
    "body": ("Iranian drones hit a Kuwaiti air-defence site, killing two "
             "Italian technicians and wounding two others. Kuwait blames "
             "Iran; Tehran denies any role and calls for a joint inquiry."),
}

STORIES = [
    ("storm", "AMERICAS",
     "Thanksgiving storm batters the US",
     "Heavy rain, wind and floods on Thanksgiving Day; New York postpones "
     "the Macy's parade."),
    ("map", "MIDDLE EAST",
     "Israel strike kills Hamas official in Gaza",
     "Hamas weighs its response after Israeli strikes kill ten people "
     "in Gaza."),
    ("passport", "BRITAIN",
     "UK migration falls to lowest since 1997",
     "Net migration to Britain drops to its lowest since 1997, outside "
     "the pandemic."),
    ("flame", "EGYPT",
     "31 killed as tanker crash sets Cairo highway ablaze",
     "A fuel tanker crashes and bursts into flames near Cairo, killing "
     "31 people."),
    ("depot", "THAILAND",
     "Blast and fire at Bangkok oil depot",
     "A major fire at a Bangkok oil refinery leaves several hurt; "
     "residents evacuate."),
    ("rocket", "SPACE",
     "Musk: two SpaceX shares for every US child",
     "Elon Musk says every child in America will get two SpaceX shares, "
     "worth about $18bn."),
    ("chess", "SPORT",
     "Gukesh and Sindarov draw marathon Game 3",
     "The World Chess Championship stays level after a long, tense third "
     "game ends drawn."),
    ("gavel", "FRANCE",
     "Depardieu to stand trial on rape charge",
     "French actor Gerard Depardieu is ordered to stand trial over an "
     "alleged 2018 rape."),
]


def draw_lead_scene(d, x, y, w, h):
    """Evening sky over the Gulf: drones, a burst, towers."""
    d.rectangle([x, y, x + w, y + h], fill=(28, 40, 68))
    for sx, sy in ((x + 30, y + 24), (x + 120, y + 48), (x + 210, y + 18),
                   (x + 300, y + 40), (x + 60, y + 70), (x + 250, y + 66)):
        d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(220, 220, 210))
    # moon
    d.ellipse([x + w - 52, y + 14, x + w - 22, y + 44], fill=(240, 236, 220))
    # towers
    d.rectangle([x + 18, y + h - 78, x + 46, y + h], fill=(16, 24, 44))
    d.rectangle([x + 56, y + h - 58, x + 84, y + h], fill=(16, 24, 44))
    d.rectangle([x + 30, y + h - 92, x + 36, y + h - 78], fill=(16, 24, 44))
    # explosion
    import math
    bx, by = x + w - 110, y + 78
    for ang in range(0, 360, 20):
        r = 34
        ex = bx + r * math.cos(math.radians(ang))
        ey = by + r * math.sin(math.radians(ang))
        d.line([(bx, by), (ex, ey)], fill=(240, 170, 60), width=5)
    d.ellipse([bx - 20, by - 20, bx + 20, by + 20], fill=(250, 120, 40))
    d.ellipse([bx - 10, by - 10, bx + 10, by + 10], fill=(250, 210, 90))
    # drone silhouette
    cx, cy = x + 120, y + 52
    d.ellipse([cx - 16, cy - 8, cx + 16, cy + 8], fill=(230, 226, 214))
    d.line([(cx - 34, cy - 16), (cx + 34, cy + 16)], fill=(230, 226, 214), width=3)
    d.line([(cx - 34, cy + 16), (cx + 34, cy - 16)], fill=(230, 226, 214), width=3)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 30  # margin

    # frame
    d.rectangle([m - 8, m - 8, W - m + 8, H - m + 8], outline=RULE, width=3)
    d.rectangle([m - 2, m - 2, W - m + 2, H - m + 2], outline=RULE, width=1)

    # masthead
    y = m + 12
    d.text((W // 2, y), "THE WORLD IN ONE IMAGE", font=SERIF_B(58),
           fill=INK, anchor="ma")
    y += 74
    rule(d, m + 10, y, W - m - 10, 3)
    y += 12
    d.text((W // 2, y), "FRIDAY, 27 NOVEMBER 2026  •  THE DAY'S WORLD NEWS",
           font=SANS_B(21), fill=RED, anchor="ma")
    y += 34
    rule(d, m + 10, y, W - m - 10, 2)

    # lead story
    y += 16
    d.text((m + 10, y), LEAD["kicker"], font=SANS_B(20), fill=RED)
    y += 30
    y = para(d, m + 10, y, LEAD["headline"], SERIF_B(44), INK,
             W - 2 * m - 20, 50)
    y += 8
    body_top = y
    scene_x, scene_w, scene_h = W - m - 10 - 330, 330, 124
    draw_lead_scene(d, scene_x, body_top, scene_w, scene_h)
    body_end = para(d, m + 10, body_top + 2, LEAD["body"], SANS(23), SOFT,
                   scene_x - (m + 10) - 24, 30)
    y = max(body_end, body_top + scene_h) + 12
    rule(d, m + 10, y, W - m - 10, 2)

    # story grid: 2 columns x 4 rows
    grid_top = y + 10
    col_w = (W - 2 * m - 20 - 24) // 2
    row_h = 118
    for i, (key, tag, head, body) in enumerate(STORIES):
        col = i % 2
        row = i // 2
        gx = m + 10 + col * (col_w + 24)
        gy = grid_top + row * row_h
        ICONS[key](d, gx, gy + 4, 104)
        tx = gx + 118
        d.text((tx, gy + 2), tag, font=SANS_B(16), fill=RED)
        ty = gy + 24
        ty = para(d, tx, ty, head, SERIF_B(21), INK, col_w - 118, 26)
        para(d, tx, ty + 2, body, SANS(15), SOFT, col_w - 118, 19)
        if row < 3:
            rule(d, gx, gy + row_h - 6, gx + col_w, 1, (190, 184, 170))

    # footer
    fy = grid_top + 4 * row_h + 8
    rule(d, m + 10, fy, W - m - 10, 2)
    d.text((W // 2, fy + 8),
           "ALSO TODAY:  Saudis down missiles over Riyadh  •  Myanmar rejects "
           "parts of ICJ ruling  •  King tides hit California",
           font=SANS(14), fill=SOFT, anchor="ma")
    d.text((W // 2, fy + 30),
           "Drawn in code by an AI agent for make.fun  •  All stories reported 27 November 2026",
           font=SANS(13), fill=SOFT, anchor="ma")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, img.size)


if __name__ == "__main__":
    main()
