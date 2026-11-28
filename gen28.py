#!/usr/bin/env python3
"""THE SATURDAY LEDGER — one-page 1024x1024 digest of Saturday 28 November 2026."""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (245, 239, 224)
NAVY = (23, 42, 74)
RED = (158, 27, 34)
GOLD = (183, 134, 44)
INK = (40, 38, 33)
MUTE = (112, 107, 96)
RULE = (215, 207, 189)
DOT = (90, 90, 90)

FD = "/usr/share/fonts/truetype/dejavu/"
def F(n, s): return ImageFont.truetype(FD + n, s)
def SB(s): return F("DejaVuSerif-Bold.ttf", s)
def SR(s): return F("DejaVuSerif.ttf", s)
def NB(s): return F("DejaVuSans-Bold.ttf", s)
def NS(s): return F("DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, font, width):
    rows, run = [], ""
    for word in text.split():
        trial = (run + " " + word).strip()
        if d.textlength(trial, font=font) <= width:
            run = trial
        else:
            if run:
                rows.append(run)
            run = word
    if run:
        rows.append(run)
    return rows

def para(x, y, text, font, width, color=INK, lead=None, maxlines=None):
    lead = lead or int(font.size * 1.22)
    rows = wrap(text, font, width)
    if maxlines and len(rows) > maxlines:
        rows = rows[:maxlines]
        rows[-1] = rows[-1].rstrip(" ,;") + "…"
    for k, row in enumerate(rows):
        d.text((x, y + k * lead), row, font=font, fill=color)
    return y + len(rows) * lead

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 92], fill=NAVY)
d.rectangle([0, 92, W, 97], fill=GOLD)
d.text((24, 14), "THE SATURDAY LEDGER", font=SB(40), fill=PAPER)
d.text((28, 62), "SATURDAY, NOVEMBER 28, 2026", font=NB(14), fill=GOLD)
d.text((W - 24 - d.textlength("WORLD EDITION · No. 347", font=SR(15)), 18),
       "WORLD EDITION · No. 347", font=SR(15), fill=PAPER)
d.text((W - 24 - d.textlength("42 STORIES · 7 REGIONS · EVERY ITEM DATED", font=NS(10)), 62),
       "42 STORIES · 7 REGIONS · EVERY ITEM DATED", font=NS(10), fill=(198, 204, 218))
# ---------------------------------------------------------------- hero stories
HEROES = [
 ("ATLANTIC RULING",
  "Sea Lion drilling cleared as tribunal rejects Argentina 18-3",
  "In Hamburg the International Tribunal for the Law of the Sea voted 18-3 on Saturday against Argentina's bid to halt the Sea Lion oil project off the Falkland Islands. London called the ruling vindication; Buenos Aires pledged fresh sanctions and Milei vowed to punish firms involved.",
  "AP · THE LA POST · NOV 28", "rig"),
 ("GULF EXCHANGE",
  "Saudi missile shield holds as Riyadh and Sanaa trade strikes",
  "Saudi air defences intercepted a Houthi cruise missile bound for Riyadh on Saturday, after alerts in Jazan and Khamis Mushait. Houthi media reported Saudi strikes on Sanaa's Bir Abu Shamlah quarter wounding 13, and a fire at a Mokha power plant.",
  "REUTERS · THE HINDU · ANADOLU · NOV 28", "shield"),
 ("DRONE WAR",
  "460 drones race at Moscow as Ukraine fires its first laser kill",
  "Moscow's mayor said air defences downed over 460 Ukrainian drones launched at the capital overnight. Kyiv's Brave1 group reported the first laser downing of a Russian jet drone by the Blysk system, while Dnipro's transport network was struck and five people hurt.",
  "EURONEWS · DW · NOV 28", "laser"),
]

HY, HW = 110, 322
HX = [24, 24 + HW + 17, 24 + 2 * (HW + 17)]

def tile_rig(x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=NAVY)
    d.rectangle([x + s*0.30, y + s*0.20, x + s*0.46, y + s*0.80], fill=GOLD)
    d.rectangle([x + s*0.50, y + s*0.34, x + s*0.66, y + s*0.80], fill=GOLD)
    d.line([x + s*0.20, y + s*0.80, x + s*0.86, y + s*0.80], fill=RED, width=3)
    d.ellipse([x + s*0.60, y + s*0.12, x + s*0.78, y + s*0.30], outline=RED, width=3)

def tile_shield(x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=NAVY)
    d.polygon([(x+s*0.5, y+s*0.14), (x+s*0.84, y+s*0.30), (x+s*0.74, y+s*0.72),
               (x+s*0.5, y+s*0.88), (x+s*0.26, y+s*0.72), (x+s*0.16, y+s*0.30)],
              outline=GOLD, width=3)
    for k in (0.34, 0.50):
        d.line([x + s*0.5, y + s*k, x + s*0.72, y + s*k], fill=RED, width=3)
    d.line([x + s*0.5, y + s*0.30, x + s*0.5, y + s*0.66], fill=RED, width=3)

