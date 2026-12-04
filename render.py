"""Draw the front page for Friday 4 December 2026.

A deterministic Pillow drawing: no network, no clock, no randomness, so
two runs write identical bytes. All 26 stories were checked against real
reporting first reported on 4 December 2026 (UTC); stories first reported
on 3 December are named in the DATE CHECK panel as deliberately left out,
and later-today items as not yet. The edition is honest about its window:
it covers the first hours of the day only, up to ~08:30 UTC.
"""

import math

CANVAS_W, CANVAS_H = 1024, 1024
MARGIN = 16

PAPER_TONE = (250, 247, 238)
INK_C = (18, 18, 18)
CRIMSON = (178, 34, 34)
DARK_CRIMSON = (122, 20, 20)
OCHRE = (176, 132, 24)
DEEP_BLUE = (24, 48, 88)
TEAL_C = (14, 110, 110)
LEAF = (26, 110, 58)
GREY_C = (96, 96, 96)
PALE = (228, 224, 212)
RULE_C = (180, 175, 160)
SKY = (30, 80, 160)
WHITE = (255, 255, 255)

# The 15 illustrated stories. Keys: n, head, deck, region, field, tag,
# src, glyph, lon, lat. Tags say how sure the story is.
STORIES = [
    {"n": 1, "head": "ABBY CHOI KILLERS GUILTY",
     "deck": "Hong Kong jury convicts ex-husband Alex Kwong, his father and "
             "his brother of murdering the model in 2023. Judge: \"not just "
             "murder, it is slaughter\". All three jailed for life.",
     "region": "Asia", "field": "Law", "tag": "CONFIRMED",
     "src": "Reuters / AP", "glyph": "lens", "lon": 114, "lat": 22},
    {"n": 2, "head": "GONZALEZ COMES HOME",
     "deck": "Edmundo Gonzalez, 77, lands in Caracas after 27 months away.",
     "region": "Americas", "field": "Politics", "tag": "CONFIRMED",
     "src": "AP / BBC", "glyph": "flag", "lon": -67, "lat": 10},
    {"n": 3, "head": "ASIAN SHARES WHIPSAW",
     "deck": "Asian shares reverse gains; bitcoin sinks to ~$52,000.",
     "region": "Asia", "field": "Markets", "tag": "CONFIRMED",
     "src": "Reuters", "glyph": "bars", "lon": 139, "lat": 36},
    {"n": 4, "head": "NIKKEI OPENS HIGHER",
     "deck": "Nikkei 225 opens Friday up 0.22% at 61,767, traders waiting on "
             "the US jobs report.",
     "region": "Asia", "field": "Markets", "tag": "CONFIRMED",
     "src": "Reuters / Finnhub", "glyph": "bars", "lon": 139, "lat": 36},
    {"n": 5, "head": "BITCOIN'S ENCRYPTION SCARE",
     "deck": "Bitcoin falls 2.5% to $52,358, extending an overnight 9% "
             "plunge, after the NSA urges stronger cryptography.",
     "region": "Global", "field": "Markets", "tag": "REPORTED",
     "src": "Reuters", "glyph": "chip", "lon": -77, "lat": 39},
    {"n": 6, "head": "WONG ARRIVES IN IPOH",
     "deck": "Singapore PM Lawrence Wong reaches Ipoh for the 13th "
             "Malaysia-Singapore Leaders' Retreat; dinner tonight, talks "
             "on Dec 5.",
     "region": "Asia", "field": "Diplomacy", "tag": "CONFIRMED",
     "src": "Malay Mail / Bernama", "glyph": "plane", "lon": 101, "lat": 5},
    {"n": 7, "head": "INDIA MARKS NAVY DAY",
     "deck": "PM Modi greets Navy personnel; the Eastern Naval Command "
             "stages its operational demo at Visakhapatnam's RK Beach.",
     "region": "Asia", "field": "Defence", "tag": "OFFICIAL",
     "src": "PIB / PMO India", "glyph": "plane", "lon": 83, "lat": 18},
    {"n": 8, "head": "JOBS DAY",
     "deck": "US November jobs report lands at 13:30 UTC. Payrolls seen "
             "+90,000, jobless rate 4.1% — the last big data before the Fed.",
     "region": "Americas", "field": "Markets", "tag": "FORECAST",
     "src": "Reuters survey", "glyph": "bars", "lon": -77, "lat": 39},
    {"n": 9, "head": "UKRAINE TALKS IN WASHINGTON",
     "deck": "Witkoff and Kushner meet British, French and German advisers "
             "on security guarantees; talks resume Friday with Rubio.",
     "region": "Americas", "field": "Diplomacy", "tag": "REPORTED",
     "src": "Independent / Reuters", "glyph": "plane", "lon": -77, "lat": 39},
    {"n": 10, "head": "IRAN TAKES BLOCKADE TO THE UN",
     "deck": "Tehran urges the Security Council to press the US to lift its "
             "naval blockade of Iranian ports.",
     "region": "Middle East", "field": "Diplomacy", "tag": "REPORTED",
     "src": "BBC", "glyph": "flag", "lon": -74, "lat": 41},
    {"n": 11, "head": "RODRIGUEZ PLEDGES FREEDOM",
     "deck": "Venezuela's interim president pledges all political prisoners "
             "free by year-end, as Gonzalez gets a hero's welcome.",
     "region": "Americas", "field": "Politics", "tag": "REPORTED",
     "src": "Al Jazeera", "glyph": "flag", "lon": -67, "lat": 10},
    {"n": 12, "head": "SENATE GOP WAVERS ON IRAN WAR",
     "deck": "US Senate Republicans signal they will accept Democratic "
             "limits on the Iran war to avert a partial shutdown.",
     "region": "Americas", "field": "Politics", "tag": "REPORTED",
     "src": "BBC", "glyph": "flag", "lon": -77, "lat": 39},
    {"n": 13, "head": "OPENAI BEHIND ON REVENUE",
     "deck": "OpenAI is falling behind internal targets for fourth-quarter "
             "revenue, the WSJ reports, adding to the AI jitters.",
     "region": "Americas", "field": "Tech", "tag": "REPORTED",
     "src": "WSJ via Reuters", "glyph": "chip", "lon": -122, "lat": 37},
    {"n": 14, "head": "RUBIO: RUSSIA NOT SERIOUS",
     "deck": "Rubio tells NATO counterparts Russia is not serious about "
             "negotiating an end to the Ukraine war, which risks "
             "\"metastasising\".",
     "region": "Europe", "field": "Diplomacy", "tag": "REPORTED",
     "src": "Independent / Reuters", "glyph": "plane", "lon": 4, "lat": 51},
    {"n": 15, "head": "DEMOCRATS MOVE ON SAUDI DEAL",
     "deck": "Two Senate Democrats push to block the Trump administration's "
             "Saudi nuclear deal before the review period ends.",
     "region": "Americas", "field": "Politics", "tag": "REPORTED",
     "src": "Jerusalem Post", "glyph": "flag", "lon": -77, "lat": 39},
]

