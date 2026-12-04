"""Front page of THE WORLD TODAY for Friday 4 December 2026.

Draws a single 1024x1024 newspaper front page with Pillow. Everything is
fixed at import time: no network, no clock, no randomness, so two runs
produce the same bytes. All story wording is condensed from the verified
research notes for this date; names, numbers and the one courtroom quote
are kept exact.

Public entry points: build_page(path) and render(path).
"""

from PIL import Image, ImageDraw, ImageFont

PAGE_W = 1024
PAGE_H = 1024
MARGIN = 22
CONTENT_W = PAGE_W - 2 * MARGIN

FONT_DIR = "/usr/share/fonts/truetype/dejavu"

PAPER = (246, 241, 229)
INK = (24, 24, 24)
FAINT = (90, 84, 72)
RULE = (120, 110, 92)
RED = (163, 22, 33)
BLUE = (31, 78, 121)
TEAL = (14, 110, 110)
PANEL = (233, 226, 205)
PANEL_LINE = (196, 186, 158)

_fonts = {}


def _font(kind, size):
    key = (kind, size)
    if key not in _fonts:
        names = {
            "serif": "DejaVuSerif.ttf",
            "serif_b": "DejaVuSerif-Bold.ttf",
            "sans": "DejaVuSans.ttf",
            "sans_b": "DejaVuSans-Bold.ttf",
        }
        _fonts[key] = ImageFont.truetype(
            "%s/%s" % (FONT_DIR, names[kind]), size
        )
    return _fonts[key]


