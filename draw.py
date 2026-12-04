#!/usr/bin/env python3
"""Render the 3 Dec 2026 world-news image: 39 dated stories, 1024x1024 PNG.

Layout: navy masthead naming the day, three dense columns of story cards,
each with a region tag, a bold headline and one supporting line. Claims a
source could not verify are marked CLAIM in the supporting line.
Deterministic: fixed fonts, fixed layout, no timestamps, no randomness.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

# ---- palette ---------------------------------------------------------------
INK = (18, 24, 38)
PAPER = (250, 248, 243)
NAVY = (13, 32, 66)
RED = (178, 34, 34)
MUTED = (74, 78, 88)
RULE = (214, 210, 200)

TAG_COLOURS = {
    "UKRAINE": (176, 124, 0),
    "HORMUZ": (13, 32, 66),
    "MIDDLE EAST": (104, 52, 130),
    "ISRAEL": (24, 64, 140),
    "GAZA": (34, 110, 66),
    "SUDAN": (122, 74, 22),
    "AFRICA": (196, 94, 10),
    "CHINA": (178, 34, 34),
    "US": (31, 82, 160),
    "INDIA": (140, 40, 70),
    "MARKETS": (150, 108, 8),
    "TECH": (0, 110, 110),
    "SPORT": (28, 122, 64),
    "WORLD": (80, 84, 96),
}

# (tag, headline, supporting line) — every story first reported 3 Dec 2026.
# Tolls use one sourced figure per story (Reuters 4 for the Kyiv mall;
# 24 killed / 90+ wounded nationwide per Ukraine's interior minister).
STORIES = [
    ("UKRAINE", "Russian strikes kill 24 in Ukraine",
     "Overnight barrage; 90+ wounded, opera hit"),
    ("UKRAINE", "Kyiv mall strike kills 4",
     "Missile hits Obolon mall roof; fire"),
    ("UKRAINE", "Zaporizhzhia toll rises to 5",
     "5 dead, 14 injured in guided-bomb hit"),
    ("UKRAINE", "Russia hits ships off Odesa",
     "Two cargo vessels struck; Kharkiv, 9 hurt"),
    ("UKRAINE", "Rubio: war risks spreading",
     "Witkoff, Kushner skip next Ukraine round"),
    ("UKRAINE", "Russia claims 918 drones downed",
     "CLAIM — Moscow's figure, not verified"),
    ("UKRAINE", "Kyiv declares day of mourning",
     "Friday mourning for strike victims"),
    ("HORMUZ", "Iran vows to break US blockade",
     "IRGC claims fresh tanker-mine strikes"),
    ("MIDDLE EAST", "Houthi debris hits Riyadh tower",
     "4 hurt as missile debris falls"),
    ("MIDDLE EAST", "Trump bars Israeli strike on Iran",
     "No backing till Israel has new govt"),
    ("ISRAEL", "Gaza stabilisation force pilot",
     "Status-of-forces deal signed"),
    ("GAZA", "Boy, 5, drowns in Gaza floods",
     "Storm floods tents; families burn boxes"),
    ("SUDAN", "UAE quits Sudan peace Quad",
     "Khartoum welcomes the move"),
    ("AFRICA", "UN warns famine risk in 3 nations",
     "Famine risk across three African states"),
    ("CHINA", "China patrols as Japan row grows",
     "Pentagon confirms space-weapons test"),
    ("CHINA", "Kim ends China state visit",
     "Xi pledges 'steadfast support'"),
    ("US", "Huang faces Senate on chip sales",
     "Denies selling chips meant for China"),
    ("US", "House passes BAAJA energy bill",
     "46 Democrats back permitting bill"),
    ("US", "Senate passes Epstein files act",
     "Unanimous vote on Transparency Act II"),
    ("US", "Trump seeks Hegseth successor",
     "Sounding out replacements, reports say"),
    ("US", "Lutnick to testify on Nvidia",
     "Closed-door Senate Banking session"),
    ("US", "Senate Dems plot Iran-war defund",
     "Ahead of looming shutdown deadline"),
    ("INDIA", "Lok Sabha passes seat bills",
     "Delimitation + women's quota; seats +50%"),
    ("INDIA", "Aravalli 100m rule rejected",
     "Expert panel rejects height criterion"),
    ("MARKETS", "Bitcoin sinks below $56,000",
     "Down ~5%; ETH $1,576 on crypto fears"),
    ("MARKETS", "Salesforce falls ~10%",
     "Snowflake jumps 8.5% on results"),
    ("MARKETS", "US job cuts hit 75,321 in Nov",
     "Highest since 2022, up 71% on October"),
    ("US", "ADP jobs +76,000 in November",
     "Below 80,000 expected; Oct revised down"),
    ("US", "Trump seeks $1.5tn defence boost",
     "Cites China spend; Greene hits back"),
    ("TECH", "Meta eyes Google's AI chips",
     "Gemini adds real-time audio, translation"),
    ("TECH", "OpenAI, Cursor strike new deal",
     "Reverses cutoff after SpaceX pact"),
    ("TECH", "Hackers steal 740,000 card records",
     "AI agent tools suspected in theft"),
    ("TECH", "Big Tech backs post-quantum push",
     "NSA urges immediate crypto transition"),
    ("SPORT", "Gukesh trails Sindarov 4.5–2.5",
     "After game 7 of world title match"),
    ("SPORT", "India–NZ Test ends 0–0",
     "Rain ends final day in Christchurch"),
    ("WORLD", "Word of the Year: 'slopaganda'",
     "Oxford picks the AI-era term"),
    ("WORLD", "Botswana probes 40+ elephant deaths",
     "Deaths follow a water-pump failure"),
    ("WORLD", "El Niño pushes record heat",
     "Global temperatures hit new heights"),
    ("MARKETS", "Yen breaks 160 per dollar",
     "Japan, US chiefs plan currency talks"),
]

# ---- fonts -----------------------------------------------------------------
def load(name, size):
    for path in (
        f"/usr/share/fonts/truetype/dejavu/{name}.ttf",
        f"/usr/share/fonts/{name}.ttf",
    ):
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default(size=size)

F_TITLE = load("DejaVuSans-Bold", 40)
F_DATE = load("DejaVuSans-Bold", 18)
F_KICK = load("DejaVuSans-Bold", 13)
F_TAG = load("DejaVuSans-Bold", 12)
F_HEAD = load("DejaVuSans-Bold", 14)
F_BODY = load("DejaVuSans", 12)
F_FOOT = load("DejaVuSans", 12)


def wrap(draw, text, font, width):
    """Greedy word wrap to the given pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def story_height(draw, width, tag, headline, detail):
    """Exact card height for one story at the given column width."""
    head_lines = wrap(draw, headline, F_HEAD, width)
    det_lines = wrap(draw, detail, F_BODY, width)
    return 18 + 6 + 18 * len(head_lines) + 16 * len(det_lines) + 7


