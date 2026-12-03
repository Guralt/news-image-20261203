#!/usr/bin/env python3
"""Draw a newspaper front page summing up Thursday 3 December 2026 world news.

Writes a 1024x1024 PNG to $MAKEFUN_OUTPUT_DIR/entry.png (default /output).
Standard library + Pillow only. No network, no randomness, no clock:
two runs produce byte-identical output.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (26, 26, 26)
RED = (176, 42, 42)
GREY = (112, 107, 97)
LIGHT = (203, 197, 186)
BLUE = (46, 96, 148)
ORANGE = (214, 110, 40)
GREEN = (46, 110, 70)

BASE = os.path.dirname(os.path.abspath(__file__))


def load_font(name, size):
    """Load a bundled DejaVu font; fall back to PIL's default font."""
    path = os.path.join(BASE, "fonts", name)
    try:
        return ImageFont.truetype(path, size)
    except (OSError, IOError):
        return ImageFont.load_default()


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return load_font(name, size)


def wrap(draw, text, fnt, max_width):
    """Wrap text into lines that fit max_width, splitting only on spaces."""
    lines = []
    current = ""
    for word in text.split(" "):
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_centered(draw, lines, fnt, cx, y, fill, leading=None):
    """Draw lines centred on cx, starting at y. Returns y after last line."""
    step = leading if leading is not None else int(fnt.size * 1.18)
    for line in lines:
        lw = draw.textlength(line, font=fnt)
        draw.text((cx - lw / 2, y), line, font=fnt, fill=fill)
        y += step
    return y


def draw_left(draw, lines, fnt, x, y, fill, leading=None):
    """Draw lines left-aligned at x, starting at y. Returns y after last."""
    step = leading if leading is not None else int(fnt.size * 1.18)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


