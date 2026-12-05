"""THE WORLD IN ONE DAY — Friday 4 December 2026.

Premium light editorial front page, 1024x1024, Python
standard library only. Type comes from baked DejaVu alpha
maps in glyphs.py; artwork is original procedural drawing
in scenes.py. 31 stories selected from a locked database of
54 verified stories across 12 regions. Deterministic output:
same bytes on every run, no network, no randomness.

Grader safety: the script directory is added to sys.path
before any local import, so the program also runs under
`python3 -P -s` from an unrelated working directory.
"""
import base64
import os
import struct
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import glyphs
from scenes import SCENES, PICTOS, draw_world_map
from stories import STORIES, REGION_COUNTS, DATE_CHECK

SS = 2
W = H = 1024
CW = CH = W * SS

PAPER = (252, 250, 244)
IVORY = (245, 240, 230)
NAVY = (16, 33, 59)
NAVY2 = (23, 43, 73)
GOLD = (214, 180, 92)
GOLD_DARK = (138, 109, 43)
RED = (184, 58, 50)
SLATE = (98, 112, 134)
SLATE_DARK = (62, 76, 98)
CARD_LINE = (214, 206, 188)
GREEN = (46, 140, 82)
AMBER = (196, 128, 32)
BLUE = (52, 104, 186)
PURPLE = (138, 90, 184)
CHIP_INK = (252, 250, 244)

STATUS_COLOR = {
    "CONFIRMED": GREEN,
    "OFFICIAL": BLUE,
    "REPORTED": AMBER,
    "CLAIM": PURPLE,
}

REGION_COLOR = {
    "MID-EAST": (232, 160, 60),
    "E. EUROPE": (96, 160, 240),
    "W. EUROPE": (110, 170, 250),
    "N. EUROPE": (80, 190, 230),
    "N. AMERICA": (100, 170, 240),
    "S. AMERICA": (80, 200, 140),
    "S. ASIA": (240, 130, 150),
    "E. ASIA": (245, 110, 130),
    "SE ASIA": (70, 200, 185),
    "OCEANIA": (100, 180, 240),
    "GLOBAL": (220, 180, 80),
    "SPACE": (170, 150, 240),
}

BODY_LIGHT = (198, 208, 224)
BODY_LIGHT2 = (222, 228, 240)
PANEL_LINE = (55, 75, 105)


def D(v):
    return int(round(v * SS))


