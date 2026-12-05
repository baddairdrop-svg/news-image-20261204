"""Hand-built procedural artwork for 4 December 2026.

Thirteen full scenes (heroes + cards), eighteen pictograms
(ALSO lines) and a simplified world map. Each drawing is
composed for its own story from rectangles, ellipses,
polygons and gradients on the shared canvas. No photographs,
no stock art, no generated imagery. Light-editorial palette:
scenes carry their own sky and ground so they sit cleanly on
ivory cards.
"""
import math

SS = 2


def D(v):
    return int(round(v * SS))


def blend_toward(a, b, t):
    return tuple(int(a[k] + (b[k] - a[k]) * t) for k in range(3))


def wash(cv, x, y, w, h, top, bottom):
    cv.vgrad(D(x), D(y), D(w), D(h), top, bottom)


def halo(cv, cx, cy, r, rgb):
    for step in range(4, 0, -1):
        cv.circle(D(cx), D(cy), D(r * step / 4), rgb,
                  alpha=22 + 16 * (4 - step))


def cloud_puffs(cv, cx, cy, r, rgb=(110, 116, 132)):
    spots = ((-0.55, 0.15, 0.62, 85), (0.0, -0.15, 1.0, 105),
             (0.55, 0.2, 0.6, 75), (0.2, -0.6, 0.55, 65))
    for dx, dy, rr, a in spots:
        cv.circle(D(cx + dx * r), D(cy + dy * r), D(rr * r), rgb,
                  alpha=a)


def fire_core(cv, cx, cy, r):
    halo(cv, cx, cy, r * 1.6, (255, 150, 45))
    cv.ellipse(D(cx), D(cy), D(r * 0.5), D(r * 0.95), (238, 92, 32))
    cv.ellipse(D(cx), D(cy + r * 0.28), D(r * 0.3), D(r * 0.58),
               (255, 172, 62))
    cv.ellipse(D(cx), D(cy + r * 0.48), D(r * 0.15), D(r * 0.3),
               (255, 228, 155))


def person(cv, cx, cy, height, rgb):
    cv.circle(D(cx), D(cy - height * 0.4), D(height * 0.11), rgb)
    cv.poly([(D(cx - height * 0.13), D(cy - height * 0.28)),
             (D(cx + height * 0.13), D(cy - height * 0.28)),
             (D(cx + height * 0.09), D(cy + height * 0.12)),
             (D(cx - height * 0.09), D(cy + height * 0.12))], rgb)
    cv.line(D(cx - height * 0.05), D(cy + height * 0.12),
            D(cx - height * 0.1), D(cy + height * 0.48), rgb,
            thick=max(1, D(height * 0.07)))
    cv.line(D(cx + height * 0.05), D(cy + height * 0.12),
            D(cx + height * 0.1), D(cy + height * 0.48), rgb,
            thick=max(1, D(height * 0.07)))


