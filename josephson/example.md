# A finite-temperature lower bound

Use the chiral rank-one family of [2, src/rmt_nlin/rank_one_counterexample.py](statement.md) with a different size and new parameters. All couplings and weights below are integers divided by 100. Set $\beta=\pi$ and take the real spin-singlet convention of the question. Use signed diagonal $E=\operatorname{diag}(e_j)$ and $v_j=\sqrt{w_j}$, with

~~~text
100 e_j: 1100 -4363 10619 -21886 40902 -71337 117805 -183667 277282 -385888 481043 -623102
100 w_j: 1514  2842  5331   9296 15268  23793  35268   47056  58382   63097  37922    7045
~~~

Take
$$
h=\begin{pmatrix}0&E\\E&0\end{pmatrix},
\qquad L=\begin{pmatrix}v&0\\0&v\end{pmatrix}.
$$
There are 24 normal orbitals, one contact per terminal. The contacts have disjoint supports and equal pairing strength.

At odd positive frequency $r$, direct inversion gives
$$
K=L^\dagger(rI+i h)^{-1}L
=\begin{pmatrix}a&-ic\\-ic&a\end{pmatrix},
\quad a=\sum_j\frac{r w_j}{r^2+e_j^2},
\quad c=\sum_j\frac{e_j w_j}{r^2+e_j^2}.
$$
The resolvent identity gives $S=(I-K)(I+K)^{-1}$. In the even and odd contact basis its eigenvalues are $s=(1-a+ic)/(1+a-ic)$ and its conjugate, while $J$ exchanges the two basis vectors. Thus the pencil gives
$$
T=1-\frac{|1+s^2|^2}{(1+|s|^2)^2}
=\frac{4c^2}{(1+a^2+c^2)^2}.
$$

[example.py](example.py) evaluates the first 65,536 terms of each moment exactly before rounding each down in units of $10^{-23}$. The full rounding allowance is added to each upper endpoint. For $R$ the first omitted odd integer, put
$$
B=\left|\sum w_j e_j\right|+R^{-2}\left|\sum w_j e_j^3\right|
 +R^{-4}\sum w_j|e_j|^5.
$$
Expanding $1/(1+x)=1-x+x^2/(1+x)$ yields $|c|\le B/r^2$ for $r\ge R$. Since $0\le T^2\le T\le4c^2$, the remainder of either moment is bounded by $4B^2(R^{-4}+R^{-3}/6)$ by integral comparison with step two. The resulting exact interval implies
$$
0.02063885<\alpha_r(\pi)<0.02063886 .
$$

An independent diagnostic, [spectrum.py](spectrum.py), uses the **original** free energy. Reorder the BdG basis into (electron first sublattice, hole second) versus (electron second, hole first). The matrix is off diagonal with block
$$
B(\phi)=\begin{pmatrix}E&vv^T\\ \exp(-i\phi)vv^T&-E\end{pmatrix}.
$$
Its positive energies are the singular values of this block. At 65 decimal digits, using $[F(h)-F(0)]/h^2$ at $h=10^{-8}$ and twice that step to extract the coefficients gives $0.02063885283581878$. This check is not used in the enclosure. The search used numerical optimization and rounding; no optimality is assumed.
