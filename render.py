#!/usr/bin/env python3
"""Draw the Saturday 5 December 2026 one-page world news summary.

The page is drawn from data.py with Pillow and saved as entry.png
(1024x1024). Nothing on the page moves: fixed fonts, fixed geometry,
no clock, no network, no randomness, so two runs produce a
byte-identical PNG.

Reading order, top to bottom:
  navy masthead with a gold rule, then a TOP LINES ticker,
  story 1 as a full-width lead, stories 2-3 as half-width features,
  an IN NUMBERS strip, stories 4-13 in three region columns,
  a world map with numbered pins next to sixteen one-line briefs,
  and a footer listing the stories that were checked and left out
  because they are not Dec 5 news.
"""
import os

from PIL import Image, ImageDraw, ImageFont

from data import REGION, TOPLINES, FIGURES, STORIES, BRIEFS, NOT_TODAY

SIDE = 1024
MARGIN = 14
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FONTS = {
    "serif": "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    "sans": "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    "sansb": "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
}

# --- palette ---------------------------------------------------------------
NAVY = (16, 42, 58)
BRASS = (198, 158, 44)
CREAM = (247, 244, 237)
CARD = (255, 255, 255)
MIST = (238, 236, 230)
ASH = (96, 100, 104)
SOOT = (24, 24, 24)
SNOW = (255, 255, 255)
POOL = (168, 205, 225)
SEACOL = (40, 100, 150)
SEACOL2 = (50, 110, 160)
SAND = (205, 175, 125)
VERDICT_FILL = {"CONFIRMED": (28, 120, 70), "REPORTED": (180, 120, 20),
                "CLAIM": (150, 150, 150)}


class Sheet:
    """A 1024x1024 page with cached fonts and small drawing helpers."""

    def __init__(self):
        self.img = Image.new("RGB", (SIDE, SIDE), CREAM)
        self.d = ImageDraw.Draw(self.img)
        self._fonts = {}

    def f(self, kind, size):
        key = (kind, size)
        if key not in self._fonts:
            self._fonts[key] = ImageFont.truetype(FONTS[kind], size)
        return self._fonts[key]

    def put(self, xy, s, kind, size, fill=SOOT, anchor="la"):
        self.d.text(xy, s, font=self.f(kind, size), fill=fill, anchor=anchor)

    def measure(self, s, kind, size):
        return self.d.textlength(s, font=self.f(kind, size))

    def fit(self, s, kind, size, width):
        """Greedy word wrap: lines that each fit inside width."""
        fnt = self.f(kind, size)
        lines, cur = [], ""
        for word in s.split():
            trial = (cur + " " + word).strip()
            if self.d.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        return lines

    def para(self, x, y, s, kind, size, width, fill=SOOT, gap=3):
        """Draw a wrapped paragraph; return the y below its last line."""
        step = size + gap
        for line in self.fit(s, kind, size, width):
            self.put((x, y), line, kind, size, fill=fill)
            y += step
        return y

    def pill(self, x, y, label, kind, size, bg, fg=SNOW):
        """Rounded label chip; returns its width."""
        w = self.measure(label, kind, size) + 10
        h = size + 6
        self.d.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=bg)
        self.put((x + 5, y + 3), label, kind, size, fill=fg)
        return w

    def verdict_pill(self, x, y, verdict, kind, size):
        return self.pill(x, y, verdict, kind, size,
                         VERDICT_FILL.get(verdict, (28, 120, 70)))

    def disc(self, cx, cy, n, colour):
        """Numbered disc, centred on (cx, cy)."""
        r = 11
        self.d.ellipse([cx - r, cy - r, cx + r, cy + r],
                       fill=colour, outline=SNOW, width=2)
        self.put((cx, cy - 6), str(n), "sansb", 11, fill=SNOW, anchor="ma")

    def shorten(self, s, kind, size, width):
        """Cut a headline down with an ellipsis until it fits width."""
        fnt = self.f(kind, size)
        cut = s
        while self.d.textlength(cut, font=fnt) > width and len(cut) > 10:
            cut = cut[:-1]
        if cut != s:
            cut = cut.rstrip() + "\u2026"
        return cut


# --- drawn editorial scenes -------------------------------------------------
# Each painter fills its box with a small flat illustration made of
# code shapes only: sky, sea, land and one or two props that say what
# the story is about. All coordinates are fractions of the box so the
# same painter works at any card size.


def _sky(cv, x, y, w, h):
    cv.d.rectangle([x, y, x + w, y + h], fill=POOL)


