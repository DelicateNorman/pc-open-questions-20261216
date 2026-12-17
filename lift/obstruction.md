# A limitation of the integral test

It is tempting to drop the hypothesis on $|g|$ in [the lower bound](lower.md) by treating $g$ as a unitary expectation. Even at a maximizing fixed point, this estimate need not hold for a given placement of the filters.

Use a star with four binary edges. Set
$$
 \sigma=\operatorname{diag}(4096,1)/4097,\qquad
 |\psi\rangle=(64|0000\rangle+|1111\rangle)/\sqrt{4097},\qquad
 \tau=(|\psi\rangle\langle\psi|+\sigma^{\otimes4})/2.
$$
Each reduction of $\tau$ is $\sigma$, and $\tau$ is positive definite. Take $G=\sigma$ at each leaf and $G=(\sigma^{-1/2})^{\otimes4}\tau(\sigma^{-1/2})^{\otimes4}$ at the center. The messages into the center are $\sigma$ and those into the leaves are $I/2$ (the unnormalized center output is $I$). There is only this one fixed point. The center factor is one and each leaf and edge factor is $1/2$. Each cover is a disjoint union of stars, so $Z_n=b^n=1$.

In (5), the state is $\tau$ at the center and $\sigma$ at the leaves. Put all inverse filters on the center. On every edge choose
$$
 U=(I+iX)/\sqrt{2},\qquad X=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$
The product of the four leaf traces is $1/4$. At the center, the diagonal contribution is $1/4$; the coherence $32/4097$ contributes with two positive signs since $i^4=1$. Thus
$$
 g(U,U,U,U)=\frac{1+(32/4097)(64^4+64^{-4})}{16}>1 .
$$
Even splitting each filter as $\sigma^{-1/4}$ on each end gives the same formula with $8$ replacing $64$ in the fourth powers, still greater than one. Such splitting is legitimate in (5) and (6): the two placements agree on all vectorized permutations, as do their inverses, since the tensor powers commute with the permutations. Hence the compressed inverse squares agree as quadratic forms.

In contrast the placement entirely on the leaves commutes with the state, so the sufficient criterion does hold then. This example refutes an automatic modulus estimate, **not** the proposed equality or the possibility of better choices of filters. See [filter.py](filter.py) for a separate exact matrix calculation.
