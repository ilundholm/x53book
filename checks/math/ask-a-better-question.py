"""Recomputes the numbers and claims in Ask a Better Question."""
import random
import sys
from fractions import Fraction as F
from itertools import combinations
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'assets' / 'img'))
T = (ROOT / 'source' / 'ch10' / 'ask-a-better-question.ptx').read_text(encoding='utf-8')


def has(*xs):
    for x in xs:
        assert x in T, x


pc = lambda a, b: F(100 * a, b)

# the online poll
assert 430 + 570 == 1000 and 188 + 12 == 200 and pc(188, 200) == 94 and pc(430, 1000) == 43
has('<cell>430</cell><cell>188</cell>', '<cell>570</cell><cell>12</cell>', 'announces that 94%')
# simulate the page's rule (a fan is 21 times as likely to answer): averages above 90, polls of 50 mostly above 85
r = random.Random(1)
crowd = [1] * 430 + [0] * 570


def poll(n):
    s = sorted((-r.expovariate(21 if y else 1), y) for y in crowd)[-n:]     # the first n to answer
    return 100 * sum(y for _, y in s) / n


for n in (10, 50, 200):
    v = [poll(n) for _ in range(400)]
    assert 90 < sum(v) / 400 < 96, (n, sum(v) / 400)
    if n == 50:
        assert sum(x > 85 for x in v) > 370


# names from a hat: exact chances
def hat(n, lo, hi):
    return float(F(sum(comb(430, k) * comb(570, n - k) for k in range(n + 1) if lo <= pc(k, n) <= hi), comb(1000, n)))


assert hat(10, 10, 80) > .98 and hat(200, 36, 50) > .97 and hat(200, 38, 48) < .95

# housemates and friends: every sample
for yes, n, want, each in (('AB', 5, [100] + [50] * 6 + [0] * 3, 4), ('A', 4, [50] * 3 + [0] * 3, 3)):
    names = 'ABCDE'[:n]
    prs = list(combinations(names, 2))
    got = [pc(sum(p in yes for p in q), 2) for q in prs]
    assert sorted(got, reverse=True) == want and sum(got) / len(got) == pc(len(yes), n)
    assert all(sum(p in q for q in prs) == each for p in names)
assert 100 + 6 * 50 == 400 and len(list(combinations('ABCDE', 2))) == 10
# the theorem, brute force on many small populations
for t in range(60):
    pop = [r.randint(0, 1) for _ in range(r.randint(2, 8))]
    for k in range(1, len(pop) + 1):
        s = [pc(sum(q), k) for q in combinations(pop, k)]
        assert sum(s) / len(s) == pc(sum(pop), len(pop))

# lens, check yourself, practice, Praxis
assert F(50000, 900) > 50
assert F(14, 40) == F(35, 100) and F(14, 40) * 480 == 168 and 480 / 40 == 12 and 480 - 168 == 312 and 14 + 440 == 454; has('answer="168"')
assert pc(27, 75) == 36 and F(27, 75) == F(9, 25) and F(27, 75) * 1200 == 432
from figs_ch10a import concert, BY_COLUMN
on = concert()
assert len(on) == 36 == sum(BY_COLUMN) and pc(sum(c < 2 for c, j in on), 20) == 85 and pc(sum(j >= 8 for c, j in on), 20) == 35
has('17 of 20, or 85%', '7 of 20, or 35%', '36 of the 100')
fam = [1, 1, 2, 6]
assert pc(sum(x > 3 for x in fam), 4) == 25 and sum(fam) == 10 and pc(sum(x for x in fam if x > 3), 10) == 60
assert F(4, 60) == F(1, 15) and 1500 / 60 == 25 and F(4, 60) * 1500 == 100 and 1500 - 100 == 1400; has('answer="100"')
print('ask-a-better-question: math ok')
