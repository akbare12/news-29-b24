#!/usr/bin/env python3
"""Render the NEWS-29 front page (1024x1024) with PIL. Deterministic."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

NAVY = (16, 32, 64)
NAVY2 = (24, 48, 92)
CREAM = (250, 244, 230)
PAPER = (253, 250, 242)
INK = (20, 20, 20)
GREY = (90, 90, 90)
RED = (180, 30, 30)
BLUE = (30, 90, 180)
GOLD = (200, 150, 30)
GREEN = (30, 130, 60)
TEAL = (20, 120, 120)
SKY = (170, 205, 235)
SAND = (232, 210, 170)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIFB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def txt(draw, x, y, s, font, fill=INK, anchor="la"):
    draw.text((x, y), s, font=font, fill=fill, anchor=anchor)


def badge(draw, x, y, label, color):
    f = F(SANSB, 9)
    w = draw.textlength(label, font=f) + 10
    draw.rounded_rectangle([x, y, x + w, y + 14], 3, fill=color)
    txt(draw, x + 5, y + 2, label, f, fill=(255, 255, 255))
    return w


BADGE_COL = {"OFFICIAL": (20, 90, 60), "CONFIRMED": (20, 80, 160),
             "REPORTED": (170, 110, 10), "CLAIM": (170, 40, 40)}


def scene(draw, cid, x, y, w, h):
    """Draw a small pictorial scene for card cid in box (x,y,w,h)."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    if cid == 2:  # Hormuz: sea, 3 tankers, mines
        draw.rectangle([x, y + h * 0.55, x + w, y + h], fill=(30, 90, 160))
        for i, tx in enumerate((0.12, 0.42, 0.70)):
            bx = x + w * tx
            draw.rectangle([bx, y + h * 0.42, bx + w * 0.24, y + h * 0.58],
                           fill=(60, 60, 60))
            draw.rectangle([bx + w * 0.08, y + h * 0.30, bx + w * 0.13,
                            y + h * 0.42], fill=(90, 90, 90))
        for mx in (0.30, 0.62, 0.88):
            cx, cy = x + w * mx, y + h * 0.72
            draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(20, 20, 20))
    elif cid == 3:  # Kyiv: flag + dove
        draw.rectangle([x, y, x + w, y + h * 0.5], fill=(40, 110, 200))
        draw.rectangle([x, y + h * 0.5, x + w, y + h], fill=(250, 210, 40))
        draw.ellipse([x + w * 0.38, y + h * 0.22, x + w * 0.62, y + h * 0.55],
                     fill=(255, 255, 255))
        draw.polygon([(x + w * 0.60, y + h * 0.32), (x + w * 0.86, y + h * 0.18),
                      (x + w * 0.62, y + h * 0.45)], fill=(255, 255, 255))
    elif cid == 4:  # Shenzhou: capsule + parachute over desert
        draw.rectangle([x, y + h * 0.62, x + w, y + h], fill=(220, 180, 120))
        draw.pieslice([x + w * 0.30, y + h * 0.02, x + w * 0.70, y + h * 0.42],
                      180, 360, fill=(220, 60, 40))
        draw.line([x + w * 0.38, y + h * 0.40, x + w * 0.46, y + h * 0.58],
                  fill=(60, 60, 60), width=2)
        draw.line([x + w * 0.62, y + h * 0.40, x + w * 0.54, y + h * 0.58],
                  fill=(60, 60, 60), width=2)
        draw.ellipse([x + w * 0.44, y + h * 0.56, x + w * 0.56, y + h * 0.74],
                     fill=(200, 200, 200))
    elif cid == 5:  # Bern: ballot box + Swiss cross
        draw.rectangle([x, y + h * 0.60, x + w, y + h], fill=(120, 170, 110))
        draw.rectangle([x + w * 0.34, y + h * 0.30, x + w * 0.66, y + h * 0.72],
                       fill=(200, 60, 60))
        draw.rectangle([x + w * 0.42, y + h * 0.18, x + w * 0.58, y + h * 0.30],
                       fill=(255, 255, 255))
        draw.rectangle([x + w * 0.47, y + h * 0.40, x + w * 0.53, y + h * 0.62],
                       fill=(255, 255, 255))
        draw.rectangle([x + w * 0.44, y + h * 0.48, x + w * 0.56, y + h * 0.54],
                       fill=(255, 255, 255))
    elif cid == 6:  # Jerusalem: dome + wall
        draw.rectangle([x, y + h * 0.62, x + w, y + h], fill=(215, 190, 150))
        draw.pieslice([x + w * 0.36, y + h * 0.10, x + w * 0.64, y + h * 0.55],
                      180, 360, fill=(200, 160, 60))
        draw.rectangle([x + w * 0.36, y + h * 0.52, x + w * 0.64, y + h * 0.66],
                       fill=(230, 220, 200))
        for i in range(5):
            bx = x + w * (0.08 + i * 0.18)
            draw.rectangle([bx, y + h * 0.68, bx + w * 0.12, y + h * 0.86],
                           fill=(200, 175, 135))
    elif cid == 7:  # Kohlu: mountains + trucks
        draw.polygon([(x, y + h), (x + w * 0.30, y + h * 0.18),
                      (x + w * 0.60, y + h)], fill=(120, 100, 80))
        draw.polygon([(x + w * 0.45, y + h), (x + w * 0.72, y + h * 0.08),
                      (x + w, y + h)], fill=(90, 75, 60))
        draw.rectangle([x + w * 0.12, y + h * 0.66, x + w * 0.36, y + h * 0.86],
                       fill=(180, 60, 40))
        draw.rectangle([x + w * 0.60, y + h * 0.66, x + w * 0.84, y + h * 0.86],
                       fill=(40, 90, 160))
        for cx in (0.18, 0.30, 0.66, 0.78):
            draw.ellipse([x + w * cx - 4, y + h * 0.84, x + w * cx + 4,
                          y + h * 0.92], fill=(20, 20, 20))
    elif cid == 8:  # Sudan: drone over desert town
        draw.rectangle([x, y + h * 0.62, x + w, y + h], fill=(225, 195, 140))
        for i in range(4):
            bx = x + w * (0.06 + i * 0.24)
            draw.rectangle([bx, y + h * 0.66, bx + w * 0.18, y + h * 0.88],
                           fill=(190, 160, 110))
        draw.ellipse([x + w * 0.44, y + h * 0.22, x + w * 0.56, y + h * 0.38],
                     fill=(50, 50, 50))
        draw.line([x + w * 0.36, y + h * 0.30, x + w * 0.64, y + h * 0.30],
                  fill=(50, 50, 50), width=2)
        draw.line([x + w * 0.50, y + h * 0.38, x + w * 0.50, y + h * 0.52],
                  fill=(50, 50, 50), width=2)
    elif cid == 9:  # Crete: sea + boats
        draw.rectangle([x, y + h * 0.50, x + w, y + h], fill=(30, 110, 180))
        for i, bx in enumerate((0.10, 0.45, 0.72)):
            px = x + w * bx
            draw.polygon([(px, y + h * 0.62), (px + w * 0.10, y + h * 0.30),
                          (px + w * 0.20, y + h * 0.62)], fill=(255, 255, 255))
            draw.rectangle([px, y + h * 0.62, px + w * 0.20, y + h * 0.74],
                           fill=(200, 80, 40) if i != 1 else (40, 120, 80))
    elif cid == 10:  # Bangladesh: street crowd + barricade
        draw.rectangle([x, y + h * 0.62, x + w, y + h], fill=(110, 110, 110))
        for i in range(6):
            cx = x + w * (0.10 + i * 0.15)
            draw.ellipse([cx - 5, y + h * 0.34, cx + 5, y + h * 0.48],
                         fill=(240, 200, 160))
            draw.rectangle([cx - 6, y + h * 0.48, cx + 6, y + h * 0.72],
                           fill=((200, 60, 60), (40, 90, 160), (30, 130, 60))[i % 3])
        draw.rectangle([x + w * 0.05, y + h * 0.74, x + w * 0.95, y + h * 0.82],
                       fill=(230, 180, 40))
    elif cid == 11:  # Bologna: tennis court + trophy
        draw.rectangle([x, y + h * 0.45, x + w, y + h], fill=(60, 140, 90))
        draw.line([x, y + h * 0.45, x + w, y + h * 0.45], fill=(255, 255, 255),
                  width=2)
        draw.line([x + w * 0.50, y + h * 0.45, x + w * 0.50, y + h],
                  fill=(255, 255, 255), width=2)
        draw.ellipse([x + w * 0.66, y + h * 0.12, x + w * 0.78, y + h * 0.30],
                     fill=(220, 200, 40))
        draw.polygon([(x + w * 0.20, y + h * 0.14), (x + w * 0.30, y + h * 0.14),
                      (x + w * 0.28, y + h * 0.34), (x + w * 0.22, y + h * 0.34)],
                     fill=(220, 200, 40))
    elif cid == 12:  # Quito: ballot box + Andes
        draw.polygon([(x, y + h), (x + w * 0.25, y + h * 0.20),
                      (x + w * 0.50, y + h)], fill=(100, 130, 90))
        draw.polygon([(x + w * 0.50, y + h), (x + w * 0.78, y + h * 0.10),
                      (x + w, y + h)], fill=(80, 110, 75))
        draw.rectangle([x + w * 0.38, y + h * 0.52, x + w * 0.62, y + h * 0.86],
                       fill=(40, 90, 160))
        draw.rectangle([x + w * 0.46, y + h * 0.40, x + w * 0.54, y + h * 0.52],
                       fill=(255, 255, 255))
    elif cid == 13:  # Cape Canaveral: rocket launch
        draw.rectangle([x, y + h * 0.70, x + w, y + h], fill=(140, 160, 140))
        draw.polygon([(x + w * 0.50, y + h * 0.08), (x + w * 0.58, y + h * 0.34),
                      (x + w * 0.42, y + h * 0.34)], fill=(220, 60, 40))
        draw.rectangle([x + w * 0.44, y + h * 0.34, x + w * 0.56, y + h * 0.62],
                       fill=(240, 240, 240))
        draw.polygon([(x + w * 0.50, y + h * 0.62), (x + w * 0.60, y + h * 0.86),
                      (x + w * 0.40, y + h * 0.86)], fill=(250, 180, 40))
        draw.ellipse([x + w * 0.30, y + h * 0.80, x + w * 0.70, y + h * 0.98],
                     fill=(220, 220, 220))


