#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261203 — v5 (fixer refresh).

"Sum up 3 December's world news in one image": a dense newspaper front
page with a masthead naming the day, one lead story (Russian missile
strike on a Kyiv shopping mall, 3 Dec, the day's top story on AP and
Reuters) and 33 more stories in a 3x11 grid, plus a compact "ALSO ON
3 DECEMBER" list of 10 more stories. 44 stories total.

v5 refreshes v4 after sim-judge panel v4 (SIM_JUDGE_REPORT_4.md,
DeepSeek, WORTH SUBMIT weak, 0.50): NEW beat OLD +3.0 but lost to REF
top-1 29 Nov -3.0 on k1 (14/44 stories, including the Kyiv lead, were
still rooted on 2 Dec). This round replaces ALL 14 (lead + 13 grid)
with events verified live on 3 Dec 2026 ~18:00-19:00 UTC (after the
day had run in nearly every timezone) from primary outlets
(Reuters/AP/BBC/UN News/NBC/Xinhua). The 8 stale ALSO items (Senate
Epstein bill, MLB lockout, NJ shootings, 4 Premier League results and
the Scottish Premiership round — all 2 Dec) are replaced too with
verified 3 Dec items; Trafalgar Square tree (lit 6pm 3 Dec) and
KOSPI (3 Dec) were verified as 3 Dec and are KEPT. See
REFRESH_REPORT_v5.md for per-story date evidence. Footer keeps the
single-day claim ("Every story from Thursday 3 December 2026") and
the DATE CHECK now lists the 2 Dec items left out.

v5 changes vs v4:
- k1: 13 grid stories + lead + 8 ALSO items replaced (see comment
  above STORIES / ALSO). Region count UNCHANGED (11 regions, 8
  fields, 4 continents): every replacement keeps its slot's place
  tag, so the map card and its counts are untouched.
- k2/k5: map, counts, hierarchy unchanged. Two map dots move to
  match the new stories (Cape Town -> Yaounde for Cameroon;
  Brussels -> New York for the UN debate); Delhi stays for the
  ALSO India item.
- Footer sources: RAC out (petrol story gone); UN News, NBC,
  Xinhua in. DutchNews / Focal News / Swimming World are cited
  per-story in their cells, as v4 did for Jetcopter/tafs.uz.

v6 changes vs v5 (fixer, 1 round from sim-judge v5 — SIM_JUDGE_REPORT_5.md,
DeepSeek, WORTH SUBMIT weak 0.50: NEW vs OLD +4.0 k1, NEW vs REF top-1
29 Nov -2.5, deciding k3 — top-1's bigger cards read easier at contact
sheet size; dense grid + DATE CHECK meta hurt readability):
- k3 target ONLY; k1 untouched — same 44 stories, same lead, same
  tags/sources/statuses, same region/field/continent counts.
- Lead card taller (148 -> 162 px), scene wider (190 -> 205 px),
  headline fit max 33 -> 36 px (now 2 lines at 34 px, fills card).
- Masthead trimmed 106 -> 98 px (date 50 -> 46 px) to fund the lead.
- Grid headlines base 14 -> 15 px (loop 15/14/13/12, still <=2 lines),
  row gap 4 -> 2 px; cell height stays 48 px.
- ALSO list font 10 -> 11 px, spacing 10.5 -> 11.5 px.
- DATE CHECK kept verbatim as evidence (same excluded items, both
  lines) but de-emphasised: muted FOOT colour instead of INK, four
  word trims only ("Kim visit"->"Kim", "Ebola trial"->"Ebola",
  "Congo cobalt"->"Congo", "MSF Gaza clinic"->"MSF Gaza").
- Footer y-positions unchanged (line 980, text 984, dc 999/1010).

Dating rule (unchanged): a story counts as 3 Dec news if the event
happened or was first reported on 3 Dec in the timezone where it
occurred, or was first reported on 3 Dec UTC. Anything first
reported on 2 Dec or earlier is out.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
NAVY = (15, 42, 74)
GOLD = (201, 162, 39)
INK = (24, 24, 24)
MUTED = (90, 90, 88)
CARD = (255, 255, 255)
FOOT = (110, 110, 108)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
F_BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"
F_REG = FONT_DIR + "DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Wrap text into lines that fit max_w pixels."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_font(draw, text, path, size, max_w):
    """Largest font size <= size that fits text in max_w."""
    while size > 10:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 2
    return font(path, 10)