def _wrap(draw, text, font, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    lines = []
    for chunk in text.split("\n"):
        words = chunk.split()
        if not words:
            lines.append("")
            continue
        line = words[0]
        for word in words[1:]:
            trial = line + " " + word
            if draw.textlength(trial, font=font) <= width:
                line = trial
            else:
                lines.append(line)
                line = word
        lines.append(line)
    return lines


def _para(draw, x, y, width, text, font, fill=INK, leading=None, max_lines=None):
    """Draw wrapped text; returns the y just below the last line."""
    if leading is None:
        leading = font.size + 3
    lines = _wrap(draw, text, font, width)
    if max_lines is not None:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def _rule(draw, x, y, width, weight=2, fill=RULE):
    draw.rectangle([x, y, x + width, y + weight - 1], fill=fill)


def _tag(draw, x, y, text, fill):
    """Small coloured kicker tag; returns the width it took."""
    font = _font("sans_b", 10)
    w = int(draw.textlength(text, font=font)) + 12
    draw.rectangle([x, y, x + w, y + 15], fill=fill)
    draw.text((x + 6, y + 2), text, font=font, fill=(255, 255, 255))
    return w


def _confidence(draw, x, y, label):
    font = _font("sans_b", 9)
    draw.text((x, y), "HOW SURE: " + label, font=font, fill=FAINT)


# ---------------------------------------------------------------- data

LEADS = [
    {
        "pin": 1,
        "kicker": "LAW  ·  HONG KONG",
        "colour": RED,
        "headline": "Life for the killers of Abby Choi",
        "deck": (
            "A Hong Kong jury convicts ex-husband Alex Kwong, his father "
            "Kwong Kau and his brother Anthony of murdering the 28-year-old "
            "model in February 2023. Judge Brian Keith calls it "
            "\u201cnot just murder, it is slaughter\u201d and jails all three "
            "for life."
        ),
        "sure": "CONFIRMED",
        "art": "scales",
    },
    {
        "pin": 2,
        "kicker": "POLITICS  ·  VENEZUELA",
        "colour": BLUE,
        "headline": "Gonzalez home after 27 months in exile",
        "deck": (
            "Edmundo Gonzalez, 77, lands in Caracas on a flight from Madrid, "
            "greeted by Nobel laureate Maria Corina Machado and crowds "
            "chanting \u201celections now\u201d. Interim president Delcy "
            "Rodriguez pledges every political prisoner free by year-end."
        ),
        "sure": "CONFIRMED",
        "art": "plane",
    },
    {
        "pin": 3,
        "kicker": "MARKETS  ·  ASIA",
        "colour": TEAL,
        "headline": "Asia whipsaws; bitcoin at a two-year low",
        "deck": (
            "Shares reverse early gains as doubts return about the tech-led "
            "rebound. The Nikkei falls 0.6% and the Kospi 0.8% after rising "
            "2.7%. Bitcoin slides to about $52,000, its lowest in two years, "
            "after an NSA call for stronger cryptography rattles crypto."
        ),
        "sure": "CONFIRMED",
        "art": "chart",
    },
]

GRID = [
    (4, "NIKKEI OPENS HIGHER", "Japan's Nikkei 225 starts Friday up 0.22% at 61,767 as traders wait on the US jobs report.", "CONFIRMED"),
    (5, "BITCOIN'S ENCRYPTION SCARE", "Bitcoin falls 2.5% to $52,358 after the NSA urges stronger cryptography; cyber shares surge.", "REPORTED"),
    (6, "WONG ARRIVES IN IPOH", "Singapore PM Lawrence Wong reaches Malaysia for the 13th leaders' retreat, the first outside a capital.", "CONFIRMED"),
    (7, "INDIA MARKS NAVY DAY", "PM Modi salutes the Navy; the Eastern Command stages its demo at Visakhapatnam's RK Beach at 15:45 IST.", "OFFICIAL"),
    (8, "JOBS DAY", "US November payrolls land at 13:30 UTC; economists expect about 90,000 new jobs, unemployment steady at 4.1%.", "FORECAST"),
    (9, "UKRAINE TALKS IN WASHINGTON", "Trump envoys Witkoff and Kushner meet European advisers on security guarantees; Rubio joins on Friday.", "REPORTED"),
    (10, "IRAN TAKES BLOCKADE TO THE UN", "Tehran asks the Security Council to press the US to lift its naval blockade of Iranian ports.", "REPORTED"),
    (11, "RODRIGUEZ PLEDGES FREEDOM", "Venezuela's interim president vows all political prisoners will be free by the end of the year.", "REPORTED"),
    (12, "SENATE GOP WAVERS ON IRAN WAR", "US Senate Republicans signal accepting limits on the Iran war to avert a partial government shutdown.", "REPORTED"),
    (13, "OPENAI BEHIND ON REVENUE", "The Wall Street Journal reports OpenAI is trailing its fourth-quarter revenue targets, feeding AI jitters.", "REPORTED"),
    (14, "RUBIO: RUSSIA NOT SERIOUS", "The US secretary of state tells NATO allies Russia is not serious about ending its war in Ukraine.", "REPORTED"),
    (15, "DEMOCRATS MOVE ON SAUDI DEAL", "Two Senate Democrats push to block the Trump administration's Saudi nuclear deal before review ends.", "REPORTED"),
]

ALSO_ON = [
    "Kremlin: Ukraine grain via Belarus would need talks with Moscow.",
    "Zelensky's clash outfit goes on display beside Churchill's siren suit.",
    "Oil edges up after a 2% fall: Brent $93.13, WTI $84.47.",
    "US dollar at 105.11, its highest since March 2025.",
    "AMD jumps 7% as Nvidia dips 0.8% after Huang's Senate grilling.",
    "Kospi rose 2.7% early before reversing; MSCI Asia hit a three-week high.",
    "Two-year Treasury yield 4.8832%, up 18 bps on the week.",
    "Retreat dinner in Ipoh tonight; delegation talks and MoUs on Dec 5.",
    "Tiger Woods plays round two of the Hero World Challenge today.",
    "Modi visits Andhra Pradesh and Tamil Nadu, Dec 4\u20136.",
    "Democrat Jake Johnson wins the Minnesota recount by 317 votes.",
]

TIMELINE = [
    ("00:57", "Nikkei 61,767, +0.22% at the open"),
    ("01:15", "Gonzalez lands in Caracas"),
    ("01:30", "Kremlin on Ukraine grain"),
    ("02:16", "CBS: Johnson wins the recount"),
    ("03:30", "Rubio: Russia not serious"),
    ("03:59", "Rubio warns the war may spread"),
    ("~04:00", "Choi verdicts in Hong Kong"),
    ("13:30", "US jobs report due"),
    ("15:45 IST", "Navy Day demo"),
    ("EVENING", "Retreat dinner, Ipoh"),
]

NUMBERS = (
    "61,767 Nikkei 225  \u00b7  +0.22% early gain  \u00b7  $52,358 bitcoin, "
    "\u22122.5%, two-year low  \u00b7  \u22129% overnight plunge  \u00b7  "
    "105.11 dollar index, highest since March 2025  \u00b7  4.8832% two-year "
    "yield  \u00b7  $93.13 Brent  \u00b7  90,000 payrolls "
    "forecast  \u00b7  4.1% jobless forecast  \u00b7  51 days, the Choi trial  "
    "\u00b7  27 months in exile  \u00b7  317-vote margin  \u00b7  260 House "
    "seats, most since 1990"
)

LEFT_OUT = (
    "Trump signs 63 pardons \u00b7 Fed Chair Warsh's call to Trump \u00b7 "
    "Huang grilled in the Senate \u00b7 Kyiv strike kills 4 \u00b7 tanker hits "
    "a sea mine \u00b7 M5.5 quake in Corum, Turkey \u00b7 November 2.05\u00b0C "
    "above pre-industrial \u00b7 strongest El Ni\u00f1o on record \u00b7 UAE "
    "quits the Sudan Quad \u00b7 UOB Kay Hian breach, ~85,000 clients \u00b7 jobless "
    "claims at a 57.5-year low \u00b7 Senegal boat tragedy, 100+ feared dead"
)

NOT_YET = (
    "US jobs report 13:30 UTC \u00b7 retreat dinner tonight \u00b7 Navy Day "
    "demo 15:45 IST \u00b7 Tiger Woods round two \u00b7 Modi visits Dec 4\u20136 "
    "\u00b7 Nidal Hasan execution Dec 5 \u00b7 Fed meeting Dec 8\u20139 \u00b7 "
    "Nobel ceremony Dec 10"
)

# (lon, lat, rx, ry) land blobs and (lon, lat, pin) map pins.
LAND = [
    (-100, 48, 52, 22), (-152, 63, 16, 9), (-88, 18, 16, 10),
    (-60, -12, 18, 28), (12, 50, 24, 11), (-42, 72, 11, 7),
    (18, 4, 24, 28), (80, 48, 58, 22), (48, 24, 13, 11),
    (102, 18, 22, 13), (139, 36, 10, 9), (134, -25, 19, 9),
]
PINS = [
    (114, 22, 1), (-67, 10, 2), (104, 1, 3), (139, 36, 4),
    (-77, 39, 5), (96, 10, 6), (83, 18, 7), (-62, 52, 8),
    (-54, 45, 9), (51, 36, 10), (-62, 20, 11), (-46, 38, 12),
    (-122, 38, 13), (4, 51, 14), (-52, 29, 15),
]
# Pins fanned out from crowded spots; each leader line ends at the true place.
LEADERS = {
    6: (101, 5), 8: (-74, 41), 9: (-77, 39),
    11: (-67, 10), 12: (-77, 39), 15: (-77, 39),
}

SOURCES = (
    "Reuters \u00b7 AP \u00b7 BBC \u00b7 Al Jazeera \u00b7 South China Morning "
    "Post \u00b7 The Straits Times \u00b7 The Guardian \u00b7 Kyodo News \u00b7 "
    "Dow Jones Newswires \u00b7 AFP \u00b7 The Independent \u00b7 Euronews \u00b7 "
    "Bloomberg Law \u00b7 CBS News \u00b7 Dimsum Daily \u00b7 Malay Mail \u00b7 "
    "Singapore PMO \u00b7 Press Information Bureau of India \u00b7 "
    "Finnhub/Arznab live market data \u00b7 Original drawings."
)


# ---------------------------------------------------------------- drawing

def _masthead(draw):
    title = _font("serif_b", 52)
    tw = draw.textlength("THE WORLD TODAY", font=title)
    draw.text(((PAGE_W - tw) / 2, 10), "THE WORLD TODAY", font=title, fill=INK)
    _rule(draw, MARGIN, 76, CONTENT_W, 3, INK)
    date_font = _font("sans_b", 15)
    dt = "FRIDAY 4 DECEMBER 2026"
    dw = draw.textlength(dt, font=date_font)
    draw.text(((PAGE_W - dw) / 2, 84), dt, font=date_font, fill=RED)
    sub = _font("sans_b", 11)
    st = "26 STORIES  \u00b7  5 REGIONS  \u00b7  8 FIELDS  \u00b7  DATE-CHECKED  \u00b7  FIRST REPORTED 4 DEC 2026 (TO ~08:30 UTC)"
    sw = draw.textlength(st, font=sub)
    draw.text(((PAGE_W - sw) / 2, 106), st, font=sub, fill=INK)
    _rule(draw, MARGIN, 126, CONTENT_W, 1)


def _timeline(draw, y):
    label = _font("sans_b", 10)
    draw.text((MARGIN, y), "THE DAY IN UTC", font=label, fill=RED)
    body = _font("sans", 9)
    parts = ["%s  %s" % (t, s) for t, s in TIMELINE]
    joined = "   \u00b7   ".join(parts)
    return _para(draw, MARGIN, y + 13, CONTENT_W, joined, body, leading=12)


def _artwork(draw, x, y, w, h, kind, colour):
    """A small pictogram panel above each lead story."""
    draw.rectangle([x, y, x + w, y + h], fill=PANEL, outline=PANEL_LINE)
    cx, cy = x + w // 2, y + h // 2
    if kind == "scales":
        draw.line([cx, cy - 16, cx, cy + 14], fill=colour, width=3)
        draw.line([cx - 26, cy - 12, cx + 26, cy - 12], fill=colour, width=3)
        draw.line([cx - 26, cy - 12, cx - 34, cy + 6], fill=colour, width=2)
        draw.line([cx - 26, cy - 12, cx - 18, cy + 6], fill=colour, width=2)
        draw.line([cx + 26, cy - 12, cx + 18, cy + 6], fill=colour, width=2)
        draw.line([cx + 26, cy - 12, cx + 34, cy + 6], fill=colour, width=2)
        draw.arc([cx - 40, cy + 2, cx - 12, cy + 14], 0, 180, fill=colour, width=2)
        draw.arc([cx + 12, cy + 2, cx + 40, cy + 14], 0, 180, fill=colour, width=2)
        draw.rectangle([cx - 16, cy + 14, cx + 16, cy + 18], fill=colour)
    elif kind == "plane":
        draw.ellipse([cx - 34, cy - 5, cx + 34, cy + 5], fill=colour)
        draw.polygon([(cx - 6, cy - 4), (cx + 12, cy - 22), (cx + 20, cy - 22),
                      (cx + 10, cy - 2)], fill=colour)
        draw.polygon([(cx - 6, cy + 2), (cx + 8, cy + 16), (cx + 16, cy + 16),
                      (cx + 8, cy + 4)], fill=colour)
        draw.polygon([(cx + 26, cy - 3), (cx + 40, cy - 12), (cx + 42, cy - 6),
                      (cx + 34, cy + 2)], fill=colour)
        draw.line([x + 14, cy + 20, x + w - 14, cy + 20], fill=RULE, width=2)
    else:  # chart
        pts = [(x + 14, cy + 14), (x + 34, cy + 6), (x + 52, cy + 12),
               (x + 70, cy - 6), (x + 90, cy + 2), (x + 110, cy - 14),
               (x + 132, cy - 4), (x + 152, cy - 18)]
        draw.line(pts, fill=colour, width=3, joint="curve")
        draw.ellipse([x + w - 62, cy - 26, x + w - 26, cy + 10],
                     outline=colour, width=3)
        bfont = _font("sans_b", 18)
        draw.text((x + w - 53, cy - 20), "B", font=bfont, fill=colour)


def _leads(draw, y):
    col_w = (CONTENT_W - 24) // 3
    top = y
    for i, story in enumerate(LEADS):
        x = MARGIN + i * (col_w + 12)
        _artwork(draw, x, y, col_w, 44, story["art"], story["colour"])
        cy = y + 50
        _tag(draw, x, cy, story["kicker"], story["colour"])
        pin_font = _font("sans_b", 11)
        pin = str(story["pin"])
        pw = int(draw.textlength(pin, font=pin_font)) + 12
        draw.ellipse([x + col_w - pw, cy - 1, x + col_w, cy + 16],
                     fill=RED)
        draw.text((x + col_w - pw + 6, cy + 1), pin, font=pin_font,
                  fill=(255, 255, 255))
        cy += 21
        cy = _para(draw, x, cy, col_w, story["headline"],
                   _font("serif_b", 16), leading=19, max_lines=2)
        cy = _para(draw, x, cy + 3, col_w, story["deck"],
                   _font("sans", 10), leading=13, max_lines=4)
        _confidence(draw, x, top + 166, story["sure"])
        if i < 2:
            draw.line([x + col_w + 6, y, x + col_w + 6, top + 180],
                      fill=PANEL_LINE, width=1)
    return top + 184


def _grid(draw, y):
    label = _font("sans_b", 11)
    draw.text((MARGIN, y), "MORE FROM THE DAY \u2014 12 STORIES, NUMBERED ON THE MAP",
              font=label, fill=INK)
    _rule(draw, MARGIN, y + 16, CONTENT_W, 1)
    cell_w = (CONTENT_W - 18) // 4
    cell_h = 64
    top = y + 22
    for idx, (pin, head, deck, sure) in enumerate(GRID):
        row, col = divmod(idx, 4)
        x = MARGIN + col * (cell_w + 6)
        cy = top + row * (cell_h + 4)
        draw.rectangle([x, cy, x + cell_w, cy + cell_h],
                       fill=(255, 255, 255), outline=PANEL_LINE)
        draw.rectangle([x, cy, x + 4, cy + cell_h], fill=TEAL)
        num = _font("sans_b", 11)
        draw.ellipse([x + 10, cy + 7, x + 26, cy + 23], fill=RED)
        draw.text((x + 14, cy + 8), str(pin), font=num, fill=(255, 255, 255))
        tx = x + 32
        _para(draw, tx, cy + 6, cell_w - 40, head, _font("sans_b", 10),
              leading=12, max_lines=2)
        _para(draw, tx, cy + 30, cell_w - 40, deck, _font("sans", 9),
              leading=11, max_lines=3)
    return top + 3 * cell_h + 2 * 4


def _also_on(draw, y):
    label = _font("sans_b", 11)
    draw.text((MARGIN, y), "ALSO ON \u2014 11 MORE STORIES FROM 4 DECEMBER",
              font=label, fill=INK)
    _rule(draw, MARGIN, y + 16, CONTENT_W, 1)
    col_w = (CONTENT_W - 20) // 2
    body = _font("sans", 10)
    top = y + 22
    for i, item in enumerate(ALSO_ON):
        col = 0 if i < 6 else 1
        row = i if i < 6 else i - 6
        x = MARGIN + col * (col_w + 20)
        draw.text((x, top + row * 12), "\u2022  " + item, font=body, fill=INK)
    return top + 6 * 12 + 4


def _map(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(226, 234, 240),
                   outline=PANEL_LINE)
    label = _font("sans_b", 10)
    draw.text((x + 8, y + 6), "WHERE IT HAPPENED \u2014 15 PINS", font=label,
              fill=BLUE)

    def to_xy(lon, lat):
        px = x + 10 + (lon + 170) / 360.0 * (w - 20)
        py = y + 24 + (75 - lat) / 130.0 * (h - 34)
        return px, py

    for step_x in range(0, w - 16, 7):
        for step_y in range(24, h - 6, 7):
            px, py = x + 10 + step_x, y + step_y
            lon = (px - x - 10) / (w - 20) * 360 - 170
            lat = 75 - (py - y - 24) / (h - 34) * 130
            on_land = any(
                ((lon - cl) / rx) ** 2 + ((lat - ct) / ry) ** 2 <= 1
                for cl, ct, rx, ry in LAND
            )
            if on_land:
                draw.ellipse([px - 1, py - 1, px + 1, py + 1],
                             fill=(120, 130, 140))
    num = _font("sans_b", 8)
    for lon, lat, pin in PINS:
        if pin in LEADERS:
            px, py = to_xy(lon, lat)
            tx, ty = to_xy(*LEADERS[pin])
            draw.line([px, py, tx, ty], fill=FAINT, width=1)
            draw.ellipse([tx - 2, ty - 2, tx + 2, ty + 2], fill=INK)
    for lon, lat, pin in PINS:
        px, py = to_xy(lon, lat)
        draw.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED,
                     outline=(255, 255, 255), width=1)
        s = str(pin)
        sw = draw.textlength(s, font=num)
        draw.text((px - sw / 2, py - 4), s, font=num, fill=(255, 255, 255))