def hero_scene(draw, x, y, w, h):
    """Spain parliament + seat semicircle, big centre hero scene."""
    draw.rectangle([x, y, x + w, y + h], fill=(205, 225, 240))
    # seat semicircle (upper half, left to right): PP, UPN, Vox, PSOE, Others
    cx, cy, r = x + w * 0.50, y + h * 0.74, h * 0.42
    a0 = 180.0
    for count, col in [(132, (30, 90, 180)), (2, (90, 140, 220)),
                       (52, (40, 140, 70)), (116, (200, 50, 50)),
                       (48, (150, 150, 150))]:
        a1 = a0 + 180.0 * count / 350.0
        draw.pieslice([cx - r, cy - r, cx + r, cy + r], a0, a1, fill=col)
        a0 = a1
    draw.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=(255, 255, 255))
    draw.text((cx, cy - 1), "186", font=F(SANSB, 13), fill=NAVY, anchor="mm")
    # parliament building below
    by = y + h * 0.80
    draw.rectangle([x + w * 0.06, by, x + w * 0.94, y + h], fill=(235, 225, 200))
    draw.polygon([(x + w * 0.38, by - 8), (x + w * 0.62, by - 8),
                  (x + w * 0.50, by - 18)], fill=(220, 205, 175))
    for i in range(7):
        px = x + w * (0.12 + i * 0.12)
        draw.rectangle([px, by + 3, px + 8, y + h - 2], fill=(200, 185, 150))


