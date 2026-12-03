"""Verify the orbit probes, branch Grams, and small exact query minima."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import factorial, lcm, perm


def optimal_calls(address_count):
    return (address_count + 1) // 2 + (address_count % 4 == 2)


def orbit_probabilities(address_count):
    """Return the probability of each occupancy pattern in the proof."""
    n = address_count
    calls = optimal_calls(n)
    all_same = (calls,)
    distinct = (1,) * calls
    triple = (3,) + (1,) * (calls - 3)
    residue = n % 4
    if residue == 0:
        return {all_same: Fraction(1, n), distinct: 1 - Fraction(1, n)}
    if residue == 1:
        remaining_weight = Fraction(1, n - 3)
        mean_odd_calls = Fraction(calls * (n - 3), 2 * (n - 2))
        all_same_weight = remaining_weight * (mean_odd_calls - 1) / (calls - 1)
        return {
            distinct: 1 - remaining_weight,
            (calls - 1, 1): remaining_weight - all_same_weight,
            all_same: all_same_weight,
        }
    if residue == 2:
        all_same_weight = Fraction(n - 4, n * n - 4)
        distinct_share = Fraction(1, 2) + Fraction(1, n)
        return {
            all_same: all_same_weight,
            distinct: (1 - all_same_weight) * distinct_share,
            triple: (1 - all_same_weight) * (1 - distinct_share),
        }
    return {
        all_same: Fraction(1, n + 3),
        distinct: Fraction(3, 4),
        triple: Fraction(n - 1, 4 * (n + 3)),
    }


def moment_pair(address_count, pattern):
    odd_counts = [count for count in pattern if count % 2]
    signed_count = address_count - 2 * len(odd_counts)
    return signed_count**2, (sum(pattern) - 2 * sum(odd_counts)) * signed_count


def check_orbit_moments(address_count):
    calls = optimal_calls(address_count)
    probabilities = orbit_probabilities(address_count)
    assert sum(probabilities.values()) == 1
    expected = [Fraction(0), Fraction(0)]
    for pattern, probability in probabilities.items():
        assert probability >= 0 and sum(pattern) == calls and len(pattern) <= address_count
        for index, moment in enumerate(moment_pair(address_count, pattern)):
            expected[index] += probability * moment
    assert expected == [address_count, calls]


def orbit_size(address_count, pattern):
    label_arrangements = perm(address_count, len(pattern))
    for repetition in Counter(pattern).values():
        label_arrangements //= factorial(repetition)
    port_arrangements = factorial(sum(pattern))
    for count in pattern:
        port_arrangements //= factorial(count)
    return label_arrangements * port_arrangements


def check_branch_grams(address_count):
    """Build exact full-query branch Grams directly from ordered tuples."""
    addresses = range(address_count)
    calls = optimal_calls(address_count)
    tuple_weights = {
        pattern: weight / orbit_size(address_count, pattern)
        for pattern, weight in orbit_probabilities(address_count).items()
        if weight
    }
    scale = lcm(*(weight.denominator for weight in tuple_weights.values()))
    scaled_weights = {pattern: int(scale * weight) for pattern, weight in tuple_weights.items()}
    branches = [[Counter() for _ in addresses] for _ in range(calls)]
    support = [dict() for _ in range(calls)]
    for query_tuple in product(addresses, repeat=calls):
        counts = Counter(query_tuple)
        pattern = tuple(sorted(counts.values(), reverse=True))
        weight = scaled_weights.get(pattern, 0)
        if not weight:
            continue
        odd_mask = sum(1 << address for address, count in counts.items() if count % 2)
        tag = sum(query_tuple) % address_count
        for port, hidden in enumerate(query_tuple):
            survivors = query_tuple[:port] + query_tuple[port + 1 :]
            # In the ket indexed by (survivors, tag), the hidden address is unique.
            # This checks all overlaps between unequal hidden labels, for every mark pair.
            assert support[port].setdefault((survivors, tag), hidden) == hidden
            branches[port][hidden][odd_mask] += weight

    for port_branches in branches:
        for branch in port_branches:
            assert sum(branch.values()) * address_count == scale
            for first_mark, second_mark in combinations(addresses, 2):
                pair = (1 << first_mark) | (1 << second_mark)
                overlap = sum(
                    (-1) ** (odd_mask & pair).bit_count() * weight
                    for odd_mask, weight in branch.items()
                )
                assert overlap == 0


def occupancy_patterns(calls, address_count, largest):
    if calls == 0:
        yield ()
    elif address_count > 0:
        for first in range(1, min(calls, largest) + 1):
            for rest in occupancy_patterns(calls - first, address_count - 1, first):
                yield (first, *rest)


def signed_area(start, end, point):
    return (
        (end[0] - start[0]) * (point[1] - start[1])
        - (end[1] - start[1]) * (point[0] - start[0])
    )


def in_convex_hull(points, target):
    """Integer orientation tests for the convex hull of integer moment points."""
    ordered = sorted(set(points))
    if len(ordered) == 1:
        return target == ordered[0]

    def boundary(point_order):
        chain = []
        for point in point_order:
            while len(chain) > 1 and signed_area(chain[-2], chain[-1], point) <= 0:
                chain.pop()
            chain.append(point)
        return chain[:-1]

    hull = boundary(ordered) + boundary(reversed(ordered))
    if len(hull) == 2:
        return hull[0] <= target <= hull[1] and signed_area(*hull, target) == 0
    return all(signed_area(hull[i - 1], point, target) >= 0 for i, point in enumerate(hull))


def main():
    for addresses in range(4, 121):
        check_orbit_moments(addresses)
    for addresses in range(4, 10):
        check_branch_grams(addresses)
    for addresses in range(4, 31):
        threshold = optimal_calls(addresses)
        for calls in range(1, threshold + 1):
            patterns = occupancy_patterns(calls, addresses, calls)
            points = [moment_pair(addresses, pattern) for pattern in patterns]
            assert in_convex_hull(points, (addresses, calls)) == (calls == threshold)
    print("Orbit moments for N=4..120, full branch Grams for N=4..9, and exact query minima for N=4..30 passed.")


if __name__ == "__main__":
    main()
