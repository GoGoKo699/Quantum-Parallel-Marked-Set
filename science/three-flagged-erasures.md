# Three flagged losses and the role of twelve repeated addresses

[Repository](../README.md) · [Two losses](two-flagged-erasures.md) · [All fixed loss counts](fixed-loss-threshold.md) · [Checks](../verification/README.md#fixed-loss-threshold)

One address among $`N`$ is marked. Three arbitrary ports are erased immediately after the simultaneous phase calls, and only their positions are reported. With unrestricted protected memory the exact query minimum satisfies

```math
\lim_{N\to\infty}\frac{t_{1,3}(N)}N
=\frac12+\frac{1}{2(1+a_*)}
=0.935053835\ldots,\qquad
156a_*^2+37a_*-9=0,\quad a_*\gt0.
```

The probe must balance two conflicting requirements. Repeating many calls at an even address helps with the two-loss equations. A third loss can distinguish a pair of repeats at one address from a single call at another. The new constraint requires odd repeats as well. The limiting optimum balances one heavily used odd address against twelve equally used even addresses.

## Nine equations for three losses

Use the [hidden-tuple criterion](fixed-loss-threshold.md#the-equations-seen-by-lost-ports). The counts $`c_i`$ sum to $`t`$, the signs are $`s_i=(-1)^{c_i}`$, and $`(c)_j`$ is a falling factorial. Define

```math
\begin{aligned}
X&=\sum_i s_i, & U&=\sum_i c_i s_i,\\
D&=\sum_i(c_i)_2, & V&=\sum_i(c_i)_2s_i,\\
F&=\sum_i(c_i)_3, & W&=\sum_i(c_i)_3s_i.
\end{aligned}
```

For exchangeable counts, $`N\ge5`$ and $`t\ge3`$, it suffices and is necessary to set the means of the following nine entries to zero.

```math
\begin{aligned}
&(X^2-N)(1,D,F),\\
&XU-t,\quad XV-D,\quad XW-F,\quad D(XU-t),\\
&U^2-D-t,\qquad UV-F-2D .
\end{aligned}
```

Each is a sum over distinct mark pairs of pair signs times count polynomials of degree at most three. The last entry subtracts the coincident indices using $`c(c)_2=(c)_3+2(c)_2`$.

For the converse implication, five of these entries give all matching overlaps with at most two hidden addresses by the [two-loss reduction](two-flagged-erasures.md#five-occupancy-moments). The other four equations, together with these lower moments, resolve every pattern of three hidden addresses. Use distinct letters for distinct addresses. Averaging makes a matching overlap depend only on the pattern and on which of its letters are among the two candidate marks.

* **AAA.** Summing over all pairs gives the row with $`F(X^2-N)`$. Restricting to pairs containing A gives $`XW-F`$, up to the choice of ordering. Both possible overlaps vanish.
* **AAB.** If both A and B are the marks, summing gives $`UV-F-2D`$. For pairs containing A alone, sum out the last position of AAB using the known AA equation. Only the A-alone overlap remains after removing AAA and the both-hit term. For pairs containing B alone use $`D(XU-t)`$. Its coincident terms use $`c(c)_2=(c)_3+2(c)_2`$ and vanish by AAA and AA. Its distinct terms put one mark at B, and the both-hit part is already zero. Finally sum the third position against the AA equation with neither mark at A to obtain the neither-hit overlap.
* **ABC.** Sum out the third position against each known AB equation, first with both marks at A and B, then one, then neither. The repeated-letter terms vanish by AAB. In this order each sum sets one remaining overlap to zero.

The multiplicities of the indicated cases are positive for $`N\ge5`$. Thus the nine equations suffice. For example, at $`N=t=8`$ use the following probabilities and randomize addresses and ports uniformly.

| Nonzero counts | Weight out of 448 |
|---|---:|
| 5, 1, 1, 1 | 5 |
| 4, 4 | 4 |
| 4, 1, 1, 1, 1 | 27 |
| 3, 3, 1, 1 | 33 |
| 2, 2, 2, 1, 1 | 104 |
| 2, 2, 1, 1, 1, 1 | 171 |
| 2, 1, 1, 1, 1, 1, 1 | 104 |

The [finite check](../verification/README.md#fixed-loss-threshold) also evaluates the hidden-address overlaps directly. Three protected field sums separate different hidden tuples.

## Converse

Suppose $`t/N`$ tends to a value below one. Use the [scaled excess counts](fixed-loss-threshold.md#scaling-the-repetitions). After reserving one call for each odd address and dividing the rest by $`Q=t-N/2`$, the limiting total is one. Write $`n`$ for its odd-address share. The limiting fractions $`x_i`$ have signs $`s_i`$, positive for even addresses and negative for odd ones. Mass distributed over very small fractions may disappear in the limit. With $`a=\lim(N-t)/Q`$ and $`u=a+2n`$, the necessary equations give

```math
\mathbb E g=\mathbb E h=0,\qquad
g=u^2-\sum_i x_i^2,\quad
h=u\sum_i s_i x_i^2+\sum_i x_i^3.
```

We show that $`a\gt a_*`$ is impossible. Put $`\lambda=3+a`$. The expression $`g+\lambda h`$ is $`u^2`$ minus the following contributions of each fraction $`x`$,

```math
C_+(x)=(1-\lambda u)x^2-\lambda x^3,\qquad
C_-(x)=(1+\lambda u)x^2-\lambda x^3.
```

**Odd addresses.** Combining two negative fractions $`x,y`$ increases their total contribution by $`xy[2(1+\lambda u)-3\lambda(x+y)]`$, strictly positive when both are positive in magnitude because $`x+y\le n\le u/2`$. The function $`C_-`$ increases on $`[0,n]`$. Hence their sum is at most $`C_-(n)`$, including when mass has dispersed. If $`\lambda u\ge1`$ the even contributions are nonpositive, giving

```math
g+\lambda h\ \ge\ u^2-C_-(n)
=(a+n)(1-n)(a+\lambda n).
```

Equality at zero requires $`n=1`$ and a single negative fraction of size one. Then $`h=-a-1`$.

**Even addresses.** In the remaining case $`\lambda u\lt1`$ we have $`u^2-C_-(n)\ge(a+2n)^2-2n^2\ge a^2`$. Replace $`u`$ by $`a`$ in $`C_+`$ to increase its upper bound. For a finite list summing to one, choose a maximizer with the fewest nonzero fractions. At fixed $`x+y`$ the sum of two contributions is affine in $`xy`$. Its maximum therefore occurs at equal fractions or at a zero fraction. An unequal positive pair could therefore be improved by equalizing it or replaced without loss by one combined fraction. All nonzero fractions at this maximizer must be equal.

For a countable list of sum at most one, truncate the list and distribute the missing mass over arbitrarily many equal parts whose total contribution tends to zero. The same upper bound holds. Consequently

```math
g+\lambda h\ \ge\
a^2-\sup_{k\ge1,\ k\in\mathbb Z}
\left(\frac{1-\lambda a}{k}-\frac{\lambda}{k^2}\right).
```

To bound the supremum compare each term with $`a^2`$ and multiply the difference by $`k^2`$. The resulting polynomial is

```math
p_k(a)=k(k+1)a^2+(3k+1)a+3-k .
```

At $`a=a_*`$ it vanishes for $`k=12`$. As a quadratic in $`k`$ its vertex is $`(1-(3+a_*)a_*)/(2a_*^2)`$, between 11.88 and 11.90 by $`0.14928\lt a_*\lt0.14929`$. Thus 12 is the unique minimizing integer. Every $`p_k`$ increases strictly for positive $`a`$, and the terms inside the supremum tend to zero. Hence $`g+\lambda h\gt0`$ in this case when $`a\gt a_*`$.

Together the cases force all mass onto the single negative fraction if $`a\gt a_*`$, contradicting $`\mathbb E h=0`$. Thus $`a\le a_*`$, which gives the stated lower limit on $`t/N`$.

## From limiting fractions to an exact finite probe

Fix $`0\lt a\lt a_*`$ and take $`t`$ to be the nearest integer to $`N(1/2+1/[2(1+a)])`$. Use $`d=\sum x_i^2`$, $`v=\sum s_i x_i^2`$, $`f=\sum x_i^3`$, $`w=\sum s_i x_i^3`$ as in the scaling argument. Start with three distributions of the excess within a tuple.

| Allocation | Sign of $`h`$ | Value of $`g+\lambda h`$ |
|---|---:|---:|
| Twelve equal positive fractions | Positive | $`p_{12}(a)/144\lt0`$ |
| One negative fraction of size one | Negative | Zero |
| All excess in separate pairs at fresh addresses | Zero | $`a^2\gt0`$ |

The origin is strictly inside the triangle of $`(g,h)`$ values. Indeed mixing the first two to cancel $`h`$ gives negative $`g`$, which the third balances. Include two more allocations, one positive fraction of size $`1/2`$ or one, with the remainder in separate fresh pairs. Give them sufficiently small positive weights and adjust the original three weights to preserve both zero means.

For each allocation let $`z=X/\sqrt N`$ target the three values $`0,2,-2`$ with probabilities $`3/4,1/8,1/8`$, independently. Scale the first three equations by dividing by $`N`$ times $`1,Q^2,Q^3`$, the next four by $`\sqrt N`$ times $`Q,Q^2,Q^3,Q^3`$, and the last two by $`Q^2,Q^3`$. The fifteen limiting vectors have the form

```math
\big((z^2-1)(1,d,f),\ z(-u,v,w,-du),\ g,-h\big).
```

Their weighted average is zero since $`\mathbb E z=0`$ and $`\mathbb E z^2=1`$. In fact zero is interior in nine dimensions. A supporting functional through zero would vanish on all fifteen vectors by strict positivity of the weights. As a polynomial in $`z`$ it then has three distinct roots, so its quadratic and linear coefficients vanish separately for each allocation.

* For a positive fraction $`x=0,1/2,1`$ with remaining mass dispersed, $`(1,d,f)=(1,x^2,x^3)`$ spans three dimensions.
* The same three choices span three dimensions for $`(-u,v,w,-du)=(-a,x^2,x^3,-ax^2)`$. The single negative fraction violates the relation between the second and fourth entries, giving dimension four.
* The triangle spans the remaining two dimensions. Thus the only such functional is zero.

For each target $`z`$ choose an integer $`K`$ nearest to $`(N-z\sqrt N)/2`$ with $`K\equiv t\pmod 2`$. Give one call to each of $`K`$ different addresses. Split the even remainder $`t-K`$ according to the prescribed fractions, rounding down to even counts. Add the negative fraction to an occupied address or give positive fractions to fresh addresses. Give each remaining pair its own fresh address. This fits because $`K+(t-K)/2\le N`$ for large $`N`$. The parity count stays $`K`$, and each scaled vector converges to its stated limit.

The limiting hull contains a ball about zero. Moving each vertex by less than half the radius preserves positive support in every direction. Hence the finite equations admit exact nonnegative weights for all sufficiently large $`N`$. The original equations are integral, so rational weights suffice. Prepare the resulting coherent probe with the [three field sums](fixed-loss-threshold.md#the-equations-seen-by-lost-ports). Taking $`a`$ up to $`a_*`$ gives the matching upper limit. The argument does not determine a bounded additive remainder.