def art_jet(cv, x, y, w, h):
    """F-16 over the sea, drone boat below, pilot's chute upper right."""
    _sky(cv, x, y, w, h)
    cv.d.rectangle([x, y + h * 0.60, x + w, y + h], fill=SEACOL)
    cv.d.line([x + w * 0.06, y + h * 0.68, x + w * 0.94, y + h * 0.68],
              fill=(120, 180, 210), width=1)
    cv.d.line([x + w * 0.10, y + h * 0.86, x + w * 0.90, y + h * 0.86],
              fill=SNOW, width=2)
    # drone boat: dark hull, pale cabin, thin mast
    cv.d.polygon([(x + w * 0.56, y + h * 0.74), (x + w * 0.88, y + h * 0.74),
                  (x + w * 0.82, y + h * 0.86), (x + w * 0.62, y + h * 0.86)],
                 fill=(110, 110, 118))
    cv.d.rectangle([x + w * 0.66, y + h * 0.64, x + w * 0.74, y + h * 0.74],
                   fill=(165, 165, 170))
    cv.d.line([x + w * 0.70, y + h * 0.54, x + w * 0.70, y + h * 0.64],
              fill=SOOT, width=2)
    # jet in profile, nose right: fuselage, swept wing, tail fin
    cv.d.polygon([(x + w * 0.06, y + h * 0.36), (x + w * 0.48, y + h * 0.28),
                  (x + w * 0.54, y + h * 0.32), (x + w * 0.48, y + h * 0.36),
                  (x + w * 0.12, y + h * 0.40)], fill=(72, 78, 88))
    cv.d.polygon([(x + w * 0.28, y + h * 0.32), (x + w * 0.40, y + h * 0.50),
                  (x + w * 0.32, y + h * 0.50)], fill=(72, 78, 88))
    cv.d.polygon([(x + w * 0.06, y + h * 0.36), (x + w * 0.12, y + h * 0.18),
                  (x + w * 0.16, y + h * 0.36)], fill=(72, 78, 88))
    cv.d.ellipse([x + w * 0.42, y + h * 0.28, x + w * 0.48, y + h * 0.33],
                 fill=(150, 200, 230))
    # parachute: filled half-disc canopy, two shroud lines, pilot dot
    cv.d.pieslice([x + w * 0.72, y + h * 0.04, x + w * 0.90, y + h * 0.22],
                  180, 360, fill=SNOW)
    cv.d.line([x + w * 0.74, y + h * 0.13, x + w * 0.81, y + h * 0.27],
              fill=SNOW, width=1)
    cv.d.line([x + w * 0.88, y + h * 0.13, x + w * 0.81, y + h * 0.27],
              fill=SNOW, width=1)
    cv.d.ellipse([x + w * 0.79, y + h * 0.27, x + w * 0.83, y + h * 0.31],
                 fill=SOOT)


def art_tunnel(cv, x, y, w, h):
    """Highway tunnel mouth: rock face, black bore, flames, smoke."""
    _sky(cv, x, y, w, h)
    cv.d.rectangle([x, y, x + w, y + h * 0.55], fill=(148, 138, 118))
    cv.d.ellipse([x + w * 0.18, y + h * 0.18, x + w * 0.82, y + h * 0.98],
                 fill=(28, 26, 24))
    cv.d.polygon([(x + w * 0.36, y + h * 0.98), (x + w * 0.44, y + h * 0.58),
                  (x + w * 0.52, y + h * 0.98)], fill=(250, 140, 20))
    cv.d.polygon([(x + w * 0.54, y + h * 0.98), (x + w * 0.60, y + h * 0.68),
                  (x + w * 0.66, y + h * 0.98)], fill=(250, 200, 40))
    cv.d.ellipse([x + w * 0.28, y + h * 0.26, x + w * 0.46, y + h * 0.46],
                 fill=(205, 205, 205))
    cv.d.ellipse([x + w * 0.56, y + h * 0.16, x + w * 0.72, y + h * 0.34],
                 fill=(225, 225, 225))


def art_mine(cv, x, y, w, h):
    """Desert camp at the foot of two dunes, headframe on the right."""
    _sky(cv, x, y, w, h)
    cv.d.rectangle([x, y + h * 0.62, x + w, y + h], fill=SAND)
    cv.d.polygon([(x, y + h * 0.62), (x + w * 0.28, y + h * 0.22),
                  (x + w * 0.52, y + h * 0.62)], fill=(172, 136, 86))
    cv.d.polygon([(x + w * 0.44, y + h * 0.62), (x + w * 0.68, y + h * 0.12),
                  (x + w, y + h * 0.62)], fill=(152, 116, 72))
    # headframe: A-frame legs, crossbar, sheave wheel dot
    cv.d.line([x + w * 0.64, y + h * 0.62, x + w * 0.68, y + h * 0.22],
              fill=(60, 60, 70), width=3)
    cv.d.line([x + w * 0.74, y + h * 0.62, x + w * 0.68, y + h * 0.22],
              fill=(60, 60, 70), width=3)
    cv.d.line([x + w * 0.65, y + h * 0.42, x + w * 0.72, y + h * 0.42],
              fill=(60, 60, 70), width=2)
    cv.d.ellipse([x + w * 0.66, y + h * 0.20, x + w * 0.70, y + h * 0.24],
                 fill=(60, 60, 70))
    # camp huts
    cv.d.rectangle([x + w * 0.10, y + h * 0.48, x + w * 0.28, y + h * 0.62],
                   fill=(242, 236, 222))
    cv.d.rectangle([x + w * 0.32, y + h * 0.54, x + w * 0.44, y + h * 0.62],
                   fill=(222, 216, 202))


