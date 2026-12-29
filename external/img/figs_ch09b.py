"""Pictures for Chapter 9, sections 5 to 7 and the Boss Level.   python assets/img/figs_ch09b.py"""
from figkit import Fig, C

M = '\u2212'


def num(v):
    return (M if v < 0 else '') + str(abs(v))


def ray(f, X, y, end, way, closed, lo, hi):
    """Shade a number line from `end` to the right (way=1) or left (way=-1)."""
    f.line(X(end), y, X(hi) + 12 if way > 0 else X(lo) - 12, y, C.teal, 6)
    f.circle(X(end), y, 6.5, C.teal if closed else C.white, C.teal, 2.6)


def line(f, x0, x1, y, lo, hi, every=1, size=16):
    f.numberline(x0, x1, y, [((v - lo) / (hi - lo), num(v) if v % every == 0 else None) for v in range(lo, hi + 1)], size=size, tick=6)
    return lambda v: x0 + (x1 - x0) * (v - lo) / (hi - lo)


def inequalities():
    f = Fig(420, 232)                      # the cart: two rays, and the whole numbers in both
    for y, t, draw in ((24, 'at least 7', (7, 1)), (96, 'at most 9', (9, -1)), (168, 'sheets you can buy', None)):
        f.text(20, y, t, 17, True, 'start')
        X = line(f, 24, 396, y + 24, 0, 12)
        if draw:
            ray(f, X, y + 24, draw[0], draw[1], True, 0, 12)
        else:
            for v in (7, 8, 9):
                f.circle(X(v), y + 24, 6.5, C.teal, C.teal)
    f.save('ch09b-cart.svg')

    f = Fig(400, 118)                      # open and closed
    for y, t, closed in ((30, 'x > 2', False), (88, 'x \u2265 2', True)):
        f.text(8, y + 5, t, 18, True, 'start')
        X = line(f, 88, 376, y, -2, 6)
        ray(f, X, y, 2, 1, closed, -2, 6)
    f.save('ch09b-open-closed.svg')

    f = Fig(420, 170)                      # the mirror at 0
    X = line(f, 24, 396, 120, -6, 6)
    f.line(X(0), 24, X(0), 112, C.gray, 1.6, '5 4').text(X(0), 18, 'mirror', 15, color=C.gray)
    for v, h, c in ((2, 16, C.orange), (5, 40, C.teal)):
        f.arc_arrow(X(v), X(-v), 112, h, stroke=c)
        for s in (1, -1):
            f.circle(X(s * v), 120, 6, c, c)
    f.text(X(3.5), 162, '2 < 5', 17, True).text(X(-3.5), 162, f'{M}5 < {M}2', 17, True)
    f.save('ch09b-mirror.svg')

    f = Fig(400, 56)
    X = line(f, 24, 376, 22, -6, 6)
    ray(f, X, 22, 4, -1, False, -6, 6)
    f.save('ch09b-line-read.svg')

    f = Fig(400, 118)
    for y, t, e, w, k in ((30, 'A', -1, 1, True), (88, 'B', 3, -1, False)):
        f.text(8, y + 6, t, 18, True, 'start')
        X = line(f, 50, 376, y, -5, 5)
        ray(f, X, y, e, w, k, -5, 5)
    f.save('ch09b-line-two.svg')


