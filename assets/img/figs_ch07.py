"""Pictures for Chapter 7, Ratios and Percents.   python assets/img/figs_ch07.py"""
from figkit import Fig, C

OUT = {}
YEL, RED = (255, 217, 20), (206, 26, 38)


def fig(name, w, h):
    f = Fig(w, h)
    OUT[name] = f
    return f


def shade(r, y):
    """The color of a mix, from the fraction that's red. Same rule as the interactive."""
    t = r / (r + y)
    return '#' + ''.join(f'{round(a + (b - a) * t):02X}' for a, b in zip(YEL, RED))


R_FILL, Y_FILL = '#E88C92', '#FFE88A'            # pale enough for black letters


def units(f, x, y, letters, u=36, h=30, size=17):
    """A row of boxes with a letter in each: R for red, Y for yellow (or any other letters)."""
    for i, t in enumerate(letters):
        f.rect(x + i * u, y, u, h, {'R': R_FILL, 'Y': Y_FILL, 'T': C.mint, 'G': C.light}.get(t, C.white)).text(x + (i + .5) * u, y + h / 2 + size * .36, t, size, True)
    return f


def brace(f, x0, x1, y, t, below=True, size=17, color=C.gray):
    d = 7 if below else -7
    f.path(f'M{x0 + 2} {y}V{y + d}H{x1 - 2}V{y}', stroke=color)
    return f.text((x0 + x1) / 2, y + (d + 18 if below else d - 6), t, size, color=color)


# ---------- Every Shade of Orange
f = fig('ch07-parts', 420, 134)
units(f, 60, 36, 'RRYYY', 60, 36, 19)
brace(f, 60, 180, 32, '2 parts red', False)
brace(f, 180, 360, 32, '3 parts yellow', False)
brace(f, 60, 360, 78, '5 parts in all')

f = fig('ch07-tub', 420, 232)
for j in range(3):
    units(f, 20, 10 + 42 * j, 'RRYYY', 28, 30, 16)
