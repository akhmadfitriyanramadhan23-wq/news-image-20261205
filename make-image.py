#!/usr/bin/env python3
"""Draw 'THE WORLD TODAY' — one-page newspaper of Saturday 5 December 2026.

Every story was verified in-session (Sat 5 Dec 2026, 07:05-07:30 WIB) by web
search: it either happened on 5 Dec 2026 or was first reported that day in
some time zone. Near-misses go in the DATE CHECK box, never as 5 Dec news.
Renders 1024x1024 PNG, deterministic (no randomness, no time, no network).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 242, 231)
INK = (26, 26, 26)
RED = (163, 22, 33)
BLUE = (31, 78, 121)
GOLD = (176, 141, 60)
GREY = (110, 105, 95)
LIGHT = (232, 226, 212)
MAPSEA = (214, 228, 235)
MAPLAND = (196, 190, 168)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns list of lines that fit `width` px."""
    words, lines, cur = text.split(), [], ""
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


def text_block(draw, x, y, lines, fnt, fill=INK, leading=None, max_lines=None):
    """Draw wrapped lines; returns y after the last line."""
    lh = leading or int(fnt.size * 1.25)
    for line in lines[:max_lines]:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def rule(draw, x0, y, x1, color=INK, width=1):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


# ---------------------------------------------------------------- stories
# (number, headline, summary, source, region, icon)
LEADS = [
    (1, "GAMBIA VOTES",
     "Barrow seeks a third term as 1.1m voters cast marbles in a one-round poll — the first Gambian ballot with a woman on it.",
     "REUTERS DIARY / CDD", "AFRICA", "ballot"),
    (2, "EXECUTION AT FORT HOOD",
     "Nidal Hasan, who killed 13 in 2009, dies at 1pm CST — the first US military execution since 1961. The Supreme Court refused a halt.",
     "AP / BBC, 5 DEC", "N. AMERICA", "gavel"),
    (3, "SPACEX LOFTS SPY SATELLITES",
     "Falcon 9 lifts NROL-132 from Vandenberg at 19:48 UTC — the 16th batch of US spy satellites.",
     "NEXTLAUNCH", "SPACE", "rocket"),
]

SECONDARY = [
    (4, "A NEW WORLD NEXT DOOR?",
     "Gaia data may show the debated planet Proxima c, around our nearest star. Unconfirmed — the data release itself was 2 Dec.",
     "NYT, 5 DEC", "SPACE", "telescope"),
    (5, "THE LOST GLASS OF THE FORBIDDEN CITY",
     "Scientists revive a fiery lost glass recipe from imperial China. The material goes on show at the Corning Museum of Glass.",
     "NYT, 5 DEC", "ASIA", "vase"),
    (6, "GRENADE WOUNDS SOLDIERS IN LEBANON",
     "Lebanese troops are hurt in a grenade attack as Hezbollah protests spread and the prime minister calls off a Qatar trip.",
     "AL JAZEERA, 5 DEC", "MID EAST", "blast"),
    (7, "K-POP'S BIGGEST NIGHT OPENS",
     "The Asia Artist Awards begin two nights in Kaohsiung, Taiwan — ATEEZ, ITZY, RIIZE and TXT on the bill.",
     "AAA / TAIWAN", "ASIA", "stage"),
    (8, "WBBL FINAL UNDER LIGHTS",
     "Sydney Sixers meet Perth Scorchers at North Sydney Oval. Perth won The Challenger in a Super Over on Thursday.",
     "CRICINFO, 5 DEC", "OCEANIA", "cricket"),
    (9, "FORTNITE GOES INFINITE",
     "Chapter 7 ends with the one-time 'Out of Time' live event at 2pm ET, then Fortnite Infinite Season 1 opens a new map, Loop Island.",
     "EPIC GAMES", "GAMES", "game"),
    (10, "UAE HOSTS GREECE'S PM",
     "Sheikh Mohamed bin Zayed receives Kyriakos Mitsotakis in Abu Dhabi as the two states deepen energy and defence ties.",
     "REUTERS DIARY", "MID EAST", "handshake"),
    (11, "ASTEROID SWEEPS PAST EARTH",
     "162m rock 2008 WL flies by at 14:17 UTC — 74 times the Moon's distance, 15.8 km/s. No hazard, say NASA trackers.",
     "NASA JPL", "SPACE", "asteroid"),
    (12, "DAWN'S TRIANGLE IN THE SKY",
     "A slim crescent Moon forms a triangle with Venus and the star Spica in the south-east sky an hour before sunrise.",
     "BBC SKY AT NIGHT", "SPACE", "moon"),
    (13, "PRETORIUS FLATTENS BANGLADESH",
     "Lhuan-dre Pretorius smashes 124 off 114 balls as South Africa win the 2nd ODI by 123 runs in Gqeberha and take the series.",
     "REPORTED 5 DEC, AU", "AFRICA", "bat"),
]