def art_chart(cv, x, y, w, h):
    """Falling market: eight bars stepping down, blue then red."""
    cv.d.rectangle([x, y, x + w, y + h], fill=(238, 241, 244))
    base = y + h - 6
    vals = [0.88, 0.82, 0.80, 0.66, 0.52, 0.40, 0.28, 0.16]
    bw = w / 10
    for i, v in enumerate(vals):
        col = (60, 120, 180) if i < 3 else (200, 60, 40)
        cv.d.rectangle([x + 8 + i * bw, base - v * (h - 18),
                        x + 8 + (i + 0.7) * bw, base], fill=col)
    cv.d.line([x + 6, base, x + w - 6, base], fill=SOOT, width=2)


def art_podium(cv, x, y, w, h):
    """Press briefing: lectern, speaker, two flags."""
    _sky(cv, x, y, w, h)
    cv.d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(212, 196, 170))
    # flags left and right, different heights
    cv.d.line([x + w * 0.16, y + h * 0.14, x + w * 0.16, y + h * 0.62],
              fill=SOOT, width=2)
    cv.d.rectangle([x + w * 0.16, y + h * 0.14, x + w * 0.26, y + h * 0.34],
                   fill=(180, 40, 40))
    cv.d.line([x + w * 0.84, y + h * 0.20, x + w * 0.84, y + h * 0.62],
              fill=SOOT, width=2)
    cv.d.rectangle([x + w * 0.74, y + h * 0.20, x + w * 0.84, y + h * 0.38],
                   fill=(40, 60, 100))
    # speaker: head, shoulders, lectern
    cv.d.ellipse([x + w * 0.44, y + h * 0.18, x + w * 0.56, y + h * 0.38],
                 fill=(212, 172, 132))
    cv.d.rectangle([x + w * 0.38, y + h * 0.38, x + w * 0.62, y + h * 0.50],
                   fill=(30, 30, 40))
    cv.d.rectangle([x + w * 0.30, y + h * 0.50, x + w * 0.70, y + h * 0.66],
                   fill=(40, 60, 100))


def art_court(cv, x, y, w, h):
    """Courthouse front: pediment, beam, four columns, steps."""
    _sky(cv, x, y, w, h)
    cv.d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(212, 196, 170))
    cv.d.polygon([(x + w * 0.30, y + h * 0.24), (x + w * 0.50, y + h * 0.06),
                  (x + w * 0.70, y + h * 0.24)], fill=(182, 156, 112))
    cv.d.rectangle([x + w * 0.08, y + h * 0.24, x + w * 0.92, y + h * 0.34],
                   fill=(192, 172, 132))
    for i in range(4):
        cx = x + w * (0.20 + i * 0.20)
        cv.d.rectangle([cx - 5, y + h * 0.34, cx + 5, y + h * 0.62],
                       fill=(202, 186, 152))


def art_ship(cv, x, y, w, h):
    """Warship at sea: grey hull, bridge, mast, red ensign."""
    _sky(cv, x, y, w, h)
    cv.d.rectangle([x, y + h * 0.60, x + w, y + h], fill=SEACOL2)
    cv.d.polygon([(x + w * 0.14, y + h * 0.60), (x + w * 0.86, y + h * 0.60),
                  (x + w * 0.76, y + h * 0.44), (x + w * 0.24, y + h * 0.44)],
                 fill=(118, 118, 124))
    cv.d.rectangle([x + w * 0.40, y + h * 0.24, x + w * 0.58, y + h * 0.44],
                   fill=(162, 162, 166))
    cv.d.line([x + w * 0.49, y + h * 0.08, x + w * 0.49, y + h * 0.24],
              fill=SOOT, width=2)
    cv.d.polygon([(x + w * 0.49, y + h * 0.08), (x + w * 0.66, y + h * 0.15),
                  (x + w * 0.49, y + h * 0.22)], fill=(198, 32, 32))


def art_tanker(cv, x, y, w, h):
    """Tanker hit: long rust-red hull, white cabin, flame and smoke."""
    _sky(cv, x, y, w, h)
    cv.d.rectangle([x, y + h * 0.60, x + w, y + h], fill=SEACOL2)
    cv.d.rectangle([x + w * 0.08, y + h * 0.44, x + w * 0.92, y + h * 0.60],
                   fill=(92, 42, 42))
    cv.d.rectangle([x + w * 0.12, y + h * 0.36, x + w * 0.26, y + h * 0.44],
                   fill=(205, 205, 205))
    cv.d.polygon([(x + w * 0.56, y + h * 0.44), (x + w * 0.62, y + h * 0.24),
                  (x + w * 0.68, y + h * 0.44)], fill=(250, 140, 20))
    cv.d.ellipse([x + w * 0.60, y + h * 0.14, x + w * 0.74, y + h * 0.28],
                 fill=(222, 222, 222))


