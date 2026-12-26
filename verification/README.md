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

## Search without protected memory

```bash
python3 verification/check_unprotected_search.py
```

This standard-library check constructs the [cyclic probes](../science/unprotected-search.md) and enumerates every lost position. It checks that the surviving words remain distinct and each hidden letter has probability $`1/N`$. It then multiplies all oracle signs from the full words and checks every weighted off-diagonal inner product by integer arithmetic.

| Addresses | Calls | Occupied words | Construction |
|---|---:|---:|---|
| 8 | 4 | 64 | Binary Hadamard |
| 9 | 5 | 819 | Singleton and paired offsets in the repeated class |
| 10 | 6 | 6,310 | Greedy cyclic orders |
| 11 | 6 | 10,703 | Greedy cyclic orders |
| 12 | 6 | 144 | Paley Hadamard |
| 16, 32 | 8, 16 | 256, 1,024 | Binary Hadamard |

The nine through eleven cases certify the finite steps in the proof. The other examples test the Hadamard receiver. The all-size counting argument and polynomial support compression are analytical.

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

## Hamming weight after two losses

```bash
python3 verification/check_weight_after_loss.py
```

The [counting problem](../science/weight-after-loss.md) uses an address and a
response qubit in each port. The standard-library check verifies a feasible
semidefinite program witness with success one for a single bit, three calls
and any two lost ports. It then enumerates the padded probe for seven bits
and four calls using rational arithmetic.

All six pairs give the same joint law on masks and lost letters. For the
99 masks and 8,106 ordered tuples, the probability of two distinct minus
addresses is $`73/99`$. The check compares each of these branch masses with
the falling-factorial formula. The sum and position-weighted sum modulo
17 recover both lost letters in all 48,636 cases. The sum alone admits two
different masks for the same surviving word at every pair of loss positions.
This tests one choice of checksum and gives no lower bound on memory.

## Fixed-loss threshold

```bash
python3 verification/check_fixed_loss_threshold.py
```

The standard-library check uses integer and rational arithmetic.

* For 10 addresses and nine calls it independently builds the direct three-loss overlaps by assigning hidden letters to distinct addresses. Their row space and that of the nine reduced moments both have rank nine, as does the stacked matrix. At eight addresses and eight calls it checks both forms on the seven listed profiles.
* It brackets the quadratic vertex that selects twelve equal fractions and checks the rank of the fifteen limiting vectors at $`a=0.14`$. It verifies the alternating-node cancellations through degree eight for three node spacings.
* For seven addresses, three marks, four losses and 28 calls, it starts from independent binomial counts with eight trials and fair success probability. It conditions on the total and checks that the initial overlap means are nonzero as a vector. The program selects independent rows for the correction, then verifies positivity and **all** matching hidden-tuple equations for difference sizes two, four and six. Expect 289 histograms and 48 overlap rows of rank 46.

The last example uses a small, equally spaced alphabet to isolate the correction step. The [near-unit call fraction](../science/fixed-loss-threshold.md#an-exact-construction-near-one-call-per-address) uses widely spaced large counts. Its positivity guarantee applies at sufficiently large address counts for each fixed choice of parameters. The [three-loss proof](../science/three-flagged-erasures.md) supplies the asymptotic converse and the exact-feasibility argument beyond the finite tests.