# (headline, summary) — brief items for ALSO ON
BRIEFS = [
    ("SMAT FINAL SET", "Andhra and Baroda reach the SMAT final."),
    ("PALLISTER'S TREBLE", "Pallister's 400/800/1500m treble in Beijing."),
    ("GUNS N' ROSES OPEN", "Australia–NZ tour opens at Suncorp, Brisbane."),
    ("BTS IN BANGKOK", "'ARIRANG' plays Rajamangala Stadium tonight."),
    ("STRAY KIDS IN HONG KONG", "'RUN IT' fills Kai Tak Stadium, Hong Kong."),
    ("LE SSERAFIM FINALE", "'PUREFLOW' tour closes with two Manila nights."),
    ("BIGBANG IN NAGOYA", "'XX : COSMOS' plays Vantelin Dome, Nagoya."),
    ("K-DRAMA 'GIFT'", "tvN sports drama premieres on Netflix today."),
    ("$1M AI FILM AWARD", "Submissions close for the $1M summit prize."),
    ("STRICTLY: MUSICALS", "Musicals Week airs on BBC One, 19:05 GMT."),
    ("WORLD SOIL DAY", "The UN marks healthy soil today."),
    ("CUBA SHIP SINKS", "Ship Halima sinks off Mariel; locals salvage cargo."),
    ("OPENAI IN DELHI COURT", "Delhi HC hears OpenAI's appeal in ANI case."),
    ("SPICEJET GROUNDS FLEET", "Scheduled flights suspended 5–10 Dec."),
    ("'FREUD' PREMIERES", "'Freud and the Wolf Man' opens in LA at 2pm."),
    ("O'SULLIVAN TURNS 51", "O'Sullivan is 51; UK Championship semis in York."),
    ("KING PHILIPPE IN BEIRUT", "Belgium's king ends his Lebanon visit."),
    ("TEXAS STORM RISK", "Level 3/5 storm risk tonight; tornadoes possible."),
    ("COLORADO SNOW", "6–10 in of snow, 50 mph gusts tonight."),
    ("AUSTRALIA SWELTERS", "Heat dome holds: Sydney ~37°C, west past 40°C."),
    ("UFC IN RIYADH", "Garry vs Amosov headlines Fight Night."),
    ("MERCURY FLYBY", "BepiColombo sweeps 600 km above Mercury, 04:45 UTC."),
]

DATE_CHECK = [
    ("Bitcoin under $50,000", "Fri 4 Dec US close (BTC ~$48,435)"),
    ("India delimitation bills", "passed Thu 3 Dec, Rajya Sabha 177–65"),
    ("BepiColombo orbit entry", "21 Nov; orbiters separate 9–10 Dec"),
    ("Trump → Dana White job", "Sat 7 Nov — a joke, 'only kidding'"),
    ("Eisenkot to form govt", "Herzog nominates Sun 6 Dec, not Sat"),
    ("Nobel chair Frydnes out", "Labour decided Wed 2 Dec"),
    ("Kim's China visit ends", "ended 3 Dec; back over border 4 Dec"),
    ("LA quake 'M6.7 / M7.1'", "clickbait — real event M4.0 on 3 Dec"),
    ("World Chess Game 9", "played 4 Dec; 5 Dec is a rest day"),
    ("Abby Choi / Bolton", "verdict and sentence Fri 4 Dec"),
    ("Papua riots toll 64", "announced by police Fri 4 Dec"),
    ("Gaia DR4 release", "2 Dec — only the Proxima c report is 5 Dec"),
]

