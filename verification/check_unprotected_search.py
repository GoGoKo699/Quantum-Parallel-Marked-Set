"""Verify deletion and all branch Gram entries using integer sign counts."""

from fractions import Fraction
from itertools import combinations, permutations
from math import lcm


def rotations(word):
    for k in range(len(word)):
        yield word[k:] + word[:k]


def hadamard(n):
    # Paley's construction at twelve tests a nonbinary order as well.
    if n == 12:
        residues = {x*x % 11 for x in range(1, 11)}
        return [[1]*n] + [
            [1] + [1 if (j-i) % 11 in residues else -1 for j in range(11)]
            for i in range(11)
        ]
    assert n & (n-1) == 0
    return [[(-1)**((i & j).bit_count()) for j in range(n)] for i in range(n)]


def matrix_probe(n):
    matrix = hadamard(n)
    for a, b in combinations(matrix, 2):
        assert sum(x*y for x, y in zip(a, b)) == 0
    words = [(j,)*(n//2) for j in range(n)]
    for row in matrix[1:]:
        for sign in (-1, 1):
            block = tuple(j for j, entry in enumerate(row) if entry == sign)
            assert len(block) == n//2
            words.extend(rotations(block))
    assert len(words) == n*n
    return [(word, Fraction(1, n*n)) for word in words]


def projections(word):
    return [(i, word[:i] + word[i+1:]) for i in range(len(word))]


def small_probe(n):
    # Total masses of the constant, all-distinct and remaining classes.
    t, constant, distinct, remainder = {
        9: (5, Fraction(1, 21), Fraction(5, 6), Fraction(5, 42)),
        10: (6, Fraction(1, 16), Fraction(9, 16), Fraction(3, 8)),
        11: (6, Fraction(1, 14), Fraction(3, 4), Fraction(5, 28)),
    }[n]
    labels = range(n)
    weights = [((j,)*t, constant/n) for j in labels]
    used = {p for w, _ in weights for p in projections(w)}
    if n == 9:
        other = [(a,) + ((a+b) % n, (a-b) % n)*2
                 for a in labels for b in range(1, 5)]
    else:
        other = [(a, a, a) + singles for a in labels
                 for singles in combinations([x for x in labels if x != a], t-3)]
    for multisets, mass in [(list(combinations(labels, t)), distinct), (other, remainder)]:
        probability = mass / (t * len(multisets))
        for multiset in multisets:
            for word in sorted(set(permutations(multiset))):
                # Previously chosen words are closed under cyclic shifts.
                if used.isdisjoint(projections(word)):
                    for shift in rotations(word):
                        assert used.isdisjoint(projections(shift))
                        used.update(projections(shift))
                        weights.append((shift, probability))
                    break
            else:
                raise AssertionError((n, multiset))
    return weights


def verify(n, probe):
    """Recompute every projection and sign independently of the chosen orders."""
    denominator = lcm(*(p.denominator for _, p in probe))
    ports = len(probe[0][0])
    assert sum(p for _, p in probe) == 1
    assert all(p > 0 and len(w) == ports for w, p in probe)
    pairs = list(combinations(range(n), 2))
    for i in range(ports):
        seen = set()
        mass = [0]*n
        grams = [[0]*len(pairs) for _ in range(n)]
        for word, p in probe:
            y = word[i]
            remaining = tuple(x for j, x in enumerate(word) if i != j)
            assert remaining not in seen
            seen.add(remaining)
            units = int(p * denominator)
            mass[y] += units
            signs = [1]*n
            for x in word:
                signs[x] = -signs[x]
            for col, (j, k) in enumerate(pairs):
                grams[y][col] += units * signs[j] * signs[k]
        for y in range(n):
            assert n * mass[y] == denominator
            assert not any(grams[y])
    print(f"N={n}, ports={ports}, words={len(probe)}, "
          f"conditional off-diagonal sums={ports*n*len(pairs)}: exact")


if __name__ == "__main__":
    for size in (8, 9, 10, 11, 12, 16, 32):
        verify(size, small_probe(size) if size in (9, 10, 11) else matrix_probe(size))
