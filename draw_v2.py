#!/usr/bin/env python3
"""draw_v2.py — fresh renderer for news-image-20261129 v2.
THE WORLD IN ONE DAY, Sunday 29 November 2026. 35 stories.
Written from scratch in this session. PIL only, system fonts.
Renders 1024x1024, saves entry.png (JPEG bytes under the .png name
is allowed by the rules; we save PNG and convert if oversize).
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (20, 20, 20)
RED = (178, 34, 34)
BLUE = (30, 70, 140)
CREAM = (250, 246, 238)
GREY = (110, 110, 105)
LIGHT = (235, 229, 214)

FD = "/usr/share/fonts/truetype/dejavu/"
F_TITLE = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 58)
F_DATE = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 23)
F_TICK = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 13)
F_NUM = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 30)
F_NUMCAP = ImageFont.truetype(FD + "DejaVuSans.ttf", 10)
F_LAB = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 11)
F_SMALL = ImageFont.truetype(FD + "DejaVuSans.ttf", 10)
F_SMALLB = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 10)
F_HEAD = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 19)
F_DECK = ImageFont.truetype(FD + "DejaVuSans.ttf", 12)
F_TAG = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 10)
F_CARDH = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 14)
F_CARDD = ImageFont.truetype(FD + "DejaVuSans.ttf", 11)
F_BRIEF = ImageFont.truetype(FD + "DejaVuSans.ttf", 11)
F_BRIEFB = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 11)
F_FOOT = ImageFont.truetype(FD + "DejaVuSans.ttf", 10)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def text_w(txt, font):
    return d.textlength(txt, font=font)


def wrap(txt, font, maxw):
    words = txt.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if text_w(t, font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def center(y, txt, font, fill=INK, x0=0, x1=W):
    d.text(((x0 + x1 - text_w(txt, font)) / 2, y), txt, font=font, fill=fill)


def rule(y, x0=8, x1=W - 8, wdt=2, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=wdt)


# ---------------------------------------------------------------- top strip
d.rectangle([0, 0, W, 20], fill=(15, 15, 15))
center(4, "35 STORIES  ·  7 REGIONS  ·  ALL FROM SUNDAY 29 NOVEMBER 2026",
       ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 11), fill=(240, 240, 235))

# ---------------------------------------------------------------- title
center(30, "THE WORLD IN ONE DAY", F_TITLE)
center(94, "SUNDAY, 29 NOVEMBER 2026", F_DATE, fill=RED)
center(122, "Spain votes right  ·  Alaska shakes  ·  Duterte faces The Hague",
       ImageFont.truetype(FD + "DejaVuSans.ttf", 13), fill=(90, 90, 85))
rule(146)

# ------------------------------------------------------- THE DAY IN NUMBERS
NUMBERS = [
    ("184", "PP + VOX SEATS,\nMAJORITY OF 350"),
    ("79.5%", "SPAIN TURNOUT,\nHIGHEST SINCE 1982"),
    ("7.5", "ALASKA QUAKE,\nTSUNAMI WARNING"),
    ("6,025", "EBOLA DEATHS,\nDR CONGO"),
    ("$13.1BN", "BLACK FRIDAY\nONLINE SALES"),
    ("34", "EL NIÑO FLOOD\nDEATHS, ECUADOR"),
]
d.text((10, 152), "THE DAY IN NUMBERS", font=F_LAB, fill=RED)
cw = (W - 16) / 6
for i, (num, cap) in enumerate(NUMBERS):
    x0 = 8 + i * cw
    if i:
        d.line([(x0, 168), (x0, 208)], fill=(200, 192, 175), width=1)
    center(166, num, F_NUM, x0=int(x0), x1=int(x0 + cw))
    for j, ln in enumerate(cap.split("\n")):
        center(198 + j * 11, ln, F_NUMCAP, fill=(70, 70, 65),
               x0=int(x0), x1=int(x0 + cw))
rule(222)

# ------------------------------------------------------------- region bar
REGIONS = [("EUROPE", 6, (31, 119, 184)), ("ASIA-PAC", 8, (0, 128, 128)),
           ("AMERICAS", 10, (178, 34, 34)), ("AFRICA", 2, (230, 126, 34)),
           ("MID EAST", 7, (128, 0, 128)), ("OCEANIA", 1, (90, 140, 90)),
           ("WORLD", 1, (110, 110, 110))]
rx, ry, rh = 8, 226, 20
cellw = (W - 16) / 7
for i, (name, n, col) in enumerate(REGIONS):
    x0 = 8 + i * cellw
    d.rectangle([x0, ry, x0 + cellw - 1, ry + rh], fill=col)
    lab = f"{name} {n}"
    fnt = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 10)
    center(ry + 5, lab, fnt, fill=(255, 255, 255),
           x0=int(x0), x1=int(x0 + cellw))

# ---------------------------------------------------------- THE DAY IN UTC
d.text((10, 252), "THE DAY IN UTC", font=F_LAB, fill=RED)
TIMELINE = [
    ("01:46", "ALASKA M7.5 QUAKE,\nTSUNAMI WARNING"),
    ("13:30", "PP TAKE LEAD\nIN SPAIN"),
    ("19:52", "ISRAEL OKEHS\nGAZA FORCE PILOT"),
    ("20:27", "EISENKOT CALLS OFF\nNETANYAHU TALKS"),
    ("20:40", "BBC: SÁNCHEZ\nCONCEDES DEFEAT"),
    ("22:47", "90 AFTERSHOCKS\nAFTER LA 5.0 QUAKE"),
]
for i, (tm, txt) in enumerate(TIMELINE):
    x0 = 8 + i * cw
    d.text((x0 + 2, 268), tm, font=F_SMALLB, fill=RED)
    for j, ln in enumerate(txt.split("\n")):
        d.text((x0 + 2, 282 + j * 11), ln, font=F_SMALL, fill=INK)
rule(306)

# ------------------------------------------------------------- illustrations
def spain_scene(x0, y0, w, h):
    # sky, ballot box, seat bar on a blue ground band
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(253, 214, 130))
    d.rectangle([x0, y0 + 72, x0 + w, y0 + h], fill=(31, 119, 184))
    # ballot box, wider, with a Spanish flag band on its front
    bx, by, bw, bh = x0 + 20, y0 + 30, 120, 42
    d.rectangle([bx, by, bx + bw, by + bh], fill=(178, 34, 34))
    d.rectangle([bx - 6, by - 10, bx + bw + 6, by + 2], fill=(250, 200, 40))
    d.rectangle([bx + bw // 2 - 4, by - 10, bx + bw // 2 + 4, by + 2],
                fill=(20, 20, 20))
    d.rectangle([bx + 10, by + 14, bx + bw - 10, by + 28], fill=(250, 200, 40))
    d.rectangle([bx + 10, by + 14, bx + bw - 10, by + 17], fill=(178, 34, 34))
    d.rectangle([bx + 10, by + 25, bx + bw - 10, by + 28], fill=(178, 34, 34))
    # ballot slip going in (stays inside the scene)
    d.polygon([(bx + bw // 2 - 20, by - 26), (bx + bw // 2 + 20, by - 26),
               (bx + bw // 2 + 12, by - 10), (bx + bw // 2 - 12, by - 10)],
              fill=(255, 255, 255), outline=(20, 20, 20))
    d.text((bx + bw // 2 - 5, by - 25), "✓", font=F_SMALLB, fill=RED)
    # right-hand labels
    d.text((x0 + 160, y0 + 14), "MADRID", font=F_LAB, fill=(120, 30, 30))
    d.text((x0 + 160, y0 + 30), "TURNOUT 79.5% —", font=F_SMALLB, fill=INK)
    d.text((x0 + 160, y0 + 44), "HIGHEST SINCE 1982", font=F_SMALLB, fill=INK)
    d.text((x0 + 160, y0 + 58),
           "350 SEATS · 176 TO WIN",
           font=ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 9), fill=INK)
    # seat bar: PP 132 blue, VOX 52 green, PSOE 116 red, others grey
    bx0, by0, bw0 = x0 + 8, y0 + 76, w - 16
    segs = [(132, (14, 48, 110)), (52, (34, 139, 34)),
            (116, (178, 34, 34)), (50, (150, 150, 145))]
    sx = bx0
    for n, col in segs:
        sw = bw0 * n / 350
        d.rectangle([sx, by0, sx + sw - 1, by0 + 12], fill=col)
        sx += sw
    d.rectangle([bx0, by0, bx0 + bw0 - 1, by0 + 12], outline=(20, 20, 20))
    # white marker at the 176-seat majority line
    mx = bx0 + bw0 * 176 / 350
    d.line([(mx, by0 - 3), (mx, by0 + 15)], fill=(255, 255, 255), width=2)


def quake_scene(x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(18, 42, 74))
    # moon
    d.ellipse([x0 + w - 52, y0 + 10, x0 + w - 22, y0 + 40], fill=(240, 235, 200))
    # sea + big wave (arcs kept below the M7.5 text)
    d.rectangle([x0, y0 + 70, x0 + w, y0 + h], fill=(28, 90, 140))
    d.arc([x0 + 30, y0 + 68, x0 + 210, y0 + 124], 180, 360,
          fill=(210, 230, 245), width=10)
    d.arc([x0 + 60, y0 + 76, x0 + 190, y0 + 124], 180, 360,
          fill=(160, 200, 230), width=7)
    # coastline + houses
    d.polygon([(x0, y0 + h), (x0, y0 + 84), (x0 + 90, y0 + 84),
               (x0 + 120, y0 + h)], fill=(60, 50, 40))
    for hx in (x0 + 10, x0 + 34):
        d.rectangle([hx, y0 + 74, hx + 16, y0 + 84], fill=(240, 220, 160))
    # warning triangle, bottom right
    cx, cy = x0 + w - 42, y0 + h - 16
    d.polygon([(cx, cy - 14), (cx - 14, cy + 10), (cx + 14, cy + 10)],
              fill=(250, 200, 40), outline=(20, 20, 20))
    d.text((cx - 3, cy - 10), "!", font=F_SMALLB, fill=(20, 20, 20))
    d.text((x0 + 12, y0 + 6), "M7.5", font=F_TITLE, fill=(255, 255, 255))


def court_scene(x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(52, 58, 64))
    # pediment + columns
    d.polygon([(x0 + 20, y0 + 44), (x0 + w // 2, y0 + 10),
               (x0 + w - 20, y0 + 44)], fill=(220, 214, 198))
    d.rectangle([x0 + 20, y0 + 44, x0 + w - 20, y0 + 52], fill=(200, 192, 172))
    for cx in (x0 + 46, x0 + w // 2 - 8, x0 + w - 62):
        d.rectangle([cx, y0 + 52, cx + 16, y0 + 88], fill=(235, 230, 215))
    d.rectangle([x0 + 20, y0 + 88, x0 + w - 20, y0 + 96], fill=(200, 192, 172))
    # scales of justice in the pediment
    mx, my = x0 + w // 2, y0 + 30
    d.line([(mx - 22, my), (mx + 22, my)], fill=(40, 40, 35), width=3)
    d.line([(mx, my - 8), (mx, my + 8)], fill=(40, 40, 35), width=3)
    d.arc([mx - 30, my - 4, mx - 14, my + 14], 0, 180, fill=(40, 40, 35), width=2)
    d.arc([mx + 14, my - 4, mx + 30, my + 14], 0, 180, fill=(40, 40, 35), width=2)


F_HEAD17 = ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", 17)
FEATURES = [
    ("1 · EUROPE", "CONFIRMED", "SPAIN VOTES RIGHT: 184 SEATS",
     "Sánchez concedes after 8 years as Vox heads for government, a first since Franco.",
     "REUTERS · LE MONDE", spain_scene),
    ("2 · AMERICAS", "REPORTED", "ALASKA M7.5: TSUNAMI WARNING",
     "7.5 quake off the Aleutians triggers a tsunami warning; a 5.0 off LA brings 90 aftershocks.",
     "ABC7 · NEWSWEEK", quake_scene),
    ("3 · ASIA-PAC", "CONFIRMED", "DUTERTE PLEADS NOT GUILTY",
     "Duterte, 81, pleads not guilty to three counts of crimes against humanity at his ICC trial.",
     "BBC · AP", court_scene),
]
fy, fh = 312, 168
fw = (W - 16 - 12) / 3
for i, (tag, stat, head, deck, src, scene) in enumerate(FEATURES):
    x0 = 8 + i * (fw + 6)
    scene(int(x0), fy, int(fw), 96)
    d.rectangle([int(x0), fy + 96, int(x0 + fw), fy + 96], fill=INK)
    d.text((x0 + 2, fy + 100), tag, font=F_TAG, fill=RED)
    d.text((x0 + 92, fy + 100), stat, font=F_TAG, fill=(0, 120, 60))
    sw = text_w(src, F_SMALL)
    d.text((x0 + fw - sw - 2, fy + 100), src, font=F_SMALL, fill=GREY)
    d.text((x0 + 2, fy + 114), head, font=F_HEAD17, fill=INK)
    yy = fy + 136
    for ln in wrap(deck, F_DECK, fw - 4)[:2]:
        d.text((x0 + 2, yy), ln, font=F_DECK, fill=(60, 60, 55))
        yy += 14
rule(480)

# ------------------------------------------------------------- mini icons
def icon_burst(x0, y0, s, col):
    cx, cy = x0 + s // 2, y0 + s // 2
    for k in range(8):
        a = k * math.pi / 4
        d.line([(cx, cy), (cx + 16 * math.cos(a), cy + 16 * math.sin(a))],
               fill=col, width=3)
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=col)


def icon_building(x0, y0, s, col):
    d.rectangle([x0 + 8, y0 + 10, x0 + s - 8, y0 + s - 6], fill=col)
    for r in range(3):
        for c in range(3):
            d.rectangle([x0 + 12 + c * 8, y0 + 14 + r * 9,
                         x0 + 16 + c * 8, y0 + 19 + r * 9],
                        fill=(255, 255, 220))


def icon_wave(x0, y0, s, col):
    for j, yy in enumerate((y0 + 12, y0 + 22, y0 + 32)):
        d.arc([x0 + 4, yy, x0 + s - 4, yy + 16], 180, 360, fill=col, width=3)


def icon_plane(x0, y0, s, col):
    d.polygon([(x0 + 6, y0 + 22), (x0 + s - 6, y0 + 14), (x0 + s - 10, y0 + 20),
               (x0 + 16, y0 + 26)], fill=col)
    d.polygon([(x0 + 18, y0 + 18), (x0 + 26, y0 + 8), (x0 + 28, y0 + 18)],
              fill=col)


def icon_ballot(x0, y0, s, col):
    d.rectangle([x0 + 8, y0 + 18, x0 + s - 8, y0 + s - 6], fill=col)
    d.rectangle([x0 + 6, y0 + 12, x0 + s - 6, y0 + 18], fill=(250, 200, 40))
    d.polygon([(x0 + s // 2 - 8, y0 + 2), (x0 + s // 2 + 8, y0 + 2),
               (x0 + s // 2 + 4, y0 + 12), (x0 + s // 2 - 4, y0 + 12)],
              fill=(255, 255, 255))


def icon_virus(x0, y0, s, col):
    cx, cy = x0 + s // 2, y0 + s // 2
    for k in range(8):
        a = k * math.pi / 4
        d.line([(cx + 8 * math.cos(a), cy + 8 * math.sin(a)),
                (cx + 15 * math.cos(a), cy + 15 * math.sin(a))],
               fill=col, width=3)
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=col)


def icon_ship(x0, y0, s, col):
    d.polygon([(x0 + 6, y0 + 24), (x0 + s - 6, y0 + 24), (x0 + s - 12, y0 + 34),
               (x0 + 12, y0 + 34)], fill=col)
    d.rectangle([x0 + 12, y0 + 14, x0 + 20, y0 + 24], fill=(250, 200, 40))
    d.rectangle([x0 + 22, y0 + 14, x0 + 30, y0 + 24], fill=(178, 34, 34))


def icon_flag(x0, y0, s, col):
    d.line([(x0 + 10, y0 + 6), (x0 + 10, y0 + s - 6)], fill=col, width=3)
    d.polygon([(x0 + 10, y0 + 6), (x0 + s - 8, y0 + 12), (x0 + 10, y0 + 18)],
              fill=col)


def icon_coin(x0, y0, s, col):
    d.ellipse([x0 + 8, y0 + 8, x0 + s - 8, y0 + s - 8], fill=col)
    d.text((x0 + s // 2 - 5, y0 + 10), "$", font=F_SMALLB, fill=(255, 255, 255))


def icon_note(x0, y0, s, col):
    d.ellipse([x0 + 10, y0 + 24, x0 + 20, y0 + 32], fill=col)
    d.line([(x0 + 19, y0 + 24), (x0 + 19, y0 + 8)], fill=col, width=3)
    d.line([(x0 + 19, y0 + 8), (x0 + 30, y0 + 12)], fill=col, width=3)


def icon_scales(x0, y0, s, col):
    cx, cy = x0 + s // 2, y0 + 12
    d.line([(cx - 14, cy), (cx + 14, cy)], fill=col, width=3)
    d.line([(cx, cy - 4), (cx, cy + 12)], fill=col, width=3)
    d.arc([cx - 20, cy - 2, cx - 8, cy + 10], 0, 180, fill=col, width=2)
    d.arc([cx + 8, cy - 2, cx + 20, cy + 10], 0, 180, fill=col, width=2)
    d.rectangle([cx - 8, cy + 16, cx + 8, cy + 30], fill=col)


def icon_pin(x0, y0, s, col):
    cx, cy = x0 + s // 2, y0 + 12
    d.ellipse([cx - 9, cy, cx + 9, cy + 18], fill=col)
    d.polygon([(cx - 9, cy + 10), (cx + 9, cy + 10), (cx, cy + 28)], fill=col)
    d.ellipse([cx - 3, cy + 5, cx + 3, cy + 11], fill=(255, 255, 255))


ICONS = {"burst": icon_burst, "building": icon_building, "wave": icon_wave,
         "plane": icon_plane, "ballot": icon_ballot, "virus": icon_virus,
         "ship": icon_ship, "flag": icon_flag, "coin": icon_coin,
         "note": icon_note, "scales": icon_scales, "pin": icon_pin}
REGION_COL = {"EUROPE": (31, 119, 184), "ASIA-PAC": (0, 128, 128),
              "AMERICAS": (178, 34, 34), "AFRICA": (230, 126, 34),
              "MID EAST": (128, 0, 128), "OCEANIA": (90, 140, 90),
              "WORLD": (110, 110, 110)}

CARDS = [
    ("4", "ASIA-PAC", "REPORTED", "MYANMAR STRIKES KILL DOZENS",
     "Airstrikes hit a wedding site and a school; dozens of civilians dead, BBC reports.", "BBC", "burst"),
    ("5", "MID EAST", "CONFIRMED", "GAZA FORCE GETS GO-AHEAD",
     "Israel approves a pilot deployment of the international force to disarm Hamas.", "SCMP", "building"),
    ("6", "AFRICA", "CONFIRMED", "EBOLA DEATHS PASS 6,000",
     "DR Congo outbreak: 12,254 cases, 6,025 dead; a clinic in Beni is attacked.", "AP", "virus"),
    ("7", "MID EAST", "CLAIM", "THIRD TANKER HIT IN HORMUZ",
     "Iran says another tanker struck a mine; two more burned in the strait.", "AL JAZEERA", "ship"),
    ("8", "ASIA-PAC", "REPORTED", "KIM TO VISIT CHINA",
     "North Korea's leader to make his first state visit at Xi Jinping's invitation.", "EURONEWS", "flag"),
    ("9", "ASIA-PAC", "REPORTED", "PAKISTAN TROOPS FOR SAUDI",
     "Islamabad will send troops to defend the kingdom under its pact with Riyadh and Ankara.", "SEVEN LIGHTS", "building"),
    ("10", "AMERICAS", "REPORTED", "EL NIÑO FLOODS SWAMP ANDES",
     "Peru and Ecuador flooded; 34 dead in Ecuador, 47,000 hit; voting moved in five provinces.", "AP", "wave"),
    ("11", "AMERICAS", "REPORTED", "BLACK FRIDAY: $13.1BN ONLINE",
     "US online spending climbs to a record $13.1bn, data shows.", "NYT", "coin"),
    ("12", "AMERICAS", "CONFIRMED", "MIKE LOVE DIES AT 85",
     "Beach Boys co-founder dies after a cardiac arrest, his family says.", "ABC", "note"),
    ("13", "MID EAST", "CONFIRMED", "NETANYAHU TALKS COLLAPSE",
     "Eisenkot calls off unity-government talks after meeting the PM; no deal.", "WASHINGTON POST", "scales"),
    ("14", "EUROPE", "REPORTED", "ZELENSKY OFFERS CEASEFIRE",
     "Kyiv offers a front-line ceasefire; annexations stay off the table before Abu Dhabi talks.", "THE BRIEF DAILY", "flag"),
    ("15", "ASIA-PAC", "REPORTED", "BUS CRASH KILLS 24 STUDENTS",
     "A bus carrying students crashes in Mandalay, Myanmar; 24 dead.", "ONE TURN", "burst"),
]
cy0, chh = 486, 70
for i, (num, reg, stat, head, deck, src, ic) in enumerate(CARDS):
    r, c = divmod(i, 3)
    x0 = 8 + c * (fw + 6)
    y0 = cy0 + r * (chh + 4)
    col = REGION_COL[reg]
    d.rectangle([int(x0), y0, int(x0 + 52), y0 + chh], fill=col)
    ICONS[ic](int(x0) + 6, y0 + 14, 40, (255, 255, 255))
    tx = int(x0) + 58
    tw = int(fw) - 58
    d.text((tx, y0 + 2), head, font=F_CARDH, fill=INK)
    yy = y0 + 20
    for ln in wrap(deck, F_CARDD, tw)[:2]:
        d.text((tx, yy), ln, font=F_CARDD, fill=(60, 60, 55))
        yy += 13
    d.text((tx, y0 + chh - 12), f"{num} · {reg} — {stat} · {src}",
           font=F_SMALL, fill=GREY)
rule(782)

# ------------------------------------------------------- map + also in brief
d.text((10, 788), "WHERE IT HAPPENED", font=F_LAB, fill=RED)
MAP = {"x0": 8, "y0": 806, "w": 330, "h": 118}


def lonlat_to_xy(lon, lat):
    x = MAP["x0"] + (lon + 180) / 360 * MAP["w"]
    y = MAP["y0"] + (90 - lat) / 150 * MAP["h"]
    return x, y


LAND = [
    # North America
    [(-168, 66), (-165, 60), (-158, 58), (-152, 60), (-140, 60), (-135, 58),
     (-130, 54), (-125, 49), (-124, 42), (-120, 34), (-114, 29), (-110, 24),
     (-105, 20), (-97, 16), (-94, 17), (-90, 14), (-86, 12), (-83, 9),
     (-79, 9), (-80, 13), (-84, 16), (-87, 21), (-90, 21), (-91, 19),
     (-97, 26), (-93, 30), (-89, 30), (-84, 30), (-81, 26), (-80, 32),
     (-76, 35), (-74, 40), (-70, 42), (-66, 45), (-60, 47), (-55, 47),
     (-60, 50), (-65, 58), (-68, 58), (-72, 62), (-78, 62), (-85, 66),
     (-92, 66), (-95, 69), (-110, 68), (-125, 70), (-140, 70), (-155, 71),
     (-162, 70), (-168, 66)],
    # Greenland
    [(-58, 64), (-52, 60), (-43, 60), (-40, 64), (-32, 68), (-22, 70),
     (-20, 74), (-25, 76), (-40, 76), (-58, 76), (-68, 74), (-62, 70),
     (-58, 64)],
    # South America
    [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
     (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -50), (-70, -54),
     (-66, -55), (-68, -50), (-65, -45), (-62, -40), (-58, -35), (-52, -32),
     (-48, -28), (-41, -23), (-39, -17), (-35, -8), (-35, -6), (-40, -3),
     (-44, -2), (-50, 0), (-54, 2), (-58, 6), (-62, 9), (-68, 11),
     (-72, 12), (-76, 10), (-79, 9)],
    # Africa
    [(-17, 15), (-17, 21), (-15, 27), (-10, 31), (-5, 35), (0, 36),
     (10, 37), (11, 34), (20, 32), (30, 31), (32, 31), (34, 28), (37, 22),
     (39, 18), (43, 12), (48, 11), (51, 10), (46, 5), (42, 0), (40, -5),
     (40, -10), (36, -18), (33, -26), (28, -33), (20, -35), (17, -32),
     (14, -22), (12, -12), (9, -1), (9, 4), (4, 6), (-8, 5), (-13, 8),
     (-17, 15)],
    # Eurasia
    [(-10, 36), (-9, 43), (-2, 44), (-1, 46), (3, 43), (7, 44), (10, 44),
     (12, 45), (18, 40), (19, 42), (23, 40), (23, 37), (26, 36), (28, 37),
     (30, 36), (36, 36), (36, 33), (39, 31), (43, 29), (48, 29), (50, 29),
     (54, 27), (57, 26), (58, 25), (61, 25), (66, 25), (67, 23), (70, 20),
     (73, 20), (76, 10), (77, 8), (80, 10), (83, 17), (86, 20), (89, 22),
     (91, 22), (93, 17), (95, 16), (98, 10), (100, 8), (101, 3), (104, 2),
     (105, 9), (107, 11), (109, 14), (106, 20), (108, 18), (110, 20),
     (114, 22), (117, 23), (120, 25), (122, 28), (121, 32), (120, 35),
     (122, 38), (126, 40), (128, 39), (130, 42), (132, 43), (135, 44),
     (138, 46), (141, 45), (142, 50), (141, 53), (140, 56), (142, 59),
     (150, 60), (156, 59), (158, 53), (162, 56), (163, 60), (170, 60),
     (170, 66), (178, 65), (178, 68), (170, 70), (160, 70), (150, 72),
     (140, 72), (130, 72), (120, 73), (110, 74), (100, 76), (90, 75),
     (80, 73), (70, 72), (60, 70), (55, 68), (50, 68), (45, 67), (40, 66),
     (35, 66), (32, 70), (28, 71), (25, 71), (20, 70), (15, 68), (12, 65),
     (10, 62), (5, 60), (5, 58), (8, 57), (10, 55), (8, 54), (8, 52),
     (5, 53), (3, 51), (0, 51), (-2, 50), (-5, 50), (-2, 49), (-5, 48),
     (-2, 48), (-4, 46), (-1, 44), (-2, 44), (-9, 43), (-10, 36)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (118, -35), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -27), (153, -24), (150, -22), (146, -19), (142, -11), (142, -14),
     (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20), (113, -22)],
    # UK
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (0, 53), (1, 51), (-5, 50)],
    # Japan
    [(130, 31), (132, 33), (135, 34), (138, 35), (140, 36), (141, 39),
     (141, 41), (143, 42), (145, 44), (142, 44), (140, 41), (139, 38),
     (137, 36), (133, 35), (130, 33), (130, 31)],
    # Indonesia
    [(95, 5), (98, 3), (101, 0), (104, -4), (106, -6), (110, -7),
     (114, -8), (118, -9), (120, -10), (119, -9), (115, -8), (111, -7),
     (107, -6), (103, -3), (100, 0), (97, 3), (95, 5)],
    # New Guinea
    [(131, -1), (135, -2), (138, -4), (141, -6), (145, -7), (147, -8),
     (146, -7), (142, -5), (138, -3), (134, -2), (131, -1)],
    # Madagascar
    [(44, -16), (47, -15), (50, -16), (49, -20), (47, -24), (44, -25),
     (43, -21), (44, -16)],
    # New Zealand
    [(167, -45), (170, -43), (174, -41), (175, -38), (177, -38), (175, -40),
     (172, -42), (168, -46), (167, -45)],
]
mask = Image.new("L", (MAP["w"], MAP["h"]), 0)
md = ImageDraw.Draw(mask)
for poly in LAND:
    pts = [(lonlat_to_xy(lon, lat)[0] - MAP["x0"],
            lonlat_to_xy(lon, lat)[1] - MAP["y0"]) for lon, lat in poly]
    md.polygon(pts, fill=255)
d.rectangle([MAP["x0"], MAP["y0"], MAP["x0"] + MAP["w"], MAP["y0"] + MAP["h"]],
            fill=(222, 232, 240))
px = mask.load()
# thin coastline outlines so the continents read as a world map
for poly in LAND:
    pts = [lonlat_to_xy(lon, lat) for lon, lat in poly]
    d.line(pts + [pts[0]], fill=(150, 120, 70), width=1)
for gy in range(2, MAP["h"] - 1, 4):
    for gx in range(2, MAP["w"] - 1, 4):
        if px[gx, gy]:
            d.ellipse([MAP["x0"] + gx - 1, MAP["y0"] + gy - 1,
                       MAP["x0"] + gx + 1, MAP["y0"] + gy + 1],
                      fill=(196, 164, 110))
DOTS = [("1", -3.7, 40.4), ("2", -155, 52), ("3", 4.3, 52), ("4", 93, 25),
        ("5", 34.5, 31.5), ("6", 25, -2), ("7", 56, 26), ("8", 116, 40),
        ("9", 46.7, 24.6), ("10", -77, -10), ("11", -74, 40.7),
        ("12", -118, 34),
        ("13", 35, 31.8), ("14", 31, 49), ("15", 98, 18)]
for num, lon, lat in DOTS:
    x, y = lonlat_to_xy(lon, lat)
    d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=RED, outline=(255, 255, 255))
    d.text((x - 3, y - 5), num, font=F_SMALLB, fill=(255, 255, 255))

# also in brief
d.text((352, 788), "ALSO — IN BRIEF", font=F_LAB, fill=RED)
BRIEF = [
    ("16", "SWISS ARMS-EXPORT VOTE PASSES"),
    ("17", "OPEC+ SETS 2027 OUTPUT TARGETS"),
    ("18", "TWO DIE BEFORE HASINA RETURNS"),
    ("19", "TESLA-SPACEX MERGER TALKS OPEN"),
    ("20", "TRUMP PLANS 20% TARIFFS ON IMPORTS"),
    ("21", "VIENNA MARCHES AGAINST VIOLENCE"),
    ("22", "JETS CLIP WINGS AT REAGAN AIRPORT"),
    ("23", "PAKISTAN ASTRONAUT LANDS SAFELY"),
    ("24", "FALKLANDS OIL BID REJECTED"),
    ("25", "NZ EXTEND LEAD OVER INDIA"),
    ("26", "WHITE HOUSE WEIGHS IN ON NVIDIA ROW"),
    ("27", "SAUDI STRIKES HOUTHI TARGETS"),
    ("28", "IRAN STARLINK CLAIM CALLED FALSE"),
    ("29", "ISRAEL SEEKS DEATH PENALTY"),
    ("30", "SARKOZY SENTENCE UPHELD ON APPEAL"),
    ("31", "RWANDA ROLLS OUT HIV PREVENTION SHOT"),
    ("32", "TORONTO SHUTS TERROR-LINKED EVENT"),
    ("33", "HOUTHIS CLAIM JEDDAH STRIKE"),
    ("34", "UKRAINE DRONE STRIKES KILL SIX"),
    ("35", "TAIWAN DPP WINS 10 OF 22 RACES"),
]
bx0, by0 = 352, 806
colw = 332
for i, (num, txt) in enumerate(BRIEF):
    col, row = divmod(i, 10)
    x = bx0 + col * colw
    y = by0 + row * 12
    d.text((x, y), num + ".", font=F_BRIEFB, fill=RED)
    d.text((x + 20, y), txt, font=F_BRIEF, fill=INK)

# ------------------------------------------------------------- date check
d.rectangle([8, 930, W - 8, 990], outline=RED, width=2)
d.text((16, 934), "DATE CHECK", font=F_LAB, fill=RED)
dc = ("WIRES READ TO 22:00 UTC. EVERY STORY HERE WAS REPORTED ON SUNDAY "
      "29 NOVEMBER 2026 — NOTHING HERE IS FROM BEFORE 13 NOVEMBER 2026. "
      "STILL DEVELOPING: SPAIN COALITION TALKS · GAZA FORCE DEPLOYMENT · "
      "ABU DHABI PEACE TALKS.")
yy = 950
for ln in wrap(dc, F_SMALL, W - 32):
    d.text((16, yy), ln, font=F_SMALL, fill=INK)
    yy += 12

# ---------------------------------------------------------------- footer
center(996, "CONFIRMED = NAMED SOURCE REPORTS IT  ·  REPORTED = WIRE-REPORTED, NOT YET CONFIRMED  ·  CLAIM = ONE SIDE'S ACCOUNT, CONTESTED",
       F_FOOT, fill=(90, 90, 85))
center(1010, "SOURCES: BBC · REUTERS · AP · AL JAZEERA · CNN · LE MONDE · NYT · WSJ · SCMP  —  SCENES ARE DRAWN ILLUSTRATIONS OF REPORTED EVENTS, NOT PHOTOGRAPHS",
       F_FOOT, fill=(90, 90, 85))

img.save("entry.png")
print("saved entry.png", img.size)
