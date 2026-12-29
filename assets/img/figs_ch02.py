"""Pictures for Chapter 2.   python assets/img/figs_ch02.py"""
from figkit import Fig, C


def bracket(f, x0, x1, y, label, size=17):
    f.path(f'M{x0} {y + 6}v-6h{x1 - x0}v6', 'none', C.ink, 1.5)
    return f.text((x0 + x1) / 2, y - 6, label, size)


def strip(f, x, y, u, parts, h=32, size=18):
    """parts: (amount, label, fill, dashed)"""
    for amount, label, fill, dash in parts:
        f.rect(x, y, amount * u, h, fill, C.ink, 1.5, dash='5 4' if dash else None)
        f.text(x + amount * u / 2, y + h / 2 + 6, label, size, True)
        x += amount * u
    return f


# ---- 2.1 What Is the Story? ----
def four_models():
    f = Fig(400, 452)
    u, x = 26, 31
    rows = [('Join', 'end', [(8, 'start', C.peach, 0), (5, 'change', C.mint, 0)]),
            ('Separate', 'start', [(8, 'change', C.white, 1), (5, 'end', C.peach, 0)]),
            ('Part-part-whole', 'whole', [(8, 'one part', C.peach, 0), (5, 'other part', C.mint, 0)])]
    for i, (name, whole, parts) in enumerate(rows):
        y = 20 + i * 114
        f.text(4, y, name, 19, True, 'start', C.orange)
        bracket(f, x, x + 13 * u, y + 32, whole)
        strip(f, x, y + 42, u, parts, size=17)
    y = 362
    f.text(4, y, 'Compare', 19, True, 'start', C.orange)
    strip(f, x, y + 12, u, [(13, 'bigger', C.peach, 0)], size=17)
    strip(f, x, y + 48, u, [(8, 'smaller', C.mint, 0), (5, 'difference', C.white, 1)], size=17)
    f.save('ch02-four-models.svg')


def miles():
    f = Fig(400, 100)
    strip(f, 12, 12, 376 / 61950, [(61950, "Omar's car: ?", C.peach, 0)])
    strip(f, 12, 50, 376 / 61950, [(48200, "Lena's car: 48,200", C.mint, 0), (13750, '13,750', C.white, 1)], size=17)
    f.save('ch02-miles.svg')


def undo():
    f = Fig(400, 92)
    bracket(f, 14, 386, 28, 'c', 20)
    strip(f, 14, 40, 372 / 13, [(8, 'a', C.peach, 0), (5, 'b', C.mint, 0)], 36, 20)
    f.save('ch02-undo.svg')


def read_strip():
    f = Fig(400, 100)
    strip(f, 12, 12, 376 / 75, [(75, '75', C.peach, 0)])
    strip(f, 12, 50, 376 / 75, [(46, '?', C.mint, 0), (29, '29', C.white, 1)])
    f.save('ch02-read-strip.svg')


four_models(); miles(); undo(); read_strip()


# ---- 2.2 Number Talk ----
def jumps(f, y, x0, x1, lo, hi, path, name=None, gray=None):
    """path: start, then landing points; every jump gets an arc and a label"""
    X = lambda v: x0 + (x1 - x0) * (v - lo) / (hi - lo)
    f.line(x0 - 8, y, x1 + 8, y, C.ink, 1.8)
    last = None
    for a, b in zip(path, path[1:]):
        w = abs(X(b) - X(a))
        up = b > a
        hgt = max(10, min(34, w * .3))
        f.arc_arrow(X(a), X(b), y - 2, hgt, None, C.orange if up else C.teal, 2.2)
        x = (X(a) + X(b)) / 2 - (0 if w > 40 or up else 20)
        f.text(x, y - hgt - 9 - (0 if w > 40 or up else 2), ('+' if up else '\u2212') + str(abs(b - a)), 17, True, color=C.orange if up else C.teal)
    used = []
    for v in path:
        row = 1 if any(abs(X(v) - u) < 30 for u in used) else 0
        used.append(X(v))
        f.line(X(v), y - 6, X(v), y + 6, C.ink, 1.8).text(X(v), y + 23 + 17 * row, v, 17, True)
    if name:
        f.text(4, y - 40, name, 19, True, 'start', C.gray)


def four_ways():
    f = Fig(400, 336)
    for i, (name, p) in enumerate([('Ada', [47, 50, 85]), ('Rosa', [47, 77, 85]), ('Milo', [47, 87, 85])]):
        jumps(f, 66 + 110 * i, 66, 384, 47, 87, p, name)
    f.save('ch02-three-lines.svg')


