"""Pictures for Chapter 5, Fractions.   python assets/img/figs_ch05.py"""
import math
from figkit import Fig, C

OUT = {}


def fig(name, w, h):
    f = Fig(w, h)
    OUT[name] = f
    return f


def shots(f, x, y, made, total, u=22, h=24, fill=C.bright):
    for i in range(total):
        f.rect(x + i * u, y, u, h, fill if i < made else C.white, C.ink, 1.2)


# ---------- The Better Shooter
f = fig('ch05-records', 420, 196)
for j, (name, a, b, tot, col) in enumerate((('Nia', (1, 5), (6, 8), 7, C.bright), ('Theo', (2, 8), (4, 5), 6, C.mint))):
    y = 34 + 88 * j
    f.text(8, y + 19, name, 19, True, 'start')
    x2 = 62 + a[1] * 22 + 16
    shots(f, 62, y, *a, fill=col)
    shots(f, x2, y, *b, fill=col)
    f.text(62 + a[1] * 11, y - 9, 'Week 1', 17, color=C.gray).text(x2 + b[1] * 11, y - 9, 'Week 2', 17, color=C.gray)
    f.frac(394, y + 12, tot, 13, 20)
    for x, r in ((62 + a[1] * 11, a), (x2 + b[1] * 11, b)):
        f.text(x, y + 45, f'{r[0]} of {r[1]}', 17)

f = fig('ch05-six-eighths', 420, 150)
f.bar(20, 40, 380, 46, 8, 6)
f.path('M20 32V26H400V32', stroke=C.gray).text(210, 19, 'the whole: 8 shots', 18, color=C.gray)
for i in range(6):
    f.frac(43.75 + 47.5 * i, 63, 1, 8, 17)
f.path('M20 94V101H305V94', stroke=C.teal, sw=2).text(162, 124, '6 copies of 1/8', 18, True, color=C.teal)

f = fig('ch05-fair-parts', 420, 176)
S = 124
f.rect(8, 8, S, S, C.white).poly([(8, 8), (8 + S, 8), (8, 8 + S)], C.peach).line(8 + S / 2, 8 + S / 2, 8 + S, 8 + S).line(8 + S, 8, 8, 8 + S)
f.rect(8, 8, S, S)
# B: a square cut into four parts of equal area, not all the same shape
x0 = 148
f.rect(x0, 8, S, S, C.white).rect(x0, 8, S / 2, S / 2, C.peach).rect(x0 + S / 2, 8, S / 2, S / 2)
f.rect(x0, 8 + S / 2, S, S / 4).rect(x0, 8 + 3 * S / 4, S, S / 4)
x0 = 288
f.rect(x0, 8, S, S, C.white).rect(x0, 8, S * .16, S, C.peach).line(x0 + S * .5, 8, x0 + S * .5, 8 + S).line(x0 + S * .84, 8, x0 + S * .84, 8 + S)
for x, t in ((70, 'A'), (210, 'B'), (350, 'C')):
    f.text(x, 162, t, 20, True)


