"""Pictures for Chapter 13, Measuring.   python assets/img/figs_ch13.py

Rulers, sticks and clocks leave a record in RULERS, STICKS and CLOCKS (what they're supposed to show). read_rulers(name) and read_clocks(name)
read the saved SVG back from scratch, so the checks can compare the picture with the claim."""
import math, re
from pathlib import Path
import figkit
from figkit import C


class Fig(figkit.Fig):
    """saves only when this file is run: the checks import it, several at a time, and two of them can't write one picture at once"""
    def save(self, name):
        return super().save(name) if __name__ == '__main__' else name


GOLD = '#F3D690'


# ---------- drawing
def ruler(f, x, y, u, a, b, sub=1, h=44, size=17, broken=False, pad=12, numbers=None, up=False):
    """a ruler whose mark a is at x; u pixels to a unit; sub small spaces in each unit. up=True hangs the numbers below a top edge at y."""
    w = (b - a) * u
    if broken:
        f.path(f'M{x - pad} {y}H{x + w + pad}l-4 {h * .25}l7 {h * .25}l-8 {h * .25}l5 {h * .25}H{x - pad + 2}l-5 {-h * .25}l8 {-h * .25}l-7 {-h * .25}Z', GOLD, C.ink, 1.4)
    else:
        f.rect(x - pad, y, w + 2 * pad, h, GOLD, C.ink, 1.4)
    for i in range(round((b - a) * sub) + 1):
        big = i % sub == 0
        mid = sub % 2 == 0 and i % (sub // 2) == 0
        t = .42 * h if big else .3 * h if mid else .2 * h
        f.line(x + i * u / sub, y, x + i * u / sub, y + t, C.ink, 1.6 if big else 1.1)
        v = a + i // sub
        if big and (numbers is None or v in numbers):
            f.text(round(x + i * u / sub, 2), round(y + .42 * h + size * .95, 1), v, size, True)
    return lambda v: x + (v - a) * u


def clock(f, cx, cy, r, hh, mm, size=17):
    f.circle(cx, cy, r, C.white, C.ink, 2.2)
    for k in range(60):
        t = math.radians(6 * k)
        q = r - (7 if k % 5 == 0 else 3.5)
        f.line(cx + q * math.sin(t), cy - q * math.cos(t), cx + (r - 1) * math.sin(t), cy - (r - 1) * math.cos(t), C.ink, 1.6 if k % 5 == 0 else .7)
    for k in range(1, 13):
        t = math.radians(30 * k)
        q = r - 9 - size * .55
        f.text(round(cx + q * math.sin(t), 2), round(cy - q * math.cos(t) + size * .35, 2), k, size, True)
    for deg, n, w, c in ((30 * (hh % 12) + mm / 2, .5 * r, 5, C.ink), (6 * mm, .8 * r, 2.8, C.orange)):
        t = math.radians(deg)
        f.line(cx, cy, cx + n * math.sin(t), cy - n * math.cos(t), c, w)
    f.circle(cx, cy, 4, C.ink)


# ---------- reading a saved picture back
def _num(tag, k):
    m = re.search(rf'\b{k}="([-\d.]+)"', tag)
    return float(m.group(1)) if m else None


def svg(name):
    return Path(__file__).with_name(name).read_text(encoding='utf-8')


def read_rulers(name):
    """[(x at 0, pixels in a unit, [numbers], y), ...]: groups bold numbers that share a baseline and checks that they're evenly spaced and sit under marks."""
    s, rows = svg(name), {}
    for m in re.finditer(r'<text ([^>]*font-weight="700"[^>]*)>(\d+)</text>', s):
        rows.setdefault(_num(m.group(1), 'y'), []).append((_num(m.group(1), 'x'), int(m.group(2))))
    ticks = [(_num(t, 'x1'), _num(t, 'y1')) for t in re.findall(r'<line [^>]*>', s) if _num(t, 'x1') == _num(t, 'x2')]
    out = []
    for y, p in sorted(rows.items()):
        p.sort()
        if len(p) < 2:
            continue
        u = (p[-1][0] - p[0][0]) / (p[-1][1] - p[0][1])
        z = p[0][0] - p[0][1] * u
        if u <= 0 or any(abs(x - (z + v * u)) > .02 for x, v in p):
            continue
        assert all(any(abs(tx - x) < .02 for tx, ty in ticks) for x, v in p), (name, 'number without a mark')
        out.append((z, u, [v for _, v in p], y))
    return out


def read_sticks(name, fill=C.peach):
    """[(left x, right x, y), ...] for the filled rectangles of one color."""
    return [(_num(t, 'x'), round(_num(t, 'x') + _num(t, 'width'), 2), _num(t, 'y')) for t in re.findall(r'<rect [^>]*>', svg(name)) if f'fill="{fill}"' in t]


def read_clocks(name):
    """[(hour, minute), ...] from the angles of the drawn hands; fails if the hour hand doesn't agree with the minute hand."""
    s, out = svg(name), []
    hands = [(t, _num(t, 'stroke-width')) for t in re.findall(r'<line [^>]*>', s)]
    ang = lambda t: math.degrees(math.atan2(_num(t, 'x2') - _num(t, 'x1'), _num(t, 'y1') - _num(t, 'y2'))) % 360
    hour, minute = [t for t, w in hands if w == 5], [t for t, w in hands if w == 2.8]
    for a, b in zip(hour, minute):
        m = ang(b) / 6
        assert abs(m - round(m)) < .02, name
        m = round(m) % 60
        h = (ang(a) - m / 2) / 30
        assert abs(h - round(h)) < .02, (name, h)
        out.append((round(h) % 12 or 12, m))
    return out


# ---------- What Are You Measuring?
PHONES = {'A': (165, 70, 7.5, 172), 'B': (150, 80, 8, 190), 'C': (145, 72, 12, 230)}      # height, width, thickness in mm; grams
f = Fig(420, 224)
x = 22
for k, (hh, ww, tt, _) in PHONES.items():
    f.rect(x, 184 - hh, ww, hh, C.mint, C.ink, 1.8, r=8).rect(x + ww + 14, 184 - hh, tt, hh, C.light, C.ink, 1.4, r=2)
    f.text(x + ww / 2, 184 - hh / 2 + 10, k, 28, True)
    x += ww + 14 + tt + 32
f.text(210, 212, 'front and side of each, drawn to the same scale', 16, color=C.gray)
f.save('ch13-phones.svg')


def clip(f, x, y, w):
    f.path(f'M{x + w * .3} {y + 11}H{x + w * .78}a3.5 3.5 0 0 0 0 -7H{x + w * .14}a5.5 5.5 0 0 0 0 11H{x + w - 6}a5 5 0 0 0 0 -11', 'none', C.teal, 2)


f = Fig(420, 236)
for j, (step, k, t) in enumerate(((60, 6, 'end to end'), (100, 4, 'gaps'), (43, 8, 'overlaps'))):
    y = 8 + 76 * j
    f.rect(28, y, 360, 20, C.peach, C.orange, 1.4)
    for i in range(k):
        clip(f, 28 + i * step + 1, y + 24 + (0 if j < 2 else 3 * (i % 2)), 58)
    f.text(28, y + 60, f'{t}: {k}', 17, True, 'start')
f.save('ch13-clips.svg')

f = Fig(420, 150)
f.rect(30, 10, 360, 24, C.peach, C.orange, 1.4).text(210, 28, 'ribbon', 17, True)
f.bar(30, 48, 360, 30, 3, 3, C.mint)
f.bar(30, 96, 360, 24, 12, 12, GOLD)
for i in range(3):
    f.text(90 + 120 * i, 69, 'pencil', 17)
f.text(210, 143, '3 pencils, or 12 erasers', 17, True)
f.save('ch13-units.svg')

f = Fig(420, 190)
f.grid(14, 20, 4, 3, 28, C.mint)
f.rect(148, 20, 112, 84, C.peach, C.ink, 1.4)
for i in range(4):
    for j in range(3):
        f.circle(162 + 28 * i, 34 + 28 * j, 14, C.mint, C.teal, 1)
X0, Y0, S, D = 292, 104, 28, 12
for k in range(2):                                              # a box of 3 by 2 by 2 cubes, seen from the front, top and right
    for i in range(3):
        f.rect(X0 + S * i, Y0 - S * (k + 1), S, S, C.mint, C.ink, 1.1)
for j in range(2):
    for i in range(3):
        a, b = X0 + S * i + D * j, Y0 - 2 * S - D * j
        f.poly([(a, b), (a + S, b), (a + S + D, b - D), (a + D, b - D)], C.white, C.ink, 1.1)
    for k in range(2):
        a, b = X0 + 3 * S + D * j, Y0 - S * k - D * j
        f.poly([(a, b), (a + D, b - D), (a + D, b - D - S), (a, b - S)], C.light, C.ink, 1.1)
for x, t, t2 in ((70, 'squares', 'cover'), (204, 'circles', 'leave gaps'), (346, 'cubes', 'fill')):
    f.text(x, 142, t, 18, True).text(x, 164, t2, 18)
f.save('ch13-cover-fill.svg')

BROKEN = {'ch13-broken-pencil.svg': (2, 10, 3.5, 9), 'ch13-milo-ruler.svg': (0, 9, 1, 8), 'ch13-broken-praxis.svg': (4, 12, 5, 11.5)}    # ruler from, to; stick from, to
for name, (a, b, s, e) in BROKEN.items():
    f = Fig(420, 112)
    u = 352 / (b - a)
    X = ruler(f, 34, 44, u, a, b, 2, 56, 19, broken='broken' in name, pad=22)
    f.rect(X(s), 14, (e - s) * u, 26, C.peach, C.orange, 1.6)
    f.save(name)

f = Fig(420, 176)                                               # the same 12 cubes, two boxes: 12 long, and 2 rows of 6
for i in range(12):
    f.rect(18 + 32 * i, 22, 32, 32, C.peach, C.ink, 1.2)
for i in range(6):
    for j in range(2):
        f.rect(18 + 32 * i, 84 + 32 * j, 32, 32, C.mint, C.ink, 1.2)
f.text(210, 74, 'A', 20, True).text(114, 170, 'B', 20, True)
f.save('ch13-two-mats.svg')


# ---------- The Wrong Unit
def cube_box(f, x, y, s, a, b, c, dx, dy, front=C.mint):
    """a wide, b deep, c tall, built from cubes; (x, y) is the front bottom left corner."""
    for k in range(c):
        for i in range(a):
            f.rect(x + s * i, y - s * (k + 1), s, s, front, C.ink, 1.1)
    for j in range(b):
        for i in range(a):
            p, q = x + s * i + dx * j, y - c * s - dy * j
            f.poly([(p, q), (p + s, q), (p + s + dx, q - dy), (p + dx, q - dy)], C.white, C.ink, 1.1)
        for k in range(c):
            p, q = x + a * s + dx * j, y - s * k - dy * j
            f.poly([(p, q), (p + dx, q - dy), (p + dx, q - dy - s), (p, q - s)], C.light, C.ink, 1.1)


f = Fig(420, 158)
for j, (k, t, fill) in enumerate(((2, '2 yards', C.peach), (6, '6 feet', C.mint), (72, '72 inches', GOLD))):
    f.text(20, 34 + 50 * j, t, 19, True, 'start').bar(130, 14 + 50 * j, 270, 30, k, k, fill)
f.save('ch13-opposite.svg')

f = Fig(420, 214)
f.grid(26, 26, 3, 3, 46, C.mint, {(0, 2)})
f.text(95, 18, '1 yard = 3 feet', 17).text(95, 190, '1 square yard', 18, True).text(49, 146, '1 ft²', 15, True)
cube_box(f, 236, 164, 38, 3, 3, 3, 14, 11)
f.text(312, 190, '1 cubic yard', 18, True)
f.save('ch13-square-cubic.svg')

SHADE = {(i, j) for i in range(6) for j in range(3)} - {(5, 0), (4, 0), (5, 1)}
f = Fig(420, 190)
f.grid(36, 14, 6, 3, 50, C.peach, SHADE)
f.rect(36, 14, 150, 150, 'none', C.ink, 2.6).rect(186, 14, 150, 150, 'none', C.ink, 2.6)
f.text(111, 185, '1 yd', 17, True).text(261, 185, '1 yd', 17, True).text(370, 95, '1 yd', 17, True)
f.save('ch13-stage.svg')


# ---------- Clocks and Coins
def timeline(name, start, stops, jumps, labels, tint=C.teal, w=420, h=128, below=None):
    """start and stops in minutes or cents; jumps drawn to scale between neighbors, labels above, stop names below."""
    f = Fig(w, h)
    lo, hi = min(stops), max(stops)
    X = lambda v: 42 + (w - 84) * (v - lo) / (hi - lo)
    y = h - 40
    f.line(12, y, w - 12, y)
    for v in stops:
        f.line(X(v), y - 7, X(v), y + 7)
    for i, (a, b) in enumerate(jumps):
        f.arc_arrow(X(a), X(b), y - 3, min(46, 14 + abs(X(b) - X(a)) * .3), None, tint)
        f.text((X(a) + X(b)) / 2, y - 3 - min(46, 14 + abs(X(b) - X(a)) * .3) - 8, labels[i], 17, True, color=tint)
    for v, t in zip(stops, below):
        f.text(X(v), y + 28, t, 17, True)
    f.save(name)


M = lambda hh, mm: 60 * hh + mm
timeline('ch13-flight.svg', M(6, 10), [M(3, 20), M(3, 55), M(4, 40), M(6, 10)], [(M(6, 10), M(4, 40)), (M(4, 40), M(3, 55)), (M(3, 55), M(3, 20))],
         ['1 h 30 min', '45 min', '35 min'], below=['3:20', '3:55', '4:40', '6:10'])
timeline('ch13-class-time.svg', 0, [M(9, 20), M(10, 0), M(13, 0), M(13, 35)], [(M(9, 20), M(10, 0)), (M(10, 0), M(13, 0)), (M(13, 0), M(13, 35))],
         ['40 min', '3 h', '35 min'], below=['9:20', '10:00', '1:00', '1:35'])
CLOCKS = [(1, 52), (4, 7)]
f = Fig(420, 196)
for k, (hh, mm) in enumerate(CLOCKS):
    clock(f, 105 + 210 * k, 86, 78, hh, mm, 18)
    f.text(105 + 210 * k, 188, ('start', 'end')[k], 18, True)
f.save('ch13-two-clocks.svg')

ZONES = (('Pacific', '9:00'), ('Mountain', '10:00'), ('Central', '11:00'), ('Eastern', '12:00'))
f = Fig(420, 128)
for k, (z, t) in enumerate(ZONES):
    f.rect(6 + 102 * k, 10, 102, 74, (C.mint, C.white, C.peach, C.white)[k], C.ink, 1.3).text(57 + 102 * k, 36, z, 18, True).text(57 + 102 * k, 66, t, 20)
f.arrow(330, 104, 90, 104).text(210, 124, 'going west: 1 hour earlier each time', 16)
f.save('ch13-zones.svg')


# ---------- How Close?
TABLE = [151.7, 151.9, 152.0, 152.0, 152.1, 152.1, 152.1, 152.2, 152.4, 152.6]
f = Fig(420, 130)
X = lambda v: 30 + 360 * (v - 151.5) / 1.5
f.line(18, 88, 402, 88)
for i in range(16):
    v = 151.5 + i / 10
    f.line(X(v), 88, X(v), 88 + (10 if i % 5 == 0 else 6))
    if i % 5 == 0:
        f.text(X(v), 118, f'{v:.1f}', 17)
seen = {}
for v in TABLE:
    seen[v] = seen.get(v, 0) + 1
    f.circle(round(X(v), 2), 76 - 22 * (seen[v] - 1), 8.5, C.peach, C.orange, 1.6)
f.save('ch13-ten-people.svg')

PROMISE = (('7', 6.5, 7.5), ('7.0', 6.95, 7.05))
f = Fig(420, 190)
X = lambda v: 40 + 340 * (v - 6) / 2
for k, (t, a, b) in enumerate(PROMISE):
    y = 56 + 86 * k
    f.rect(round(X(a), 2), y - 30, round(X(b) - X(a), 2), 30, C.mint if k == 0 else C.peach, C.ink, 1.3)
    f.line(24, y, 396, y)
    for i in range(21):
        f.line(X(6 + i / 10), y, X(6 + i / 10), y + (12 if i % 10 == 0 else 9 if i % 5 == 0 else 5), C.ink, 1.6 if i % 10 == 0 else 1)
    for v in (6, 7, 8):
        f.text(X(v), y + 31, v, 17)
    f.text(36, y - 12, f'“{t}”', 20, True, 'start')
f.save('ch13-promise.svg')

f = Fig(420, 262)
x0, y0, u = 40, 224, 46
f.rect(x0, y0 - 4.5 * u, 7.5 * u, 4.5 * u, C.peach, C.orange, 1.6)
f.rect(x0, y0 - 4 * u, 7 * u, 4 * u, C.mint, C.ink, 1.6, dash='5 4')
f.rect(x0, y0 - 3.5 * u, 6.5 * u, 3.5 * u, C.white, C.teal, 1.6)
f.text(x0 + 3.25 * u, y0 - 1.9 * u, 'smallest it could be', 18, True).text(x0 + 3.25 * u, y0 - 1.3 * u, '6.5 by 3.5', 18)
f.text(x0 + 3.75 * u, y0 + 26, 'largest it could be: 7.5 by 4.5', 18, True)
f.save('ch13-rectangle-range.svg')

TWO = 4.7                                                     # one strip, two rulers
f = Fig(420, 196)
for k, sub in enumerate((1, 4)):
    X = ruler(f, 30, 38 + 96 * k, 60, 0, 6, sub, 48, 19)
    f.rect(30, 12 + 96 * k, TWO * 60, 24, C.peach, C.orange, 1.6)
f.save('ch13-two-rulers.svg')


# ---------- Boss Level: Dig Here
HEELS = (8, 38)                                                # backs of the two boot prints, in inches on a tape that starts at 7
f = Fig(420, 140)
X = ruler(f, 26, 78, 368 / 35, 7, 42, 1, 50, 19, broken=True, pad=16, numbers={10, 15, 20, 25, 30, 35, 40})
for k, v in enumerate(HEELS):
    x, s, y = X(v), 1 if k == 0 else 1, 14
    w = 11 * 368 / 35 if k == 0 else 26
    if k == 0:
        f.path(f'M{x + 10} {y}h22q6 0 10 5q18 -8 40 -4q34 8 26 24q-4 13 -30 13q-20 0 -34 -6q-6 5 -12 5h-22q-10 0 -10 -10v-17q0 -10 10 -10Z', C.light, C.ink, 1.6)
    else:
        f.path(f'M{x + 10} {y}h22q8 0 14 5v29q-8 5 -14 3h-22q-10 0 -10 -10v-17q0 -10 10 -10Z', C.light, C.ink, 1.6)
    f.line(x, y + 4, x, 78, C.orange, 1.6, '4 3')
f.save('ch13-pace.svg')

f = Fig(420, 278)
k = 3                                                         # pixels to a foot
cx, cy = 68, 222                                              # the corner of the school
f.rect(cx - 60, cy, 60, 40, C.light, C.ink, 1.6).text(cx - 30, cy + 26, 'school', 17)
f.line(cx, cy, cx + 100 * k, cy, C.teal, 2.2, '7 5')
f.arrow(cx + 100 * k, cy, cx + 100 * k, cy - 60 * k + 12)
f.circle(cx, cy, 5, C.ink)
f.text(cx + 60 * k, cy + 26, '40 paces east', 18, True, color=C.teal).text(cx + 100 * k - 12, cy - 28 * k, '24 paces north', 18, True, 'end', C.teal)
f.path(f'M{cx + 100 * k - 8} {cy - 60 * k - 8}l16 16m0 -16l-16 16', 'none', C.orange, 4)
f.text(cx + 100 * k - 18, cy - 60 * k + 6, 'dig here', 18, True, 'end')
f.save('ch13-dig-map.svg')

f = Fig(420, 300)
u = 8.2
X, Y = (lambda x: 46 + (x - 1180) * u), (lambda y: 214 - (y - 708) * u)
f.rect(X(1180), Y(732), 40 * u, 24 * u, C.white, C.ink, 1.5, dash='6 4')
f.line(X(1180), Y(708), X(1220), Y(732), C.orange, 3.2)
a, b = 3000 / 100.5, 3000 / 99.5
f.line(X(40 * a), Y(24 * a), X(40 * b), Y(24 * b), C.teal, 9)
f.text(X(1200), 240, '1180 to 1220 inches east', 17).text(X(1180) + 8, Y(732) + 24, '708 to 732 inches north', 17, anchor='start')
f.line(40, 262, 70, 262, C.orange, 3.2).text(78, 268, 'pace from 29.5 to 30.5 inches', 17, anchor='start')
f.line(40, 286, 70, 286, C.teal, 9).text(78, 292, 'after the 100-pace clue', 17, anchor='start')
f.save('ch13-dig-line.svg')
