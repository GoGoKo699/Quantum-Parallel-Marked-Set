# Hamming weight after two lost query ports

[Two losses with one mark](two-flagged-erasures.md) · [Fixed-loss threshold](fixed-loss-threshold.md) · [Finite check](../verification/README.md#hamming-weight-after-two-losses)

Two protected field elements suffice for the **optimal finite success probability** of reporting the Hamming weight of an arbitrary string after two flagged losses. They let the receiver learn the missing oracle basis labels while preserving interference between all tuples with those labels. This gives an exact semidefinite program for every query budget $`q\ge2`$.

## Which oracle and which answer?

An unknown $`x\in\{0,1\}^n`$ controls the bit oracle

```math
O_x|i,b\rangle=|i,b\oplus x_i\rangle .
```

All $`q`$ calls act simultaneously. Immediately afterwards an arbitrary fixed pair of ports disappears, including both addresses and both response qubits. The receiver learns only the two positions. All calls count. The probe, protected memory and known operations are unrestricted. Each trial reports an integer from $`0`$ to $`n`$. Success means reporting $`|x|`$ exactly, and the guarantee is the minimum over strings and lost pairs.

The [singleton problem](two-flagged-erasures.md) supplies the count and asks **which address** is marked. Its bare phase oracle on complementary strings differs by a global sign. With any fixed number of bare calls, the two strings therefore have identical output statistics, even before loss. In particular the all-zero and all-one strings rule out worst-case counting success above $`1/2`$ in that model. The bit oracle has a phase-free response state as well as a phase-sensitive one. Their relative phase carries information about the count.

## The finite program

A letter $`(i,\pm)`$ denotes an address with response $`(|0\rangle\pm|1\rangle)/\sqrt2`$. Only a minus letter contributes a sign $`(-1)^{x_i}`$. For an ordered tuple $`a`$ of $`q`$ letters, write $`S(a)`$ for the set of addresses occurring an odd number of times **among the minus letters**. The full tuple acquires the phase $`\xi_x(S(a))`$, where

```math
\xi_x(S)=(-1)^{\sum_{i\in S}x_i}.
```

Let $`e=(r,s)`$, $`r\lt s`$, be the lost positions. The ordered pair of lost letters is $`\lambda=a_e`$. For a probability law $`\pi`$ on tuples define the joint branch and mask masses

```math
p_{e,\lambda,S}
=\sum_{a:\,a_e=\lambda,\ S(a)=S}\pi_a .
```

**Theorem.** The optimal worst-case success equals the maximum of $`\eta`$ over a single law $`\pi`$ and matrices $`B_{e,\lambda,w}`$ indexed by all subsets of $`[n]`$, subject to

```math
\begin{aligned}
\pi_a&\ge0,\qquad \sum_a\pi_a=1,\\
B_{e,\lambda,w}&\succeq0,\\
\sum_{w=0}^n B_{e,\lambda,w}
  &=\mathrm{diag}_S(p_{e,\lambda,S}),\\
\sum_\lambda \xi_x^\dagger B_{e,\lambda,|x|}\xi_x
  &\ge\eta \qquad (\text{all } e,x).
\end{aligned}
```

The matrix constraints hold for each $`e,\lambda`$. The branch masses already include the probability of the hidden letters, so the last line counts every trial. All constraints are linear or positive semidefinite. The program can be exponentially large.

### Why every strategy obeys the bound

A purification of the probe has the form $`\sum_a |a\rangle|v_a\rangle`$ with $`\pi_a=\|v_a\|^2`$. Expanding the partial trace in the letter basis gives a sum of outer products of subnormalized vectors, one per $`\lambda`$. Revealing $`\lambda`$ can only help. Within that branch the output is

```math
\sum_{a:\,a_e=\lambda}
 \xi_x(S(a))\,|a_{\bar e}\rangle|v_a\rangle .
```

Distinct tuples in the sum have distinct surviving words $`a_{\bar e}`$. Grouping them by mask gives orthogonal vectors of squared norms $`p_{e,\lambda,S}`$. Thus a known isometry identifies the branch with $`D\xi_x`$, where $`D=\mathrm{diag}_S\sqrt{p_{e,\lambda,S}}`$. The lost letters contribute only a common phase within the branch.

For a branch measurement with effects $`E_w`$, the matrices $`B_w=DE_wD`$ satisfy the program and reproduce its outcome probabilities. The shared law $`\pi`$ reflects that the probe is chosen before the loss positions are known.

### Why two checksums attain the bound

For $`m=\max(2n,q)`$, Bertrand’s postulate gives a prime $`m\lt p\lt2m`$. The $`2n`$ letters have distinct labels in $`\mathbb F_p`$, including the response sign. A probe with amplitudes $`\sqrt{\pi_a}`$ carries two protected field elements

```math
C_0=\sum_{\ell=1}^q a_\ell,\qquad
C_1=\sum_{\ell=1}^q \ell a_\ell .
```

Subtracting the surviving contributions coherently gives $`u=a_r+a_s`$ and $`v=r a_r+s a_s`$. Since $`s-r\ne0`$ in the field,

```math
a_s=(v-ru)/(s-r),\qquad a_r=u-a_s .
```

The receiver can read just these two letters. Every summand in one branch gives the same result, so this measurement preserves all within-branch coherence. The normalized tuple sums for the different masks can now be mapped to their mask basis vectors without measuring the mask. This implements precisely the revealed-branch experiment above.

On the support of $`D`$, the effects $`D^{-1}B_wD^{-1}`$ are positive and sum to the identity. Each $`B_w`$ vanishes on the kernel because $`0\preceq B_w\preceq D^2`$. Any completion on the kernel suffices, including for zero-mass branches. Thus every feasible score is attainable using only $`2\lceil\log_2 p\rceil`$ protected qubits during the layer. This is a sufficiency result. The minimum protected dimension and the cost of synthesizing the probe and readout are separate questions.

## The count at three calls per five bits

For $`n\ge4`$ and $`q=\lfloor3n/5\rfloor`$, let $`P_n`$ denote the finite optimum above. The [full counting proof](https://github.com/GoGoKo699/Quantum-Hamming-Weight-Query-Depth/blob/20a2177ccfa4057ddfbfc485d7a07d28419b2aa5/science/two-port-loss.md) gives

```math
\begin{aligned}
V-O(n^{-1})\le P_n\le V+O(n^{-1/4}),\\
V=0.7711374639900615\ldots .
\end{aligned}
```

Fair independent input bits and a uniform erased pair give the same limiting optimum. For comparison, in [singleton identification](two-flagged-erasures.md#fixed-error-recovery) any fixed target below certainty is achievable at this budget for sufficiently large $`n`$, while certainty requires $`3n/4+O(1)`$ calls. The [fixed-loss thresholds](fixed-loss-threshold.md) concern supplied mark counts and certainty. The counting limit above concerns two losses, a specific budget and every input weight.

### Why two uncertain bits remain

The probe gives equal probability to every mask $`S`$ with $`k=|S|\le q`$. Each member supplies one minus letter. A uniform set of $`d=\lfloor(q-k)/2\rfloor`$ outside addresses supplies two minus letters each. A leftover port carries a plus at a uniform unused address. The amplitudes are square roots of the resulting probabilities under uniform ordering.

With probability $`1-O(1/n)`$ the erased letters are minuses at distinct addresses $`i,j`$. By symmetry this ordered pair is then uniform. Given $`S`$, let $`r=|\{i,j\}\setminus S|`$. The probability of that particular ordered minus pair is

```math
\frac{h_r(k)}{q(q-1)},\qquad
h_r(k)=2^r\frac{(d)_r}{(n-k)_r},
```

where $`(a)_r`$ is a falling factorial. Each required outside address must be selected for doubling and contributes two possible positions. For $`k/n\to1/2`$, the factor $`h_r(k)`$ tends to $`5^{-r}`$. Thus the four membership patterns $`00,01,10,11`$ acquire squared amplitudes in the ratio $`1:5:5:25`$.

After the checksum readout and mask isometry, Walsh measurements recover the other $`n-2`$ bits with probability tending to one. Indeed the amplitudes for the correct outcomes average $`\sqrt{h_r(k)}`$ over the other mask bits with all signs aligned. Binomial concentration and Taylor expansion around half weight give an $`O(1/n)`$ error in these amplitudes after accounting for the uniform pair. The remaining state approaches $`|\phi_{x_i}\rangle|\phi_{x_j}\rangle`$ with

```math
|\phi_b\rangle=
\frac{|0\rangle+(-1)^b\sqrt5\,|1\rangle}{\sqrt6}.
```

### Reading the sum and bounding all other probes

For fair bits the optimum joint measurement of the **sum** has value

```math
\begin{aligned}
V&=\max_{c^2+s^2=1,\ c,s\ge0}
\frac{(A+\sqrt{10})^2+2(C^2+10)}{144},\\
A&=c+5s,\qquad C=5c+s .
\end{aligned}
```

At a maximizing pair let $`u=c|00\rangle+s|11\rangle`$, $`v=-s|00\rangle+c|11\rangle`$ and $`F=(|01\rangle+|10\rangle)/\sqrt2`$. The two vectors $`(u\pm F)/\sqrt2`$ report zero and two respectively. Their orthogonal complement reports one. On biased inputs this fixed measurement can score below $`V`$. The receiver uses the mean sign $`t`$ of the recovered bits and replaces $`F`$ by

```math
\sqrt{1-t^2/16}\,F+(t/4)v .
```

Direct evaluation for two independent draws of mean sign $`t`$ gives success at least $`V`$. Removing two bits changes the mean by at most $`4/n`$, and sampling the two addresses without replacement costs $`O(1/n)`$. The receiver adds the guessed sum to the recovered weight and gives an answer even on exceptional branches.

For the converse let $`Q_j`$ project onto the two-bit Walsh vectors indexed by strings of weight $`j`$. The fair-bit discrimination problem with diagonal amplitude matrix $`D`$ has prior-weighted states $`DQ_jD`$. The dual certificate for the limiting pair, rescaled by the inverse limiting amplitudes on both sides, gives a matrix $`Z\succeq Q_j`$ for all three sums. Hence for **any** four membership masses $`p_a=D_{aa}^2`$ the score is at most $`\mathrm{Tr}(DZD)=\sum_a g_a p_a`$. The diagonal of $`Z`$ is

```math
(g_{00},g_{01},g_{10},g_{11})
\approx(2.81134,1.06933,1.06933,0.57025).
```

For distinct minus losses the receiver can be given all other input bits. Marking one minus port per odd address and replacing membership by these port marks can only increase the bound. For a plus loss or a collision at most one port is marked, so its coefficient already covers success one. If $`|k-n/2|\le n^{3/4}`$, the marked fraction tends to $`5/6`$. Averaging over erased pairs therefore gives $`(g_{00}+10g_{01}+25g_{11})/36=V`$ in the limit.

The remaining masks give vanishing average success even with intact ports. For this normalized part let $`D`$ hold the square roots of the mask probabilities on its diagonal. Fourier inversion of the weight projectors bounds success by the angular mean of $`\|D U_\theta D\|_1`$, where $`U_\theta`$ rotates each mask qubit about the Pauli $`X`$ axis by $`\theta`$.

On each mask, total Pauli $`Y`$ has mean zero before rotation and mean of magnitude at least $`2n^{3/4}|\sin\theta|`$ afterwards. Splitting at half this separation, Hoeffding’s inequality and the trace norm Cauchy–Schwarz bound give

```math
\|D U_\theta D\|_1
\le 2\sqrt2\,e^{-\sqrt n\sin^2\theta/4}.
```

Its mean is $`O(n^{-1/4})`$. Cauchy–Schwarz bounds the coherent combination by the sum of the two normalized success bounds. This proves the upper bound under the fair prior and hence also in the worst case.
