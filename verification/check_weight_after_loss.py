"""Check a finite weight-measurement SDP witness and the two-loss tuple law."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import perm


def check_one_bit():
    """Three uniform +/- queries leave one intact copy of the input bit."""
    # Each of the four hidden branches has mass 1/8 on each parity.
    # B_w = r_w r_w^T / 16 for r_w = (1, (-1)^w), hence B_w is PSD.
    signs = ((1, 1), (1, -1))
    for lost in combinations(range(3), 2):
        mass = Counter()
        for word in product(range(2), repeat=3):
            hidden = tuple(word[i] for i in lost)
            mass[hidden, sum(word) % 2] += Fraction(1, 8)
        for hidden in product(range(2), repeat=2):
            for i, j in product(range(2), repeat=2):
                total = sum(Fraction(r[i] * r[j], 16) for r in signs)
                assert total == (mass[hidden, i] if i == j else 0)
        for x, w in product(range(2), repeat=2):
            inner = sum(a * b for a, b in zip(signs[x], signs[w]))
            assert 4 * Fraction(inner**2, 16) == int(w == x)


def padded_words(addresses, masks, calls):
    """Minus at i is i. Plus at i is n+i. All ordering weights are exact."""
    for mask in masks:
        doubles, extra = divmod(calls - len(mask), 2)
        outside = sorted(set(addresses) - set(mask))
        pads = list(combinations(outside, doubles))
        for pad in pads:
            extras = [()]
            if extra:
                extras = [(len(addresses) + i,) for i in outside if i not in pad]
            for plus in extras:
                words = sorted(set(permutations(mask + pad * 2 + plus)))
                prob = Fraction(1, len(masks) * len(pads) * len(extras) * len(words))
                for word in words:
                    yield word, mask, prob


def predicted_distinct_law(addresses, masks, calls):
    """Joint probability of a mask and an ordered pair of distinct minuses."""
    expected = Counter()
    for mask in masks:
        doubles = (calls - len(mask)) // 2
        for i, j in permutations(addresses, 2):
            r = (i not in mask) + (j not in mask)
            moment = Fraction(2**r * perm(doubles, r), perm(len(addresses) - len(mask), r))
            if moment:
                expected[mask, i, j] = moment / (len(masks) * calls * (calls - 1))
    return expected


def check_padded_words():
    n, calls, prime = 7, 4, 17
    addresses = tuple(range(1, n + 1))
    masks = [s for k in range(calls + 1) for s in combinations(addresses, k)]
    pairs = tuple(combinations(range(calls), 2))
    branches = {pair: Counter() for pair in pairs}
    single = {pair: {} for pair in pairs}
    failure = {}
    support = set()
    for word, mask, prob in padded_words(addresses, masks, calls):
        assert word not in support
        support.add(word)
        assert tuple(i for i in addresses if word.count(i) % 2) == mask
        c0 = sum(word) % prime
        c1 = sum((j + 1) * x for j, x in enumerate(word)) % prime
        for a, b in pairs:
            visible = tuple((j, x) for j, x in enumerate(word) if j not in (a, b))
            total = (c0 - sum(x for j, x in visible)) % prime
            moment = (c1 - sum((j + 1) * x for j, x in visible)) % prime
            y = (moment - (a + 1) * total) * pow(b - a, -1, prime) % prime
            x = (total - y) % prime
            assert (x, y) == (word[a], word[b])
            branches[a, b][mask, x, y] += prob
            old, old_mask = single[a, b].setdefault((visible, c0), (word, mask))
            if old_mask != mask:
                failure.setdefault((a, b), (old, word, c0))

    expected = predicted_distinct_law(addresses, masks, calls)
    assert sum(expected.values()) == Fraction(73, 99)
    assert len(masks) == 99 and len(support) == 8106
    for pair, law in branches.items():
        assert sum(law.values()) == 1
        assert law == branches[pairs[0]]
        distinct = {
            (mask, i, j): weight
            for (mask, i, j), weight in law.items()
            if i != j and max(i, j) <= n
        }
        assert distinct == expected
        assert pair in failure
    print(f"{len(masks)} masks, {len(support)} tuples, {len(pairs)} erased pairs.")
    print(f"Exact laws agree. Distinct minus probability = {sum(expected.values())}.")
    print(f"Two checksums recovered all {len(support) * len(pairs)} ordered erasures.")
    print(f"Sum alone fails for all pairs. Example at ports 1,2 (words, sum): {failure[0, 1]}")


if __name__ == "__main__":
    check_one_bit()
    print("One-bit SDP witness passed for every lost pair.")
    check_padded_words()
