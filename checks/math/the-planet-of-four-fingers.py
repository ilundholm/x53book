"""Recomputes the numbers and claims in The Planet of Four Fingers, and checks that key values still appear in the source."""
from itertools import product
from pathlib import Path

T = (Path(__file__).resolve().parents[2] / 'source' / 'ch01' / 'the-planet-of-four-fingers.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


def base(n, b):
    s = ''
    while n:
        s, n = str(n % b) + s, n // b
    return s or '0'


val = lambda s, b: sum(int(d) * b**i for i, d in enumerate(reversed(s)))

# play
assert val('213', 4) == 39 == 2 * 16 + 4 + 3
assert base(64 - 1, 4) == '333' and [base(v, 4) for v in (4, 16, 64)] == ['10', '100', '1000']
assert val('23', 4) < 16

# the table of tags
rows = {b: [str(val(t, b)) if max(map(int, t)) < b else 'never!' for t in ('10', '34', '100', '123')] for b in (4, 5, 10)}
for r in rows.values():
    has(''.join(f'<cell>{x}</cell>' for x in r))

# the Fewest Coins Theorem by brute force, for bases 2 to 5: one way with every pile under b, and it alone has the fewest coins
for b in (2, 3, 4, 5):
    coins, top = [b * b, b, 1], b**3 - 1
    ways = {}
    for p in product(range(b), range(b * b), range(top + 1)):
        s = sum(k * v for k, v in zip(p, coins))
        if s <= top:
            ways.setdefault(s, []).append(p)
    for s in range(top + 1):
        small = [w for w in ways[s] if max(w) < b]
        assert len(small) == 1 and ''.join(map(str, small[0])).lstrip('0') == base(s, b).lstrip('0')
        m = min(map(sum, ways[s]))
        assert [w for w in ways[s] if sum(w) == m] == small
assert 3 * 4 + 3 * 1 == 15
assert (3, 4, 7) == (347 // 100, 347 // 10 % 10, 347 % 10)

# regrouping
assert (val('23', 4), val('12', 4)) == (11, 6) and base(17, 4) == '101'
assert 100 + 30 + 4 == 130 + 4 == 100 + 20 + 14 == 134
assert 200 + 90 + 12 == 302 and 302 - 45 == 257 and (2, 9 - 4, 12 - 5) == (2, 5, 7)

# base two
assert [format(n, '05b') for n in (5, 12, 21)] == ['00101', '01100', '10101']; has('00101, 01100 and 10101')
assert sum((16, 8, 4, 2, 1)) == 31 and len({sum(p) for p in product(*[(0, v) for v in (16, 8, 4, 2, 1)])}) == 32
for i in range(5):
    flips = [n for n in range(1, 33) if (n >> i ^ (n - 1) >> i) & 1]
    assert flips == list(range(2**i, 33, 2**i))
assert bin(15 ^ 16).count('1') == 5
assert ord('A') == 65 and format(65, '08b') == '01000001'

# lens
assert 30 + 22 == 52 and 4 + 5 == 9 and 3 + 15 == 18 and 30 + 15 == 45
assert val('230', 4) == 44 == 11 * 4

# check yourself
assert val('231', 4) == 45 and 2 + 3 + 1 == 6 and 2 * 4 + 3 * 4 + 1 == 21; has('answer="45"')
assert 2 * 16 + 4 * 4 + 1 == val('301', 4) and val('12', 4) == 6
assert base(val('133', 4) + 1, 4) == '200' and base(val('333', 4) + 1, 4) == '1000'
assert 400 + 110 + 18 == 528 and 400 + 110 + 8 == 518 and 400 + 110 + 28 == 538; has('answer="18"')
assert [val('22', b) for b in (4, 5, 8, 10)] == [10, 12, 18, 22]
assert val('30', 4) == 12 and val('30', 5) == 15

# practice
assert [base(n, 4) for n in (14, 39, 80, 200)] == ['32', '213', '1100', '3020'] and [sum(map(int, base(n, 4))) for n in (14, 39, 80, 200)] == [5, 6, 2, 5]
assert val('132', 4) == 30 and val('33', 4) == 15 and base(45, 4) == '231' and base(64 - 45, 4) == '103' and 19 == 16 + 3 and val('231', 4) + 3 == val('300', 4) and 48 + 16 == 64
ways = [(t, 52 - 10 * t) for t in range(6)]
assert len(ways) == 6 and sorted(ways, reverse=True) == [(5, 2), (4, 12), (3, 22), (2, 32), (1, 42), (0, 52)] and 52 - 17 == 35
assert [t for t, o in ways if t >= 1 and o >= 7] == [1, 2, 3, 4]
assert int('10110', 2) == 22 and int('01101', 2) == 13 and format(35, 'b') == '100011'
assert 10 * 100 + 20 + 4 == 1000 + 24 == 1024
assert [b for b in range(3, 30) if b * b + 2 == 27] == [5] and [b for b in range(2, 40) if 27 % b == 0] == [3, 9, 27] and [base(27, 3), base(27, 9)] == ['1000', '30']
assert val('310', 4) == 4 * val('31', 4) and val('3100', 4) == 16 * val('31', 4)
sums = {sum(p) for p in product(*[(0, v) for v in (1, 2, 4, 8, 16)])}
assert set(range(1, 32)) <= sums and 2**5 - 1 == 31

# Praxis
assert 200 + 140 + 6 == 346 and 2 + 14 + 6 == 22; has('answer="346"')
assert [430, 3000 + 1300, 4000 + 3000, 4200 + 10] == [430, 4300, 7000, 4210]
assert [400 + 100 + 10, 510, 400 + 90 + 10, 400 + 90 + 9] == [510, 510, 500, 499]
print('the-planet-of-four-fingers: math ok')
