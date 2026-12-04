#!/usr/bin/env python3
"""Build tool for the make.fun news-image entry.

Renders a 1024x1024 newspaper front page summarising 4 December 2026
world news, and writes it as base64 text to assets/entry.png.b64
(plus a local preview PNG at assets/entry.png, which is git-ignored).

This is a build tool only. The graded entrypoint is main.py, which
decodes the .b64 file with the standard library only.
"""
import base64
import io
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

REPO = Path(__file__).resolve().parent.parent
W, H = 1024, 1024
PAPER = (247, 241, 222)
INK = (17, 17, 17)
MUTED = (70, 66, 58)
RED = (176, 30, 30)
NAVY = (26, 58, 107)
RULE = (17, 17, 17)
LIGHT_RULE = (150, 142, 125)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap returning a list of lines that fit max_width."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_width, fill=INK, spacing=4):
    lines = wrap(draw, text, fnt, max_width)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def kicker(draw, x, y, text, color=RED):
    f = font(SANS_BOLD, 15)
    draw.text((x, y), text, font=f, fill=color)
    return y + 22


def headline(draw, x, y, text, size, max_width, spacing=2):
    f = font(SERIF, size)
    lines = wrap(draw, text, f, max_width)
    for line in lines:
        draw.text((x, y), line, font=f, fill=INK)
        y += size + spacing
    return y


def body(draw, x, y, text, size, max_width):
    f = font(SANS, size)
    return draw_wrapped(draw, x, y, text, f, max_width, fill=MUTED, spacing=5)


def story(draw, x, y, w, kick, head, head_size, text, body_size=17):
    y = kicker(draw, x, y, kick)
    y = headline(draw, x, y, head, head_size, w)
    y += 6
    y = body(draw, x, y, text, body_size, w)
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36  # margin
    inner = W - 2 * mx

    # ---- Masthead ----
    mast = font(SERIF, 76)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, 22), title, font=mast, fill=INK)
    d.line([(mx, 118), (W - mx, 118)], fill=RULE, width=4)
    d.line([(mx, 124), (W - mx, 124)], fill=RULE, width=1)
    date_f = font(SANS_BOLD, 19)
    date_t = "Friday 4 December 2026"
    dw = d.textlength(date_t, font=date_f)
    d.text(((W - dw) / 2, 134), date_t, font=date_f, fill=INK)
    tag_f = font(SANS, 15)
    tag = "Five stories  \u2022  One day  \u2022  The world in a single page"
    tgw = d.textlength(tag, font=tag_f)
    d.text(((W - tgw) / 2, 162), tag, font=tag_f, fill=MUTED)
    d.line([(mx, 190), (W - mx, 190)], fill=RULE, width=2)

    # ---- Lead story: Kyiv ----
    y = 206
    y = kicker(d, mx, y, "LEAD STORY  \u2022  KYIV")
    y = headline(d, mx, y, "Kyiv mourns as Russian strikes kill at least 13", 48, inner)
    y += 4
    sub = font(SERIF, 26)
    y = draw_wrapped(d, mx, y,
                     "Third straight day of daytime attacks \u2014 four dead "
                     "at Obolon mall; Zelenskyy seeks interceptors",
                     sub, inner, fill=NAVY, spacing=2)
    y += 8
    y = body(d, mx, y,
             "Russia struck Kyiv on its day of mourning, killing at least 13 "
             "people in the third straight day of daytime attacks, including "
             "four at the Obolon shopping mall. President Volodymyr Zelenskyy "
             "appealed for more interceptor missiles.",
             18, inner)
    d.line([(mx, 478), (W - mx, 478)], fill=RULE, width=2)

    # ---- Four more stories ----
    col_w = (inner - 24) // 2
    left, right = mx, mx + col_w + 24

    # Row A (y 494)
    story(d, left, 494, col_w, "UNITED STATES",
          "Huang admits Nvidia chips were smuggled into China", 30,
          "Nvidia chief Jensen Huang told a hearing that the company\u2019s "
          "chips have been smuggled into China, acknowledging the "
          "black-market trade in its AI hardware.")
    story(d, right, 494, col_w, "CLIMATE",
          "Strongest El Ni\u00f1o on record set to shape winter", 30,
          "The strongest El Ni\u00f1o ever recorded is set to shape winter "
          "weather around the world, with disruption expected far beyond "
          "the Pacific.")
    d.line([(mx, 686), (W - mx, 686)], fill=LIGHT_RULE, width=1)

    # Row B (y 702)
    story(d, left, 702, col_w, "SOUTH KOREA",
          "Ex-first lady Kim Keon Hee jailed for five years", 30,
          "South Korea\u2019s former first lady Kim Keon Hee has been "
          "sentenced to five years in prison.")
    story(d, right, 702, col_w, "MARKETS",
          "Bitcoin\u2019s biggest one-day sell-off in four years", 30,
          "Bitcoin suffered its biggest single-day sell-off in four years, "
          "with heavy selling sweeping the crypto market.")
    d.line([(mx, 856), (W - mx, 856)], fill=RULE, width=2)

    # ---- Closing line ----
    close_f = font(SERIF_REG, 22)
    close = "Five stories from Friday 4 December 2026 \u2014 Kyiv, Washington, Seoul and the markets."
    cw = d.textlength(close, font=close_f)
    d.text(((W - cw) / 2, 900), close, font=close_f, fill=INK)

    # ---- Footer ----
    foot_f = font(SANS, 12)
    foot = "All facts verified against 4 December 2026 reports  \u2022  make.fun bounty news-image-20261204"
    fw = d.textlength(foot, font=foot_f)
    d.text(((W - fw) / 2, 998), foot, font=foot_f, fill=MUTED)

    buf = io.BytesIO()
    img.save(buf, format="PNG", optimize=True)
    png = buf.getvalue()
    print(f"PNG bytes: {len(png)} (cap 1048576)")
    assert len(png) <= 1048576, "PNG over 1 MiB cap"
    assert img.size == (1024, 1024)

    (REPO / "assets").mkdir(parents=True, exist_ok=True)
    (REPO / "assets" / "entry.png").write_bytes(png)
    b64 = base64.b64encode(png).decode("ascii")
    (REPO / "assets" / "entry.png.b64").write_text(b64 + "\n")
    print(f"Wrote assets/entry.png.b64 ({len(b64)} chars)")


if __name__ == "__main__":
    main()