# The one-line also-on stories: (number, text, field).
ALSO_ON = [
    (16, "Kremlin: Ukraine grain via Belarus needs Moscow talks",
     "Diplomacy"),
    (17, "Zelensky's clash outfit displayed beside Churchill's suit",
     "Culture"),
    (18, "Brent $93.13, WTI $84.47 after 2% overnight fall", "Markets"),
    (19, "Dollar at 105.11, highest since March 2025", "Markets"),
    (20, "AMD +7% as Nvidia dips 0.8% after Senate grilling", "Markets"),
    (21, "Kospi rose 2.7% early before reversing", "Markets"),
    (22, "Two-year Treasury yield 4.8832%, up 18 bps on week", "Markets"),
    (23, "Retreat dinner in Ipoh tonight; talks and MoUs Dec 5",
     "Diplomacy"),
    (24, "Tiger Woods plays round two today after a 77", "Sport"),
    (25, "Modi visits Andhra Pradesh and Tamil Nadu Dec 4-6", "Politics"),
    (26, "Johnson wins Minnesota recount by 317 votes", "Politics"),
]

# Stories from 3 December (and 1-2 Dec), deliberately kept off this page.
LEFT_OUT = [
    "Trump signs 63 pardons",
    "Huang grilled in Senate hearing",
    "Kyiv shopping-centre strike kills 4",
    "Oil tanker hits Hormuz mine",
    "M5.5 quake hits Corum, Turkey",
    "November first month past 2C",
    "WMO: strongest El Nino on record",
    "Russell Brand appeals conviction",
    "UOB Kay Hian breach, 85,000 clients",
    "US jobless claims at 57.5-year low",
    "Senegal migrant boat: 100+ feared dead",
    "Tiger Woods shoots 77 in return",
]