TIMELINE = [
    ("04:45", "BepiColombo\n600 km pass"),
    ("05:21", "NYT: Proxima c\nreport"),
    ("08:00", "Gambia polls\nopen"),
    ("08:20", "WBBL final\nbegins"),
    ("14:17", "Asteroid\n2008 WL"),
    ("17:00", "Gambia polls\nclose"),
    ("19:00", "Fort Hood\nexecution"),
    ("19:05", "Strictly\nMusicals"),
    ("19:48", "SpaceX\nNROL-132"),
]

MAP_DOTS = [  # (number, lon, lat)
    (1, -16.6, 13.5), (2, -97.8, 31.1), (3, -120.6, 34.7),
    (5, 116.4, 39.9), (6, 35.9, 33.9), (7, 120.3, 22.6),
    (8, 151.2, -33.9), (10, 54.4, 24.5), (13, 25.6, -34.0),
]

CONTINENTS = {
    "N America": [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80),
                  (-85, 73), (-75, 72), (-65, 60), (-55, 52), (-60, 47),
                  (-70, 44), (-75, 38), (-80, 32), (-85, 29), (-90, 21),
                  (-95, 19), (-97, 16), (-105, 20), (-115, 28), (-125, 40),
                  (-125, 48), (-135, 58), (-155, 60), (-165, 60)],
    "S America": [(-80, 9), (-75, 10), (-65, 11), (-55, 6), (-50, 0),
                  (-45, -5), (-35, -8), (-40, -20), (-48, -28), (-55, -35),
                  (-65, -45), (-70, -52), (-73, -40), (-72, -20), (-78, -5), (-80, 5)],
    "Africa": [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (32, 31),
               (35, 28), (43, 12), (51, 11), (48, 0), (40, -10), (35, -20),
               (30, -30), (20, -35), (15, -28), (12, -18), (13, -8), (9, 4),
               (-8, 5), (-13, 8), (-17, 12)],
    "Europe": [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57),
               (10, 59), (18, 56), (21, 55), (24, 58), (30, 60), (28, 65),
               (20, 70), (12, 71), (5, 60), (-5, 58), (-10, 52)],
    "Asia": [(30, 60), (40, 68), (55, 68), (70, 72), (90, 75), (110, 76),
             (130, 72), (150, 70), (170, 67), (178, 65), (170, 60),
             (162, 55), (158, 50), (150, 45), (140, 40), (135, 35),
             (127, 35), (122, 30), (120, 25), (110, 20), (105, 10),
             (100, 8), (95, 15), (90, 22), (85, 20), (80, 15), (75, 8),
             (72, 20), (65, 25), (58, 26), (52, 28), (48, 30), (43, 28),
             (38, 32), (35, 36), (30, 42), (28, 45), (30, 50)],
    "Australia": [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32),
                  (137, -35), (140, -38), (145, -38), (150, -37), (153, -32),
                  (153, -27), (150, -23), (146, -19), (142, -15), (142, -11),
                  (137, -12), (135, -15), (132, -12), (130, -13), (126, -14),
                  (122, -17), (118, -20)],
}

# ---------------------------------------------------------------- drawing

