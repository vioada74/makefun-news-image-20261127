"""Draw the front page for Friday 27 November 2026.

Pure Pillow drawing, no assets, no network, no clock, no randomness
beyond a fixed-seed generator, so every run paints the same pixels.

Layout (1024 x 1024): masthead with the date, a painted hero panel
for the Gulf blockade story, ten story cards in two columns, and a
market ticker along the foot.
"""

import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 28
CONTENT_W = W - 2 * MARGIN

INK = (13, 22, 38)
HERO_BAR = (9, 18, 32)
GOLD = (206, 164, 82)
GREEN = (96, 200, 120)
WHITE = (244, 246, 248)
MUTED = (170, 182, 200)
PAPER = (247, 242, 233)
PAPER_LINE = (216, 207, 188)
DARK_TEXT = (24, 36, 56)
GREY_TEXT = (96, 106, 122)
RED = (179, 64, 47)
BLUE = (47, 93, 138)
TEAL = (15, 118, 110)
OLIVE = (91, 124, 42)

FONT_DIRS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
]


def _font(kind, size):
    """Pick a font file by kind, falling back to Pillow's default."""
    want = {"bold": "Sans-Bold", "reg": "Sans.ttf",
            "serif": "Serif-Bold"}.get(kind, "Sans.ttf")
    for path in FONT_DIRS:
        if want in path:
            try:
                return ImageFont.truetype(path, size)
            except OSError:
                continue
    return ImageFont.load_default()


BOLD = lambda s: _font("bold", s)  # noqa: E731
REG = lambda s: _font("reg", s)  # noqa: E731
SERIF = lambda s: _font("serif", s)  # noqa: E731


def _wrap(text, font, width):
    """Greedy word wrap by pixel width."""
    lines, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if font.getlength(trial) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def _one_line(text, font, width):
    """Fit text to a single line, trimming words with an ellipsis."""
    if font.getlength(text) <= width:
        return text
    words = text.split()
    while words and font.getlength(" ".join(words) + "...") > width:
        words.pop()
    return " ".join(words) + "..."


def _segments(draw, x, y, parts, font):
    """Draw (text, fill) parts left to right; return the end x."""
    for text, fill in parts:
        draw.text((x, y), text, font=font, fill=fill)
        x += font.getlength(text)
    return x