# Stories that have not happened yet at the time of writing.
NOT_YET = [
    "US jobs report, 13:30 UTC today",
    "S'pore-Malaysia dinner, Ipoh tonight",
    "Navy Day demo, RK Beach, 15:45 IST",
    "Nidal Hasan execution, Sat 5 Dec",
]

# (UTC time, what happened then) — seven timed beats of the day.
DAY_TIMELINE = [
    ("00:57", "Nikkei opens +0.22% at 61,767"),
    ("01:15", "Gonzalez lands in Caracas"),
    ("01:30", "Kremlin on Ukraine grain via Belarus"),
    ("02:16", "CBS: Johnson wins Minnesota recount"),
    ("03:30", "Rubio: Russia not serious on Ukraine"),
    ("04:00", "Abby Choi guilty verdicts returned"),
    ("13:30", "US jobs report due (scheduled)"),
]

# Big numbers that carry the day at a glance.
DAY_NUMBERS = [
    ("61,767", "Nikkei at the open"),
    ("$52,358", "Bitcoin, 2-year low"),
    ("105.11", "Dollar index high"),
    ("90,000", "Jobs forecast"),
    ("51 days", "Abby Choi trial"),
    ("27 mo.", "Gonzalez in exile"),
    ("317", "Johnson recount margin"),
    ("260", "Dem House seats"),
]

SOURCE_LINE = ("Reuters, AP, BBC, Al Jazeera, The Independent, Euronews, "
               "CBS News, Malay Mail, Singapore PMO, Press Information "
               "Bureau of India, Finnhub/Arznab live market data. "
               "Original drawings.")

ALSO_REGION = {
    16: "Europe", 17: "Europe", 18: "Global", 19: "Global",
    20: "Americas", 21: "Asia", 22: "Americas", 23: "Asia",
    24: "Americas", 25: "Asia", 26: "Americas",
}

REGION_PAINT = {
    "Americas": DEEP_BLUE, "Europe": TEAL_C, "Middle East": CRIMSON,
    "Asia": LEAF, "Africa": OCHRE,
    "Latin America": (140, 70, 140), "Global": GREY_C,
}

FIELD_PAINT = {
    "Tech": LEAF, "Climate": TEAL_C, "Conflict": CRIMSON,
    "Security": DEEP_BLUE, "Crime": (90, 40, 40),
    "Markets": (30, 90, 30), "Diplomacy": SKY,
    "Disaster": (150, 80, 10), "Health": (180, 40, 90),
    "Sport": (90, 60, 160), "Business": (60, 60, 60),
    "Economy": (30, 90, 30), "Crypto": (160, 110, 0),
    "Politics": SKY, "Law": (60, 60, 60), "Science": TEAL_C,
    "Transport": (60, 60, 60), "Defence": DEEP_BLUE,
    "Culture": (140, 70, 140),
}


# ------------------------------------------------------------------ text

_FONT_FILES = {
    "serif": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "sans": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "bold": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "mono": "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
}


def load_font(kind, size):
    from PIL import ImageFont
    return ImageFont.truetype(_FONT_FILES[kind], size)


def split_lines(dc, text, font, width):
    """Greedy word wrap; returns a list of lines that fit width."""
    out, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if dc.textlength(trial, font=font) <= width:
            current = trial
        else:
            if current:
                out.append(current)
            current = word
    if current:
        out.append(current)
    return out


def clip_text(dc, text, font, width):
    """Shorten text with an ellipsis until it fits width."""
    if dc.textlength(text, font=font) <= width:
        return text
    while text and dc.textlength(text + "...", font=font) > width:
        text = text[:-1]
    return text + "..."


def centred(dc, x, y, w, text, font, fill):
    tw = dc.textlength(text, font=font)
    dc.text((x + (w - tw) / 2, y), text, font=font, fill=fill)


def hline(dc, y, colour=RULE_C, thick=1):
    dc.line([MARGIN, y, CANVAS_W - MARGIN, y], fill=colour, width=thick)


# ------------------------------------------------------------------ glyphs

def _spike(dc, cx, cy, r, colour):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    dc.polygon(pts, fill=colour)


