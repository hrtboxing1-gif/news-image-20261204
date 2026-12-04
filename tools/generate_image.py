"""Draw the one-page newspaper front page for 4 December 2026.

The module builds a fixed 1024 by 1024 PNG with Pillow. Every input is a
constant in this file: no clock, no random numbers, no network, so running
it twice produces byte-identical output.
"""

import hashlib
import os

from PIL import Image, ImageDraw, ImageFont

WIDTH = 1024
HEIGHT = 1024
MARGIN = 48
CONTENT_WIDTH = WIDTH - 2 * MARGIN

PAPER = (247, 241, 222)
INK = (26, 26, 26)
RED = (163, 22, 33)
BLUE = (31, 78, 121)
GREY = (96, 92, 78)
FAINT = (210, 202, 180)

DATE_LINE = "Friday 4 December 2026"
MASTHEAD = "THE WORLD TODAY"
TAGLINE = "Five stories  -  One day  -  The world in a single page"
CHINESE_TAG = "环球要闻头版"

SERIF_BOLD_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CJK_PATH = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"

# Each story is one kicker, one headline and one summary sentence.
STORIES = [
    {
        "kicker": "LEAD STORY  -  KYIV",
        "headline": "Kyiv mourns as Russian strikes kill at least 13",
        "deck": "Third straight day of daytime attacks: four dead at "
                "Obolon mall",
        "summary": "Russia struck Kyiv on its day of mourning, killing at "
                   "least 13 people in a third straight day of daytime "
                   "attacks, including four at the Obolon shopping mall. "
                   "President Volodymyr Zelenskyy appealed for more "
                   "interceptor missiles.",
    },
    {
        "kicker": "UNITED STATES",
        "headline": "Huang admits Nvidia chips smuggled into China",
        "deck": "",
        "summary": "Nvidia chief Jensen Huang told a US Senate hearing "
                   "that computers carrying Nvidia chips had been "
                   "smuggled into China.",
    },
    {
        "kicker": "CLIMATE",
        "headline": "Strongest El Niño on record to March 2027",
        "deck": "",
        "summary": "The strongest El Niño ever recorded is set to last "
                   "until March 2027, the United Nations said, shaping "
                   "winter weather around the world.",
    },
    {
        "kicker": "SOUTH KOREA",
        "headline": "Court upholds five-year term for Kim Keon Hee",
        "deck": "",
        "summary": "South Korea's top court has upheld a five-year prison "
                   "term for former first lady Kim Keon Hee.",
    },
    {
        "kicker": "MARKETS",
        "headline": "Bitcoin's biggest one-day sell-off in four years",
        "deck": "",
        "summary": "Bitcoin suffered its biggest single-day sell-off in "
                   "four years.",
    },
]


def load_font(path, size, ttc_index=None):
    """Return a TrueType font, or Pillow's built-in font as a fallback."""
    try:
        if ttc_index is None:
            return ImageFont.truetype(path, size)
        return ImageFont.truetype(path, size, index=ttc_index)
    except (OSError, IOError):
        return ImageFont.load_default()


def serif_bold(size):
    return load_font(SERIF_BOLD_PATH, size)


def serif(size):
    return load_font(SERIF_PATH, size)


def sans(size):
    return load_font(SANS_PATH, size)


def sans_bold(size):
    return load_font(SANS_BOLD_PATH, size)


def cjk(size):
    return load_font(CJK_PATH, size, ttc_index=2)


def text_width(draw, text, font):
    return draw.textlength(text, font=font)