def art_flood(cv, x, y, w, h):
    """Flooded tent camp: two tents, water line, white wave arcs."""
    _sky(cv, x, y, w, h)
    cv.d.polygon([(x + w * 0.08, y + h * 0.68), (x + w * 0.24, y + h * 0.32),
                  (x + w * 0.40, y + h * 0.68)], fill=(242, 242, 232))
    cv.d.polygon([(x + w * 0.50, y + h * 0.68), (x + w * 0.66, y + h * 0.32),
                  (x + w * 0.82, y + h * 0.68)], fill=(222, 222, 212))
    cv.d.rectangle([x, y + h * 0.68, x + w, y + h], fill=(70, 130, 180))
    for i in range(4):
        cv.d.arc([x + 10 + i * 22, y + h * 0.76, x + 30 + i * 22,
                  y + h * 0.90], 0, 180, fill=SNOW, width=2)


def art_vote(cv, x, y, w, h):
    """Election day: ballot box, a marked ballot, a queue of voters."""
    _sky(cv, x, y, w, h)
    cv.d.rectangle([x, y + h * 0.60, x + w, y + h], fill=(192, 182, 162))
    cv.d.rectangle([x + w * 0.30, y + h * 0.44, x + w * 0.70, y + h * 0.70],
                   fill=(60, 90, 140))
    cv.d.rectangle([x + w * 0.42, y + h * 0.44, x + w * 0.58, y + h * 0.49],
                   fill=(20, 20, 30))
    cv.d.rectangle([x + w * 0.42, y + h * 0.18, x + w * 0.58, y + h * 0.40],
                   fill=SNOW, outline=SOOT, width=1)
    cv.d.line([x + w * 0.45, y + h * 0.32, x + w * 0.49, y + h * 0.37],
              fill=(28, 120, 70), width=2)
    cv.d.line([x + w * 0.49, y + h * 0.37, x + w * 0.55, y + h * 0.24],
              fill=(28, 120, 70), width=2)
    for i in range(5):
        cx = x + w * (0.10 + i * 0.18)
        cv.d.ellipse([cx - 6, y + h * 0.72, cx + 6, y + h * 0.86],
                     fill=(60 + i * 10, 70, 90))


def art_chip(cv, x, y, w, h):
    """Semiconductor: dark board, green die, gold pins both sides."""
    cv.d.rectangle([x, y, x + w, y + h], fill=(30, 40, 70))
    cv.d.rectangle([x + w * 0.32, y + h * 0.24, x + w * 0.68, y + h * 0.76],
                   fill=(20, 90, 60))
    cv.d.rectangle([x + w * 0.42, y + h * 0.38, x + w * 0.58, y + h * 0.62],
                   fill=(120, 220, 160))
    for i in range(4):
        yy = y + h * (0.30 + i * 0.14)
        cv.d.line([x + w * 0.14, yy, x + w * 0.32, yy], fill=BRASS, width=2)
        cv.d.line([x + w * 0.68, yy, x + w * 0.86, yy], fill=BRASS, width=2)


def art_deal(cv, x, y, w, h):
    """Handshake deal: globe behind, two hands meeting in the middle."""
    _sky(cv, x, y, w, h)
    cv.d.ellipse([x + w * 0.30, y + h * 0.08, x + w * 0.70, y + h * 0.92],
                 fill=(70, 130, 180))
    cv.d.arc([x + w * 0.34, y + h * 0.18, x + w * 0.66, y + h * 0.82],
             200, 340, fill=(120, 200, 120), width=3)
    cv.d.arc([x + w * 0.34, y + h * 0.18, x + w * 0.66, y + h * 0.82],
             20, 160, fill=(120, 200, 120), width=3)
    cv.d.rectangle([x + w * 0.14, y + h * 0.42, x + w * 0.44, y + h * 0.60],
                   fill=(212, 172, 132))
    cv.d.rectangle([x + w * 0.56, y + h * 0.42, x + w * 0.86, y + h * 0.60],
                   fill=(192, 152, 116))
    cv.d.rectangle([x + w * 0.40, y + h * 0.45, x + w * 0.60, y + h * 0.57],
                   fill=(232, 202, 162))


def art_generic(cv, x, y, w, h):
    """Fallback: grey skyline for a story with no dedicated scene."""
    _sky(cv, x, y, w, h)
    cv.d.rectangle([x, y + h * 0.60, x + w, y + h], fill=(190, 190, 190))
    for i, bh in enumerate([0.35, 0.50, 0.30, 0.55, 0.40]):
        cv.d.rectangle([x + w * (0.06 + i * 0.18), y + h * (0.65 - bh),
                        x + w * (0.20 + i * 0.18), y + h * 0.65],
                       fill=(120, 120, 130))


ART = {"jet": art_jet, "tunnel": art_tunnel, "mine": art_mine,
       "chart": art_chart, "podium": art_podium, "court": art_court,
       "ship": art_ship, "tanker": art_tanker, "flood": art_flood,
       "vote": art_vote, "chip": art_chip, "deal": art_deal}