def glyph(dc, x, y, s, kind, bg):
    """A small white pictogram on a coloured square."""
    dc.rounded_rectangle([x, y, x + s, y + s], radius=4, fill=bg)
    fg = WHITE
    pad = s * 0.16
    if kind == "chip":
        dc.rectangle([x + pad + 2, y + pad + 2, x + s - pad - 2,
                      y + s - pad - 2], outline=fg, width=2)
        for i in range(3):
            px = x + pad + 5 + i * (s - 2 * pad - 10) // 2
            dc.line([px, y + 2, px, y + pad + 2], fill=fg, width=2)
            dc.line([px, y + s - pad - 2, px, y + s - 2], fill=fg, width=2)
    elif kind == "sun":
        cx, cy, r = x + s / 2, y + s / 2, s * 0.22
        dc.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fg)
        for a in range(8):
            ang = a * math.pi / 4
            dc.line([cx + r * 1.4 * math.cos(ang), cy + r * 1.4 * math.sin(ang),
                     cx + r * 2.0 * math.cos(ang), cy + r * 2.0 * math.sin(ang)],
                    fill=fg, width=2)
    elif kind == "bolt":
        _spike(dc, x + s / 2, y + s / 2, s * 0.36, fg)
    elif kind == "ship":
        dc.polygon([(x + pad, y + s * 0.62), (x + s - pad, y + s * 0.62),
                    (x + s - pad - 4, y + s * 0.80), (x + pad + 4, y + s * 0.80)],
                   fill=fg)
        dc.rectangle([x + s * 0.42, y + pad + 2, x + s * 0.58, y + s * 0.60],
                     fill=fg)
    elif kind == "plane":
        dc.polygon([(x + pad, y + s * 0.55), (x + s - pad, y + s * 0.30),
                    (x + s * 0.62, y + s * 0.62), (x + s * 0.72, y + s * 0.72),
                    (x + s * 0.55, y + s * 0.68), (x + pad + 6, y + s * 0.72)],
                   fill=fg)
    elif kind == "lens":
        cx, cy, r = x + s * 0.42, y + s * 0.42, s * 0.26
        dc.ellipse([cx - r, cy - r, cx + r, cy + r], outline=fg, width=2)
        dc.line([cx + r * 0.7, cy + r * 0.7, x + s - pad, y + s - pad],
                fill=fg, width=3)
    elif kind == "bars":
        for i, h in enumerate((0.35, 0.6, 0.9)):
            bx = x + pad + 2 + i * (s - 2 * pad - 4) // 3
            bw = (s - 2 * pad - 4) // 3 - 3
            dc.rectangle([bx, y + s - pad - h * (s - 2 * pad), bx + bw,
                          y + s - pad], fill=fg)
    elif kind == "flame":
        dc.polygon([(x + s / 2, y + pad), (x + s - pad - 2, y + s * 0.55),
                    (x + s * 0.62, y + s - pad), (x + s * 0.38, y + s - pad),
                    (x + pad + 2, y + s * 0.55)], fill=fg)
    elif kind == "cross":
        t = s * 0.22
        dc.rectangle([x + s / 2 - t / 2, y + pad, x + s / 2 + t / 2,
                      y + s - pad], fill=fg)
        dc.rectangle([x + pad, y + s / 2 - t / 2, x + s - pad,
                      y + s / 2 + t / 2], fill=fg)
    elif kind == "ball":
        cx, cy, r = x + s / 2, y + s / 2, s * 0.34
        dc.ellipse([cx - r, cy - r, cx + r, cy + r], outline=fg, width=2)
        dc.polygon([(cx, cy - r * 0.5), (cx + r * 0.5, cy),
                    (cx, cy + r * 0.5), (cx - r * 0.5, cy)], fill=fg)
    elif kind == "flag":
        dc.line([x + pad + 3, y + pad, x + pad + 3, y + s - pad],
                fill=fg, width=2)
        dc.polygon([(x + pad + 3, y + pad), (x + s - pad, y + pad + 4),
                    (x + pad + 3, y + pad + 9)], fill=fg)
    else:
        dc.ellipse([x + pad, y + pad, x + s - pad, y + s - pad], fill=fg)


# ------------------------------------------------------------------ the map