def ten():
    f = Fig(400, 132)
    for x, kinds in ((10, 'oooooooo..'), (216, 'xxooo')):
        for i, k in enumerate(kinds):
            cx, cy = x + 17 + 34 * (i % 5), 27 + 34 * (i // 5)
            f.rect(cx - 17, cy - 17, 34, 34, C.white, C.gray, 1.2)
            if k == 'o':
                f.circle(cx, cy, 12, C.orange if x < 100 else C.teal, C.ink, 1.2)
            elif k == 'x':
                f.circle(cx, cy, 12, C.white, C.teal, 1.8, dash='4 3')
            else:
                f.circle(cx, cy, 12, C.teal, C.ink, 1.2)
        f.rect(x, 10, 170, 34 * ((len(kinds) + 4) // 5), 'none', C.ink, 1.8)
    f.path('M250 48Q216 92 184 66', 'none', C.teal, 2.2).poly([(181, 64), (192, 64), (187, 73)], C.teal, C.teal, 1)
    f.text(95, 104, '8 and 2 more', 18).text(301, 104, '3 still here', 18)
    f.save('ch02-make-ten.svg')


def turn():
    f = Fig(400, 100)
    strip(f, 12, 12, 376 / 85, [(47, '47', C.peach, 0), (38, '38', C.mint, 0)])
    strip(f, 12, 56, 376 / 85, [(38, '38', C.mint, 0), (47, '47', C.peach, 0)])
    f.save('ch02-turn.svg')


def slide():
    f = Fig(400, 150)
    X = lambda v: 24 + 352 * (v - 26) / 41
    f.numberline(X(26), X(67), 112, [((v - 26) / 41, v if v % 10 == 0 else None) for v in range(30, 68, 5)], size=17)
    f.rect(X(28), 16, X(63) - X(28), 30, C.peach, C.ink, 1.5).text((X(28) + X(63)) / 2, 37, '28 to 63: a gap of 35', 17, True)
    f.rect(X(30), 60, X(65) - X(30), 30, C.mint, C.ink, 1.5).text((X(30) + X(65)) / 2, 81, '30 to 65: a gap of 35', 17, True)
    for v, y in ((28, 46), (63, 46), (30, 90), (65, 90)):
        f.line(X(v), y, X(v), 112, C.gray, 1.2, dash='3 3')
    f.save('ch02-slide.svg')


def read_jumps():
    f = Fig(400, 112)
    jumps(f, 62, 20, 376, 156, 227, [156, 160, 200, 227])
    f.save('ch02-read-jumps.svg')


four_ways(); ten(); turn(); slide(); read_jumps()


# ---- 2.3 Why the Algorithms Work ----
def post():
    f = Fig(400, 236)
    f.rect(10, 10, 380, 216, C.paper, C.gray, 1.5, r=8)
    f.text(28, 42, 'Name: ____________', 17, False, 'start', C.gray)
    f.text(28, 76, 'Find 403 \u2212 167. Show your thinking.', 18, True, 'start')
    X = lambda v: 40 + (v - 167) * 320 / 236
    y = 170
    f.line(26, y, 374, y, C.ink, 1.8)
    for a, b, lab, dx in ((167, 170, '3', -4), (170, 200, '30', 4), (200, 400, '200', 0), (400, 403, '3', 0)):
        w = X(b) - X(a)
        hgt = max(9, min(40, w * .3))
        f.arc_arrow(X(a), X(b), y - 2, hgt, None, C.orange, 2)
        f.text((X(a) + X(b)) / 2 + dx, y - hgt - 9, '+' + lab, 16, True, color=C.orange)
    for v, dy, dx in ((167, 23, -5), (170, 41, 3), (200, 23, 4), (400, 23, -8), (403, 41, 0)):
        f.line(X(v), y - 6, X(v), y + 6, C.ink, 1.8).text(X(v) + dx, y + dy, v, 16)
    f.text(200, y + 42, '3 + 30 + 200 + 3 = 236', 17, True, color=C.teal)
    f.save('ch02-post.svg')


def names403():
    f = Fig(400, 318)
    for i, (h, t, o, lab) in enumerate([(4, 0, 3, '400 + 0 + 3'), (3, 10, 3, '300 + 100 + 3'), (3, 9, 13, '300 + 90 + 13')]):
        y = 8 + i * 106
        f.text(4, y + 80, lab, 18, True, 'start', C.orange)
        x = 4
        for _ in range(h):
            f.grid(x, y, 10, 10, 5.4, sw=.4); x += 58
        x = 244
        for _ in range(t):
            f.grid(x, y, 1, 10, 5.4, sw=.4); x += 8.6
        for k in range(o):
            f.grid(338 + 11 * (k % 5), y + 48.6 - 11 * (k // 5), 1, 1, 5.4)
    f.save('ch02-names-403.svg')


def read_blocks():
    f = Fig(400, 84)
    x = 10
    for _ in range(2):
        f.grid(x, 10, 10, 10, 6, sw=.4); x += 66
    x += 14
    for _ in range(13):
        f.grid(x, 10, 1, 10, 6, sw=.4); x += 10.5
    x += 14
    for k in range(4):
        f.grid(x + 13 * k, 64, 1, 1, 6)
    f.save('ch02-read-blocks.svg')


post(); names403(); read_blocks()


# ---- 2.4 Below Zero ----
MINUS = '\u2212'
sgn = lambda v: MINUS + str(-v) if v < 0 else str(v)


def chip(f, x, y, plus, r=13, out=False):
    f.circle(x, y, r, C.white if out else C.gold if plus else C.orange, C.ink, 1.4, dash='4 3' if out else None)
    ink = C.gray if out else C.ink if plus else C.white
    f.line(x - .48 * r, y, x + .48 * r, y, ink, 2.6)
    return f.line(x, y - .48 * r, x, y + .48 * r, ink, 2.6) if plus else f


def opposites():
    f = Fig(400, 106)
    X = lambda v: 24 + 352 * (v + 11) / 22
    f.numberline(X(-11), X(11), 66, [((v + 11) / 22, sgn(v) if v in (-8, 0, 8) else None) for v in range(-10, 11)], size=19)
    for v in (-8, 8):
        f.arrow(X(0), 36, X(v), 36).text((X(0) + X(v)) / 2, 26, '8 units', 17, True, color=C.teal).circle(X(v), 66, 5, C.teal, C.teal)
    f.save('ch02-opposites.svg')


def refund():
    f = Fig(400, 122)
    X = lambda v: 24 + 352 * (v + 15) / 27
    f.numberline(X(-15), X(12), 86, [((v + 15) / 27, sgn(v) if v in (-12, 0, 8) else None) for v in range(-14, 12)], size=19)
    f.arc_arrow(X(-12), X(0), 82, 36, '+12', C.orange, 2.4, 18).arc_arrow(X(0), X(8), 82, 30, '+8', C.orange, 2.4, 18)
    f.save('ch02-refund.svg')


def take_negatives():
    f = Fig(280, 270)
    for i, lab in enumerate(['Start with 3', 'Add 4 zero pairs. Still 3', f'Take away 4 negatives. Now 7']):
        y = [20, 84, 188][i]
        f.text(4, y, lab, 18, True, 'start', C.orange)
        for k in range(3 if i == 0 else 7):
            if i and k > 2:
                f.rect(9 + 34 * k, y + 10, 32, 66, '#EDEEF0' if i == 1 else C.white, C.gray, 1, r=15, dash=None if i == 1 else '3 3')
            chip(f, 25 + 34 * k, y + 27, True)
            if i and k > 2:
                chip(f, 25 + 34 * k, y + 59, False, out=i == 2)
    f.save('ch02-take-negatives.svg')


def distance():
    f = Fig(400, 100)
    X = lambda v: 24 + 352 * (v + 7) / 13
    f.numberline(X(-7), X(6), 62, [((v + 7) / 13, sgn(v) if v in (-4, 0, 3) else None) for v in range(-6, 6)], size=19)
    f.arrow(X(-4), 34, X(3), 34, C.teal, 2.6).text((X(-4) + X(3)) / 2, 24, '7 units', 18, True, color=C.teal)
    f.circle(X(-4), 62, 5, C.teal, C.teal).circle(X(3), 62, 5, C.teal, C.teal)
    f.save('ch02-distance.svg')


def read_chips():
    f = Fig(300, 84)
    for k in range(2):
        chip(f, 25 + 34 * k, 24, True)
    for k in range(7):
        chip(f, 25 + 34 * k, 60, False)
        if k > 3:
            f.line(25 + 34 * k - 15, 75, 25 + 34 * k + 15, 45, C.ink, 3)
    f.save('ch02-read-chips.svg')


opposites(); refund(); take_negatives(); distance(); read_chips()


# ---- Boss Level ----
def lead_strip():
    f = Fig(400, 134)
    strip(f, 12, 12, 14, [(23, 'Nia', C.peach, 0)])
    strip(f, 12, 50, 14, [(13, 'Sol', C.mint, 0), (10, 'lead: 10', C.white, 1)])
    f.text(200, 116, '36 points in all', 18)
    f.save('ch02-lead.svg')


def tie_eight():
    f = Fig(400, 92)
    u = 376 / 18
    strip(f, 12, 10, u, [(k, k, C.peach, 0) for k in (8, 1, 7, 2)])
    strip(f, 12, 50, u, [(k, k, C.mint, 0) for k in (6, 3, 5, 4)])
    f.save('ch02-tie-eight.svg')


def block_four():
    f = Fig(400, 200)
    X = lambda v: 24 + 352 * (v + 9) / 16
    f.line(X(0), 14, X(0), 158, C.gray, 1.3, dash='4 4')
    at = 0
    for i, j in enumerate((5, -6, -7, 8)):
        y = 24 + 36 * i
        f.arrow(X(at), y, X(at + j), y, C.orange if j > 0 else C.teal, 2.8)
        mid = (X(at) + X(at + j)) / 2
        f.text(mid + (16 if abs(mid - X(0)) < 14 else 0), y - 6, ('+' if j > 0 else MINUS) + str(abs(j)), 18, True, color=C.orange if j > 0 else C.teal)
        at += j
    assert at == 0
    f.numberline(X(-9), X(7), 164, [((v + 9) / 16, sgn(v) if v in (-8, -1, 0, 5) else None) for v in range(-8, 7)], size=18)
    f.save('ch02-block-four.svg')


lead_strip(); tie_eight(); block_four()
