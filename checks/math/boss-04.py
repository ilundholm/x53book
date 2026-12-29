"""Plays the Chapter 4 Dish Game one word at a time, recomputes the exercises, and checks that key values still appear in the source."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
T = (ROOT / 'source' / 'ch04' / 'boss-level.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def play(p, words):
    """Point at people one at a time. Returns the order they go free, who does the dishes, and the words each person got in round 1."""
    here = set(range(1, p + 1)); at = 1; out = []; first = None
    step = lambda k: k % p + 1
    while len(here) > 1:
        got = Counter(); w = 0
        while True:
            if at in here:
                w += 1; got[at] += 1
                if w == words:
                    break
            at = step(at)
        here.discard(at); out.append(at); first = first or dict(got)
        while at not in here:
            at = step(at)
    return out, here.pop(), first


assert play(5, 26) == ([1, 3, 5, 4], 2, {1: 6, 2: 5, 3: 5, 4: 5, 5: 5}); has('in the order 1, 3, 5, 4')
assert [divmod(26, k) for k in (5, 4, 3, 2)] == [(5, 1), (6, 2), (8, 2), (13, 0)]
assert play(5, 4218)[:2] == ([3, 5, 4, 2], 1) and [divmod(4218, k) for k in (5, 4, 3, 2)] == [(843, 3), (1054, 2), (1406, 0), (2109, 0)]
assert 42 - 40 == 2 and 4 * 4218 == 16872 and 112 < 16872 / 150 < 113; has('16{,}872', 'about 112 minutes', 'Nearly 2 hours')
for p in range(2, 7):
    assert play(p, 60)[1] == 1 and play(p, 61)[0][0] == 1 and 60 % p == 0 and 61 % p == 1
assert [n for n in range(1, 60) if play(5, n)[1] == 1][0] == 4; has('The shortest is 4 words')
dish = {n: play(5, n)[1] for n in range(1, 61)}
assert Counter(dish.values()) == Counter({k: 12 for k in range(1, 6)}) and [dish[n] for n in (1, 13, 25, 37, 49)] == [5, 2, 4, 1, 3]
assert all((dish[n + 12] - dish[n]) % 5 == 2 for n in range(1, 49)) and all({dish[n + 12 * k] for k in range(5)} == {1, 2, 3, 4, 5} for n in range(1, 13))
has('5, 2, 4, 1 and 3', 'exactly 12 times')

# Teach It
assert F(25, 4) == F(625, 100) and divmod(25, 4) == (6, 1) and 24 // 4 == 6 and divmod(22, 6) == (3, 4) and divmod(50, 6) == (8, 2) and 24 - 16 == 8

# mixed practice
assert 96 // 8 == 12 and 48 // 8 == 6 and divmod(19, 4) == divmod(23, 5) == (4, 3) and F(19, 4) > F(23, 5)
assert 1836 == 17 * 108 and 1836 - 1700 == 136 == 17 * 8 and 2149 == 7 * 307 and 37 * 7 == 259 and 3224 == 8 * 403
msg, t = 1, 0
while t < 3600:
    t += 20; msg = msg % 7 + 1
assert msg == 6 and divmod(180, 7) == (25, 5); has('Message 6')
assert (240 * 4 - 360) / 3 == 200 and 240 * 4 == 960
assert all((n % 3, 2 * n % 9, 3 * n % 9) == (1, 8, 3) for n in range(4, 900, 9)) and [4, 13, 22] == list(range(4, 23, 9)); has('1; 8; 3')

# Praxis
assert divmod(200, 18) == (11, 2) and 11 * 18 == 198 and 60 / 5 == 12 and 20 * 9 + 7 == 187 and 20 * 7 + 9 == 149 and 20 + 63 == 83 and 27 * 9 == 243
assert 396 / 4 == 99 == 792 / 8 and 3 * 24 - 8 == 64 and 64 / 16 == 4 and 72 / 16 == 4.5 and (24 - 8) / 16 == 1 and 5628 == 804 * 7
has('answer="12"', 'answer="4"')
print('boss-04: math ok')