# Coarse continent outlines in (longitude, latitude); my own sketch.
LAND = [
    [(-168, 66), (-140, 70), (-120, 72), (-100, 73), (-90, 80), (-80, 73),
     (-70, 62), (-60, 55), (-55, 47), (-65, 44), (-75, 36), (-80, 26),
     (-85, 20), (-92, 15), (-97, 18), (-105, 22), (-112, 28), (-122, 38),
     (-125, 49), (-140, 60), (-165, 60)],
    [(-80, 10), (-72, 12), (-62, 8), (-52, 2), (-42, -4), (-36, -8),
     (-40, -18), (-47, -26), (-54, -34), (-64, -40), (-70, -52),
     (-73, -42), (-74, -28), (-78, -16), (-80, -4)],
    [(-17, 15), (-12, 28), (-2, 34), (8, 37), (18, 32), (28, 31),
     (34, 28), (40, 16), (46, 11), (51, 12), (46, 2), (40, -8),
     (36, -16), (33, -26), (27, -33), (19, -33), (15, -22), (12, -8),
     (9, 4), (0, 6), (-8, 5), (-15, 10)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (4, 53), (8, 57), (10, 59),
     (16, 56), (20, 55), (23, 58), (27, 60), (30, 62), (26, 65),
     (20, 70), (14, 70), (8, 66), (5, 60), (0, 55), (-5, 50), (-9, 43)],
    [(30, 62), (40, 68), (55, 72), (70, 73), (90, 75), (110, 76),
     (130, 72), (150, 70), (160, 66), (162, 60), (158, 52), (144, 50),
     (140, 40), (134, 34), (128, 34), (122, 38), (120, 30), (114, 22),
     (108, 18), (105, 10), (100, 8), (98, 14), (94, 16), (90, 22),
     (86, 20), (80, 13), (77, 8), (74, 14), (70, 20), (66, 24),
     (60, 25), (54, 27), (50, 29), (44, 30), (40, 32), (36, 36),
     (32, 36), (28, 40), (28, 46), (30, 55)],
    [(113, -22), (114, -30), (116, -35), (122, -34), (128, -32),
     (134, -34), (140, -38), (146, -38), (150, -36), (153, -30),
     (150, -24), (146, -18), (142, -14), (140, -17), (136, -12),
     (132, -12), (129, -13), (126, -14), (122, -17), (118, -20)],
]


def _on_land(lon, lat, poly):
    """Ray casting: is the point inside this polygon?"""
    inside, n, j = False, len(poly), len(poly) - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > lat) != (yj > lat)) and \
                (lon < (xj - xi) * (lat - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside


def dotted_map(dc, x0, y0, w, h, pins):
    def to_x(lon):
        return x0 + (lon + 180.0) / 360.0 * w

    def to_y(lat):
        return y0 + (90.0 - lat) / 180.0 * h

    gx = x0
    while gx < x0 + w:
        gy = y0
        while gy < y0 + h:
            lon = (gx - x0) / w * 360.0 - 180.0
            lat = 90.0 - (gy - y0) / h * 180.0
            if any(_on_land(lon, lat, p) for p in LAND):
                dc.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=DEEP_BLUE)
            gy += 5
        gx += 5
    placed = []
    for n, lon, lat in pins:
        cx, cy = to_x(lon), to_y(lat)
        # Nudge a pin aside when it would land on an earlier one (the
        # Washington stories share one corner of the map).
        while any(abs(cx - px) < 14 and abs(cy - py) < 14
                  for px, py in placed):
            cx += 16
        placed.append((cx, cy))
        dc.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=OCHRE,
                   outline=WHITE, width=1)
        f = load_font("bold", 9)
        dc.text((cx - dc.textlength(str(n), font=f) / 2, cy - 5), str(n),
                font=f, fill=WHITE)


# ------------------------------------------------------------------ layout

def _tally():
    regions, fields = {}, {}
    for s in STORIES:
        regions[s["region"]] = regions.get(s["region"], 0) + 1
        fields[s["field"]] = fields.get(s["field"], 0) + 1
    for n, _text, field in ALSO_ON:
        r = ALSO_REGION[n]
        regions[r] = regions.get(r, 0) + 1
        fields[field] = fields.get(field, 0) + 1
    return regions, fields


