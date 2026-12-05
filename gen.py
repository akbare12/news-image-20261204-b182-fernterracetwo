#!/usr/bin/env python3
"""Fern Terrace Two: Friday 4 December 2026 world-news front page, 1024x1024."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FERN = (18, 52, 40); FERN2 = (27, 77, 56); MOSS = (74, 124, 89)
CREAM = (246, 239, 219); PAPER = (252, 248, 235); INK = (24, 32, 28)
TERRA = (190, 84, 48); GOLD = (216, 164, 65); SKY = (96, 148, 168)
SAND = (232, 214, 172); GREY = (96, 104, 98); RED = (168, 44, 36)
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"

def F(path, size): return ImageFont.truetype(path, size)
def wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines
def text(d, x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)
def block(d, x, y, s, font, width, fill=INK, lead=1.12, max_lines=9):
    for i, ln in enumerate(wrap(d, s, font, width)[:max_lines]):
        text(d, x, y + i * font.size * lead, ln, font, fill)
    return y + min(len(wrap(d, s, font, width)), max_lines) * font.size * lead

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- ticker strip across the very top -------------------------------------
d.rectangle([0, 0, W, 58], fill=TERRA)
text(d, 16, 7, "FRIDAY 4 DECEMBER 2026  ·  WORLD NEWS IN ONE IMAGE  ·  41 STORIES", F(BOLD, 21), CREAM)
text(d, 16, 34, "PAPUA 62+2=64 · 69 HURT · 11,111 DISPLACED  |  SAROV 5 (THU)  |  HORMUZ 3 TANKERS — CLAIM  |  BTC ~$51,100  |  PAYROLLS -6,000", F(BOLD, 14), (255, 226, 196))

# ---- terrace cards: 3 heroes, then two stepped rows of five ---------------
MAIN = [
 (1, "INDONESIA · PAPUA", "62 dead in Papua, 2 in Kendari",
  "Police Fri: 64 total in the unrest series, 69 hurt, 11,111 displaced; Wamena 39 dead. Main unrest 1-2 Dec. Reuters · AP — OFFICIAL", "mount"),
 (2, "RUSSIA · NUCLEAR SITE", "5 dead at Sarov weapons centre",
  "Thu-night blast disclosed Fri: powder charge exploded at a conventional ammo plant; fire out, radiation normal, no public threat. Reuters · AP", "factory"),
 (5, "IRAN · HORMUZ — CLAIM", "IRGC: 3 tankers hit mines, burned",
  "CLAIM Fri: two north of Khasab, one near Musandam, overnight. No ship names or casualties; not independently verified. AP · Arab News", "tanker"),
 (3, "UKRAINE · WAR", "Kyiv strikes explosives plant",
  "Sverdlov plant hit overnight to Fri; 53rd Arsenal targeted; 2 sites damaged.", "drone"),
 (4, "GAZA · AID", "Camps called 'disaster zones'",
  "Move to higher ground urged Fri. 22,500 tents was Thu; child drowned Wed.", "tent"),
 (6, "RUSSIA · UK/FR", "Transcript row escalates",
  "Casey in Moscow Fri: transcript fake. Paris summoned Russian official.", "speech"),
 (7, "USA · JOBS", "Payrolls fall 6,000 in Nov",
  "Vs +90,000 forecast; jobless 4.1% to 4.0%; Oct +144,000. BLS", "chart"),
 (8, "INDIA · RATES", "RBI hikes repo rate to 6.00%",
  "+50bp from 5.50% Fri, MPC 5-1; Oct inflation 6.09%, over 6% cap.", "bank"),
 (9, "CRYPTO", "Bitcoin tests $50,000",
  "Fri ~$51,100, lowest since Aug 2024; BTC ETFs -$715.6m Thu.", "coin"),
 (10, "TECH · OPENAI", "OpenAI revenue ~$50bn/yr",
  "WSJ: flat ~2 months, ~20% under Q4 target; Nvidia -~4% early.", "chip"),
 (11, "S KOREA · COURT", "Yoon cut 30 to 23 years",
  "Seoul appeal Fri; Kim 23 yrs, Yeo 10 yrs. Reuters · Yonhap", "gavel"),
 (12, "N KOREA · SUB", "Nuclear sub nearing finish",
  "Intel Fri: 8,700t exterior in final stage; reactor unclear.", "sub"),
 (13, "SAUDI·HOUTHI", "Cruise missile intercepted",
  "Missile toward Riyadh downed Fri, 2nd night; 4 hurt was Thu.", "shield"),
]
ACCENT = [TERRA, RED, SKY, GOLD, MOSS, FERN2, TERRA, GOLD, GOLD, SKY, FERN2, SKY, RED]

def scene(d, kind, x, y, w, h, accent):
    d.rounded_rectangle([x, y, x + w, y + h], 5, fill=(222, 234, 220))
    cx, cy = x + w / 2, y + h / 2
    if kind == "mount":
        d.polygon([(x+6, y+h-5), (cx-8, y+7), (cx+8, y+h-5)], fill=MOSS)
        d.polygon([(cx-2, y+h-5), (cx+16, y+13), (x+w-6, y+h-5)], fill=FERN2)
        d.ellipse([x+w-22, y+5, x+w-11, y+16], fill=GOLD)
    elif kind == "factory":
        d.rectangle([x+10, cy, x+w-12, y+h-6], fill=GREY)
        d.rectangle([x+16, y+7, x+25, cy], fill=INK); d.rectangle([x+32, y+11, x+40, cy], fill=INK)
        d.polygon([(cx+8, y+6), (cx+22, cy-4), (cx+4, cy-2)], fill=TERRA)
    elif kind == "tanker":
        d.rectangle([x+6, cy+4, x+w-6, y+h-7], fill=SKY)
        d.polygon([(x+12, cy+4), (x+20, cy-6), (x+w-22, cy-6), (x+w-13, cy+4)], fill=INK)
        d.polygon([(cx, y+5), (cx+9, cy-7), (cx-8, cy-7)], fill=TERRA)
    elif kind == "drone":
        d.line([cx-20, cy-9, cx+20, cy+9], fill=INK, width=3); d.line([cx-20, cy+9, cx+20, cy-9], fill=INK, width=3)
        for px, py in [(cx-20, cy-9), (cx+20, cy-9), (cx-20, cy+9), (cx+20, cy+9)]:
            d.ellipse([px-6, py-3, px+6, py+3], outline=TERRA, width=2)
        d.ellipse([cx-6, cy-5, cx+6, cy+5], fill=FERN2)
    elif kind == "tent":
        d.polygon([(x+8, y+h-6), (cx, y+8), (x+w-8, y+h-6)], fill=SAND, outline=TERRA)
        d.polygon([(cx-8, y+h-6), (cx, cy+2), (cx+8, y+h-6)], fill=FERN)
        d.line([x+5, y+h-4, x+w-5, y+h-4], fill=SKY, width=3)
    elif kind == "speech":
        d.rounded_rectangle([x+10, y+4, cx+16, y+h-4], 6, fill=PAPER, outline=FERN2, width=2)
        d.rounded_rectangle([cx-16, y+4, x+w-10, y+h-4], 6, fill=(255, 226, 196), outline=TERRA, width=2)
        text(d, cx, cy-7, "FAKE?", F(BOLD, 12), RED, "ma")
    elif kind == "chart":
        d.line([x+10, y+7, x+10, y+h-7], fill=GREY, width=2); d.line([x+10, y+h-7, x+w-8, y+h-7], fill=GREY, width=2)
        d.line([x+14, y+11, cx-6, cy-3, cx+8, cy+3, x+w-14, y+h-11], fill=RED, width=3)
        text(d, x+w-42, y+6, "-6,000", F(BOLD, 12), RED)
    elif kind == "bank":
        d.polygon([(x+8, cy-4), (cx, y+6), (x+w-8, cy-4)], fill=FERN2)
        for i in range(4): d.rectangle([x+14+i*(w-28)/3-3, cy, x+14+i*(w-28)/3+3, y+h-9], fill=GOLD)
        d.rectangle([x+8, y+h-8, x+w-8, y+h-5], fill=INK)
    elif kind == "coin":
        d.ellipse([cx-15, cy-15, cx+15, cy+15], fill=GOLD, outline=TERRA, width=2)
        text(d, cx, cy-10, "B", F(BOLD, 20), FERN, "ma")
        d.line([x+8, y+9, cx-18, cy+8], fill=RED, width=3)
    elif kind == "chip":
        d.rounded_rectangle([cx-14, cy-12, cx+14, cy+12], 3, fill=FERN, outline=GOLD, width=2)
        for i in range(4):
            px = cx - 10 + i * 7
            d.line([px, cy-12, px, cy-18], fill=INK, width=2); d.line([px, cy+12, px, cy+18], fill=INK, width=2)
        text(d, cx, cy-8, "AI", F(BOLD, 13), CREAM, "ma")
    elif kind == "gavel":
        d.line([cx-16, y+h-9, cx+12, y+12], fill=(120, 78, 40), width=5)
        d.rounded_rectangle([cx+2, y+6, x+w-8, y+18], 3, fill=INK)
        d.rectangle([x+10, y+h-8, cx+4, y+h-4], fill=TERRA)
        text(d, x+9, y+7, "23 YRS", F(BOLD, 11), FERN2)
    elif kind == "sub":
        d.rectangle([x+6, cy-2, x+w-6, y+h-6], fill=SKY)
        d.ellipse([x+12, cy-9, x+w-18, cy+9], fill=FERN)
        d.rectangle([cx-4, cy-17, cx+8, cy-8], fill=FERN2)
        d.line([cx+2, cy-17, cx+2, cy-22], fill=INK, width=2)
    else:  # shield / missile
        d.polygon([(cx, y+5), (x+w-14, y+12), (x+w-16, cy+8), (cx, y+h-5), (x+16, cy+8), (x+14, y+12)], fill=MOSS, outline=FERN)
        d.line([x+10, y+h-8, cx+10, y+10], fill=RED, width=3)
        d.ellipse([cx+6, y+6, cx+15, y+15], fill=TERRA)

def card(d, story, x, y, w, h, hero=False):
    n, tag, head, deck, kind = story
    accent = ACCENT[(n - 1) % len(ACCENT)]
    d.rounded_rectangle([x, y, x + w, y + h], 7, fill=PAPER, outline=(198, 188, 158), width=1)
    d.rectangle([x, y, x + w, y + 5], fill=accent)
    d.ellipse([x + 8, y + 11, x + 31, y + 34], fill=accent)
    text(d, x + 19.5, y + 14, str(n), F(BOLD, 13), CREAM, "ma")
    text(d, x + 37, y + 14, tag, F(BOLD, 11.5 if hero else 9.6), accent if accent != GOLD else (150, 108, 20))
    sh = 42 if hero else 25
    scene(d, kind, x + 8, y + 38, w - 16, sh, accent)
    hy = y + 38 + sh + 4
    hf = F(BOLD, 18 if hero else 13.8)
    hy = block(d, x + 9, hy, head, hf, w - 18, INK, 1.08, 2)
    block(d, x + 9, hy + 2, deck, F(SANS, 11.8 if hero else 10.4), w - 18, (52, 60, 54), 1.08, 6)

# terrace steps: each row shifted right and shaded like fern terraces
d.rectangle([0, 58, 712, 566], fill=FERN2)
for i, (ry, rh) in enumerate([(62, 192), (262, 148), (418, 148)]):
    d.rectangle([0, ry + rh - 8, 712 - i * 26, ry + rh], fill=MOSS if i < 2 else FERN2)
for i, s in enumerate(MAIN[:3]):
    card(d, s, 14 + i * 232, 62, 224, 192, hero=True)
for i, s in enumerate(MAIN[3:8]):
    card(d, s, 26 + i * 136, 262, 130, 148)
for i, s in enumerate(MAIN[8:13]):
    card(d, s, 38 + i * 136, 418, 130, 148)

# ---- ALSO column, right ----------------------------------------------------
ALSO = [
 (14, "OECD lifts world growth to 3.2% in 2026, 3.3% in 2027-28 — OECD · Reuters"),
 (15, "EU duties: China tyres 23.89-24.01%, thermal paper 28.8-70.5%, five years — Reuters"),
 (16, "Mercosur leaders meet in Montevideo amid Milei-Lula tension — Reuters · CNA"),
 (17, "Abby Choi ex-husband and two ex-in-laws jailed for life in Hong Kong — AP · BBC"),
 (18, "Ethiopia: amended constitution takes effect 8 Dec — Fana · EBC"),
 (19, "Paris: about 40 nations, UK and France lead 'shadow fleet' talks — Reuters"),
 (20, "Estonia warns it would close the Baltic to Russia if EU/NATO attacked — DW"),
 (21, "Kyiv mourning Fri; sometimes 700MW of 1,600MW needed — Reuters"),
 (22, "Four Syrian officers' bodies reach Damascus; died Thu in Saudi Arabia — SANA"),
 (23, "Trump: Putin not expected at Florida G20, 14-15 Dec — AP"),
 (24, "John Bolton sentencing Fri 09:30 EST; prosecutors seek 5 years + $2.25m — Reuters"),
 (25, "Japan weighs about ¥70tn ($439bn) five-year defence budget vs ¥43tn plan — Reuters"),
 (26, "France to back EU Tesla assisted-driving approval; vote 15 Dec — Reuters"),
 (27, "Six EU public banks plan at least €500m defence infrastructure funds — Reuters"),
 (28, "Tesla ships assisted-driving upgrade to some China models Fri — Reuters"),
 (29, "Kioxia files US listing draft; buyback up to 25%, ¥2.2tn — Reuters"),
 (30, "AirAsia carbon surcharge RM2-RM15 on international flights from 15 Jan — Reuters"),
 (31, "Sensex +429.57 (+0.52%) to 83,796.94; Nifty 25,698.90 — Hindu BusinessLine"),
 (32, "STOXX 600 -0.25% to 654.91 at 08:00 GMT after six up sessions — Reuters"),
 (33, "Brent about $93, gold about $3,735/oz in Fri snapshot — Moneycontrol"),
 (34, "Verstappen fastest Abu Dhabi FP1, 1:26.381; Leclerc +0.254s — BBC"),
 (35, "Real Madrid extend captain Fede Valverde to 30 June 2031 — Reuters"),
 (36, "Andhra chase 204/5, beat Punjab 203/8; first Syed Mushtaq Ali final — IANS"),
 (37, "KL Rahul replaces Shreyas Iyer as India ODI vice-captain — Reuters"),
 (38, "Captain Amarinder Singh quits BJP, returns to Congress after five years"),
 (39, "Esther Wanja Muthoni back in Kenya with her baby Fri; lashing quashed 28 Nov"),
 (40, "M5.3 quake 12:47 UTC, 113km NW of Lata, Solomon Islands, 10km deep — USGS"),
 (41, "Baroda 167/3 chase 162, beat Vidarbha by 7 wickets; final vs Andhra Sun"),
]
d.rectangle([712, 58, W, 864], fill=(238, 228, 196))
text(d, 728, 66, "ALSO TODAY", F(BOLD, 22), FERN)
text(d, 728, 92, "Stories 14-41 · all Friday 4 Dec", F(SANS, 12), GREY)
ay = 116
for n, s in ALSO:
    d.ellipse([726, ay + 1, 746, ay + 21], fill=TERRA if n % 2 else MOSS)
    text(d, 736, ay + 3, str(n), F(BOLD, 10.5), CREAM, "ma")
    block(d, 752, ay, s, F(SANS, 11.3), 256, INK, 1.1, 2)
    ay += 26.6

# ---- timeline strip, middle ------------------------------------------------
d.rectangle([0, 566, 712, 646], fill=(122, 52, 34))
text(d, 14, 570, "TIMELINE — TRUE DAYS, NOT ALL FRIDAY", F(BOLD, 14), CREAM)
d.line([24, 606, 688, 606], fill=GOLD, width=3)
TL = [("THU NIGHT", "Sarov blast;\ndisclosed Fri"), ("THU", "22,500 Gaza\ntents figure"),
      ("THU", "Houthi debris\nhurt 4"), ("FRI", "Hormuz 3 tankers\nCLAIM"),
      ("FRI", "US payrolls\n-6,000"), ("FRI", "RBI rate\n6.00%")]
for i, (when, what) in enumerate(TL):
    tx = 58 + i * 118
    d.ellipse([tx - 7, 599, tx + 7, 613], fill=TERRA if when == "FRI" else GREY)
    text(d, tx, 586, when, F(BOLD, 11), GOLD if when == "FRI" else (220, 200, 180), "ma")
    for j, ln in enumerate(what.split("\n")):
        text(d, tx, 616 + j * 12, ln, F(SANS, 10.5), CREAM, "ma")

# ---- world map, left --------------------------------------------------------
d.rectangle([0, 646, 356, 864], fill=(30, 58, 84))
text(d, 14, 652, "WHERE IT HAPPENED", F(BOLD, 15), CREAM)
LAND = [[(28,700),(92,682),(128,706),(112,742),(76,764),(58,800),(44,836),(30,786),(22,736)],
        [(118,776),(150,782),(142,826),(122,850),(112,812)],
        [(168,700),(214,688),(238,706),(226,738),(196,752),(172,734)],
        [(188,752),(228,756),(222,806),(198,838),(184,792)],
        [(238,690),(322,678),(340,706),(306,736),(262,730),(240,714)],
        [(272,756),(322,762),(330,792),(292,806),(268,786)],
        [(306,822),(338,826),(332,848),(308,844)]]
for poly in LAND: d.polygon(poly, fill=SAND, outline=GOLD)
PINS = {1:(322,792),2:(252,700),3:(224,706),4:(238,736),5:(262,742),6:(206,694),7:(70,722),
        8:(282,748),9:(96,752),10:(52,736),11:(318,722),12:(306,706),13:(248,756)}
for n, (px, py) in PINS.items():
    d.ellipse([px-10, py-10, px+10, py+10], fill=TERRA, outline=PAPER, width=2)
    text(d, px, py-7, str(n), F(BOLD, 11), CREAM, "ma")
text(d, 14, 842, "Pins 1-13 = main stories above", F(SANS, 11), CREAM)

# ---- DATE CHECK box ----------------------------------------------------------
d.rectangle([356, 646, 712, 864], fill=(44, 66, 58))
d.rectangle([356, 646, 712, 680], fill=GOLD)
text(d, 370, 652, "DATE CHECK — NOT FRIDAY NEWS", F(BOLD, 17), FERN)
DC = ["Kept out of Friday's count, true days shown:",
      "• González returned to Venezuela — Thu",
      "• Russian strike on Kyiv mall, 4 dead — Thu",
      "• Nepal: 3,915 missing declared dead — 3 Dec",
      "• WMO strongest El Niño warning — 3 Dec",
      "• One-tanker Hormuz claim — Thu (also 1 Dec)",
      "• Canada to miss 2030 emissions goal — Thu",
      "• Gaza 22,500 tents figure Thu; child Wed",
      "Above: dated Fri, or labelled Thu/Wed."]
for i, ln in enumerate(DC):
    text(d, 370, 688 + i * 19, ln, F(BOLD if i in (0, 8) else SANS, 12.8), GOLD if i in (0, 8) else CREAM)

# ---- masthead, bottom --------------------------------------------------------
d.rectangle([0, 864, W, H], fill=FERN)
for i in range(7):
    d.rectangle([0, 864 + i * 4, W - i * 90, 866 + i * 4], fill=MOSS if i % 2 else GOLD)
text(d, 512, 884, "FRIDAY 4 DECEMBER 2026", F(SERIF, 58), CREAM, "ma")
text(d, 512, 952, "41 STORIES · 13 SCENES · SIX CONTINENTS · CLAIMS MARKED CLAIM", F(BOLD, 19), GOLD, "ma")
text(d, 512, 980, "Sources: Reuters · AP · BLS · RBI · WSJ · CoinDesk · Yonhap · Anadolu · USGS and outlets named on each story", F(SANS, 13.5), CREAM, "ma")
text(d, 512, 1000, "Every story happened or was first reported Friday 4 Dec 2026, or carries its true day.", F(SANS, 13.5), (196, 220, 200), "ma")

img.save("entry.png", optimize=True)
print("entry.png", img.size)
