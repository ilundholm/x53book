"""Recomputes the numbers and claims in Section 8.3 and checks that key values still appear in the source."""
import re
from math import isqrt
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch08' / 'the-locker-problem.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


factors = lambda n: [d for d in range(1, n + 1) if n % d == 0]
words = lambda xs: ', '.join(map(str, xs[:-1])) + f' and {xs[-1]}'
issq = lambda n: isqrt(n) ** 2 == n


def hall(n, who=lambda s: True, stop=None):
    door = [False] * (n + 1)
    for s in range(1, (stop or n) + 1):
        if who(s):
            for k in range(s, n + 1, s):
                door[k] = not door[k]
    return [k for k in range(1, n + 1) if door[k]]


def expo(n):
    out, p = {}, 2
    while n > 1:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1; n //= p
        p += 1
    return out


def count(n):
    c = 1
    for e in expo(n).values():
        c *= e + 1
    return c


# play and the theorems
full = hall(100)
assert full == [k * k for k in range(1, 11)]; has(words(full))
assert [k for k in hall(100, stop=6) if k <= 6] == [1, 4] and hall(121)[-1] == 121
for n in range(1, 3000):
    f = factors(n)
    assert (len(f) % 2 == 1) == issq(n) and count(n) == len(f)
    assert issq(n) == all(e % 2 == 0 for e in expo(n).values())
assert len(factors(24)) == 8 and len(factors(36)) == 9 and factors(36)[4] == 6 and 24 % 6 == 0 and 24 % 7

# the menu
menu = [[2**a * 3**b for a in range(4)] for b in range(3)]
assert sorted(sum(menu, [])) == factors(72) and len(factors(72)) == 12
shown = [[c if c == '?' else int(c) for c in re.findall(r'<cell>([\d?]+)</cell>', r)] for r in re.findall(r'<row>(.*?)</row>', T)]
assert len(shown) == 3 and all(s in ('?', m) for a, b in zip(shown, menu) for s, m in zip(a, b)) and all(len(a) == 4 for a in shown)
assert [m for a, b in zip(shown, menu) for s, m in zip(a, b) if s == '?'] == [6, 36, 72]; has('6, 36 and 72')
assert 5**4 * 7**2 == 30625 and len(factors(30625)) == 15; has('30,625')
assert expo(360) == {2: 3, 3: 2, 5: 1} and len(factors(360)) == 24

# lens
pairs = lambda n: [(d, n // d) for d in factors(n) if d * d <= n]
assert pairs(36) == [(1, 36), (2, 18), (3, 12), (4, 9), (6, 6)] and pairs(40) == [(1, 40), (2, 20), (4, 10), (5, 8)] and 49 > 40 > 36
assert len(factors(12)) == 6 and len(factors(97)) == 2
assert all(set(factors(n)) < set(factors(n * k)) for n in range(1, 60) for k in range(2, 8))
assert [len(factors(n)) for n in (7, 12, 16)] == [2, 6, 5] and [k for k in (7, 12, 16) if k in hall(20)] == [16]

# check yourself
assert len(factors(48)) == 10 and len(pairs(48)) == 5; has('answer="10"')
assert [n for n in (1, 49, 51, 53) if len(factors(n)) == 2] == [53]
assert [n for n in (144, 200, 225, 250, 324) if n in hall(500)] == [144, 225, 324] and (12**2, 15**2, 18**2, 14**2, 16**2) == (144, 225, 324, 196, 256)
assert factors(4) == [1, 2, 4] and [len(factors(n)) for n in (13, 25, 27, 16)] == [2, 3, 4, 5]
assert len(hall(1000)) == 31 and 31**2 == 961 and 32**2 == 1024; has('answer="31"')

# practice
for n in (40, 64):
    has(', '.join(map(str, factors(n))))
assert pairs(64) == [(1, 64), (2, 32), (4, 16), (8, 8)]
assert len(factors(100)) == 9 and factors(100)[4] == 10; has(words(factors(100)))
assert [len(factors(n)) for n in (45, 100, 2**5 * 7, 3 * 5 * 11 * 13)] == [6, 9, 12, 16]
three = [n for n in range(1, 101) if len(factors(n)) == 3]
assert three == [4, 9, 25, 49]; has(words(three))
assert factors(84)[-2] == 42 and factors(91)[-2] == 13
rows = lambda n: [(r, n // r) for r in factors(n) if r >= 3 and n // r >= 3]
assert rows(48) == [(3, 16), (4, 12), (6, 8), (8, 6), (12, 4), (16, 3)] and rows(49) == [(7, 7)] and len(rows(48)) - len(rows(49)) == 5; has('cost the photographer five choices')
assert sorted(set(factors(24)) - set(factors(12))) == [8, 24]; has(words(factors(24)))
assert [n for n in range(380, 460) if sum(issq(k) for k in range(1, n + 1)) == 20] == list(range(400, 441))
odd, even = hall(100, lambda s: s % 2), hall(100, lambda s: s % 2 == 0)
assert set(odd) == {k for k in range(1, 101) if issq(k) or (k % 2 == 0 and issq(k // 2))} and set(even) == {k for k in range(2, 101, 2) if issq(k // 2)}
has(words(odd), words(even)); assert set(odd) ^ set(even) == set(full)

# Praxis
assert [n for n in (45, 50, 64, 72) if len(factors(n)) % 2] == [64] and pairs(45) == [(1, 45), (3, 15), (5, 9)] and len(factors(64)) == 7
assert sorted(set(factors(28)) - {1, 2, 4, 7, 28}) == [14]
assert pairs(30) == [(1, 30), (2, 15), (3, 10), (5, 6)] and len(factors(30)) == 8
assert all(len(factors(p**3)) == 4 for p in (2, 3, 5, 7, 11))
labels = re.findall(r'\blabel="([^"]+)"', T)
assert len(labels) == len(set(labels))
print('the-locker-problem: math ok')