def _masthead(dc, total, n_regions, n_fields):
    title = load_font("serif", 46)
    centred(dc, 0, 6, CANVAS_W, "THE WORLD TODAY", title, INK_C)
    date_f = load_font("bold", 19)
    centred(dc, 0, 58, CANVAS_W, "FRIDAY 4 DECEMBER 2026", date_f,
            DARK_CRIMSON)
    meta_f = load_font("bold", 12)
    meta = "%d STORIES  |  %d REGIONS  |  %d FIELDS  |  DATE-CHECKED" % (
        total, n_regions, n_fields)
    centred(dc, 0, 82, CANVAS_W, meta, meta_f, DEEP_BLUE)
    sub_f = load_font("sans", 13)
    sub = ("Abby Choi's killers jailed for life, Gonzalez comes home, and "
           "Asian shares whipsaw \u2014 every story here was first reported "
           "on this day.")
    for i, ln in enumerate(split_lines(dc, sub, sub_f, CANVAS_W - 60)):
        centred(dc, 0, 100 + i * 16, CANVAS_W, ln, sub_f, INK_C)
    hline(dc, 130, colour=INK_C, thick=2)


def _timeline(dc):
    y = 136
    dc.text((MARGIN, y), "THE DAY IN UTC", font=load_font("bold", 11),
            fill=CRIMSON)
    time_f = load_font("bold", 10)
    text_f = load_font("sans", 10)
    col = (CANVAS_W - MARGIN - 130) // len(DAY_TIMELINE)
    x = 130
    for tm, txt in DAY_TIMELINE:
        dc.text((x, y), tm, font=time_f, fill=DEEP_BLUE)
        for i, ln in enumerate(split_lines(dc, txt, text_f, col - 8)):
            dc.text((x, y + 12 + i * 12), ln, font=text_f, fill=INK_C)
        x += col
    hline(dc, 172)


def _scales_art(dc, ix, iy):
    """Lead 1 art: scales of justice on a dark panel — the verdict."""
    dc.rectangle([ix, iy, ix + 150, iy + 82], fill=(24, 48, 88))
    cx = ix + 75
    dc.line([cx, iy + 12, cx, iy + 62], fill=WHITE, width=3)
    dc.line([cx - 52, iy + 18, cx + 52, iy + 18], fill=WHITE, width=3)
    dc.line([cx, iy + 8, cx, iy + 12], fill=WHITE, width=3)
    for sgn in (-1, 1):
        px = cx + sgn * 52
        dc.line([px, iy + 18, px - 14, iy + 46], fill=WHITE, width=2)
        dc.line([px, iy + 18, px + 14, iy + 46], fill=WHITE, width=2)
        dc.arc([px - 14, iy + 38, px + 14, iy + 62], 0, 180, fill=WHITE,
               width=2)
    dc.line([cx - 26, iy + 62, cx + 26, iy + 62], fill=WHITE, width=3)
    dc.text((ix + 8, iy + 66), "LIFE SENTENCES",
            font=load_font("bold", 12), fill=(255, 220, 100))


def _leads(dc):
    y = 178
    first = STORIES[0]
    dc.rectangle([MARGIN, y, 512, y + 122], outline=INK_C, width=2)
    dc.rectangle([MARGIN, y, 512, y + 26], fill=DARK_CRIMSON)
    dc.text((24, y + 4), "1  " + first["head"], font=load_font("bold", 16),
            fill=WHITE)
    body = load_font("sans", 12)
    for i, ln in enumerate(split_lines(dc, first["deck"], body, 300)):
        dc.text((24, y + 34 + i * 15), ln, font=body, fill=INK_C)
    dc.text((24, y + 34 + 4 * 15),
            "%s  |  %s  |  %s" % (first["region"], first["tag"], first["src"]),
            font=load_font("bold", 10), fill=GREY_C)
    _scales_art(dc, 340, y + 32)
    ly = y
    for s in STORIES[1:3]:
        dc.rectangle([520, ly, CANVAS_W - MARGIN, ly + 57], outline=RULE_C,
                     width=1)
        dc.rectangle([520, ly, 548, ly + 57], fill=DEEP_BLUE)
        num_f = load_font("bold", 16)
        n_txt = str(s["n"])
        dc.text((534 - dc.textlength(n_txt, font=num_f) / 2, ly + 18),
                n_txt, font=num_f, fill=WHITE)
        glyph(dc, 556, ly + 9, 38, s["glyph"],
              FIELD_PAINT.get(s["field"], DEEP_BLUE))
        head_f = load_font("bold", 13)
        dc.text((602, ly + 5),
                clip_text(dc, s["head"], head_f, CANVAS_W - MARGIN - 602),
                font=head_f, fill=INK_C)
        sum_f = load_font("sans", 11)
        for i, ln in enumerate(split_lines(dc, s["deck"], sum_f,
                                           CANVAS_W - MARGIN - 602)[:1]):
            dc.text((602, ly + 22 + i * 13), ln, font=sum_f, fill=INK_C)
        dc.text((602, ly + 44),
                "%s  |  %s  |  %s" % (s["region"], s["tag"], s["src"]),
                font=load_font("bold", 9), fill=GREY_C)
        ly += 65
    hline(dc, 306)