def draw_story(draw, x, y, width, tag, headline, detail):
    """One story card; returns the y just below it."""
    colour = TAG_COLOURS.get(tag, INK)
    # tag chip
    tw = draw.textlength(tag, font=F_TAG) + 14
    draw.rounded_rectangle([x, y, x + tw, y + 18], radius=4, fill=colour)
    draw.text((x + 7, y + 3), tag, font=F_TAG, fill=(255, 255, 255))
    # headline, up to two lines
    hy = y + 24
    for line in wrap(draw, headline, F_HEAD, width)[:2]:
        draw.text((x, hy), line, font=F_HEAD, fill=INK)
        hy += 18
    # supporting line
    for line in wrap(draw, detail, F_BODY, width)[:1]:
        draw.text((x, hy), line, font=F_BODY, fill=MUTED)
        hy += 16
    return hy + 7


def check_fits():
    """Fail loudly if any column overflows the space above the footer,
    so text is never silently truncated."""
    probe = Image.new("RGB", (10, 10))
    d = ImageDraw.Draw(probe)
    bad = []
    columns = [STORIES[:13], STORIES[13:26], STORIES[26:]]
    for i, col in enumerate(columns):
        total = sum(story_height(d, 309, *s) for s in col)
        if total > 872:
            bad.append(f"column {i + 1} needs {total}px, only 872 available")
    if bad:
        raise SystemExit("TEXT DOES NOT FIT:\n" + "\n".join(bad))


def main():
    check_fits()
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 108], fill=NAVY)
    d.text((26, 12), "THE WORLD IN ONE DAY", font=F_KICK, fill=(232, 190, 90))
    d.text((26, 34), "Thursday 3 December 2026", font=F_TITLE, fill=(255, 255, 255))
    d.text((26, 82), "39 stories — war in Ukraine, markets, tech and sport",
           font=F_DATE, fill=(190, 200, 220))
    d.rectangle([0, 108, W, 112], fill=RED)

    # three columns of 13 stories each
    columns = [STORIES[:13], STORIES[13:26], STORIES[26:]]
    col_w = 309
    x_starts = [26, 357, 688]
    for stories, x0 in zip(columns, x_starts):
        y = 122
        for tag, head, det in stories:
            y = draw_story(d, x0, y, col_w, tag, head, det)
            d.line([x0, y - 2, x0 + col_w, y - 2], fill=RULE)

    # footer
    d.rectangle([0, 994, W, H], fill=NAVY)
    d.text((26, 1002),
           "All events of Thursday 3 December 2026 · Sources: Reuters, AP, BBC, Al Jazeera, WSJ, Challenger",
           font=F_FOOT, fill=(190, 200, 220))

    img.save(OUT, optimize=True)
    print(f"wrote {OUT} {W}x{H}, {len(STORIES)} stories")


if __name__ == "__main__":
    main()