CARDS = [
    # num, place, region, field, badge, headline, body, source, callout
    (2, "Strait of Hormuz", "MIDDLE EAST", "CONFLICT", "CLAIM",
     "Iran's Guards say 3 tankers hit mines in Hormuz",
     "Not verified: US says main lanes are clear. Sun 29 Nov.",
     "Tasnim · Al Jazeera · CENTCOM", "3 TANKERS"),
    (3, "Kyiv", "EASTERN EUROPE", "DIPLOMACY", "CONFIRMED",
     "Zelensky offers a ceasefire on the current front line",
     "\u201cA very careful compromise,\u201d he says. About 08:00 UTC report.",
     "Al Jazeera · Kyiv Post", "CEASEFIRE OFFER"),
    (4, "Inner Mongolia", "ASIA-PACIFIC", "SPACE", "OFFICIAL",
     "Shenzhou-23 lands with Pakistan's first astronaut",
     "189 days in orbit for two of the three crew. 21:21 UTC landing.",
     "Xinhua · CMSA · RTHK", "LANDED 21:21 UTC"),
    (5, "Bern", "EUROPE", "REFERENDUM", "OFFICIAL",
     "Swiss voters ease limits on arms exports",
     "54.3% yes in the national referendum. 11:00 UTC polls close.",
     "swissinfo · AFP", "54.3% YES"),
    (6, "Jerusalem", "MIDDLE EAST", "SECURITY", "OFFICIAL",
     "Israel backs pilot deployment of Gaza stabilisation force",
     "Its task: disarm Hamas. Ben-Gvir votes no. Sun 29 Nov.",
     "France 24 · CNBC · Arab News", "PILOT APPROVED"),
    (7, "Kohlu, Pakistan", "SOUTH ASIA", "ATTACK", "CONFIRMED",
     "Gunmen kill 11 coal miners in Balochistan",
     "11 dead, taken from two trucks, police say. Sun 29 Nov.",
     "Reuters · Dawn · Arab News", "11 MINERS KILLED"),
    (8, "West Kordofan, Sudan", "AFRICA", "CONFLICT", "REPORTED",
     "Drone strikes kill 14 civilians in Sudan",
     "14 dead: 8 in a car, 6 in a restaurant. Sun 29 Nov.",
     "AFP · Sudan Tribune", "14 KILLED"),
    (9, "Crete, Greece", "EUROPE", "MIGRATION", "OFFICIAL",
     "Crete sees 2,027 migrant arrivals in one day",
     "2,027 in 24 h, most this year, minister says. Sun 29 Nov.",
     "Kathimerini · AA · Greek Herald", "2,027 ARRIVALS"),
    (10, "Shariatpur, Bangladesh", "SOUTH ASIA", "UNREST", "CONFIRMED",
     "Lockdown clashes kill 2 in Bangladesh",
     "2 dead as Awami League lockdown begins. Sun 29 Nov.",
     "Dhaka Tribune · TBS · ANI", "2 KILLED"),
    (11, "Bologna, Italy", "EUROPE", "SPORT", "OFFICIAL",
     "Italy beat Spain to win a 4th straight Davis Cup",
     "Italy 2-1 Spain, their 4th title in a row. About 22:00 UTC title won.",
     "ITF · Tennis Majors", "ITALY 2-1 SPAIN"),
    (12, "Quito, Ecuador", "LATIN AMERICA", "ELECTION", "CONFIRMED",
     "Ecuador votes early for mayors; Quito mayor Muñoz leads",
     "39.9% for Muñoz; 79% of tallies counted. 22:00 UTC polls close.",
     "Primicias · Vistazo · Extra", "PARTIAL COUNT"),
    (13, "Cape Canaveral, USA", "NORTH AMERICA", "SPACE", "OFFICIAL",
     "SpaceX launches Cygnus XL cargo ship to the ISS",
     "About 11,000 lb of cargo; due at ISS 1 Dec. 15:47 UTC launch.",
     "NASA · SpaceX · Space.com", "LAUNCHED 15:47 UTC"),
]

