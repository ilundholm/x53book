"""Pictures for Chapter 10, Data, sections 4 and 5 and the Boss Level.   python assets/img/figs_ch10b.py"""
import json
import random
import re
from fractions import Fraction as F
from pathlib import Path
from figkit import Fig, C


def med(s):
    h = len(s) // 2
    return F(s[h]) if len(s) % 2 else F(s[h - 1] + s[h], 2)


def five(data):
    """min, Q1, median, Q3, max; the middle value is left out of both halves"""
    s = sorted(data)
    h = len(s) // 2
    return s[0], med(s[:h]), med(s), med(s[-h:]), s[-1]


def axis(f, x, y, ticks, x0, x1, size=17):
    f.line(x0, y, x1, y)
    for t in ticks:
        f.line(x(t), y, x(t), y + 6).text(x(t), y + 23, t, size)


def boxplot(f, x, y, b, h=26, fill=C.mint):
    b = [float(v) for v in b]
    f.line(x(b[0]), y, x(b[1]), y, sw=2).line(x(b[3]), y, x(b[4]), y, sw=2)
    f.line(x(b[0]), y - 7, x(b[0]), y + 7, sw=2).line(x(b[4]), y - 7, x(b[4]), y + 7, sw=2)
    f.rect(x(b[1]), y - h / 2, x(b[3]) - x(b[1]), h, fill, C.ink, 1.6).line(x(b[2]), y - h / 2, x(b[2]), y + h / 2, C.orange, 4)


def dots(f, x, y, data, r=5.5, fill=C.peach, gap=1):
    seen = {}
    for v in sorted(data):
        k = seen[v] = seen.get(v, -1) + 1
        f.circle(x(v), y - r - 2 - k * (2 * r + gap), r, fill, C.ink, 1.2)


# ---------- Spread Out: the made-up data
STARS = {'The Steady Spoon': [0, 0, 2, 16, 2], 'Wild Card Noodles': [5, 0, 0, 0, 15]}          # how many 1s, 2s, 3s, 4s, 5s
HIGHWAY = [12, 13, 14, 14, 15, 16, 18, 27, 35, 38, 40]
BACK = [19, 20, 21, 21, 22, 22, 22, 23, 23, 24, 25]
TWIN = [[0, 2, 2, 5, 5, 8, 8, 10], [0, 1, 3, 3, 7, 7, 9, 10]]
HEADPHONES = {'Alto': (18, 22, 24, 26, 30), 'Bravo': (10, 20, 25, 32, 40), 'Cello': (20, 21, 22, 23, 24)}
MATCH = {'1': [1, 3, 4, 4, 5, 5, 5, 5, 6, 6, 7, 9], '2': [1, 1, 1, 2, 2, 2, 8, 8, 8, 9, 9, 9], '3': [1, 1, 1, 2, 2, 2, 3, 3, 4, 5, 7, 9]}
LETTER = {'P': '3', 'Q': '1', 'R': '2'}
RIDE = (4, 10, 14, 26, 40)


