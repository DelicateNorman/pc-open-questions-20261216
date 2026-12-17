# Reduction to a finite test at any given range

Use the conventions of [the question](statement.md). All transposes here are ordinary transposes. Results below are proposed for independent review.

## A basis before and after summing translates

Use letters $I,U=|1\rangle\langle0|,D=|0\rangle\langle1|,X=|1\rangle\langle1|$, with $I$ the two-dimensional identity. After taking tensor products, restrict both matrix indices to independent rows. Put $\alpha=\{U,X\}$ and $\beta=\{D,X\}$ in the sense of sets of positions. A word vanishes if either set contains neighbors. On a cycle apply this test also across the seam. Otherwise its matrix is
$$
 M_{\alpha,\beta}=\sum_s |\alpha\cup s\rangle\langle\beta\cup s|,
$$
where $s$ is independent and avoids the closed neighborhoods of both sets.

These surviving monomials are a basis on the cycle. Indeed fix the two directed differences of the row and column sets. For this block of entries, a monomial specifies a subset of the common occupied positions to be present. The allowed common sets form a down-set, and requiring containment of each possible subset gives its invertible inclusion matrix. Different directed differences use disjoint entries.

Expand any local density in these letters, pad with identities, discard zeros, and sum translates. Strip exterior identities, collecting identical words. The empty word supplies $NI$. For nonempty words of lengths at most $L$ on $N>2L$ sites there is no further relation: the long circular gap of identities identifies the starting point uniquely, so the orbit sums have disjoint supports in the monomial basis. In particular there are no hidden telescoping relations after this step. There are $F_{r+2}^2-F_{r+1}^2$ nonempty words of range at most $r$: take pairs of independent sets on an interval of length $r$ and require their union to meet its first site, then trim the right. Here $F_1=F_2=1$.

## Removing the dense transfer matrix

Write $C_{xy}=[x\cap y=\varnothing]$, $R_{xx}=z^{|x|}$, $J_{xx}=(-1)^{|x|}$, $Z_{xa}=[a\subseteq x]$, where $R$ and $J$ are diagonal. Inclusion-exclusion gives
$$
 C=ZJZ^{\mathsf T},\qquad Z^{-1}=JZJ.
$$
With $B(Q)=Z^{-1}QZ$ we have
$$
 Z^{-1}(QT-TQ)R^{-1}Z^{-\mathsf T}J
 = B(Q)-J B((RQR^{-1})^{\mathsf T})^{\mathsf T} J.
$$
Here $T=CR$, $z\ne0$. A word $w$ acquires $z^{d(w)}$ under conjugation by $R$, with $d=\#U-\#D$. Transposition interchanges $U,D$ and conjugation by $J$ gives $(-1)^d$. All operations respect translations.

## Local replacement rule

For a single $M_{\alpha,\beta}$, the $(x,y)$ entry of $B(M)$ is a sum over $s$ as above with $\alpha\cup s\subseteq x$ and $y\subseteq\beta\cup s$, each term weighted $(-1)^{|x|-|\alpha|-|s|}$. Require $\alpha\subseteq x$. Then the possible sets are precisely
$$
 y\setminus\beta\ \subseteq\ s\ \subseteq\ A=(x\setminus\alpha)\setminus N[\beta],
$$
where $N[\beta]$ includes $\beta$ and both neighbors of each site of $\beta$. Independence and avoidance of $N[\alpha]$ follow already from $x$. Hence the entry is zero unless $A=y\setminus\beta$, when it is $(-1)^{|x|-|\alpha|-|A|}$.

Read this equality one site at a time, still restricting both indices to independent sets. At $U$ the bits must be $(1,0)$; at $X$ they are $(1,*)$. At $D$ either bit is free and the sign is $(-1)^{x_i}$. At a spectator in $N[\beta]$, the input bit is zero with the same sign rule. Elsewhere the spectator bits must agree. Thus pad the word by one identity at each end and replace simultaneously, using the **original** neighbors:

| Letter | Replacement |
|---|---|
| $U$ | $U$ |
| $X$ | $X+U$ |
| $D$ | $D+I-U-2X$ |
| $I$ next to $D$ or $X$ | $I-U-X$ |
| Other $I$ | $I$ |

Expand and discard invalid words. For translation sums trim and combine, including the empty output. The same rule applies to the transposed input in the second term. This proves that the transformed commutator of a density of range $r$ has range at most $r+2$. Therefore for $N>2(r+2)$ its vanishing is equivalent to one and the same finite system for every $N$. A single successful test there implies commutation throughout that tail. The same threshold suffices for nontriviality of the input. A density with vanishing nonempty coefficients after collection gives $cNI$.

## Some all-range restrictions

* A diagonal charge is scalar: compare the matrix elements with the empty row, which is compatible with every row.
* At the **largest** nonzero word length $r\ge2$, no coefficient starting and ending with $D$ can survive. Project the transformed equation onto words $U w U$ of length $r+2$ with $w$ starting and ending with $D$. Only the first term contributes, since in the second both newly added sites can only be $D$ or $X$ after transposition. In the first term both inner endpoint letters must already be $D$. Keeping both and choosing the two exterior $-U$ gives coefficient $1$ for unchanged interior. No replacement decreases the degree. At unchanged interior degree every $D$ and $X$ must stay put; changing a neighboring $I$ to $-X$ is then forbidden. The projected square system is triangular with unit diagonal, ordered by interior degree. Its columns must have zero coefficients. Use $D w D$ with inner endpoints $U$ to exclude two $U$ endpoints by the second term, up to invertible signs and powers of $z$.
* For a fixed range the matrix, after clearing powers of $z$ in each column, has integer polynomial entries. The exceptional set in $\mathbb C^\times$ is either all activities or a finite algebraic set (maximal minors). Thus if the proposed statement fails anywhere, there is also a counterexample with algebraic activity and coefficients, by linear algebra over a number field. The number of ranges remains unbounded.

The endpoint argument does not handle a largest word starting and ending in $X$, or cancellations involving opposite flips. The finite elimination in [the rank certificate](finite.md) does not supply induction on range.