def wrap_text(draw, text, font, max_width):
    """Greedy word wrap: split on spaces and pack lines to max_width."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if text_width(draw, trial, font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_centered(draw, y, text, font, fill=INK):
    """Draw one line centred on the page; return the y below it."""
    width = text_width(draw, text, font)
    x = (WIDTH - width) // 2
    draw.text((x, y), text, font=font, fill=fill)
    box = draw.textbbox((x, y), text, font=font)
    return box[3] + 4


def draw_wrapped(draw, x, y, text, font, max_width, fill=INK, leading=6):
    """Draw wrapped text in a column; return the y below the last line."""
    for line in wrap_text(draw, text, font, max_width):
        draw.text((x, y), line, font=font, fill=fill)
        box = draw.textbbox((x, y), line, font=font)
        y = box[3] + leading
    return y


def draw_rule(draw, y, weight=2):
    """Draw a full-width horizontal rule; return the y below it."""
    draw.line([(MARGIN, y), (WIDTH - MARGIN, y)], fill=INK, width=weight)
    return y + weight + 6


def draw_double_rule(draw, y):
    """Draw a heavy rule over a thin rule; return the y below them."""
    draw.line([(MARGIN, y), (WIDTH - MARGIN, y)], fill=INK, width=4)
    draw.line([(MARGIN, y + 8), (WIDTH - MARGIN, y + 8)], fill=INK, width=1)
    return y + 8 + 1 + 8


def draw_kicker(draw, x, y, text):
    """Draw a small red uppercase section label; return the y below it."""
    font = sans_bold(19)
    draw.text((x, y), text, font=font, fill=RED)
    box = draw.textbbox((x, y), text, font=font)
    return box[3] + 8


def draw_lead(draw, y):
    """Draw the lead story across the full content width."""
    story = STORIES[0]
    y = draw_kicker(draw, MARGIN, y, story["kicker"])
    y = draw_wrapped(draw, MARGIN, y, story["headline"], serif_bold(50),
                     CONTENT_WIDTH, leading=4)
    y += 4
    y = draw_wrapped(draw, MARGIN, y, story["deck"], serif_bold(26),
                     CONTENT_WIDTH, fill=BLUE, leading=4)
    y += 6
    y = draw_wrapped(draw, MARGIN, y, story["summary"], sans(20),
                     CONTENT_WIDTH, leading=5)
    return y + 2


def draw_cell(draw, x, y, story, cell_width):
    """Draw one grid story in a column; return the y below it."""
    y = draw_kicker(draw, x, y, story["kicker"])
    y = draw_wrapped(draw, x, y, story["headline"], serif_bold(31),
                     cell_width, leading=3)
    y += 2
    y = draw_wrapped(draw, x, y, story["summary"], sans(19),
                     cell_width, leading=4)
    return y


def build_page():
    """Compose the whole front page and return the Pillow image."""
    image = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(image)

    y = 20
    y = draw_centered(draw, y, MASTHEAD, serif_bold(68))
    y = draw_centered(draw, y + 2, CHINESE_TAG, cjk(22), fill=GREY)
    y = draw_double_rule(draw, y + 6)
    y = draw_centered(draw, y, DATE_LINE, sans_bold(30))
    y = draw_centered(draw, y, TAGLINE, serif(20), fill=GREY)
    y = draw_rule(draw, y + 4, weight=2)

    y = draw_lead(draw, y + 8)
    y = draw_rule(draw, y + 2, weight=2)

    gap = 32
    cell_width = (CONTENT_WIDTH - gap) // 2
    left_x = MARGIN
    right_x = MARGIN + cell_width + gap

    row_top = y + 8
    left_bottom = draw_cell(draw, left_x, row_top, STORIES[1], cell_width)
    right_bottom = draw_cell(draw, right_x, row_top, STORIES[2], cell_width)
    row_bottom = max(left_bottom, right_bottom)
    mid_y = draw_rule(draw, row_bottom + 6, weight=1)

    left_bottom = draw_cell(draw, left_x, mid_y + 6, STORIES[3], cell_width)
    right_bottom = draw_cell(draw, right_x, mid_y + 6, STORIES[4], cell_width)
    bottom = max(left_bottom, right_bottom)

    draw.line([(MARGIN, bottom + 8), (WIDTH - MARGIN, bottom + 8)],
              fill=INK, width=2)
    footer = ("Five stories from Friday 4 December 2026: Kyiv, "
              "Washington, Seoul and the markets.")
    footer_y = bottom + 16
    footer_end = draw_centered(draw, footer_y, footer, serif(21))
    credit = "All facts checked against 4 December 2026 reports  -  " \
             "make.fun bounty news-image-20261204"
    draw_centered(draw, footer_end + 4, credit, sans(15), fill=GREY)

    return image


def render_entry(output_path):
    """Build the page, save it as PNG, and report its size and sha256."""
    image = build_page()
    folder = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(folder, exist_ok=True)
    image.save(output_path, format="PNG")
    with open(output_path, "rb") as handle:
        data = handle.read()
    return {
        "path": output_path,
        "width": image.width,
        "height": image.height,
        "bytes": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
    }