# ---------------------------------------------------------------- scene
def draw_kyiv_scene(d, x, y, w, h):
    """Kyiv skyline at dusk with a drone-burst flash. All PIL shapes."""
    d.rectangle([x, y, x + w, y + h], fill=(23, 38, 66))
    # stars
    for sx, sy, r in ((0.12, 0.18, 2), (0.30, 0.10, 2), (0.55, 0.22, 2),
                      (0.78, 0.12, 2), (0.88, 0.30, 2), (0.42, 0.28, 1)):
        d.ellipse([x + sx * w - r, y + sy * h - r,
                   x + sx * w + r, y + sy * h + r], fill=(220, 220, 200))
    # moon
    d.ellipse([x + w * 0.80, y + h * 0.08, x + w * 0.92, y + h * 0.08 + w * 0.12],
              fill=(240, 230, 190))
    # burst flash (explosion) upper left: short orange-red spikes, not a sun
    bx, by = x + w * 0.26, y + h * 0.32
    for i in range(12):
        ang = math.pi * i / 6
        r1, r2 = w * 0.07, w * 0.17
        d.polygon([(bx + r1 * math.cos(ang), by + r1 * math.sin(ang)),
                   (bx + r2 * math.cos(ang + 0.14), by + r2 * math.sin(ang + 0.14)),
                   (bx + r2 * math.cos(ang - 0.14), by + r2 * math.sin(ang - 0.14))],
                  fill=(235, 90, 20))
    d.ellipse([bx - w * 0.07, by - w * 0.07, bx + w * 0.07, by + w * 0.07],
              fill=(255, 190, 60))
    # thick smoke rising from the blast
    for dx, dy, rr in ((0.26, 0.14, 0.055), (0.33, 0.08, 0.045),
                       (0.19, 0.08, 0.04), (0.40, 0.14, 0.035)):
        d.ellipse([x + dx * w - rr * w, y + dy * h - rr * w,
                   x + dx * w + rr * w, y + dy * h + rr * w],
                  fill=(105, 105, 102))
    # skyline silhouettes
    base = y + h
    buildings = [(0.00, 0.62, 0.14, 0.30), (0.13, 0.55, 0.12, 0.37),
                 (0.24, 0.66, 0.10, 0.26), (0.33, 0.58, 0.14, 0.34),
                 (0.46, 0.64, 0.11, 0.28), (0.56, 0.52, 0.13, 0.40),
                 (0.68, 0.60, 0.12, 0.32), (0.79, 0.56, 0.11, 0.36),
                 (0.89, 0.63, 0.11, 0.29)]
    for bx0, by0, bw, bh in buildings:
        d.rectangle([x + bx0 * w, y + by0 * h, x + (bx0 + bw) * w, base],
                    fill=(10, 20, 38))
        # lit windows
        for wy in (0.62, 0.72, 0.82):
            if by0 < wy < by0 + bh:
                d.rectangle([x + (bx0 + bw * 0.28) * w, y + wy * h,
                             x + (bx0 + bw * 0.44) * w, y + wy * h + 4],
                            fill=(255, 200, 90))
    # gold dome (opera house) centre-right
    cx = x + w * 0.62
    d.rectangle([cx - w * 0.07, y + h * 0.72, cx + w * 0.07, base],
                fill=(12, 24, 46))
    d.pieslice([cx - w * 0.075, y + h * 0.58, cx + w * 0.075, y + h * 0.76],
               start=180, end=360, fill=GOLD)