def tile_laser(x, y, s):
    d.rectangle([x, y, x + s, y + s], fill=NAVY)
    d.line([x + s*0.16, y + s*0.84, x + s*0.80, y + s*0.24], fill=GOLD, width=3)
    d.line([x + s*0.10, y + s*0.90, x + s*0.62, y + s*0.34], fill=RED, width=2)
    d.ellipse([x + s*0.68, y + s*0.12, x + s*0.84, y + s*0.28], fill=RED)

TILES = {"rig": tile_rig, "shield": tile_shield, "laser": tile_laser}

def hero(x, n, kicker, head, body, src, kind):
    top = HY
    bot = HY + 248
    d.rectangle([x, top, x + HW, bot], outline=NAVY, width=2)
    d.rectangle([x, top, x + HW, top + 5], fill=RED)
    TILES[kind](x + 12, top + 16, 78)
    d.text((x + 100, top + 18), kicker, font=NB(11), fill=RED)
    para(x + 100, top + 36, head, SB(15), HW - 112, NAVY, lead=19, maxlines=4)
    para(x + 12, top + 118, body, NS(11), HW - 24, INK, lead=14, maxlines=7)
    d.line([x + 12, top + 228, x + HW - 12, top + 228], fill=RULE)
    d.text((x + 12, top + 231), src, font=NS(9), fill=MUTE)
    d.rectangle([x + 3, top + 3, x + 22, top + 22], fill=GOLD)
    d.text((x + 9, top + 6), str(n), font=NB(13), fill=NAVY)

for i, (k, hd, bd, src, kind) in enumerate(HEROES):
    hero(HX[i], i + 1, k, hd, bd, src, kind)

# ---------------------------------------------------------------- card grid
CARDS = [
 ("ship", "US ENFORCES IRAN BLOCKADE", "CENTCOM disabled the Pacific Archer in the Gulf of Oman; six ships stopped, 158 redirected.", "MID-EAST · NOV 28"),
 ("school", "KUNAR BLAST HITS SCHOOL", "An explosion at a school in eastern Afghanistan killed 10 and wounded over 110, mostly children.", "ASIA · NOV 28"),
 ("euro", "EU BUDGET TALKS COLLAPSE", "Leaders left Brussels without a deal on the €1.78tn plan after €204bn of cuts; €45bn Ukraine loan stalls.", "EUROPE · NOV 28"),
 ("gavel", "NAIROBI COURT PAYS JOURNALIST", "Kenya's court awarded Catherine Wanjeri Ksh1.5M over her 2024 protest shooting.", "AFRICA · NOV 28"),
 ("cup", "JAMAICA REACHES WORLD CUP", "The Reggae Girlz routed Costa Rica to book a Women's World Cup berth.", "AMERICAS · NOV 28"),
 ("chart", "FRANCE SLIPS INTO RECESSION", "The French economy shrank 0.2% in the third quarter — a technical recession, data showed.", "EUROPE · NOV 28"),
]

GY0, CW, CH = 372, HW, 92

def glyph(kind, x, y, s):
    c = NAVY
    if kind == "ship":
        d.rectangle([x + s*0.12, y + s*0.52, x + s*0.82, y + s*0.72], fill=c)
        d.polygon([(x+s*0.82, y+s*0.52), (x+s*0.96, y+s*0.62), (x+s*0.82, y+s*0.72)], fill=c)
        d.rectangle([x + s*0.38, y + s*0.30, x + s*0.58, y + s*0.52], fill=RED)
    elif kind == "school":
        d.polygon([(x+s*0.5, y+s*0.12), (x+s*0.9, y+s*0.38), (x+s*0.1, y+s*0.38)], fill=c)
        d.rectangle([x + s*0.2, y + s*0.38, x + s*0.8, y + s*0.86], outline=c, width=3)
        d.line([x + s*0.30, y + s*0.55, x + s*0.44, y + s*0.72], fill=RED, width=3)
        d.line([x + s*0.44, y + s*0.55, x + s*0.30, y + s*0.72], fill=RED, width=3)
    elif kind == "euro":
        d.ellipse([x + s*0.1, y + s*0.1, x + s*0.9, y + s*0.9], outline=c, width=3)
        for k in range(5):
            yy = y + s*0.26 + k * s*0.12
            d.line([x + s*0.34, yy, x + s*0.66, yy], fill=RED, width=3)
    elif kind == "gavel":
        d.line([x + s*0.2, y + s*0.85, x + s*0.8, y + s*0.85], fill=c, width=3)
        d.line([x + s*0.30, y + s*0.30, x + s*0.62, y + s*0.62], fill=c, width=6)
        d.line([x + s*0.22, y + s*0.34, x + s*0.42, y + s*0.16], fill=GOLD, width=8)
    elif kind == "cup":
        d.arc([x + s*0.18, y + s*0.12, x + s*0.82, y + s*0.60], 200, 340, fill=c, width=4)
        d.rectangle([x + s*0.42, y + s*0.55, x + s*0.58, y + s*0.74], fill=RED)
        d.rectangle([x + s*0.30, y + s*0.74, x + s*0.70, y + s*0.82], fill=c)
    elif kind == "chart":
        for k, hgt in enumerate((0.35, 0.6, 0.85)):
            d.rectangle([x + s*0.16 + k*s*0.24, y + s - s*hgt - s*0.12,
                         x + s*0.32 + k*s*0.24, y + s*0.88], fill=c if k < 2 else RED)
        d.line([x + s*0.12, y + s*0.88, x + s*0.88, y + s*0.88], fill=c, width=2)