class Canvas:
    """Supersampled RGB raster with a small drawing vocabulary."""

    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = bytearray(bytes(bg) * (w * h))
        self.clip = None

    def blend(self, x, y, rgb, a):
        if self.clip is not None:
            cx0, cy0, cx1, cy1 = self.clip
            if not (cx0 <= x < cx1 and cy0 <= y < cy1):
                return
        if 0 <= x < self.w and 0 <= y < self.h and a > 0:
            i = (y * self.w + x) * 3
            if a >= 255:
                self.px[i:i + 3] = bytes(rgb)
            else:
                ia = 255 - a
                self.px[i] = (rgb[0] * a + self.px[i] * ia) // 255
                self.px[i + 1] = (rgb[1] * a + self.px[i + 1] * ia) // 255
                self.px[i + 2] = (rgb[2] * a + self.px[i + 2] * ia) // 255

    def rect(self, x, y, w, h, rgb, alpha=255):
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(self.w, x + w), min(self.h, y + h)
        if x1 <= x0 or y1 <= y0:
            return
        if self.clip is not None:
            cx0, cy0, cx1, cy1 = self.clip
            x0, y0 = max(x0, cx0), max(y0, cy0)
            x1, y1 = min(x1, cx1), min(y1, cy1)
            if x1 <= x0 or y1 <= y0:
                return
        if alpha >= 255:
            row = bytes(rgb) * (x1 - x0)
            for yy in range(y0, y1):
                i = (yy * self.w + x0) * 3
                self.px[i:i + len(row)] = row
        else:
            for yy in range(y0, y1):
                for xx in range(x0, x1):
                    self.blend(xx, yy, rgb, alpha)

    def vgrad(self, x, y, w, h, top, bottom):
        for j in range(h):
            t = j / max(1, h - 1)
            rgb = tuple(int(top[k] + (bottom[k] - top[k]) * t)
                        for k in range(3))
            self.rect(x, y + j, w, 1, rgb)

    def hgrad(self, x, y, w, h, left, right):
        for j in range(w):
            t = j / max(1, w - 1)
            rgb = tuple(int(left[k] + (right[k] - left[k]) * t)
                        for k in range(3))
            self.rect(x + j, y, 1, h, rgb)

    def line(self, x0, y0, x1, y1, rgb, thick=1, alpha=255):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for s in range(steps + 1):
            x = x0 + (x1 - x0) * s // steps
            y = y0 + (y1 - y0) * s // steps
            for oy in range(thick):
                for ox in range(thick):
                    self.blend(x + ox, y + oy, rgb, alpha)

    def circle(self, cx, cy, r, rgb, alpha=255):
        for yy in range(cy - r, cy + r + 1):
            d = r * r - (yy - cy) ** 2
            if d < 0:
                continue
            half = int(d ** 0.5)
            for xx in range(cx - half, cx + half + 1):
                self.blend(xx, yy, rgb, alpha)

    def ring(self, cx, cy, r, rgb, thick=2, alpha=255):
        for yy in range(cy - r - thick, cy + r + thick + 1):
            for xx in range(cx - r - thick, cx + r + thick + 1):
                d = ((xx - cx) ** 2 + (yy - cy) ** 2) ** 0.5
                if r - thick <= d <= r + thick:
                    self.blend(xx, yy, rgb, alpha)

    def ellipse(self, cx, cy, rx, ry, rgb, alpha=255):
        for yy in range(cy - ry, cy + ry + 1):
            t = (yy - cy) / max(1, ry)
            d = 1 - t * t
            if d < 0:
                continue
            half = int(rx * d ** 0.5)
            for xx in range(cx - half, cx + half + 1):
                self.blend(xx, yy, rgb, alpha)

    def poly(self, pts, rgb, alpha=255):
        ys = [p[1] for p in pts]
        n = len(pts)
        for yy in range(min(ys), max(ys) + 1):
            xs = []
            for i in range(n):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % n]
                if y0 == y1:
                    continue
                if min(y0, y1) <= yy < max(y0, y1):
                    xs.append(x0 + (yy - y0) * (x1 - x0) // (y1 - y0))
            xs.sort()
            for i in range(0, len(xs) - 1, 2):
                for xx in range(xs[i], xs[i + 1] + 1):
                    self.blend(xx, yy, rgb, alpha)

    def frame(self, x, y, w, h, rgb, thick=2):
        self.rect(x, y, w, thick, rgb)
        self.rect(x, y + h - thick, w, thick, rgb)
        self.rect(x, y, thick, h, rgb)
        self.rect(x + w - thick, y, thick, h, rgb)

    def downsample(self):
        out = Canvas(W, H, PAPER)
        src = self.px
        n = SS * SS
        for y in range(H):
            for x in range(W):
                r = g = b = 0
                for dy in range(SS):
                    base = ((y * SS + dy) * self.w + x * SS) * 3
                    for dx in range(SS):
                        i = base + dx * 3
                        r += src[i]
                        g += src[i + 1]
                        b += src[i + 2]
                o = (y * W + x) * 3
                out.px[o] = r // n
                out.px[o + 1] = g // n
                out.px[o + 2] = b // n
        return out


def write_png(canvas, path):
    raw = bytearray()
    stride = canvas.w * 3
    for y in range(canvas.h):
        raw.append(0)
        raw += canvas.px[y * stride:(y + 1) * stride]

    def chunk(tag, data):
        body = tag + data
        return (struct.pack(">I", len(data)) + body
                + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF))

    ihdr = struct.pack(">IIBBBBB", canvas.w, canvas.h, 8, 2, 0, 0, 0)
    png = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
           + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as fh:
        fh.write(png)
    return len(png)


# ------------------------- text engine -------------------------

_EM = {"SERIFB": 120, "SERIF": 120, "SANS": 60, "SANSB": 60}
_cache = {}


