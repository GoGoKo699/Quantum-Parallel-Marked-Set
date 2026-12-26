# One lost call without protected memory

[Overview](../README.md) · [Query optimum](flagged-query-law.md) · [Finite checks](../verification/README.md#search-without-protected-memory)

A protected register can hold a checksum of all query addresses. Where can that information go when **every** register must face the oracle and the erasure? The order of the addresses can identify the missing letter. Changing the order leaves the acquired phase unchanged.

For one mark among $`N\ge8`$ addresses and one arbitrary flagged loss, the following numbers of simultaneous bare phase calls are optimal even when **nothing quantum is protected**.

| Address count | Calls |
|---|---|
| $`N\equiv0\pmod4`$ | $`N/2`$ |
| $`N\equiv2\pmod4`$ | $`N/2+1`$ |
| Odd $`N`$ | $`(N+1)/2`$ |

The constructions recover the full queried span coherently. They use polynomially many occupied address words and polynomially many known gates with ideal rotations. The [lower bounds](flagged-query-law.md#converse-and-the-boundary-at-half-the-addresses) allow arbitrary protected storage.

At $`t=N/2`$, any exact pure probe for **label identification**, even one with a protected register, must occupy at least $`N^2`$ different address words. Equality is possible **if and only if a real Hadamard matrix of order $`N`$ exists**. Given that matrix, a probe on the queried ports alone reaches equality and recovers coherently. The general existence question for Hadamard matrices is separate.

## What the receiver must preserve

Write $`w=(w_1,\ldots,w_t)`$ for a word, $`c_j`$ for its count of address $`j`$ and $`s_j(w)=(-1)^{c_j}`$ for its phase if the mark is $`j`$. Use the probability $`p(w)`$ given by the squared norm of the probe coefficient, including any protected degrees of freedom. The support count is the number of words with positive probability.

Fix a lost position $`i`$. For each possible hidden value $`y`$ the [same-branch orthogonality test](flagged-erasure.md#model) requires

```math
\sum_{w:w_i=y} p(w)s_j(w)s_k(w)=0 \qquad (j\ne k).
```

These are full word phases. Within any one branch the phase from the missing letter multiplies each candidate column by a fixed sign.

Suppose that deleting any one coordinate leaves all support words distinct. This is minimum Hamming distance at least two, the deletion property used in [irredundant orthogonal arrays](https://arxiv.org/pdf/1404.3586#page=5). Then the displayed equations suffice. Prepare amplitudes $`\sqrt{p(w)}`$ on the words alone. At a fixed flag, different hidden values have disjoint supports after deletion. For the same hidden value the normalized survivor vectors for different marks are orthogonal by the equations. A known isometry sends each such vector, **with its full phase**, to $`|j\rangle|y\rangle`$. On the queried state for mark $`j`$, including the lost system, the result is

```math
|j\rangle\otimes\sum_y\sqrt{\Pr(w_i=y)}\,|y\rangle|y\rangle_{\rm lost}.
```

The second factor is independent of the mark, which proves coherent recovery. All unitaries in the decoder are chosen from the known probe and the flag.

## Why half the addresses force a square support bound

Assume that four divides $`N`$ and $`t=N/2`$. The [boundary argument](flagged-query-law.md#converse-and-the-boundary-at-half-the-addresses) forces every occupied word to be either all even in its counts or all distinct. Put $`X=\sum_j s_j`$. In those two cases $`X=N`$ and $`X=0`$, respectively.

For every nonempty branch $`w_i=y`$, summing the orthogonality equations gives $`\mathbb E[X^2\mid w_i=y]=N`$. Thus the all-even probability within this branch is exactly $`1/N`$. Write $`D`$ for the all-distinct event. For $`j\ne k`$,

```math
\mathbb E[s_j s_k\mid w_i=y,D]=-\frac{1}{N-1}.
```

Under this conditioning $`s_y=-1`$. Thus the mean of $`s_j`$ for $`j\ne y`$ is $`1/(N-1)`$. Put $`p_i(j)=\Pr(w_i=j\mid D)`$. Averaging over $`y`$ gives

```math
\mathbb E[s_j\mid D]=\frac{1-Np_i(j)}{N-1}.
```

The left side is independent of $`i`$, so $`p_i(j)=p(j)`$ at every port. On $`D`$ an address appears at most once, giving a second expression $`1-2t p(j)`$ for the same mean. Equating the two yields $`p(j)=1/N`$. Since $`\Pr(D\mid w_i=y)`$ is constant, the unconditional distribution of each port is uniform too. This argument allows zero-probability branches at the outset.

In each of these $`N`$ branches form a matrix with one row per occupied word and columns indexed by marks. Its entries are $`\sqrt{\Pr(w\mid w_i=y)}\,s_j(w)`$. The columns are orthonormal, so there are at least $`N`$ rows in every branch, hence $`N^2`$ words overall. The reduction to one row per word remains valid with protected memory because the tag at a word is independent of the unknown mark.

Equality makes each matrix square. Its rows have norm one, so each conditional word probability is $`1/N`$. Multiplication by $`\sqrt N`$ gives a real Hadamard matrix, a sign matrix with orthogonal columns.

## A matching Hadamard receiver

Take an order-$`N`$ real Hadamard matrix. Negate columns as necessary to make its first row all positive. Each other row is balanced. Each pair of different nonfirst rows realizes every sign pair exactly $`N/4`$ times by balance and orthogonality.

1. Include all $`N`$ constant words of length $`t`$.
2. For each nonfirst row, separate the addresses by sign. For each of its two classes put the $`t`$ addresses in a fixed order and include all $`t`$ cyclic shifts.
3. Prepare the equal superposition of these $`N^2`$ words.

Two different shifts of one order disagree everywhere. Opposite sign classes of the same row are disjoint. Classes from different rows intersect in only $`N/4\lt t-1`$ addresses. A constant word and an all-distinct word agree at most once. Thus any one deletion leaves all the words distinct.

At fixed $`i,y`$, one constant word and one shift for each nonfirst row survive the branch condition. Since $`t`$ is even the constant contributes the all-positive row. Each other word contributes the corresponding row multiplied by minus its sign at $`y`$. These row signs leave the columns orthogonal. The decoder can recover the row and hidden letter reversibly from the survivor word, correct that known row sign and apply the transpose of the normalized Hadamard matrix.

For eight addresses label both rows and columns by three-bit strings and use entries $`(-1)^{b\cdot j}`$ with binary inner product. This gives four calls, 64 words and an eight-dimensional orthogonal transform for each hidden letter. Tensor powers of the two-dimensional Hadamard give the same recipe at every power of two at least eight.

## A construction independent of Hadamard existence

Use the [one-loss orbit weights](flagged-query-law.md#explicit-orbit-weights) at the optimal call count. Denote the constant, distinct and one-triple patterns by $`A,D,T`$, respectively. In the odd-call case $`N\equiv1\pmod4`$ replace the old pattern $`B`$ by a singleton and $`h=(t-1)/2`$ different doubled addresses, called $`B'`$. Both have one odd count and exactly one call on odd addresses. With uniform relabeling the two one-loss moments are unchanged. Keep the probability of each pattern.

For each labeled multiset select **one** cyclic order and put equal conditional probability on all its shifts. A constant gets a single word. For every position $`i`$ the probability of seeing $`y`$ in that position given the multiset is $`c_y/t`$. Hence the required sums depend only on the expectations of $`c_y s_j s_k`$. They agree with the fully permuted probe. It remains to keep words separated.

### Choosing cyclic orders

For $`N\ge9`$ the nonconstant patterns used together are $`D,T`$ or $`D,B'`$, or just $`D`$. Two words from different patterns in the same mixture always differ in at least two positions. In particular a triple or at least two doubles need at least two changes to become all distinct. Constant words are separated from all these patterns. Within one multiset distinct shifts cannot differ in just one position, since they have the same counts. A singleton in each nonconstant multiset makes all its shifts distinct.

Process the multisets of a given pattern in any order. Only a multiset differing by one replacement can cause a conflict. A fixed earlier cyclic order forbids at most as many new cyclic orders as there are occurrences of the letter to replace in the earlier multiset. Indeed each occurrence determines the whole new word once replaced, up to rotation.

| Pattern | Available cyclic orders | Maximum forbidden by all neighbors |
|---|---:|---:|
| $`D`$ | $`(t-1)!`$ | $`t(N-t)`$ |
| $`T`$ | $`(t-1)!/6`$ | $`(t-3)(N-t+2)`$ |
| $`B'`$ | $`(t-1)!/2^h`$ | $`N-h-1+2h`$ |

For $`T`$ a one-letter change preserving the pattern must move a singleton to a fresh label. For $`B'`$ it either moves the singleton to a fresh label or interchanges the roles of the singleton and one doubled label. In the latter case there are two occurrences to replace in the earlier word.

For $`N\ge12`$ the available count strictly exceeds the forbidden count. Indeed $`N\le2t`$. For $`D`$ compare with $`t^2`$ from $`t=6`$ onward. For $`T`$ compare with $`(t-3)(t+2)`$ from $`t=8`$ onward. For $`B'`$ compare with $`3t`$ from $`t=7`$ onward. Each inequality holds at the indicated start and the factorial side grows faster at each subsequent admissible step. Thus there is always an order to choose.

### The small sizes

Use the Hadamard construction at eight. For nine, ten and eleven the [finite checker](../verification/check_unprotected_search.py) supplies a deterministic greedy certificate. Use addresses starting at zero, order the distinct subsets lexicographically, and for a triple order by its repeated label then by its increasing singleton list. At nine, choose the singleton $`a`$ uniformly, then double both $`a+b`$ and $`a-b`$ modulo nine for uniform $`b\in\{1,2,3,4\}`$. Process these multisets in order of $`(a,b)`$. Conditional on the singleton, every other label is doubled with probability $`1/4`$. Only the singleton sets the signs, so the means of $`c_y s_j s_k`$ equal those under full relabeling. In each case take the first lexicographic ordering whose shifts produce no conflict. The check verifies every deletion and every conditional sign inner product directly.

## Keeping the construction polynomial

Uniformly using all multisets would require a large nominal probe. Before choosing orders, compress each uniformly relabeled pattern to a distribution on at most

```math
R=1+N+N\binom{N}{2}
```

multisets. Keep the expectations of $`1,c_y,c_y s_j s_k`$ for every address $`y`$ and unordered pair $`j\ne k`$. Only these coordinates are needed, and a permutation of labels permutes the coordinates. Use the explicit small cases separately.

Start with one fixed multiset. At stage $`j=N,N-1,\ldots,2`$, using labels $`1,\ldots,N`$, mix the current distribution uniformly over swaps of $`j`$ with any of $`1,\ldots,j`$, including itself. After each stage keep a basic feasible solution of the nonnegative weight equations for the same feature means on these at most $`NR`$ multisets. Such a solution exists because the incoming weights work, and at most $`R`$ columns are needed by linear independence. Every later random swap updates the means by a fixed linear map. Consequently the compressed procedure has the same final means as the original uniform shuffle, which places a uniformly random remaining label at each step.

All feature entries are integers of magnitude at most $`t`$. At every stage the target means equal the uncompressed means with denominator dividing $`N!`$. Determinant bounds for an independent column basis hence give polynomial bit lengths for the weights. Rational linear programming and reduction to independent columns use polynomial time. For the cyclic orders one can fix a designated singleton in the first position and enumerate permutations of the remaining multiset in lexicographic order, stopping after at most one more than the stated forbidden count. Discarding other multisets in the compression cannot increase the count of forbidden orders.

There are $`O(N^4)`$ occupied words overall. With $`W`$ such words, the probe can be prepared by $`O(W)`$ known two-level rotations on the address space, starting from an occupied basis word. At each flag the $`N^2`$ normalized mark and hidden-letter vectors have support within the $`W`$ distinct survivors. Elimination therefore needs at most $`O(WN^2)`$ two-level rotations there, followed by a basis relabeling. The retained $`c_y`$ moments ensure every hidden letter has positive probability. Each two-level operation on $`O(N\log N)`$ wires admits a polynomial size decomposition by a Gray path and controlled rotations. Work qubits used for preparation are returned before querying. New workspace can be supplied after the loss. There is no stored order label outside the queried registers.

Exactness uses ideal known rotations. Gate synthesis accuracy, routing and wall-clock time require separate accounting. The argument concerns one lost port and one mark. It leaves the [five-address protected-qubit question](flagged-erasure.md#the-protected-qubit-case) open.