def draw_icon(d, kind, x, y, s, bg, fg=(255, 255, 255)):
    """A small pictogram inside a coloured tile of side s at (x, y)."""
    d.rectangle([x, y, x + s - 1, y + s - 1], fill=bg)
    u = s / 48.0  # unit
    if kind == "ballot":  # ballot box + paper + marble
        d.rectangle([x + 10 * u, y + 24 * u, x + 38 * u, y + 42 * u], fill=fg)
        d.rectangle([x + 18 * u, y + 20 * u, x + 30 * u, y + 24 * u], fill=INK)
        d.rectangle([x + 20 * u, y + 6 * u, x + 28 * u, y + 21 * u], fill=fg)
        d.ellipse([x + 33 * u, y + 8 * u, x + 43 * u, y + 18 * u], fill=GOLD)
    elif kind == "gavel":  # gavel + sounding block
        d.rectangle([x + 8 * u, y + 14 * u, x + 30 * u, y + 22 * u], fill=fg)
        d.line([(x + 30 * u, y + 18 * u), (x + 42 * u, y + 34 * u)], fill=fg, width=4)
        d.rectangle([x + 10 * u, y + 38 * u, x + 38 * u, y + 42 * u], fill=fg)
    elif kind == "rocket":  # rocket + flame + stars
        d.polygon([(x + 24 * u, y + 4 * u), (x + 32 * u, y + 20 * u),
                   (x + 16 * u, y + 20 * u)], fill=fg)
        d.rectangle([x + 18 * u, y + 20 * u, x + 30 * u, y + 32 * u], fill=fg)
        d.polygon([(x + 24 * u, y + 32 * u), (x + 29 * u, y + 44 * u),
                   (x + 19 * u, y + 44 * u)], fill=(255, 200, 60))
        d.ellipse([x + 6 * u, y + 8 * u, x + 10 * u, y + 12 * u], fill=fg)
        d.ellipse([x + 38 * u, y + 14 * u, x + 42 * u, y + 18 * u], fill=fg)
    elif kind == "telescope":
        d.polygon([(x + 6 * u, y + 12 * u), (x + 30 * u, y + 22 * u),
                   (x + 28 * u, y + 28 * u), (x + 4 * u, y + 18 * u)], fill=fg)
        d.line([(x + 18 * u, y + 26 * u), (x + 24 * u, y + 40 * u)], fill=fg, width=4)
        d.line([(x + 24 * u, y + 24 * u), (x + 34 * u, y + 40 * u)], fill=fg, width=4)
        d.ellipse([x + 36 * u, y + 8 * u, x + 42 * u, y + 14 * u], fill=GOLD)
    elif kind == "vase":
        d.polygon([(x + 18 * u, y + 6 * u), (x + 30 * u, y + 6 * u),
                   (x + 28 * u, y + 14 * u), (x + 34 * u, y + 30 * u),
                   (x + 30 * u, y + 42 * u), (x + 18 * u, y + 42 * u),
                   (x + 14 * u, y + 30 * u), (x + 20 * u, y + 14 * u)], fill=fg)
    elif kind == "blast":  # burst star
        for ang in range(0, 360, 45):
            import math
            r1, r2 = 20 * u, 8 * u
            a = math.radians(ang)
            d.line([(x + 24 * u, y + 24 * u),
                    (x + 24 * u + r1 * math.cos(a), y + 24 * u + r1 * math.sin(a))],
                   fill=fg, width=4)
        d.ellipse([x + 18 * u, y + 18 * u, x + 30 * u, y + 30 * u], fill=GOLD)
    elif kind == "stage":
        d.polygon([(x + 6 * u, y + 42 * u), (x + 24 * u, y + 8 * u),
                   (x + 42 * u, y + 42 * u)], fill=fg)
        d.ellipse([x + 21 * u, y + 20 * u, x + 27 * u, y + 26 * u], fill=GOLD)
        d.rectangle([x + 6 * u, y + 42 * u, x + 42 * u, y + 45 * u], fill=fg)
    elif kind == "cricket":  # ball + stumps
        d.ellipse([x + 28 * u, y + 6 * u, x + 42 * u, y + 20 * u], fill=(200, 40, 40))
        for sx in (10, 16, 22):
            d.rectangle([x + sx * u, y + 18 * u, x + (sx + 3) * u, y + 42 * u], fill=fg)
        d.rectangle([x + 9 * u, y + 14 * u, x + 26 * u, y + 17 * u], fill=fg)
    elif kind == "game":
        d.rounded_rectangle([x + 6 * u, y + 12 * u, x + 42 * u, y + 36 * u],
                            radius=6, fill=fg)
        d.line([(x + 14 * u, y + 24 * u), (x + 20 * u, y + 24 * u)], fill=bg, width=3)
        d.line([(x + 17 * u, y + 21 * u), (x + 17 * u, y + 27 * u)], fill=bg, width=3)
        d.ellipse([x + 30 * u, y + 20 * u, x + 34 * u, y + 24 * u], fill=bg)
        d.ellipse([x + 35 * u, y + 25 * u, x + 39 * u, y + 29 * u], fill=bg)
    elif kind == "handshake":
        d.polygon([(x + 6 * u, y + 20 * u), (x + 20 * u, y + 14 * u),
                   (x + 28 * u, y + 22 * u), (x + 20 * u, y + 30 * u)], fill=fg)
        d.polygon([(x + 42 * u, y + 20 * u), (x + 28 * u, y + 14 * u),
                   (x + 20 * u, y + 22 * u), (x + 28 * u, y + 30 * u)], fill=fg)
        d.rectangle([x + 18 * u, y + 26 * u, x + 30 * u, y + 40 * u], fill=GOLD)
    elif kind == "asteroid":
        d.ellipse([x + 8 * u, y + 10 * u, x + 40 * u, y + 38 * u], fill=fg)
        d.ellipse([x + 16 * u, y + 16 * u, x + 22 * u, y + 22 * u], fill=bg)
        d.ellipse([x + 28 * u, y + 26 * u, x + 33 * u, y + 31 * u], fill=bg)
        d.line([(x + 38 * u, y + 8 * u), (x + 46 * u, y + 2 * u)], fill=fg, width=3)
    elif kind == "moon":
        d.ellipse([x + 10 * u, y + 6 * u, x + 34 * u, y + 30 * u], fill=fg)
        d.ellipse([x + 18 * u, y + 4 * u, x + 40 * u, y + 28 * u], fill=bg)
        d.polygon([(x + 34 * u, y + 34 * u), (x + 37 * u, y + 41 * u),
                   (x + 44 * u, y + 41 * u), (x + 39 * u, y + 45 * u),
                   (x + 41 * u, y + 46 * u)], fill=GOLD)
    elif kind == "bat":  # cricket bat + ball
        d.polygon([(x + 14 * u, y + 6 * u), (x + 22 * u, y + 6 * u),
                   (x + 22 * u, y + 30 * u), (x + 30 * u, y + 42 * u),
                   (x + 22 * u, y + 42 * u), (x + 14 * u, y + 30 * u)], fill=fg)
        d.ellipse([x + 32 * u, y + 8 * u, x + 44 * u, y + 20 * u], fill=(200, 40, 40))