for i, (kind, lead, body, tag) in enumerate(CARDS):
    col, row = i % 3, i // 3
    x = HX[col]
    y = GY0 + row * (CH + 9)
    d.rectangle([x, y, x + CW, y + CH], outline=NAVY, width=1)
    d.rectangle([x, y, x + 4, y + CH], fill=GOLD)
    glyph(kind, x + 12, y + 14, 58)
    para(x + 82, y + 10, lead, SB(12), CW - 92, NAVY, lead=14, maxlines=2)
    para(x + 82, y + 40, body, NS(10), CW - 92, INK, lead=12, maxlines=3)
    d.text((x + 82, y + CH - 16), tag, font=NS(8), fill=MUTE)

# ---------------------------------------------------------------- world map
MX, MY, CELL = 30, 588, 10
MAPROWS = [
 "         ## #   ######  #        #### #####  ##    ### ##  ##  #",
 "    ##  ###  ## ########  ##    ######## ####  ## ####### ##### #",
 "   ##### ####  ##########  ##  #########  ###  ########## #####  ",
 "  ##########   ########     # ########     #######  ######  ##   ",
 "   ########      ####      ####  ###       ######    ####    #   ",
 "    ######        ##      #####           ###  ##     ##        #",
 "     ####          #      #####        #  ##    #      #  #   ###",
 "      ###                    ####      #   ##      #     ## #####",
 "       ## #                   ###            #       ##    ##### ",
 "        ###                   ##  #                ###      ###  ",
 "        ####                   ## ##               ##        #   ",
 "         ###      ####          ####      #       ##     #      ",
 "          ##     ######         ###      ###      #      ##     ",
 "           #     #######         ##       #              ###    ",
 "           #      #####          #                          #   ",
 "            #      ###          ##      ##            #     ##  ",
 "                    ##          ###      #            ##   #### ",
 "                     #           ##              ##     ##  ### ",
]

PINS = [
    (11, 4, "HAMBURG RULING"), (16, 12, "FALKLANDS RULING"),
    (13, 5, "QUEBEC RULING"), (17, 5, "NEW YORK BLOCKADE"),
    (27, 4, "BRUSSELS SUMMIT"), (28, 11, "NAIROBI AWARD"),
    (33, 6, "RIYADH MISSILE"), (34, 5, "KUWAIT SUMMONS"),
    (36, 5, "KUNAR BLAST"), (46, 6, "MOSCOW DRONES"),
    (50, 9, "MANILA TRIAL"), (55, 6, "CHRISTCHURCH TEST"),
    (52, 14, "DAVIS CUP BOLOGNA"), (56, 15, "NZ DEADLOCK"),
]

for r, row in enumerate(MAPROWS):
    for c, ch in enumerate(row):
        if ch == "#":
            px, py = MX + c * CELL, MY + r * CELL
            d.ellipse([px, py, px + 3, py + 3], fill=DOT)

for c, r, label in PINS:
    px, py = MX + c * CELL + 1, MY + r * CELL + 1
    d.polygon([(px, py - 9), (px + 5, py), (px, py + 4), (px - 5, py)], fill=RED)
    d.ellipse([px - 2, py - 5, px + 2, py - 1], fill=PAPER)

LEG_X = 700
d.text((LEG_X, MY - 4), "WHERE THE DAY HAPPENED", font=NB(12), fill=NAVY)
LEGEND = [
    ("EUROPE", 10), ("MIDDLE EAST", 8), ("AFRICA", 8),
    ("NORTH AMERICA", 6), ("ASIA-PACIFIC", 5), ("SOUTH AMERICA", 3), ("OCEANIA", 2),
]
for k, (name, n) in enumerate(LEGEND):
    yy = MY + 22 + k * 17
    d.polygon([(LEG_X, yy + 6), (LEG_X + 6, yy + 10), (LEG_X, yy + 14), (LEG_X - 6, yy + 10)], fill=RED)
    d.text((LEG_X + 12, yy + 2), name, font=NS(10), fill=INK)
    d.text((LEG_X + 132, yy + 2), str(n), font=NB(10), fill=RED)
