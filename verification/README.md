# Verification

[Repository](../README.md) · [Moment design](../science/moment-design.md) · [Decoder](../science/receiver.md)

From the repository root, run with Python 3.10 or later.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check_parallel_marked_sets.py
```

The script enumerates rational basic supports for 100 finite marked-set instances. It checks the first feasible call budget, exact Krawtchouk cancellations, the one-mark formula, and normalization of every represented Schur sector. It also reproduces the 30-address example.

An independent calculation assembles the layer matrices directly from signed intersections and checks 86 Gram spectra against their predicted eigenvalues. A separate exact enumeration checks the signs of 176 Schur matrix elements. The finite examples support the reduction and the decoder. The [asymptotic proof](../science/asymptotics.md) establishes the fixed-mark threshold.

The exhaustive rational support enumeration is a small-instance verification method. Use the rational linear program in [the proof](../science/moment-design.md#the-finite-moment-program) to compute designs at larger parameters.

## Flagged erasure

Run the standard-library verifier separately.

```bash
python3 verification/check_flagged_erasure.py
```

It checks all 750 cross-mark overlaps of hidden branches at five addresses and
all three single-port marginals. It verifies the moment nullspace that forces the
repeated-tuple weights and the negative orbit mass for six addresses. All these
checks use integer or rational arithmetic. See the [flagged-erasure proof](../science/flagged-erasure.md)
for the converse, exact construction and coherent receiver.

## Exact query budget after one erasure

```bash
python3 verification/check_flagged_query_law.py
```

The verifier checks the orbit weights and two occupancy moments for $`4\le N\le120`$
using rational arithmetic. At $`4\le N\le9`$ it independently expands the
ordered query tuples. It checks the Gram matrix on the full mark and
hidden-address labels for every possible lost port, including disjoint
supports at unequal hidden labels and a uniform squared norm of $`1/N`$.
At $`4\le N\le30`$ it enumerates all feasible occupancy patterns for each
call budget up to the predicted optimum and tests exact convex-hull
membership for the two target moments. These checks cover all four residue
classes. The [query-budget proof](../science/flagged-query-law.md) gives the
all-size converse and construction.

## Two flagged erasures

```bash
python3 verification/check_two_flagged_erasures.py
```

The standard-library checker verifies the constructive five moments with
exact rational arithmetic for $`32\le N\le256`$ and checks two small orbit
designs. It expands their hidden-address branches directly for every lost
pair and checks the finite-field tag supports. It also compares the
constant-Gram formula against direct sign counts in the all-distinct
survivor experiment. The [two-loss proof](../science/two-flagged-erasures.md)
gives the query bounds and the fixed-error limit.