def draw_lead_art(d, kind, x, y, w, h):
    """A larger scene for a lead story, drawn with flat vector shapes."""
    if kind == "ballot":
        d.rectangle([x, y, x + w - 1, y + h - 1], fill=(31, 78, 121))
        d.ellipse([x + w - 62, y + 10, x + w - 20, y + 52], fill=(255, 214, 90))
        d.ellipse([x + 34, y + 16, x + 58, y + 40], fill=(255, 214, 90))
        # ballot paper sliding into the box slot
        d.rectangle([x + w // 2 - 13, y + 2, x + w // 2 + 13, y + 34],
                    fill=(247, 242, 231))
        d.rectangle([x + 74, y + 34, x + w - 74, y + 40], fill=(26, 26, 26))
        d.rectangle([x + 74, y + 40, x + w - 74, y + h - 10], fill=(26, 26, 26))
        d.rectangle([x + 92, y + 52, x + w - 92, y + 58], fill=(247, 242, 231))
        d.text((x + w // 2, y + 62), "VOTE", font=font(SANS_B, 13),
               fill=(247, 242, 231), anchor="ma")
    elif kind == "gavel":
        d.rectangle([x, y, x + w - 1, y + h - 1], fill=(90, 60, 40))
        for cx in (x + 52, x + w // 2, x + w - 52):
            d.rectangle([cx - 12, y + 34, cx + 12, y + h - 8], fill=(247, 242, 231))
            d.rectangle([cx - 18, y + 28, cx + 18, y + 36], fill=(247, 242, 231))
        d.polygon([(x + w // 2, y + 30), (x + w - 20, y + 30),
                   (x + w // 2, y + 6)], fill=(247, 242, 231))
        # gavel resting on its block, clock showing 1pm
        d.rectangle([x + w // 2 - 34, y + h - 48, x + w // 2 + 34, y + h - 32],
                    fill=(26, 26, 26))
        d.rectangle([x + w // 2 - 46, y + h - 30, x + w // 2 + 46, y + h - 24],
                    fill=(26, 26, 26))
        d.ellipse([x + w - 64, y + 10, x + w - 20, y + 54], fill=(255, 214, 90))
        d.text((x + w - 52, y + 22), "1", font=font(SANS_B, 22), fill=INK)
    elif kind == "rocket":
        d.rectangle([x, y, x + w - 1, y + h - 1], fill=(16, 24, 48))
        import math
        for sx, sy in [(30, 18), (90, 40), (w - 40, 24), (w - 90, 14),
                       (60, 70), (w - 60, 80), (150, 12)]:
            d.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2],
                      fill=(255, 255, 255))
        d.polygon([(x + w // 2, y + 8), (x + w // 2 + 16, y + 44),
                   (x + w // 2 - 16, y + 44)], fill=(247, 242, 231))
        d.rectangle([x + w // 2 - 14, y + 44, x + w // 2 + 14, y + 74],
                    fill=(247, 242, 231))
        d.polygon([(x + w // 2 - 14, y + 58), (x + w // 2 - 30, y + 78),
                   (x + w // 2 - 14, y + 74)], fill=(163, 22, 33))
        d.polygon([(x + w // 2 + 14, y + 58), (x + w // 2 + 30, y + 78),
                   (x + w // 2 + 14, y + 74)], fill=(163, 22, 33))
        d.polygon([(x + w // 2, y + 74), (x + w // 2 + 9, y + 96),
                   (x + w // 2 - 9, y + 96)], fill=(255, 200, 60))
        d.ellipse([x + w // 2 - 26, y + h - 26, x + w // 2 + 26, y + h - 6],
                  fill=(120, 120, 120))
        d.rectangle([x + w // 2 - 40, y + h - 8, x + w // 2 + 40, y + h - 2],
                    fill=(120, 120, 120))

# ---------------------------------------------------------------- layout

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 24  # margin
    X1 = W - M

    # ---- masthead
    d.text((W // 2, 6), "THE WORLD TODAY", font=font(SERIF, 46),
           fill=INK, anchor="ma")
    d.text((W // 2, 58), "ONE DAY  •  EVERY STORY  •  NOTHING FROM YESTERDAY",
           font=font(SANS_B, 12), fill=RED, anchor="ma")
    rule(d, M, 78, X1, INK, 2)
    d.text((M, 82), "SATURDAY 5 DECEMBER 2026", font=font(SERIF, 15), fill=INK)
    d.text((X1, 82), "35 STORIES  •  9 REGIONS  •  ALL DATED 5 DEC 2026",
           font=font(SANS_B, 11), fill=INK, anchor="ra")

    # ---- red banner
    d.rectangle([M, 104, X1, 128], fill=RED)
    d.text((W // 2, 108), "THE WORLD IN ONE DAY — SATURDAY 5 DECEMBER 2026",
           font=font(SANS_B, 15), fill=(255, 255, 255), anchor="ma")

    # ---- stats strip
    stats = ("AFRICA 2    AMERICAS 7    ASIA 10    EUROPE 2    MIDDLE EAST 5    "
             "OCEANIA 4    SPACE 4    WORLD 1")
    d.text((W // 2, 134), stats, font=font(SANS_B, 11), fill=BLUE, anchor="ma")
    rule(d, M, 152, X1, INK, 1)

    # ---- leads (160-356)
    ly, lh = 160, 196
    colw = (X1 - M - 2 * 14) // 3
    for i, (num, head, summ, src, region, kind) in enumerate(LEADS):
        x = M + i * (colw + 14)
        d.rectangle([x, ly, x + colw - 1, ly + lh - 1], outline=INK, width=1)
        draw_lead_art(d, kind, x + 1, ly + 1, colw - 2, 88)
        d.text((x + 10, ly + 94), f"LEAD {num} — {region}",
               font=font(SANS_B, 10), fill=RED)
        y = ly + 110
        head_lines = wrap(d, head, font(SERIF, 17), colw - 20)
        y = text_block(d, x + 10, y, head_lines,
                       font(SERIF, 17), leading=20, max_lines=2)
        # a two-line headline leaves room for two summary lines only
        max_sum = 3 if len(head_lines) == 1 else 2
        text_block(d, x + 10, y + 2,
                   wrap(d, summ, font(SANS, 11), colw - 20),
                   font(SANS, 11), leading=13, max_lines=max_sum)
        d.text((x + 10, ly + lh - 16), f"SOURCE: {src}",
               font=font(SANS_B, 9), fill=GREY)

    # ---- timeline (364-424)
    ty = 364
    d.text((M, ty), "THE DAY IN UTC", font=font(SANS_B, 11), fill=RED)
    rule(d, M, ty + 18, X1, INK, 2)
    n = len(TIMELINE)
    for i, (t, label) in enumerate(TIMELINE):
        cx = M + 30 + i * ((X1 - M - 60) // (n - 1))
        d.ellipse([cx - 4, ty + 14, cx + 4, ty + 22], fill=RED)
        d.text((cx, ty + 24), t, font=font(SANS_B, 10), fill=INK, anchor="ma")
        for j, line in enumerate(label.split("\n")):
            d.text((cx, ty + 38 + j * 11), line, font=font(SANS, 9),
                   fill=GREY, anchor="ma")

    # ---- secondary: 2 columns x 5 rows (432-662)
    sy = 432
    row_h, col_w = 46, (X1 - M - 14) // 2
    sec_bg = [BLUE, (90, 60, 40), RED, (46, 110, 70), (120, 70, 30),
              (16, 24, 48), (110, 40, 90), (31, 78, 121), (60, 60, 60),
              (140, 90, 20)]
    for i, (num, head, summ, src, region, kind) in enumerate(SECONDARY):
        col, row = i % 2, i // 2
        x = M + col * (col_w + 14)
        y = sy + row * row_h
        d.rectangle([x, y, x + col_w - 1, y + row_h - 1], outline=GREY, width=1)
        draw_icon(d, kind, x + 3, y + 3, 40, sec_bg[i])
        tx = x + 48
        d.text((tx, y + 2), f"{num}. {head}", font=font(SANS_B, 12), fill=INK)
        text_block(d, tx, y + 17, wrap(d, summ, font(SANS, 10), col_w - 54),
                   font(SANS, 10), leading=12, max_lines=2)
        d.text((x + col_w - 6, y + 2), region, font=font(SANS_B, 8),
               fill=GREY, anchor="ra")

    # ---- world map + region bars (670-794)
    my = 684
    map_w, map_h = 600, 110
    d.text((M, my - 14), "WHERE IT HAPPENED — 9 STORIES ON THE MAP",
           font=font(SANS_B, 11), fill=RED)
    d.rectangle([M, my, M + map_w - 1, my + map_h - 1], fill=MAPSEA,
                outline=INK, width=1)

    def proj(lon, lat):
        return (M + (lon + 180) / 360 * map_w,
                my + (90 - lat) / 180 * map_h)

    for poly in CONTINENTS.values():
        d.polygon([proj(lon, lat) for lon, lat in poly],
                  fill=MAPLAND, outline=(140, 132, 108))
    for num, lon, lat in MAP_DOTS:
        px, py = proj(lon, lat)
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED,
                  outline=(255, 255, 255), width=2)
        d.text((px, py - 7), str(num), font=font(SANS_B, 10),
               fill=(255, 255, 255), anchor="ma")
    d.text((M + map_w - 6, my + map_h - 15), "★ = SPACE / SKY — NO PLACE ON EARTH",
           font=font(SANS_B, 8), fill=GREY, anchor="ra")

    # region bars, right of map
    bx = M + map_w + 16
    d.text((bx, my - 14), "STORIES BY REGION", font=font(SANS_B, 11), fill=RED)
    regions = [("ASIA", 10, BLUE), ("AMERICAS", 7, (46, 110, 70)),
               ("MIDDLE EAST", 5, RED), ("OCEANIA", 4, (120, 70, 30)),
               ("SPACE", 4, (16, 24, 48)), ("AFRICA", 2, GOLD),
               ("EUROPE", 2, (110, 40, 90)), ("LATIN AM.", 1, GREY),
               ("WORLD", 1, GREY)]
    by = my + 1
    for name, count, color in regions:
        d.text((bx, by), name, font=font(SANS_B, 9), fill=INK)
        bar_x = bx + 92
        d.rectangle([bar_x, by + 2, bar_x + count * 22, by + 10], fill=color)
        d.text((bar_x + count * 22 + 5, by), str(count),
               font=font(SANS_B, 9), fill=INK)
        by += 12
    d.text((bx, by + 1), "Total: 35 stories, all 5 Dec 2026.",
           font=font(SANS, 9), fill=GREY)

    # ---- ALSO ON (802-934), 2 columns x 11 rows
    ay = 802
    d.text((M, ay), "ALSO ON SATURDAY 5 DECEMBER 2026",
           font=font(SANS_B, 11), fill=RED)
    rule(d, M, ay + 16, X1, INK, 1)
    brief_col_w = (X1 - M - 14) // 2
    for i, (head, summ) in enumerate(BRIEFS):
        col, row = i % 2, i // 2
        x = M + col * (brief_col_w + 14)
        y = ay + 22 + row * 10
        prefix = f"▪ {head}: "
        d.text((x, y), prefix, font=font(SANS_B, 9), fill=INK)
        tw = d.textlength(prefix, font=font(SANS_B, 9))
        avail = brief_col_w - tw - 2
        s = summ
        while s and d.textlength(s, font=font(SANS, 9)) > avail:
            s = s[:-1].rstrip()
        if s != summ:
            s = s[:-1].rstrip() + "…"
        d.text((x + tw, y), s, font=font(SANS, 9), fill=INK)

    # ---- DATE CHECK (942-992)
    dy = 942
    d.rectangle([M, dy, X1, dy + 50], outline=RED, width=2)
    d.rectangle([M, dy, X1, dy + 18], fill=RED)
    d.text((M + 8, dy + 3), "DATE CHECK — LOOKED LIKE 5 DEC, WASN'T. EXCLUDED.",
           font=font(SANS_B, 11), fill=(255, 255, 255))
    dc_col_w = (X1 - M - 16) // 3
    for i, (head, why) in enumerate(DATE_CHECK):
        col, row = i % 3, i // 3
        x = M + 8 + col * dc_col_w
        y = dy + 23 + row * 7
        d.text((x, y), f"✕ {head} — {why}", font=font(SANS, 8), fill=INK)

    # ---- footer
    d.text((M, 1000), "Sources: Reuters, AP, BBC, NYT, Al Jazeera, ESA/NASA JPL, Epic Games, "
                      "Cricinfo, AAA. Drawn by code — no photographs. Every date checked in-session, 5 Dec 2026.",
           font=font(SANS, 9), fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    size = os.path.getsize(OUT)
    assert size <= 1048576, f"entry.png {size} bytes exceeds the 1 MiB gate"
    assert img.size == (1024, 1024), f"unexpected size {img.size}"
    print(f"wrote {OUT} {size} bytes")


if __name__ == "__main__":
    build()