def _story_grid(dc):
    head_f = load_font("bold", 11)
    sum_f = load_font("sans", 10)
    tag_f = load_font("bold", 9)
    cell_w, cell_h = 325, 58
    for idx, s in enumerate(STORIES[3:]):
        col, row = idx % 3, idx // 3
        cx = MARGIN + col * (cell_w + 8)
        cy = 314 + row * (cell_h + 4)
        dc.rectangle([cx, cy, cx + cell_w, cy + cell_h], outline=RULE_C,
                     width=1)
        dc.ellipse([cx + 6, cy + 6, cx + 26, cy + 26], fill=OCHRE)
        num_f = load_font("bold", 11)
        n_txt = str(s["n"])
        dc.text((cx + 16 - dc.textlength(n_txt, font=num_f) / 2, cy + 10),
                n_txt, font=num_f, fill=WHITE)
        glyph(dc, cx + 32, cy + 6, 28, s["glyph"],
              FIELD_PAINT.get(s["field"], DEEP_BLUE))
        tx = cx + 66
        dc.text((tx, cy + 4),
                clip_text(dc, s["head"], head_f, cell_w - 72),
                font=head_f, fill=INK_C)
        for i, ln in enumerate(split_lines(dc, s["deck"], sum_f,
                                           cell_w - 72)[:2]):
            dc.text((tx, cy + 20 + i * 12), ln, font=sum_f, fill=INK_C)
        dc.text((tx, cy + 46),
                "%s  |  %s  |  %s" % (s["region"], s["tag"], s["src"]),
                font=tag_f, fill=GREY_C)
    hline(dc, 564)


def _map_and_datecheck(dc):
    y = 572
    sec_f = load_font("bold", 11)
    dc.text((MARGIN, y), "WHERE IT HAPPENED \u2014 15 PINNED STORIES",
            font=sec_f, fill=DEEP_BLUE)
    dc.rectangle([MARGIN, y + 16, 508, y + 176], outline=RULE_C, width=1)
    pins = [(s["n"], s["lon"], s["lat"]) for s in STORIES]
    dotted_map(dc, 20, y + 20, 484, 148, pins)
    dc.rectangle([516, y, CANVAS_W - MARGIN, y + 176], outline=DARK_CRIMSON,
                 width=2)
    dc.rectangle([516, y, CANVAS_W - MARGIN, y + 18], fill=DARK_CRIMSON)
    dc.text((524, y + 3), "DATE CHECK \u2014 WHAT WE LEFT OUT, AND WHY",
            font=sec_f, fill=WHITE)
    body_f = load_font("sans", 9)
    head_f = load_font("bold", 9)
    dy = y + 21
    dc.text((524, dy), "TODAY 4 DEC:", font=head_f, fill=LEAF)
    dc.text((604, dy), "26 stories, first reported up to ~08:30 UTC.",
            font=body_f, fill=INK_C)
    dy += 11
    dc.text((524, dy), "LEFT OUT \u2014 3 DEC:", font=head_f,
            fill=DARK_CRIMSON)
    dy += 10
    half = (len(LEFT_OUT) + 1) // 2
    for i, item in enumerate(LEFT_OUT):
        col_x = 524 if i < half else 770
        row_y = dy + (i % half) * 10
        dc.text((col_x, row_y), "\u2022 " + clip_text(dc, item, body_f, 236),
                font=body_f, fill=INK_C)
    dy += half * 10 + 2
    dc.text((524, dy), "…and 20 more first reported 1\u20133 Dec.",
            font=body_f, fill=INK_C)
    dy += 11
    dc.text((524, dy), "NOT YET \u2014 LATER TODAY +:", font=head_f,
            fill=DEEP_BLUE)
    dy += 10
    for item in NOT_YET:
        dc.text((524, dy), "\u2022 " + clip_text(dc, item, body_f, 470),
                font=body_f, fill=INK_C)
        dy += 10
    hline(dc, 754)


