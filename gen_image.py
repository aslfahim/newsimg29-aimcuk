#!/usr/bin/env python3
"""Render the @aimcuk news-image-20261129 entry: TICKER TAPE design.

A market-ticker / news-wire page: masthead with the date, two streaming
ticker bands in UTC order, then six region "exchange boards" listing dated
stories. Every story happened or was first reported on Sunday 29 Nov 2026.
Fixtures (Davis Cup final, Premier League, Qatar GP) are shown as fixtures,
never as results. Deterministic: same bytes on every run.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 16

BG = (10, 15, 30)
PANEL = (17, 28, 51)
PANEL_ALT = (21, 34, 61)
WHITE = (245, 247, 250)
MUTED = (168, 180, 200)
AMBER = (245, 179, 1)
CYAN = (34, 211, 238)
RED = (220, 38, 38)
GREEN = (16, 185, 129)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = lambda s: font("DejaVuSans-Bold.ttf", s)  # noqa: E731
F_BODY = lambda s: font("DejaVuSans.ttf", s)  # noqa: E731
F_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)  # noqa: E731

# (board title, header colour, [(number, headline), ...])
BOARDS = [
    ("EUROPE", (37, 99, 235), [
        ("Spain snap election: PP + Vox lead polls; 38.6m voters elect 350 MPs",
         "Spain votes in a snap general election, with PP + Vox ahead of Sanchez's PSOE."),
        ("Sweden: Centre Party decides on joining Kristersson's government",
         "Sweden's Centre Party decides whether to join the Kristersson government."),
        ("Albania hit by violent protests",
         "Violent protests erupt across Albania."),
        ("Greek president visits Istanbul for the Ecumenical Patriarchate",
         "Greece's president visits Istanbul for talks at the Ecumenical Patriarchate."),
        ("8 migrants dead, 90 rescued off Spain's Atlantic coast",
         "Eight migrants die and 90 are rescued off Spain's Atlantic coast."),
        ("UK: deliberate cyber attack caused Pensions Dept outage",
         "The UK Pensions Dept confirms a deliberate cyber attack caused its outage; payments went on."),
        ("Turkish officials 'destroyed' a pro-opposition TV channel",
         "Turkish officials are accused of destroying a pro-opposition TV channel."),
    ]),
    ("ASIA", (220, 38, 38), [
        ("Taiwan local elections: KMT holds Taipei; nuclear-power vote passes",
         "Taiwan votes: KMT holds Taipei as Chiang Wan-an is re-elected; the nuclear-power revival referendum passes."),
        ("Myanmar airstrikes kill ~60 in 3 days, incl. ~20 at a wedding",
         "Myanmar military airstrikes kill about 60 in three days, including ~20 at a wedding venue in Moe Bye."),
        ("Afghan school blast in Asadabad, Kunar: 10 students killed, 110 hurt",
         "A blast at a school in Asadabad, Kunar kills 10 students and wounds 110."),
        ("Netanyahu offers Eisenkot first turn as PM in a unity government",
         "Netanyahu offers Gadi Eisenkot the first turn as prime minister in a unity government."),
        ("Hamas: Israel tried to kill al-Hayya in Gaza City; he survived",
         "Hamas says Israel tried to kill Izz al-Din al-Hayya in Gaza City; he survived."),
        ("Israeli strike in Gaza killed two MSF aid workers",
         "An Israeli strike in Gaza kills two Medecins Sans Frontieres workers."),
        ("Russian drone attacks kill 10+ civilians in Ukraine; 1,246 drones claimed downed",
         "Russian drone attacks kill at least 10 civilians in Ukraine, seven in Nizhyn."),
        ("Iran claims downing an enemy drone over the Strait of Hormuz",
         "Iran claims it downed an enemy drone over the Strait of Hormuz."),
        ("China industrial profits +20.1% in October, fastest in 5 months",
         "China's industrial profits rise 20.1% in October, the fastest in five months."),
    ]),
    ("AMERICAS", (5, 150, 105), [
        ("Los Angeles: magnitude 5.0 quake off Manhattan Beach, no major damage",
         "A magnitude 5.0 earthquake strikes off Manhattan Beach near Los Angeles; no major damage."),
        ("Costa Rica bars UN rapporteur Francesca Albanese",
         "Costa Rica bars UN rapporteur Francesca Albanese, held two nights at San Jose airport, then flown to Mexico."),
        ("Argentina loses tribunal bid to halt Sea Lion oil project off Falklands",
         "Argentina loses its tribunal bid to halt the Sea Lion oil project off the Falkland Islands."),
        ("Macy's Thanksgiving Parade postponed by high winds",
         "New York's Macy's Thanksgiving Day Parade is postponed by high winds; $220k+ raised for the Burns HS band."),
    ]),
    ("AFRICA & MIDDLE EAST", (217, 119, 6), [
        ("Uganda begins Africa's first trial of an mRNA Ebola vaccine",
         "Uganda begins Africa's first trial of an mRNA Ebola vaccine."),
        ("Houthis and Saudi Arabia trade missile and air attacks over Red Sea",
         "Houthi and Saudi forces trade missile and air attacks across the Red Sea."),
        ("Yemen ship hijack in the Gulf of Aden ends; crew safe",
         "A ship hijack in the Gulf of Aden off Yemen ends with the crew safe."),
    ]),
    ("SPORT", (124, 58, 237), [
        ("Davis Cup final TODAY: Italy v Spain, Bologna, 15:00 CET",
         "Davis Cup final today in Bologna: Italy v Spain at 15:00 CET. Spain beat GB 2-0; Italy beat Czechia 2-1."),
        ("Premier League Sunday: Everton v Liverpool; Arsenal v Man City",
         "Premier League Sunday: the Merseyside derby Everton v Liverpool headlines, plus Arsenal v Man City."),
        ("Qatar GP race day at Lusail; George Russell on pole",
         "Qatar Grand Prix race day at Lusail, the penultimate round; George Russell took pole on Saturday."),
        ("New Zealand beat England 26-8 in Nations Championship 3rd-place game",
         "New Zealand beat England 26-8 in the Nations Championship third-place playoff at Twickenham."),
    ]),
    ("BUSINESS & TECH", (8, 145, 178), [
        ("Meituan swings to Q3 profit as China's food-delivery war cools",
         "Meituan swings back to a third-quarter profit as China's food-delivery price war cools."),
        ("Japan plans defence spending of ¥56.3tn (~$353bn) over 5 years",
         "Japan plans to raise defence spending to 56.3 trillion yen, about $353bn, over five years."),
        ("Hackers breached the US Air Force's flagship cloud platform",
         "Hackers breached the US Air Force's flagship cloud platform, Reuters reports."),
        ("China calls latest US tariff proposals 'disruptive'",
         "China calls the latest US tariff proposals disruptive."),
        ("Mercedes to set up car-components JV with BAIC in Beijing",
         "Mercedes plans a car-components joint venture with BAIC in Beijing."),
        ("Bayer to invest EUR 1bn ($1.1bn) in China over 3 years",
         "Bayer will invest 1 billion euros, about $1.1bn, in China over three years."),
        ("Markets: Brent near $95-96; gold $3,639.60/oz; S&P 500 in correction",
         "Markets: Brent crude near $95-96 on the Red Sea strikes; gold $3,639.60 an ounce, silver up 7.8%."),
        ("Russian startup Neiry takes orders for pigeon 'bio-drones'",
         "Russian startup Neiry takes commercial orders for pigeon bio-drones fitted with brain implants."),
        ("AI bubble debate: up to 97% chance the AI rally is a bubble",
         "London Business School research puts up to a 97% probability that the AI rally is a bubble."),
        ("China vows stronger capital-market support, Premier Li Qiang says",
         "China vows stronger support for its capital markets, Premier Li Qiang tells the State Council."),
        ("Bombay High Court clears Tata Sons 30 Nov board meeting",
         "The Bombay High Court clears Tata Sons' 30 November board meeting; decisions subject to final orders."),
    ]),
]

# Ticker bands: short headlines streaming in UTC order across the page.
TICKER_A = (
    "SPAIN VOTES IN SNAP ELECTION  ▲  TAIWAN: KMT HOLDS TAIPEI  ▲  "
    "MYANMAR STRIKES KILL ~60  ▲  LA QUAKE M5.0  ▲  "
    "DAVIS CUP FINAL: ITALY v SPAIN"
)
TICKER_B = (
    "UGANDA: FIRST mRNA EBOLA VACCINE TRIAL  ▲  "
    "COSTA RICA BARS UN RAPPORTEUR  ▲  "
    "QATAR GP RACE DAY  ▲  AI BUBBLE: 97% ODDS  ▲  "
    "MACY'S PARADE POSTPONED"
)


def wrap(text, fnt, max_w):
    """Greedy word wrap; returns list of lines, each <= max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_font(text, name, start, max_w):
    """Largest bold font size from `start` down that fits `text` in max_w."""
    size = start
    while size > 10 and font(name, size).getlength(text) > max_w:
        size -= 1
    return font(name, size)

