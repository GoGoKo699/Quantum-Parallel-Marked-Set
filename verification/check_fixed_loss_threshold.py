"""Exact finite checks for three losses and the fixed-loss construction."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, permutations
from math import comb, factorial, gcd, perm, prod


def partitions(total, limit, length):
    """Positive parts, in nonincreasing order."""
    if total == 0:
        yield ()
    elif length:
        for first in range(min(total, limit), 0, -1):
            for rest in partitions(total - first, first, length - 1):
                yield (first,) + rest


def histograms(n, t, limit):
    for parts in partitions(t, limit, n):
        yield parts + (0,) * (n - len(parts))


@cache
def assignments(counts, repeats):
    """Number of ways to assign hidden letters to distinct addresses."""
    return sum(prod(perm(a, b) for a, b in zip(choice, repeats))
               for choice in permutations(counts, len(repeats)))


def overlaps(counts, losses, marks):
    """Direct hidden-tuple rows up to symmetry. All input counts are sorted."""
    n = len(counts)
    rows = []
    for size in range(2, 2 * marks + 1, 2):
        differences = []
        for indices in combinations(range(n), size):
            inside = tuple(counts[i] for i in indices)
            outside = tuple(counts[i] for i in range(n) if i not in indices)
            differences.append(((-1) ** sum(inside), inside, outside))
        for hits in range(losses + 1):
            for a in partitions(hits, hits, size):
                for b in partitions(losses - hits, losses - hits, n - size):
                    rows.append(sum(sign * assignments(inside, a) *
                                    assignments(outside, b)
                                    for sign, inside, outside in differences))
    return rows


def moments(c):
    signs = [(-1) ** x for x in c]
    x = sum(signs)
    u = sum(a * s for a, s in zip(c, signs))
    d = sum(perm(a, 2) for a in c)
    v = sum(perm(a, 2) * s for a, s in zip(c, signs))
    f = sum(perm(a, 3) for a in c)
    w = sum(perm(a, 3) * s for a, s in zip(c, signs))
    t, base = sum(c), x * x - len(c)
    return [base, d * base, f * base, x*u - t, x*v - d, x*w - f,
            d*(x*u - t), u*u - d - t, u*v - f - 2*d]


def independent(rows):
    """Select original independent rows by integer elimination."""
    basis = {}
    for row in rows:
        values = list(row)
        for i, pivot in basis.items():
            if values[i]:
                values = [pivot[i]*v - values[i]*p for v, p in zip(values, pivot)]
                scale = gcd(*values)
                if scale:
                    values = [v // scale for v in values]
        if any(values):
            basis[next(i for i, v in enumerate(values) if v)] = values
            yield row


def solve(matrix, rhs):
    a = [list(map(F, row)) + [F(b)] for row, b in zip(matrix, rhs)]
    for i, row in enumerate(a):
        divisor = row[i]  # Positive definite Gram matrix.
        assert divisor > 0
        a[i] = [x / divisor for x in row]
        for j in range(len(a)):
            if j != i:
                a[j] = [x - a[j][i]*y for x, y in zip(a[j], a[i])]
    return [row[-1] for row in a]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def check_three():
    patterns = list(histograms(10, 9, 9))
    direct = list(zip(*(overlaps(c, 3, 1) for c in patterns)))
    reduced = list(zip(*(moments(c) for c in patterns)))
    assert len(patterns) == 30 and len(direct) == len(reduced) == 9
    for rows in [direct, reduced, direct + reduced]:
        assert len(list(independent(rows))) == 9
    weights = [5, 4, 27, 33, 104, 171, 104]
    assert sum(weights) == 448
    profiles = ["5111", "44", "41111", "3311", "22211", "221111", "2111111"]
    counts = [tuple(map(int, p.ljust(8, "0"))) for p in profiles]
    assert all(sum(c) == 8 for c in counts)
    for row in zip(*(overlaps(c, 3, 1) + moments(c) for c in counts)):
        assert dot(row, weights) == 0
    print("Three losses: both row spaces have rank 9, exact eight-address probe.")


def check_limit():
    def polynomial(k, a):
        return k*(k+1)*a*a + (3*k+1)*a + 3-k

    left, right = F(14928, 100000), F(14929, 100000)
    assert polynomial(12, left) < 0 < polynomial(12, right)
    for a in [left, right]:
        vertex = (1 - (3+a)*a)/(2*a*a)
        assert F(1188, 100) < vertex < F(1190, 100)
    # The five limiting profiles at a = 0.14, just inside feasibility.
    a = F(14, 100)
    vectors, triangle = [], []
    for sign, k, x in [(1, 12, F(1, 12)), (-1, 1, 1), (1, 1, 0),
                       (1, 1, F(1, 2)), (1, 1, 1)]:
        u = a + 2 * (sign == -1)
        d, f = k*x*x, k*x**3
        v, w = sign*d, sign*f
        g, h = u*u - d, u*v + f
        triangle.append((g, h))
        for z in [0, 2, -2]:
            y = z*z - 1
            row = list(map(F, [y, y*d, y*f, -z*u, z*v, z*w, -z*d*u, g, -h]))
            denominator = prod(entry.denominator for entry in row)
            vectors.append([int(denominator * entry) for entry in row])
    assert len(list(independent(vectors))) == 9
    (g1, h1), (g2, h2), (g3, h3) = triangle[:3]
    assert h1 > 0 > h2 and h3 == 0
    assert (-h2)*g1 + h1*g2 < 0 < g3
    print("Sharp constant: vertex bracketed, the fifteen limit vectors span 9D.")


def check_alphabet():
    for h in [200, 400, 800]:
        nodes = [0, 1, 2] + [(j-2)*h + j % 2 for j in range(3, 10)]
        masses = [F(1, prod(abs(x-y) for y in nodes if y != x)) for x in nodes]
        for j in range(9):
            assert dot(masses, [(-1)**x * x**j for x in nodes]) == 0
        mu = dot(masses, nodes) / sum(masses)
        assert 1 < mu < F(6, 5)
    print("Alternating nodes: moments 0 through 8 vanish for three spacings.")


def check_correction():
    """Equal node spacing gives binomial masses before conditioning."""
    n, cap, losses, marks = 7, 8, 4, 3
    t = n*cap // 2
    counts = list(histograms(n, t, cap))
    masses = []
    for c in counts:
        orders = factorial(n) // prod(factorial(a) for a in Counter(c).values())
        masses.append(orders * prod(comb(cap, k) for k in c))
    assert sum(masses) == comb(n*cap, t)
    rows = list(zip(*(overlaps(c, losses, marks) for c in counts)))
    selected = list(independent(rows))
    assert (len(counts), len(rows), len(selected)) == (289, 48, 46)
    residuals = [dot(r, masses) for r in selected]
    assert any(residuals)
    gram = [[sum(x*y*m for x, y, m in zip(r, s, masses)) for s in selected]
            for r in selected]
    coeff = solve(gram, residuals)
    factors = [1 - dot(coeff, col) for col in zip(*selected)]
    assert min(factors) > 0, min(factors)
    repaired = [m * f for m, f in zip(masses, factors)]
    assert all(dot(r, repaired) == 0 for r in rows)
    print(f"Conditional repair: {len(counts)} histograms, "
          f"{len(rows)} overlap rows, rank {len(selected)}, all weights positive.")


if __name__ == "__main__":
    check_three()
    check_limit()
    check_alphabet()
    check_correction()