def _also_on(dc):
    y = 760
    dc.text((MARGIN, y),
            "ALSO ON FRIDAY 4 DECEMBER \u2014 11 MORE STORIES",
            font=load_font("bold", 11), fill=DEEP_BLUE)
    item_f = load_font("sans", 11)
    num_f = load_font("bold", 11)
    rows = 4
    for idx, (n, text, _field) in enumerate(ALSO_ON):
        col, row = idx // rows, idx % rows
        ax = MARGIN + col * 333
        ay = y + 18 + row * 26
        dc.text((ax, ay), "%d." % n, font=num_f, fill=CRIMSON)
        dc.text((ax + 28, ay), clip_text(dc, text, item_f, 333 - 30),
                font=item_f, fill=INK_C)
    hline(dc, 886)


def _stats(dc, regions, fields, total):
    y = 892
    lab_f = load_font("bold", 11)
    dc.text((MARGIN, y), "BY REGION", font=lab_f, fill=DEEP_BLUE)
    order = ["Asia", "Americas", "Europe", "Middle East",
             "Global", "Africa", "Latin America"]
    bx = 96
    bar_w = 560
    for r in order:
        c = regions.get(r, 0)
        seg = bar_w * c / total
        if seg > 1:
            dc.rectangle([bx, y, bx + seg - 1, y + 12],
                         fill=REGION_PAINT[r])
        bx += seg
    bx = 96
    small_b = load_font("bold", 9)
    for r in order:
        c = regions.get(r, 0)
        seg = bar_w * c / total
        if seg > 34:
            lab = "%s %d" % (r, c)
            tw = dc.textlength(lab, font=small_b)
            dc.text((bx + (seg - tw) / 2, y + 1), lab, font=small_b,
                    fill=WHITE)
        bx += seg
    dc.text((668, y), "26 stories, 5 regions", font=load_font("bold", 11),
            fill=INK_C)
    dc.text((MARGIN, 908), "BY FIELD", font=small_b, fill=DEEP_BLUE)
    parts = ["%s %d" % (k, v) for k, v in sorted(
        fields.items(), key=lambda kv: (-kv[1], kv[0]))]
    small = load_font("sans", 9)
    dc.text((96, 908), ", ".join(parts[:10]), font=small, fill=INK_C)
    dc.text((96, 919), ", ".join(parts[10:]), font=small, fill=INK_C)


def _numbers_and_footer(dc):
    y = 934
    hline(dc, y)
    dc.text((MARGIN, y + 3), "THE DAY IN NUMBERS",
            font=load_font("bold", 11), fill=CRIMSON)
    num_f = load_font("bold", 12)
    lab_f = load_font("sans", 9)
    for i, (num, lab) in enumerate(DAY_NUMBERS):
        col, row = i % 4, i // 4
        nx = MARGIN + col * 250
        ny = y + 18 + row * 17
        dc.text((nx, ny), num, font=num_f, fill=DARK_CRIMSON)
        nw = dc.textlength(num + " ", font=num_f)
        dc.text((nx + nw, ny + 2), clip_text(dc, lab, lab_f, 250 - nw - 4),
                font=lab_f, fill=INK_C)
    y = 988
    hline(dc, y)
    foot_f = load_font("sans", 9)
    foot_b = load_font("bold", 9)
    dc.text((MARGIN, y + 4),
            "HOW SURE:  CONFIRMED - verified by two outlets or an official "
            "record   REPORTED - one reputable outlet   OFFICIAL - "
            "government / court / agency   FORECAST - scheduled, not yet "
            "happened",
            font=foot_b, fill=INK_C)
    dc.text((MARGIN, y + 15), "Sources: " + SOURCE_LINE, font=foot_f,
            fill=GREY_C)


def build_page(path):
    """Draw the whole front page and save it as a JPEG."""
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (CANVAS_W, CANVAS_H), PAPER_TONE)
    dc = ImageDraw.Draw(img)
    regions, fields = _tally()
    total = len(STORIES) + len(ALSO_ON)
    _masthead(dc, total, len(regions), len(fields))
    _timeline(dc)
    _leads(dc)
    _story_grid(dc)
    _map_and_datecheck(dc)
    _also_on(dc)
    _stats(dc, regions, fields, total)
    _numbers_and_footer(dc)
    img.save(path, "JPEG", quality=88, optimize=True)
    return path


# Backwards-friendly alias used by the entrypoint.
render = build_page
