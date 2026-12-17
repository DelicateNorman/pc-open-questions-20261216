# Why the question assumes positive definite tensors

The [question](statement.md) only concerns positive definite matrices. This boundary check explains one subtlety in extending it to semidefinite inputs. It adapts the Jordan block of Huang and Vontobel, Remark 10, adding a smaller scalar sector.

Take a triangle with three symbols on each edge. Each vertex matrix on its two incident legs is **diagonal** in the product basis. The diagonal entries are specified by a table indexed by the two symbols. Use two identity **tables** (equality constraints) and one table
$$
 T=\begin{pmatrix}2&1&0\\0&2&0\\0&0&1\end{pmatrix}.
$$
The vertex matrices are PSD but singular. This is a classical nonnegative contraction; the base value is $\operatorname{Tr}T=5$. At any fixed point the outputs are diagonal, so the two cyclic directions require nonnegative eigenvectors of $T$ and $T^{\mathsf T}$, respectively. The only possibilities up to scaling are the first and third coordinate vectors on one side, the second and third on the other. With the strictly positive **edge normalization** condition in [1, Definitions 8 and 18], the only pair with nonzero overlaps uses the third coordinate on both sides. It has Bethe value one. The other pairs have nonzero update normalizers but zero edge overlaps, so the ratio in (7) of [1] is not defined there.

The product of the three independent matching permutations, with inverses as necessary, is uniform. A cycle of length $j$ in this permutation contributes $\operatorname{Tr}T^j=2\cdot2^j+1$. Consequently the average over $n$-covers is the coefficient of $z^n$ in
$$
 \exp\left(\sum_{j\ge1}(2\cdot 2^j+1)z^j/j\right)
 =\frac{1}{(1-2z)^2(1-z)} .
$$
Indeed a cycle census $(m_j)$ has probability $\prod_j 1/(j^{m_j}m_j!)$ for $\sum_j j m_j=n$. The coefficient $\sum_{j=0}^n(j+1)2^j$ has $n$th root tending to two.

Thus if the maximum is taken over fixed points **at which the ratio is defined**, it is positive and attained, but the proposed equality fails on this singular example. If instead all fixed points are required to have defined ratios, this example lies outside that convention. We need not settle this interpretation for the positive definite question. Filling all zero entries in the three tables by a small positive number restores strict positivity: the transfer product is then entrywise positive, so Perron–Frobenius gives a unique pair of positive eigenrays, and [the upper and lower sandwich](upper.md) gives the equality. The original pair in the scalar sector cannot be assumed to continue as a positive fixed point.

[1] Y. Huang and P. O. Vontobel, [arXiv:2506.16250v3](https://arxiv.org/pdf/2506.16250v3), Assumptions 13, 21; Definitions 8, 15, 18; Remark 10 and Conjecture 28.
