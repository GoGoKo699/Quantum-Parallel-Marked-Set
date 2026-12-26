# Quantum Parallel Marked Set

**How many simultaneous phase queries recover every marked address with certainty?** When all ports reach the receiver and the number of marks is supplied, an entangled probe and a Schur-transform decoder attain the optimum in one oracle round.

The oracle flips the phase of each marked address. All calls act at once on separate address registers. The output is the complete set of marked addresses.

**One lost port needs no protected memory for a single mark among $`N\ge8`$ addresses.** At the exact minimum call budget, the order of the queried addresses can reveal the missing letter without measuring the mark. When four divides $`N`$, a pure probe requires at least $`N^2`$ occupied address words. Equality is equivalent to a real Hadamard matrix of order $`N`$. [Construction and converse](science/unprotected-search.md)

**Losing four query ports removes the leading saving.** If arbitrary ports disappear just after the oracle layer, the receiver knows their positions. With one mark and three lost ports, exact recovery needs about 93.5% as many calls as addresses. With four or more fixed losses the fraction tends to one, even with unrestricted protected memory. [Fixed-loss theorem](science/fixed-loss-threshold.md)

**When the count itself is unknown**, [Quantum Hamming Weight Query Depth](https://github.com/GoGoKo699/Quantum-Hamming-Weight-Query-Depth) gives a different answer. With three bit-oracle calls per five input bits and two flagged losses, the optimal worst-case probability of reporting the count tends to **0.771137464**. Here [two protected checksums](science/weight-after-loss.md) turn that problem into an exact finite optimization. They recover the lost address and response labels without measuring the parity mask.

| Case | Exact one-round result |
|---|---|
| One mark, $`N\ge4`$ addresses | $`\left\lceil(N-\sqrt{N})/2\right\rceil`$ calls |
| Supplied $`r`$ marks with $`1\le r \lt N/2`$ | A finite rational moment program gives the minimum |
| Four marks among 30 addresses | 14 calls |
| Exactly half the addresses marked | A set and its complement give the same phase channel |

For each fixed positive $`r`$, the optimal call count obeys

```math
t_{N,r} = \frac{N}{2}-\frac{\sqrt{a_r N}}{2}+O_r(1),
```

where $`a_r`$ is twice the smallest zero of the generalized Laguerre polynomial of degree $`\lceil r/2\rceil`$ and parameter $`-1/2`$. For one or two marks, $`a_r=1`$. For three or four, $`a_r=3-\sqrt{6}`$.

Two ingredients make the result operational. A coherent superposition of subsets whose sizes have the query count's parity makes the possible post-query states orthogonal. The Schur transform then extracts the marked set with a polynomial-size known circuit. For one mark, the construction attains the lower bound [Wu and Duan](references/RELATED_WORK.md#exact-parallel-search) left open. Their asymptotic product-input lower bound also applies to complete recovery for every supplied nontrivial marked-set size.

## Run the one-round search

1. **Compute the probe from the address count and the supplied number of marks.** Use the [rational moment program](science/moment-design.md) to find the call budget and weights of the allowed subset sizes. Initialize the known superposition of magnetic labels in the fully symmetric spin sector. Apply the inverse Schur transform to prepare the corresponding superposition of uniform subset states on the incidence qubits.
2. **Route the subset through the phase ports.** Reversibly scan the incidence bits and write the selected addresses in increasing order into the query registers. Initialize unused registers to the same valid address. There are an even number of these padding registers in each subset component, so their phases cancel. Call the supplied marked-address phase oracle once on each register in the same layer, then reverse the scan to clear the address and work registers.
3. **Read out the full marked set.** Apply the Schur transform to the incidence register. Conditioned on the spin label, use the [known magnetic rotation](science/receiver.md#decode-the-marked-set) to return the magnetic label to the one for the supplied mark count while preserving the multiplicity register coherently. Apply the inverse Schur transform, measure the incidence bits, and return the addresses whose bits are one.

Count every phase port, including padding. Budget the classical moment calculation, incidence and address storage, known gates and their precision using the [moment program](science/moment-design.md) and [receiver resource account](science/receiver.md#circuit-resources-and-precision). Exact readout uses ideal known rotations. A device implementation must also supply the parallel predicate ports and account for their costs.

## Flagged query-port erasures

Let the number of lost ports stay fixed as the number of addresses grows. Every erased port still costs one call. For **one mark**, the exact minimum divided by the address count has the following limits.

| Lost ports | Limiting fraction | Decisive condition |
|---|---:|---|
| Zero or one | 1/2 | Parity of the address counts |
| Two | 3/4 | Repeated addresses in the lost pair |
| Three | 0.935053835… | [Balance between even and odd repetitions](science/three-flagged-erasures.md) |
| Four or more | 1 | [Joint constraints on two collisions](science/fixed-loss-threshold.md#what-the-fourth-loss-detects) |

The last line holds for **any fixed positive number of marks**. To approach one call per address, choose random counts whose signed moments vanish, condition on the call total and adjust the probabilities to restore exact orthogonality. Prepare their coherent superposition and keep one protected field sum per lost port. The receiver uses those sums and the surviving addresses to recover the marked set coherently. This [construction](science/fixed-loss-threshold.md#an-exact-construction-near-one-call-per-address) uses logarithmically many protected qubits at fixed loss count. Its proof does not give a practical gate budget.

### Finite budgets and fixed error

For one mark, suppose an arbitrary queried register is erased immediately
after the layer and its position is flagged. The exact minimum is
$`N/2`$ when $`N\ge4`$ is divisible by four, $`N/2+1`$ when $`N\ge6`$ and
$`N=2\pmod4`$, and $`(N+1)/2`$ for odd $`N\ge5`$. One flagged loss adds
$`\sqrt N/2+O(1)`$ calls to the lossless optimum. The
[query-budget proof](science/flagged-query-law.md) derives this from two occupancy
moments and gives a probe and receiver with a protected register of dimension
$`N`$. The same call minimum holds for coherent recovery when the protected
dimension is unrestricted.

For $`N\ge8`$ the [receiver without protected memory](science/unprotected-search.md)
attains the same optimum with polynomially many known gates. For example,
with eight addresses it uses four calls in a superposition of 64 address
words. After any one loss the 64 survivor words are distinct.

For five addresses, the minimum is three calls and the
[specialized probe](science/flagged-erasure.md#a-qutrit-construction) uses
a protected qutrit. The qutrit is optimal for coherent recovery of the
queried mark states. Exact label recovery requires quantum memory, with
the protected-qubit case still open. In either construction the flag selects
a decoder acting on the surviving query registers and the protected tag.
Every port counts as a call.

With **two** arbitrary flagged losses, the exact call budget increases to
$`3N/4+O(1)`$, with a proof that bounds the finite optimum within two calls
for $`N\ge32`$. A probe with two finite-field tags attains the upper bound
and preserves superpositions of queried mark states. Allowing a fixed
nonzero error removes the leading effect of any fixed number of lost ports.
For target success $`p\in(0,1)`$, the optimal call fraction tends to
$`(1-\sqrt{1-p})/2`$. [Two-loss proof and fixed-error comparison](science/two-flagged-erasures.md)

[Quantum Phase Gate Erasure](https://github.com/GoGoKo699/Quantum-Phase-Gate-Erasure/blob/main/science/flagged-search.md)
uses the same hidden-branch expansion to study exact delayed retrieval of a
continuous phase gate after flagged probe loss. Its retrieval task uses no
protected stored quantum register.

## Read the science

- [Model and exact results](science/model.md) defines the oracle, resources and guarantees.
- [Optimal probe design](science/moment-design.md) reduces exact recovery to finite moment matching and gives worked instances.
- [Fixed-mark asymptotics](science/asymptotics.md) proves the Laguerre coefficient and the parity-grid construction.
- [Schur decoder](science/receiver.md) gives the readout circuit and accounts for routing, workspace and gate precision.
- [One-loss query budget](science/flagged-query-law.md) gives the exact singleton threshold, probe and receiver.
- [Search without protected memory](science/unprotected-search.md) separates hidden letters by cyclic ordering and proves the Hadamard criterion at half width.
- [Two-loss query budget](science/two-flagged-erasures.md) gives the leading exact cost and the fixed-error comparison.
- [Unknown Hamming weight](science/weight-after-loss.md) extends the two protected sums to ordinary bit calls and proves the finite optimization for two losses.
- [Three-loss query budget](science/three-flagged-erasures.md) derives the sharp constant and gives a finite eight-address probe.
- [Fixed-loss threshold](science/fixed-loss-threshold.md) proves the fourth-loss obstruction and the matching construction for every fixed positive mark count.
- [Flagged-erasure memory](science/flagged-erasure.md) gives the five-address memory bounds and the qutrit construction.
- [Related work](references/RELATED_WORK.md) and the [bibliography](references/references.bib) trace the inherited ingredients and closest benchmarks.

## Learn the project

The educational anchor is John Watrous's *The Theory of Quantum Information* (Cambridge University Press, 2018). Use the [Watrous bridge](learning/WATROUS_BRIDGE.md) alongside the [30 milestones](learning/MILESTONES.md). The [LLM reading guide](llms.txt) points to the authoritative claims and proofs.

## Reproduce the finite checks

Follow the [verification guide](verification/README.md) to check exact rational probes, query minima, decoder spectra, and the hidden-address branch Grams for the erasure constructions.

## Scope

The query count charges every active phase-oracle port, including padding. Probe preparation, reversible address routing and collective readout also contribute to the circuit cost. The exact protocols use ideal known operations. The fixed-mark expansion takes the number of addresses to infinity with the number of marks held fixed. The flagged-erasure results charge each erased port and state the protected register separately. The one-loss support bound counts occupied address tuples in a pure probe. It does not lower-bound the number of preparation gates.

## Purpose and contact

This repository serves as a record of the work and a guide for the author's self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
