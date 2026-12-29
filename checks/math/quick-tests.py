"""Recomputes the numbers and claims in Section 8.4 and checks that key values still appear in the source."""
import re
from math import gcd
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch08' / 'quick-tests.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


dig = lambda n: [int(c) for c in str(n)]
ds = lambda n: sum(dig(n))
alt = lambda n: sum(d if i % 2 == 0 else -d for i, d in enumerate(reversed(dig(n))))
D = lambda x: sum(dig(2 * x))
card = lambda s: sum(D(int(c)) if i % 2 else int(c) for i, c in enumerate(reversed(s)))
real = lambda s: card(s) % 10 == 0


def slips(s):
    for i in range(len(s)):
        for v in '0123456789':
            if v != s[i]:
                yield 'one', s[i] + v, s[:i] + v + s[i + 1:]
    for i in range(len(s) - 1):
        if s[i] != s[i + 1]:
            yield 'swap', s[i] + s[i + 1], s[:i] + s[i + 1] + s[i] + s[i + 2:]


# the tests themselves
for n in range(30000):
    for m in (2, 5, 10):
        assert (n % m == 0) == (n % 10 % m == 0)
    assert (n % 4 == 0) == (n % 100 % 4 == 0) and (n % 8 == 0) == (n % 1000 % 8 == 0) and (n % 16 == 0) == (n % 10000 % 16 == 0)
    assert (n % 25 == 0) == (n % 100 in (0, 25, 50, 75))
    assert (n - ds(n)) % 9 == 0 and (n - alt(n)) % 11 == 0
    if n < 100:
        assert (n % 4 == 0) == ((2 * (n // 10) + n % 10) % 4 == 0)
    if 100 <= n < 1000:
        assert (n - (2 * (n // 100) + 3 * (n // 10 % 10) + n % 10)) % 7 == 0

# the gates: every ticket, every slip
for g, ok in (('A', lambda s: int(s) % 9 == 0), ('B', lambda s: int(s) % 11 == 0), ('C', real)):
    got = set()
    for n in range(10000, 100000):
        s = str(n)
        if ok(s):
            got |= {(k, w) for k, w, t in slips(s) if ok(t)}
    if g == 'A':
        assert {w for k, w in got if k == 'one'} == {'09', '90'} and {w for k, w in got if k == 'swap'} == {a + b for a in '0123456789' for b in '0123456789' if a != b}
    if g == 'B':
        assert not got
    if g == 'C':
        assert got == {('swap', '09'), ('swap', '90')}
has('47,106 and 82,350 and 90,639', '81,928 and 30,547 and 62,095')
assert all(n % 9 == 0 for n in (47106, 82350, 90639)) and all(n % 11 == 0 for n in (81928, 30547, 62095))
assert gcd(81928, gcd(30547, 62095)) == 11 and gcd(47106, gcd(82350, 90639)) % 9 == 0

# text
assert 7316 % 4 == 0 and 7316 % 5 and 16 % 4 == 0 and 26 % 4 and 7316 == 73 * 100 + 16 and 1000 == 125 * 8 and 1001 == 91 * 11 and 99 == 9 * 11
assert ds(5214) == 12 and 5214 % 3 == 0 and 5214 % 9
assert alt(81928) == 8 - 2 + 9 - 1 + 8 == 22 and 81928 == 11 * 7448
assert card('70938') == 30 and card('70398') == 27 and real('79038') and not real('71938') and not real('70983') and not real('70398')
assert [n for n in range(40139, 40151) if n % 11 == 0] == [40139, 40150]
assert all(sum(real(str(p) + str(v)) for v in range(10)) == 1 for p in range(1000, 10000))
both = lambda a, b, k: [n for n in range(1, 400) if n % a == 0 and n % b == 0 and n % k]
assert both(4, 6, 24)[:3] == [12, 36, 60] and not both(3, 4, 12) and both(2, 6, 12)[0] == 6 and not both(5, 9, 45) and both(6, 9, 54)[0] == 18
for a in range(2, 25):
    for b in range(2, 25):
        assert (not [n for n in range(1, a * b) if n % a == 0 and n % b == 0]) == (gcd(a, b) == 1)

# lens
assert 43 % 3 and 22 % 4 and [2 * (n // 10) + n % 10 for n in (76, 92, 58, 34)] == [20, 20, 18, 10]
assert 1016 == 8 * 127 and 116 == 14 * 8 + 4

# check yourself
assert [n for n in (413, 528, 7002, 3334, 60111) if n % 3 == 0] == [528, 7002, 60111] and (ds(413), ds(528), ds(7002), ds(3334), ds(60111)) == (8, 15, 9, 13, 9)
assert [d for d in range(10) if (47015 + 100 * d) % 9 == 0] == [1]
assert [alt(n) for n in (18928, 81923, 91828, 81298)] == [8, 17, 22, 8] and [n for n in (18928, 81923, 91828, 81298) if n % 11 == 0] == [91828]

# practice
W = lambda n: [m for m in (2, 3, 4, 5, 6, 8, 9, 10, 11) if n % m == 0]
has(*['; '.join(f'({c}) ' + ', '.join(map(str, W(n))) for c, n in zip('abc', (4620, 8316, 7425)))])
assert (alt(4620), alt(8316), alt(7425), ds(4620), ds(8316), ds(7425)) == (0, 0, 0, 12, 18, 18) and 620 % 8 and 316 % 8
assert [m for m in (8, 9, 11, 12) if 2736 % m == 0] == [8, 9, 12] and alt(2736) == 8 and 800 - 64 == 736 and ds(2736) == 18
assert 125 % 9 == 8 and 125 % 3 == 2
fill = lambda f, m: [d for d in range(10) if f(d) % m == 0]
assert fill(lambda d: 304 + 10 * d, 3) == [2, 5, 8] and fill(lambda d: 510 + d, 4) == [2, 6] and fill(lambda d: 2038 + 100 * d, 6) == [2, 5, 8] and fill(lambda d: 907 + 10 * d, 11) == [5]
assert 10000 == 625 * 16 and 1000 % 16
assert not both(3, 5, 15) and both(3, 6, 18)[0] == 6 and not both(2, 9, 18) and both(2, 10, 20)[0] == 10 and not both(4, 5, 20) and not both(4, 9, 36)


def base4(n):
    d = []
    while n:
        d.append(n % 4); n //= 4
    return d or [0]


for n in range(2000):
    b = base4(n)
    assert (n % 2 == 0) == (b[0] % 2 == 0) and (n % 4 == 0) == (b[0] == 0) and (n % 3 == 0) == (sum(b) % 3 == 0)
assert [10**k % 7 for k in (1, 2, 3)] == [3, 2, 6] and 574 == 7 * 82 and 365 % 7 == 1 and 2 * 3 + 3 * 6 + 5 == 29
assert [D(x) for x in range(10)] == [0, 2, 4, 6, 8, 1, 3, 5, 7, 9] and [D(x) - x for x in range(10)] == [0, 1, 2, 3, 4, -4, -3, -2, -1, 0]

# Praxis
assert [n for n in (2916, 3420, 4518, 5524) if n % 9 == 0 and n % 4 == 0 and n % 5] == [2916] and 3420 % 36 == 0 and ds(5524) == 16
assert 7246 % 3 and 16 % 3 and 36 % 3 == 99 % 3 == 0 and 14 % 3
assert [d for d in range(10) if (2470 + d) % 15 == 0] == [5]
c = [n for n in range(1, 2000) if n % 6 == 0 and n % 10 == 0]
assert c[0] == 30 and all(n % 15 == 0 for n in c) and any(n % 60 for n in c) and any(n % 4 for n in c)
labels = re.findall(r'\blabel="([^"]+)"', T)
assert len(labels) == len(set(labels))

# one dark stick in every bundle: the light ones are nines, and the dark ones are the digit sum
for n in range(1, 10000):
    light = sum(d * (10**i - 1) for i, d in enumerate(reversed(dig(n))))
    assert light % 9 == 0 and n - light == ds(n)
assert 99 + 2 * 9 + ds(125) == 125 and ds(125) == 8 and 8 % 9 == 8 and 8 % 3 == 2; has('<m>1+2+5=8</m>', '<m>5+2+1+4=12</m>')
assert 213 == 2 * 99 + 9 + 6 and ds(213) == 6 == 213 % 9 and 213 % 3 == 0; has('Draw 213', '<m>2+1+3=6</m>')
assert 100 % 8 == 4 and 10 % 4 == 2 and 100 == 25 * 4; has('It leaves 4')
# why Gate B never misses
assert all(k % 11 for k in range(1, 10)) and all(2 * k % 11 for k in range(1, 10)) and {2 * k for k in range(1, 10)} == set(range(2, 19, 2))
print('quick-tests: math ok')