BRIEFS = [
    (14, "Kyiv: 101 of 140 Russian drones downed", "Air Force"),
    (15, "Ukraine: Russian strikes kill at least 3", "AP"),
    (16, "Moscow: says it downed 1,017 drones — CLAIM", "MoD"),
    (17, "Russia: drones hit a rubber factory", "Kyiv Independent"),
    (18, "Albania: second day of street clashes", "Euronews"),
    (19, "Moldova: Gagauzia elects a governor", "Moldova 1"),
    (20, "Vatican: Pope Leo XIV opens Advent", "Vatican News"),
    (21, "Football: Arsenal 2-2 Man City", "Premier League"),
    (22, "Rugby: France beat South Africa 40-34", "AP"),
    (23, "MotoGP: Fernandez wins in Valencia", "MotoGP"),
    (24, "Chess: Sindarov leads Gukesh 3-2 in Geneva", "FIDE"),
    (25, "Israel: Netanyahu-Eisenkot talks fail", "Reuters"),
    (26, "Riyadh: says it downed 3 missiles — CLAIM", "Coalition"),
    (27, "Pakistan: to send troops to Saudi Arabia", "AP"),
    (28, "Gulf: US says it hit Iran mine boat — CLAIM", "CENTCOM"),
    (29, "Iran: says US drone hit a fishing boat — CLAIM", "Xinhua"),
    (30, "Jordan: church attack toll rises to 10", "Petra"),
    (31, "OPEC+: puts off 2027 quotas until June", "OPEC"),
    (32, "Formula 1: Antonelli wins Qatar Grand Prix", "F1"),
    (33, "Kazakhstan: council elections, 58.6% turnout", "CEC"),
    (34, "Libya: recalls its ambassador to Ukraine", "AA"),
    (35, "Algeria: FLN leads local election results", "ANIE"),
    (36, "DR Congo: Ebola deaths pass 6,000", "AFP"),
    (37, "Karachi: building collapse toll rises to 16", "Dawn"),
    (38, "India: highway crash kills 13 pilgrims", "Police"),
    (39, "Seoul: Kim-Xi summit not confirmed", "Korea Times"),
    (40, "China: rocket puts 4 satellites in orbit", "Xinhua"),
    (41, "Cricket: NZ lead India by 243 runs", "Cricinfo"),
    (42, "United States: storms delay over 5,000 flights", "AP"),
    (43, "Skiing: Shiffrin's 100th slalom podium", "AP"),
]