def _lerp(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def _vgrad(draw, x0, y0, x1, y1, top, bottom):
    """Vertical gradient band, one horizontal line per row."""
    span = max(1, y1 - y0)
    for y in range(y0, y1):
        draw.line([(x0, y), (x1, y)], fill=_lerp(top, bottom, (y - y0) / span))


def _stars(draw, seed, x0, y0, x1, y1, count):
    """Fixed-seed star field; a tiny LCG keeps it deterministic."""
    state = seed
    for _ in range(count):
        state = (1103515245 * state + 12345) % (2 ** 31)
        x = x0 + state % (x1 - x0)
        state = (1103515245 * state + 12345) % (2 ** 31)
        y = y0 + state % (y1 - y0)
        state = (1103515245 * state + 12345) % (2 ** 31)
        r = 1 + state % 2
        shade = 150 + state % 90
        draw.ellipse([x - r, y - r, x + r, y + r], fill=(shade, shade, shade + 10))


HERO = {
    "kicker": "GULF OF OMAN  ·  U.S. NAVAL BLOCKADE",
    "headline": "U.S. STRIKES SHIP RUNNING IRAN BLOCKADE",
    "summary": [
        "CENTCOM says an aircraft hit the stern of the Palau-flagged Pacific Archer;",
        "its propulsion was disabled and the crew was unharmed, the 15th vessel",
        "stopped since the blockade began.",
    ],
}

# tag, tag colour, headline (<= 43 chars), summary (<= 63 chars)
STORIES = [
    ("KUWAIT", RED, "Drone strike kills 2 Italians; Iran blamed",
     "Two Rheinmetall technicians dead; Tehran denies any role."),
    ("JAZAN", RED, "Houthi strike hits Saudi refinery; 1 killed",
     "Fire at Aramco's Jazan plant; some operations halted."),
    ("BRUSSELS", BLUE, "EU summit ends with no deal on Ukraine loan",
     "24 states back the loan, but no deal; talks resume in Dec."),
    ("UKRAINE", BLUE, "Russia fires 155 drones overnight; 1 killed",
     "Strikes hit nine regions; Estonia scrambles NATO jets."),
    ("GAZA", RED, "Israeli strikes kill 10, incl. Hamas figure",
     "Third straight night of attacks despite the ceasefire."),
    ("CONGO", OLIVE, "Ebola passes 12,000 cases; 5,904 dead",
     "Second-largest outbreak on record; 8 provinces hit."),
    ("WELLINGTON", TEAL, "New Zealand vote ends in 65-65 deadlock",
     "Luxon's coalition one seat short; Opportunity holds balance."),
    ("JAKARTA", TEAL, "Stock-rigging suspect held; Rp16tn alleged",
     "Shares were allegedly pushed Rp29,000 to Rp90,000."),
    ("KARACHI", TEAL, "Building collapse toll reaches 8; 10 missing",
     "Rescuers dig on after a six-storey block gave way."),
    ("MOMBASA", OLIVE, "Cult leader guilty over 123 starvation deaths",
     "Already serving 200 years for murdering 191 people."),
]

TICKER = [
    [("MARKETS   ", GOLD), ("KOSPI 4,915.68 ", WHITE), ("+4.3%   ", GREEN),
     ("TAIEX 39,308.08 ", WHITE), ("+0.4%   ", GREEN),
     ("NIKKEI 58,711.11 ", WHITE), ("+2.1%", GREEN)],
    [("DOW 50,774.94 ", WHITE), ("+1.2%   ", GREEN),
     ("S&P 500 7,297.49 ", WHITE), ("+1.6%   ", GREEN),
     ("NASDAQ 24,129.50 ", WHITE), ("+2.3%   ", GREEN),
     ("US SHUT THU · EARLY CLOSE FRI", MUTED)],
]


def _masthead(draw):
    draw.text((MARGIN, 28), "THE WORLD IN ONE PAGE", font=BOLD(15), fill=GOLD)
    right = "ONE DAY · ONE IMAGE · MAKE.FUN"
    draw.text((W - MARGIN - REG(13).getlength(right), 30), right,
              font=REG(13), fill=MUTED)
    draw.text((MARGIN, 50), "FRIDAY, 27 NOVEMBER 2026",
              font=SERIF(46), fill=WHITE)
    draw.rectangle([MARGIN, 108, W - MARGIN, 111], fill=GOLD)
    draw.rectangle([MARGIN, 114, W - MARGIN, 115], fill=(70, 86, 110))


def _hero_scene(draw):
    x0, x1 = MARGIN, W - MARGIN
    _vgrad(draw, x0, 124, x1, 298, (26, 40, 66), (14, 25, 46))
    _stars(draw, 20261127, x0 + 12, 132, x1 - 12, 282, 28)
    draw.ellipse([868, 144, 916, 192], fill=(228, 230, 212))
    draw.ellipse([862, 138, 922, 198], outline=(120, 130, 150), width=1)
    _vgrad(draw, x0, 298, x1, 360, (16, 50, 72), (9, 30, 50))
    draw.line([(x0, 298), (x1, 298)], fill=(90, 120, 150), width=1)
    for y0 in (312, 324, 338):
        pts = []
        for x in range(x0, x1 + 1, 8):
            pts.append((x, y0 + round(2 * math.sin((x + y0) / 47.0))))
        draw.line(pts, fill=(60, 100, 130), width=1)
    # Blockade dashes and buoys.
    x = x0 + 12
    while x < x1 - 12:
        draw.line([(x, 350), (min(x + 14, x1 - 12), 350)],
                  fill=(140, 160, 185), width=2)
        x += 24
    for bx in (250, 500, 750):
        draw.polygon([(bx, 342), (bx + 6, 352), (bx - 6, 352)], fill=GOLD)
    # Bulk carrier silhouette, bow left, stern right.
    hull = [(150, 306), (560, 306), (540, 332), (180, 332)]
    draw.polygon(hull, fill=(7, 12, 24))
    draw.rectangle([370, 278, 460, 306], fill=(10, 17, 30))
    for wx in (378, 398, 418, 438):
        draw.rectangle([wx, 286, wx + 12, 296], fill=(150, 190, 220))
    draw.polygon([(395, 278), (425, 278), (422, 256), (398, 256)],
                 fill=(12, 20, 34))
    draw.rectangle([396, 256, 424, 262], fill=RED)
    draw.line([(520, 306), (520, 268)], fill=(7, 12, 24), width=3)
    draw.line([(508, 272), (532, 272)], fill=(7, 12, 24), width=2)
    # Blast at the stern.
    cx, cy = 575, 300
    for r, col in ((40, (198, 70, 30)), (28, (232, 120, 40)),
                   (16, (250, 180, 60)), (8, (255, 225, 130))):
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    for ang in (20, 65, 110, 155, 200, 245, 290, 335):
        rad = math.radians(ang)
        x2 = cx + round(58 * math.cos(rad))
        y2 = cy + round(58 * math.sin(rad))
        draw.line([(cx, cy), (x2, y2)], fill=(255, 200, 90), width=2)
    for sx, sy, sr in ((572, 262, 12), (592, 250, 15), (554, 254, 10)):
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr],
                     fill=(70, 80, 95))
    # Blast glow reflected on the water below the stern.
    draw.ellipse([cx - 34, 332, cx + 34, 344], fill=(150, 90, 40))
    # Jet and contrail, upper right of the ship.
    for i in range(0, 88, 14):
        draw.line([(600 + i, 208 - i // 3), (610 + i, 206 - i // 3)],
                  fill=(200, 210, 225), width=2)
    draw.polygon([(686, 180), (736, 166), (730, 182), (698, 190)],
                 fill=(40, 52, 70))


def _hero(draw):
    _hero_scene(draw)
    draw.rectangle([MARGIN, 360, W - MARGIN, 472], fill=HERO_BAR)
    draw.text((MARGIN + 20, 372), HERO["kicker"], font=BOLD(14), fill=GOLD)
    draw.text((MARGIN + 20, 394), HERO["headline"], font=BOLD(30), fill=WHITE)
    for i, line in enumerate(HERO["summary"]):
        draw.text((MARGIN + 20, 430 + i * 20), line, font=REG(15),
                  fill=(205, 214, 228))


def _cards(draw):
    col_w = (CONTENT_W - 16) // 2
    row_h, row_gap = 82, 9
    for idx, (tag, colour, headline, summary) in enumerate(STORIES):
        col, row = idx % 2, idx // 2
        x = MARGIN + col * (col_w + 16)
        y = 488 + row * (row_h + row_gap)
        draw.rectangle([x, y, x + col_w, y + row_h], fill=PAPER,
                       outline=PAPER_LINE, width=1)
        draw.rectangle([x, y, x + 5, y + row_h], fill=colour)
        draw.text((x + 16, y + 8), tag, font=BOLD(12), fill=colour)
        draw.text((x + 16, y + 27), headline, font=BOLD(17), fill=DARK_TEXT)
        draw.text((x + 16, y + 54), summary, font=REG(13), fill=GREY_TEXT)


def _ticker(draw):
    draw.rectangle([MARGIN, 946, W - MARGIN, 1000], fill=(8, 16, 30))
    draw.rectangle([MARGIN, 946, W - MARGIN, 948], fill=GOLD)
    for i, parts in enumerate(TICKER):
        _segments(draw, MARGIN + 16, 956 + i * 21, parts, BOLD(15))


def build():
    """Render the full front page and return the Pillow image."""
    image = Image.new("RGB", (W, H), INK)
    draw = ImageDraw.Draw(image)
    _masthead(draw)
    _hero(draw)
    _cards(draw)
    _ticker(draw)
    return image