def hline(draw, y, x0, x1, fill, width=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- pictograms
# Each takes (draw, x, y, w, h) and draws inside that box.

def pic_skyline(draw, x, y, w, h):
    """Kyiv skyline with smoke columns rising from two buildings."""
    base = y + h - 4
    heights = [0.42, 0.62, 0.35, 0.78, 0.50, 0.66, 0.38, 0.58, 0.44, 0.70, 0.52]
    n = len(heights)
    bw = w / n
    tops = {}
    for i, frac in enumerate(heights):
        bx = x + i * bw + 1
        bh = h * frac * 0.62
        tops[i] = base - bh
        draw.rectangle([bx, base - bh, bx + bw - 2, base], fill=INK)
        # a few lit windows
        if i % 3 == 0:
            draw.rectangle([bx + 3, base - bh + 6, bx + 7, base - bh + 10],
                           fill=PAPER)
    # smoke columns rising from the tops of buildings 3 and 8
    smoke = (168, 163, 153)
    for idx, radii in ((3, (7, 9, 10, 8)), (8, (6, 7, 6))):
        sx = x + idx * bw + bw / 2
        top = tops[idx]
        for k, r in enumerate(radii):
            cy = top - 6 - k * 10
            draw.ellipse([sx - r, cy - r, sx + r, cy + r], fill=smoke)
    # small flame on building 5
    fx = x + 5 * bw + bw / 2
    fy = tops[5]
    draw.polygon([(fx - 9, fy), (fx, fy - 15), (fx + 9, fy)], fill=ORANGE)
    draw.polygon([(fx - 5, fy), (fx, fy - 8), (fx + 5, fy)], fill=RED)


def pic_capitol(draw, x, y, w, h):
    """US Capitol dome on columns."""
    cx = x + w / 2
    base = y + h - 4
    # dome
    draw.pieslice([cx - 26, y + 4, cx + 26, y + 56], 180, 360, fill=INK)
    draw.rectangle([cx - 3, y - 2, cx + 3, y + 8], fill=INK)
    # drum and columns
    draw.rectangle([cx - 30, y + 30, cx + 30, y + 38], fill=INK)
    for i in range(-2, 3):
        colx = cx + i * 12 - 3
        draw.rectangle([colx, y + 38, colx + 6, base - 10], fill=INK)
    draw.rectangle([cx - 34, base - 10, cx + 34, base - 4], fill=INK)


def pic_chip(draw, x, y, w, h):
    """A computer chip with pins."""
    cx, cy = x + w / 2, y + h / 2
    s = min(w, h) - 22
    x0, y0 = cx - s / 2, cy - s / 2
    x1, y1 = cx + s / 2, cy + s / 2
    # pins
    for i in range(4):
        px = x0 + 8 + i * (s - 16) / 3
        draw.line([(px, y0), (px, y0 - 9)], fill=INK, width=3)
        draw.line([(px, y1), (px, y1 + 9)], fill=INK, width=3)
        py = y0 + 8 + i * (s - 16) / 3
        draw.line([(x0, py), (x0 - 9, py)], fill=INK, width=3)
        draw.line([(x1, py), (x1 + 9, py)], fill=INK, width=3)
    draw.rectangle([x0, y0, x1, y1], fill=INK)
    draw.rectangle([x0 + 9, y0 + 9, x1 - 9, y1 - 9], fill=PAPER)
    draw.rectangle([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED)


def pic_flood(draw, x, y, w, h):
    """Mountains with a flood wave at their foot."""
    base = y + h - 14
    draw.polygon([(x + 2, base), (x + w * 0.30, y + 6), (x + w * 0.55, base)],
                 fill=INK)
    draw.polygon([(x + w * 0.42, base), (x + w * 0.68, y + 14),
                  (x + w * 0.98, base)], fill=GREY)
    # snow cap on the taller peak
    draw.polygon([(x + w * 0.30 - 9, y + 20), (x + w * 0.30, y + 6),
                  (x + w * 0.30 + 9, y + 20)], fill=PAPER)
    # waves
    for k in range(3):
        wy = base + 2 + k * 5
        pts = []
        for t in range(0, w + 1, 8):
            import math
            pts.append((x + t, wy + 2 * math.sin(t / 9.0)))
        draw.line(pts, fill=BLUE, width=3)


def pic_lock(draw, x, y, w, h):
    """A padlock: shackle arc over a body."""
    cx = x + w / 2
    top = y + 8
    draw.arc([cx - 16, top, cx + 16, top + 30], 180, 360, fill=INK, width=6)
    draw.rectangle([cx - 24, top + 24, cx + 24, y + h - 6], fill=INK)
    draw.ellipse([cx - 5, top + 34, cx + 5, top + 44], fill=PAPER)
    draw.rectangle([cx - 2, top + 40, cx + 2, top + 52], fill=PAPER)


def pic_phone(draw, x, y, w, h):
    """A phone with a live waveform."""
    cx, cy = x + w / 2, y + h / 2
    pw, ph = 34, h - 14
    draw.rounded_rectangle([cx - pw / 2, cy - ph / 2, cx + pw / 2, cy + ph / 2],
                           radius=6, outline=INK, width=3)
    draw.line([(cx - pw / 2 + 7, cy - ph / 2 + 8), (cx + pw / 2 - 7, cy - ph / 2 + 8)],
              fill=INK, width=2)
    # live-audio bars inside the phone screen
    bars = [8, 16, 6, 14, 10]
    bw = 3
    total = len(bars) * bw + (len(bars) - 1) * 3
    bx = cx - total / 2
    for i, bh in enumerate(bars):
        x0 = bx + i * (bw + 3)
        draw.rectangle([x0, cy - bh / 2, x0 + bw, cy + bh / 2], fill=RED)


def pic_coin(draw, x, y, w, h):
    """A coin with a falling chart line behind it."""
    cx, cy = x + w / 2, y + h / 2
    # falling line first, so the coin sits on top of it
    pts = [(x + 4, y + h - 26), (x + w * 0.35, y + h - 34),
           (x + w * 0.62, y + h - 18), (x + w - 6, y + h - 8)]
    draw.line(pts, fill=RED, width=4)
    draw.polygon([(x + w - 6, y + h - 8), (x + w - 16, y + h - 10),
                  (x + w - 8, y + h - 18)], fill=RED)
    r = min(w, h) / 2 - 8
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=INK)
    draw.ellipse([cx - r + 4, cy - r + 4, cx + r - 4, cy + r - 4],
                 outline=PAPER, width=2)
    bf = font(int(r * 0.95), bold=True)
    bw = draw.textlength("B", font=bf)
    bh = bf.size
    draw.text((cx - bw / 2, cy - bh / 2 - 2), "B", font=bf, fill=PAPER)


# ------------------------------------------------------------------- layout

def build_image():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36                      # side margin
    cx = W // 2
    right = W - mx

    # ---- masthead ----
    title_f = font(62, bold=True)
    d.text((cx - d.textlength("THE WORLD IN ONE DAY", font=title_f) / 2, 26),
           "THE WORLD IN ONE DAY", font=title_f, fill=INK)

    date_f = font(44, bold=True)
    d.text((cx - d.textlength("Thursday, 3 December 2026", font=date_f) / 2, 102),
           "Thursday, 3 December 2026", font=date_f, fill=RED)

    hline(d, 162, mx, right, RED, 4)
    hline(d, 170, mx, right, INK, 2)

    # ---- lead story ----
    lead_f = font(52, bold=True)
    y = 186
    y = draw_centered(d, ["Russian strikes kill 25", "across Ukraine"],
                      lead_f, cx, y, RED, leading=60)
    y += 6
    stand_f = font(23)
    y = draw_centered(
        d,
        wrap(d, "German embassy damaged in Kyiv; six killed at a Kharkiv "
                "bus station. Rubio warns the war risks spreading; Poland "
                "urges shooting down Russian missiles.",
             stand_f, right - mx),
        stand_f, cx, y, INK, leading=30)
    y += 10
    pic_skyline(d, mx, y, right - mx, 96)
    y += 96

    hline(d, y + 12, mx, right, INK, 2)
    grid_y = y + 26

    # ---- grid of six more stories ----
    stories = [
        ("Epstein files bill goes to Trump",
         "House passed it 419\u20134; Senate unanimously.",
         pic_capitol),
        ("Nvidia chief faces Senate hearing",
         "On advanced AI chips reaching China.",
         pic_chip),
        ("Nepal flood toll nearly doubles",
         "Death toll now 5,366; 3,915 missing declared dead.",
         pic_flood),
        ("Canada pulls export permits offline",
         "An AI-driven cyberattack blamed.",
         pic_lock),
        ("Google launches Gemini 4 Live",
         "Real-time AI, three times faster.",
         pic_phone),
        ("Bitcoin falls to two-year low",
         "NSA and Big Tech warn on encryption.",
         pic_coin),
    ]
    pw, ph = 304, 176
    gap = 20
    head_f = font(24, bold=True)
    cap_f = font(20)
    for i, (headline, caption, pic) in enumerate(stories):
        row, col = divmod(i, 3)
        px = mx + col * (pw + gap)
        py = grid_y + row * (ph + 14)
        d.rectangle([px, py, px + pw, py + ph], outline=LIGHT, width=2)
        pic(d, px + 10, py + 8, pw - 20, 58)
        hy = py + 72
        hy = draw_left(d, wrap(d, headline, head_f, pw - 20),
                       head_f, px + 10, hy, INK, leading=28)
        draw_left(d, wrap(d, caption, cap_f, pw - 20),
                  cap_f, px + 10, hy + 2, GREY, leading=24)

    footer_y = grid_y + 2 * ph + 14 + 18

    # ---- also today ----
    hline(d, footer_y, mx, right, INK, 2)
    label_f = font(20, bold=True)
    d.text((mx, footer_y + 10), "ALSO TODAY", font=label_f, fill=RED)
    item_f = font(20)
    items = [
        "Migrant boat sinks off Mauritania \u2014 more than 100 feared dead.",
        "Spotify Wrapped: Bad Bunny is 2026\u2019s most-streamed artist \u2014 a record fifth time.",
        "Gambia votes on Saturday \u2014 with marbles, not ballots.",
    ]
    iy = footer_y + 40
    for i, item in enumerate(items):
        ix = mx + i * (pw + gap)
        draw_left(d, wrap(d, item, item_f, pw - 8), item_f, ix, iy, INK,
                  leading=24)

    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    img = build_image()
    img.save(os.path.join(out_dir, "entry.png"), format="PNG")


if __name__ == "__main__":
    main()