PILLS = [("Europe", 11), ("Middle East", 9), ("Eastern Europe", 5),
         ("South Asia", 4), ("Africa", 4), ("North America", 3),
         ("East Asia", 2), ("Asia-Pacific", 1), ("Latin America", 1),
         ("Central Asia", 1), ("Global", 1), ("Oceania", 1)]

KPIS = [("186", "seats: Spain right wins"),
        ("3", "tankers hit, Iran says"),
        ("1,246", "drones claimed downed"),
        ("2,027", "arrivals in Crete in 1 day"),
        ("54.3%", "yes: Swiss arms vote"),
        ("6,000", "Ebola deaths in DR Congo")]

UTC_STEPS = [("08:00", "Zelensky ceasefire offer"),
             ("11:00", "Swiss polls shut"),
             ("15:47", "Cygnus launch"),
             ("19:00", "Spain polls shut"),
             ("21:21", "Shenzhou lands"),
             ("22:00", "Italy win Davis Cup")]


def badge_w(draw, label):
    return draw.textlength(label, font=F(SANSB, 9)) + 10


def draw_card(draw, c, x, y, w, h):
    num, place, region, field, bdg, head, body, src, call = c
    draw.rectangle([x, y, x + w, y + h], fill=(255, 255, 255),
                   outline=(180, 170, 150), width=1)
    sh = 32
    scene(draw, num, x + 1, y + 1, w - 2, sh)
    # number disc
    draw.ellipse([x + 5, y + 5, x + 21, y + 21], fill=NAVY)
    txt(draw, x + 13, y + 7, str(num), F(SANSB, 10), fill=(255, 255, 255),
        anchor="ma")
    badge(draw, x + w - 4 - badge_w(draw, bdg), y + 5, bdg, BADGE_COL[bdg])
    # callout chip bottom-right of scene
    f8 = F(SANSB, 8)
    cw = draw.textlength(call, font=f8) + 8
    draw.rectangle([x + w - cw - 4, y + sh - 13, x + w - 4, y + sh - 1],
                   fill=(20, 20, 20))
    txt(draw, x + w - cw, y + sh - 12, call, f8, fill=(255, 220, 80))
    yy = y + sh + 3
    txt(draw, x + 6, yy, f"{region} · {place}".upper(), F(SANSB, 8),
        fill=(150, 40, 40))
    yy += 11
    for ln in wrap(draw, head, F(SANSB, 12), w - 12)[:2]:
        txt(draw, x + 6, yy, ln, F(SANSB, 12))
        yy += 13
    for ln in wrap(draw, body, F(SANS, 9), w - 12)[:2]:
        txt(draw, x + 6, yy, ln, F(SANS, 9), fill=(60, 60, 60))
        yy += 10
    txt(draw, x + 6, y + h - 10, src, F(SANS, 8), fill=GREY)


