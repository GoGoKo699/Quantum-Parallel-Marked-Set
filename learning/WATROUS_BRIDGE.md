# From Watrous to exact marked-set recovery

**Educational anchor.** John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018. [Author’s chapter downloads](https://jhwatrous.github.io/books-and-courses.html) · [Publisher](https://doi.org/10.1017/9781316848142)

| Read | Carry into the project |
| --- | --- |
| §1.2.3, semidefinite programming | For counting after loss, absorb each branch’s amplitudes into its measurement effects to obtain linear constraints on positive matrices. |
| §2.1, registers and states | Attach one register to each query port and a separate register to any stored workspace. Use §2.1.3 to expand a partial trace into lost-address branches. |
| §2.2, quantum channels | View a bare phase call as conjugation by a diagonal unitary. Use §2.2.2 to describe the erased port as the environment of the channel to the receiver. |
| §2.3, measurements | Construct a projective measurement onto mutually orthogonal output subspaces and include its complementary projector. |
| §3.1, quantum state discrimination | Apply the perfect-discrimination limit to the candidate states. Sections 3.1.1 and 3.1.2 connect pairwise distinguishability with the full family. |
| §7.1, permutation-invariant vectors and operators | Use orbit averaging on address labels, then track which symmetry components a known receiver preserves. |

The [30 milestones](MILESTONES.md) link these sections to the lossless results
and their flagged-erasure extension. The last milestones also compare two lost ports when the count itself is unknown.

## Bare queries and exact discrimination

Each possible marked set $`A`$ labels a channel. Its unitary multiplies the
amplitude at an address $`a`$ by $`(-1)^{[a\in A]}`$. Every query port receives
one copy of this action in the same layer. A common phase cancels in unitary
conjugation, so complementary sets specify the same channel. A promised mark
count away from half the domain separates them.

For a four-address singleton example, start with the uniform address state
$`u=\frac{1}{2}\sum_{a=1}^{4}|a\rangle`$. The possible outputs are the four
states $`|u\rangle-|m\rangle`$. Their pairwise inner products are zero. The
fixed reflection $`2|u\rangle\langle u|-I`$ maps them to the four computational
basis states. This supplies a one-call preparation, a known measurement
circuit and a complete output. [Lossless model](../science/model.md)

## Parity and averaging

Only addresses queried an odd number of times contribute to the product of
oracle signs. For two marked sets, their output overlap is the average sign
from the odd-address subset and the symmetric difference of the sets.
Address-permutation averaging preserves all the required zero overlaps. It
leaves a probability weight for each accessible subset size, and paired
repeat queries fill any remaining ports. A coherent preparation realizes
the weights as squared amplitudes.

The layer overlap for each difference size is a normalized Krawtchouk
polynomial. Its even-degree terms turn the overlap conditions into positive
moment matching on the parity grid. The limiting binomial-square moments lead
to the fixed-mark query law. [Finite moment design](../science/moment-design.md) · [Asymptotics](../science/asymptotics.md)

## Symmetry and the decoder

The probe output is a sum of signed incidence maps from the promised
marked-set weight to each prepared layer. Each layer map commutes with
coordinate relabeling. The Schur basis resolves these permutation
representations. A known rotation brings the probe's magnetic vector back to
the promised weight, preserving the multiplicity amplitudes that carry the
mark information. Inverse transformation then gives the incidence string.
The finite moment conditions give the isometry property used by this
receiver. [Schur decoder](../science/receiver.md)

## From a lost port to branch supports

Tracing out a query port gives a positive sum of survivor branch projectors,
one for each value of the erased address. That value is hidden and the flag
identifies the port. The oracle sign on the hidden address cancels inside
each branch projector. Perfect discrimination of distinct marks requires
every branch vector for one mark to be orthogonal to every branch vector for
the other mark.

At five addresses with two survivors, group the ordered survivor pairs by
their parity subset. For one lost port, each parity class now carries a Gram
matrix on hidden addresses. The classical branch probabilities are its
diagonal entries. The two orders of a distinct survivor pair bound its Gram
rank by twice the protected tag dimension. The moment equations are enough
to force an explicit common Gram structure. [Gram identities](../science/flagged-erasure.md#the-gram-identities-at-five-addresses)

## Reading the erased address from the survivors

Use §§2.1.3 and 3.1 for the [eight-address example](../science/unprotected-search.md#a-matching-hadamard-receiver). Take the eight constant words of length four. For each nonzero three-bit string $`b`$, divide the addresses $`j`$ by $`b\cdot j`$ modulo two. List each half in increasing order and include its four cyclic shifts. The equal superposition has $`8+7\cdot2\cdot4=64`$ terms.

Erase the first letter. For example, splitting by the lowest bit gives the word $`(0,2,4,6)`$. Seeing the three surviving letters in a basis term determines the missing zero, since any other split shares at most two letters with this half. Implement that lookup coherently. Measuring the surviving string would destroy the phase information.

Fix hidden zero. One constant and one shift per split contribute eight terms. Flip the sign of each nonconstant row to obtain the Walsh matrix. Its normalized transpose decodes the mark. Repeat the calculation with another hidden value and keep the sign acquired at the missing letter. Why would dropping that sign still give correct labels but risk destroying a superposition? Compare the environment factor in [the coherent decoder](../science/unprotected-search.md#what-the-receiver-must-preserve).

## What changes the call budget

Summing the diagonal branch equations over all marked pairs gives the
lossless parity moment. Summing just the pairs containing the hidden address
weights each hidden label by its occupancy in the queried tuple. The resulting
second identity constrains how many addresses can have odd occupancy. At half
as many calls as addresses, equality forces a mixture of all-distinct and
all-even tuples, and the all-even branch requires an even call count.

Under address and port symmetry, these two sums recover the individual
diagonal equations. Tagging the sum of the addresses modulo the address count
handles the off-diagonal branch overlaps. Use the explicit orbit weights to
construct the perfect-discrimination measurement and compare the exact call
budget with the lossless result. [Flagged query law](../science/flagged-query-law.md)

After two losses, distinguish branches with equal hidden addresses from
those with distinct hidden addresses. Summing over the hidden pair gives
new constraints weighted by the number of collisions. Use §2.1.3 for the
partial trace and §3.1 for exact support discrimination. Two protected field
sums separate different hidden tuples given the survivors and preserve
phase coherence across the marked states. [Two-loss moments and receiver](../science/two-flagged-erasures.md)

For fixed-error identification, use §3.1.2 to compare the success of the
square-root measurement with a feasible dual operator. The common Gram
entry gives the receiver's success and shows why any fixed number of lost
ports leaves the leading fixed-error call fraction unchanged.
[Fixed-error comparison](../science/two-flagged-erasures.md#fixed-error-recovery)

## What do two checksums recover?

The [unknown-count problem](../science/weight-after-loss.md) uses a bit oracle. Use the port basis of addresses paired with either bit-flip eigenstate $`\lvert+\rangle`$ or $`\lvert-\rangle`$. Only the minus state picks up the input sign. The receiver must report the integer weight on every trial, and an error is allowed. All input strings are possible.

Encode the eight address–response labels for four addresses as numbers from 1 to 8. For three ports, protect the sum of the labels and the sum weighted by port position, both modulo 11. Suppose ports 1 and 3 are erased, port 2 has label 2 and the protected sums are 0 and 8. Subtracting the survivor’s contributions leaves

```math
a_1+a_3=9,\qquad a_1+3a_3=4\pmod{11}.
```

Subtract to get $`2a_3=6\pmod{11}`$. The lost labels were $`a_3=3`$ and $`a_1=6`$. These identify a branch of the partial trace in §2.1.3. The input bits remain unknown. In a superposition, compute the differences coherently and read only the lost labels, so the surviving amplitudes within that branch can still interfere.

Group tuples by the mask of addresses with an odd number of minus labels. Apply the discrimination framework of §3.1.2 in each branch, with one measurement effect per possible count. Let $`D`$ be diagonal with the square roots of the joint probabilities of the branch and each mask. Replacing each effect $`E_w`$ by $`D E_w D`$ makes their sum $`D^2`$. The [finite semidefinite program](../science/weight-after-loss.md) imposes this linear constraint using one probe distribution for all possible lost pairs. Inverting on the occupied support recovers the measurement. The checksums tell the receiver which measurement to use. This proves attainability without assuming that the flag discloses the labels or that every branch can distinguish all inputs perfectly.

## Why the fourth loss changes exact recovery

Return to exact marked-set recovery with the bare phase oracle. Apply §§2.1.3 and 3.1 with the erased ports as a single register. A branch specifies the address counts of the missing tuple. For example, a repeated letter A and a different letter B give weight proportional to $`c_A(c_A-1)c_B`$. When A and B are the candidate marks, multiply by their parity signs before summing. This is the source of the [third-degree equation](../science/three-flagged-erasures.md#nine-equations-for-three-losses) that a two-loss receiver never faces.

At four losses the receiver must handle two collisions in the same tuple. The [fourth-degree argument](../science/fixed-loss-threshold.md#what-the-fourth-loss-detects) combines three signed averages into a nonnegative expression, which rules out a fixed fractional saving. To see what a matching probe must accomplish, start with independent counts. Their sum fluctuates, but the layer must contain a fixed number of calls. Conditioning can reintroduce overlaps. The [probability correction](../science/fixed-loss-threshold.md#repairing-the-conditional-probabilities) cancels the residuals simultaneously for all symmetric differences. Return to §2.3 to turn the resulting orthogonal supports into an exact measurement. The moment bounds and the correction are derived here.

## The qutrit and coherent recovery

For each distinct survivor pair, the two rows with repeated addresses use
symmetric orientation vectors in two protected tag directions. An
antisymmetric orientation and a second phase-dependent component separate
the three distinct-address rows. With equal survivors, opposite signs cancel
the remaining collisions between branches. These choices give diagonal
single-port marginals and orthogonal mark supports.

The same probe therefore supports a coherent receiver on the span of the
queried mark states. Recovering every superposition forces the erased
subsystem's reduced state to be independent of the logical input. This is
where the requirement that the marginal be diagonal enters the lower bound.
A qutrit suffices and is optimal for this coherent task. The classical output
task permits off-diagonal marginals, and its qubit case remains open.
[Construction and coherent recovery](../science/flagged-erasure.md#a-qutrit-construction)

[Quantum Phase Gate Erasure](https://github.com/GoGoKo699/Quantum-Phase-Gate-Erasure/blob/main/science/flagged-search.md)
starts from the same partial-trace expansion. Its specified success channel
has a rank-one Choi operator, so every accepted branch must implement that
channel up to a scalar. Here the receiver instead uses orthogonal supports
for different candidate marks.