f.arrow(172, 68, 206, 68)
for i, t in enumerate('RRRRRR' + 'YYYYYYYYY'):
    c, r = (i % 3, i // 3)
    f.rect(226 + c * 34, 12 + r * 28, 34, 28, R_FILL if t == 'R' else Y_FILL).text(243 + c * 34, 32 + r * 28, t, 16, True)
f.rect(226, 12, 102, 140, 'none', C.ink, 3)
f.text(90, 180, '3 cups, each 2 to 3', 17).text(277, 180, 'one tub', 17).text(277, 203, '6 red to 9 yellow', 17, True)

f = fig('ch07-map', 420, 392)
X, Y = lambda v: 60 + 32.5 * v, lambda v: 336 - 29 * v
for i in range(11):
    f.line(X(i), Y(0), X(i), Y(11), C.light, 1)
    f.text(X(i), Y(0) + 22, i, 17, color=C.gray)
for i in range(12):
    f.line(X(0), Y(i), X(10), Y(i), C.light, 1)
    if i % 2 == 0 and i:
        f.text(X(0) - 10, Y(i) + 6, i, 17, False, 'end', C.gray)
f.line(X(0), Y(0), X(22 / 3), Y(11), C.ink, 2.4).line(X(0), Y(0), X(10), Y(10), C.gray, 1.8, '6 5')
for a, b in ((2, 3), (4, 6), (6, 9)):
    f.circle(X(a), Y(b), 11, shade(a, b), C.ink, 1.8)
for a, b in ((6, 8), (8, 10)):
    f.rect(X(a) - 9, Y(b) - 9, 18, 18, shade(a, b), C.ink, 1.8)
f.arrow(X(4) + 9, Y(6) - 8, X(6) - 9, Y(8) + 9).arrow(X(6) + 9, Y(8) - 8, X(8) - 9, Y(10) + 9)
f.text(X(3.75), Y(9.6), '2 to 3', 19, True).text(X(8.8), Y(7.1), '1 to 1', 19, True, color=C.gray)
f.rect(X(6.15) - 32, Y(6.5) - 15, 64, 20, C.white, 'none').text(X(6.15), Y(6.5), '+2, +2', 17, True, color=C.teal)
f.text(X(5), 384, 'capfuls of red', 18, True)
f.add(f'<text transform="translate(18 {Y(5.5)}) rotate(-90)" font-size="18" text-anchor="middle" font-weight="700" fill="{C.ink}">capfuls of yellow</text>')

f = fig('ch07-jugs', 420, 300)
for k, (name, parts, reds, x) in enumerate((('Jug A', 3, 1, 14), ('Jug B', 4, 3, 226))):
    f.text(x + 90, 20, f'{name}: {reds} to {parts - reds}', 18, True)
    for row, n in ((0, parts), (1, 12)):
        y0, H = 34 , 216
        x0 = x + 98 * row
        for i in range(n):                                # yellow on top, red at the bottom
            red = i >= n - reds * n // parts
            f.rect(x0, y0 + H * i / n, 82, H / n, R_FILL if red else Y_FILL).text(x0 + 41, y0 + H * (i + .5) / n + 5.5, 'R' if red else 'Y', 16, True)
        f.rect(x0, y0, 82, H, 'none', C.ink, 2.6)
    f.text(x + 41, 272, f'{parts} parts', 17).text(x + 139, 272, '12 cups', 17)
f.text(210, 294, 'The same two jugs, cut two ways', 17, color=C.gray)

f = fig('ch07-beads', 420, 92)
for i, t in enumerate('TTTGGTTTGG'):
    f.circle(28 + 40.4 * i, 46, 18, C.mint if t == 'T' else C.light, C.ink, 1.6).text(28 + 40.4 * i, 52, t, 17, True)
f.line(2, 46, 10, 46, C.gray, 2).line(410, 46, 418, 46, C.gray, 2)

# ---------- The Better Buy
def double(f, y, top, bot, x0=34, x1=386, gap=50, size=17, marks=(), names=('', '')):
    """A double number line. top and bot are lists of (value, label); both start at 0 and end at the same place."""
    for k, (row, yy) in enumerate(((top, y), (bot, y + gap))):
        end = row[-1][0]
        f.line(x0, yy, x1 + 12, yy).path(f'M{x1 + 6} {yy - 4}L{x1 + 12} {yy}L{x1 + 6} {yy + 4}')
        for v, t in row:
            x = x0 + (x1 - x0) * v / end
            f.line(x, yy - 6, x, yy + 6)
            f.text(x, yy - 13 if k == 0 else yy + 24, t, size, (k, v) in marks)
        f.text(x0 - 14, yy - 36 if k == 0 else yy + 48, names[k], size, True, 'start', C.gray)
    return f


f = fig('ch07-coffee-line', 420, 176)
double(f, 58, [(4 * i, str(4 * i)) for i in range(7)], [(.8 * i, f'${.8 * i:.2f}'.replace('$0.00', '$0')) for i in range(7)], x0=30, x1=380, names=('ounces', 'dollars'), size=16)
for v in (4, 16, 24):
    x = 30 + 350 * v / 24
    f.line(x, 66, x, 100, C.teal, 2.4, None if v == 16 else '5 4')

f = fig('ch07-two-rates', 420, 214)
double(f, 50, [(0, '0'), (1, '1'), (5, '5'), (10, '10')], [(0, '$0'), (.2, '20¢'), (1, '$1'), (2, '$2')], names=('ounces', 'dollars'))
for v in (1, 5):
    x = 34 + 352 * v / 10
    f.line(x, 58, x, 92, C.teal, 3)
f.text(34 + 35.2, 178, '1 ounce', 17, True, color=C.teal).text(34 + 35.2, 199, 'costs 20¢', 17, color=C.teal)
f.text(34 + 176, 178, '1 dollar', 17, True, color=C.teal).text(34 + 176, 199, 'buys 5 ounces', 17, color=C.teal)

f = fig('ch07-stickers', 420, 210)
for k, (nm, deals, per, price, col) in enumerate((('Shop A', 7, 7, 4, C.peach), ('Shop B', 4, 12, 7, C.mint))):
    y = 34 + 92 * k
    f.text(6, y - 10, f'{nm}: {deals} packs of {per}', 17, True, 'start')
    w = 392 / deals
    for i in range(deals):
        f.rect(8 + i * w, y, w - 3, 38, col).text(8 + i * w + (w - 3) / 2, y + 25, f'${price}', 17, True)
    f.text(414, y - 10, f'{deals * per} stickers', 17, False, 'end')
f.text(210, 200, 'Both rows cost $28', 17, True, color=C.gray)

f = fig('ch07-trip-line', 420, 152)
double(f, 52, [(0, '0'), (15, '15'), (30, ''), (45, '45'), (60, ''), (75, '?')], [(0, '0'), (8, ''), (16, ''), (24, '24'), (32, '?'), (40, '')], names=('pages', 'minutes'))

# ---------- A Sale on a Sale
def cut(f, x, y, w, h, parts, off, step=8):
    """A bar in equal parts, with the last `off` of them crossed out."""
    f.bar(x, y, w, h, parts, parts - off)
    u = w / parts
    for i in range(parts - off, parts):
        f.line(x + i * u + 4, y + h - 4, x + (i + 1) * u - 4, y + 4, C.gray, 1.6)
    return f


f = fig('ch07-stack', 420, 206)
W = 320
f.text(8, 20, 'Start: $80', 17, True, 'start')
cut(f, 8, 28, W, 30, 10, 3)
f.text(8 + W + 8, 49, '30% off', 17, False, 'start', C.gray)
f.line(8 + .7 * W, 58, 8 + .7 * W, 112, C.gray, 1.4, '4 4')
f.text(8, 104, 'New whole: $56', 17, True, 'start')
cut(f, 8, 112, .7 * W, 30, 5, 1)
f.text(8 + .7 * W + 8, 133, '20% off', 17, False, 'start', C.gray)
f.line(8 + .56 * W, 142, 8 + .56 * W, 172, C.gray, 1.4, '4 4')
f.rect(8, 172, .56 * W, 28, C.peach, C.ink, 1.4).text(8 + .28 * W, 192, '$44.80', 17, True)
f.text(8 + .56 * W + 8, 192, '56% of $80', 17, False, 'start', C.gray)

f = fig('ch07-whole', 420, 130)
cut(f, 10, 44, 400, 38, 10, 3)
for i in range(7):
    f.text(30 + 40 * i, 69, '$6', 17, True)
brace(f, 10, 290, 40, '70% is $42', False, 18)
brace(f, 290, 410, 40, '30% off', False, 18)
brace(f, 10, 410, 86, '100% is ?', True, 18)

f = fig('ch07-up-down', 420, 206)
u = 56
for k, (n, lab, note) in enumerate(((5, '$50', 'up 20%: add 1 of these 5 parts'), (6, '$60', 'down 20%: take 1 of 5'))):
    y = 28 + 92 * k
    f.text(8, y - 8, f'{lab}, {note}', 17, False, 'start')
    if k == 0:
        for i in range(5):
            f.rect(8 + i * u, y, u, 32, C.peach).text(8 + (i + .5) * u, y + 22, '$10', 17)
        f.rect(8 + 5 * u, y, u, 32, C.mint, C.teal, 1.8).text(8 + 5.5 * u, y + 22, '+$10', 17, True, color=C.teal)
    else:
        cut(f, 8, y, 6 * u, 32, 5, 1)
        for i in range(4):
            f.text(8 + (i + .5) * 6 * u / 5, y + 22, '$12', 17)
        f.rect(318 - 23, y + 7, 46, 19, C.white, 'none').text(319, y + 22, '\u2212$12', 17, True)
f.line(8 + 5 * u, 60, 8 + 5 * u, 172, C.gray, 1.5, '4 4')
f.text(8, 188, 'It ends at $48.', 18, True, 'start').text(8 + 5 * u, 188, '$50', 17, False, 'middle', C.gray)

f = fig('ch07-points', 420, 150)
for k, (nm, a) in enumerate((('Fall', 4), ('Spring', 5))):
    y = 14 + 58 * k
    f.text(4, y + 23, nm, 18, True, 'start')
    f.bar(68, y, 340, 34, 10, a)
f.arrow(68 + 136, 48, 68 + 136, 70).text(68 + 119, 66, '40%', 17, True, 'end').text(68 + 170, 128, '50%', 17, True)
f.text(4, 146, 'Each box is 10% of the club', 17, False, 'start', C.gray)

f = fig('ch07-strip-read', 420, 100)
f.bar(10, 34, 400, 36, 5, 3)
f.text(10, 92, '0%', 17, anchor='start').text(250, 92, '60%', 17).text(410, 92, '100%', 17, anchor='end')
f.text(10, 24, '0', 17, anchor='start').text(250, 24, '45 songs', 17, True).text(410, 24, '? songs', 17, True, 'end')

# ---------- Proportional or Not?
f = fig('ch07-three-stories', 420, 330)
u = 21.5                                      # one minute
for k, (t, bars) in enumerate((('One at a time', [(0, 6, 'A'), (6, 6, 'B'), (12, 6, 'C')]), ('All at once', [(0, 6, 'A'), (0, 6, 'B'), (0, 6, 'C')]), ('Splitting one level', [(0, 2, 'A'), (0, 2, 'B'), (0, 2, 'C')]))):
    y = (28, 106, 216)[k]
    f.text(12, y - 8, t, 18, True, 'start')
    for i, (a, w, n) in enumerate(bars):
        yy = y if k == 0 else y + 25 * i
        f.rect(12 + a * u, yy, w * u, 23, (C.peach, C.mint, C.light)[i]).text(12 + (a + w / 2) * u, yy + 17, n, 17, True)
    end = max(a + w for a, w, n in bars)
    yb = y + (23 if k == 0 else 73)
    f.text(12 + end * u + (0 if k == 0 else 10), y + (-8 if k == 0 else 42), f'{end} minutes', 18, True, 'end' if k == 0 else 'start', C.teal)
f.line(12, 300, 12 + 18 * u, 300)
for m in range(0, 19, 2):
    f.line(12 + m * u, 295, 12 + m * u, 305).text(12 + m * u, 324, m, 16, color=C.gray)


def axes(f, X0, Y0, W, H, mx, my, sx, sy, xl, yl, size=16):
    PX, PY = (lambda v: X0 + W * v / mx), (lambda v: Y0 - H * v / my)
    for v in range(0, mx + 1, sx):
        f.line(PX(v), Y0, PX(v), Y0 - H, C.light, 1).text(PX(v), Y0 + 20, v, size, color=C.gray)
    for v in range(sy, my + 1, sy):
        f.line(X0, PY(v), X0 + W, PY(v), C.light, 1).text(X0 - 7, PY(v) + 5, v, size, False, 'end', C.gray)
    f.line(X0, Y0, X0 + W, Y0, C.ink, 1.8).line(X0, Y0, X0, Y0 - H, C.ink, 1.8)
    f.text(X0 + W / 2, Y0 + 42, xl, size + 1, True).text(X0 - 24, Y0 - H - 17, yl, size + 1, True, 'start')
    return PX, PY


f = fig('ch07-two-lines', 420, 262)
for X0, nm, k, b, xl in ((36, 'Thrift store', 3, 0, 'pounds'), (252, 'Ride', 2, 4, 'miles')):
    PX, PY = axes(f, X0, 208, 156, 156, 5, 15, 1, 5, xl, 'dollars')
    for i in range(4):
        f.poly([(PX(i), PY(b + k * i)), (PX(i + 1), PY(b + k * i)), (PX(i + 1), PY(b + k * i + k))], C.peach, C.orange, 1)
    f.line(PX(0), PY(b), PX(5), PY(b + 5 * k), C.ink, 2.6)
    f.circle(PX(0), PY(b), 5.5, C.teal, C.white, 1.2)
    f.text(X0 + 78, 18, nm, 18, True)

f = fig('ch07-inverse', 420, 300)
PX, PY = axes(f, 44, 246, 350, 208, 12, 7, 2, 1, 'people', 'hours', 17)
f.rect(PX(0), PY(6), PX(2) - PX(0), PY(0) - PY(6), C.mint, C.teal, 2, op=.75).rect(PX(0), PY(3), PX(4) - PX(0), PY(0) - PY(3), C.peach, C.orange, 2, op=.7)
f.poly([(PX(12 / 7 + i * (12 - 12 / 7) / 90), PY(12 / (12 / 7 + i * (12 - 12 / 7) / 90))) for i in range(91)], close=False, stroke=C.ink, sw=2.6)
for x, y in ((2, 6), (3, 4), (4, 3), (6, 2), (12, 1)):
    f.circle(PX(x), PY(y), 5.5, C.teal, C.white, 1.2)
f.text(PX(2) + 12, PY(6) + 2, '2 people, 6 hours', 17, True, 'start').text(PX(4) + 14, PY(3) - 4, '4 people, 3 hours', 17, True, 'start')

f = fig('ch07-abc', 420, 262)
PX, PY = axes(f, 44, 208, 350, 170, 8, 12, 2, 4, 'x', 'y', 17)
f.line(PX(0), PY(0), PX(8), PY(12), C.ink, 2.8).line(PX(0), PY(3), PX(8), PY(9), C.teal, 2.8, '9 5')
f.poly([(PX(i / 10), PY(12 * (i / 80) ** 2)) for i in range(81)], close=False, stroke=C.orange, sw=2.8, dash='2 5')
f.text(PX(6.1), PY(10.4), 'A', 20, True).text(PX(1), PY(4.6), 'B', 20, True, color=C.teal).text(PX(5.6), PY(4.1), 'C', 20, True, color=C.orange)

# ---------- Boss Level
f = fig('ch07-buckets', 420, 230)
for x, nm, cups, rat in ((24, 'Bucket P', 12, '1 red to 2 yellow'), (232, 'Bucket Q', 8, '5 red to 3 yellow')):
    h = 11 * cups
    f.poly([(x, 40), (x + 18, 180), (x + 142, 180), (x + 160, 40)], C.white, C.ink, 2.4)
    top = 180 - h
    e = 18 * (180 - top) / 140
    f.poly([(x + 18 - e, top), (x + 18, 180), (x + 142, 180), (x + 142 + e, top)], C.peach, C.ink, 1.6)
    f.text(x + 80, 28, nm, 19, True).text(x + 80, 180 - h / 2 + 6, f'{cups} cups', 19, True).text(x + 80, 208, rat, 17)

f = fig('ch07-price', 420, 118)
f.bar(10, 40, 400, 40, 5, 3)
for i in range(3):
    f.text(50 + 80 * i, 66, 'cost', 17)
for i in (3, 4):
    f.text(50 + 80 * i, 66, 'pantry', 17, True)
brace(f, 10, 250, 36, '60% is $12', False, 18)
brace(f, 250, 410, 36, '40%', False, 18)
f.text(210, 106, 'the whole price', 18, color=C.gray)

f = fig('ch07-savings', 420, 270)
PX, PY = axes(f, 52, 214, 340, 170, 6, 160, 1, 40, 'weeks', 'dollars', 17)
f.line(PX(0), PY(0), PX(6), PY(150), C.ink, 2.8).line(PX(0), PY(40), PX(6), PY(130), C.teal, 2.8, '9 5')
f.text(PX(5.2), PY(143), 'Kai', 19, True).text(PX(.8), PY(68), 'Lou', 19, True, color=C.teal)

if __name__ == '__main__':
    for name, f in OUT.items():
        f.save(name + '.svg')
    print(len(OUT), 'pictures saved')