class Graph:
    """Axes with a light grid. x and y are the ends of each axis; xt and yt are lists of (value, label)."""
    def __init__(self, f, x0, y0, w, h, x, y, xt, yt, xl='', yl='', size=16):
        self.f, self.x0, self.y0, self.w, self.h, self.x, self.y = f, x0, y0, w, h, x, y      # (x0, y0) is the corner at the origin
        for v, t in xt:
            f.line(self.X(v), y0, self.X(v), y0 - h, C.light, 1)
            f.text(self.X(v), y0 + size + 3, t, size)
        for v, t in yt:
            f.line(x0, self.Y(v), x0 + w, self.Y(v), C.light, 1)
            f.text(x0 - 6, self.Y(v) + size * .35, t, size, anchor='end')
        f.poly([(x0, y0 - h), (x0, y0), (x0 + w, y0)], close=False)
        f.text(x0 + w / 2, y0 + 2 * size + 6, xl, size).text(x0 - 26, y0 - h - 12, yl, size, anchor='start')

    def X(self, v):
        return self.x0 + self.w * (v - self.x[0]) / (self.x[1] - self.x[0])

    def Y(self, v):
        return self.y0 - self.h * (v - self.y[0]) / (self.y[1] - self.y[0])

    def plot(self, pts, color=C.teal, sw=3.2, dash=None):
        self.f.poly([(self.X(a), self.Y(b)) for a, b in pts], stroke=color, sw=sw, dash=dash, close=False)
        return self

    def dots(self, pts, r=5, fill=C.teal):
        for a, b in pts:
            self.f.circle(self.X(a), self.Y(b), r, fill, C.ink, 1.2)
        return self


BATTERY = [(0, 100), (4, 60), (6, 60), (9, 15), (11, 85), (16, 35)]          # hours after 8 a.m., percent
WASHER = [(0, 0), (4, 40), (20, 40), (22, 0), (24, 0), (28, 40), (36, 40), (38, 0), (45, 0)]      # minutes, liters
BIKE = [(0, 0), (10, 2), (15, 2), (35, 4), (55, 0)]                          # minutes, miles
SENSOR = [(0, 2), (3, 5), (6, 5), (8, 1), (10, 1)]


