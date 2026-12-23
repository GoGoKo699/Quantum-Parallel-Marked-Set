# Four losses remove the leading saving

[Repository](../README.md) · [Three losses](three-flagged-erasures.md) · [Finite checks](../verification/README.md#fixed-loss-threshold)

Let $`t_{r,L}(N)`$ be the minimum number of simultaneous [bare phase calls](model.md) that identify all $`r`$ marks among $`N`$ addresses with certainty after any $`L`$ queried ports disappear. The flag gives their positions. The trace occurs immediately after the layer. Every port costs one call, and the receiver may keep arbitrary protected memory. Fix $`r\ge1`$ and $`L\ge0`$ before taking the limit.

**Theorem.** For one mark the limiting call fractions are

```math
\lim_{N\to\infty}\frac{t_{1,L}(N)}N
=\begin{cases}
1/2 & L=0,1,\\
3/4 & L=2,\\
1/2+1/[2(1+a_*)] & L=3,\\
1 & L\ge4,
\end{cases}
\qquad a_*=\frac{\sqrt{6985}-37}{312}.
```

For every fixed positive mark count, the limit is **one** at every fixed $`L\ge4`$. For $`N\gt2r`$ the same query minima apply to coherent recovery of the queried states, including superpositions with a reference.

The [clean](moment-design.md), [one-loss](flagged-query-law.md) and [two-loss](two-flagged-erasures.md) results give the first two lines. [Three losses](three-flagged-erasures.md) still permit about $`0.935054 N`$ calls. A fourth loss tests how collisions at different addresses occur together. Those additional equations rule out **any** fixed fractional saving. The matching construction below requires only $`L`$ protected field elements. Its constants may grow very rapidly with the required accuracy in the call fraction. The gate complexity and the regime of growing loss or mark counts remain open.

## The equations seen by lost ports

Write $`c_i`$ for the number of occurrences of address $`i`$ in the query tuple, $`s_i=(-1)^{c_i}`$, and $`(c)_j=c(c-1)\cdots(c-j+1)`$ with $`(c)_0=1`$. Two different candidates contribute the relative sign $`\prod_{i\in S}s_i`$, where $`S`$ is their symmetric difference. For $`N\gt 2r`$ the possible sizes of $`S`$ are $`2,4,\ldots,2r`$, with every set of each size realized.

**Criterion.** With $`t\ge L`$ calls, exact recovery is possible precisely when there is an exchangeable distribution on nonnegative integer counts summing to $`t`$ such that for each such $`S`$,

```math
\mathbb E\!\left[\left(\prod_{i\in S}s_i\right)P(c)\right]=0
\qquad (\deg P\le L).
```

For necessity, an exact receiver works for every pure component of its probe. In the address basis, take squared amplitudes summed over the protected register. For fixed erased positions, the receiver's state is a positive sum of branch projectors indexed by the hidden ordered tuple of lost addresses. Distinct candidates have orthogonal supports. In particular the overlap for the same hidden tuple is zero. This overlap is the expectation of the product of the relative sign and the tuple indicator.

These linear constraints survive averaging over address and port permutations. Given the counts, a specified hidden tuple with multiplicities $`j_i`$ occurs with probability $`\prod_i(c_i)_{j_i}/(t)_L`$. Summing out positions gives the lower degrees. Falling factorial products span all the stated polynomials.

For sufficiency, assign each count vector its probability and split that probability equally among all orderings of its multiset. Prepare a pure superposition of ordered tuples with these square-root amplitudes. Take a prime $`q`$ between $`\max(N,t)`$ and $`2\max(N,t)`$, encode addresses in its field and give the ports distinct field labels $`\lambda_i`$. For a tuple of addresses $`b_i`$, append the protected values

```math
\sum_{i=1}^t \lambda_i^j b_i,\qquad 0\le j\lt L.
```

The survivors and these values determine the lost addresses by a Vandermonde system. Hence different hidden tuples have disjoint support on the receiver's registers. For the same hidden tuple, distinct candidates give orthogonal vectors by the criterion. Each branch norm depends only on the tuple. A known isometry sends every normalized nonzero branch, with its full oracle phase, to its candidate label and hidden tuple. The tuple register and the erased ports end in a joint state independent of the candidate. This proves coherent recovery by linearity. The tag costs $`L\lceil\log_2 q\rceil`$ qubits. The criterion itself is a finite rational linear program on count histograms.

## Scaling the repetitions

For a lower bound it suffices to take $`|S|=2`$ even when several addresses are marked. Suppose a subsequence has $`t/N`$ tending to a value strictly below one and $`L\ge3`$. The two-loss bound puts this value at least at $`3/4`$. Define

```math
X=\sum_i s_i,\quad U=\sum_i c_i s_i,\quad
Q=t-N/2,\quad a_N=(N-t)/Q,\quad a=\lim a_N\gt0.
```

The degree-zero condition gives $`\mathbb E X^2=N`$. Reserve one call at each odd address and scale the remaining pairs of calls by $`Q`$. Set

```math
x_i=\frac{c_i-\mathbf{1}_{\{c_i\ \mathrm{odd}\}}}{Q},\qquad
n_N=\sum_{s_i=-1}x_i,\qquad
u_N=-U/Q.
```

There are $`(N-X)/2`$ odd addresses. Thus

```math
\sum_i x_i=1+\frac{X}{2Q},\qquad
u_N=a_N+2n_N-\frac XQ .
```

The error $`X/Q`$ tends to zero in mean square. Within each sign sort the fractions in decreasing order and pad by zeros. Their total is bounded. Pass to a subsequential limit in distribution of both lists and $`n_N`$ on the compact product of bounded intervals. Write $`n`$ for the limiting negative fraction and $`u=a+2n`$. The negative list has sum at most $`n`$, the positive list at most $`1-n`$. A remainder spread over many small fractions can disappear from the lists.

Keep the notation $`x_i,s_i`$ for the limiting lists and their signs. Put

```math
d=\sum_i x_i^2,\quad v=\sum_i s_i x_i^2,\quad
f=\sum_i x_i^3,\quad w=\sum_i s_i x_i^3,\quad
b=\sum_i x_i^4.
```

All these sums pass to the limit with their joint moments. Indeed the tail beyond rank $`k`$ of each sum of squares or higher powers is uniformly $`O(1/k)`$, by the total bound and sorting. For fixed $`j\ge2`$, replacing the scaled excess powers by $`c_i^j/Q^j`$ or $`(c_i)_j/Q^j`$ gives a summed error $`O(1/N)`$ since $`\sum_i c_i^{j-1}\le t^{j-1}`$.

Use $`D=\sum_i(c_i)_2`$. The pair condition implies the following zero means, first at degree two and then at degree three,

```math
U^2-\sum_i c_i^2,\qquad
U\sum_i s_i c_i^2-\sum_i c_i^3.
```

Divide by $`Q^2`$ and $`Q^3`$ respectively. The resulting identities are

```math
\mathbb E g=\mathbb E h=0,\qquad
g=u^2-d,\quad h=uv+f .
```

## What the fourth loss detects

For $`L\ge4`$, each expression below is a sum of pair signs times polynomials of degree at most four. Hence each has zero mean.

```math
D\left(U^2-\sum_i c_i^2\right),\quad
\left(\sum_i s_i c_i^2\right)^2-\sum_i c_i^4,\quad
U\sum_i s_i c_i^3-\sum_i c_i^4 .
```

Dividing by $`Q^4`$ yields $`\mathbb E[dg]=\mathbb E[v^2-b]=\mathbb E[uw+b]=0`$. Let $`P,M`$ denote the squared masses $`\sum x_i^2`$ of the positive and negative lists, respectively. Then $`d=P+M`$, $`v=P-M`$, $`M\le n^2`$ and $`w\ge-nM`$. Summing the three zero-mean quantities gives

```math
du^2-4PM+uw\ \ge\ P(u^2-4n^2)+M u(u-n).
```

Since $`u=a+2n`$ and $`a\gt0`$, both coefficients are strictly positive. Thus $`d=0`$ almost surely. This contradicts $`\mathbb E g=0`$ because $`u\ge a`$. The lower limit of the call fraction is therefore at least one.

## An exact construction near one call per address

Fix $`r,L`$ and any $`\delta\gt0`$. We build a count law with $`t/N`$ tending to a number between one and $`1+\delta`$. First make individual signed moments vanish. Conditioning on the exact call budget spoils the cancellations slightly. A final change of probabilities restores them **exactly**.

### Finitely many equations

For each allowed difference size $`m`$ sum over ordered distinct addresses, using the first $`m`$ for the difference set. Take all rows of the form

```math
G_j=\sum_{i_1,\ldots,i_k\ \mathrm{distinct}}
\left(\prod_{\ell=1}^m s_{i_\ell}\right)
\prod_{\ell=1}^k(c_{i_\ell})_{j_\ell}.
```

Here $`k\ge m`$, all exponents are nonnegative integers with sum at most $`L`$, and $`j_\ell\gt0`$ for $`\ell\gt m`$. Use the index $`j`$ to include the choices of $`m,k`$. For exchangeable counts every summand has the same expectation, so these are exactly the needed equations. There are $`C`$ rows, counting any repetitions, and $`k\le B=2r+L`$. Both bounds are independent of the allowed counts. Choose an integer $`R\gt(2C+2)B+L`$.

### A distribution with many vanishing moments

Take $`R+2`$ count values $`b_0=0,b_1=1,b_2=2`$ and $`b_j=(j-2)H+(j\bmod 2)`$ for $`3\le j\le R+1`$, with $`H`$ a large even integer. Give each node mass

```math
p_j\ \propto\ \frac{1}{\prod_{\ell\ne j}|b_j-b_\ell|}.
```

The parities alternate. Comparing the degree-$`R+1`$ coefficients in the Lagrange interpolation formula for powers up to $`R`$ yields

```math
\sum_j p_j(-1)^{b_j} b_j^k=0,\qquad 0\le k\le R .
```

As $`H`$ increases, the first three probabilities approach $`1/4,1/2,1/4`$. Each other probability is $`O_R(H^{-2})`$, as its denominator has two additional factors of order $`H`$. Thus the mean $`\mu`$ tends to one. It exceeds one since the odd probability is half, odd and even values contribute equally to the mean, and some odd values exceed one. Fix $`H`$ so that $`\mu\lt1+\delta`$.

### Conditioning on the total

Take independent counts at all addresses with this law. Condition on their sum equaling the nearest integer $`t`$ to $`N\mu`$. Let $`y_j`$ count addresses at node $`b_j`$. The conditioning probability is $`\Theta(N^{-1/2})`$. We will also need a uniform lower bound on the probabilities of nearby histograms.

For the upper bound, $`\phi(\theta)=\sum_j p_j e^{i\theta b_j}`$ obeys $`|\phi(\theta)|\le e^{-c\theta^2}`$ on $`[-\pi,\pi]`$ for a constant $`c\gt0`$, by positive variance near zero and the presence of 0 and 1 elsewhere. Integrate $`\phi(\theta)^N e^{-it\theta}`$ with measure $`d\theta/(2\pi)`$.

For the lower bound, choose each of $`y_2,\ldots,y_{R+1}`$ in an integer interval of width $`\sqrt N`$ around its mean. The equations $`\sum y_j=N`$ and $`\sum b_j y_j=t`$ determine integer $`y_1,y_0`$ within $`O(\sqrt N)`$ of their means. For large $`N`$ all entries are positive. Stirling's formula gives each histogram probability $`\Theta(N^{-(R+1)/2})`$ before conditioning, uniformly in this box. Indeed the multinomial prefactor has this order, and deviations of size $`O(\sqrt N)`$ change the exponential factor by only a bounded factor by Taylor expansion at $`p`$. There are $`\Theta(N^{R/2})`$ choices. After conditioning each has mass at least $`c' N^{-R/2}`$ for some $`c'\gt0`$.

For example, take three independent $`\mathrm{Binomial}(2,1/2)`$ counts. Their first two parity signs have zero product mean. Conditioning the total to three changes this mean to $`4/20=1/5`$, by summing the six permutations of $`(2,1,0)`$ and the tuple $`(1,1,1)`$ with their binomial weights.

Let $`G`$ collect the rows as a column. Write $`e=\mathbb E G`$ under the conditioned law. For one summand of a row, Fourier inversion for the total replaces a factor $`\phi`$ at each signed address by

```math
\sum_j p_j(-1)^{b_j}(b_j)_{j_\ell}e^{i\theta b_j}
=O\!\left(|\theta|^{R+1-j_\ell}\right).
```

Use this at **two** signed addresses, present even for the smallest difference. All other distinguished factors are bounded. The remaining $`N-k`$ factors give Gaussian decay. The absolute numerator is bounded by a constant times the integral of $`|\theta|^{2R+2-L}e^{-c(N-k)\theta^2}`$. Divide by the conditioning probability and sum over at most $`N^B`$ terms per row to obtain

```math
\|e\|=O(N^{B-R-1+L/2}).
```

### Repairing the conditional probabilities

Each row is an integer polynomial of degree at most $`B`$ in the histogram. To count assignments of the distinguished addresses to nodes, multiply the falling factorials of the bin sizes at their assigned multiplicities. All other factors are fixed integers for that assignment. Hence $`\|G\|=O(N^B)`$ uniformly.

Set $`T=\mathbb E[GG^{\mathsf{T}}]`$. We need a bound on its nonzero eigenvalues whose exponent is independent of the alphabet size. If its rank $`s`$ is zero the equations already hold. Otherwise choose $`s`$ linearly independent row functions on the support and let $`T_0`$ denote their principal submatrix.

Evaluate those functions at $`s`$ independent conditioned histograms as the columns of a square matrix. Its determinant is nonzero for some choice by independence of the functions. Eliminating $`y_0,y_1`$ in every sample gives a nonzero polynomial of degree at most $`sB`$ in the free bins. On an independent uniform draw from the boxes above, the chance of zero is $`O(1/\sqrt N)`$. To see this, expand in the last variable. If its degree is $`j`$, the leading coefficient has total degree at most $`sB-j`$. Apply induction to that coefficient and the univariate root bound to the remaining $`j`$ possible roots.

The actual conditional mass at every point of these boxes is bounded below by a constant times the uniform mass. Thus the determinant is nonzero with probability bounded below, and then its integer absolute value is at least one. Expanding the expected square over two permutations and using column independence gives $`s!\det T_0`$. It follows that $`\det T_0`$ is bounded below by a positive constant. The estimates are uniform over the finitely many choices of rows. Since $`\|T\|=O(N^{2B})`$, bounding the other $`s-1`$ eigenvalues of $`T_0`$ and applying interlacing gives

```math
\lambda_{\min}^{+}(T)\ \ge\ c'' N^{-2(C-1)B}.
```

Multiply each conditional probability by $`1-G^{\mathsf{T}}T^+e`$, where $`T^+`$ is the Moore–Penrose inverse. The change of factor from one is uniformly

```math
O\!\left(N^{2CB-R-1+L/2}\right)=o(1).
```

The factors are therefore positive for large $`N`$. The unnormalized row means are exactly $`e-TT^+e=0`$, since the range of $`T`$ is the span of the possible vectors $`G`$ and contains their mean. Normalize. Exchangeability survives because the factors depend only on the histogram.

This proves feasibility with an exact integer total and exact zero overlaps. Equivalently one may find rational feasible weights by the finite program. Apply the protected-tag receiver above. Taking $`N`$ large at each fixed $`\delta`$ and then letting $`\delta`$ decrease proves the upper limit one. The proof gives no small finite threshold for this construction. It does explain why even a large fixed number of losses requires no further increase in the leading fraction.
