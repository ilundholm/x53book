"""Pictures for Chapter 3, sections 4 and 5 and the Boss Level.   python assets/img/figs_ch03b.py"""
from figkit import Fig, C


# ---- 3.4 Order Matters (Sometimes) ----
FILL = [C.white, C.peach, C.mint, C.white, C.peach]


def depth(t):
    return 0 if not isinstance(t, tuple) else 1 + max(depth(t[0]), depth(t[2]))


def width(t, u):
    if not isinstance(t, tuple):
        return u * .62 * len(str(t))
    return width(t[0], u) + width(t[2], u) + u * 1.05 + 2 * u * .42


def nest(f, x, y, t, u=20):
    """Boxes inside boxes: t is a number or (left, sign, right). y is the middle."""
    w = width(t, u)
    if not isinstance(t, tuple):
        return f.text(x + w / 2, y + u * .36, t, u, True)
    h = u * (.95 + .62 * depth(t))
    f.rect(x, y - h / 2, w, h, FILL[depth(t)], C.ink, 1.6, r=6)
    a = x + u * .42
    nest(f, a, y, t[0], u)
    a += width(t[0], u)
    f.text(a + u * .52, y + u * .36, t[1], u, True, color=C.orange)
    return nest(f, a + u * 1.05, y, t[2], u)


POST_LEFT, POST_RIGHT = ((8, '÷', 2), '×', (2, '+', 2)), (8, '÷', (2, '×', (2, '+', 2)))
READ = (((12, '−', 4), '÷', 2), '+', (3, '×', 5))


def boxes():
    f = Fig(380, 200)
    for y, t, name, v in ((54, POST_LEFT, 'A', 16), (146, POST_RIGHT, 'B', 1)):
        f.text(8, y + 7, name, 20, True, 'start', C.teal)
        nest(f, 40, y, t, 25)
        f.text(366, y + 9, f'= {v}', 24, True, 'end')
    f.save('ch03b-boxes.svg')


def read_boxes():
    f = Fig(380, 104)
    nest(f, (380 - width(READ, 25)) / 2, 52, READ, 25)
    f.save('ch03b-read-boxes.svg')


def wrong_side():
    f = Fig(400, 168)
    x0, x1 = 22, 378
    at = lambda v: x0 + (x1 - x0) * v / 11
    f.numberline(x0, x1, 84, [(v / 11, str(v)) for v in range(12)], size=17)
    f.arc_arrow(at(6), at(9), 76, 30, '+ 3', C.teal, 2.6, 19)
    f.arc_arrow(at(6), at(3), 76, 30, '− 3', C.orange, 2.6, 19)
    f.circle(at(6), 84, 5.5, C.ink)
    f.text(at(6), 24, '10 − 4', 18, True)
    f.path(f'M{at(3)} 122v8h{at(9) - at(3)}v-8', 'none', C.ink, 1.6)
    f.text(at(6), 153, 'two 3s apart', 18, True)
    f.save('ch03b-wrong-side.svg')


# ---- 3.5 Really Big, Really Small ----
MARKS = {'A': 1e6 / 1e9, 'B': .1, 'C': 1 / 3, 'D': .5}


def billion():
    f = Fig(400, 268)
    f.grid(10, 10, 40, 25, 9.5, shaded={(0, 0)}, fill=C.orange, stroke=C.gray, sw=.6)
    f.save('ch03b-billion.svg')


def ladder():
    f = Fig(420, 150)
    for i, (e, t) in enumerate(zip(range(3, -4, -1), ('1000', '100', '10', '1', '0.1', '0.01', '0.001'))):
        x = 34 + i * 58.6
        f.rect(x - 27, 48, 54, 66, C.peach if e > 0 else C.gold if e == 0 else C.mint, C.ink, 1.4, r=6)
        f.text(x - 8, 77, '10', 18, True).text(x + 3, 67, str(e).replace('-', '−'), 14, True, 'start')
        f.text(x, 105, t, 17)
        if i < 6:
            f.arc_arrow(x + 4, x + 54, 44, 14, '÷10', C.teal, 1.8, 16)
    f.text(210, 140, 'each step down divides by ten', 17)
    f.save('ch03b-ladder.svg')


def line_billion():
    f = Fig(400, 92)
    f.numberline(24, 352, 48, [(0, '0'), (1, '1 billion')], arrows=False, size=17)
    for k, v in MARKS.items():
        x = 24 + 328 * v
        f.circle(x, 48, 4.5, C.orange).text(x, 32, k, 19, True, color=C.orange)
    f.save('ch03b-line-billion.svg')


# ---- Boss Level ----
HEART = ('.#.#.', '#####', '#####', '.###.', '..#..')


def heart():
    f = Fig(320, 320)
    for k, c in enumerate(''.join(HEART)):
        x, y = 10 + 60 * (k % 5), 10 + 60 * (k // 5)
        f.rect(x, y, 60, 60, C.ink if c == '#' else C.white, C.gray, 1.5)
        col = C.white if c == '#' else C.ink
        f.text(x + 30 - 3 * len(str(k)), y + 38, '2', 22, True, color=col).text(x + 37 - 3 * len(str(k)), y + 27, k, 14, True, 'start', col)
    f.save('ch03b-heart.svg')


def strip3(f, x, y, bits, u=30):
    for i, b in enumerate(bits):
        f.rect(x + i * u, y, u, u, C.ink if b else C.white, C.gray, 1.6)


def doubling():
    f = Fig(400, 226)
    f.text(56, 24, '2 pixels', 18, True).text(200, 24, 'new one off', 18, True).text(334, 24, 'new one on', 18, True)
    for r in range(4):
        two = (r & 1, r >> 1)
        y = 42 + r * 45
        strip3(f, 26, y, two)
        strip3(f, 155, y, two + (0,))
        strip3(f, 289, y, two + (1,))
        f.arrow(98, y + 15, 142, y + 15)
    f.save('ch03b-doubling.svg')


AREA = ((30, 6), (20, 4))


def area():
    f = Fig(400, 262)
    (a, b), (c, d) = AREA
    u, x0, y0 = 9.2, 48, 34
    for i, (w, x) in enumerate(((a, x0), (b, x0 + a * u))):
        for j, (h, y) in enumerate(((c, y0), (d, y0 + c * u))):
            f.rect(x, y, w * u, h * u, [[C.peach, C.white], [C.white, C.mint]][i][j], C.ink, 1.6)
            f.text(x + w * u / 2, y + h * u / 2 + 7, [['600', '?'], ['?', '24']][i][j], 21, True)
        f.text(x + w * u / 2, y0 - 10, [str(a), '?'][i], 20, True, color=C.orange)
    f.text(x0 - 22, y0 + c * u / 2 + 7, str(c), 20, True, color=C.orange).text(x0 - 22, y0 + c * u + d * u / 2 + 7, d, 20, True, color=C.orange)
    f.save('ch03b-area.svg')


if __name__ == '__main__':
    boxes(); read_boxes(); wrong_side(); billion(); ladder(); line_billion(); heart(); doubling(); area()