def spread_out():
    f = Fig(420, 188)
    for k, (name, n) in enumerate(STARS.items()):
        x0 = 6 + 212 * k
        f.text(x0 + 98, 22, name, 18, True, color=C.orange)
        for star in range(5, 0, -1):
            y, c = 38 + 29 * (5 - star), n[star - 1]
            f.text(x0 + 12, y + 17, star, 18).text(x0 + 29, y + 17, '\u2605', 16, color=C.orange)
            if c:
                f.rect(x0 + 42, y, 7.8 * c, 21, C.peach)
            else:
                f.line(x0 + 42, y, x0 + 42, y + 21)
            f.text(x0 + 49 + 7.8 * c, y + 17, c, 17, anchor='start')
    f.save('ch10b-two-stars.svg')

    f = Fig(420, 152)                                                        # finding the quartiles by lining up
    for k, v in enumerate(HIGHWAY):
        x = 26 + 36.8 * k
        q = k in (2, 8)
        f.rect(x - 16, 58, 32, 34, C.gold if k == 5 else C.mint if q else C.white, C.ink, 2.4 if q or k == 5 else 1.2).text(x, 81, v, 18, q or k == 5)
    for a, b, t in ((0, 4, 'lower half'), (6, 10, 'upper half')):
        xa, xb = 26 + 36.8 * a - 14, 26 + 36.8 * b + 14
        f.path(f'M{xa} 50L{xa} 43L{xb} 43L{xb} 50', stroke=C.teal, sw=2).text((xa + xb) / 2, 33, t, 18, color=C.teal)
    for k, t in ((2, 'Q1 is 14'), (5, 'median is 16'), (8, 'Q3 is 35')):
        x = 26 + 36.8 * k
        f.arrow(x, 122, x, 98, C.ink, 1.6).text(x, 142, t, 18, True)
    f.save('ch10b-line-up.svg')

    f = Fig(420, 262)
    x = lambda v: 24 + 372 * (v - 10) / 30.5
    for name, d, y in (('Highway', HIGHWAY, 72), ('Back roads', BACK, 176)):
        f.text(8, y - 52, name, 18, True, 'start', C.orange)
        dots(f, x, y, d, 5.6)
        boxplot(f, x, y + 18, five(d), 24)
    axis(f, x, 212, range(10, 41, 5), 10, 412)
    f.text(210, 256, 'minutes to work', 17)
    f.save('ch10b-commute.svg')

    f = Fig(420, 262)
    x = lambda v: 30 + 36 * v
    boxplot(f, x, 38, five(TWIN[0]))
    for d, y in ((TWIN[0], 118), (TWIN[1], 200)):
        dots(f, x, y, d, 9.5)
        axis(f, x, y, range(0, 11, 2) if y == 200 else [], 14, 406)
    f.text(210, 254, 'rating', 17)
    f.save('ch10b-same-box.svg')

    f = Fig(420, 214)
    x = lambda v: 76 + 332 * (v - 10) / 31
    for k, (name, b) in enumerate(HEADPHONES.items()):
        f.text(6, 36 + 48 * k, name, 18, True, 'start')
        boxplot(f, x, 30 + 48 * k, b)
    axis(f, x, 160, range(10, 41, 5), 66, 414)
    f.text(242, 206, 'hours on one charge', 17)
    f.save('ch10b-headphones.svg')

    f = Fig(420, 404)
    x = lambda v: 40 + 36 * v
    for k, (name, d) in enumerate(MATCH.items()):
        y = 72 + 72 * k
        f.text(16, y - 6, name, 20, True, color=C.orange).line(48, y, 400, y, C.gray)
        dots(f, x, y, d, 7)
    for k, (name, who) in enumerate(LETTER.items()):
        y = 252 + 42 * k
        f.text(16, y + 7, name, 20, True, color=C.teal)
        boxplot(f, x, y, five(MATCH[who]))
    axis(f, x, 364, range(1, 10), 48, 400)
    f.save('ch10b-match.svg')

    f = Fig(420, 104)
    x = lambda v: 20 + 380 * v / 45
    boxplot(f, x, 26, RIDE)
    axis(f, x, 52, range(0, 46, 5), 14, 408)
    f.text(210, 98, 'minutes in line', 17)
    f.save('ch10b-ride.svg')


# ---------- Does One Cause the Other?: the made-up data
def widget_data():
    """the three cases, read from the interactive so that the pictures and the page can't disagree"""
    w = (Path(__file__).resolve().parents[1] / 'widgets' / 'does-one-cause-the-other.html').read_text(encoding='utf-8')
    return [json.loads(re.search(r'/\*' + k + r'\*/(.*?)/\*\*/', w).group(1)) for k in 'ABC']


SUNFLOWER = [(1, 7), (2, 14), (3, 26), (4, 32), (5, 43), (6, 50), (7, 61), (8, 68)]                   # weeks, inches; the line drawn is y = 9x - 3
LAPTOPS = [(1, 640), (1, 580), (2, 520), (2, 560), (3, 430), (3, 480), (4, 380), (4, 340), (5, 300), (6, 200), (6, 610), (7, 150)]
BOOKS = [(80, 3), (120, 4), (150, 7), (180, 6), (210, 7), (240, 11), (260, 9), (300, 12), (320, 7), (360, 14)]
r = random.Random(12)
TRENDS = [('strong, positive', [(i + .5, .75 * i + 1.4 + r.uniform(-.55, .55)) for i in range(10)]),
          ('weak, negative', [(i + .5, 7.2 - .42 * i + r.uniform(-2.3, 2.3)) for i in range(10)]),
          ('no association', [(i + .5, y) for i, y in enumerate((4, 8, 2, 6.5, 3.5, 7.5, 5, 2.5, 8, 4.5))]),
          ('strong, but curved', [(i + .5, 1.2 + .33 * (i - 4.5) ** 2 + r.uniform(-.3, .3)) for i in range(10)])]


def least(p):
    n = len(p)
    mx, my = sum(x for x, _ in p) / n, sum(y for _, y in p) / n
    m = sum((x - mx) * (y - my) for x, y in p) / sum((x - mx) ** 2 for x, _ in p)
    return m, my - m * mx


def frame(f, box, xt, yt, xlab, ylab, size=17):
    """box: left, top, right, bottom on the page; xt, yt: lists of marks, first and last are the ends. Returns the two scales."""
    l, t, r, b = box
    X = lambda v: l + (r - l) * (v - xt[0]) / (xt[-1] - xt[0])
    Y = lambda v: b - (b - t) * (v - yt[0]) / (yt[-1] - yt[0])
    for v in yt:
        f.line(l, Y(v), r, Y(v), C.light, 1).text(l - 6, Y(v) + 6, v, size, anchor='end')
    for v in xt:
        f.line(X(v), t, X(v), b, C.light, 1).text(X(v), b + 21, v, size)
    f.line(l, t, l, b).line(l, b, r, b).text(4, t - 13, ylab, size, True, 'start').text(r, b + 45, xlab, size, True, 'end')
    return X, Y


