# Real determinant criterion for the third replica

This is a reduction of [the question](statement.md), not a proof of its universal assertion. First consider a real positive definite matrix $W$ grouped into three parties. Use the following notation:

* $D$ is its block diagonal, $X=D^{-1/2} W D^{-1/2}$ and $Y=X-I$.
* $C_i(W)$ is $2W$ with the off-diagonal blocks incident on party $i$ halved. Thus the blocks joining the other two parties are still doubled.
* For total size $m$ put
$$
 Q(W)=\frac{2^m\det(3D-W)^2\det W}{\prod_{i=1}^3\det C_i(W)} .
$$
This ratio is unchanged by invertible blockwise congruence. In particular $Q(W)=Q(X)$. The test that $Y^2$ is block diagonal is invariant too: it tests that $(W-D)D^{-1}(W-D)$ is block diagonal.

## Real position wavefunctions

Take the normalized wavefunction proportional to $\exp(-q^T W q/2)$. The Fourier-sector determinant formula in Camargo–Iizuka–Nishida [2, (16)–(19)] can also be obtained by diagonalizing the two replica translations in the Gaussian integral: a character assigns phases to the three parties, and contributes $f^{-1/2}$ to the replicated overlap, where
$$
 f=\det\left((W+U^\dagger W U)/2\right)/\det W
$$
for the diagonal phase operator $U$. Both matrices averaged here are positive definite.

For the nine pairs of cubic roots on A and B with C fixed to one, the trivial sector has $f=1$. Six two-phase sectors give two copies each of
$$
 f_i=\frac{\det C_i(W)}{2^m \det W}.
$$
Indeed all incident blocks are multiplied by a complex number of modulus $1/2$ or its conjugate; a partywise phase change removes its argument. The two remaining sectors have all distinct phases and give
$$
 F=\frac{\det(3D-W)}{2^m\det W}.
$$
For these phases the product of the three cyclic multipliers is $-1/8$, so a diagonal unitary changes them all to $-1/2$. Equivalently, $3D-W$ is the sum of the two nontrivial phase conjugates of $W$ for $U=\mathrm{diag}(1,\omega,\omega^2)$ with partywise identity factors and $\omega=e^{2\pi i/3}$.

Thus $Z=(F\prod f_i)^{-1}$ while $p_i=1/f_i$ from the ordinary three-copy calculation. In the notation of the question,
$$
 e^{12G}=(p_Ap_Bp_C)^3/Z^2=F^2/\prod_i f_i=Q(W).
$$
In particular this verifies the normalization in [verify.py](verify.py).

## General position-momentum correlations

Ignore displacements by local translations. Set $\hbar=1$ and let $V$ be twice the symmetrized covariance, so the vacuum has $V=I$. For a pure state $V J V=J$ where $J$ is the standard symplectic form on paired coordinates. With the full positions followed by full momenta, for a wavefunction with precision $R+iL$, $R>0$ and $L=L^T$ real, one has
$$
 V=\begin{pmatrix}
 R^{-1}&-R^{-1}L\\
 -LR^{-1}&R+LR^{-1}L
 \end{pmatrix}.
$$
This follows by applying $-i\partial_q$ and taking real covariances. Group both coordinates of each mode with its party.

For two centered pure Gaussian states on $M$ modes with these covariance conventions, the squared overlap is $\det((V_1+V_2)/2)^{-1/2}$. Indeed their Wigner densities are $\pi^{-M}(\det V_j)^{-1/2}\exp(-x^T V_j^{-1}x)$; integrate their product with factor $(2\pi)^M$ (the trace identity by Fourier inversion). Apply this with one replicated state permuted. The replica permutation acts on both quadratures by the same real permutation. Since $\det V=1$, this squared overlap equals the real-wavefunction replica overlap with precision $V$ (twice as many position variables). The original overlaps are positive: for instance [2, (19)] proves this for arbitrary complex kernels. Hence
$$
 e^{24G}=Q(V).
$$
Every real positive definite matrix is already allowed as a position precision, with no uncertainty test required. Consequently the sign problem needs just real positive definite matrices. To also transfer the equality criterion see [the splitting lemma](split.md).