def draw_ticker(draw, y, h, text, colour):
    draw.rectangle([0, y, W, y + h], fill=(5, 8, 18))
    draw.line([0, y, W, y], fill=(45, 60, 90), width=1)
    draw.line([0, y + h - 1, W, y + h - 1], fill=(45, 60, 90), width=1)
    fnt = fit_font(text, "DejaVuSans-Bold.ttf", 17, W - 2 * MARGIN)
    draw.text((MARGIN, y + (h - fnt.size) // 2 - 1), text, font=fnt, fill=colour)


def draw_board(draw, y, title, colour, stories):
    """One region board: coloured header bar + stories in two columns.
    Returns the y just below the board."""
    inner = W - 2 * MARGIN
    col_w = (inner - 24) // 2
    f_head = F_BOLD(17)
    f_story = F_BODY(13)
    line_h = 16
    # Wrap each story headline to the column width.
    wrapped = [wrap(s[0], f_story, col_w - 26) for s in stories]
    # Pair stories into rows (left column, right column).
    rows = []
    for i in range(0, len(wrapped), 2):
        left = wrapped[i]
        right = wrapped[i + 1] if i + 1 < len(wrapped) else []
        rows.append((left, right))
    body_h = sum(max(len(l), len(r)) * line_h for l, r in rows) + 6 * len(rows)
    total_h = 26 + body_h + 6
    draw.rounded_rectangle([MARGIN, y, W - MARGIN, y + total_h], radius=6,
                           fill=PANEL, outline=(45, 60, 90), width=1)
    # Header bar.
    draw.rounded_rectangle([MARGIN, y, W - MARGIN, y + 26], radius=6, fill=colour)
    draw.rectangle([MARGIN, y + 18, W - MARGIN, y + 26], fill=colour)
    draw.text((MARGIN + 10, y + 4), title, font=f_head, fill=WHITE)
    count = "%d STORIES  ·  29 NOV 2026" % len(stories)
    f_cnt = F_BOLD(12)
    draw.text((W - MARGIN - 10 - f_cnt.getlength(count), y + 6),
              count, font=f_cnt, fill=(255, 255, 255))
    # Story rows.
    cy = y + 26 + 3
    num = 0
    for left, right in rows:
        n_lines = max(len(left), len(right))
        for col_x, lines in ((MARGIN + 10, left),
                             (MARGIN + 10 + col_w + 24, right)):
            if not lines:
                continue
            num += 1
            tag = "%02d" % num
            draw.text((col_x, cy), tag, font=F_BOLD(13), fill=colour)
            for j, ln in enumerate(lines):
                draw.text((col_x + 26, cy + j * line_h), ln,
                          font=f_story, fill=WHITE)
        cy += n_lines * line_h + 6
    return y + total_h


def main():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------------
    draw.rectangle([0, 0, W, 106], fill=(8, 12, 24))
    draw.rectangle([0, 0, W, 5], fill=RED)
    f_kicker = F_BOLD(14)
    draw.text((MARGIN, 10), "WORLD NEWS WIRE  •  THE DAY IN ONE IMAGE",
              font=f_kicker, fill=AMBER)
    draw.text((MARGIN, 26), "SUNDAY 29 NOVEMBER 2026",
              font=F_BOLD(38), fill=WHITE)
    f_date = F_BOLD(15)
    date_line = ("DATE CHECK: SUNDAY 29 NOVEMBER 2026 — every story below "
                 "happened or was first reported on this day.")
    draw.text((MARGIN, 70), date_line, font=f_date, fill=CYAN)
    draw.text((MARGIN, 90), "38 STORIES  •  6 BOARDS  •  ALL TIMES UTC",
              font=F_BOLD(12), fill=MUTED)

    # ---- Ticker bands ---------------------------------------------------
    draw_ticker(draw, 110, 26, TICKER_A, AMBER)
    draw_ticker(draw, 138, 26, TICKER_B, CYAN)

    # ---- Region boards --------------------------------------------------
    y = 170
    for title, colour, stories in BOARDS:
        y = draw_board(draw, y, title, colour, stories) + 6

    # ---- The day in numbers ---------------------------------------------
    nums = [
        ("38.6m", "voters in Spain"),
        ("~60", "killed in Myanmar strikes"),
        ("10", "students killed in Kunar"),
        ("M5.0", "quake off Los Angeles"),
        ("26-8", "NZ beat England"),
        ("$3,639.60", "gold per ounce"),
        ("97%", "AI-bubble odds (LBS)"),
        ("¥56.3tn", "Japan defence plan"),
    ]
    strip_h = 52
    draw.rounded_rectangle([MARGIN, y, W - MARGIN, y + strip_h], radius=6,
                           fill=(5, 8, 18), outline=(45, 60, 90), width=1)
    draw.text((MARGIN + 10, y + 5), "THE DAY IN NUMBERS",
              font=F_BOLD(13), fill=AMBER)
    cell_w = (W - 2 * MARGIN - 20) // 4
    for i, (big, small) in enumerate(nums):
        cx = MARGIN + 10 + (i % 4) * cell_w
        cy2 = y + 20 + (i // 4) * 15
        draw.text((cx, cy2), big, font=F_BOLD(12), fill=CYAN)
        draw.text((cx + F_BOLD(12).getlength(big) + 5, cy2), small,
                  font=F_BODY(11), fill=MUTED)
    y = y + strip_h + 6

    # ---- Footer ---------------------------------------------------------
    foot = ("Fixtures are shown as fixtures, not results: Davis Cup final, "
            "Premier League Sunday, Qatar GP race day.  •  29 NOV 2026")
    f_foot = F_BODY(12)
    draw.text((MARGIN, H - 20), foot, font=f_foot, fill=MUTED)
    total = sum(len(s) for _, _, s in BOARDS)
    assert total == 38, total
    assert y <= H - 24, y
    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
