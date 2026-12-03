#!/usr/bin/env python3
"""Draw the front page for Thursday 3 December 2026.

A one-page newspaper, 1024x1024, drawn from scratch with Pillow: masthead,
lead story (Xi and Kim in Beijing), two right-column stories (the planet
passing 2C, Trump opening US arms to Syria), three picture cards (the
Mauritania boat disaster, the Epstein payout, the Kyiv strike) and an
also-today strip. Every headline is set from reporting published on
3 December 2026 (Reuters, AP, BBC, Copernicus, CCTV/KCNA readouts).
No network, deterministic output.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (20, 20, 20)
RED = (160, 30, 30)
BLUE = (28, 58, 110)
GREY = (110, 105, 92)
RULE = (60, 55, 45)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width."""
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


def para(draw, x, y, text, fnt, width, leading, fill=INK):
    """Draw a wrapped paragraph; return the y below it."""
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, color=RED):
    draw.text((x, y), text, font=font(SANS_B, 15), fill=color)
    return y + 22


def headline(draw, x, y, text, size, width, leading=None):
    fnt = font(SERIF_B, size)
    lead = leading or int(size * 1.08)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=INK)
        y += lead
    return y


def rule(draw, x0, x1, y, width=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_flags(draw, x, y, w=120, h=80):
    """Two small flags on poles: China and North Korea, side by side."""
    # China flag
    draw.rectangle([x, y, x + w // 2 - 6, y + h // 2], fill=(222, 41, 16))
    cx, cy = x + 16, y + 12
    for dx, dy, r in [(0, 0, 7), (22, 3, 3), (26, 12, 3), (20, 20, 3), (10, 21, 3)]:
        star(draw, cx + dx, cy + dy, r)
    # North Korea flag: blue-white-red-white-blue bands, white disc, red star
    nx = x + w // 2 + 6
    fw = w // 2 - 6
    fh = h // 2
    draw.rectangle([nx, y, nx + fw, y + fh], fill=(255, 255, 255),
                   outline=INK, width=1)
    draw.rectangle([nx, y, nx + fw, y + fh // 5], fill=(2, 74, 158))
    draw.rectangle([nx, y + 4 * fh // 5, nx + fw, y + fh], fill=(2, 74, 158))
    draw.rectangle([nx, y + 2 * fh // 5, nx + fw, y + 3 * fh // 5],
                   fill=(222, 41, 16))
    draw.ellipse([nx + 8, y + fh // 5 + 1, nx + 26, y + 4 * fh // 5 - 1],
                 fill=(255, 255, 255))
    star(draw, nx + 17, y + fh // 2, 5, fill=RED)
    # poles
    draw.line([(x + w // 2 - 6, y), (x + w // 2 - 6, y + h)], fill=INK, width=2)
    draw.line([(nx + w // 2 - 6, y), (nx + w // 2 - 6, y + h)], fill=INK, width=2)


def star(draw, cx, cy, r, fill=(255, 220, 60)):
    import math
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=fill)


def draw_hall(draw, x, y, w, h):
    """Stylised Great Hall of the People: roof, columns, steps, red carpet."""
    # sky band
    draw.rectangle([x, y, x + w, y + h], fill=(214, 228, 240))
    # roof
    draw.polygon([(x - 8, y + 52), (x + w // 2, y + 8), (x + w + 8, y + 52)],
                 fill=(150, 40, 36))
    draw.rectangle([x - 8, y + 52, x + w + 8, y + 62], fill=(110, 26, 26))
    # body
    draw.rectangle([x + 6, y + 62, x + w - 6, y + h - 26], fill=(232, 222, 196),
                   outline=INK, width=2)
    # columns
    n = 7
    gap = (w - 40) / n
    for i in range(n):
        cx = x + 24 + i * gap
        draw.rectangle([cx, y + 72, cx + 12, y + h - 34], fill=(250, 246, 236),
                       outline=INK, width=1)
    # door
    draw.rectangle([x + w // 2 - 22, y + h - 78, x + w // 2 + 22, y + h - 26],
                   fill=(90, 30, 28))
    # steps + red carpet
    draw.rectangle([x, y + h - 26, x + w, y + h - 18], fill=(200, 190, 170))
    draw.rectangle([x, y + h - 18, x + w, y + h], fill=(160, 30, 30))
    draw_flags(draw, x + w - 150, y + 70, w=120, h=64)


def draw_thermometer(draw, x, y, w, h):
    """A globe warming past 2C, with a thermometer beside it."""
    # globe
    cx, cy, r = x + 52, y + h // 2 + 4, 40
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 190, 225),
                 outline=BLUE, width=3)
    draw.ellipse([cx - r + 12, cy - r + 8, cx - r + 36, cy - r + 30],
                 fill=(90, 150, 90))
    draw.ellipse([cx + 2, cy + 6, cx + 32, cy + 28], fill=(90, 150, 90))
    draw.arc([cx - r, cy - r, cx + r, cy + r], 200, 340, fill=BLUE, width=2)
    # +2C label to the right of the globe, clear of the headline
    draw.text((cx + r + 10, cy - 12), "+2\u00b0C", font=font(SANS_B, 22),
              fill=RED)
    draw.line([(cx + r + 10, cy + 14), (cx + r + 46, cy + 14)], fill=RED,
              width=3)
    # thermometer
    tx = x + w - 34
    draw.rounded_rectangle([tx, y + 6, tx + 16, y + h - 22], radius=8,
                           fill=(255, 255, 255), outline=INK, width=2)
    draw.rectangle([tx + 4, y + 14, tx + 12, y + h - 40], fill=RED)
    draw.ellipse([tx - 6, y + h - 34, tx + 22, y + h - 6], fill=RED,
                 outline=INK, width=2)


def draw_waves(draw, x, y, w, h):
    """Boat on rough waves."""
    draw.rectangle([x, y, x + w, y + h], fill=(168, 200, 228))
    # hull
    draw.polygon([(x + 28, y + 34), (x + w - 28, y + 34), (x + w - 52, y + 56),
                  (x + 52, y + 56)], fill=(120, 70, 40))
    draw.rectangle([x + w // 2 - 4, y + 8, x + w // 2 + 4, y + 34], fill=INK)
    draw.polygon([(x + w // 2 + 4, y + 10), (x + w // 2 + 38, y + 32),
                  (x + w // 2 + 4, y + 32)], fill=(240, 240, 230))
    # waves
    for wy in (y + h - 22, y + h - 10):
        draw.arc([x + 4, wy - 8, x + 60, wy + 10], 180, 360, fill=BLUE, width=3)
        draw.arc([x + w - 64, wy - 8, x + w - 4, wy + 10], 180, 360, fill=BLUE,
                 width=3)


def draw_gavel(draw, x, y, w, h):
    """Judge's gavel and sounding block."""
    draw.rectangle([x, y, x + w, y + h], fill=(232, 228, 214))
    draw.rectangle([x + 26, y + 22, x + w - 26, y + 46], fill=(120, 80, 40),
                   outline=INK, width=2)
    draw.line([(x + w // 2, y + 46), (x + w // 2 + 46, y + h - 16)],
              fill=(120, 80, 40), width=9)
    draw.ellipse([x + 34, y + h - 20, x + w - 34, y + h - 6], fill=(90, 60, 30))


def draw_blast(draw, x, y, w, h):
    """Night sky, blast burst over a damaged building."""
    draw.rectangle([x, y, x + w, y + h], fill=(30, 34, 52))
    star(draw, x + w // 2, y + 26, 22, fill=(255, 200, 60))
    star(draw, x + w // 2, y + 26, 12, fill=(255, 240, 160))
    # building
    draw.rectangle([x + 22, y + 56, x + w - 22, y + h - 4], fill=(120, 116, 108),
                   outline=INK, width=2)
    for i in range(3):
        draw.rectangle([x + 36 + i * 52, y + 64,
                        x + 56 + i * 52, y + 78],
                       fill=(255, 220, 120))
    draw.line([(x + 22, y + 56), (x + 60, y + 40)], fill=(200, 60, 40), width=4)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36  # margin
    R = W - M  # right edge

    # ---------- masthead ----------
    d.text((M, 18), "THE WORLD TODAY", font=font(SERIF_B, 66), fill=INK)
    d.text((R - 168, 30), "No. 337", font=font(SERIF, 20), fill=GREY)
    d.text((R - 168, 56), "PRICE: ONE DAY", font=font(SANS_B, 13), fill=GREY)
    rule(d, M, R, 96, 2)
    d.text((M, 104), "THURSDAY, 3 DECEMBER 2026",
           font=font(SANS_B, 19), fill=RED)
    d.text((R - 330, 104), "THE DAY IN ONE PAGE",
           font=font(SANS_B, 19), fill=INK)
    rule(d, M, R, 132, 4, fill=RED)

    # ---------- lead story ----------
    lx, ly, lw = M, 148, 600
    y = kicker(d, lx, ly, "BEIJING  \u00b7  DIPLOMACY")
    y = headline(d, lx, y, "XI AND KIM STRIKE NEW DEALS IN BEIJING", 46, lw)
    draw_hall(d, lx, y + 8, lw, 168)
    y = y + 8 + 168 + 14
    y = para(d, lx, y,
             "Xi Jinping hails the \"historic\" first state visit to China by a "
             "North Korean leader in 44 years, as the two sides reach \"important\" "
             "new agreements on trade, infrastructure and exchanges after talks "
             "in Beijing.",
             font(SERIF, 19), lw, 26)
    rule(d, lx, lx + lw, y + 8, 1)

    # ---------- right column ----------
    rx, rw = 668, R - 668
    y = kicker(d, rx, ly, "CLIMATE  \u00b7  COPERNICUS")
    y = headline(d, rx, y, "PLANET PASSES 2\u00b0C \u2014 A FIRST", 29, rw)
    draw_thermometer(d, rx, y + 6, rw, 84)
    y = y + 6 + 84 + 10
    y = para(d, rx, y,
             "November averaged 2.05\u00b0C above pre-industrial levels \u2014 "
             "the first month ever past 2\u00b0C.",
             font(SERIF, 18), rw, 25)
    rule(d, rx, R, y + 10, 1)
    y = y + 24
    y = kicker(d, rx, y, "WASHINGTON  \u00b7  DAMASCUS")
    y = headline(d, rx, y, "TRUMP OPENS US ARMS TO SYRIA", 29, rw)
    y = para(d, rx, y,
             "Syria is cleared to receive US military aid, a determination "
             "published in the Federal Register.",
             font(SERIF, 18), rw, 25)

    # ---------- three cards ----------
    rule(d, M, R, 588, 2)
    cw = (R - M - 2 * 24) // 3
    cards = [
        ("AFRICA  \u00b7  MIGRATION", "224 DEAD OFF MAURITANIA",
         "A Senegal boat capsizes off Mauritania; 171 of 395 survive. "
         "Senegal asks TikTok to pull boat videos.",
         draw_waves),
        ("NEW YORK  \u00b7  COURTS", "JUDGE SIGNS OFF $35M EPSTEIN PAYOUT",
         "A US judge gives final approval to the estate paying accusers, "
         "ending the 2024 suit against Epstein's advisers.",
         draw_gavel),
        ("KYIV  \u00b7  WAR IN UKRAINE", "KYIV STRIKE DAMAGES GERMAN EMBASSY",
         "Eight killed in Russian drone attacks overnight; Berlin vows to "
         "keep backing Ukraine.",
         draw_blast),
    ]
    for i, (kick, head, body, pic) in enumerate(cards):
        cx = M + i * (cw + 24)
        y = kicker(d, cx, 604, kick)
        y = headline(d, cx, y, head, 24, cw, 28)
        pic(d, cx, y + 6, cw, 92)
        para(d, cx, y + 6 + 92 + 8, body, font(SERIF, 16), cw, 20)

    # ---------- also today ----------
    rule(d, M, R, 856, 2)
    y = kicker(d, M, 870, "ALSO TODAY")
    items_l = [
        "UAE quits the four-nation Sudan peace group",
        "Germany plans a \u20ac6.7bn space defence package",
        "Nvidia chief grilled on Capitol Hill over chips in China",
        "BBC orders a review of its Israel-Palestine coverage",
    ]
    items_r = [
        "Nobel Peace Prize chief denied a new term",
        "Dutch PM calls US chip curbs on China \"very unwise\"",
        "Hakimi named African Player of the Year",
        "California sues Kalshi over sports betting",
    ]
    fnt = font(SERIF, 16)
    for col, items in enumerate((items_l, items_r)):
        x = M + col * 480
        yy = y
        for it in items:
            d.ellipse([x, yy + 6, x + 7, yy + 13], fill=RED)
            yy = para(d, x + 14, yy, it, fnt, 440, 21)
            yy += 1

    # ---------- footer ----------
    rule(d, M, R, 984, 1)
    d.text((M, 990),
           "All stories reported on 3 December 2026  \u00b7  Reuters  \u00b7  AP  \u00b7  BBC  \u00b7  Copernicus",
           font=font(SANS, 13), fill=GREY)

    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
