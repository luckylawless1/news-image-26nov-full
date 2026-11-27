#!/usr/bin/env python3
"""The World Today - Thursday 26 November 2026. Stdlib-only poster."""
import os, struct, zlib

W = H = 1024
INK = (0x12, 0x14, 0x17)
INK2 = (0x1B, 0x1E, 0x23)
INK3 = (0x22, 0x26, 0x2C)
LEMON = (0xF2, 0xCF, 0x1D)
LEMON_L = (0xF8, 0xDE, 0x4A)
LEMON_D = (0xD8, 0xB3, 0x0C)
GOLD = (0xD4, 0xB0, 0x64)
PAPER = (0xF4, 0xF1, 0xE8)
OLIVE = (0x6E, 0x5A, 0x1E)
WHITE = (0xFF, 0xFF, 0xFF)

buf = bytearray(W * H * 3)

def px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i], buf[i+1], buf[i+2] = c

def rect(x, y, w, h, c):
    for yy in range(y, y + h):
        for xx in range(x, x + w):
            px(xx, yy, c)

def hline(x, y, w, c, t=1):
    rect(x, y, w, t, c)

def vline(x, y, h, c, t=1):
    rect(x, y, t, h, c)

def para(x, y, w, h, slant, c):
    # parallelogram slanting left as y increases
    for yy in range(h):
        off = int(slant * yy / max(1, h - 1))
        rect(x - off, y + yy, w, 1, c)

def outline(x, y, w, h, c, t=2):
    hline(x, y, w, c, t); hline(x, y + h - t, w, c, t)
    vline(x, y, h, c, t); vline(x + w - t, y, h, c, t)

# 5x7 condensed bitmap font, rows top to bottom, 5 bits per row.
FONT = {
 'A': (0x0E,0x11,0x11,0x1F,0x11,0x11,0x11),
 'B': (0x1E,0x11,0x11,0x1E,0x11,0x11,0x1E),
 'C': (0x0E,0x11,0x10,0x10,0x10,0x11,0x0E),
 'D': (0x1C,0x12,0x11,0x11,0x11,0x12,0x1C),
 'E': (0x1F,0x10,0x10,0x1E,0x10,0x10,0x1F),
 'F': (0x1F,0x10,0x10,0x1E,0x10,0x10,0x10),
 'G': (0x0E,0x11,0x10,0x17,0x11,0x11,0x0F),
 'H': (0x11,0x11,0x11,0x1F,0x11,0x11,0x11),
 'I': (0x0E,0x04,0x04,0x04,0x04,0x04,0x0E),
 'J': (0x07,0x02,0x02,0x02,0x02,0x12,0x0C),
 'K': (0x11,0x12,0x14,0x18,0x14,0x12,0x11),
 'L': (0x10,0x10,0x10,0x10,0x10,0x10,0x1F),
 'M': (0x11,0x1B,0x15,0x15,0x11,0x11,0x11),
 'N': (0x11,0x19,0x15,0x13,0x11,0x11,0x11),
 'O': (0x0E,0x11,0x11,0x11,0x11,0x11,0x0E),
 'P': (0x1E,0x11,0x11,0x1E,0x10,0x10,0x10),
 'Q': (0x0E,0x11,0x11,0x11,0x15,0x12,0x0D),
 'R': (0x1E,0x11,0x11,0x1E,0x14,0x12,0x11),
 'S': (0x0F,0x10,0x10,0x0E,0x01,0x01,0x1E),
 'T': (0x1F,0x04,0x04,0x04,0x04,0x04,0x04),
 'U': (0x11,0x11,0x11,0x11,0x11,0x11,0x0E),
 'V': (0x11,0x11,0x11,0x11,0x11,0x0A,0x04),
 'W': (0x11,0x11,0x11,0x15,0x15,0x1B,0x11),
 'X': (0x11,0x0A,0x04,0x04,0x04,0x0A,0x11),
 'Y': (0x11,0x11,0x0A,0x04,0x04,0x04,0x04),
 'Z': (0x1F,0x01,0x02,0x04,0x08,0x10,0x1F),
 '0': (0x0E,0x11,0x13,0x15,0x19,0x11,0x0E),
 '1': (0x04,0x0C,0x04,0x04,0x04,0x04,0x0E),
 '2': (0x0E,0x11,0x01,0x02,0x04,0x08,0x1F),
 '3': (0x1E,0x01,0x01,0x0E,0x01,0x01,0x1E),
 '4': (0x02,0x06,0x0A,0x12,0x1F,0x02,0x02),
 '5': (0x1F,0x10,0x1E,0x01,0x01,0x11,0x0E),
 '6': (0x06,0x08,0x10,0x1E,0x11,0x11,0x0E),
 '7': (0x1F,0x01,0x02,0x04,0x08,0x08,0x08),
 '8': (0x0E,0x11,0x11,0x0E,0x11,0x11,0x0E),
 '9': (0x0E,0x11,0x11,0x0F,0x01,0x02,0x0C),
 ' ': (0,0,0,0,0,0,0),
 '.': (0,0,0,0,0,0x0C,0x0C),
 ',': (0,0,0,0,0x0C,0x04,0x08),
 ':': (0,0x0C,0x0C,0,0x0C,0x0C,0),
 ';': (0,0x0C,0x0C,0,0x0C,0x04,0x08),
 '-': (0,0,0,0x1F,0,0,0),
 '+': (0,0x04,0x04,0x1F,0x04,0x04,0),
 '/': (0x01,0x01,0x02,0x04,0x08,0x10,0x10),
 '%': (0x18,0x19,0x02,0x04,0x08,0x13,0x03),
 '$': (0x04,0x0F,0x14,0x0E,0x05,0x1E,0x04),
 '&': (0x0C,0x12,0x14,0x08,0x15,0x12,0x0D),
 "'": (0x04,0x04,0x08,0,0,0,0),
 '!': (0x04,0x04,0x04,0x04,0x04,0,0x04),
 '?': (0x0E,0x11,0x01,0x02,0x04,0,0x04),
 '(': (0x02,0x04,0x08,0x08,0x08,0x04,0x02),
 ')': (0x08,0x04,0x02,0x02,0x02,0x04,0x08),
}