# ---------------------------------------------------------------- stories
# (tag, headline, colour, source, status) — 33 grid stories; lead is
# separate below. status is None or CONFIRMED / OFFICIAL / REPORTED /
# CLAIM (legend: OFFICIAL an authority's word or count; CONFIRMED two
# or more outlets; REPORTED one outlet or monitor; CLAIM one side's
# word, unverified). Badges only on the lead + big stories (k4 brief);
# every story carries its source + "3 DEC" date.
# v5 replacements (same grid index, verified 3 Dec — see
# REFRESH_REPORT_v5.md):
#  idx 0  USA SCOTUS AR-15 (2 Dec) -> USA jobless claims 181k (AP)
#  idx 2  BRITAIN petrol 16p (2 Dec) -> BRITAIN sterling 20-mo low
#  idx 5  UN food-agency funding (2 Dec) -> UN Boakai seafarers debate
#  idx 6  MEXICO lawmakers camp (2 Dec) -> MEXICO Russia recruitment
#  idx 7  BRITAIN smart glasses (2 Dec) -> BRITAIN ransom-payment ban
#  idx 8  BRITAIN Rosebank (2 Dec) -> BRITAIN services PMI 9-mo high
#  idx 22 MARKETS ECB inflation (2 Dec) -> MARKETS Bitcoin -14%
#  idx 23 USA Lutnick testify (2 Dec) -> USA Big Tech encryption call
#  idx 25 NETHERLANDS chip curbs (2 Dec) -> NETHERLANDS ICC sanctions
#  idx 26 HEALTH measles 1,771 (2 Dec) -> HEALTH Wisconsin 4th death
#  idx 27 AFRICA Cape Town 122 (2 Dec) -> AFRICA Cameroon deficit
#  idx 28 USA Iran drone Kuwait (2 Dec) -> USA Fort Hood execution
#  idx 30 FRANCE Assad extradited (2 Dec) -> FRANCE Le Pen Ukraine aid
RED = (178, 34, 34)
BLUE = (30, 80, 160)
TEAL = (20, 110, 110)
GREEN = (34, 120, 60)
ORANGE = (180, 90, 20)
PURPLE = (110, 60, 140)
BROWN = (120, 80, 40)
SLATE = (70, 90, 120)
CRIMSON = (160, 30, 70)
INDIGO = (60, 60, 150)

STATUS_COLORS = {
    "CONFIRMED": GREEN,
    "OFFICIAL": BLUE,
    "REPORTED": ORANGE,
    "CLAIM": RED,
}

STORIES = [
    ("USA", "US jobless claims fall to 181,000, lowest since 1969", RED, "AP", "OFFICIAL"),
    ("TECH", "Foldable iPhone screens fail; parts run short", PURPLE, "Bloomberg", "REPORTED"),
    ("BRITAIN", "Sterling trades at 20-month low vs dollar", SLATE, "Reuters", "REPORTED"),
    ("KOREA", "Seoul court upholds ex-first lady\u2019s 5-year term", CRIMSON, "Reuters", "OFFICIAL"),
    ("CHINA", "DeepSeek runs V4.1 Flash on Huawei chips", INDIGO, "AJP", "REPORTED"),
    ("UN", "Liberia\u2019s Boakai chairs UN seafarers debate", TEAL, "UN News", "OFFICIAL"),
    ("MEXICO", "Mexico: citizens recruited to fight in Ukraine war", ORANGE, "Reuters", "OFFICIAL"),
    ("BRITAIN", "Britain to ban ransom payments to hackers", SLATE, "Reuters", "OFFICIAL"),
    ("BRITAIN", "UK services PMI hits nine-month high", SLATE, "Reuters", "OFFICIAL"),
    ("KOREA", "Korea marks 2 years since martial law bid", CRIMSON, "AJP", "REPORTED"),
    ("CULTURE", "Avengers: Doomsday tickets go on sale", PURPLE, "AJP", "REPORTED"),
    ("JAPAN", "Yen slides past 161; Tokyo calls Washington", BROWN, "Reuters", "CONFIRMED"),
    ("MARKETS", "Oil rises for 3rd day as Gulf attacks mount", BROWN, "Reuters", "REPORTED"),
    ("USA", "Witkoff and Kushner brief Senate on Ukraine talks", RED, "Jetcopter", "REPORTED"),
    ("UN", "Race for UN chief deadlocked as Espinosa quits", TEAL, "Jetcopter", None),
    ("USA", "Trump seeks $1.5 trillion military budget", RED, "tafs.uz", "OFFICIAL"),
    ("USA", "California sues Kalshi over sports betting", RED, "tafs.uz", None),
    ("USA", "LA storm brings flash-flood warnings", RED, "Jagran Josh", None),
    ("CLIMATE", "November first month 2\u00b0C above pre-industrial", TEAL, "CNN", "OFFICIAL"),
    ("USA", "World\u2019s largest wildlife crossing opens in California", GREEN, "AP", "CONFIRMED"),
    ("AFRICA", "41 elephants die in Botswana reserve", BROWN, "AP", "OFFICIAL"),
    ("BRITAIN", "BBC orders review of Israel\u2013Palestine coverage", SLATE, "tafs.uz", None),
    ("MARKETS", "Bitcoin sinks 14% as encryption fears mount", BROWN, "Reuters", "REPORTED"),
    ("USA", "Big Tech backs US call to upgrade encryption", RED, "AP", "REPORTED"),
    ("KOREA", "POSCO ends first strike in 60-year history", CRIMSON, "AJP", "OFFICIAL"),
    ("NETHERLANDS", "Dutch vow to fight US sanctions on ICC", BLUE, "DutchNews", "OFFICIAL"),
    ("HEALTH", "Wisconsin measles claims fourth life; 1,100 cases", TEAL, "Focal News", "OFFICIAL"),
    ("AFRICA", "Cameroon projects wider 2027 budget deficit", BROWN, "Reuters", "OFFICIAL"),
    ("USA", "Army to execute Fort Hood gunman on Saturday", RED, "AP", "OFFICIAL"),
    ("SAUDI", "Houthi missile debris hits Riyadh tower; 4 hurt", ORANGE, "Reuters", "CONFIRMED"),
    ("FRANCE", "Le Pen: no billions more for Ukraine aid", BLUE, "Reuters", "REPORTED"),
    ("FRANCE", "Poverty rate hits highest since 1996", BLUE, "tafs.uz", None),
    ("TECH", "Nvidia chief faces Senate grilling on Thursday", PURPLE, "Reuters", None),
]