# --- world map ---------------------------------------------------------------
# Simplified continent outlines, drawn from lon/lat by hand: far fewer
# points than a real coastline file, but the shapes are recognisable at
# the size they are printed. Equirectangular projection, lat 78..-58.

MAP_LAND = (206, 192, 168)
MAP_SEA = (223, 233, 240)

N_AMERICA = [(-168, 66), (-158, 58), (-140, 60), (-130, 54), (-124, 40),
             (-117, 33), (-110, 24), (-105, 20), (-97, 16), (-90, 14),
             (-83, 9), (-79, 9), (-81, 13), (-87, 16), (-90, 21), (-97, 26),
             (-93, 30), (-84, 30), (-81, 25), (-76, 35), (-74, 40),
             (-70, 43), (-65, 44), (-60, 47), (-55, 52), (-60, 55),
             (-65, 58), (-72, 62), (-80, 62), (-88, 66), (-95, 69),
             (-110, 68), (-125, 70), (-145, 70), (-158, 71), (-165, 68)]
GREENLAND = [(-55, 60), (-45, 60), (-40, 65), (-30, 68), (-22, 70),
             (-30, 76), (-50, 76), (-58, 72)]
S_AMERICA = [(-78, 7), (-72, 12), (-62, 10), (-52, 5), (-50, 0), (-44, -3),
             (-35, -8), (-37, -15), (-40, -22), (-48, -28), (-54, -34),
             (-58, -38), (-64, -42), (-68, -50), (-70, -54), (-73, -50),
             (-73, -40), (-71, -30), (-70, -20), (-76, -15), (-80, -5),
             (-80, 0)]
AFRICA = [(-17, 15), (-16, 21), (-13, 27), (-9, 31), (-4, 35), (2, 37),
          (10, 37), (15, 33), (22, 32), (30, 31), (33, 28), (36, 23),
          (38, 18), (40, 15), (44, 11), (48, 11), (51, 12), (46, 5),
          (41, 0), (40, -6), (38, -12), (36, -18), (35, -24), (32, -29),
          (28, -33), (20, -35), (16, -30), (14, -22), (12, -15), (13, -10),
          (9, -1), (9, 4), (-8, 5), (-13, 8), (-17, 12)]
MADAGASCAR = [(44, -16), (48, -15), (50, -17), (48, -22), (46, -25),
              (44, -24), (43, -20)]
EURASIA = [(-9, 37), (-9, 43), (-2, 44), (-1, 48), (3, 51), (8, 55),
           (8, 58), (5, 60), (10, 62), (18, 65), (25, 70), (32, 70),
           (40, 68), (50, 69), (60, 69), (70, 72), (80, 74), (95, 76),
           (110, 76), (125, 73), (140, 72), (155, 70), (165, 69),
           (178, 65), (172, 62), (162, 59), (158, 52), (150, 59),
           (142, 54), (141, 48), (139, 42), (137, 36), (133, 34),
           (129, 33), (127, 35), (126, 38), (129, 42), (132, 43),
           (135, 44), (139, 40), (141, 36), (139, 32), (135, 33),
           (131, 33), (127, 31), (124, 30), (121, 28), (119, 24),
           (116, 22), (112, 21), (109, 19), (107, 15), (105, 9), (102, 7),
           (100, 8), (99, 11), (98, 14), (96, 16), (94, 17), (92, 21),
           (90, 22), (87, 21), (84, 18), (82, 16), (80, 13), (77, 8),
           (76, 10), (74, 15), (72, 19), (70, 21), (67, 23), (64, 25),
           (61, 25), (58, 26), (57, 26), (59, 23), (57, 20), (54, 17),
           (52, 16), (48, 14), (44, 13), (41, 16), (39, 20), (38, 23),
           (36, 27), (35, 30), (34, 31), (36, 36), (32, 36), (28, 37),
           (26, 38), (23, 36), (22, 38), (23, 40), (20, 42), (19, 44),
           (16, 44), (13, 45), (11, 44), (8, 44), (5, 43), (2, 43),
           (0, 40), (-2, 37), (-6, 36)]
BRITAIN = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53),
           (1, 51), (-3, 50)]
JAPAN = [(130, 31), (133, 34), (136, 35), (139, 36), (141, 39), (141, 42),
         (140, 44), (142, 45), (141, 42), (139, 40), (137, 38), (135, 36),
         (132, 34)]
SUMATRA = [(95, 5), (99, 2), (102, -1), (105, -4), (103, -5), (100, -1),
           (97, 3)]
JAVA = [(105, -6), (110, -7), (114, -8), (112, -7), (107, -7)]
BORNEO = [(109, 1), (113, 3), (117, 5), (119, 1), (117, -2), (114, -3),
          (110, -2)]
SULAWESI = [(119, -1), (122, 0), (123, 0), (121, -3), (120, -5)]
NEW_GUINEA = [(131, -1), (136, -2), (141, -3), (146, -6), (150, -8),
              (147, -9), (142, -8), (137, -7), (133, -4)]
