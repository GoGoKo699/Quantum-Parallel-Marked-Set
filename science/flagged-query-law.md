# The exact one-erasure query budget

[Repository](../README.md) · [Erasure model](flagged-erasure.md#model) · [Verification](../verification/README.md#exact-query-budget-after-one-erasure)

The [two-loss query law](two-flagged-erasures.md) shows how conditioning on
two erased addresses changes the leading exact call count.

There is one marked address among $`N`$ possibilities. Apply the bare phase
oracle once to each of $`t`$ address registers in a single layer. An arbitrary
register is traced out immediately after the layer, with only its position
flagged. The decoder must identify the mark with certainty for every loss
position. Count every call, including the erased one.

| Address count | Minimum calls for exact identification |
| --- | ---: |
| $`N\ge4`$, divisible by four | $`N/2`$ |
| $`N\ge6`$, equal to two modulo four | $`N/2+1`$ |
| Odd $`N\ge5`$ | $`(N+1)/2`$ |

The converse allows an arbitrary protected quantum register. The construction
on this page uses a protected register of dimension $`N`$ and also allows exact coherent
recovery of the queried mark-state span. The same query minimum therefore
applies to both tasks when the protected dimension is unrestricted. The
lossless singleton minimum is $`\lceil(N-\sqrt N)/2\rceil`$. One flagged loss
costs an additional $`\sqrt N/2+O(1)`$ calls. For $`N=3`$, two calls leave a
single surviving address. Conditional on any lost address of positive weight,
exactness would require each pair of surviving address probabilities to sum to
$`1/2`$, which is inconsistent with normalization. The
[three-call construction](flagged-erasure.md#other-address-counts-and-promises)
attains the minimum. Applying its tuple probabilities with the modular sum
tag gives coherent recovery as well. A known label suffices for $`N=1`$. At $`N=2`$ the
two oracles differ by a global phase and are indistinguishable.

## Two moments from the lost-address branches

For a query tuple, let $`c_a`$ count the occurrences of address $`a`$ and put
$`s_a=(-1)^{c_a}`$. Define the number $`K`$ of odd multiplicities, the number
$`C=\sum_{a:c_a\,\mathrm{odd}}c_a`$ of calls assigned to those addresses,
and $`X=\sum_a s_a=N-2K`$. Squared probe coefficients, summed over protected
memory, give a probability on tuples. A mixed probe that admits an exact
receiver also admits that receiver on every component of any pure-state
decomposition, so consider a pure probe.

For each lost position $`i`$ and hidden address $`a`$, the same-address branch
overlap of two distinct marks $`m,n`$ must vanish. That overlap is the signed
moment of $`s_m s_n`$ on the event that position $`i`$ holds $`a`$. Omitting the
phase at the erased position just multiplies this moment by the fixed sign
$`(-1)^{[a=m]+[a=n]}`$. Summing over lost labels and distinct pairs gives
$`\mathbb E X^2=N`$. Now keep the pairs that contain the hidden address and
average over the lost position. The weight of hidden label $`a`$ in a tuple is
$`c_a/t`$, so the second necessary identity follows from

```math
0=\mathbb E\sum_a\frac{c_a}{t}s_a\sum_{b\ne a}s_b
  =\frac{1}{t}\mathbb E[(t-2C)X-t].
```

These identities are necessary for every probe. Conversely, suppose the tuple
probability is invariant under relabeling addresses and permuting ports. At
each lost position, the same-address branch moment takes one value when the
hidden address belongs to the mark pair and one value when it lies outside.
The second identity sets the first value to zero. The first sets the sum over
all hidden addresses to zero for each pair, so the second value is also zero
for $`N\ge3`$. The [modular tag below](#probe-and-receiver) enforces the
remaining, different-address branch orthogonalities.

## Converse and the boundary at half the addresses

For $`t\le N/2`$ one has $`X\ge0`$ and $`C\ge K`$. Therefore

```math
t=\mathbb E[(t-2C)X]
 \le \mathbb E[(t-2K)X]
 =N-(N-t)\mathbb E X.
```

Thus $`\mathbb E X\le1`$. If $`t\lt(N-1)/2`$, then $`X\gt1`$ for every tuple.
At $`t=(N-1)/2`$, the bound forces $`X=1`$ with probability one, inconsistent
with $`\mathbb E X^2=N`$ for $`N\gt1`$.

At $`t=N/2`$, the inequality $`X^2\le NX`$ gives $`\mathbb E X\ge1`$ and
forces equality. A feasible probe is supported on $`X\in\{0,N\}`$, with
probability $`1/N`$ at $`X=N`$. For $`X=0`$, all calls use distinct addresses
because $`K=t`$. For $`X=N`$, all multiplicities are even, which requires an
even call count. Thus only address counts divisible by four can attain
$`t=N/2`$. This support restriction applies even to asymmetric probes.

## Explicit orbit weights

Within each chosen occupancy pattern, take the uniform distribution on its
distinct address tuples. The patterns below use all the available ports. Write
$`D`$ for all-distinct, $`A`$ for all calls at one address, $`B`$ for the pattern
$`(t-1,1)`$, and $`T`$ for one triple with the other calls at distinct
addresses. Let $`Y=(t-2C)X/t`$. Each case gives $`\mathbb E X^2=N`$ and
$`\mathbb E Y=1`$.

- **$`N=0\pmod 4`$.** Set $`t=N/2`$. Give $`A`$ weight $`1/N`$ and use $`D`$
  otherwise. Their $`(X,Y)`$ values are $`(N,N)`$ and $`(0,0)`$.
- **$`N=1\pmod 4`$.** Set $`t=(N+1)/2`$. Use $`D`$, which gives $`(-1,1)`$,
  with probability $`1-1/(N-3)`$. In the remaining probability, mix $`B`$ and
  $`A`$. Both give $`X=b=N-2`$ and their $`C`$ values are $`1`$ and $`t`$.
  Choose the conditional mean of $`C`$ to be $`t(b-1)/(2b)`$, which lies
  between those values for $`N\ge5`$. This gives conditional mean $`Y=1`$;
  the squared moment is $`1+(b^2-1)/(N-3)=N`$.
- **$`N=2\pmod 4`$.** Set $`t=N/2+1`$. Use $`A`$ with probability
  $`(N-4)/(N^2-4)`$, giving $`(N,N)`$. Otherwise mix $`D`$ and $`T`$ with
  conditional weights $`1/2+1/N`$ and $`1/2-1/N`$. They give $`(-2,2)`$
  and $`(2,-2)`$, so their squared moment is $`4`$ and their mean $`Y`$ is $`4/N`$.
- **$`N=3\pmod 4`$, $`N\ge7`$.** Set $`t=(N+1)/2`$. Give $`A,D,T`$ the
  weights $`1/(N+3),3/4,(N-1)/(4(N+3))`$, respectively. Their $`(X,Y)`$
  values are $`(N,N),(-1,1),(3,-3)`$.

## Probe and receiver

Use the square roots of the orbit distribution's tuple probabilities as
coherent amplitudes. Append the [modular sum tag](flagged-erasure.md#other-address-counts-and-promises)
to each tuple. For fixed surviving addresses, the sum modulo $`N`$ takes
different values for different hidden addresses. The tag makes different
hidden-address branches orthogonal even for distinct marks. The moment
identities handle overlaps at the same hidden address. For each flag, the
$`N^2`$ vectors indexed by mark and hidden address consequently form an
orthogonal family, each with squared norm $`1/N`$. The receiver measurement
projects onto their spans grouped by mark, with a complementary outcome on
the unused space.

For coherent recovery, keep the full oracle phases in the branch vectors.
At each flag a known isometry maps the normalized branches to
$`|m\rangle|a\rangle`$. For each input mark, its output is $`|m\rangle`$
tensored with the same maximally entangled state of the hidden port and the
receiver's second output. This proves linear recovery of superpositions,
including those entangled with a reference.

The protected tag uses $`\lceil\log_2 N\rceil`$ qubits in a binary encoding.
The preparation and flag-conditioned receiver are specified by the finite
amplitudes. For example, known two-level rotations can map the initial basis
vector to the probe in its $`N^{t+1}`$-dimensional space. For one flag, successive
two-level rotations can map the $`N^2`$ orthogonal branch vectors to known
basis labels using $`O(N^{t+2})`$ such rotations in the $`N^t`$-dimensional
receiver space. The query law charges the $`t`$ oracle uses and gives an explicit
memory budget. For $`N\ge8`$, [ordering the addresses](unprotected-search.md) eliminates the protected register at exactly these call counts. A sparse choice of multisets makes both preparation and coherent decoding polynomial in size with ideal rotations.