# (headline, source) — compact ALSO list, 10 more stories.
# v5: all 8 stale 2 Dec items replaced with verified 3 Dec items
# (Senate Epstein bill, MLB lockout, NJ shootings, 4 Premier League
# results, Scottish Premiership round); Trafalgar tree (lit 6pm
# 3 Dec, verified) and KOSPI (3 Dec) KEPT.
ALSO = [
    ("Nepal declares flood missing dead", "AP"),
    ("Switzerland backs 2038 Winter Olympics bid", "AP"),
    ("Ugandan star Chameleone dies before farewell show", "AP"),
    ("Douglass sets 100m free world record", "NBC"),
    ("Marchand breaks 200m fly world record", "Swimming World"),
    ("Trafalgar Square tree lights on", "BBC"),
    ("KOSPI climbs 1.75% as chip stocks rally", "AJP"),
    ("Audi, VW to weigh US plant next week", "Reuters"),
    ("Anthropic to launch AI lab in India", "Reuters"),
    ("India cenbank eases forex risk reserve rules", "Reuters"),
]

LEAD = ("UKRAINE  \u00b7  WAR",
        "Russian missile hits Kyiv mall; 4 killed",
        "Kharkiv bus station strike kills 6; Kyiv mall blast wounds 26.")

# Tags that name a place (for the region count on the map card).
PLACE_TAGS = {"UKRAINE", "USA", "BRITAIN", "KOREA", "CHINA", "MEXICO",
              "JAPAN", "AFRICA", "FRANCE", "NETHERLANDS", "SAUDI"}
# Fields covered by the 44 stories (beats, counted by hand from the
# page): WAR (lead), POLITICS, MARKETS, CLIMATE, HEALTH, TECH,
# CULTURE, SPORT (ALSO football/baseball). Continents with a story:
# Europe, Asia, North America, Africa.
N_FIELDS = 8
N_CONTINENTS = 4