PHILIPPINES = [(120, 18), (122, 17), (122, 14), (124, 10), (126, 7),
               (122, 7), (120, 10), (120, 15)]
AUSTRALIA = [(114, -22), (114, -30), (115, -34), (119, -35), (124, -33),
             (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
             (145, -38), (150, -37), (153, -32), (153, -27), (150, -23),
             (146, -19), (142, -15), (142, -11), (140, -17), (136, -15),
             (135, -12), (132, -11), (130, -13), (126, -14), (122, -17),
             (118, -20)]
NEW_ZEALAND = [(167, -45), (170, -42), (173, -40), (175, -38), (174, -41),
               (171, -44), (168, -46)]

LAND = [N_AMERICA, GREENLAND, S_AMERICA, AFRICA, MADAGASCAR, EURASIA,
        BRITAIN, JAPAN, SUMATRA, JAVA, BORNEO, SULAWESI, NEW_GUINEA,
        PHILIPPINES, AUSTRALIA, NEW_ZEALAND]

# Where each story happened, in lon/lat, for the map pins.
PINS = {1: (56.5, 26.5), 2: (119.6, 26.1), 3: (62.3, 29.0),
        4: (-74.0, 40.7), 5: (-77.0, 38.9), 6: (-77.0, 38.9),
        7: (42.1, 16.7), 8: (34.5, 31.5), 9: (-16.6, 13.4),
        10: (-122.0, 37.4), 11: (56.3, 25.1), 12: (77.2, 28.6),
        13: (4.35, 50.85)}
# Pins whose numbered disc is pushed aside with a leader line, because
# two stories share (or nearly share) one spot.
PIN_PUSH = {3: (26, -14), 4: (-24, -14), 6: (24, 14), 11: (-36, 2)}


def draw_world(cv, box):
    """Sea, land outlines, ocean names, numbered pins 1-13."""
    mx, my, mw, mh = box
    cv.d.rectangle([mx, my, mx + mw, my + mh], fill=MAP_SEA)

    def proj(lon, lat):
        return (mx + (lon + 180.0) / 360.0 * mw,
                my + (78.0 - lat) / 136.0 * mh)

    for poly in LAND:
        cv.d.polygon([proj(lon, lat) for lon, lat in poly], fill=MAP_LAND)
    for lon, lat, name in [(-150, 12, "PACIFIC"), (-150, -28, "PACIFIC"),
                           (-30, 8, "ATLANTIC"), (75, -32, "INDIAN")]:
        x, y = proj(lon, lat)
        cv.put((x, y), name, "sansb", 8, fill=(140, 158, 172), anchor="ma")
    by_no = {s["no"]: s for s in STORIES}
    for no, (lon, lat) in PINS.items():
        x, y = proj(lon, lat)
        col = REGION[by_no[no]["zone"]]["ink"]
        cv.d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=col,
                     outline=SNOW, width=1)
        if no in PIN_PUSH:
            dx, dy = PIN_PUSH[no]
            bx, by = x + dx, y + dy
            cv.d.line([x, y, bx, by], fill=col, width=1)
            cv.d.ellipse([bx - 8, by - 8, bx + 8, by + 8],
                         fill=col, outline=SNOW, width=2)
            cv.put((bx, by - 5), str(no), "sansb", 9, fill=SNOW, anchor="ma")
        else:
            cv.d.ellipse([x - 8, y - 8, x + 8, y + 8],
                         fill=col, outline=SNOW, width=2)
            cv.put((x, y - 5), str(no), "sansb", 9, fill=SNOW, anchor="ma")


# --- page sections -----------------------------------------------------------


def masthead(cv):
    cv.d.rectangle([0, 0, SIDE, 64], fill=NAVY)
    cv.d.rectangle([0, 64, SIDE, 67], fill=BRASS)
    cv.put((MARGIN, 7), "T H E   W O R L D   I N   O N E   D A Y",
           "sansb", 12, fill=BRASS)
    cv.put((MARGIN, 24), "Saturday 5 December 2026", "serif", 34, fill=SNOW)
    cv.put((SIDE - MARGIN, 10), "29 SOURCED STORIES  \u00b7  13 DRAWN SCENES",
           "sansb", 10, fill=SNOW, anchor="ra")
    cv.put((SIDE - MARGIN, 26), "16 IN BRIEF  \u00b7  ALL TIMES UTC",
           "sansb", 10, fill=SNOW, anchor="ra")
    cv.put((SIDE - MARGIN, 44), "SATURDAY  \u00b7  ONE DAY, ONE PAGE",
           "sans", 9, fill=(180, 195, 205), anchor="ra")


def ticker(cv):
    cv.d.rectangle([0, 67, SIDE, 83], fill=MIST)
    cv.put((MARGIN, 71), "TOP LINES", "sansb", 9,
           fill=REGION["africa"]["ink"])
    cv.put((MARGIN + 62, 71), "  \u00b7  ".join(TOPLINES), "sans", 10, fill=SOOT)