def tower_block(cv, x, y, w, h, rgb, lit=(255, 208, 115)):
    cv.rect(D(x), D(y), D(w), D(h), rgb)
    cols = max(2, int(w // 7))
    rows = max(2, int(h // 8))
    for row in range(rows):
        for col in range(cols):
            if (row * 5 + col * 3) % 10 < 6:
                cv.rect(D(x + 3 + col * (w - 6) / cols),
                        D(y + 3 + row * (h - 6) / rows), D(3), D(4),
                        lit)


def portico(cv, x, y, w, h, rgb):
    cv.poly([(D(x), D(y + h * 0.3)), (D(x + w / 2), D(y)),
             (D(x + w), D(y + h * 0.3))], rgb)
    cv.rect(D(x), D(y + h * 0.3), D(w), D(h * 0.07), rgb)
    for i in range(6):
        cx = x + w * (0.08 + 0.84 * i / 5)
        cv.rect(D(cx - w * 0.025), D(y + h * 0.38), D(w * 0.05),
                D(h * 0.42), rgb)
    cv.rect(D(x), D(y + h * 0.8), D(w), D(h * 0.06), rgb)
    cv.rect(D(x - w * 0.04), D(y + h * 0.86), D(w * 1.08),
            D(h * 0.05), rgb)
    cv.rect(D(x - w * 0.08), D(y + h * 0.91), D(w * 1.16),
            D(h * 0.05), rgb)


def tent_row(cv, x, y, w, rgb, roof=(214, 180, 92)):
    n = max(3, int(w // 16))
    tw = w / n
    for i in range(n):
        tx = x + i * tw
        cv.poly([(D(tx + 1), D(y)), (D(tx + tw / 2), D(y - tw * 0.55)),
                 (D(tx + tw - 1), D(y))], roof)
        cv.poly([(D(tx + tw * 0.3), D(y)),
                 (D(tx + tw / 2), D(y - tw * 0.34)),
                 (D(tx + tw * 0.7), D(y))], rgb)


def ridge(cv, x, y, w, h, rgb, seed=3):
    pts = [(D(x), D(y + h))]
    steps = 7
    for i in range(steps + 1):
        px = x + w * i / steps
        py = y + h * (0.25 + 0.55 * abs(math.sin(seed + i * 1.7)))
        pts.append((D(px), D(py)))
    pts.append((D(x + w), D(y + h)))
    cv.poly(pts, rgb)


# ------------------------- hero scenes -------------------------

def scene_kyiv(cv, x, y, w, h):
    wash(cv, x, y, w, h, (24, 34, 66), (86, 72, 88))
    cv.circle(D(x + w * 0.82), D(y + h * 0.22), D(h * 0.1),
              (238, 232, 205))
    ridge(cv, x, y + h * 0.62, w, h * 0.38, (30, 38, 62), seed=5)
    tower_block(cv, x + w * 0.06, y + h * 0.34, w * 0.16, h * 0.58,
                (22, 30, 52))
    tower_block(cv, x + w * 0.26, y + h * 0.24, w * 0.18, h * 0.68,
                (18, 26, 48))
    tower_block(cv, x + w * 0.62, y + h * 0.3, w * 0.15, h * 0.62,
                (22, 30, 52))
    for sx, sy in ((0.15, 0.08), (0.42, 0.04), (0.7, 0.12)):
        cv.line(D(x + w * sx), D(y + h * sy),
                D(x + w * (sx + 0.16)), D(y + h * (sy + 0.3)),
                (255, 176, 90), thick=D(1.4))
        halo(cv, x + w * (sx + 0.16), y + h * (sy + 0.3), h * 0.14,
             (255, 140, 50))
    fire_core(cv, x + w * 0.5, y + h * 0.78, h * 0.2)
    cloud_puffs(cv, x + w * 0.5, y + h * 0.6, h * 0.2)
    tower_block(cv, x + w * 0.82, y + h * 0.4, w * 0.13, h * 0.52,
                (20, 28, 50))
    fire_core(cv, x + w * 0.33, y + h * 0.84, h * 0.12)
    cloud_puffs(cv, x + w * 0.33, y + h * 0.7, h * 0.12)
    for lx in (0.1, 0.22, 0.58, 0.72, 0.9):
        halo(cv, x + w * lx, y + h * 0.9, h * 0.05, (255, 208, 115))
    for stx, sty in ((0.08, 0.1), (0.3, 0.16), (0.55, 0.06),
                     (0.66, 0.2), (0.93, 0.08)):
        cv.circle(D(x + w * stx), D(y + h * sty), D(0.8),
                  (220, 228, 245))
    tower_block(cv, x + w * 0.46, y + h * 0.44, w * 0.1, h * 0.48,
                (26, 34, 58))
    cloud_puffs(cv, x + w * 0.78, y + h * 0.52, h * 0.1,
                rgb=(58, 60, 78))
    cv.poly([(D(x), D(y + h * 0.98)), (D(x + w * 0.2), D(y + h * 0.9)),
             (D(x + w * 0.34), D(y + h * 0.98))], (12, 17, 32))
    cv.rect(D(x), D(y + h * 0.92), D(w), D(h * 0.08), (16, 22, 40))


def scene_rbi(cv, x, y, w, h):
    wash(cv, x, y, w, h, (196, 222, 240), (240, 232, 205))
    cv.circle(D(x + w * 0.86), D(y + h * 0.2), D(h * 0.12),
              (246, 198, 84))
    portico(cv, x + w * 0.08, y + h * 0.28, w * 0.52, h * 0.62,
            (238, 234, 222))
    cv.rect(D(x + w * 0.3), D(y + h * 0.14), D(w * 0.08), D(h * 0.16),
            (238, 234, 222))
    cv.poly([(D(x + w * 0.3), D(y + h * 0.14)),
             (D(x + w * 0.34), D(y + h * 0.05)),
             (D(x + w * 0.38), D(y + h * 0.14))], (184, 58, 50))
    base = y + h * 0.9
    heights = (0.3, 0.42, 0.55, 0.72)
    for i, frac in enumerate(heights):
        bx = x + w * (0.66 + i * 0.075)
        cv.rect(D(bx), D(base - h * frac), D(w * 0.055), D(h * frac),
                (23, 43, 73))
    cv.line(D(x + w * 0.64), D(base - h * 0.34),
            D(x + w * 0.95), D(base - h * 0.8), (184, 58, 50),
            thick=D(2))
    cv.poly([(D(x + w * 0.95), D(base - h * 0.8)),
             (D(x + w * 0.9), D(base - h * 0.8)),
             (D(x + w * 0.95), D(base - h * 0.74))], (184, 58, 50))
    for gy in (0.25, 0.45, 0.65):
        cv.rect(D(x + w * 0.64), D(base - h * gy), D(w * 0.32),
                D(1), (190, 196, 205))
    cv.rect(D(x + w * 0.335), D(y + h * 0.02), D(1.5), D(h * 0.1),
            (90, 90, 90))
    cv.rect(D(x + w * 0.34), D(y + h * 0.02), D(w * 0.07),
            D(h * 0.03), (246, 153, 56))
    cv.rect(D(x + w * 0.34), D(y + h * 0.05), D(w * 0.07),
            D(h * 0.03), (245, 245, 240))
    cv.rect(D(x + w * 0.34), D(y + h * 0.08), D(w * 0.07),
            D(h * 0.03), (46, 140, 80))
    for px in (0.16, 0.22, 0.48):
        person(cv, x + w * px, base, h * 0.2, (40, 44, 56))
    cloud_puffs(cv, x + w * 0.2, y + h * 0.12, h * 0.09,
                rgb=(248, 248, 244))
    cloud_puffs(cv, x + w * 0.62, y + h * 0.08, h * 0.07,
                rgb=(248, 248, 244))
    for bx, by in ((0.44, 0.1), (0.5, 0.14), (0.56, 0.09)):
        cv.line(D(x + w * bx), D(y + h * by), D(x + w * (bx + 0.02)),
                D(y + h * (by - 0.02)), (70, 80, 96), thick=D(0.9))
        cv.line(D(x + w * (bx + 0.02)), D(y + h * (by - 0.02)),
                D(x + w * (bx + 0.04)), D(y + h * by), (70, 80, 96),
                thick=D(0.9))
    for tx in (0.04, 0.58):
        cv.rect(D(x + w * tx), D(base - h * 0.14), D(w * 0.012),
                D(h * 0.14), (96, 74, 52))
        cv.circle(D(x + w * tx + w * 0.006), D(base - h * 0.18),
                  D(h * 0.07), (74, 140, 88))
    cv.rect(D(x + w * 0.1), D(base - h * 0.03), D(w * 0.44),
            D(h * 0.03), (206, 198, 182))
    cv.rect(D(x), D(base), D(w), D(h * 0.1), (150, 128, 84))


def scene_papua(cv, x, y, w, h):
    wash(cv, x, y, w, h, (168, 208, 224), (232, 226, 190))
    ridge(cv, x, y + h * 0.18, w, h * 0.5, (74, 116, 92), seed=2)
    ridge(cv, x, y + h * 0.42, w, h * 0.4, (52, 92, 70), seed=7)
    cv.rect(D(x), D(y + h * 0.78), D(w), D(h * 0.22), (96, 84, 62))
    tent_row(cv, x + w * 0.08, y + h * 0.88, w * 0.52, (60, 52, 44))
    tent_row(cv, x + w * 0.62, y + h * 0.82, w * 0.3, (60, 52, 44),
             roof=(184, 58, 50))
    for i, fx in enumerate((0.7, 0.78, 0.86)):
        person(cv, x + w * fx, y + h * 0.88, h * 0.3, (32, 36, 44))
    cv.rect(D(x + w * 0.12), D(y + h * 0.5), D(w * 0.03), D(h * 0.3),
            (52, 44, 36))
    cv.poly([(D(x + w * 0.15), D(y + h * 0.5)),
             (D(x + w * 0.3), D(y + h * 0.55)),
             (D(x + w * 0.15), D(y + h * 0.62))], (184, 58, 50))
    for tx in (0.38, 0.52, 0.94):
        cv.rect(D(x + w * tx), D(y + h * 0.62), D(w * 0.015),
                D(h * 0.18), (70, 56, 40))
        cv.circle(D(x + w * tx + w * 0.008), D(y + h * 0.58),
                  D(h * 0.09), (44, 96, 62))
    cv.poly([(D(x), D(y + h * 0.86)), (D(x + w * 0.4), D(y + h * 0.82)),
             (D(x + w * 0.4), D(y + h * 0.88)), (D(x), D(y + h * 0.92))],
            (110, 160, 190))
    tent_row(cv, x + w * 0.34, y + h * 0.9, w * 0.24, (60, 52, 44),
             roof=(110, 130, 160))
    for fx in (0.6, 0.66):
        person(cv, x + w * fx, y + h * 0.9, h * 0.24, (32, 36, 44))
    cv.circle(D(x + w * 0.88), D(y + h * 0.12), D(h * 0.09),
              (250, 214, 110))
    cloud_puffs(cv, x + w * 0.3, y + h * 0.3, h * 0.09,
                rgb=(120, 118, 112))
    for bx, by in ((0.6, 0.1), (0.66, 0.14)):
        cv.line(D(x + w * bx), D(y + h * by), D(x + w * (bx + 0.02)),
                D(y + h * (by - 0.02)), (60, 70, 80), thick=D(0.9))
        cv.line(D(x + w * (bx + 0.02)), D(y + h * (by - 0.02)),
                D(x + w * (bx + 0.04)), D(y + h * by), (60, 70, 80),
                thick=D(0.9))
    cv.poly([(D(x + w * 0.44), D(y + h * 0.98)),
             (D(x + w * 0.56), D(y + h * 0.84)),
             (D(x + w * 0.6), D(y + h * 0.84)),
             (D(x + w * 0.52), D(y + h * 0.98))], (122, 106, 78))


# ------------------------- card scenes -------------------------

def scene_tunnel(cv, x, y, w, h):
    wash(cv, x, y, w, h, (52, 58, 78), (96, 88, 84))
    ridge(cv, x, y + h * 0.05, w, h * 0.55, (58, 70, 66), seed=4)
    ax, ay, aw, ah = x + w * 0.3, y + h * 0.28, w * 0.4, h * 0.66
    cv.ellipse(D(ax + aw / 2), D(ay + ah * 0.4), D(aw / 2), D(ah * 0.42),
               (28, 30, 38))
    cv.rect(D(ax), D(ay + ah * 0.4), D(aw), D(ah * 0.6), (28, 30, 38))
    cv.rect(D(x + w * 0.42), D(y + h * 0.68), D(w * 0.16), D(h * 0.14),
            (150, 60, 40))
    fire_core(cv, x + w * 0.5, y + h * 0.62, h * 0.2)
    cloud_puffs(cv, x + w * 0.5, y + h * 0.38, h * 0.22,
                rgb=(70, 72, 84))
    cv.rect(D(x + w * 0.2), D(y + h * 0.72), D(w * 0.1), D(h * 0.1),
            (60, 64, 78))
    halo(cv, x + w * 0.24, y + h * 0.76, h * 0.05, (255, 220, 130))
    halo(cv, x + w * 0.76, y + h * 0.76, h * 0.05, (255, 120, 80))
    for rx in (0.12, 0.84):
        cv.line(D(x + w * rx), D(y + h * 0.2), D(x + w * (rx + 0.06)),
                D(y + h * 0.34), (80, 94, 88), thick=D(1))
    cv.rect(D(x), D(y + h * 0.9), D(w), D(h * 0.1), (40, 42, 50))
    cv.line(D(x + w * 0.1), D(y + h * 0.95), D(x + w * 0.9),
            D(y + h * 0.95), (240, 220, 130), thick=D(1.2))


def scene_gaza(cv, x, y, w, h):
    wash(cv, x, y, w, h, (172, 212, 232), (246, 232, 198))
    cv.rect(D(x), D(y + h * 0.55), D(w * 0.55), D(h * 0.45),
            (72, 150, 180))
    cv.poly([(D(x + w * 0.1), D(y + h * 0.62)),
             (D(x + w * 0.34), D(y + h * 0.62)),
             (D(x + w * 0.29), D(y + h * 0.72)),
             (D(x + w * 0.14), D(y + h * 0.72))], (38, 52, 76))
    cv.rect(D(x + w * 0.18), D(y + h * 0.5), D(w * 0.08), D(h * 0.12),
            (240, 240, 236))
    cv.rect(D(x + w * 0.55), D(y + h * 0.62), D(w * 0.45), D(h * 0.38),
            (214, 190, 150))
    tent_row(cv, x + w * 0.58, y + h * 0.88, w * 0.38, (70, 62, 52),
             roof=(90, 140, 200))
    cv.circle(D(x + w * 0.84), D(y + h * 0.22), D(h * 0.1),
              (246, 198, 84))
    cv.rect(D(x + w * 0.6), D(y + h * 0.3), D(w * 0.025), D(h * 0.34),
            (60, 60, 66))
    cv.poly([(D(x + w * 0.625), D(y + h * 0.3)),
             (D(x + w * 0.74), D(y + h * 0.35)),
             (D(x + w * 0.625), D(y + h * 0.42))], (70, 150, 90))
    for wave in range(2):
        wy = y + h * (0.8 + wave * 0.08)
        for seg in range(3):
            sx = x + w * (0.04 + seg * 0.16)
            cv.line(D(sx), D(wy), D(sx + w * 0.08), D(wy),
                    (190, 224, 238), thick=D(1))
    cv.poly([(D(x + w * 0.38), D(y + h * 0.66)),
             (D(x + w * 0.5), D(y + h * 0.66)),
             (D(x + w * 0.47), D(y + h * 0.73)),
             (D(x + w * 0.4), D(y + h * 0.73))], (52, 66, 88))
    cloud_puffs(cv, x + w * 0.24, y + h * 0.14, h * 0.08,
                rgb=(250, 248, 240))
    for bx, by in ((0.5, 0.12), (0.56, 0.16)):
        cv.line(D(x + w * bx), D(y + h * by), D(x + w * (bx + 0.02)),
                D(y + h * (by - 0.02)), (80, 96, 110), thick=D(0.9))
        cv.line(D(x + w * (bx + 0.02)), D(y + h * (by - 0.02)),
                D(x + w * (bx + 0.04)), D(y + h * by), (80, 96, 110),
                thick=D(0.9))


def scene_eu(cv, x, y, w, h):
    wash(cv, x, y, w, h, (30, 52, 104), (52, 84, 150))
    cx, cy, r = x + w * 0.38, y + h * 0.5, h * 0.34
    for i in range(12):
        ang = 2 * math.pi * i / 12
        sx, sy = cx + r * math.cos(ang), cy + r * math.sin(ang)
        cv.circle(D(sx), D(sy), D(h * 0.045), (246, 198, 84))
    cv.poly([(D(x + w * 0.62), D(y + h * 0.22)),
             (D(x + w * 0.82), D(y + h * 0.3)),
             (D(x + w * 0.82), D(y + h * 0.62)),
             (D(x + w * 0.72), D(y + h * 0.82)),
             (D(x + w * 0.62), D(y + h * 0.62))], (214, 180, 92))
    cv.poly([(D(x + w * 0.66), D(y + h * 0.3)),
             (D(x + w * 0.78), D(y + h * 0.36)),
             (D(x + w * 0.78), D(y + h * 0.6)),
             (D(x + w * 0.72), D(y + h * 0.72)),
             (D(x + w * 0.66), D(y + h * 0.6))], (23, 43, 73))
    for i, fx in enumerate((0.08, 0.2, 0.32)):
        person(cv, x + w * (0.62 + fx * 0.4), y + h * 0.92, h * 0.22,
               (232, 236, 242))
    for bx, bh in ((0.02, 0.3), (0.1, 0.42), (0.88, 0.36)):
        cv.rect(D(x + w * bx), D(y + h * (1 - bh)), D(w * 0.06),
                D(h * bh), (24, 40, 78))
    for stx, sty in ((0.06, 0.08), (0.2, 0.05), (0.9, 0.1),
                     (0.95, 0.2)):
        cv.circle(D(x + w * stx), D(y + h * sty), D(0.8),
                  (210, 224, 248))
    cv.rect(D(x), D(y + h * 0.94), D(w), D(h * 0.06), (20, 34, 66))


def scene_fleet(cv, x, y, w, h):
    wash(cv, x, y, w, h, (150, 190, 218), (226, 234, 238))
    cv.rect(D(x), D(y + h * 0.62), D(w), D(h * 0.38), (56, 120, 160))
    cv.poly([(D(x + w * 0.12), D(y + h * 0.58)),
             (D(x + w * 0.78), D(y + h * 0.58)),
             (D(x + w * 0.7), D(y + h * 0.72)),
             (D(x + w * 0.2), D(y + h * 0.72))], (44, 52, 68))
    for i in range(4):
        cv.rect(D(x + w * (0.24 + i * 0.11)), D(y + h * 0.46),
                D(w * 0.09), D(h * 0.12),
                [(184, 58, 50), (70, 150, 90), (214, 180, 92),
                 (70, 120, 190)][i])
    cv.rect(D(x + w * 0.68), D(y + h * 0.38), D(w * 0.05), D(h * 0.2),
            (240, 240, 236))
    cv.poly([(D(x + w * 0.8), D(y + h * 0.7)),
             (D(x + w * 0.92), D(y + h * 0.7)),
             (D(x + w * 0.89), D(y + h * 0.78)),
             (D(x + w * 0.83), D(y + h * 0.78))], (240, 240, 236))
    cv.circle(D(x + w * 0.86), D(y + h * 0.6), D(h * 0.05),
              (184, 58, 50))
    for wave in range(3):
        wy = y + h * (0.78 + wave * 0.07)
        for seg in range(6):
            sx = x + w * (0.05 + seg * 0.16)
            cv.line(D(sx), D(wy), D(sx + w * 0.08), D(wy),
                    (190, 220, 236), thick=D(1))
    cloud_puffs(cv, x + w * 0.18, y + h * 0.12, h * 0.08,
                rgb=(250, 250, 246))
    cv.line(D(x + w * 0.08), D(y + h * 0.62), D(x + w * 0.08),
            D(y + h * 0.3), (70, 78, 92), thick=D(1.4))
    cv.line(D(x + w * 0.08), D(y + h * 0.3), D(x + w * 0.24),
            D(y + h * 0.3), (70, 78, 92), thick=D(1.4))
    cv.line(D(x + w * 0.24), D(y + h * 0.3), D(x + w * 0.24),
            D(y + h * 0.44), (70, 78, 92), thick=D(0.9))
    for bx, by in ((0.55, 0.1), (0.62, 0.14)):
        cv.line(D(x + w * bx), D(y + h * by), D(x + w * (bx + 0.02)),
                D(y + h * (by - 0.02)), (80, 96, 110), thick=D(0.9))
        cv.line(D(x + w * (bx + 0.02)), D(y + h * (by - 0.02)),
                D(x + w * (bx + 0.04)), D(y + h * by), (80, 96, 110),
                thick=D(0.9))


def scene_strike(cv, x, y, w, h):
    wash(cv, x, y, w, h, (206, 224, 238), (244, 238, 220))
    cv.rect(D(x + w * 0.08), D(y + h * 0.42), D(w * 0.5), D(h * 0.3),
            (150, 62, 52))
    cv.rect(D(x + w * 0.58), D(y + h * 0.5), D(w * 0.14), D(h * 0.22),
            (150, 62, 52))
    for i in range(5):
        cv.rect(D(x + w * (0.12 + i * 0.09)), D(y + h * 0.48),
                D(w * 0.06), D(h * 0.1), (226, 238, 246))
    cv.circle(D(x + w * 0.2), D(y + h * 0.76), D(h * 0.06), (40, 42, 50))
    cv.circle(D(x + w * 0.5), D(y + h * 0.76), D(h * 0.06), (40, 42, 50))
    cv.line(D(x), D(y + h * 0.82), D(x + w), D(y + h * 0.82),
            (90, 84, 74), thick=D(1.4))
    for i, fx in enumerate((0.8, 0.87, 0.94)):
        person(cv, x + w * fx, y + h * 0.8, h * 0.34, (32, 40, 56))
        cv.rect(D(x + w * fx - w * 0.035), D(y + h * 0.38),
                D(w * 0.07), D(h * 0.16), (246, 244, 238))
        cv.line(D(x + w * fx), D(y + h * 0.54), D(x + w * fx),
                D(y + h * 0.66), (120, 100, 70), thick=D(1))
    cv.poly([(D(x + w * 0.04), D(y + h * 0.3)),
             (D(x + w * 0.4), D(y + h * 0.18)),
             (D(x + w * 0.76), D(y + h * 0.3))], (96, 104, 116))
    cv.circle(D(x + w * 0.4), D(y + h * 0.36), D(h * 0.06),
              (246, 244, 238))
    cv.line(D(x + w * 0.4), D(y + h * 0.36), D(x + w * 0.4),
            D(y + h * 0.32), (60, 64, 74), thick=D(1))
    cv.line(D(x + w * 0.4), D(y + h * 0.36), D(x + w * 0.43),
            D(y + h * 0.37), (60, 64, 74), thick=D(1))
    person(cv, x + w * 0.72, y + h * 0.8, h * 0.3, (90, 60, 60))


def scene_jobs(cv, x, y, w, h):
    wash(cv, x, y, w, h, (238, 242, 246), (252, 250, 244))
    base = y + h * 0.88
    heights = (0.62, 0.7, 0.58, 0.34)
    for i, frac in enumerate(heights):
        bx = x + w * (0.12 + i * 0.19)
        col = (184, 58, 50) if i == 3 else (23, 43, 73)
        cv.rect(D(bx), D(base - h * frac), D(w * 0.13), D(h * frac), col)
    cv.line(D(x + w * 0.08), D(base), D(x + w * 0.95), D(base),
            (98, 112, 134), thick=D(1.4))
    cv.line(D(x + w * 0.14), D(base - h * 0.68),
            D(x + w * 0.82), D(base - h * 0.4), (184, 58, 50),
            thick=D(2))
    cv.poly([(D(x + w * 0.82), D(base - h * 0.4)),
             (D(x + w * 0.76), D(base - h * 0.42)),
             (D(x + w * 0.8), D(base - h * 0.33))], (184, 58, 50))
    for i in range(4):
        gy = y + h * (0.2 + i * 0.17)
        cv.line(D(x + w * 0.08), D(gy), D(x + w * 0.95), D(gy),
                (210, 218, 228), thick=D(0.8))
    for bx, bh in ((0.02, 0.2), (0.94, 0.26)):
        cv.rect(D(x + w * bx), D(base - h * bh), D(w * 0.04),
                D(h * bh), (206, 216, 230))
    person(cv, x + w * 0.88, base, h * 0.3, (90, 96, 110))
    cv.circle(D(x + w * 0.3), D(base - h * 0.72), D(h * 0.035),
              (184, 58, 50))


def scene_bolton(cv, x, y, w, h):
    wash(cv, x, y, w, h, (214, 226, 240), (244, 238, 222))
    portico(cv, x + w * 0.14, y + h * 0.16, w * 0.72, h * 0.68,
            (226, 222, 210))
    cx = x + w * 0.5
    cv.line(D(cx), D(y + h * 0.42), D(cx), D(y + h * 0.68),
            (150, 116, 60), thick=D(1.6))
    cv.line(D(cx - w * 0.16), D(y + h * 0.46), D(cx + w * 0.16),
            D(y + h * 0.46), (150, 116, 60), thick=D(1.6))
    for side in (-1, 1):
        px = cx + side * w * 0.16
        cv.line(D(px), D(y + h * 0.46), D(px - w * 0.05),
                D(y + h * 0.58), (150, 116, 60), thick=D(1))
        cv.line(D(px), D(y + h * 0.46), D(px + w * 0.05),
                D(y + h * 0.58), (150, 116, 60), thick=D(1))
        cv.ellipse(D(px), D(y + h * 0.6), D(w * 0.06), D(h * 0.03),
                   (214, 180, 92))
    cv.rect(D(x + w * 0.48), D(y + h * 0.04), D(1.4), D(h * 0.1),
            (90, 90, 90))
    cv.rect(D(x + w * 0.485), D(y + h * 0.04), D(w * 0.09),
            D(h * 0.025), (184, 58, 50))
    cv.rect(D(x + w * 0.485), D(y + h * 0.065), D(w * 0.09),
            D(h * 0.025), (246, 246, 242))
    cv.rect(D(x + w * 0.485), D(y + h * 0.09), D(w * 0.09),
            D(h * 0.025), (52, 104, 186))
    cv.rect(D(x + w * 0.2), D(y + h * 0.84), D(w * 0.6), D(h * 0.04),
            (196, 188, 168))
    cv.rect(D(x), D(y + h * 0.88), D(w), D(h * 0.12), (150, 138, 116))


def scene_duterte(cv, x, y, w, h):
    wash(cv, x, y, w, h, (52, 44, 58), (110, 84, 84))
    cv.rect(D(x + w * 0.08), D(y + h * 0.58), D(w * 0.84), D(h * 0.1),
            (92, 64, 48))
    cv.rect(D(x + w * 0.08), D(y + h * 0.68), D(w * 0.84), D(h * 0.24),
            (74, 52, 40))
    person(cv, x + w * 0.5, y + h * 0.52, h * 0.52, (238, 230, 220))
    for fx in (0.22, 0.78):
        person(cv, x + w * fx, y + h * 0.56, h * 0.42, (196, 188, 180))
    cv.line(D(x + w * 0.5), D(y + h * 0.44), D(x + w * 0.58),
            D(y + h * 0.6), (30, 30, 36), thick=D(1.2))
    cv.circle(D(x + w * 0.58), D(y + h * 0.6), D(h * 0.04), (30, 30, 36))
    cv.circle(D(x + w * 0.5), D(y + h * 0.16), D(h * 0.09),
              (246, 228, 170))
    cv.rect(D(x + w * 0.36), D(y + h * 0.62), D(w * 0.28), D(h * 0.05),
            (246, 244, 238))
    cv.rect(D(x + w * 0.14), D(y + h * 0.63), D(w * 0.1), D(h * 0.04),
            (246, 244, 238))
    cv.rect(D(x + w * 0.78), D(y + h * 0.63), D(w * 0.08), D(h * 0.04),
            (246, 244, 238))
    for fx in (0.12, 0.3, 0.7, 0.88):
        cv.circle(D(x + w * fx), D(y + h * 0.94), D(h * 0.055),
                  (36, 30, 38))
        cv.rect(D(x + w * fx - w * 0.03), D(y + h * 0.97),
                D(w * 0.06), D(h * 0.05), (36, 30, 38))


def scene_yoon(cv, x, y, w, h):
    wash(cv, x, y, w, h, (196, 216, 236), (240, 236, 220))
    portico(cv, x + w * 0.06, y + h * 0.3, w * 0.5, h * 0.56,
            (232, 230, 222))
    dx, dy = x + w * 0.78, y + h * 0.3
    cv.rect(D(dx - w * 0.07), D(dy), D(w * 0.14), D(h * 0.08),
            (44, 52, 68))
    for ox, oy in ((-0.09, -0.05), (0.09, -0.05), (-0.09, 0.08),
                   (0.09, 0.08)):
        cv.circle(D(dx + w * ox), D(dy + h * oy), D(h * 0.045),
                  (44, 52, 68))
        cv.line(D(dx), D(dy + h * 0.04), D(dx + w * ox),
                D(dy + h * oy), (44, 52, 68), thick=D(1))
    cv.line(D(dx), D(dy + h * 0.1), D(dx - w * 0.12), D(dy + h * 0.34),
            (184, 58, 50), thick=D(1.2))
    cv.circle(D(dx - w * 0.12), D(dy + h * 0.36), D(h * 0.05),
              (184, 58, 50))
    ridge(cv, x + w * 0.55, y + h * 0.62, w * 0.45, h * 0.3,
          (96, 128, 96), seed=6)
    cloud_puffs(cv, x + w * 0.66, y + h * 0.12, h * 0.08,
                rgb=(250, 250, 246))
    dx2, dy2 = x + w * 0.62, y + h * 0.2
    cv.rect(D(dx2 - w * 0.04), D(dy2), D(w * 0.08), D(h * 0.05),
            (90, 100, 116))
    for ox, oy in ((-0.05, -0.03), (0.05, -0.03), (-0.05, 0.05),
                   (0.05, 0.05)):
        cv.circle(D(dx2 + w * ox), D(dy2 + h * oy), D(h * 0.028),
                  (90, 100, 116))
    for tx in (0.6, 0.92):
        cv.rect(D(x + w * tx), D(y + h * 0.8), D(w * 0.012),
                D(h * 0.1), (96, 74, 52))
        cv.circle(D(x + w * tx + w * 0.006), D(y + h * 0.77),
                  D(h * 0.06), (74, 140, 88))
    cv.rect(D(x), D(y + h * 0.9), D(w), D(h * 0.1), (140, 132, 114))


def scene_sydney(cv, x, y, w, h):
    wash(cv, x, y, w, h, (120, 188, 232), (252, 214, 150))
    halo(cv, x + w * 0.2, y + h * 0.24, h * 0.24, (255, 190, 70))
    cv.circle(D(x + w * 0.2), D(y + h * 0.24), D(h * 0.13),
              (252, 196, 84))
    tower_block(cv, x + w * 0.34, y + h * 0.36, w * 0.13, h * 0.54,
                (52, 72, 104), lit=(220, 236, 248))
    tower_block(cv, x + w * 0.5, y + h * 0.26, w * 0.15, h * 0.64,
                (44, 62, 96), lit=(220, 236, 248))
    tower_block(cv, x + w * 0.68, y + h * 0.42, w * 0.12, h * 0.48,
                (52, 72, 104), lit=(220, 236, 248))
    cv.poly([(D(x + w * 0.04), D(y + h * 0.9)),
             (D(x + w * 0.14), D(y + h * 0.66)),
             (D(x + w * 0.24), D(y + h * 0.9))], (238, 236, 230))
    tx = x + w * 0.9
    cv.rect(D(tx - w * 0.02), D(y + h * 0.18), D(w * 0.04), D(h * 0.56),
            (246, 246, 242))
    cv.circle(D(tx), D(y + h * 0.8), D(h * 0.09), (184, 58, 50))
    cv.rect(D(tx - w * 0.012), D(y + h * 0.3), D(w * 0.024),
            D(h * 0.46), (184, 58, 50))
    cloud_puffs(cv, x + w * 0.55, y + h * 0.12, h * 0.07,
                rgb=(252, 250, 246))
    for seg in range(5):
        sx = x + w * (0.06 + seg * 0.18)
        cv.line(D(sx), D(y + h * 0.95), D(sx + w * 0.09),
                D(y + h * 0.95), (170, 210, 232), thick=D(1))
    cv.poly([(D(x + w * 0.8), D(y + h * 0.92)),
             (D(x + w * 0.94), D(y + h * 0.92)),
             (D(x + w * 0.91), D(y + h * 0.97)),
             (D(x + w * 0.83), D(y + h * 0.97))], (246, 246, 242))
    for hx in (0.44, 0.58, 0.72):
        cv.line(D(x + w * hx), D(y + h * 0.88), D(x + w * hx),
                D(y + h * 0.8), (255, 220, 160), thick=D(0.8))
    cv.rect(D(x), D(y + h * 0.9), D(w), D(h * 0.1), (64, 116, 150))


# ------------------------- pictograms -------------------------

def picto_frame(cv, x, y, w, h, bg):
    cv.rect(D(x), D(y), D(w), D(h), bg)


def picto_plant(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (52, 60, 84))
    cv.rect(D(x + w * 0.15), D(y + h * 0.35), D(w * 0.5), D(h * 0.55),
            (90, 98, 118))
    cv.rect(D(x + w * 0.55), D(y + h * 0.15), D(w * 0.12), D(h * 0.75),
            (70, 78, 100))
    fire_core(cv, x + w * 0.4, y + h * 0.45, h * 0.22)


def picto_g20(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (232, 238, 246))
    cv.circle(D(x + w * 0.5), D(y + h * 0.5), D(h * 0.36), (70, 130, 190))
    cv.ellipse(D(x + w * 0.5), D(y + h * 0.5), D(h * 0.16), D(h * 0.36),
               (232, 238, 246))
    cv.line(D(x + w * 0.5 - h * 0.36), D(y + h * 0.5),
            D(x + w * 0.5 + h * 0.36), D(y + h * 0.5), (232, 238, 246),
            thick=D(1))


def picto_grid(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (214, 232, 214))
    cv.line(D(x + w * 0.5), D(y + h * 0.15), D(x + w * 0.3),
            D(y + h * 0.9), (52, 84, 60), thick=D(1.4))
    cv.line(D(x + w * 0.5), D(y + h * 0.15), D(x + w * 0.7),
            D(y + h * 0.9), (52, 84, 60), thick=D(1.4))
    cv.line(D(x + w * 0.2), D(y + h * 0.4), D(x + w * 0.8),
            D(y + h * 0.4), (52, 84, 60), thick=D(1.4))
    cv.poly([(D(x + w * 0.62), D(y + h * 0.2)),
             (D(x + w * 0.48), D(y + h * 0.52)),
             (D(x + w * 0.6), D(y + h * 0.52)),
             (D(x + w * 0.44), D(y + h * 0.82))], (246, 198, 84))


def picto_sweden(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (48, 96, 168))
    cv.rect(D(x + w * 0.3), D(y), D(w * 0.16), D(h), (246, 198, 84))
    cv.rect(D(x), D(y + h * 0.42), D(w), D(h * 0.18), (246, 198, 84))


def picto_eco(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (240, 234, 216))
    cv.rect(D(x + w * 0.1), D(y + h * 0.62), D(w * 0.8), D(h * 0.14),
            (110, 84, 60))
    for i in range(5):
        person(cv, x + w * (0.2 + i * 0.15), y + h * 0.58, h * 0.42,
               (44, 52, 72))


def picto_missile(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (214, 230, 242))
    cv.line(D(x + w * 0.15), D(y + h * 0.85), D(x + w * 0.75),
            D(y + h * 0.25), (184, 58, 50), thick=D(1.8))
    cv.poly([(D(x + w * 0.75), D(y + h * 0.25)),
             (D(x + w * 0.62), D(y + h * 0.28)),
             (D(x + w * 0.72), D(y + h * 0.38))], (184, 58, 50))
    halo(cv, x + w * 0.82, y + h * 0.2, h * 0.18, (255, 170, 70))


def picto_syria(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (236, 222, 196))
    ridge(cv, x, y + h * 0.3, w, h * 0.6, (170, 146, 104), seed=8)
    cv.rect(D(x + w * 0.42), D(y + h * 0.2), D(w * 0.03), D(h * 0.5),
            (70, 60, 48))
    cv.poly([(D(x + w * 0.45), D(y + h * 0.2)),
             (D(x + w * 0.68), D(y + h * 0.27)),
             (D(x + w * 0.45), D(y + h * 0.36))], (70, 130, 190))


def picto_leaflet(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (188, 220, 240))
    cv.poly([(D(x + w * 0.15), D(y + h * 0.4)),
             (D(x + w * 0.5), D(y + h * 0.3)),
             (D(x + w * 0.85), D(y + h * 0.4)),
             (D(x + w * 0.5), D(y + h * 0.48))], (240, 240, 238))
    for i, fx in enumerate((0.35, 0.55, 0.7)):
        cv.rect(D(x + w * fx), D(y + h * (0.55 + i * 0.1)),
                D(w * 0.12), D(h * 0.09), (246, 244, 238))


def picto_mercosur(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (200, 230, 206))
    cv.rect(D(x + w * 0.15), D(y + h * 0.55), D(w * 0.55), D(h * 0.22),
            (60, 110, 80))
    cv.rect(D(x + w * 0.7), D(y + h * 0.62), D(w * 0.16), D(h * 0.15),
            (60, 110, 80))
    cv.circle(D(x + w * 0.3), D(y + h * 0.82), D(h * 0.08), (40, 42, 50))
    cv.circle(D(x + w * 0.6), D(y + h * 0.82), D(h * 0.08), (40, 42, 50))
    cv.line(D(x + w * 0.2), D(y + h * 0.35), D(x + w * 0.75),
            D(y + h * 0.2), (60, 110, 80), thick=D(1.4))


def picto_trade(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (238, 242, 246))
    base = y + h * 0.88
    for i, frac in enumerate((0.35, 0.5, 0.72)):
        cv.rect(D(x + w * (0.18 + i * 0.24)), D(base - h * frac),
                D(w * 0.16), D(h * frac), (23, 43, 73))
    cv.line(D(x + w * 0.15), D(base - h * 0.42), D(x + w * 0.85),
            D(base - h * 0.8), (70, 150, 90), thick=D(1.6))


def picto_fiscal(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (244, 240, 230))
    cv.rect(D(x + w * 0.25), D(y + h * 0.12), D(w * 0.5), D(h * 0.76),
            (252, 250, 244))
    cv.frame(D(x + w * 0.25), D(y + h * 0.12), D(w * 0.5), D(h * 0.76),
             (150, 144, 130), thick=D(1))
    for i in range(3):
        cv.line(D(x + w * 0.32), D(y + h * (0.3 + i * 0.16)),
                D(x + w * 0.68), D(y + h * (0.3 + i * 0.16)),
                (98, 112, 134), thick=D(1))


def picto_parliament(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (214, 226, 240))
    portico(cv, x + w * 0.12, y + h * 0.18, w * 0.76, h * 0.64,
            (232, 230, 222))


def picto_border(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (196, 222, 196))
    ridge(cv, x, y + h * 0.25, w, h * 0.6, (74, 116, 84), seed=3)
    cv.line(D(x + w * 0.5), D(y + h * 0.15), D(x + w * 0.5),
            D(y + h * 0.9), (246, 244, 238), thick=D(1.4))


def picto_kinmen(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (168, 208, 232))
    cv.rect(D(x), D(y + h * 0.6), D(w), D(h * 0.4), (56, 120, 160))
    cv.poly([(D(x + w * 0.2), D(y + h * 0.58)),
             (D(x + w * 0.7), D(y + h * 0.58)),
             (D(x + w * 0.62), D(y + h * 0.7)),
             (D(x + w * 0.28), D(y + h * 0.7))], (240, 240, 238))
    cv.rect(D(x + w * 0.4), D(y + h * 0.42), D(w * 0.12), D(h * 0.16),
            (184, 58, 50))


def picto_march(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (244, 232, 208))
    for i, fx in enumerate((0.25, 0.42, 0.59, 0.76)):
        person(cv, x + w * fx, y + h * 0.72, h * 0.5, (120, 60, 40))
    cv.rect(D(x + w * 0.2), D(y + h * 0.14), D(w * 0.6), D(h * 0.16),
            (246, 244, 238))


def picto_fiji(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (188, 220, 240))
    for i in range(3):
        r = h * (0.12 + i * 0.1)
        cv.ring(D(x + w * 0.5), D(y + h * 0.55), D(r), (184, 58, 50),
                thick=D(1))
    cv.circle(D(x + w * 0.5), D(y + h * 0.55), D(h * 0.07), (184, 58, 50))


def picto_un(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (214, 230, 246))
    cv.circle(D(x + w * 0.5), D(y + h * 0.5), D(h * 0.34), (70, 130, 190))
    cv.ring(D(x + w * 0.5), D(y + h * 0.5), D(h * 0.34), (246, 244, 238),
            thick=D(1))
    cv.ellipse(D(x + w * 0.5), D(y + h * 0.5), D(h * 0.15), D(h * 0.34),
               (246, 244, 238))


def picto_nasa(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (24, 30, 54))
    cv.circle(D(x + w * 0.72), D(y + h * 0.3), D(h * 0.12),
              (232, 230, 220))
    cv.poly([(D(x + w * 0.2), D(y + h * 0.75)),
             (D(x + w * 0.38), D(y + h * 0.45)),
             (D(x + w * 0.5), D(y + h * 0.62)),
             (D(x + w * 0.34), D(y + h * 0.8))], (240, 240, 238))
    cv.line(D(x + w * 0.3), D(y + h * 0.72), D(x + w * 0.62),
            D(y + h * 0.38), (246, 198, 84), thick=D(1))


def picto_athlete(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (214, 64, 56))
    cv.rect(D(x), D(y + h * 0.78), D(w), D(h * 0.06), (246, 244, 238))
    cv.rect(D(x), D(y + h * 0.88), D(w), D(h * 0.06), (246, 244, 238))
    person(cv, x + w * 0.42, y + h * 0.74, h * 0.58, (246, 244, 238))
    cv.circle(D(x + w * 0.72), D(y + h * 0.3), D(h * 0.11),
              (246, 198, 84))


def picto_envoy(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (36, 48, 78))
    cv.rect(D(x + w * 0.16), D(y + h * 0.28), D(w * 0.68), D(h * 0.46),
            (246, 244, 238))
    cv.poly([(D(x + w * 0.16), D(y + h * 0.28)),
             (D(x + w * 0.5), D(y + h * 0.56)),
             (D(x + w * 0.84), D(y + h * 0.28))], (214, 180, 92))
    cv.circle(D(x + w * 0.5), D(y + h * 0.58), D(h * 0.09),
              (184, 58, 50))


def picto_factory(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (208, 220, 232))
    cv.rect(D(x + w * 0.14), D(y + h * 0.52), D(w * 0.72), D(h * 0.36),
            (70, 84, 108))
    cv.rect(D(x + w * 0.22), D(y + h * 0.22), D(w * 0.1), D(h * 0.3),
            (90, 104, 128))
    cv.rect(D(x + w * 0.44), D(y + h * 0.22), D(w * 0.1), D(h * 0.3),
            (90, 104, 128))
    cloud_puffs(cv, x + w * 0.36, y + h * 0.16, h * 0.1,
                (150, 158, 170))
    for wx in (0.24, 0.42, 0.6):
        cv.rect(D(x + w * wx), D(y + h * 0.62), D(w * 0.1),
                D(h * 0.14), (246, 198, 84))


def picto_pylon(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (188, 220, 240))
    cx = x + w * 0.5
    cv.line(D(cx - w * 0.2), D(y + h * 0.9), D(cx), D(y + h * 0.16),
            (60, 70, 90), thick=D(1.4))
    cv.line(D(cx + w * 0.2), D(y + h * 0.9), D(cx), D(y + h * 0.16),
            (60, 70, 90), thick=D(1.4))
    cv.line(D(cx - w * 0.3), D(y + h * 0.3), D(cx + w * 0.3),
            D(y + h * 0.3), (60, 70, 90), thick=D(1.4))
    cv.line(D(cx - w * 0.24), D(y + h * 0.5), D(cx + w * 0.24),
            D(y + h * 0.5), (60, 70, 90), thick=D(1.4))
    cv.line(D(x + w * 0.04), D(y + h * 0.2), D(cx - w * 0.3),
            D(y + h * 0.3), (246, 198, 84), thick=D(1.2))
    cv.line(D(cx + w * 0.3), D(y + h * 0.3), D(x + w * 0.96),
            D(y + h * 0.2), (246, 198, 84), thick=D(1.2))


def picto_shield(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (36, 48, 78))
    cv.poly([(D(x + w * 0.5), D(y + h * 0.12)),
             (D(x + w * 0.78), D(y + h * 0.22)),
             (D(x + w * 0.78), D(y + h * 0.52)),
             (D(x + w * 0.5), D(y + h * 0.88)),
             (D(x + w * 0.22), D(y + h * 0.52)),
             (D(x + w * 0.22), D(y + h * 0.22))], (214, 180, 92))
    cv.poly([(D(x + w * 0.36), D(y + h * 0.48)),
             (D(x + w * 0.47), D(y + h * 0.6)),
             (D(x + w * 0.66), D(y + h * 0.36))], (36, 48, 78))


def picto_camp(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (232, 214, 180))
    tent_row(cv, x + w * 0.08, y + h * 0.62, w * 0.84, (120, 90, 60),
             roof=(184, 58, 50))
    cv.poly([(D(x), D(y + h * 0.84)), (D(x + w * 0.5), D(y + h * 0.78)),
             (D(x + w), D(y + h * 0.84)), (D(x + w), D(y + h)),
             (D(x), D(y + h))], (110, 160, 190))


def picto_megaphone(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (244, 232, 208))
    cv.poly([(D(x + w * 0.18), D(y + h * 0.42)),
             (D(x + w * 0.62), D(y + h * 0.2)),
             (D(x + w * 0.62), D(y + h * 0.66)),
             (D(x + w * 0.18), D(y + h * 0.56))], (184, 58, 50))
    cv.rect(D(x + w * 0.24), D(y + h * 0.54), D(w * 0.1), D(h * 0.3),
            (60, 60, 66))
    for ry in (0.3, 0.44, 0.58):
        cv.line(D(x + w * 0.72), D(y + h * ry), D(x + w * 0.9),
                D(y + h * (ry - 0.06)), (214, 180, 92), thick=D(1.4))


def picto_virus(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (214, 230, 246))
    cx, cy = x + w * 0.5, y + h * 0.5
    for dx, dy in ((0, -0.34), (0.24, -0.24), (0.34, 0), (0.24, 0.24),
                   (0, 0.34), (-0.24, 0.24), (-0.34, 0), (-0.24, -0.24)):
        cv.line(D(cx), D(cy), D(cx + w * dx), D(cy + h * dy),
                (184, 58, 50), thick=D(1.4))
        cv.circle(D(cx + w * dx), D(cy + h * dy), D(h * 0.06),
                  (184, 58, 50))
    cv.circle(D(cx), D(cy), D(h * 0.2), (214, 100, 90))


def picto_gavel(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (52, 44, 36))
    cv.poly([(D(x + w * 0.3), D(y + h * 0.18)),
             (D(x + w * 0.62), D(y + h * 0.3)),
             (D(x + w * 0.54), D(y + h * 0.48)),
             (D(x + w * 0.22), D(y + h * 0.36))], (160, 110, 60))
    cv.line(D(x + w * 0.42), D(y + h * 0.4), D(x + w * 0.66),
            D(y + h * 0.66), (120, 80, 44), thick=D(2.2))
    cv.rect(D(x + w * 0.16), D(y + h * 0.8), D(w * 0.68), D(h * 0.1),
            (214, 180, 92))


def picto_handshake(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (188, 220, 240))
    person(cv, x + w * 0.26, y + h * 0.78, h * 0.56, (36, 48, 78))
    person(cv, x + w * 0.74, y + h * 0.78, h * 0.56, (184, 58, 50))
    cv.rect(D(x + w * 0.34), D(y + h * 0.44), D(w * 0.32), D(h * 0.1),
            (246, 198, 84))
    cv.circle(D(x + w * 0.5), D(y + h * 0.49), D(h * 0.08),
              (246, 198, 84))


def picto_submarine(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (36, 60, 96))
    cv.ellipse(D(x + w * 0.5), D(y + h * 0.58), D(w * 0.38),
               D(h * 0.17), (30, 36, 48))
    cv.rect(D(x + w * 0.42), D(y + h * 0.3), D(w * 0.16), D(h * 0.16),
            (30, 36, 48))
    cv.line(D(x + w * 0.5), D(y + h * 0.3), D(x + w * 0.5),
            D(y + h * 0.16), (246, 244, 238), thick=D(1.4))
    cv.line(D(x + w * 0.5), D(y + h * 0.16), D(x + w * 0.62),
            D(y + h * 0.16), (246, 244, 238), thick=D(1.4))
    for px in (0.34, 0.5, 0.66):
        cv.circle(D(x + w * px), D(y + h * 0.58), D(h * 0.045),
                  (246, 198, 84))


def picto_dome(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (232, 222, 198))
    cv.circle(D(x + w * 0.5), D(y + h * 0.52), D(h * 0.3),
              (150, 160, 176))
    cv.rect(D(x + w * 0.14), D(y + h * 0.52), D(w * 0.72), D(h * 0.36),
            (232, 222, 198))
    cv.rect(D(x + w * 0.2), D(y + h * 0.56), D(w * 0.6), D(h * 0.3),
            (246, 244, 238))
    cv.rect(D(x + w * 0.485), D(y + h * 0.08), D(w * 0.03), D(h * 0.18),
            (214, 180, 92))
    cv.rect(D(x + w * 0.43), D(y + h * 0.14), D(w * 0.14), D(h * 0.04),
            (214, 180, 92))


def picto_mayor(cv, x, y, w, h):
    picto_frame(cv, x, y, w, h, (214, 230, 246))
    portico(cv, x + w * 0.12, y + h * 0.3, w * 0.76, h * 0.56,
            (246, 244, 238))
    cv.rect(D(x + w * 0.485), D(y + h * 0.06), D(1.5), D(h * 0.2),
            (90, 90, 90))
    cv.rect(D(x + w * 0.5), D(y + h * 0.06), D(w * 0.2), D(h * 0.1),
            (70, 130, 190))
    cv.rect(D(x), D(y + h * 0.88), D(w), D(h * 0.12), (120, 160, 120))


SCENES = {
    "kyiv": scene_kyiv, "rbi": scene_rbi, "papua": scene_papua,
    "tunnel": scene_tunnel, "gaza": scene_gaza, "eu": scene_eu,
    "fleet": scene_fleet, "strike": scene_strike, "jobs": scene_jobs,
    "bolton": scene_bolton, "duterte": scene_duterte,
    "yoon": scene_yoon, "sydney": scene_sydney,
}

PICTOS = {
    "plant": picto_plant, "g20": picto_g20, "grid": picto_grid,
    "sweden": picto_sweden, "eco": picto_eco,
    "missile": picto_missile, "syria": picto_syria,
    "leaflet": picto_leaflet, "mercosur": picto_mercosur,
    "trade": picto_trade, "fiscal": picto_fiscal,
    "parliament": picto_parliament, "border": picto_border,
    "kinmen": picto_kinmen, "march": picto_march,
    "fiji": picto_fiji, "un": picto_un, "nasa": picto_nasa,
    "athlete": picto_athlete, "envoy": picto_envoy,
    "factory": picto_factory, "pylon": picto_pylon,
    "shield": picto_shield, "camp": picto_camp,
    "megaphone": picto_megaphone, "virus": picto_virus,
    "gavel": picto_gavel, "handshake": picto_handshake,
    "submarine": picto_submarine, "dome": picto_dome,
    "mayor": picto_mayor,
}


# ------------------------- world map -------------------------

# Coarse continent outlines as (lon, lat) polygons, equirectangular.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 70),
     (-85, 66), (-80, 62), (-78, 58), (-65, 50), (-55, 47),
     (-65, 44), (-70, 42), (-74, 39), (-76, 35), (-80, 32),
     (-81, 26), (-84, 30), (-89, 30), (-94, 29), (-97, 26),
     (-97, 22), (-94, 18), (-90, 21), (-87, 21), (-88, 16),
     (-83, 9), (-79, 9), (-83, 15), (-92, 15), (-97, 16),
     (-105, 20), (-110, 23), (-114, 29), (-117, 33), (-122, 37),
     (-124, 46), (-130, 54), (-145, 60), (-158, 58), (-168, 66)],
    [(-79, 9), (-75, 10), (-72, 12), (-64, 10), (-52, 5),
     (-44, -3), (-35, -8), (-39, -13), (-40, -21), (-48, -26),
     (-52, -33), (-58, -39), (-65, -41), (-65, -45), (-67, -50),
     (-68, -54), (-71, -54), (-74, -50), (-74, -44), (-73, -37),
     (-71, -30), (-70, -20), (-70, -18), (-75, -15), (-77, -12),
     (-79, -7), (-80, -4), (-77, 1), (-79, 9)],
    [(-17, 15), (-16, 24), (-10, 29), (-6, 35), (0, 36), (10, 37),
     (11, 34), (20, 32), (30, 31), (32, 31), (34, 28), (35, 24),
     (38, 22), (40, 15), (43, 12), (48, 11), (51, 12), (51, 10),
     (48, 5), (42, -2), (40, -10), (40, -18), (36, -22), (33, -26),
     (28, -33), (20, -35), (17, -32), (15, -27), (13, -18),
     (13, -12), (9, -1), (9, 4), (4, 6), (-2, 5), (-8, 5),
     (-13, 8), (-17, 15)],
    [(-9, 43), (-9, 37), (-6, 36), (-2, 37), (0, 39), (3, 42),
     (7, 44), (10, 44), (12, 46), (14, 45), (18, 40), (19, 42),
     (23, 40), (26, 38), (27, 37), (23, 36), (22, 37), (19, 40),
     (15, 38), (16, 39), (12, 44), (8, 44), (3, 43), (-2, 44),
     (-9, 43)],
    [(-9, 43), (-2, 44), (0, 46), (-2, 48), (-5, 48), (-2, 50),
     (2, 51), (5, 53), (8, 55), (8, 57), (10, 59), (5, 58),
     (5, 60), (10, 62), (14, 66), (18, 69), (25, 71), (31, 70),
     (40, 68), (50, 69), (60, 69), (70, 72), (80, 73), (90, 75),
     (100, 77), (110, 74), (120, 73), (130, 72), (140, 72),
     (150, 70), (160, 70), (170, 66), (178, 65), (178, 62),
     (162, 60), (158, 52), (156, 50), (142, 50), (140, 42),
     (135, 35), (129, 33), (122, 31), (120, 25), (110, 20),
     (108, 15), (106, 9), (104, 2), (100, 6), (98, 10), (94, 17),
     (92, 21), (89, 22), (86, 20), (80, 13), (77, 8), (72, 20),
     (66, 25), (61, 25), (57, 27), (52, 28), (50, 29), (48, 30),
     (50, 26), (55, 24), (58, 23), (55, 17), (52, 15), (45, 12),
     (43, 12), (40, 15), (38, 22), (35, 28), (36, 36), (30, 36),
     (27, 37), (26, 38), (23, 40), (19, 42), (14, 45), (10, 44),
     (7, 44), (3, 43), (0, 46), (-2, 48), (-5, 48), (-9, 43)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-5, 58), (-7, 57),
     (-8, 55), (-10, 52), (-8, 51), (-5, 50)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33),
     (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
     (145, -38), (150, -37), (153, -27), (153, -22), (150, -22),
     (149, -20), (146, -19), (145, -15), (142, -11), (142, -17),
     (140, -18), (136, -15), (135, -12), (132, -11), (130, -12),
     (126, -14), (122, -17), (117, -20), (113, -22)],
    [(167, -46), (172, -44), (174, -41), (176, -38), (178, -37),
     (176, -35), (174, -36), (173, -39), (174, -41), (171, -42),
     (168, -46), (167, -46)],
    [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40),
     (141, 45), (140, 42), (139, 38), (136, 35), (132, 33),
     (130, 31)],
    [(95, 5), (100, 0), (105, -6), (110, -7), (115, -8), (120, -9),
     (125, -9), (130, -3), (135, -2), (140, -3), (145, -5),
     (150, -9), (145, -8), (140, -8), (135, -4), (130, -1),
     (125, 1), (120, 1), (115, 2), (110, 1), (105, 2), (100, 5),
     (95, 5)],
    [(43, -12), (44, -16), (45, -20), (47, -24), (47, -25),
     (46, -20), (44, -16), (43, -12)],
]


def lonlat_to_xy(lon, lat, x, y, w, h):
    return (x + (lon + 180) / 360 * w, y + (90 - lat) / 180 * h)


def draw_world_map(cv, x, y, w, h, stories, pin_fn):
    cv.rect(D(x), D(y), D(w), D(h), (18, 38, 66))
    cv.frame(D(x), D(y), D(w), D(h), (90, 110, 140), thick=D(1))
    for gx in range(1, 6):
        lx = x + w * gx / 6
        cv.line(D(lx), D(y), D(lx), D(y + h), (45, 80, 120),
                thick=D(0.8))
    for gy in range(1, 3):
        ly = y + h * gy / 3
        cv.line(D(x), D(ly), D(x + w), D(ly), (45, 80, 120),
                thick=D(0.8))
    for poly in CONTINENTS:
        pts = [lonlat_to_xy(lon, lat, x, y, w, h) for lon, lat in poly]
        cv.poly([(D(px), D(py)) for px, py in pts], (70, 150, 90))
    for story in stories:
        n = story[0]
        lon, lat = story[11], story[12]
        if lon is None or lat is None:
            continue
        px, py = lonlat_to_xy(lon, lat, x, y, w, h)
        pin_fn(cv, px, py, n)