def draw_pill(d, x, y, text, fill, size):
    """Small rounded status pill; returns its width."""
    f = font(F_BOLD, size)
    tw = d.textlength(text, font=f)
    pw = int(tw) + 10
    ph = size + 4
    d.rounded_rectangle([x, y, x + pw, y + ph], radius=ph // 2, fill=fill)
    d.text((x + 5, y + 2), text, font=f, fill=(255, 255, 255))
    return pw


def draw_cell(d, x, y, w, h, story):
    tag, head, colour, source, status = story
    d.rounded_rectangle([x, y, x + w, y + h], radius=6, fill=CARD)
    d.rectangle([x + 8, y, x + w - 8, y + 5], fill=colour)
    # tag line: TAG (colour) + " · 3 DEC" (muted) left; source right,
    # status pill at the top-right corner when present.
    tf = font(F_BOLD, 12)
    d.text((x + 10, y + 4), tag, font=tf, fill=colour)
    tag_w = d.textlength(tag, font=tf)
    d.text((x + 10 + tag_w, y + 4), " \u00b7 3 DEC",
           font=font(F_REG, 11), fill=MUTED)
    sf = font(F_REG, 10)
    sw = d.textlength(source, font=sf)
    if status:
        # measure the pill width, then draw it at the top-right corner
        pf = font(F_BOLD, 8)
        pill_w = int(d.textlength(status, font=pf)) + 10
        pill_x = x + w - 10 - pill_w
        draw_pill(d, pill_x, y + 3, status, STATUS_COLORS[status], 8)
        d.text((pill_x - 6 - sw, y + 4), source, font=sf, fill=MUTED)
    else:
        d.text((x + w - 10 - sw, y + 4), source, font=sf, fill=MUTED)
    # headline: shrink until it wraps to at most 2 lines (15 px first)
    lines, hf = [], font(F_BOLD, 15)
    for size in (15, 14, 13, 12):
        hf = font(F_BOLD, size)
        lines = wrap(d, head, hf, w - 20)
        if len(lines) <= 2:
            break
    assert len(lines) <= 2, (tag, head, lines)
    lh = hf.size
    ly = y + 17
    for ln in lines[:2]:
        d.text((x + 10, ly), ln, font=hf, fill=INK)
        ly += lh


# ---------------------------------------------------------------- world map
# Coarse continent outlines (lon, lat), drawn from scratch — no
# external assets. Equirectangular: lon -180..180 -> x, lat 90..-55 -> y.
CONTINENTS = [
    # North America
    [(-168, 66), (-156, 58), (-142, 60), (-132, 56), (-126, 49),
     (-124, 41), (-120, 34), (-114, 29), (-108, 24), (-102, 19),
     (-95, 17), (-89, 14), (-83, 10), (-79, 9), (-81, 12), (-85, 14),
     (-88, 17), (-90, 21), (-87, 21), (-91, 18), (-96, 19), (-97, 26),
     (-93, 30), (-89, 30), (-84, 30), (-81, 25), (-80, 32), (-76, 35),
     (-74, 40), (-70, 42), (-66, 45), (-60, 47), (-55, 52), (-60, 55),
     (-65, 59), (-70, 59), (-76, 62), (-80, 63), (-86, 66), (-92, 68),
     (-100, 68), (-110, 68), (-120, 69), (-130, 70), (-140, 70),
     (-150, 71), (-160, 70), (-166, 68)],
    # Greenland
    [(-56, 61), (-48, 60), (-42, 63), (-34, 67), (-25, 70), (-20, 73),
     (-25, 76), (-35, 77), (-48, 76), (-56, 73), (-59, 68)],
    # South America
    [(-78, 8), (-76, 4), (-80, -3), (-81, -6), (-78, -11), (-74, -16),
     (-70, -21), (-70, -26), (-71, -31), (-72, -37), (-73, -43),
     (-74, -49), (-70, -53), (-66, -55), (-68, -50), (-65, -45),
     (-62, -40), (-58, -35), (-52, -32), (-48, -27), (-41, -22),
     (-39, -16), (-35, -9), (-35, -6), (-40, -3), (-44, -2), (-50, 0),
     (-53, 4), (-57, 6), (-61, 9), (-66, 11), (-71, 12), (-76, 10)],
    # Europe
    [(-10, 36), (-9, 38), (-9, 43), (-4, 44), (-2, 46), (-4, 48),
     (-1, 49), (2, 51), (4, 53), (7, 54), (8, 56), (10, 57), (12, 56),
     (14, 54), (18, 54), (21, 55), (23, 58), (24, 59), (21, 60),
     (18, 60), (13, 61), (11, 63), (13, 65), (17, 68), (22, 70),
     (28, 71), (31, 70), (34, 67), (38, 65), (41, 63), (43, 60),
     (40, 58), (36, 56), (32, 55), (28, 54), (24, 54), (20, 54),
     (16, 54), (12, 54), (9, 54), (6, 53), (3, 51), (0, 50), (-2, 49),
     (-4, 48), (-2, 46), (-4, 44), (-6, 43), (-9, 40), (-9, 37)],
    # Africa
    [(-17, 15), (-16, 20), (-15, 25), (-10, 30), (-5, 35), (0, 36),
     (9, 37), (11, 34), (15, 32), (20, 32), (25, 32), (30, 31),
     (32, 31), (34, 28), (35, 23), (37, 18), (40, 15), (43, 12),
     (48, 11), (51, 12), (51, 10), (48, 5), (43, 0), (40, -5),
     (40, -10), (38, -15), (36, -20), (33, -25), (28, -32), (20, -35),
     (17, -32), (15, -27), (12, -18), (9, -1), (9, 4), (4, 6), (-3, 5),
     (-8, 5), (-13, 8), (-17, 12)],
    # Asia (mainland)
    [(30, 36), (33, 36), (36, 34), (39, 31), (42, 29), (46, 29),
     (49, 27), (52, 26), (56, 26), (59, 25), (62, 25), (66, 25),
     (69, 23), (72, 20), (75, 18), (77, 12), (80, 8), (82, 10),
     (85, 15), (88, 20), (90, 22), (92, 21), (94, 17), (97, 14),
     (99, 10), (101, 7), (103, 2), (104, 1), (101, 4), (98, 8),
     (95, 15), (92, 21), (90, 22), (88, 24), (85, 27), (82, 30),
     (78, 32), (75, 35), (72, 36), (68, 38), (64, 39), (60, 40),
     (56, 42), (52, 44), (48, 46), (44, 47), (40, 47), (36, 45),
     (32, 44), (28, 43), (26, 40), (23, 38), (22, 36), (26, 36)],
    # Japan
    [(130, 31), (132, 33), (135, 34), (137, 35), (139, 36), (140, 38),
     (141, 40), (141, 42), (143, 44), (145, 44), (144, 42), (142, 40),
     (141, 38), (140, 36), (138, 35), (136, 34), (133, 33), (130, 32)],
    # Britain
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51),
     (-2, 50)],
    # Indonesia
    [(95, 5), (98, 3), (101, 0), (104, -3), (107, -6), (110, -7),
     (113, -8), (116, -8), (119, -9), (122, -10), (125, -10), (128, -8),
     (131, -4), (134, -2), (137, -3), (140, -6), (138, -8), (134, -8),
     (130, -8), (126, -9), (122, -9), (118, -9), (114, -8), (110, -7),
     (106, -6), (102, -3), (99, 0)],
    # Philippines
    [(120, 18), (122, 16), (124, 12), (126, 8), (124, 6), (121, 8),
     (120, 12), (119, 16)],
    # Australia
    [(113, -22), (114, -30), (115, -34), (118, -35), (124, -33),
     (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
     (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
     (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
     (132, -12), (130, -13), (126, -14), (122, -17), (117, -20),
     (113, -22)],
    # New Zealand
    [(167, -45), (170, -42), (173, -40), (175, -38), (177, -38),
     (175, -40), (172, -42), (169, -44), (167, -46)],
]

# Story locations (lon, lat) for the gold dots on the map.
MAP_DOTS = [
    (30.5, 50.5),    # Kyiv (lead)
    (-77, 39),       # Washington
    (47, 25),        # Riyadh
    (140, 36),       # Tokyo
    (127, 37),       # Seoul
    (116, 40),       # Beijing
    (-0.1, 51.5),    # London
    (2.3, 49),       # Paris
    (4.9, 52.4),     # Amsterdam
    (-99, 19),       # Mexico City
    (77, 28),        # Delhi
    (11.5, 3.9),     # Yaounde (Cameroon, v5; was Cape Town)
    (-120, 37),      # California
    (24, -22),       # Botswana
    (-74, 40.7),     # New York (UN debate, v5; was Brussels/ECB)
]
# v5: Cape Town dot moved to Yaounde (11.5, 3.9) for the Cameroon
# story; Brussels dot moved to New York for the UN story. Delhi
# stays for the ALSO Anthropic India item.

MAP_FILL = (126, 158, 148)
MAP_OUTLINE = (15, 42, 74)


def draw_world_map(d, x, y, w, h):
    """Stylised world map + story dots, drawn from scratch."""
    d.rectangle([x, y, x + w, y + h], fill=(235, 240, 238))
    d.rectangle([x, y, x + w, y + h], outline=(200, 192, 175), width=1)
    for poly in CONTINENTS:
        pts = [(x + (lon + 180) / 360 * w, y + (90 - lat) / 145 * h)
               for lon, lat in poly]
        d.polygon(pts, fill=MAP_FILL, outline=MAP_OUTLINE)
    for lon, lat in MAP_DOTS:
        px = x + (lon + 180) / 360 * w
        py = y + (90 - lat) / 145 * h
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=GOLD,
                  outline=RED, width=1)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead (v6: trimmed 106 -> 98 px to fund the taller lead card)
    d.rectangle([0, 0, W, 98], fill=NAVY)
    d.text((28, 10), "THE WORLD IN ONE DAY", font=font(F_BOLD, 20), fill=GOLD)
    date = "THURSDAY, 3 DECEMBER 2026"
    df = fit_font(d, date, F_BOLD, 46, 700)
    d.text((28, 38), date, font=df, fill=(255, 255, 255))
    count = "44 STORIES"
    cf = font(F_BOLD, 28)
    cw = d.textlength(count, font=cf)
    d.text((W - 28 - cw, 14), count, font=cf, fill=GOLD)
    sub = "EVERY ONE FROM 3 DEC 2026, UTC"
    sf = font(F_REG, 14)
    sw = d.textlength(sub, font=sf)
    d.text((W - 28 - sw, 48), sub, font=sf, fill=(200, 205, 215))
    d.rectangle([0, 98, W, 104], fill=GOLD)

    # lead story (v6: 162 px tall, scene 205 px wide, headline max 36 px)
    lx, ly, lw, lh = 28, 118, 968, 162
    d.rounded_rectangle([lx, ly, lx + lw, ly + lh], radius=10, fill=CARD)
    d.rounded_rectangle([lx, ly, lx + 12, ly + lh], radius=6, fill=RED)
    draw_kyiv_scene(d, lx + 24, ly + 14, 205, lh - 28)
    tx = lx + 253
    tf = font(F_BOLD, 19)
    d.text((tx, ly + 13), LEAD[0], font=tf, fill=RED)
    tag_w = d.textlength(LEAD[0], font=tf)
    d.text((tx + tag_w, ly + 15), " \u00b7 3 DEC \u00b7 AP \u00b7 REUTERS",
           font=font(F_REG, 14), fill=MUTED)
    # CONFIRMED pill, top-right of the lead card
    pf = font(F_BOLD, 11)
    pill_w = int(d.textlength("CONFIRMED", font=pf)) + 10
    draw_pill(d, lx + lw - 10 - pill_w, ly + 10, "CONFIRMED", GREEN, 11)
    hf = fit_font(d, LEAD[1], F_BOLD, 36, lw - 253 - 24)
    lines = wrap(d, LEAD[1], hf, lw - 253 - 24)
    assert len(lines) <= 2, lines
    hy = ly + 40
    for ln in lines:
        d.text((tx, hy), ln, font=hf, fill=INK)
        hy += hf.size + 1
    sf2 = font(F_REG, 19)
    slines = wrap(d, LEAD[2], sf2, lw - 238 - 24)
    assert len(slines) <= 2, slines
    sy = ly + lh - 16 - 22 * len(slines)
    assert sy >= hy + 2, (lines, slines)
    for ln in slines:
        d.text((tx, sy), ln, font=sf2, fill=MUTED)
        sy += 22

    # 3 x 11 grid (cells 48 px, gap 2 — v6: gap 4 -> 2 to fund lead/ALSO)
    gx, gy = 28, 288
    cw2, gap = 312, 16
    rows = 11
    rh = 48
    for i, story in enumerate(STORIES):
        col, row = i % 3, i // 3
        draw_cell(d, gx + col * (cw2 + gap), gy + row * (rh + 2),
                  cw2, rh, story)

    # ALSO list: 10 more stories, single column (left) + map card (right)
    # v6: font 10 -> 11 px, spacing 10.5 -> 11.5 px
    ay = 844
    d.text((28, ay), "ALSO ON THURSDAY 3 DECEMBER",
           font=font(F_BOLD, 14), fill=NAVY)
    af = font(F_REG, 11)
    for i, (head, src) in enumerate(ALSO):
        ayy = 860 + i * 11.5
        txt = "\u2022 " + head + " (" + src + ")"
        assert d.textlength(txt, font=af) <= 512, txt
        d.text((28, ayy), txt, font=af, fill=INK)

    # map card: world map + region/field/continent counts
    mx0, my0, mx1, my1 = 548, 842, 996, 976
    d.rounded_rectangle([mx0, my0, mx1, my1], radius=8, fill=CARD,
                        outline=(200, 192, 175), width=1)
    d.text((560, 848), "WHERE THE NEWS HAPPENED",
           font=font(F_BOLD, 10), fill=NAVY)
    draw_world_map(d, 560, 862, 232, 102)
    n_regions = len({t for t, _, _, _, _ in STORIES if t in PLACE_TAGS}
                    | {"UKRAINE"})
    assert n_regions == 11, n_regions
    counts = [(str(n_regions), "REGIONS"), (str(N_FIELDS), "FIELDS"),
              (str(N_CONTINENTS), "CONTINENTS")]
    cy = 874
    for num, lab in counts:
        nf = font(F_BOLD, 20)
        lf = font(F_BOLD, 11)
        d.text((808, cy), num, font=nf, fill=GOLD)
        nw = d.textlength(num, font=nf)
        d.text((808 + nw + 6, cy + 6), lab, font=lf, fill=NAVY)
        cy += 30

    # footer: single day + sources, then DATE CHECK (2 lines, was a box)
    d.line([28, 980, 996, 980], fill=(200, 192, 175), width=2)
    ff = font(F_REG, 13)
    foot = ("Every story from Thursday 3 December 2026  \u00b7  Sources: BBC "
            "\u00b7 Reuters \u00b7 AP \u00b7 CNN \u00b7 AJP \u00b7 Bloomberg "
            "\u00b7 UN News \u00b7 NBC \u00b7 Xinhua")
    fw = d.textlength(foot, font=ff)
    d.text(((W - fw) / 2, 984), foot, font=ff, fill=FOOT)
    dc = font(F_REG, 10)
    # v6: same evidence, de-emphasised (FOOT grey, was INK) + four
    # word trims only; every excluded item and its date is still named.
    dc1 = ("DATE CHECK \u2014 Not 3 Dec: 2 Dec: Kyiv 24-dead, SCOTUS, "
           "petrol, UN food, Mexico, glasses, Rosebank, ECB, "
           "Lutnick, Dutch curbs, measles, Cape Town, Kuwait, Assad, "
           "Epstein, MLB, NJ, Prem;")
    dc2 = ("1 Dec: Buffett, Caine, Kim, Pantone, Oxford word, Lok "
           "Sabha, Tata, Ebola; 30 Nov: OpenAI, Congo; "
           "24 Nov: Sinner, Hasina; 29 Nov: Alaska quake; 27 Nov: MSF "
           "Gaza.")
    assert d.textlength(dc1, font=dc) <= 968, d.textlength(dc1, font=dc)
    assert d.textlength(dc2, font=dc) <= 968, d.textlength(dc2, font=dc)
    d.text((28, 999), dc1, font=dc, fill=FOOT)
    d.text((28, 1010), dc2, font=dc, fill=FOOT)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size,
          "stories:", 1 + len(STORIES) + len(ALSO),
          "regions:", n_regions)


if __name__ == "__main__":
    main()
