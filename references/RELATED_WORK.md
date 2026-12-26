# Related work

[Repository](../README.md) · [Model and results](../science/model.md) · [Bibliography](references.bib)

## Exact parallel search

[Xiaodi Wu and Runyao Duan, *Exact quantum search by parallel unitary discrimination schemes*](https://doi.org/10.1103/PhysRevA.78.012303), Physical Review A 78, 012303 (2008), use ordinary phase oracles in one parallel layer. Their Theorem 2 gives the entangled lower bound for one mark; their discussion asks whether it is tight and exhibits small cases. Their product-input bounds are asymptotically tight. The [two-layer probe](../science/moment-design.md#one-mark-formula) attains the entangled bound with integer rounding for every size from four onward. The same product-input converse applies to the complete marked-set task because it contains single exchanges between pairs of promised sets. [Preprint, Theorems 1 and 2 and the discussion following Theorem 2](https://arxiv.org/pdf/0709.3627)

## Exact nonadaptive queries and interrogation

[Ashley Montanaro, Richard Jozsa and Graeme Mitchison, *On exact quantum query complexity*](https://doi.org/10.1007/s00453-013-9826-8), Algorithmica 71, 775–796 (2015), formulate weighted parity constraints for exact nonadaptive querying and study symmetric Boolean outputs. Their query model includes a null address. The present full-output promise instead gives all even pairwise difference distances through twice the prescribed weight, with parity fixed by the number of bare phase calls. Solving those constraints gives the positive moment design and its threshold. [Preprint](https://arxiv.org/abs/1111.0475)

[Wim van Dam, *Quantum oracle interrogation*](https://arxiv.org/abs/quant-ph/9805006), FOCS 1998, develops coherent subset phase encoding to recover arbitrary strings at bounded error. [Stacey Jeffery, Frédéric Magniez and Ronald de Wolf](https://arxiv.org/abs/1309.6116) analyze parallel quantum queries, including parallel interrogation and the tradeoff between width and query rounds. Here the weight promise and exact recovery require a different layer distribution and receiver.

[The group and coset discrimination results of Copeland and Pommersheim](https://doi.org/10.22331/q-2021-03-07-403) illustrate why representation theory is effective for symmetric oracle families. The fixed-weight sets used here form an orbit under address permutations. The oracle family itself is generally neither a group nor a group coset under composition. Permutation covariance here reduces each layer to scalar actions within the weight subspaces.

## Decoder and multi-round comparison

[Dave Bacon, Isaac Chuang and Aram Harrow](https://arxiv.org/abs/quant-ph/0407082) supply the efficient quantum Schur transform used for known gates. The [receiver](../science/receiver.md) calculates the signed action of each subset layer and uses it to select the magnetic rotation. Gaussian quadrature and generalized Laguerre polynomials use the standard conventions in the [NIST Digital Library of Mathematical Functions](https://dlmf.nist.gov/3.5).

[Joran van Apeldoorn, Sander Gribling and Harold Nieuwboer, *Basic quantum subroutines: finding multiple marked elements and summing numbers*](https://doi.org/10.22331/q-2024-03-14-1284), Quantum 8, 1284 (2024), give nearly gate-optimal recovery of all marked addresses when the oracle can be queried through many rounds. Their query scaling is proportional to the square root of the product of the address count and mark count. The result here minimizes total calls within the one-round restriction.

## Flagged loss and exact recovery

[Quantum Phase Gate Erasure](https://github.com/GoGoKo699/Quantum-Phase-Gate-Erasure/blob/main/science/flagged-search.md)
provides the comparison to delayed continuous-phase gate retrieval with flagged
probe erasures and no protected stored quantum register. Its proof expands a
loss into hidden computational-basis branches. The [flagged-search proof](../science/flagged-erasure.md)
uses this expansion to compare supports of distinct marked-address outputs, and
accounts for protected memory.

[Oded Regev and Liron Schiff, *Impossibility of a quantum speed-up with a faulty oracle*](https://arxiv.org/abs/1202.1027)
study search with random failures of the oracle call. Here the loss occurs on a
queried address register immediately after the parallel layer, and its position
is supplied. The coherent recovery criterion uses [Emanuel Knill and Raymond
Laflamme](https://doi.org/10.1103/PhysRevA.55.900) on the span of the oracle
outputs. The [Watrous bridge](../learning/WATROUS_BRIDGE.md) gives the reduction
and support-discrimination prerequisites.

The [singleton query law](../science/flagged-query-law.md) keeps Wu and Duan's
bare phase ports and requires the same probe to survive loss at each port. Its
first moment identity recovers the clean pairwise condition. Its second comes
from conditioning on the address at the lost port and averages over pairs
containing that address. The resulting occupancy constraint controls the
query overhead even with unrestricted protected memory. The tagged construction
uses the same hidden-branch expansion as the finite qutrit problem.

The [two-loss law](../science/two-flagged-erasures.md) introduces collision
moments by conditioning on a pair of lost ports. These force a leading
call fraction one quarter higher than in the one-loss account, even with
unrestricted protected memory. The result uses the same single parallel
oracle layer as Wu and Duan. Knill and Laflamme supply the general coherent
recovery criterion. The two field checks and the occupancy construction
specify how to meet that criterion at the stated query budget.

[Eldar, Megretski and Verghese](https://arxiv.org/abs/quant-ph/0211111)
establish square-root-measurement optimality for geometrically uniform pure
state ensembles. The [fixed-error comparison](../science/two-flagged-erasures.md#fixed-error-recovery)
uses the constant-Gram case and proves its measurement formula directly.
The query analysis bounds the allowed Gram entry and constructs the
survivor ensemble after loss.

## Exact recovery through a fixed number of erasures

Wu and Duan's entangled lower bound tests a clean output overlap. The weighted parity conditions of Montanaro, Jozsa and Mitchison also concern the output of an intact layer. Here each lost tuple forces a separate orthogonality test. The [count criterion](../science/fixed-loss-threshold.md#the-equations-seen-by-lost-ports) turns those tests into vanishing signed moments through the loss count. Ordinary Vandermonde interpolation separates hidden tuples at the receiver. The required number of calls depends on the feasibility of the remaining diagonal equations.

The [three-loss proof](../science/three-flagged-erasures.md) extracts an extremal distribution from these equations and uses interior feasibility to reach the limiting constant. The [four-loss obstruction](../science/fixed-loss-threshold.md#what-the-fourth-loss-detects) depends on joint fourth moments. The matching upper limit uses Lagrange interpolation, Fourier inversion and a finite-dimensional change of measure. Its key step is controlling the correction to the conditional law by a determinant estimate whose exponent does not depend on the number of count values. These conclusions use a known fixed number of marks, a single parallel layer and flags only after the query ports are lost.

## Unknown cardinality with two losses

[Quantum Hamming Weight Query Depth](https://github.com/GoGoKo699/Quantum-Hamming-Weight-Query-Depth) groups simultaneous bit calls by minus parity and represents integer outputs by a weight measurement in the Walsh basis. The [two-loss application](../science/weight-after-loss.md) combines this representation with the protected sums of the [two-erasure proof](../science/two-flagged-erasures.md). A single probe law supplies all loss positions. The result is an exact finite optimization over the probe and its measurements. The count proof derives the limiting success for all binary strings at three calls per five bits. The supplied-cardinality thresholds continue to concern exact identification from a bare phase oracle.

## Eliminating a protected checksum

[Wim van Dam, §3](https://arxiv.org/pdf/quant-ph/0008059) discusses real Hadamard matrices, weighing matrices and quantum query algorithms. Orthogonality of the normalized transform and the balance of its sign classes are established facts. [Dardo Goyeneche and Karol Życzkowski](https://arxiv.org/pdf/1404.3586#page=5) use irredundant orthogonal arrays to construct states with maximally mixed marginals. Removing columns while keeping all rows distinct is the same combinatorial separation used here.

In [one-loss search](../science/unprotected-search.md) the unknown oracle supplies one column of signs indexed by occupied words. Separation after deletion alone does not make distinct marked columns orthogonal. The call threshold forces a uniform distribution on the hidden letter at half width. Orthogonality conditional on that letter then makes minimum support equivalent to a real Hadamard matrix. The cyclic construction attains the query threshold even in the absence of a supplied matrix. It uses ordinary random-permutation averaging and basic feasible solutions to compress the list of multisets.

[Quantum Phase Gate Erasure](https://github.com/GoGoKo699/Quantum-Phase-Gate-Erasure/blob/main/science/implementation.md) uses queried qubits as labels for heralded application of a continuous gate. [Quantum Hamming Weight Query Depth](https://github.com/GoGoKo699/Quantum-Hamming-Weight-Query-Depth/blob/main/science/loss-law.md) achieves success bounds without protected storage using the idle sector of a bit oracle. The present one-loss construction requires exact coherent recovery, uses bare phase calls and adds no ports to encode an order label.
