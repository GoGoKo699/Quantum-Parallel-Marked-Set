"""Verify the two-loss occupancy construction, branch Grams, and survivor overlap."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import factorial, isqrt, perm, prod


def mean_one_pair(low, high):
    """Return weights for a distribution on two distinct points with mean one."""
    assert low <= 1 <= high and low < high
    return {low: Fraction(high - 1, high - low), high: Fraction(1 - low, high - low)}


def second_moment(weights):
    return sum(x * x * weight for x, weight in weights.items())


def orbit_probabilities(address_count):
    """Return t and the probabilities of the sorted multiplicity patterns."""
    n = address_count
    assert n >= 32
    calls = (3 * n + 3) // 4 + 1
    residue = (n - 2 * calls) % 4
    bracket_low = 1 - (1 - residue) % 4
    adjacent = mean_one_pair(bracket_low, bracket_low + 4)
    wide = mean_one_pair(residue - 4, n - 2 * (calls % 2))
    wide_weight = Fraction(
        n - second_moment(adjacent), second_moment(wide) - second_moment(adjacent)
    )
    assert 0 <= wide_weight <= 1

    signed_count_weights = defaultdict(Fraction)
    for distribution, share in ((adjacent, 1 - wide_weight), (wide, wide_weight)):
        for signed_count, probability in distribution.items():
            signed_count_weights[signed_count] += share * probability

    unqueried_count = n - calls
    target_collisions = unqueried_count * (unqueried_count - 1)
    orbits = defaultdict(Fraction)
    for signed_count, probability in signed_count_weights.items():
        if not probability:
            continue
        odd_sites = (n - signed_count) // 2
        even_calls = calls - odd_sites
        assert 0 <= odd_sites <= n and even_calls >= unqueried_count
        assert even_calls % 2 == 0 and odd_sites + even_calls // 2 <= n
        pile = (even_calls,) + (1,) * odd_sites
        doubles = (2,) * (even_calls // 2) + (1,) * odd_sites
        pile_weight = Fraction(
            target_collisions - even_calls, even_calls * (even_calls - 2)
        )
        assert 0 <= pile_weight <= 1
        orbits[pile] += probability * pile_weight
        orbits[doubles] += probability * (1 - pile_weight)
    return calls, orbits


def moment_values(address_count, pattern):
    odd_counts = [count for count in pattern if count % 2]
    calls = sum(pattern)
    x = address_count - 2 * len(odd_counts)
    u = calls - 2 * sum(odd_counts)
    d = sum(count * (count - 1) for count in pattern)
    v = d - 2 * sum(count * (count - 1) for count in odd_counts)
    return x * x, x * u, x * v - d, (x * x - address_count) * d, u * u - d


def check_moments(address_count, calls, weights):
    assert sum(weights.values()) == 1
    expected = [Fraction(0) for _ in range(5)]
    for pattern, probability in weights.items():
        assert probability >= 0 and sum(pattern) == calls and len(pattern) <= address_count
        for index, moment in enumerate(moment_values(address_count, pattern)):
            expected[index] += probability * moment
    assert expected == [address_count, calls, 0, 0, calls]


def orbit_size(address_count, pattern):
    size = perm(address_count, len(pattern))
    for multiplicity in Counter(pattern).values():
        size //= factorial(multiplicity)
    port_arrangements = factorial(sum(pattern)) // prod(factorial(count) for count in pattern)
    return size * port_arrangements


def field_order(minimum):
    candidate = minimum
    while any(candidate % divisor == 0 for divisor in range(2, isqrt(candidate) + 1)):
        candidate += 1
    return candidate


def check_branch_grams(address_count, calls, weights):
    """Expand ordered tuples and verify exact same- and distinct-hidden branches."""
    addresses = range(address_count)
    ports = range(calls)
    order = field_order(max(address_count, calls))
    loss_patterns = list(combinations(ports, 2))
    tuple_weights = {
        pattern: probability / orbit_size(address_count, pattern)
        for pattern, probability in weights.items()
    }
    branches = {loss: defaultdict(Counter) for loss in loss_patterns}
    supports = {loss: {} for loss in loss_patterns}
    for query_tuple in product(addresses, repeat=calls):
        counts = Counter(query_tuple)
        pattern = tuple(sorted(counts.values(), reverse=True))
        probability = tuple_weights.get(pattern, 0)
        if not probability:
            continue
        odd_mask = sum(1 << address for address, count in counts.items() if count % 2)
        tag = (
            sum(query_tuple) % order,
            sum(port * address for port, address in enumerate(query_tuple)) % order,
        )
        for loss in loss_patterns:
            hidden = tuple(query_tuple[port] for port in loss)
            survivors = tuple(query_tuple[port] for port in ports if port not in loss)
            assert supports[loss].setdefault((survivors, tag), hidden) == hidden
            branches[loss][hidden][odd_mask] += probability

    overlap_count = 0
    for loss_branches in branches.values():
        assert sum(sum(branch.values()) for branch in loss_branches.values()) == 1
        assert any(first == second for first, second in loss_branches)
        assert any(first != second for first, second in loss_branches)
        for branch in loss_branches.values():
            for first, second in combinations(addresses, 2):
                pair = (1 << first) | (1 << second)
                overlap = sum(
                    (-1) ** (odd_mask & pair).bit_count() * weight
                    for odd_mask, weight in branch.items()
                )
                assert overlap == 0
                overlap_count += 1
    return overlap_count


def check_distinct_survivor_overlap():
    """Independently expand the constant Gram of the all-distinct probe."""
    check_count = 0
    for survivors in range(4, 11):
        for occupied in range(survivors // 2 + 1):
            masks = [
                sum(1 << index for index in subset)
                for subset in combinations(range(survivors), occupied)
            ]
            expected = Fraction(
                (survivors - 2 * occupied) ** 2 - survivors,
                survivors * (survivors - 1),
            )
            for first, second in combinations(range(survivors), 2):
                pair = (1 << first) | (1 << second)
                actual = Fraction(
                    sum((-1) ** (mask & pair).bit_count() for mask in masks), len(masks)
                )
                assert actual == expected
                check_count += 1
    return check_count


def main():
    for addresses in range(32, 257):
        calls, weights = orbit_probabilities(addresses)
        check_moments(addresses, calls, weights)

    witnesses = (
        (4, 3, {(3,): Fraction(1, 16), (2, 1): Fraction(9, 16), (1, 1, 1): Fraction(3, 8)}),
        (
            5,
            5,
            {
                (3, 2): Fraction(5, 88),
                (3, 1, 1): Fraction(15, 88),
                (2, 2, 1): Fraction(30, 88),
                (2, 1, 1, 1): Fraction(35, 88),
                (1, 1, 1, 1, 1): Fraction(3, 88),
            },
        ),
    )
    overlaps = 0
    for addresses, calls, weights in witnesses:
        check_moments(addresses, calls, weights)
        overlaps += check_branch_grams(addresses, calls, weights)

    print("Two-loss orbit moments passed for N=32..256 and the N=4,5 witnesses.")
    print(f"Tag support and {overlaps} exact branch overlaps passed for all flagged pairs.")
    print(f"{check_distinct_survivor_overlap()} distinct-survivor Gram comparisons passed.")


if __name__ == "__main__":
    main()
