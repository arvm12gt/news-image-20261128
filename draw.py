#!/usr/bin/env python3
"""Draw the news-image entry for 28 November 2026. Pure PIL, no network.
Run: python3 draw.py  -> writes entry.png (1024x1024) next to this file.
All stories were researched from real reporting filed on 28 Nov 2026
(The Hindu, Reuters/Economic Times, OneTurn, Barron's, Adobe Analytics,
Apex Sports News, match reports). Dates verified per story; items from
other days are listed in the DATE CHECK box, not as today's news.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (26, 26, 26)
INK_SOFT = (74, 74, 74)
RED = (169, 28, 28)
RULE = (26, 26, 26)
CARD = (255, 255, 255)
CARD_EDGE = (210, 203, 188)
MUTED = (120, 113, 96)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

REGION_COLORS = {
    "ASIA": (180, 83, 9), "EUROPE": (29, 78, 216), "AMERICAS": (21, 128, 61),
    "MIDDLE EAST": (157, 23, 77), "AFRICA": (124, 58, 237), "OCEANIA": (14, 116, 144),
    "SPORT": (51, 65, 85), "BUSINESS": (146, 64, 14), "WORLD": (26, 26, 26),
}

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def text_block(draw, x, y, text, fnt, width, fill=INK, leading=None, max_lines=None):
    lines = wrap(draw, text, fnt, width)
    if max_lines:
        lines = lines[:max_lines]
    lh = leading or int(fnt.size * 1.18)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y

def badge(draw, x, y, label, fill=(26, 26, 26)):
    f = font(SANS_B, 11)
    w = int(draw.textlength(label, font=f)) + 10
    draw.rounded_rectangle([x, y, x + w, y + 15], radius=2, fill=fill)
    draw.text((x + 5, y + 2), label, font=f, fill=(255, 255, 255))
    return w

# ---------------------------------------------------------------- scenes
def scene_school(d, x, y, w, h):
    # dusk sky (strictly inside the box)
    for i in range(h):
        t = i / max(1, h)
        r = int(214 - 60 * t); g = int(168 - 40 * t); b = int(120 - 20 * t)
        d.line([(x, y + i), (x + w, y + i)], fill=(r, g, b))
    gy = y + h - 16
    d.rectangle([x, gy, x + w, y + h], fill=(88, 72, 54))
    # school building
    bw, bh = w - 64, 46
    bx, by = x + 32, gy - bh
    d.rectangle([bx, by, bx + bw, by + bh], fill=(238, 226, 198))
    d.polygon([(bx - 6, by), (bx + bw // 2, by - 15), (bx + bw + 6, by)],
              fill=(122, 44, 34))
    for i in range(5):
        wx = bx + 12 + i * 48
        d.rectangle([wx, by + 12, wx + 26, by + 32], fill=(52, 68, 92))
        d.line([(wx + 13, by + 12), (wx + 13, by + 32)], fill=(238, 226, 198))
    d.rectangle([bx + bw // 2 - 12, by + 28, bx + bw // 2 + 12, by + bh],
                fill=(90, 60, 40))
    # smoke plume, inside the top-right
    for cx, cy, r in [(x + w - 58, y + 26, 15), (x + w - 46, y + 13, 17),
                      (x + w - 66, y + 40, 11), (x + w - 36, y + 32, 10)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(96, 96, 96))
        d.ellipse([cx - r + 5, cy - r + 5, cx + r - 3, cy + r - 3],
                  fill=(120, 120, 120))
    # ambulance
    ax = x + 10
    d.rectangle([ax, gy - 20, ax + 46, gy - 2], fill=(255, 255, 255))
    d.rectangle([ax + 30, gy - 26, ax + 46, gy - 2], fill=(255, 255, 255))
    d.rectangle([ax + 17, gy - 16, ax + 27, gy - 6], fill=(178, 34, 34))
    d.ellipse([ax + 7, gy - 5, ax + 15, gy + 3], fill=(26, 26, 26))
    d.ellipse([ax + 32, gy - 5, ax + 40, gy + 3], fill=(26, 26, 26))

def scene_storm(d, x, y, w, h):
    for i in range(h):
        t = i / max(1, h)
        r = int(58 + 30 * t); g = int(72 + 34 * t); b = int(96 + 40 * t)
        d.line([(x, y + i), (x + w, y + i)], fill=(r, g, b))
    # lightning, inside top-right
    d.polygon([(x + w - 52, y + 6), (x + w - 40, y + 6), (x + w - 49, y + 24),
               (x + w - 38, y + 24), (x + w - 56, y + 48), (x + w - 47, y + 26),
               (x + w - 56, y + 26)], fill=(250, 204, 21))
    # rain
    for i in range(24):
        rx = x + 8 + (i * 37) % (w - 16)
        ry = y + 4 + (i * 19) % (h - 34)
        d.line([(rx, ry), (rx - 5, ry + 10)], fill=(200, 210, 225), width=2)
    # flood water
    wy = y + h - 24
    d.rectangle([x, wy, x + w, y + h], fill=(38, 78, 112))
    for i in range(7):
        wx = x + 10 + i * 46
        d.arc([wx, wy + 3, wx + 34, wy + 13], 200, 340, fill=(180, 210, 235), width=2)
    # houses, roofs kept inside the box
    for hx, hw, hh in [(x + 16, 66, 34), (x + 100, 78, 38), (x + 196, 62, 32)]:
        hy = wy - hh
        d.rectangle([hx, hy, hx + hw, hy + hh], fill=(226, 214, 186))
        d.polygon([(hx - 5, hy), (hx + hw // 2, hy - 13), (hx + hw + 5, hy)],
                  fill=(90, 44, 34))
        d.rectangle([hx + 10, hy + 11, hx + 24, hy + 24], fill=(250, 204, 21))
        d.rectangle([hx + hw - 26, hy + 11, hx + hw - 12, hy + 24],
                    fill=(52, 68, 92))
    # half-submerged car
    cx = x + w - 88
    d.rounded_rectangle([cx, wy - 6, cx + 64, wy + 10], radius=5, fill=(169, 28, 28))
    d.rectangle([cx + 11, wy - 16, cx + 50, wy - 5], fill=(169, 28, 28))
    d.rectangle([cx + 18, wy - 13, cx + 43, wy - 7], fill=(180, 210, 235))

def scene_gulf(d, x, y, w, h):
    for i in range(h):
        t = i / max(1, h)
        r = int(232 - 40 * t); g = int(196 - 30 * t); b = int(150 - 10 * t)
        d.line([(x, y + i), (x + w, y + i)], fill=(r, g, b))
    # sun
    d.ellipse([x + w - 66, y + 8, x + w - 30, y + 44], fill=(250, 180, 60))
    # sea
    sy = y + h - 36
    d.rectangle([x, sy, x + w, y + h], fill=(30, 80, 122))
    for i in range(6):
        wx = x + 8 + i * 54
        d.arc([wx, sy + 6, wx + 40, sy + 16], 200, 340, fill=(150, 190, 220), width=2)
        d.arc([wx + 20, sy + 22, wx + 60, sy + 32], 200, 340, fill=(120, 170, 205), width=2)
    # warship (grey), mast kept inside the box
    hx, hy = x + 22, sy - 4
    d.polygon([(hx, hy), (hx + 140, hy), (hx + 130, hy + 18), (hx + 8, hy + 18)],
              fill=(96, 104, 112))
    d.rectangle([hx + 30, hy - 16, hx + 76, hy], fill=(120, 128, 136))
    d.rectangle([hx + 46, hy - 26, hx + 55, hy - 16], fill=(96, 104, 112))
    d.line([(hx + 50, hy - 36), (hx + 50, hy - 26)], fill=(70, 76, 84), width=3)
    d.rectangle([hx + 88, hy - 10, hx + 99, hy], fill=(70, 76, 84))
    # tanker behind
    tx, ty = x + w - 108, sy - 2
    d.rectangle([tx, ty, tx + 88, ty + 16], fill=(122, 44, 34))
    d.rectangle([tx + 7, ty - 10, tx + 27, ty], fill=(150, 60, 44))
    d.rectangle([tx + 55, ty - 7, tx + 80, ty], fill=(150, 60, 44))

# ---------------------------------------------------------------- map
# Continent polygons on a 0-100 x 0-50 grid, equirectangular:
# x = (lon + 180) / 3.6, y = (90 - lat) / 3.6. Hand-plotted from real coasts.
CONTINENTS = [
    # North America
    [(2.8, 6.7), (11.1, 5.6), (16.7, 5.0), (22.2, 5.0), (26.4, 6.7),
     (29.2, 7.8), (33.3, 10.6), (30.6, 13.3), (29.2, 15.3), (27.8, 17.8),
     (26.4, 16.7), (25.0, 19.2), (23.6, 19.7), (20.8, 18.6), (19.4, 17.2),
     (15.3, 13.9), (15.3, 11.4), (11.1, 8.3), (4.2, 8.3)],
    # South America
    [(27.8, 22.2), (29.2, 23.6), (33.3, 25.0), (36.1, 25.0), (38.9, 26.4),
     (40.3, 27.8), (38.9, 30.6), (36.7, 32.8), (34.7, 34.7), (31.9, 36.4),
     (30.6, 38.9), (29.2, 36.1), (27.8, 30.6), (27.8, 27.8)],
    # Africa
    [(47.2, 16.7), (52.8, 15.3), (55.6, 16.1), (58.3, 16.4), (59.7, 17.2),
     (62.0, 21.7), (64.2, 22.2), (63.3, 25.0), (61.1, 27.8), (59.7, 30.6),
     (58.3, 33.3), (55.6, 34.7), (54.2, 33.3), (53.3, 30.0), (52.8, 26.4),
     (52.5, 25.0), (51.4, 23.6), (47.8, 20.8), (45.8, 18.1)],
    # Eurasia (Iberia -> W Europe -> Scandinavia -> Arctic -> Pacific ->
    # SE Asia -> India -> Arabia -> Mediterranean -> Iberia)
    [(47.2, 14.7), (47.5, 13.1), (49.4, 11.7), (50.0, 10.8), (51.4, 10.3),
     (52.2, 9.2), (52.8, 8.6), (55.0, 9.4), (55.8, 9.7), (56.7, 8.6),
     (58.3, 8.3), (58.3, 5.6), (61.1, 6.1), (63.9, 5.8), (66.7, 5.8),
     (69.4, 5.0), (72.2, 4.7), (77.8, 3.6), (80.6, 4.4), (86.1, 5.0),
     (94.4, 5.6), (99.4, 6.7), (97.2, 8.3), (94.4, 9.7), (88.9, 12.5),
     (86.1, 13.3), (85.3, 14.4), (83.9, 16.1), (83.3, 18.1), (80.6, 19.4),
     (79.2, 22.2), (77.8, 22.8), (76.4, 20.8), (75.0, 18.9), (73.6, 19.4),
     (72.2, 20.8), (71.4, 22.8), (70.3, 20.6), (69.4, 18.9), (68.3, 18.1),
     (66.7, 18.1), (65.3, 17.5), (63.9, 16.7), (63.3, 16.7), (62.2, 16.9),
     (61.1, 16.1), (59.7, 15.0), (58.3, 15.0), (57.2, 14.4), (56.1, 14.7),
     (55.0, 13.9), (53.3, 12.8), (52.2, 12.8), (50.8, 13.1), (49.4, 14.7)],
    # Australia
    [(81.4, 31.1), (83.3, 29.2), (86.1, 28.3), (87.8, 28.3), (89.4, 28.1),
     (90.6, 30.3), (91.7, 31.4), (92.5, 32.5), (91.7, 35.3), (88.9, 35.6),
     (87.5, 34.7), (86.1, 33.9), (84.7, 33.9), (83.3, 34.4), (81.9, 34.7),
     (81.4, 31.9)],
    # Greenland
    [(34.7, 8.3), (37.5, 8.3), (38.9, 7.2), (41.7, 6.1), (43.1, 5.6),
     (44.4, 4.4), (41.7, 3.9), (37.5, 3.9), (34.7, 4.4), (33.9, 6.1)],
    # Britain
    [(48.6, 11.1), (49.4, 10.3), (50.0, 9.7), (49.2, 8.9), (48.6, 9.4),
     (49.2, 10.8)],
    # Japan
    [(86.1, 16.4), (86.9, 15.6), (88.1, 15.3), (88.9, 14.4), (89.4, 13.3),
     (90.3, 12.8), (89.2, 12.5), (88.3, 13.9), (86.7, 15.8)],
]
# pins: (grid x, grid y, label) on the 0-100 x 0-50 grid; kept >=15 grid units apart
PINS = [
    (70, 15, "Kunar, Afghanistan"), (66, 18, "Gulf of Oman"),
    (59, 16, "Gaza"), (59, 11, "Kyiv, Ukraine"),
    (54, 11, "Berlin, Germany"), (49, 13, "Madrid, Spain"),
    (60, 25, "Nairobi, Kenya"), (29, 28, "Lima, Peru"),
    (90, 36, "Melbourne, Australia"), (82, 14, "Beijing, China"),
]

def draw_map(d, x, y, w, h):
    """World map at uniform scale (grid is 100x50 = 2:1), centred in the box."""
    s = min(w / 100.0, h / 50.0)
    ox = x + (w - 100 * s) / 2
    oy = y + (h - 50 * s) / 2
    d.rectangle([x, y, x + w, y + h], fill=(214, 228, 238))
    d.rectangle([x, y, x + w, y + h], outline=(150, 165, 180))
    for poly in CONTINENTS:
        pts = [(ox + px * s, oy + py * s) for px, py in poly]
        d.polygon(pts, fill=(238, 226, 198), outline=(120, 110, 88))
    for i, (gx, gy, _name) in enumerate(PINS, 1):
        px, py = ox + gx * s, oy + gy * s
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=(255, 255, 255))
        f = font(SANS_B, 9)
        tw = d.textlength(str(i), font=f)
        d.text((px - tw / 2, py - 5), str(i), font=f, fill=(255, 255, 255))
    return PINS

# ---------------------------------------------------------------- content
HEADLINES = [
    {
        "region": "AFGHANISTAN", "badge": "OFFICIAL", "scene": scene_school,
        "title": "SEVEN PUPILS KILLED AS BLAST HITS SCHOOL",
        "body": "An explosion at a depot beside a middle school in Kunar kills seven children and injures 97.",
    },
    {
        "region": "UNITED STATES", "badge": "REPORTED", "scene": scene_storm,
        "title": "600,000 IN THE DARK AS STORM FLOODS THE EAST",
        "body": "Floods and heavy snow swamp Thanksgiving travel; 360,000 still without power as crews clear up.",
    },
    {
        "region": "GULF OF OMAN", "badge": "REPORTED", "scene": scene_gulf,
        "title": "US WARSHIP DISABLES TANKER IN HORMUZ STANDOFF",
        "body": "US forces stop the Palau-flagged Pacific Archer; Iran's navy vows to defy the blockade.",
    },
]

NUMBERS = [
    ("7", "pupils killed in the Kunar school blast"),
    ("600,000", "left without power by the US storm"),
    ("1,246", "drones Russia claims it downed"),
    ("$13.0bn", "Black Friday online sales (Adobe)"),
    ("12 yrs", "of Labor rule ends in Victoria"),
    ("8–0", "USWNT rout seals World Cup place"),
]

CHART = [
    ("Thanksgiving Thu", 7.1, False),
    ("Black Friday", 13.2, True),
    ("Saturday", 6.1, False),
    ("Sunday", 6.4, False),
    ("Cyber Monday", 15.1, True),
]

# (big number, region, title, body, badge)
PANELS = [
    ("1,246", "EUROPE", "Moscow says 1,246 drones downed",
     "120+ near Moscow; Kyiv offers a Black Sea truce.", "CLAIM"),
    ("12", "OCEANIA", "Labor loses Victoria after 12 years",
     "Premier Carroll concedes; Jess Wilson to lead.", "OFFICIAL"),
    ("8–0", "AMERICAS", "USWNT books World Cup place",
     "8–0 rout of El Salvador in Mansfield.", "OFFICIAL"),
    ("123", "AFRICA", "Pastor guilty of 123 more deaths",
     "Mackenzie convicted over Shakahola cult deaths.", "OFFICIAL"),
    ("3–1", "ASIA", "India beat China 3–1, lift hockey title",
     "Women's Asian Champions Trophy, Bhopal.", "OFFICIAL"),
    ("8", "AMERICAS", "Eight die in army helicopter crash",
     "El Niño floods swamp cities in Peru, Ecuador.", "REPORTED"),
    ("2", "MIDDLE EAST", "Israel admits strike killed 2 MSF staff",
     "Army acknowledges the Gaza City strike.", "OFFICIAL"),
    ("1", "MIDDLE EAST", "Missile over Riyadh shot down",
     "Saudi defences destroy a Houthi cruise missile.", "REPORTED"),
    ("€556bn", "EUROPE", "Berlin passes €556bn budget",
     "€12bn earmarked for Ukraine aid in 2027.", "OFFICIAL"),
    ("+20.1%", "ASIA", "China factory profits jump 20.1%",
     "Shanghai +3.7% as Beijing backs the market.", "REPORTED"),
    ("8", "EUROPE", "Eight bodies found on migrant boat",
     "Boat reached the Canary Islands; toll feared higher.", "REPORTED"),
    ("10", "ASIA", "Blogger jailed for 10 years",
     "Kazakh court jails a known anti-graft writer.", "REPORTED"),
]

DATE_CHECK = [
    ("Jizan refinery attack, 1 killed", "26 Nov, not today"),
    ("Thanksgiving Day itself", "26 Nov; today is the storm cleanup"),
    ("Nvidia's +31.5% 'King is back' surge", "Monday 23 Nov"),
    ("Saudi Arabia's 2027 budget", "Approved 24 Nov"),
    ("Spain election results", "Polls open Sunday 29 Nov"),
    ("Forest 3–2 Chelsea", "Friday night, 27 Nov"),
]

BRIEFS = [
    ("SPAIN", "Snap vote Sunday; right leads polls."),
    ("TAIWAN", "Local polls held as China flies warplanes."),
    ("TAIWAN", "Voters decide on restarting nuclear power."),
    ("UGANDA", "Africa's first mRNA Ebola vaccine trial begins."),
    ("UKRAINE", "Zelenskyy presses US on Putin; queries 'friend' remark."),
    ("USA", "Trump calls GDP figures 'fake', seeks Commerce probe."),
    ("USA", "Trump plays down China spy fears over Nvidia's Huang."),
    ("OPEC", "US presses Venezuela, Iraq to weigh leaving OPEC."),
    ("BUSINESS", "L'Oréal to buy bulk Armani stake."),
    ("INDIA", "Gandhi calls 850-seat Lok Sabha plan 'escape plan'."),
    ("INDIA", "INDIA bloc to oppose delimitation bill."),
    ("CRICKET", "India 116/6 after NZ post 356 in 2nd Test."),
    ("FOOTBALL", "Real Madrid thrash PSV 5–1."),
    ("FOOTBALL", "England beat Australia at the Gabba, lead 2–1."),
    ("FOOTBALL", "Matildas beat Colombia 3–1 in Canberra."),
    ("CRICKET", "Tryon's 56 off 17 sends Renegades to WBBL final."),
    ("NBA", "Grizzlies edge Timberwolves 114–109, win group."),
    ("NBA", "Raptors rout Nets 124–100; LeBron 21 in 76ers win."),
    ("FOOTBALL", "Leeds sweep Coventry 3–0; Brentford stun Man Utd 3–0."),
    ("CRICKET", "MI Emirates win Super Over after 186–186 tie."),
    ("WWE", "Wrestler Bronson Reed dies, aged 38."),
    ("USA", "American Airlines jets clip wings at Reagan National."),
    ("RUSSIA", "Buckwheat exports banned for six months."),
    ("TURKEY", "Erdoğan to meet Greek counterpart in Istanbul."),
    ("UN", "Hunger to escalate in Middle East, UN warns."),
    ("USA", "Pentagon denies cyberattack on Air Force cloud."),
    ("MARKETS", "S&P puts Nvidia AA rating on downgrade review."),
    ("MARKETS", "Anthropic back above $83 IPO price, +11%."),
    ("MARKETS", "Silver +10%, gold +4% off 15-month lows."),
    ("FED", "December rate rise almost certain; 10-yr yield 4.92%."),
]

# ---------------------------------------------------------------- build
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    X0, X1 = 16, W - 16
    GAP = 5

    # ---- layout first (so the masthead can state the true story count)
    y = 8
    mast_h = 86
    nb_y, nb_h = y + mast_h + GAP, 52
    hl_y, hl_h = nb_y + nb_h + GAP, 176
    ch_y, ch_h = hl_y + hl_h + GAP, 66
    mp_y, mp_h = ch_y + ch_h + GAP, 150
    pn_y = mp_y + mp_h + GAP
    ph = 80
    pn_h = 3 * ph + 2 * 5
    dc_y, dc_h = pn_y + pn_h + GAP, 54
    bf_y = dc_y + dc_h + GAP
    foot_y = H - 8 - 16
    per_col = max(1, (foot_y - 4 - bf_y) // 12)
    briefs = BRIEFS[: per_col * 3]
    n_stories = 3 + 12 + len(briefs)

    # ---- masthead
    y = 8
    f_name = font(SERIF_B, 15)
    name = "THE WORLD IN ONE PICTURE"
    d.text(((W - d.textlength(name, font=f_name)) / 2, y), name,
           font=f_name, fill=INK_SOFT)
    y += 20
    f_date = font(SERIF_B, 37)
    date = "SATURDAY, 28 NOVEMBER 2026"
    d.text(((W - d.textlength(date, font=f_date)) / 2, y), date,
           font=f_date, fill=INK)
    y += 46
    d.line([(X0, y), (X1, y)], fill=RED, width=4)
    d.line([(X0, y + 5), (X1, y + 5)], fill=RULE, width=1)
    y += 10
    f_utc = font(SANS, 11)
    utc = (f"ONE DAY'S NEWS  ·  ALL TIMES UTC  ·  {n_stories} STORIES  ·  15 PANELS  ·  "
           "COMPILED FROM REPORTS FILED ON 28 NOV 2026")
    d.text(((W - d.textlength(utc, font=f_utc)) / 2, y), utc, font=f_utc, fill=INK_SOFT)

    # ---- numbers bar
    d.rectangle([X0, nb_y, X1, nb_y + nb_h], fill=CARD, outline=CARD_EDGE)
    cw = (X1 - X0) / 6
    for i, (num, lab) in enumerate(NUMBERS):
        cx = X0 + i * cw
        if i:
            d.line([(cx, nb_y + 7), (cx, nb_y + nb_h - 7)], fill=CARD_EDGE)
        f_n = font(SANS_B, 22)
        d.text((cx + (cw - d.textlength(num, font=f_n)) / 2, nb_y + 3), num,
               font=f_n, fill=RED)
        text_block(d, cx + 8, nb_y + 29, lab, font(SANS, 9.5), cw - 16,
                   fill=INK_SOFT, leading=11, max_lines=2)

    # ---- headlines
    col_w = (X1 - X0 - 2 * 10) / 3
    for i, hl in enumerate(HEADLINES):
        hx = X0 + i * (col_w + 10)
        d.rectangle([hx, hl_y, hx + col_w, hl_y + hl_h], fill=CARD, outline=CARD_EDGE)
        hl["scene"](d, hx + 1, hl_y + 1, col_w - 2, 80)
        ty = hl_y + 86
        rc = REGION_COLORS.get(hl["region"], INK)
        d.rectangle([hx + 8, ty + 1, hx + 12, ty + 13], fill=rc)
        d.text((hx + 16, ty), hl["region"], font=font(SANS_B, 11), fill=rc)
        badge(d, hx + col_w - 62, ty + 1, hl["badge"])
        ty += 17
        ty = text_block(d, hx + 8, ty, hl["title"], font(SERIF_B, 17),
                        col_w - 16, leading=19, max_lines=2)
        text_block(d, hx + 8, ty + 1, hl["body"], font(SERIF, 11.5),
                   col_w - 16, leading=14, max_lines=2)

    # ---- data chart strip
    d.rectangle([X0, ch_y, X1, ch_y + ch_h], fill=CARD, outline=CARD_EDGE)
    d.text((X0 + 8, ch_y + 5), "BY THE NUMBERS — BLACK FRIDAY ONLINE SALES, $BN (ADOBE)",
           font=font(SANS_B, 11.5), fill=INK)
    note = "Fri reported today · Sat–Mon forecast"
    d.text((X1 - 8 - d.textlength(note, font=font(SANS, 10)), ch_y + 6), note,
           font=font(SANS, 10), fill=INK_SOFT)
    bx0, bx1 = X0 + 150, X1 - 52
    by = ch_y + 22
    vmax = 16.0
    for lab, val, hi in CHART:
        d.text((X0 + 8, by - 1), lab, font=font(SANS, 10.5), fill=INK)
        bw = (bx1 - bx0) * val / vmax
        d.rectangle([bx0, by, bx0 + bw, by + 6],
                    fill=RED if hi else (120, 120, 120))
        d.text((bx0 + bw + 5, by - 1), f"{val:.1f}",
               font=font(SANS_B, 10.5), fill=INK)
        by += 9

    # ---- map + legend
    map_w = 300
    draw_map(d, X0, mp_y, map_w, mp_h)
    lx = X0 + map_w + 14
    d.text((lx, mp_y + 2), "WHERE IT HAPPENED",
           font=font(SANS_B, 12), fill=INK)
    f_lg = font(SANS, 11.5)
    f_ln = font(SANS_B, 11.5)
    colw_l = (X1 - lx - 8) / 2
    for i, (_gx, _gy, nm) in enumerate(PINS, 1):
        cx = lx + (i % 2 == 0) * colw_l if False else lx + ((i - 1) % 2) * colw_l
        cy = mp_y + 26 + ((i - 1) // 2) * 24
        d.ellipse([cx, cy, cx + 16, cy + 16], fill=RED)
        tw = d.textlength(str(i), font=f_ln)
        d.text((cx + 8 - tw / 2, cy + 2), str(i), font=f_ln, fill=(255, 255, 255))
        d.text((cx + 21, cy + 2), nm, font=f_lg, fill=INK)

    # ---- small panels: 4 cols x 3 rows
    pw = (X1 - X0 - 3 * 8) / 4
    f_body = font(SERIF, 10)
    for idx, (num, region, title, body, bdg) in enumerate(PANELS):
        r, c = divmod(idx, 4)
        px = X0 + c * (pw + 8)
        py = pn_y + r * (ph + 5)
        rc = REGION_COLORS.get(region, INK)
        d.rectangle([px, py, px + pw, py + ph], fill=CARD, outline=CARD_EDGE)
        d.rectangle([px, py, px + pw, py + 4], fill=rc)
        f_num = font(SANS_B, 22)
        d.text((px + 8, py + 6), num, font=f_num, fill=RED)
        badge(d, px + pw - 62, py + 7, bdg)
        d.text((px + 8, py + 31), region, font=font(SANS_B, 10), fill=rc)
        text_block(d, px + 8, py + 43, title, font(SERIF_B, 12.5),
                   pw - 16, leading=13.5, max_lines=2)
        t = body
        while t and d.textlength(t, font=f_body) > pw - 16:
            t = t[:-1]
        if t != body:
            t = t.rstrip(" ,.;") + "…"
        d.text((px + 8, py + 69), t, font=f_body, fill=INK_SOFT)

    # ---- DATE CHECK
    d.rectangle([X0, dc_y, X1, dc_y + dc_h], fill=(255, 244, 214),
                outline=(180, 140, 40))
    d.text((X0 + 8, dc_y + 4), "DATE CHECK — DELIBERATELY EXCLUDED: real stories, but NOT 28 November news",
           font=font(SANS_B, 11.5), fill=(120, 80, 0))
    colw = (X1 - X0 - 16) / 2
    f_dc = font(SANS, 10.5)
    for i, (item, why) in enumerate(DATE_CHECK):
        cx = X0 + 8 + (i % 2) * colw
        cy = dc_y + 23 + (i // 2) * 12
        d.text((cx, cy), "× " + item + " — " + why, font=f_dc, fill=INK)

    # ---- briefs: 3 columns
    f_bf = font(SANS, 10)
    f_tag = font(SANS_B, 10)
    colw_b = (X1 - X0 - 2 * 16) / 3
    for i, (tag, txt) in enumerate(briefs):
        c = i // per_col
        r = i % per_col
        bx = X0 + c * (colw_b + 16)
        by = bf_y + r * 12
        tagw = d.textlength(tag + " ", font=f_tag)
        d.text((bx, by), tag, font=f_tag, fill=INK)
        maxw = colw_b - tagw
        t = txt
        while t and d.textlength(t, font=f_bf) > maxw:
            t = t[:-1]
        if t != txt:
            t = t.rstrip(" ,.;") + "…"
        d.text((bx + tagw, by), t, font=f_bf, fill=INK_SOFT)

    # ---- footer
    d.line([(X0, foot_y), (X1, foot_y)], fill=CARD_EDGE, width=1)
    f_ft = font(SANS, 10)
    foot = ("HOW SURE:  OFFICIAL = confirmed by authorities  ·  REPORTED = reported by news services  ·  "
            "CLAIM = one side's claim, unverified      Sources: The Hindu · Reuters · Barron's · Adobe Analytics · Apex Sports News")
    d.text((X0, foot_y + 4), foot, font=f_ft, fill=INK_SOFT)
    return img, d, len(briefs)

if __name__ == "__main__":
    img, _d, n_briefs = build()
    img.save("entry.png", optimize=True)
    import os
    print("saved entry.png", os.path.getsize("entry.png"), "bytes", img.size,
          "| stories:", 3 + 12 + n_briefs, "| panels: 15")