def pans(f, y, s=112, shade=6):
    k = 0
    for p in range(3):
        for i in range(4):
            x = 16 + p * (s + 26) + (i % 2) * s / 2
            f.rect(x, y + (i // 2) * s / 2, s / 2, s / 2, C.peach if k < shade else C.white, C.ink, 1.2)
            k += 1
        f.rect(16 + p * (s + 26), y, s, s, 'none', C.ink, 3)


f = fig('ch05-which-whole', 420, 132)
pans(f, 10)

f = fig('ch05-line-seven', 420, 118)
f.numberline(26, 394, 66, [(i / 8, None) for i in range(9)], size=18)
for i, t in ((0, '0'), (4, '1'), (8, '2')):
    f.line(26 + 46 * i, 56, 26 + 46 * i, 76, sw=2.6).text(26 + 46 * i, 100, t, 20, True)
for i in range(7):
    f.arc_arrow(26 + 46 * i, 26 + 46 * (i + 1), 60, 15, sw=1.8)
f.circle(26 + 46 * 7, 66, 6, C.orange).label(26 + 46 * 7, 78, (7, 4), 18)

f = fig('ch05-share', 420, 226)
for j in range(3):
    y = 10 + 56 * j
    f.text(8, y + 27, j + 1, 19, True, 'start', C.gray)
    for i, (who, col) in enumerate((('A', C.peach), ('B', C.white), ('C', C.mint), ('D', C.light))):
        f.rect(34 + 94 * i, y, 94, 40, col).text(81 + 94 * i, y + 27, who, 20, True)
f.text(34, 200, 'A gets 3 copies of', 19, anchor='start').frac(210, 194, 1, 4, 19).text(230, 200, 'of a sandwich.', 19, anchor='start')

f = fig('ch05-rosa-line', 420, 96)
f.numberline(30, 390, 34, [(0, '0'), (.25, None), (.5, None), (.75, None), (1, '1')], arrows=False, size=20, tick=9)
f.circle(300, 34, 7, C.orange)
f.text(300, 78, '?', 24, True, color=C.orange)

f = fig('ch05-read-parts', 300, 196)
f.rect(10, 10, 280, 176).rect(10, 10, 140, 176, C.peach).rect(150, 10, 140, 88).rect(150, 98, 70, 88, C.mint).rect(220, 98, 70, 88)
for x, y, t in ((80, 106, 'A'), (220, 62, 'B'), (185, 150, 'C'), (255, 150, 'D')):
    f.text(x, y, t, 24, True)

# ---------- Fold It
f = fig('ch05-split', 420, 190)
for j, (a, b) in enumerate(((2, 3), (4, 6), (8, 12))):
    y = 10 + 60 * j
    f.bar(14, y, 330, 44, b, a).frac(384, y + 22, a, b, 20)
f.line(234, 4, 234, 184, C.orange, 3, '8 5')

f = fig('ch05-group', 420, 196)
f.bar(14, 14, 330, 44, 24, 18).frac(384, 36, 18, 24, 20)
for i in range(4):
    x = 14 + 82.5 * i
    f.path(f'M{x + 3} 66V74H{x + 79.5}V66', stroke=C.teal, sw=2).text(x + 41, 95, '6 pieces', 16, color=C.teal)
f.bar(14, 112, 330, 44, 4, 3).frac(384, 134, 3, 4, 20)
f.text(179, 182, '3 of the 4 groups are shaded', 18)

f = fig('ch05-common', 420, 252)
for j, (a, b, col) in enumerate(((2, 3, C.peach), (8, 12, C.peach), (3, 4, C.mint), (9, 12, C.mint))):
    y = 10 + 56 * j + (14 if j > 1 else 0)
    f.bar(14, y, 330, 40, b, a, col).frac(384, y + 20, a, b, 20)

f = fig('ch05-add-two', 420, 136)
for j, (a, b, col) in enumerate(((3, 4, C.peach), (5, 6, C.mint))):
    y = 10 + 62 * j
    f.bar(14, y, 330, 46, b, a, col).frac(384, y + 23, a, b, 20)
    f.text(14 + 330 * (a + .5) / b, y + 30, 'gap', 17, True, color=C.gray)

f = fig('ch05-panes', 300, 204)
f.grid(12, 10, 6, 4, 46, C.peach, shaded={(i, j) for i in range(4) for j in range(4)}, stroke=C.ink, sw=1.3)

f = fig('ch05-creases', 420, 266)
for j in range(4):
    n = 2 ** (j + 1)
    y = 8 + 68 * j
    f.rect(10, y, 400, 26, C.white, C.ink, 1.6)
    for i in range(1, n):
        x = 10 + 400 * i / n
        f.line(x, y, x, y + 26, C.orange if i % 2 else C.gray, 2.6 if i % 2 else 1.2, None if i % 2 else '3 3')
    if n < 16:
        for i in range(1, n, 2):
            f.frac(10 + 400 * i / n, y + 46, i, n, 17)
    else:
        for i in range(1, n, 2):
            f.text(10 + 400 * i / n, y + 48, i, 18)

# ---------- Always One Between
for name, rows in (('ch05-same-count', ((3, 7, C.peach), (3, 8, C.mint))), ('ch05-gaps', ((7, 8, C.peach), (8, 9, C.mint)))):
    f = fig(name, 420, 128)
    for j, (a, b, col) in enumerate(rows):
        y = 8 + 60 * j
        f.bar(14, y, 330, 46, b, a, col).frac(384, y + 23, a, b, 20)

f = fig('ch05-room', 420, 236)
for y, d, lo, n in ((46, 63, 27, 1), (166, 126, 54, 2)):
    f.line(20, y, 400, y, sw=2)
    for i in range(n + 1):
        x = 70 + 280 * i / n
        mid = n == 2 and i == 1
        f.circle(x, y, 7, C.bright if mid else C.white, C.ink, 2).frac(x, y + 36, lo + i, d, 19, C.orange if mid else C.ink)
f.text(210, 28, 'no room yet', 18, color=C.gray).text(210, 146, 'split every piece in 2', 18, color=C.gray)
f.line(70, 108, 70, 148, C.gray, 1.6, '5 5').line(350, 108, 350, 148, C.gray, 1.6, '5 5')

TREE = [[(0, 1), (1, 1)]]
for _ in range(4):
    r = TREE[-1]
    TREE.append([q for a, b in zip(r, r[1:]) for q in (a, (a[0] + b[0], a[1] + b[1]))] + [r[-1]])


def tree(name, known, rows, s=18):
    f = fig(name, 420, 18 + 66 * rows)
    for j in range(rows):
        n = len(TREE[j]) - 1
        for i, q in enumerate(TREE[j]):
            x, y = 26 + 368 * i / n, 36 + 66 * j
            fresh = j == 0 or i % 2
            f.rect(x - 18, y - 24, 36, 50, C.peach if fresh and j < known else C.white, C.orange if fresh else C.light, 1.6, r=6)
            if j < known or not fresh:
                f.frac(x, y, *q, s, C.ink if fresh else C.gray)
    return f


tree('ch05-tree', 3, 4)
tree('ch05-tree-full', 4, 4)

f = fig('ch05-line-read', 420, 92)
f.line(14, 40, 406, 40, sw=2)
for x, t in ((30, 0), (230, 1)):
    f.line(x, 28, x, 52, sw=2.4).text(x, 78, t, 20, True)
for v, t in ((3 / 10, 'A'), (4 / 9, 'B'), (11 / 12, 'C'), (8 / 5, 'D')):
    f.circle(30 + 200 * v, 40, 6, C.orange).text(30 + 200 * v, 22, t, 20, True, color=C.orange)

# ---------- Three Names, One Number
def hundred(f, x, y, v, s=17, fill=C.peach):
    """A large square of 100 small ones, with v of them shaded, column by column (v may be a fraction)."""
    full = int(v)
    f.grid(x, y, 10, 10, s, fill, shaded={(i // 10, i % 10) for i in range(full)}, stroke=C.gray, sw=.8)
    if v > full:
        f.rect(x + full // 10 * s, y + full % 10 * s, s * (v - full), s, fill, C.gray, .8)
    return f


f = fig('ch05-three-names', 420, 198)
hundred(f, 12, 14, 37.5)
for y, t, lines in ((32, '37.5%', ('37 and a half', 'small squares')), (114, '0.375', ('3 tenths,', '7 hundredths,', '5 thousandths'))):
    f.text(206, y, t, 24, True, 'start', C.orange)
    for i, w in enumerate(lines):
        f.text(206, y + 23 + 22 * i, w, 18, anchor='start')

f = fig('ch05-big-small', 420, 150)
for x, v in ((8, 100), (106, 50)):
    hundred(f, x, 10, v, 9.2)
hundred(f, 222, 10, 50, 9.2)
hundred(f, 322, 10, .5, 9.2)
for x, t in ((103, '150%'), (268, '50%'), (368, '0.5%')):
    f.text(x, 132, t, 21, True)

f = fig('ch05-one-person', 420, 124)
f.bar(26, 40, 368, 42, 8, 3)
for i, u, v in ((0, '0%', '0'), (1, '12.5%', '0.125'), (3, '37.5%', '0.375'), (8, '100%', '1')):
    x = 26 + 46 * i
    f.line(x, 34, x, 88, C.teal, 2.4).text(x - (4 if i == 8 else 0), 24, u, 18, i == 3).text(x, 110, v, 18, i == 3)

f = fig('ch05-third', 420, 190)
hundred(f, 12, 10, 100 / 3)
f.text(206, 50, '33 small squares', 19, anchor='start').text(206, 78, 'and a third of', 19, anchor='start').text(206, 106, 'one more', 19, anchor='start')

f = fig('ch05-bar-sixty', 420, 128)
for i in range(10):
    f.rect(20 + 38 * i, 34, 38, 44, C.peach if i < 3 else C.white, C.ink, 1.3).text(39 + 38 * i, 62, 6, 19)
f.rect(20 + 38 * 3, 34, 19, 44, C.peach, C.ink, 1.3).text(20 + 38 * 3 + 9.5, 62, 3, 17)
f.rect(20 + 38 * 3 + 19, 34, 19, 44, C.white, C.ink, 1.3).text(20 + 38 * 3 + 28.5, 62, 3, 17)
for p in (0, 10, 35, 50, 100):
    f.text(20 + 3.8 * p - (6 if p == 100 else 0), 22, f'{p}%', 17, color=C.gray)
f.path('M20 86V94H153V86', stroke=C.teal, sw=2).text(87, 117, '21 people', 19, True, color=C.teal)

f = fig('ch05-grid-read', 196, 196)
hundred(f, 13, 13, 46)

# ---------- Boss Level
Y = .2422
f = fig('ch05-extra', 420, 158)
f.text(210, 22, 'one whole day (24 hours)', 18, color=C.gray).path('M20 38V32H400V38', stroke=C.gray)
f.rect(20, 46, 380, 48, C.white, C.ink, 1.6).rect(20, 46, 380 * Y, 48, C.peach, C.ink, 1.6)
f.path(f'M20 102V109H{20 + 380 * Y:.1f}V102', stroke=C.teal, sw=2)
f.text(20, 136, '0.2422 of a day, left over every year', 19, True, 'start', C.teal)

f = fig('ch05-climb', 420, 150)
X = lambda v: 24 + (v - .2365) / (.2505 - .2365) * 372
f.line(10, 62, 410, 62, sw=2).line(X(Y), 12, X(Y), 112, C.orange, 3, '7 5').text(X(Y), 136, '0.2422', 19, True, color=C.orange)
for a, b, up in ((5, 21, 0), (6, 25, 0), (7, 29, 1), (8, 33, 1), (1, 4, 0)):
    f.circle(X(a / b), 62, 5.5, C.teal, C.ink, 1)
    f.frac(X(a / b) - (16 if b == 29 else 0) + (18 if b == 33 else 0), 30 if up else 93, a, b, 18)

f = fig('ch05-six-boxes', 420, 70)
for i in range(6):
    f.rect(20 + 40 * i, 12, 40, 44, C.peach, C.ink, 1.4)

f = fig('ch05-both-folds', 420, 100)
f.rect(12, 14, 396, 40, C.white, C.ink, 1.8)
for i in range(1, 8):
    f.line(12 + 396 * i / 8, 14, 12 + 396 * i / 8, 54, C.ink, 1.8)
for i in (1, 2):
    f.line(12 + 132 * i, 6, 12 + 132 * i, 62, C.orange, 2.6, '6 4').frac(12 + 132 * i, 80, i, 3, 17, C.orange)

if __name__ == '__main__':
    for k, v in OUT.items():
        v.save(k + '.svg')
    print(len(OUT), 'pictures')
