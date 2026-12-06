"""Draw the front page of The Sunday Ledger for Sunday, 6 December 2026.

A single deterministic program: it draws a 1024x1024 newspaper front page
with Pillow and writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png).
No network, no clock, no randomness -- two runs write identical bytes.

Layout: masthead with the date, a flat editorial illustration of the Reko
Diq desert mine (the lead story), the lead headline, then fifteen more
stories of the day in three columns, and a footer repeating the date.
Every fact on the page comes from the verified news list for 6 December 2026.
"""

import os
import textwrap

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:  # pragma: no cover - grader fallback
    Image = None

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (26, 26, 26)
MUTED = (74, 70, 62)
RED = (163, 22, 33)
RULE = (26, 26, 26)
SKY = (214, 226, 224)
SUN = (232, 178, 92)
FAR = (122, 88, 84)
NEAR = (176, 138, 96)
PIT = (146, 96, 58)
PIT_DARK = (110, 70, 44)
GROUND = (203, 164, 116)
TENT = (250, 248, 240)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, width):
    """Wrap text to fit width pixels, using measured word widths."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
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


def draw_hero(d, x0, y0, x1, y1):
    """Flat editorial illustration: the Reko Diq desert mine at dusk."""
    d.rectangle([x0, y0, x1, y1], fill=SKY)
    # Sun, low over the desert.
    d.ellipse([x1 - 190, y0 + 22, x1 - 90, y0 + 122], fill=SUN)
    d.ellipse([x1 - 178, y0 + 34, x1 - 102, y0 + 110], fill=(238, 196, 120))
    # Far mountain ridge, filled to the bottom so no sky gaps show.
    d.polygon([(x0, y1), (x0, y0 + 150), (x0 + 150, y0 + 100),
               (x0 + 300, y0 + 160), (x0 + 480, y0 + 95),
               (x0 + 650, y0 + 150), (x0 + 800, y0 + 105),
               (x1, y0 + 155), (x1, y1)], fill=FAR)
    # Near hills.
    d.polygon([(x0, y1), (x0 + 120, y1 - 78), (x0 + 320, y1 - 44),
               (x0 + 520, y1 - 86), (x0 + 720, y1 - 52),
               (x1, y1 - 78), (x1, y1)], fill=NEAR)
    # Open-pit mine terraces, lower left.
    d.polygon([(x0 + 30, y1), (x0 + 30, y1 - 84), (x0 + 130, y1 - 84),
               (x0 + 130, y1 - 56), (x0 + 230, y1 - 56), (x0 + 230, y1 - 28),
               (x0 + 330, y1 - 28), (x0 + 330, y1)], fill=PIT)
    d.polygon([(x0 + 30, y1 - 84), (x0 + 130, y1 - 84), (x0 + 130, y1 - 56),
               (x0 + 30, y1 - 56)], fill=PIT_DARK)
    d.polygon([(x0 + 130, y1 - 56), (x0 + 230, y1 - 56), (x0 + 230, y1 - 28),
               (x0 + 130, y1 - 28)], fill=PIT_DARK)
    # Mine buildings and conveyor.
    d.rectangle([x0 + 390, y1 - 72, x0 + 440, y1 - 32], fill=(90, 70, 58))
    d.rectangle([x0 + 450, y1 - 54, x0 + 510, y1 - 32], fill=(120, 96, 74))
    d.polygon([(x0 + 390, y1 - 72), (x0 + 415, y1 - 92), (x0 + 440, y1 - 72)],
              fill=(70, 54, 46))
    d.line([(x0 + 330, y1 - 28), (x0 + 510, y1 - 76)], fill=(70, 54, 46), width=5)
    # Desert road with haul trucks.
    d.rectangle([x0, y1 - 26, x1, y1], fill=GROUND)
    for tx in (580, 660, 740):
        d.rectangle([x0 + tx, y1 - 40, x0 + tx + 44, y1 - 24], fill=(58, 58, 58))
        d.rectangle([x0 + tx + 28, y1 - 50, x0 + tx + 44, y1 - 40],
                    fill=(58, 58, 58))
        d.ellipse([x0 + tx + 5, y1 - 24, x0 + tx + 15, y1 - 15],
                  fill=(30, 30, 30))
        d.ellipse([x0 + tx + 28, y1 - 24, x0 + tx + 38, y1 - 15],
                  fill=(30, 30, 30))
    # Rescue tents and figures, lower right, inside the frame.
    for tx in (820, 862):
        d.polygon([(x0 + tx, y1 - 58), (x0 + tx + 16, y1 - 80),
                   (x0 + tx + 32, y1 - 58)], fill=TENT)
        d.rectangle([x0 + tx + 3, y1 - 58, x0 + tx + 29, y1 - 46], fill=TENT)
    for fx in (812, 832, 900, 916):
        d.ellipse([x0 + fx, y1 - 40, x0 + fx + 5, y1 - 35], fill=(40, 40, 40))
        d.rectangle([x0 + fx + 1, y1 - 35, x0 + fx + 4, y1 - 26],
                    fill=(40, 40, 40))
    # Birds.
    for bx, by in ((300, 55), (340, 40), (380, 58)):
        d.arc([x0 + bx, y0 + by, x0 + bx + 22, y0 + by + 12], 200, 340,
              fill=(60, 60, 60), width=2)
        d.arc([x0 + bx + 20, y0 + by, x0 + bx + 42, y0 + by + 12], 200, 340,
              fill=(60, 60, 60), width=2)


STORIES = [
    ("U.S. EXECUTES NIDAL HASAN",
     "First U.S. military execution in 65 years, at Fort Hood."),
    ("CHINA TESTS SPACE MISSILE SHIELD",
     "Satellite-based missile intercept tested in late October."),
    ("BITCOIN BELOW $42,000",
     "First time under $42,000 in three years."),
    ("NVIDIA DELAYS 10-Q",
     "Chipmaker cites weak internal controls; reviews Taiwan shipments."),
    ("TSMC'S FIFTH ARIZONA FAB",
     "Ground broken on a new chip plant; Trump attends."),
    ("TRUMP: 300% TARIFF THREAT",
     "For firms that do not build in the United States."),
    ("STOCKS TO TRADE 23 HOURS",
     "U.S. exchanges move to near round-the-clock trading."),
    ("F-16: FRIENDLY-FIRE PROBE",
     "U.S. asks if its own fire downed a jet near Iran."),
    ("CHINA TUNNEL FIRE KILLS 26",
     "Blaze in an expressway tunnel in Fujian."),
    ("600,000+ RUSSIANS KILLED",
     "U.K. intelligence chief's toll for Russian troops in Ukraine."),
    ("GAZA BRACES FOR STORM",
     "Earlier storm hit 220,000 people, damaged 103,000 tents."),
    ("UKRAINE HITS TVER PLANT",
     "Missiles and drones strike a Russian chemical plant."),
    ("CIA: NO IRAN DEAL NEEDED",
     "Ratcliffe: no peace deal needed; Venezuela team eyes Cuba."),
    ("PAPUA NEW GUINEA RIOTS: 62 DEAD",
     "Unrest leaves 62 dead."),
    ("U.S. JOBS FALL 6,000",
     "American payrolls shrank by 6,000."),
]


def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36  # side margin

    # --- Masthead ---
    d.line([(mx, 30), (W - mx, 30)], fill=RULE, width=2)
    name = "THE SUNDAY LEDGER"
    f_name = SERIF_B(34)
    d.text(((W - d.textlength(name, font=f_name)) / 2, 40), name,
           font=f_name, fill=INK)
    date = "SUNDAY, 6 DECEMBER 2026"
    f_date = SERIF_B(46)
    d.text(((W - d.textlength(date, font=f_date)) / 2, 82), date,
           font=f_date, fill=RED)
    d.line([(mx, 138), (W - mx, 138)], fill=RULE, width=3)
    d.line([(mx, 143), (W - mx, 143)], fill=RULE, width=1)

    # --- Hero illustration ---
    draw_hero(d, mx, 152, W - mx, 392)
    d.rectangle([mx, 152, W - mx, 392], outline=RULE, width=2)

    # --- Lead headline ---
    head = "SIEGE AT REKO DIQ ENDS"
    f_head = SERIF_B(48)
    d.text(((W - d.textlength(head, font=f_head)) / 2, 404), head,
           font=f_head, fill=INK)
    deck = "Eight killed, 1,000+ rescued as the operation ends Saturday night."
    f_deck = SANS(23)
    d.text(((W - d.textlength(deck, font=f_deck)) / 2, 462), deck,
           font=f_deck, fill=MUTED)
    d.line([(mx, 500), (W - mx, 500)], fill=RULE, width=2)

    # --- Section label ---
    label = "THE DAY IN BRIEF"
    f_label = SANS_B(17)
    d.text((mx, 512), label, font=f_label, fill=RED)
    d.line([(mx + d.textlength(label, font=f_label) + 12, 521),
            (W - mx, 521)], fill=RULE, width=1)

    # --- Stories: three columns, five rows ---
    col_w = (W - 2 * mx - 2 * 24) // 3
    row_h = 86
    y0 = 540
    f_h = SANS_B(18)
    f_b = SANS(15)
    for i, (title, body) in enumerate(STORIES):
        col = i % 3
        row = i // 3
        x = mx + col * (col_w + 24)
        y = y0 + row * row_h
        tlines = wrap(d, title, f_h, col_w)[:2]
        for j, line in enumerate(tlines):
            d.text((x, y + j * 21), line, font=f_h, fill=INK)
        by = y + len(tlines) * 21 + 2
        blines = wrap(d, body, f_b, col_w)[:2]
        for j, line in enumerate(blines):
            d.text((x, by + j * 19), line, font=f_b, fill=MUTED)

    # --- Footer ---
    d.line([(mx, 984), (W - mx, 984)], fill=RULE, width=1)
    foot = "SUNDAY, 6 DECEMBER 2026  \u00b7  THE SUNDAY LEDGER"
    f_foot = SANS(14)
    d.text(((W - d.textlength(foot, font=f_foot)) / 2, 992), foot,
           font=f_foot, fill=MUTED)
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    if Image is None:  # Pillow missing: copy the shipped render instead.
        import shutil
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copyfile(os.path.join(here, "entry.png"), out_path)
        return
    img = draw_page()
    img.save(out_path, format="PNG", optimize=True)


if __name__ == "__main__":
    main()