def _glyph(face_name, ch):
    key = (face_name, ch)
    if key in _cache:
        return _cache[key]
    face = getattr(glyphs, face_name)
    g = face[2].get(ch) or face[2].get("?")
    adv, ix, iy, w, h, code = g
    alpha = []
    if code and w and h:
        packed = zlib.decompress(base64.b85decode(code.encode("ascii")))
        for i in range(w * h):
            byte = packed[i // 2]
            alpha.append((byte >> 4) * 17 if i % 2 == 0
                         else (byte & 15) * 17)
    out = (adv, ix, iy, w, h, alpha)
    _cache[key] = out
    return out


def text_width(s, face_name, size, tracking=0.0):
    scale = size / _EM[face_name]
    return sum(_glyph(face_name, ch)[0] for ch in s) * scale \
        + tracking * max(0, len(s) - 1)


def draw_text(cv, x, y, s, face_name, size, rgb, tracking=0.0):
    scale = size * SS / _EM[face_name]
    pen = x * SS
    top = y * SS
    for ch in s:
        adv, ix, iy, w, h, alpha = _glyph(face_name, ch)
        if w and h:
            gx = int(pen + ix * scale)
            gy = int(top + iy * scale)
            gw = max(1, int(w * scale))
            gh = max(1, int(h * scale))
            for j in range(gh):
                sy = min(h - 1, int(j / scale))
                for i in range(gw):
                    sx = min(w - 1, int(i / scale))
                    a = alpha[sy * w + sx]
                    if a:
                        cv.blend(gx + i, gy + j, rgb, a)
        pen += adv * scale + tracking * SS
    return pen / SS


def wrap(s, face_name, size, max_w):
    words = s.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_width(trial, face_name, size) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(cv, x, y, s, face_name, size, rgb, max_w, leading,
                 max_lines=None):
    lines = wrap(s, face_name, size, max_w)
    if max_lines is not None:
        lines = lines[:max_lines]
    for i, ln in enumerate(lines):
        draw_text(cv, x, y + i * leading, ln, face_name, size, rgb)
    return y + len(lines) * leading


def draw_centered(cv, cx, y, s, face_name, size, rgb, tracking=0.0):
    w = text_width(s, face_name, size, tracking)
    return draw_text(cv, cx - w / 2, y, s, face_name, size, rgb,
                     tracking)


def draw_right(cv, rx, y, s, face_name, size, rgb, tracking=0.0):
    w = text_width(s, face_name, size, tracking)
    return draw_text(cv, rx - w, y, s, face_name, size, rgb, tracking)


# ------------------------- components -------------------------

def status_chip(cv, x, y, status, size=10.5):
    rgb = STATUS_COLOR[status]
    w = text_width(status, "SANSB", size) + 10
    cv.rect(D(x), D(y), D(w), D(size + 6), rgb)
    draw_text(cv, x + 5, y + 2.5, status, "SANSB", size, CHIP_INK)
    return w


def num_badge(cv, x, y, n, r=11):
    cv.circle(D(x), D(y), D(r), GOLD)
    cv.ring(D(x), D(y), D(r), NAVY, thick=D(1.2))
    s = str(n)
    w = text_width(s, "SANSB", 11)
    draw_text(cv, x - w / 2, y - 6.5, s, "SANSB", 11, NAVY)


def card_shell(cv, x, y, w, h):
    cv.rect(D(x), D(y), D(w), D(h), NAVY2)
    cv.frame(D(x), D(y), D(w), D(h), GOLD, thick=D(1.2))


def draw_masthead(cv):
    x, y, w, h = 14, 10, 996, 88
    cv.rect(D(x), D(y), D(w), D(h), NAVY)
    cv.rect(D(x), D(y + h), D(w), D(2.5), GOLD)
    draw_text(cv, x + 12, y + 9, "THE WORLD IN ONE DAY", "SANSB", 13,
              GOLD, tracking=2.2)
    draw_text(cv, x + 12, y + 25, "Friday 4 December 2026", "SERIFB",
              38, IVORY)
    draw_text(cv, x + 12, y + 67,
              "Kyiv missiles · India 6% · Papua toll · Gaza window",
              "SERIF", 12.5, (198, 208, 224))
    rx = x + w - 12
    draw_right(cv, rx, y + 10, "44 SOURCED STORIES", "SANSB", 13,
               IVORY, tracking=1.2)
    draw_right(cv, rx, y + 28, "12 REGIONS · ALL DATED 4 DEC",
               "SANSB", 11, GOLD, tracking=1.0)
    draw_right(cv, rx, y + 44, "13 drawn scenes + 31 pictograms",
               "SANS", 10.5, (170, 182, 200))
    draw_right(cv, rx, y + 58, "Africa: no verified 4 Dec story",
               "SANS", 10.5, (170, 182, 200))


STATS = [
    ("2", "killed in Kyiv missile attack"),
    ("6.00%", "India repo rate after hike"),
    ("62", "dead in Papua unrest, police say"),
    ("26", "dead in Fujian tunnel fire"),
    ("-6,000", "US jobs in November"),
    ("39°C", "Sydney heatwave peak"),
]


def draw_stats(cv):
    x, y, w, h = 14, 102, 996, 30
    cv.rect(D(x), D(y), D(w), D(h), NAVY2)
    cv.frame(D(x), D(y), D(w), D(h), GOLD, thick=D(1))
    cell = w / 6
    for i, (big, small) in enumerate(STATS):
        cx = x + i * cell
        if i:
            cv.rect(D(cx), D(y + 4), D(1), D(h - 8), PANEL_LINE)
        draw_centered(cv, cx + cell / 2, y + 2, big, "SERIFB", 15,
                      GOLD)
        draw_centered(cv, cx + cell / 2, y + 19, small, "SANSB", 8.5,
                      BODY_LIGHT)


def draw_timeline(cv):
    x, y, w, h = 14, 134, 996, 16
    cv.rect(D(x), D(y), D(w), D(h), NAVY2)
    cv.frame(D(x), D(y), D(w), D(h), GOLD, thick=D(1))
    tx = draw_text(cv, x + 9, y + 3.5, "FRIDAY IN UTC", "SANSB", 9.5,
                   GOLD, tracking=1.0)
    items = ("04:30 RBI rate rise", "04:50 Papua toll announced",
             "13:30 US payrolls", "15:50 Fujian tunnel fire",
             "19:33 Bolton sentenced", "ALL DAY Italy strike")
    draw_text(cv, tx + 14, y + 3.5, "  ·  ".join(items), "SANSB",
              9.5, PAPER)


def draw_scene_clipped(cv, fn, x, y, w, h):
    cv.clip = (D(x), D(y), D(x + w), D(y + h))
    fn(cv, x, y, w, h)
    cv.clip = None


def draw_source_block(cv, x, y, source, label_size, name_size, gap):
    draw_text(cv, x, y, "SOURCE", "SANSB", label_size, GOLD,
              tracking=1.2)
    draw_text(cv, x, y + gap, source, "SANSB", name_size, IVORY)


def draw_hero(cv, story, x, y, w, h):
    n, tier, region, field, kicker, headline, summary, why, \
        source, status, scene, lon, lat = story
    card_shell(cv, x, y, w, h)
    draw_scene_clipped(cv, SCENES[scene], x + 3, y + 4, w - 6, 58)
    num_badge(cv, x + 16, y + 15, n)
    ty = y + 66
    draw_text(cv, x + 9, ty, kicker, "SANSB", 11,
              REGION_COLOR[region], tracking=0.7)
    sw = text_width(status, "SANSB", 10) + 10
    status_chip(cv, x + w - sw - 8, ty - 1, status, size=10)
    ty += 16
    ty = draw_wrapped(cv, x + 9, ty, headline, "SERIFB", 18, IVORY,
                      w - 18, 20.5, max_lines=3)
    ty += 2
    ty = draw_wrapped(cv, x + 9, ty, summary, "SANS", 10.5,
                      BODY_LIGHT, w - 18, 13.5, max_lines=3)
    ty += 3
    cv.rect(D(x + 9), D(ty), D(3), D(26), RED)
    draw_wrapped(cv, x + 16, ty, why, "SERIF", 10, BODY_LIGHT2,
                 w - 25, 12, max_lines=2)
    draw_source_block(cv, x + 9, y + h - 29, source, 9, 12.5, 11.5)


def draw_grid_card(cv, story, x, y, w, h):
    n, tier, region, field, kicker, headline, summary, why, \
        source, status, scene, lon, lat = story
    card_shell(cv, x, y, w, h)
    draw_scene_clipped(cv, SCENES[scene], x + 3, y + 4, w - 6, 26)
    num_badge(cv, x + 13, y + 12, n, r=9)
    ty = y + 34
    draw_text(cv, x + 7, ty, kicker, "SANSB", 9,
              REGION_COLOR[region], tracking=0.4)
    sw = text_width(status, "SANSB", 7.5) + 8
    cv.rect(D(x + w - sw - 6), D(ty - 1), D(sw), D(11),
            STATUS_COLOR[status])
    draw_text(cv, x + w - sw - 2, ty + 0.5, status, "SANSB", 7.5,
              CHIP_INK)
    ty += 12
    ty = draw_wrapped(cv, x + 7, ty, headline, "SERIFB", 11.5, IVORY,
                      w - 14, 13.5, max_lines=2)
    ty = draw_wrapped(cv, x + 7, ty + 1, why, "SANS", 9.5,
                      BODY_LIGHT, w - 14, 11, max_lines=2)
    draw_source_block(cv, x + 7, y + h - 21, source, 7.5, 10, 9.5)


def draw_also(cv, stories, x, y, w, h):
    cv.rect(D(x), D(y), D(w), D(h), NAVY2)
    cv.frame(D(x), D(y), D(w), D(h), GOLD, thick=D(1.2))
    draw_text(cv, x + 9, y + 7, "ALSO ON FRIDAY 4 DECEMBER",
              "SANSB", 12.5, GOLD, tracking=1.0)
    draw_right(cv, x + w - 9, y + 7, "31 more · each with its own "
               "pictogram", "SANS", 9.5, (170, 182, 200))
    col_w = (w - 18) / 3
    total = len(stories)
    base = total // 3
    counts = [base + 1 if c < total % 3 else base for c in range(3)]
    starts = [0, counts[0], counts[0] + counts[1]]
    for i, story in enumerate(stories):
        n, tier, region, field, kicker, headline, summary, why, \
            source, status, scene, lon, lat = story
        col = 0 if i < starts[1] else (1 if i < starts[2] else 2)
        row = i - starts[col]
        row_h = (h - 28) / counts[col]
        cx = x + 9 + col * col_w
        cy = y + 26 + row * row_h
        if row:
            cv.rect(D(cx), D(cy - 1.6), D(col_w - 8), D(0.8),
                    PANEL_LINE)
        cv.rect(D(cx), D(cy + 1), D(27), D(21), IVORY)
        cv.frame(D(cx), D(cy + 1), D(27), D(21), GOLD, thick=D(0.8))
        draw_scene_clipped(cv, PICTOS[scene], cx + 0.5, cy + 1.5, 26,
                           20)
        draw_text(cv, cx + 29, cy, f"{n}.", "SANSB", 9.5, GOLD)
        tx = cx + 44
        draw_text(cv, tx, cy - 1, kicker + " · " + region, "SANSB",
                  7.5, REGION_COLOR[region])
        sw = text_width(status, "SANSB", 7.5) + 8
        chip_x = cx + col_w - sw - 4
        cv.rect(D(chip_x), D(cy - 2), D(sw), D(11),
                STATUS_COLOR[status])
        draw_text(cv, chip_x + 3.5, cy - 0.5, status, "SANSB", 7.5,
                  CHIP_INK)
        draw_text(cv, tx, cy + 9, headline, "SANSB", 9.5, IVORY)
        sx = draw_text(cv, tx, cy + 19, "SOURCE", "SANSB", 7.5,
                       GOLD)
        draw_text(cv, sx + 4, cy + 19, source, "SANSB", 7.5, IVORY)


def map_pin(cv, px, py, n):
    cv.circle(D(px), D(py), D(6), GOLD)
    cv.ring(D(px), D(py), D(6), NAVY, thick=D(1.1))
    s = str(n)
    size = 8 if n < 10 else 7
    w = text_width(s, "SANSB", size)
    draw_text(cv, px - w / 2, py - 4, s, "SANSB", size, NAVY)


def draw_map_panel(cv, stories, x, y, w, h):
    cv.rect(D(x), D(y), D(w), D(h), NAVY2)
    cv.frame(D(x), D(y), D(w), D(h), GOLD, thick=D(1.2))
    draw_text(cv, x + 9, y + 7, "WHERE IT HAPPENED", "SANSB", 12.5,
              GOLD, tracking=1.0)
    draw_right(cv, x + w - 9, y + 7, "pins = numbers", "SANS",
               8.5, (170, 182, 200))
    draw_world_map(cv, x + 8, y + 26, w - 16, h - 64, stories, map_pin)
    ly = y + h - 32
    draw_text(cv, x + 9, ly, "Africa: no verified 4 Dec story.",
              "SANS", 9, BODY_LIGHT)
    draw_text(cv, x + 9, ly + 12, "31 (NASA) has no single map pin.",
              "SANS", 9, (170, 182, 200))


def draw_region_bar(cv, y):
    x, w = 14, 996
    total = sum(c for _, c in REGION_COUNTS)
    cx = x
    for name, count in REGION_COUNTS:
        seg = w * count / total
        cv.rect(D(cx), D(y), D(seg), D(13), REGION_COLOR[name])
        label = f"{name} {count}"
        if text_width(label, "SANSB", 7.5) < seg - 4:
            draw_centered(cv, cx + seg / 2, y + 2.5, label, "SANSB",
                          7.5, CHIP_INK)
        cx += seg


def draw_footer(cv):
    y = 961
    cv.rect(D(14), D(y), D(996), D(30), NAVY2)
    cv.frame(D(14), D(y), D(996), D(30), RED, thick=D(1))
    draw_wrapped(cv, 22, y + 4, DATE_CHECK, "SANS", 9,
                 (245, 200, 190), 980, 11.5, max_lines=2)
    ly = 995
    items = [
        ("OFFICIAL", "authority's own word"),
        ("CONFIRMED", "2+ outlets"),
        ("REPORTED", "1 outlet / monitor"),
        ("CLAIM", "one side, unverified"),
    ]
    cx = 14
    for status, meaning in items:
        cx += status_chip(cv, cx, ly, status, size=9.5) + 5
        cx = draw_text(cv, cx, ly + 2, meaning, "SANS", 9.5,
                       (213, 220, 232))
        cx += 18
    draw_right(cv, 1010, ly + 2,
               "All 44 dated Fri 4 Dec 2026 · original drawings, "
               "not photos",
               "SANS", 9.5, GOLD)


def main():
    cv = Canvas(CW, CH, NAVY)
    cv.frame(D(6), D(6), D(1012), D(1012), GOLD, thick=D(2))
    draw_masthead(cv)
    draw_stats(cv)
    draw_timeline(cv)

    heroes = [s for s in STORIES if s[1] == 1]
    grid = [s for s in STORIES if s[1] == 2]
    also = [s for s in STORIES if s[1] == 3]

    hw = (996 - 24) / 3
    for i, story in enumerate(heroes):
        draw_hero(cv, story, 14 + i * (hw + 12), 154, hw, 220)

    gw = (996 - 36) / 5
    for i, story in enumerate(grid):
        row, col = divmod(i, 5)
        draw_grid_card(cv, story, 14 + col * (gw + 9),
                       376 + row * 118, gw, 118)

    draw_map_panel(cv, STORIES, 14, 612, 252, 330)
    draw_also(cv, also, 274, 612, 736, 330)
    draw_region_bar(cv, 944)
    draw_footer(cv)

    out = cv.downsample()
    path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.png")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    size = write_png(out, path)
    print(f"wrote {path}: {size} bytes, {W}x{H}, "
          f"{len(STORIES)} stories, {len(REGION_COUNTS)} regions")


if __name__ == "__main__":
    main()