def draw_map(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(225, 232, 225),
                   outline=(150, 150, 140), width=1)
    txt(draw, x + 8, y + 4, "WHERE IT HAPPENED", F(SANSB, 11), fill=NAVY)
    txt(draw, x + w - 8, y + 5, "pins = picture numbers", F(SANS, 9),
        fill=GREY, anchor="ra")
    # stylised continents
    land = (200, 195, 160)
    draw.ellipse([x + 18, y + 28, x + 150, y + 50], fill=land)  # N America
    draw.ellipse([x + 60, y + 50, x + 130, y + 66], fill=land)  # S America
    draw.ellipse([x + 175, y + 26, x + 285, y + 50], fill=land)  # Eurasia
    draw.ellipse([x + 215, y + 50, x + 275, y + 66], fill=land)  # Africa/Asia
    draw.ellipse([x + 300, y + 58, x + 355, y + 70], fill=land)  # Oceania
    pins = {1: (198, 50), 2: (268, 46), 3: (242, 34), 4: (322, 38),
            5: (214, 42), 6: (256, 56), 7: (290, 44), 8: (244, 62),
            9: (230, 56), 10: (306, 50), 11: (220, 48), 12: (92, 58),
            13: (50, 44)}
    for n, (px, py) in pins.items():
        draw.ellipse([x + px - 6, y + py - 6, x + px + 6, y + py + 6],
                     fill=RED, outline=(255, 255, 255), width=1)
        txt(draw, x + px, y + py - 4, str(n), F(SANSB, 7),
            fill=(255, 255, 255), anchor="ma")
    txt(draw, x + 8, y + h - 24,
        "1 Madrid · 2 Hormuz · 3 Kyiv · 4 Inner Mongolia · 5 Bern · 6 Jerusalem",
        F(SANS, 8), fill=GREY)
    txt(draw, x + 8, y + h - 13,
        "7 Kohlu · 8 W. Kordofan · 9 Crete · 10 Shariatpur · 11 Bologna · 12 Quito · 13 Cape Canaveral",
        F(SANS, 8), fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # --- utility bar (navy) ---
    d.rectangle([0, 0, W, 24], fill=NAVY)
    txt(d, 10, 5, "THE WORLD IN ONE DAY", F(SANSB, 11), fill=(255, 255, 255))
    txt(d, W - 10, 5, "43 STORIES · 12 REGIONS · 13 DRAWN SCENES",
        F(SANSB, 11), fill=(255, 220, 80), anchor="ra")
    # --- masthead (navy band, white title) ---
    d.rectangle([0, 24, W, 98], fill=NAVY2)
    txt(d, W // 2, 30, "Sunday 29 November 2026", F(SERIFB, 40),
        fill=(255, 255, 255), anchor="ma")
    txt(d, W // 2, 74,
        "Spain swings right, Iran claims 3 tankers hit in Hormuz, Zelensky offers a front-line ceasefire",
        F(SERIF, 13), fill=(220, 225, 240), anchor="ma")
    # --- region pills ---
    px = 8
    f9 = F(SANSB, 9)
    for name, n in PILLS:
        label = f"{name} {n}"
        w = d.textlength(label, font=f9) + 14
        d.rounded_rectangle([px, 104, px + w, 122], 9, fill=(235, 230, 215),
                            outline=(190, 180, 160))
        txt(d, px + 7, 108, label, f9, fill=NAVY)
        px += w + 5
    # --- UTC strip ---
    d.rectangle([0, 128, W, 146], fill=(225, 232, 240))
    txt(d, 10, 132, "SUNDAY IN UTC", F(SANSB, 10), fill=NAVY)
    ux = 118
    for t, ev in UTC_STEPS:
        txt(d, ux, 132, t, F(SANSB, 10), fill=RED)
        ux += d.textlength(t, font=F(SANSB, 10)) + 4
        txt(d, ux, 132, ev, F(SANS, 10))
        ux += d.textlength(ev, font=F(SANS, 10)) + 14
    # --- hero band: KPI rail | centre hero | UTC timeline rail ---
    hy, hh = 152, 196
    # left rail: KPI mini list
    d.rectangle([8, hy, 236, hy + hh], fill=(245, 240, 225),
                outline=(190, 180, 160), width=1)
    txt(d, 16, hy + 6, "THE DAY IN NUMBERS", F(SANSB, 10), fill=NAVY)
    ky = hy + 22
    for val, lab in KPIS:
        txt(d, 16, ky, val, F(SANSB, 16), fill=RED)
        txt(d, 16, ky + 18, lab, F(SANS, 9), fill=(60, 60, 60))
        ky += 27
    # right rail: UTC timeline vertical
    d.rectangle([788, hy, 1016, hy + hh], fill=(240, 244, 248),
                outline=(190, 180, 160), width=1)
    txt(d, 796, hy + 6, "SUNDAY, HOUR BY HOUR", F(SANSB, 10), fill=NAVY)
    ty = hy + 24
    for t, ev in UTC_STEPS:
        d.ellipse([796, ty + 2, 804, ty + 10], fill=RED)
        txt(d, 810, ty, t, F(SANSB, 11), fill=RED)
        for ln in wrap(d, ev, F(SANS, 10), 196)[:1]:
            txt(d, 810, ty + 13, ln, F(SANS, 10))
        ty += 27
    # centre hero
    hx, hw = 244, 536
    d.rectangle([hx, hy, hx + hw, hy + hh], fill=(255, 255, 255),
                outline=(150, 140, 120), width=2)
    hero_scene(d, hx + 2, hy + 2, hw - 4, 78)
    d.ellipse([hx + 8, hy + 8, hx + 26, hy + 26], fill=NAVY)
    txt(d, hx + 17, hy + 10, "1", F(SANSB, 11), fill=(255, 255, 255),
        anchor="ma")
    badge(d, hx + hw - 66, hy + 8, "OFFICIAL", BADGE_COL["OFFICIAL"])
    yy = hy + 84
    txt(d, hx + 10, yy, "MADRID · EUROPE · ELECTION", F(SANSB, 9),
        fill=(150, 40, 40))
    yy += 12
    for ln in wrap(d, "Spain's right wins 186 of 350 seats; Sánchez concedes",
                   F(SERIFB, 18), hw - 20):
        txt(d, hx + 10, yy, ln, F(SERIFB, 18))
        yy += 21
    # seat bar (labels live in the line below it)
    bx = hx + 10
    for lab, cnt, col in [("PP 132 + UPN 2", 134, (30, 90, 180)),
                          ("Vox 52", 52, (40, 140, 70)),
                          ("Others 48", 48, (150, 150, 150)),
                          ("PSOE 116", 116, (200, 50, 50))]:
        bw = (hw - 20) * cnt / 350.0
        d.rectangle([bx, yy, bx + bw, yy + 12], fill=col)
        bx += bw
    yy += 15
    txt(d, hx + 10, yy,
        "PP + ally UPN + Vox = 186 of 350 seats, a majority is 176.",
        F(SANS, 10))
    yy += 13
    txt(d, hx + 10, yy,
        "WHY IT MATTERS: Ends Sánchez's 8 years. Congress meets 23 Dec · turnout over 79%.",
        F(SANS, 10))
    txt(d, hx + 10, hy + hh - 12,
        "Interior Ministry · RTÉ · CNN · France 24", F(SANS, 8), fill=GREY)
    # --- cards 2-13, grid 4+4+4 ---
    cw, ch, gap = 247, 108, 6
    for i, c in enumerate(CARDS):
        row, col = divmod(i, 4)
        x = 8 + col * (cw + gap)
        y = 356 + row * (ch + gap)
        draw_card(d, c, x, y, cw, ch)
    # --- DATE CHECK (left) + map (right) ---
    my, mh = 694, 92
    d.rectangle([8, my, 600, my + mh], fill=(255, 245, 245),
                outline=RED, width=2)
    txt(d, 16, my + 6, "DATE CHECK", F(SANSB, 11), fill=(255, 255, 255))
    d.rectangle([16, my + 6, 16 + d.textlength("DATE CHECK", font=F(SANSB, 11)) + 10,
                 my + 22], fill=RED)
    txt(d, 21, my + 8, "DATE CHECK", F(SANSB, 11), fill=(255, 255, 255))
    txt(d, 16, my + 28,
        "Not Sunday's news — Sat 28: Taiwan local elections · Victoria votes ·",
        F(SANS, 10))
    txt(d, 16, my + 42,
        "Kunar blast · Myanmar air strikes · LA quake · Libertadores final · Falklands ruling.",
        F(SANS, 10))
    txt(d, 16, my + 58,
        "Not yet happened — Mon 30: Duterte ICC trial opens.",
        F(SANSB, 10), fill=RED)
    txt(d, 16, my + 76,
        "Everything above happened, or was first reported, on Sun 29 Nov 2026.",
        F(SANS, 9), fill=GREY)
    draw_map(d, 608, my, 408, mh)
    # --- ALSO list, 30 briefs, 2 columns ---
    ay = 792
    txt(d, 8, ay, "ALSO ON SUNDAY 29 NOVEMBER", F(SANSB, 12), fill=NAVY)
    txt(d, W - 8, ay + 1, "30 more stories, each with its source",
        F(SANS, 10), fill=GREY, anchor="ra")
    d.line([8, ay + 16, W - 8, ay + 16], fill=NAVY, width=2)
    f9b = F(SANS, 8)
    for i, (n, text, src) in enumerate(BRIEFS):
        col = 0 if i < 15 else 1
        r = i % 15
        x = 8 if col == 0 else 516
        y = ay + 20 + r * 9.6
        txt(d, x, y, f"{n}", F(SANSB, 8), fill=RED)
        txt(d, x + 16, y, text, f9b)
        tw = d.textlength(text, font=f9b)
        txt(d, x + 16 + tw + 4, y, f"({src})", F(SANS, 8), fill=GREY)
    # --- footer HOW SURE ---
    fy = 962
    d.rectangle([0, fy, W, H], fill=NAVY)
    txt(d, 10, fy + 6, "HOW SURE", F(SANSB, 10), fill=(255, 220, 80))
    lx = 92
    for lab, desc, col in [("OFFICIAL", "an authority's word", (20, 140, 90)),
                           ("CONFIRMED", "2+ outlets", (40, 110, 200)),
                           ("REPORTED", "witnesses or one outlet", (200, 150, 20)),
                           ("CLAIM", "one side, unverified", (200, 60, 60))]:
        w = badge(d, lx, fy + 6, lab, col)
        txt(d, lx + w + 4, fy + 8, desc, F(SANS, 9), fill=(230, 230, 230))
        lx += w + 4 + d.textlength(desc, font=F(SANS, 9)) + 16
    txt(d, 10, fy + 26,
        "Times are UTC. \u2018Sun 29 Nov\u2019 = hour not reported · all scenes are drawn · 43 stories · 12 regions",
        F(SANS, 9), fill=(200, 205, 215))
    txt(d, W - 10, fy + 42, "THE WORLD IN ONE DAY — SUNDAY 29 NOVEMBER 2026",
        F(SANSB, 9), fill=(255, 220, 80), anchor="ra")
    img.save(OUT, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