def lead(cv, s):
    """Story 1: full-width banner, text left, scene right."""
    zone = REGION[s["zone"]]
    y, h = 89, 158
    cv.d.rectangle([MARGIN, y, SIDE - MARGIN, y + h], fill=CARD,
                   outline=zone["ink"], width=2)
    cv.d.rectangle([MARGIN, y, SIDE - MARGIN, y + 4], fill=zone["ink"])
    tx, tw = MARGIN + 16, 520
    yy = y + 14
    cv.disc(tx + 11, yy + 10, 1, zone["ink"])
    cv.put((tx + 28, yy + 2), s["kicker"], "sansb", 11, fill=zone["ink"])
    cv.pill(tx + 28, yy + 18, s["flag"], "sansb", 10, zone["ink"])
    yy += 40
    yy = cv.para(tx, yy, s["head"], "serif", 25, tw, gap=2)
    yy = cv.para(tx, yy + 4, s["deck"], "sans", 12, tw, fill=(40, 40, 40),
                 gap=3)
    yy = cv.para(tx, yy + 4, "WHY IT MATTERS: " + s["signif"], "sans", 11,
                 tw, fill=ASH, gap=3)
    cv.put((tx, y + h - 16), s["credit"], "sans", 10, fill=ASH)
    cv.verdict_pill(tx + 190, y + h - 19, s["verdict"], "sansb", 9)
    ART.get(s["art"], art_generic)(cv, MARGIN + 556, y + 8,
                                   SIDE - MARGIN - 4 - (MARGIN + 556), h - 12)


def features(cv, stories):
    """Stories 2-3: two half-width cards, scene on top."""
    y, h = 253, 142
    cw = (SIDE - 2 * MARGIN - 10) // 2
    for i, s in enumerate(stories):
        zone = REGION[s["zone"]]
        x = MARGIN + i * (cw + 10)
        cv.d.rectangle([x, y, x + cw, y + h], fill=CARD,
                       outline=zone["ink"], width=1)
        cv.d.rectangle([x, y, x + cw, y + 3], fill=zone["ink"])
        ART.get(s["art"], art_generic)(cv, x + 4, y + 7, cw - 8, 50)
        cv.disc(x + 16, y + 19, s["no"], zone["ink"])
        bw = cv.measure(s["flag"], "sansb", 9) + 10
        cv.d.rounded_rectangle([x + cw - bw - 8, y + 11, x + cw - 8,
                                y + 11 + 16], radius=3, fill=zone["ink"])
        cv.put((x + cw - bw - 3, y + 13), s["flag"], "sansb", 9, fill=SNOW)
        yy = y + 62
        cv.put((x + 8, yy), s["kicker"], "sansb", 10, fill=zone["ink"])
        yy += 13
        yy = cv.para(x + 8, yy, s["head"], "sansb", 15, cw - 16, gap=2)
        yy = cv.para(x + 8, yy + 1, s["deck"], "sans", 10, cw - 16,
                     fill=(40, 40, 40), gap=2)
        yy = cv.para(x + 8, yy + 1, "WHY IT MATTERS: " + s["signif"],
                     "sans", 9, cw - 16, fill=ASH, gap=2)
        cv.put((x + 8, y + h - 13), s["credit"], "sans", 9, fill=ASH)
        cv.verdict_pill(x + cw - 70, y + h - 16, s["verdict"], "sansb", 8)


def figures_strip(cv):
    """IN NUMBERS: six tiles, numerals coloured by region."""
    y, h = 401, 48
    cv.d.rectangle([MARGIN, y, SIDE - MARGIN, y + h], fill=CARD)
    cv.put((MARGIN + 8, y + 6), "IN", "sansb", 10, fill=SOOT)
    cv.put((MARGIN + 8, y + 18), "NUMBERS", "sansb", 10, fill=SOOT)
    cv.put((MARGIN + 8, y + 32), "SATURDAY", "sansb", 8, fill=ASH)
    tile_w = (SIDE - 2 * MARGIN - 86) / 6
    for i, fig in enumerate(FIGURES):
        x = MARGIN + 86 + i * tile_w
        if i:
            cv.d.line([x - 5, y + 6, x - 5, y + h - 6], fill=MIST, width=1)
        cv.put((x, y + 4), fig["value"], "sansb", 21,
               fill=REGION[fig["zone"]]["ink"])
        cv.para(x, y + 28, fig["caption"], "sans", 9, tile_w - 8, fill=ASH,
                gap=1)