def _date_check(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(255, 252, 240),
                   outline=RED, width=2)
    label = _font("sans_b", 11)
    draw.text((x + 10, y + 7), "DATE CHECK \u2014 WHAT'S IN, WHAT'S OUT",
              font=label, fill=RED)
    _rule(draw, x + 10, y + 26, w - 20, 1, RED)
    cy = y + 32
    small = _font("sans", 10)
    cy = _para(draw, x + 10, cy, w - 20,
               "TODAY: every story in this edition was first reported on "
               "Friday 4 December 2026 (up to ~08:30 UTC) \u2014 the first "
               "hours of the day only. 26 items: 23 that had happened and 3 "
               "scheduled for later today.",
               small, leading=12)
    cy += 4
    cy = _para(draw, x + 10, cy, w - 20,
               "LEFT OUT \u2014 first reported Thu 3 Dec: " + LEFT_OUT,
               small, leading=12)
    cy += 4
    _para(draw, x + 10, cy, w - 20,
          "NOT YET \u2014 later today and after: " + NOT_YET,
          small, leading=12)


def _numbers(draw, y):
    label = _font("sans_b", 10)
    draw.text((MARGIN, y), "THE DAY IN NUMBERS", font=label, fill=RED)
    return _para(draw, MARGIN, y + 14, CONTENT_W, NUMBERS,
                 _font("sans_b", 10), leading=13)