def text_w(s, scale, tracking=1):
    if not s:
        return 0
    return len(s) * (5 * scale + tracking) - tracking

def draw_text(x, y, s, scale, c, tracking=1):
    cx = x
    for ch in s.upper():
        glyph = FONT.get(ch, FONT[' '])
        for row in range(7):
            bits = glyph[row]
            for col in range(5):
                if bits & (1 << (4 - col)):
                    rect(cx + col * scale, y + row * scale, scale, scale, c)
        cx += 5 * scale + tracking
    return cx - tracking

def draw_text_r(x_right, y, s, scale, c, tracking=1):
    return draw_text(x_right - text_w(s, scale, tracking), y, s, scale, c, tracking)

def draw_text_c(x_center, y, s, scale, c, tracking=1):
    return draw_text(x_center - text_w(s, scale, tracking) // 2, y, s, scale, c, tracking)

def wrap(s, scale, max_w, tracking=1):
    words, lines, cur = s.split(), [], ""
    for wd in words:
        trial = wd if not cur else cur + " " + wd
        if text_w(trial, scale, tracking) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines

def pic_flame(x, y):
    # derrick + flame, schematic
    vline(x + 6, y, 34, GOLD, 3); vline(x + 30, y, 34, GOLD, 3)
    hline(x + 2, y + 32, 36, GOLD, 3)
    for i in range(5):
        hline(x + 8 + i * 2, y + 6 + i * 6, 22 - i * 4, GOLD, 2)
    rect(x + 44, y + 10, 6, 10, LEMON)
    rect(x + 42, y + 4, 10, 8, LEMON_L)
    rect(x + 46, y - 2, 4, 8, GOLD)

def pic_bars(x, y):
    for i, hh in enumerate((12, 20, 28, 36)):
        rect(x + i * 14, y + 36 - hh, 10, hh, LEMON if i == 3 else INK3)
        outline(x + i * 14, y + 36 - hh, 10, hh, GOLD, 1)
    # gold trend line, stepped pixels
    pts = [(x, y + 28), (x + 14, y + 22), (x + 28, y + 14), (x + 44, y + 4)]
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        steps = max(abs(bx - ax), abs(by - ay))
        for s in range(steps + 1):
            rect(ax + (bx - ax) * s // steps, ay + (by - ay) * s // steps, 3, 3, GOLD)

def pic_atom(x, y):
    cx, cy = x + 24, y + 18
    rect(cx - 2, cy - 2, 5, 5, LEMON)
    for dx, dy in ((-18, 0), (18, 0), (-9, -14), (9, 14), (9, -14), (-9, 14)):
        rect(cx + dx - 2, cy + dy - 2, 4, 4, GOLD)
    hline(cx - 20, cy, 42, GOLD, 1); vline(cx, cy - 16, 34, GOLD, 1)

def pic_pin(x, y):
    cx = x + 24
    for yy in range(24):
        wdt = 20 - abs(yy - 10)
        if wdt > 2:
            rect(cx - wdt // 2, y + yy, wdt, 1, LEMON)
    rect(cx - 4, y + 6, 8, 8, INK)
    rect(cx - 1, y + 24, 3, 12, LEMON_D)
    hline(x, y + 38, 48, GOLD, 2)

LEADS = [
    (1, ["BRENT SETTLES AT", "$96.57 AS HOUTHIS", "CLAIM REFINERY HIT"], "REUTERS - OIL / HORMUZ"),
    (2, ["US PROPOSES TARIFFS", "ON 14 PARTNERS:", "CHINA 20% VIETNAM 35%"], "REUTERS - USTR PROBE"),
    (3, ["KIM CALLS FOR WIDER", "TACTICAL NUCLEAR", "DEPLOYMENT"], "KCNA VIA REUTERS"),
    (4, ["ISRAELI STRIKES KILL", "9 IN GAZA OVERNIGHT", "INCL DEPUTY MINISTER"], "REUTERS - GAZA"),
]
WORLD = [
    (5, "EGYPT TANKER BLAST ON CAIRO RING ROAD KILLS 31"),
    (6, "RUSSIAN MISSILES HIT KYIV MALL; PUTIN WARNS REPLY"),
    (7, "UK NET MIGRATION FALLS TO 77,000, LOWEST SINCE 1997"),
    (8, "GERMANY ARRESTS TWO OVER SYNAGOGUE PLOT CLAIMS"),
    (9, "INDONESIA GOLD MINE FLOOD: 13 DEAD, 13 MISSING"),
    (10, "BANGKOK REFINERY EXPLOSION INJURES NINE"),
    (11, "IRGC SAYS TWO TANKERS HIT MINES NEAR KHASAB"),
    (12, "JUDGES URGE DROPPING NETANYAHU CASE 4000, REPORTS SAY"),
    (13, "INDIA MARKS 18 YEARS SINCE 26/11 MUMBAI ATTACKS"),
    (14, "NEW YORK COURT UPHOLDS MAMDANI RENT FREEZE"),
    (15, "SPAIN HEADS TO SNAP POLLS SUNDAY; VOX EYES POWER"),
]
MARKETS = [
    (16, "TAIWAN SHARES REBOUND 900+ POINTS INTRADAY"),
    (17, "ASIA BOUNCES: NIKKEI +1.6%, SEOUL +1.9%"),
    (18, "THANKSGIVING TURKEY AT RECORD $2 A POUND"),
    (19, "NORSE ATLANTIC FLAGS BANKRUPTCY RISK"),
    (20, "GOLD EASES 0.4% TO $3,566 AN OUNCE"),
    (21, "DOLLAR EASES; 10-YEAR YIELD AT 4.85%"),
]
SPORT = [
    (22, "CHESS GAME 3: 60-MOVE DRAW, LEVEL 1.5-1.5"),
    (23, "SRI LANKA A BEAT INDIA A BY 8 WICKETS"),
    (24, "EUROPA: MILAN RALLY, PLZEN THRASH BENFICA 4-0"),
    (25, "NFL: BEARS STUN LIONS 39-35 AT THE DEATH"),
    (26, "BRIGHTON AND AJAX BOTH WIN 4-0 IN EUROPE"),
]
CULTURE = [
    (27, "MACY'S PARADE PUSHED TO SATURDAY BY STORM"),
    (28, "US ARMY BLASTS 4,500 KG OF AGEING EXPLOSIVES"),
    (29, "POPE LEO CALLS COP31 COLLAPSE TROUBLING"),
    (30, "BANGLADESH GARMENT WORKERS PROTEST WAGE HIKE"),
]

def masthead():
    rect(0, 0, W, H, INK)
    # ink + gold bars at left of the plate
    rect(24, 18, 10, 82, GOLD); rect(38, 18, 22, 82, INK3)
    rect(38, 18, 22, 10, LEMON)
    # lemon parallelogram brand plate
    para(78, 18, 520, 82, 18, LEMON)
    para(78, 18, 520, 10, 2, LEMON_L)
    draw_text(104, 34, "THE WORLD TODAY", 4, INK, 2)
    draw_text(104, 72, "COMPLETE DAY EDITION - 30 STORIES", 1, OLIVE, 2)
    # gold date block
    rect(622, 18, 218, 82, INK2); outline(622, 18, 218, 82, GOLD, 2)
    draw_text_c(731, 28, "THURSDAY", 2, GOLD, 2)
    draw_text_c(731, 50, "26 NOVEMBER", 2, PAPER, 2)
    draw_text_c(731, 72, "2026", 2, GOLD, 2)
    # small bug plate, top right (same plate, shrunk)
    para(862, 18, 138, 40, 8, LEMON)
    draw_text_c(928, 30, "WT NEWS", 2, INK, 1)
    draw_text(862, 66, "ILLUSTRATION /", 1, GOLD, 1)
    draw_text(862, 76, "SCHEMATIC", 1, GOLD, 1)
    draw_text(862, 88, "NO PHOTOGRAPHS", 1, PAPER, 1)
    hline(0, 118, W, GOLD, 4)

def lead_tiles():
    pics = [None, pic_bars, pic_atom, pic_pin]
    for i, (num, lines, src) in enumerate(LEADS):
        x = 24 + i * 247
        rect(x, 124, 235, 168, INK2)
        hline(x, 124, 235, LEMON, 4)
        rect(x + 10, 136, 30, 28, LEMON)
        draw_text_c(x + 25, 143, str(num), 2, INK, 0)
        draw_text(x + 48, 143, "LEAD", 1, GOLD, 2)
        for j, ln in enumerate(lines):
            draw_text(x + 10, 172 + j * 18, ln, 2, PAPER, 0)
        draw_text(x + 10, 232, src, 1, GOLD, 1)
        if i == 0:
            # the one stamp, in clear space at the tile foot
            para(x + 92, 248, 128, 30, 6, LEMON)
            outline(x + 92, 248, 128, 30, INK, 1)
            draw_text_c(x + 153, 256, "BRENT $96.57", 2, INK, 0)
            pic_flame(x + 18, 244)
        else:
            pics[i](x + 92, 240)

def section(y, name, rows, bars=False):
    # lemon tab + eyebrow date
    para(24, y, 46 + text_w(name, 2, 2), 26, 5, LEMON)
    draw_text(36, y + 6, name, 2, INK, 2)
    draw_text_r(1000, y + 8, "THU 26 NOV 2026", 1, GOLD, 2)
    if bars:
        bx = 560
        draw_text(bx, y + 2, "BRENT +1.2%", 1, PAPER, 1)
        rect(bx, y + 12, 60, 7, LEMON)
        draw_text(bx + 150, y + 2, "NIKKEI +1.6%", 1, PAPER, 1)
        rect(bx + 150, y + 12, 80, 7, GOLD)
        draw_text(bx + 250, y + 2, "ONE SCALE", 1, GOLD, 1)
    y += 30
    for idx, (num, head) in enumerate(rows):
        col, row = idx % 2, idx // 2
        x, yy = 24 + col * 494, y + row * 36
        if row % 2 == 0:
            rect(x, yy, 482, 34, INK2)
        rect(x, yy, 30, 34, LEMON if col == 0 else GOLD)
        draw_text_c(x + 15, yy + 10, str(num), 2, INK, 0)
        lines = wrap(head, 2, 436, 0)
        if len(lines) <= 2:
            top = yy + 10 if len(lines) == 1 else yy + 1
            for j, ln in enumerate(lines):
                draw_text(x + 38, top + j * 17, ln, 2, PAPER, 0)
        else:
            lines = wrap(head, 1, 436, 1)
            for j, ln in enumerate(lines[:2]):
                draw_text(x + 38, yy + 4 + j * 12, ln, 1, PAPER, 1)
    return y + ((len(rows) + 1) // 2) * 36 + 2

def strap(y):
    draw_text_r(1000, y, "SOURCE: REUTERS AP UEFA FIDE ONS", 1, GOLD, 1)
    rect(0, 976, W, 40, PAPER)
    rect(0, 976, W, 4, LEMON)
    draw_text(24, 988, "THURSDAY 26 NOVEMBER 2026", 2, INK, 1)
    draw_text(330, 988, "- THE DAY'S WORLD NEWS", 2, OLIVE, 1)
    rect(856, 976, 168, 40, INK)
    draw_text_c(940, 984, "30 STORIES", 1, LEMON, 1)
    draw_text_c(940, 996, "ONE PAGE", 1, PAPER, 1)

def build():
    masthead()
    lead_tiles()
    y = 300
    y = section(y, "WORLD", WORLD)
    y = section(y, "MARKETS & BUSINESS", MARKETS, bars=True)
    y = section(y, "SPORT", SPORT)
    y = section(y, "CULTURE & MORE", CULTURE)
    strap(y + 6)
    return y

def encode_png():
    raw = bytearray()
    stride = W * 3
    for yy in range(H):
        raw.append(0)
        raw += buf[yy * stride:(yy + 1) * stride]
    def chunk(tag, data):
        out = struct.pack(">I", len(data)) + tag + data
        return out + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    return png

def main():
    build()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as fh:
        fh.write(encode_png())
    print(path)

if __name__ == "__main__":
    main()
