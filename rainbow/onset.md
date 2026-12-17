# Small-time normalization check

In the setting of [bounds.md](bounds.md), with natural logarithms and $t\to0$,
$$
 S(t)=\frac{11}{8}t^2\log(1/|t|)
 +\frac{11(1+\log16)-9\log9}{16}t^2
 +O(|t|^3\log(1/|t|)).
$$
Indeed the shell estimate with $L=2$ is $O(|t|^3\log(1/|t|))$, so it suffices to work on two physical sites on each side and two auxiliary sites. In the interaction picture the first derivative of the pure state is $-iV$ applied to the initial state; discard the scalar phase. The boundary spin on each side is maximally mixed in its local pure state including its partner. Thus the vectors obtained by acting with $I,X,Y,Z$ on it are orthonormal on each side, since their Gram entries are $\operatorname{tr}(P^\dagger Q)/2$. The state coefficient matrix in those bases is rectangular diagonal to first order, with entries
$$
 1,\quad -it/4,\quad -it/4,\quad -3it/4
$$
and zeros elsewhere. The remaining matrix has norm $O(t^2)$ in this fixed dimension. By singular value perturbation the three small nonzero first-order singular values, squared, are $p_i=c_i t^2+O(|t|^3)$ with $c_i=1/16,1/16,9/16$. No other branches are needed since the left dimension is four. The largest probability is $1-\sum p_i$. Expanding the four entropy terms gives the formula.

Consequently $S(t)/t\to0$ from the right. This checks the exchange-coupling normalization; the leading coefficient is insensitive to the Bell sign since it only needs maximally mixed boundary spins in a product across the cut. It supplies no late-time lower bound.