def _footer(draw, y):
    _rule(draw, MARGIN, y, CONTENT_W, 2, INK)
    cy = y + 8
    body = _font("sans", 10)
    cy = _para(draw, MARGIN, cy, CONTENT_W,
               "REGIONS  Asia 8 \u00b7 Americas 12 \u00b7 Europe 3 \u00b7 "
               "Middle East 1 \u00b7 Global 2      FIELDS  Markets 9 \u00b7 "
               "Diplomacy 6 \u00b7 Politics 6 \u00b7 Law 1 \u00b7 Defence 1 "
               "\u00b7 Tech 1 \u00b7 Culture 1 \u00b7 Sport 1",
               body, leading=13)
    cy += 2
    cy = _para(draw, MARGIN, cy, CONTENT_W,
               "HOW SURE:  CONFIRMED = verified by two or more outlets or "
               "an official record  \u00b7  REPORTED = one reputable outlet, "
               "not yet independently confirmed  \u00b7  OFFICIAL = from a "
               "government, court, UN or agency statement  \u00b7  FORECAST = "
               "scheduled, not yet happened at the cutoff",
               body, leading=13)
    cy += 2
    _para(draw, MARGIN, cy, CONTENT_W, "SOURCES: " + SOURCES,
          _font("sans", 9), fill=FAINT, leading=12)


def build_page(path):
    """Draw the front page and save it as a PNG at `path`."""
    image = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    draw = ImageDraw.Draw(image)
    draw.rectangle([6, 6, PAGE_W - 7, PAGE_H - 7], outline=INK, width=2)

    _masthead(draw)
    y = _timeline(draw, 134)
    y = _leads(draw, y + 6)
    y = _grid(draw, y + 4)
    y = _also_on(draw, y + 6)
    map_w = 520
    date_x = MARGIN + map_w + 12
    date_w = CONTENT_W - map_w - 12
    _map(draw, MARGIN, y + 4, map_w, 178)
    _date_check(draw, date_x, y + 4, date_w, 178)
    y = _numbers(draw, y + 188)
    _footer(draw, y + 6)
    image.save(path, format="PNG")
    return path


render = build_page


if __name__ == "__main__":
    import sys

    build_page(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
