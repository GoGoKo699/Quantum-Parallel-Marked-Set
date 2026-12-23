# Two flagged losses change the exact query law

[Repository](../README.md) · [One-loss query law](flagged-query-law.md) · [Verification](../verification/README.md#two-flagged-erasures)

One unknown address is marked among $`N`$ possibilities. Prepare $`t`$ address
registers and a protected register. Call the same bare marked-address phase
oracle in parallel on the $`t`$ ports. Immediately after the layer an arbitrary
pair of ports is traced out and their positions are flagged. Every port is
charged, including those lost. No operation intervenes between the layer and loss.

With unrestricted protected dimension, the minimum $`t_2(N)`$ is the same for
exact label identification and exact coherent recovery. For $`N\ge32`$,

```math
\left\lceil\frac{3N}{4}-\frac12\right\rceil
\ \le\ t_2(N)\ \le\
\left\lceil\frac{3N}{4}\right\rceil+1 .
```

The construction uses $`O(\log N)`$ protected qubits. A single flagged loss
instead costs $`N/2+O(1)`$ calls. For any fixed number of flagged losses and
fixed target success $`0\lt p\lt1`$, the optimal number of calls divided by
$`N`$ tends to $`(1-\sqrt{1-p})/2`$.

A third erased port can reveal a repeated address and a different address together. The [three-loss law](three-flagged-erasures.md) prices this extra constraint. The [fixed-loss theorem](fixed-loss-threshold.md) explains why a fourth loss raises the limiting exact fraction to one.

## Five occupancy moments

For a tuple, let $`c_a`$ be the multiplicity of address $`a`$, let
$`s_a=(-1)^{c_a}`$, and let $`K`$ count odd multiplicities. Write $`C`$ for
the sum of those odd multiplicities, and define

```math
X=\sum_a s_a=N-2K,\qquad U=\sum_a c_a s_a=t-2C,
```

```math
D=\sum_a c_a(c_a-1),\qquad V=\sum_a c_a(c_a-1)s_a .
```

Use squared probe amplitudes summed over protected degrees of freedom as
a probability distribution on tuples. A pure probe suffices for the
converse because an exact receiver for a mixed probe works on every pure
component. For each flagged pair and each hidden ordered address tuple,
the matching-branch overlap for distinct marks $`m,n`$ must vanish.
Keeping the full oracle phases, this overlap equals the expectation of
$`s_ms_n`$ times the indicator of that hidden tuple.

The diagonal branch constraints are linear in the tuple probabilities.
Average them over address and port permutations. The following sums
of overlaps give five necessary identities.

| Hidden addresses and mark pairs | Identity |
| --- | --- |
| All hidden addresses and all mark pairs | $`\mathbb E X^2=N`$ |
| One hidden address, mark pairs containing it | $`\mathbb E XU=t`$ |
| Both hidden addresses equal, all mark pairs | $`\mathbb E[D(X^2-N)]=0`$ |
| Both hidden addresses equal, mark pairs containing it | $`\mathbb E XV=\mathbb E D`$ |
| Distinct hidden addresses that form the mark pair | $`\mathbb E U^2=t+\mathbb E D`$ |

The one-port constraint follows by summing over the second hidden address.
For the first and third conditions, summing over ordered pairs of distinct
marks gives $`X^2-N`$. For the second and fourth, the sums are proportional
to $`\sum_a c_a s_a(X-s_a)`$ and
$`\sum_a c_a(c_a-1)s_a(X-s_a)`$. The last comes from
$`\sum_{a\ne b}c_a c_b s_a s_b=U^2-D-t`$. These sums average over the
relevant port positions.

For a symmetric distribution and $`N\ge4`$, the identities also imply
every same-hidden-branch overlap vanishes. For an equal hidden pair there
are two possible values, according to whether the repeated address is
in the mark pair. The third and fourth identities set both to zero. For
a distinct hidden pair there are three possible values, according to
whether zero, one or two hidden addresses belong to the mark pair. The
fifth identity sets the value for two to zero. In the one-port constraint,
fix a hidden address in the mark pair and sum over the second address.
Only terms with one shared address can survive, so their common value
is zero. The first identity then sets the value for zero to zero.

## Converse

An exact two-loss receiver also handles one loss by discarding a second
port. The [one-loss converse](flagged-query-law.md#converse-and-the-boundary-at-half-the-addresses)
implies $`t\ge N/2`$. At $`t=N/2`$ it forces support on $`X=0`$ and $`X=N`$,
with probability $`1/N`$ at $`X=N`$. At $`X=0`$ all calls are distinct,
so $`D=0`$. At $`X=N`$ all multiplicities are even, so $`D\gt0`$. This
violates $`\mathbb E[D(X^2-N)]=0`$. It suffices to consider $`N/2\lt t\le3N/4`$.

Write $`Q=t-N/2`$, $`Z=N-t`$, $`A=C-K`$, $`B=t-C`$ and
$`Y=t-K=A+B=Q+X/2`$. Here $`A`$ counts the excess above one call at
odd-multiplicity addresses, and $`B`$ counts calls at even-multiplicity
addresses. Concentrating each kind of excess maximizes its sum of squares,
so

```math
D\le A(A+1)+B(B-1)\le Y(Y-1)+2A .
```

Since $`U=-Z+X-2A`$, the first two moments and $`X\ge-2Q`$ give

```math
\mathbb E X=1-\frac{2}{Z}\mathbb E[AX]
\le 1+\frac{4Q}{Z}\mathbb E A .
```

Substitute the equality into the expansion of $`\mathbb E U^2=t+\mathbb E D`$:

```math
\mathbb E D=Z(Z-1)+4Z\mathbb E A+4\mathbb E A^2 .
```

As $`1/2\le Q\le Z`$, the pointwise bound on $`D`$ yields

```math
\begin{aligned}
\mathbb E D
&\le Q(Q-1)+(Q-\tfrac12)\mathbb E X+N/4+2\mathbb E A\\
&\le Q^2+N/4-\tfrac12+4Z\mathbb E A .
\end{aligned}
```

The last line uses $`Q(Q-\tfrac12)\le Z(Z-\tfrac12)`$. Comparing the two
bounds gives $`Z(Z-1)\le Q^2+N/4-\tfrac12`$. The identity
$`Z^2-Q^2=N(3N/4-t)`$ then gives $`t\ge3N/4-\tfrac12`$. The converse
allows arbitrary protected dimension and known receiver operations.

## Probe and coherent receiver

For $`N\ge32`$ set $`t=\lceil3N/4\rceil+1`$ and $`Z=N-t`$. The grid
$`N-2t,N-2t+4,\ldots`$, truncated at $`N`$, enforces the parity of
$`K=(N-X)/2`$. Choose a distribution on the grid with $`\mathbb E X=1`$,
$`\mathbb E X^2=N`$ and $`X\ge-4`$.

1. Use the adjacent grid points bracketing $`1`$ to make a mean-$`1`$
   distribution of variance at most $`4`$. Use an atom at $`1`$ if available.
2. Use the grid point in $`\{-4,-3,-2,-1\}`$ and the largest allowed
   point to make a second mean-$`1`$ distribution. If the endpoints are
   $`a,b`$, its variance is $`(1-a)(b-1)\ge2(N-3)`$.
3. Mix the two distributions to reach variance exactly $`N-1`$.

Conditional on $`X`$, use $`K`$ singletons and distribute the even
leftover $`Y=t-K`$ among the other addresses. All doubles give $`D=Y`$.
One even pile gives $`D=Y(Y-1)`$. The address budget follows from
$`t\le N`$. The lower bound on $`X`$ gives $`Y\ge Z`$, and
$`Z(Z-1)\ge t`$ for $`N\ge32`$. Mix the two patterns so that
$`\mathbb E[D\mid X]=Z(Z-1)`$. Within each pattern use the uniform
distribution on ordered tuples. Here $`C=K`$, $`V=D`$ and $`U=-Z+X`$.
The mean, second moment and conditional collision moment therefore give
all five identities. Prepare amplitudes equal to the square roots of
these tuple probabilities.

Label addresses in a prime field of size $`q`$, with
$`\max(N,t)\le q\lt 2\max(N,t)`$. Give the ports distinct labels
$`\lambda_i`$ in this field. Append two protected field elements to
each tuple $`(a_1,\ldots,a_t)`$:

```math
\sum_i a_i,\qquad \sum_i\lambda_i a_i .
```

At fixed survivors these are two linear equations in the hidden addresses,
with determinant $`\lambda_j-\lambda_i\ne0`$ for lost ports $`i,j`$.
Thus different hidden tuples have disjoint survivor supports. The five
moments give orthogonality across marks at the same hidden tuple. The
known receiver isometry sends each normalized branch, including its full
oracle phase, to the mark label and the ordered hidden tuple. Its squared
branch norm is the prequery probability of that tuple for every mark.
After decoding, the hidden-tuple output and the lost registers occupy one
fixed entangled state. Linearity proves exact recovery of the marked-state
span, including reference entanglement. The equivalence of the two
minimum query counts also follows for arbitrary finite $`N\ge4`$: any
exact identification probe supplies symmetric diagonal branch weights,
and the protected tags turn any such weights into a coherent protocol at
the same call budget.

At four addresses the lower bound already requires three calls. The
orbit weights $`1/16,9/16,3/8`$ on multiplicities $`(3),(2,1),(1,1,1)`$
satisfy the five identities at that budget. After two losses a single
address port survives, and its tag-assisted receiver is still exact.

The tags occupy $`2\lceil\log_2 q\rceil`$ protected qubits. The proof
specifies a finite amplitude preparation and a flag-dependent collective
basis change. Elementary-gate costs for these operations are separate
from the query law.

## Fixed-error recovery

Let $`t/N\to\alpha`$ with $`0\lt\alpha\lt1/2`$, and let $`L`$ be the fixed
number of lost ports. Give the receiver all ports to bound worst-case
success from above. Use a uniform mark prior. A purified probe can be
averaged coherently over address permutations without reducing its
uniform-prior success: retain the permutation in an orthogonal register
and use the appropriately relabeled original receiver. The symmetric
pure outputs have unit Gram diagonal and common real off-diagonal entry

```math
g=\frac{\mathbb E X^2-N}{N(N-1)}
\ \ge\ \frac{(N-2t)^2-N}{N(N-1)} .
```

The inequality uses $`X\ge N-2t\ge0`$. For $`M`$ equally likely pure
states with constant off-diagonal Gram entry $`g`$, optimal success is

```math
P_M(g)=
\frac{\big(\sqrt{1+(M-1)g}+(M-1)\sqrt{1-g}\big)^2}{M^2}.
```

For a direct proof, collect the state vectors as columns of $`F`$ and
let $`d`$ be the common diagonal entry of $`(F^\dagger F)^{1/2}`$.
The square-root measurement attains $`d^2`$. The dual operator
$`d(FF^\dagger)^{1/2}/M`$ dominates each prior-weighted pure state
because the expectation of $`(FF^\dagger)^{-1/2}`$ on each state,
with the inverse on its support, equals $`d`$. Its trace is $`d^2`$.
The Gram eigenvalues are $`1+(M-1)g`$ and $`1-g`$ with multiplicities
one and $`M-1`$. For $`g\ge0`$ the displayed success is nonincreasing
in $`g`$, as follows by differentiating the sum of the square roots.
The upper bound tends to $`1-(1-2\alpha)^2`$.

For achievability use the uniform superposition over distinct ordered
tuples. Protect $`L`$ field sums $`\sum_i\lambda_i^j a_i`$ for
$`0\le j\lt L`$. The Vandermonde matrix for the lost positions is
invertible. Compute the hidden addresses into a register and measure it
to read the branch of the partial trace. With probability $`1-L/N`$ the
mark is among the remaining addresses. Conditioned on each hidden tuple,
the surviving states for these marks are the uniform distinct-address
experiment with $`N-L`$ addresses and $`t-L`$ ports. Its Gram entry uses
$`\mathbb E X^2=((N-L)-2(t-L))^2`$, and its square-root measurement has
the same success for every remaining mark. Thus worst-case success tends
to $`4\alpha(1-\alpha)`$. Inverting the increasing law for
$`0\lt\alpha\lt1/2`$ gives the optimal limiting call fraction for each
$`0\lt p\lt1`$. This fixed-error comparison concerns classical identification.