def stories():
    ticks = lambda *v: [(a, str(a)) for a in v]
    f = Fig(420, 250)
    g = Graph(f, 48, 196, 340, 160, (0, 16), (0, 100), [(k, {0: '8 am', 4: 'noon', 8: '4 pm', 12: '8 pm', 16: '12 am'}.get(k, '')) for k in range(17)], [(k, str(k) if k in (0, 50, 100) else '') for k in range(0, 101, 10)], 'Saturday', 'percent charged')
    g.plot(BATTERY)
    f.save('ch09b-battery.svg')

    f = Fig(420, 262)
    g = Graph(f, 44, 206, 350, 164, (0, 10), (0, 8), ticks(0, 2, 4, 6, 8, 10), ticks(0, 2, 4, 6, 8), 'seconds', 'meters from the door')
    g.plot([(0, 1), (6.5, 3), (3.5, 5), (10, 7)], C.bright, 5)
    f.line(g.X(5), g.Y(0), g.X(5), g.Y(8), C.teal, 2, '6 4')
    g.dots([(5, 1 + 2 * 5 / 6.5), (5, 4), (5, 5 + 2 * 1.5 / 6.5)], 6)
    f.save('ch09b-three-places.svg')

    f = Fig(420, 262)
    g = Graph(f, 44, 206, 350, 164, (0, 45), (0, 50), ticks(0, 10, 20, 30, 40), ticks(0, 20, 40), 'minutes', 'liters of water in the washer')
    g.plot(WASHER)
    f.save('ch09b-washer.svg')

    f = Fig(420, 262)
    g = Graph(f, 44, 206, 350, 164, (0, 10), (0, 8), ticks(0, 2, 4, 6, 8, 10), ticks(0, 2, 4, 6, 8), 'seconds', 'meters from the door')
    g.plot([(0, 4), (10, 6)], C.orange, dash='9 5').plot([(0, 0), (10, 8)])
    f.text(g.X(1.4), g.Y(4.75), 'Jo', 17, True, color=C.orange).text(g.X(2.6), g.Y(.9), 'Sam', 17, True, color=C.teal)
    f.save('ch09b-two-walkers.svg')

    f = Fig(420, 262)
    g = Graph(f, 44, 206, 350, 164, (0, 60), (0, 5), ticks(0, 10, 20, 30, 40, 50, 60), ticks(0, 1, 2, 3, 4), 'minutes', 'miles from home')
    g.plot(BIKE)
    f.save('ch09b-bike.svg')

    f = Fig(420, 262)
    g = Graph(f, 44, 206, 350, 164, (0, 10), (0, 8), ticks(0, 2, 4, 6, 8, 10), ticks(0, 2, 4, 6, 8), 'seconds', 'meters from the door')
    g.plot(SENSOR)
    f.save('ch09b-sensor.svg')

    f = Fig(400, 330)                      # which of these are functions?
    import math
    shapes = [('A', [(t, 3 + 2 * math.sin(t * 1.25)) for t in [k / 10 for k in range(3, 58)]]),
              ('B', [(1.2 + .62 * (t - 3) ** 2, t) for t in [k / 10 for k in range(5, 56)]]),
              ('C', [(.4, 4), (5.7, 4)]),
              ('D', [(3 + 2.2 * math.cos(k * math.pi / 40), 3 + 2.2 * math.sin(k * math.pi / 40)) for k in range(81)])]
    for i, (t, p) in enumerate(shapes):
        g = Graph(f, 30 + 200 * (i % 2), 142 + 165 * (i // 2), 150, 120, (0, 6), (0, 6), [], [])
        for v in range(1, 7):
            f.line(g.X(v), g.Y(0), g.X(v), g.Y(6), C.light, 1).line(g.X(0), g.Y(v), g.X(6), g.Y(v), C.light, 1)
        f.poly([(g.X(0), g.Y(6)), (g.X(0), g.Y(0)), (g.X(6), g.Y(0))], close=False)
        g.plot(p)
        f.text(g.x0 - 14, g.Y(6) + 14, t, 19, True)
    f.save('ch09b-four-graphs.svg')


CANDLE = [(0, 20), (10, 5)]                 # hours, centimeters
TANK = [(0, 30), (6, 90)]                   # minutes, liters


def straight():
    ticks = lambda *v: [(a, f'{a:,}') for a in v]
    f = Fig(420, 290)
    g = Graph(f, 60, 234, 310, 190, (0, 19), (0, 5500), ticks(0, 5, 10, 15), ticks(0, 1000, 2000, 3000, 4000, 5000), 'days worked', 'total earned, in dollars')
    days = range(20)
    g.plot([(n, 500 + 100 * n) for n in days], C.orange).plot([(n, 10 * n * n) for n in days], C.teal, dash='9 5').plot([(n, (2 ** n - 1) / 100) for n in days], C.ink, dash='2 6')
    for t, v, c in (('A', 2400, C.orange), ('B', 3610, C.teal), ('C', 5242.87, C.ink)):
        g.dots([(19, v)], 4, c)
        f.text(g.X(19) + 16, g.Y(v) + 6, t, 18, True, color=c)
    f.save('ch09b-offers.svg')

    f = Fig(420, 300)                      # y = 2x + 3 with stairs
    g = Graph(f, 40, 250, 350, 220, (0, 7), (0, 17.6), ticks(*range(8)), ticks(0, 3, 5, 7, 9, 11, 13, 15, 17))
    g.plot([(0, 3), (7, 17)])
    for x in range(3):
        f.poly([(g.X(x), g.Y(2 * x + 3)), (g.X(x + 1), g.Y(2 * x + 3)), (g.X(x + 1), g.Y(2 * x + 5))], stroke=C.orange, sw=2, close=False)
        f.text(g.X(x + .5), g.Y(2 * x + 3) + 17, '1', 16, True, color=C.orange).text(g.X(x + 1) + 9, g.Y(2 * x + 4) + 6, '2', 16, True, color=C.orange)
    f.poly([(g.X(3), g.Y(9)), (g.X(6), g.Y(9)), (g.X(6), g.Y(15))], stroke=C.ink, sw=2, close=False, dash='6 4')
    f.text(g.X(4.5), g.Y(9) + 18, '3', 17, True).text(g.X(6) + 11, g.Y(12) + 6, '6', 17, True)
    g.dots([(x, 2 * x + 3) for x in (0, 1, 2, 3, 6)])
    f.save('ch09b-stairs.svg')

    f = Fig(400, 214)                      # a square made of L-shaped layers
    u, k = 36, 5
    for c in range(k):
        for r in range(k):
            m = max(c, r)
            f.rect(20 + c * u, 12 + r * u, u, u, (C.peach, C.teal)[m % 2], C.ink, 1.3)
            f.text(20 + (c + .5) * u, 12 + (r + .5) * u + 6, m + 1, 17, True, color=(C.ink, C.white)[m % 2])
    for m in range(k):
        f.text(226, 38 + 36 * m, f'day {m + 1}: {2 * m + 1} square' + ('s' if m else ''), 17, anchor='start')
    f.save('ch09b-layers.svg')

    f = Fig(420, 262)
    g = Graph(f, 44, 206, 350, 164, (0, 12), (0, 22), ticks(0, 2, 4, 6, 8, 10, 12), ticks(0, 5, 10, 15, 20), 'hours', 'height of the candle in centimeters')
    g.plot(CANDLE).dots([(0, 20), (4, 14), (10, 5)])
    f.save('ch09b-candle.svg')

    f = Fig(420, 262)
    g = Graph(f, 48, 206, 346, 164, (0, 7), (0, 100), ticks(*range(8)), ticks(0, 30, 60, 90), 'minutes', 'liters in the tank')
    g.plot(TANK).dots([(0, 30), (3, 60), (6, 90)])
    f.save('ch09b-tank.svg')


def quilt(f, x, y, w, l, u):
    """w rows and l columns, dark around the edge and light inside."""
    for r in range(w):
        for c in range(l):
            edge = r in (0, w - 1) or c in (0, l - 1)
            f.rect(x + c * u, y + r * u, u, u, C.teal if edge else C.peach, C.white if edge else C.ink, 1)
    f.rect(x, y, l * u, w * u, sw=1.5)


def boss():
    f = Fig(400, 176)
    quilt(f, 60, 10, 5, 7, 27)
    f.text(154, 168, '7 long', 17).text(30, 84, '5', 17).text(30, 102, 'wide', 17)
    f.rect(272, 40, 24, 24, C.teal, C.ink).text(304, 58, 'border', 17, anchor='start')
    f.rect(272, 80, 24, 24, C.peach, C.ink).text(304, 98, 'inside', 17, anchor='start')
    f.save('ch09b-quilt.svg')

    lo, hi = -17, 13
    f = Fig(420, 380)
    g = Graph(f, 52, 330, 330, 286, (3, 14), (lo, hi), [(v, str(v)) for v in range(3, 15)], [(v, num(v)) for v in (-16, -12, -8, -4, 0, 4, 8, 12)], 'length', "inside's lead over the border")
    f.line(g.X(3), g.Y(0), g.X(14), g.Y(0), C.ink, 1.8)
    names = {3: (13.2, -15), 4: (13.5, -7), 5: (13.6, 2.4), 6: (12.7, 11), 7: (10.1, 11.7), 8: (8.1, 11.7)}
    for w in range(3, 9):
        top = min(14, 4 + (hi - .6 + 8) / (w - 4)) if w > 4 else 14
        end = min(top, 4 + (lo + 8) / (w - 4)) if w < 4 else top
        g.plot([(3, -(w - 4) - 8), (end, (w - 4) * (end - 4) - 8)], (C.orange, C.gray, C.teal)[w % 3], 2.6, dash=(None, '8 5', '2 5')[w % 3])
        f.text(g.X(names[w][0]), g.Y(names[w][1]), str(w), 18, True)
    g.dots([(4, -8)], 7, C.gold).dots([(12, 0), (8, 0), (6, 0)], 5, C.white)
    f.save('ch09b-quilt-lines.svg')

    f = Fig(420, 236)
    quilt(f, 12, 10, 5, 12, 18)
    quilt(f, 244, 10, 6, 8, 18)
    f.text(120, 124, '5 by 12', 17, True).text(120, 146, '30 and 30', 17).text(316, 142, '6 by 8', 17, True).text(316, 164, '24 and 24', 17)
    f.h = 176
    f.save('ch09b-quilt-two.svg')


if __name__ == '__main__':
    inequalities()
    stories()
    straight()
    boss()