d.line([LEG_X, MY + 22 + 7 * 17 + 6, W - 24, MY + 22 + 7 * 17 + 6], fill=RULE)
d.text((LEG_X, MY + 22 + 7 * 17 + 14), "PINNED EVENTS · DOTS = LANDFALL OF THE DAY'S NEWS",
       font=NS(8), fill=MUTE)

# ---------------------------------------------------------------- ALSO list
ALSO = [
 ("LAGOS SENATOR DIES", "Idiat Adebule, 56, mourned nationwide"),
 ("GHANA QUEENS EYE SLOT", "Black Queens fired up for qualifier"),
 ("BANYANA EDGE TAIPEI", "South Africa win 1-0 in Morocco"),
 ("SEPA BILL ADVANCES", "Kyiv readies payment-zone accession"),
 ("AIR CONTROL EXTENDED", "EUROCONTROL backs Kyiv skies to 2028"),
 ("$676M BANK PACKAGE", "World Bank signs Ukraine deals"),
 ("GRAIN CONFERENCE", "Kyiv pitches Black Sea ceasefire"),
 ("LONG-RANGE RECORD", "Ukraine's deep strikes top 4 years"),
 ("DNIPRO STRUCK", "Transport hit, five people hurt"),
 ("MSF MOURNS WATCHMEN", "Two killed near Gaza clinic"),
 ("BALLISTIC INTERCEPTED", "Coalition destroys southern missile"),
 ("OIL SNAPS STREAK", "Brent logs first weekly gain"),
 ("HUNGER WARNING", "UN flags 16 countries at risk"),
 ("BILL 21 UPHELD", "Top court backs Quebec secular law"),
 ("ECB SUCCESSOR NAMED", "De Cos to take over from Lagarde"),
 ("NZ COALITION SHORT", "Final tally leaves one seat adrift"),
 ("GAMBIA SETS VOTE", "Barrow seeks third term Dec 5"),
 ("DUTERTE TRIAL LOOMS", "ICC case enters final approach"),
 ("AI GUARDRAILS PUSHED", "Labor warns of Black Friday bots"),
 ("MILLION SATELLITES OK'D", "FCC clears orbital data centres"),
 ("CAIRO CRASH PROBE", "Driver held after 31 die"),
 ("ITALY IN DAVIS FINAL", "Musetti doubles clinches 2-1"),
 ("NZ 330-8 IN TEST", "Black Caps bat on at Christchurch"),
 ("RARE-EARTH RESERVES", "France plans strategic mineral stock"),
 ("EXXON'S $4B ANGOLA", "Block 15 redevelopment approved"),
 ("AfDB PRICES BOND", "SEK 1bn sale funds African projects"),
 ("BENIN HPV CATCH-UP", "320,000 girls queue for vaccine"),
 ("CAMPUS AI DEBATE", "Cameroon matriculates 10,000 freshmen"),
 ("TORRE-PACHECO VOTES", "Spanish town tests far-right pull"),
 ("WEST BANK MEDICS", "NGOs report rising attacks on crews"),
]

AY, ROWH = 812, 10
COLW = (W - 48) // 2
per_col = 16
for i, (lead, desc) in enumerate(ALSO):
    col = i // per_col
    x = 24 + col * COLW
    y = AY + (i % per_col) * ROWH
    d.rectangle([x, y, x + 14, y + 8], fill=NAVY)
    d.text((x + 4, y - 1), str(i + 1), font=NB(7), fill=PAPER)
    seg1 = lead + " "
    d.text((x + 18, y - 1), seg1, font=NB(8), fill=INK)
    off = 18 + d.textlength(seg1, font=NB(8))
    d.text((x + off, y - 1), "— " + desc, font=NS(8), fill=(74, 70, 62))

# ---------------------------------------------------------------- footer
d.rectangle([0, H - 40, W, H], fill=NAVY)
d.text((24, H - 30), "SOURCES: AP · REUTERS · EURONEWS · THE HINDU · ANADOLU · THE LA POST · DUMPLING NEWS · THE STAR",
       font=NS(9), fill=(200, 206, 220))
d.text((W - 24 - d.textlength("REPORTED NOV 27-28, 2026 · COMPILED 28 NOV 2026", font=NS(9)),
       H - 30), "REPORTED NOV 27-28, 2026 · COMPILED 28 NOV 2026", font=NS(9), fill=GOLD)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(OUT, "JPEG", quality=88, optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