def region_columns(cv):
    """Stories 4-13 in three region columns; APAC's two cards run tall."""
    y = 455
    groups = [("americas", [4, 5, 6, 10]), ("africa", [7, 8, 9, 11]),
              ("apac", [12, 13])]
    by_no = {s["no"]: s for s in STORIES}
    sec_w = (SIDE - 2 * MARGIN - 20) // 3
    sec_h = 244
    for gi, (key, nos) in enumerate(groups):
        zone = REGION[key]
        gx = MARGIN + gi * (sec_w + 10)
        cv.d.rectangle([gx, y, gx + sec_w, y + sec_h], fill=CARD)
        cv.d.rectangle([gx, y, gx + sec_w, y + 20], fill=zone["ink"])
        cv.put((gx + 8, y + 5), zone["title"], "sansb", 10, fill=SNOW)
        cv.put((gx + sec_w - 8, y + 5), "%d STORIES" % len(nos),
               "sansb", 9, fill=SNOW, anchor="ra")
        tall = len(nos) == 2
        rows = 1 if tall else 2
        card_w = (sec_w - 8 - 6) // 2
        card_h = (sec_h - 20 - 8 - (rows - 1) * 6) // rows
        for ci, no in enumerate(nos):
            s = by_no[no]
            x = gx + 4 + (ci % 2) * (card_w + 6)
            cy = y + 24 + (ci // 2) * (card_h + 6)
            scene_h = 64 if tall else 26
            ART.get(s["art"], art_generic)(cv, x, cy, card_w, scene_h)
            cv.disc(x + 11, cy + 11, no, zone["ink"])
            yy = cy + scene_h + 3
            cv.put((x, yy), s["kicker"], "sansb", 8, fill=zone["ink"])
            yy += 10
            yy = cv.para(x, yy, s["head"], "sansb", 10, card_w, gap=1)
            yy = cv.para(x, yy + 1, s["deck"], "sans", 8, card_w,
                         fill=(40, 40, 40), gap=2)
            cv.put((x, cy + card_h - 11), s["credit"], "sans", 8, fill=ASH)


def map_and_briefs(cv):
    """Map header bar, world map with pins, sixteen briefs in two columns."""
    y = 707
    cv.d.rectangle([0, y, SIDE, y + 26], fill=NAVY)
    cv.put((MARGIN, y + 6), "THE DAY ON THE MAP", "sansb", 12, fill=SNOW)
    kx = MARGIN + 210
    for key, label in (("americas", "Americas"), ("apac", "Asia-Pacific"),
                       ("africa", "Africa & M.E.")):
        zone = REGION[key]
        cv.d.ellipse([kx, y + 9, kx + 8, y + 17], fill=zone["ink"])
        kx += 12
        cv.put((kx, y + 7), label, "sansb", 8, fill=SNOW)
        kx += cv.measure(label, "sansb", 8) + 14
    cv.put((SIDE - MARGIN, y + 6), "ALSO ON SATURDAY 5 DECEMBER",
           "sansb", 12, fill=SNOW, anchor="ra")
    y += 30
    draw_world(cv, (MARGIN, y, 400, 200))
    cv.put((MARGIN, y + 204), "Pins 1\u201313 match the numbered stories above.",
           "sans", 8, fill=ASH)
    ax = MARGIN + 420
    colw = (SIDE - MARGIN - ax - 10) // 2
    cv.put((ax, y - 2), "16 MORE STORIES  \u00b7  ALL SOURCED", "sansb", 9,
           fill=BRASS)
    for i, b in enumerate(BRIEFS):
        col, row = i % 2, i // 2
        x = ax + col * (colw + 10)
        yy = y + 14 + row * 24
        cv.put((x, yy), b["tag"], "sansb", 9, fill=REGION["apac"]["ink"])
        xx = x + cv.measure(b["tag"] + " ", "sansb", 9)
        head = cv.shorten(b["text"], "sans", 9, colw - (xx - x) - 56)
        cv.put((xx, yy), head, "sans", 9, fill=SOOT)
        cv.put((x + colw, yy), b["credit"], "sans", 8, fill=ASH, anchor="ra")


def footer(cv):
    fy = 968
    cv.d.rectangle([MARGIN, fy, SIDE - MARGIN, fy + 22], fill=(245, 225, 225))
    cv.put((MARGIN + 4, fy + 5), "EXCLUDED  \u00b7  NOT DEC 5", "sansb", 9,
           fill=REGION["africa"]["ink"])
    cv.para(MARGIN + 132, fy + 5, NOT_TODAY, "sans", 9,
            SIDE - 2 * MARGIN - 136, fill=SOOT, gap=2)
    cv.put((MARGIN, 994),
           "All 29 stories occurred or broke on Saturday 5 December 2026 "
           "(any time zone). Illustrations are drawn editorial artwork.",
           "sans", 9, fill=ASH)
    cv.put((SIDE - MARGIN, 1010),
           "CONFIRMED 2+ outlets  \u00b7  OFFICIAL agency/data  \u00b7  "
           "REPORTED aid/local tally  \u00b7  CLAIM unverified",
           "sans", 9, fill=ASH, anchor="ra")


def build():
    cv = Sheet()
    masthead(cv)
    ticker(cv)
    lead(cv, STORIES[0])
    features(cv, STORIES[1:3])
    figures_strip(cv)
    region_columns(cv)
    map_and_briefs(cv)
    footer(cv)
    cv.img.save(OUT, format="PNG", optimize=True)
    return OUT


if __name__ == "__main__":
    dest = build()
    print("wrote", dest, os.path.getsize(dest), "bytes")