def mark(f, k, x, y):
    if k == 1:
        f.rect(x - 5.5, y - 5.5, 11, 11, C.mint)
    elif k == 2:
        f.poly([(x, y - 7), (x + 7, y + 5.5), (x - 7, y + 5.5)], C.gold, sw=1.3)
    else:
        f.circle(x, y, 6, C.peach)


def one_cause():
    f = Fig(420, 340)
    for k, (name, p) in enumerate(TRENDS):
        x0, y0 = 8 + 210 * (k % 2), 6 + 168 * (k // 2)
        f.line(x0, y0, x0, y0 + 126).line(x0, y0 + 126, x0 + 192, y0 + 126).text(x0 + 98, y0 + 150, name, 18, True)
        for x, y in p:
            f.circle(x0 + 6 + 18 * x, y0 + 126 - 12.5 * y, 5.5, C.peach)
    f.save('ch10b-four-trends.svg')

    f = Fig(420, 300)
    X, Y = frame(f, (46, 34, 404, 240), list(range(0, 10)), list(range(0, 81, 20)), 'weeks', 'height (inches)')
    f.line(X(1 / 3), Y(0), X(9), Y(78), C.teal, 2.6)
    for x, y in SUNFLOWER:
        f.circle(X(x), Y(y), 6, C.peach)
    f.save('ch10b-sunflower.svg')

    f = Fig(420, 322)
    X, Y = frame(f, (40, 34, 408, 232), list(range(0, 81, 20)), [0, 5, 10, 15, 20], 'minutes of practice per day', 'wrong notes')
    g = widget_data()[1]
    for k, p in enumerate(g):
        m, b = least(p)
        a, z = p[0][0], p[-1][0]
        f.line(X(a), Y(m * a + b), X(z), Y(m * z + b), (C.orange, C.teal, C.ink)[k], 3)
        for x, y in p:
            mark(f, k, X(x), Y(y))
    m, b = least(sum(g, []))
    f.line(X(0), Y(b), X(80), Y(80 * m + b), C.gray, 2.2, '8 6')
    for k, t in enumerate(('easy piece', 'medium', 'hard')):
        x = (16, 164, 290)[k]
        mark(f, k, x, 306)
        f.text(x + 13, 312, t, 17, anchor='start')
    f.save('ch10b-piano.svg')

    f = Fig(420, 300)
    X, Y = frame(f, (50, 34, 406, 240), list(range(0, 9)), list(range(0, 701, 100)), 'age (years)', 'price (dollars)')
    for x, y in LAPTOPS:
        f.circle(X(x), Y(y), 6, C.peach)
    f.save('ch10b-laptops.svg')

    f = Fig(420, 300)
    X, Y = frame(f, (40, 34, 400, 240), list(range(0, 401, 100)), list(range(0, 17, 4)), 'pages in the book', 'days to finish')
    for x, y in BOOKS:
        f.circle(X(x), Y(y), 6, C.peach)
    f.save('ch10b-books.svg')


# ---------- Boss Level: the made-up data. Second graders have the numbers above 10.
MEMBERS = [1, 2, 12, 13, 14, 14, 16, 17, 19]
OTHERS = [1, 2, 2, 3, 3, 4, 6, 16, 17]


def boss():
    f = Fig(420, 330)
    x = lambda v: 40 + 17.4 * v
    f.circle(120, 178, 50, 'none', '#A9805A', 8, op=.35).circle(123, 176, 45, 'none', '#A9805A', 2, op=.4)        # the coffee
    f.text(8, 22, 'Page Turners: books read this spring', 18, True, 'start', C.orange)
    boxplot(f, x, 62, five(MEMBERS))
    count = [sum(a <= v < a + 5 for v in MEMBERS) for a in range(0, 20, 5)]
    base, u = 268, 34
    for k in range(5):
        f.line(x(0), base - u * k, x(20), base - u * k, C.light, 1).text(x(0) - 8, base - u * k + 6, k, 17, anchor='end')
    for i, n in enumerate(count):
        if n:
            f.rect(x(5 * i), base - u * n, x(5) - x(0), u * n, C.peach)
    f.line(x(0), base - 4 * u, x(0), base)
    axis(f, x, base, range(0, 21, 5), x(0), 410)
    f.text(8, 116, 'members', 17, anchor='start').text(x(10), 318, 'books', 17)
    f.save('ch10b-report.svg')

    f = Fig(420, 236)
    x = lambda v: 24 + 18.9 * v
    for name, d, y in (('Members', MEMBERS, 84), ('Not members', OTHERS, 172)):
        f.text(8, y - 54, name, 18, True, 'start', C.orange).line(14, y, 412, y)
        seen = {}
        for v in d:
            k = seen[v] = seen.get(v, -1) + 1
            mark(f, 0 if v > 10 else 1, x(v), y - 9 - 14 * k)
    axis(f, x, 172, range(0, 21, 5), 14, 412)
    mark(f, 1, 60, 224)
    mark(f, 0, 240, 224)
    f.text(74, 230, 'fifth graders', 17, anchor='start').text(254, 230, 'second graders', 17, anchor='start')
    f.save('ch10b-two-clubs.svg')


if __name__ == '__main__':
    spread_out()
    one_cause()
    boss()
