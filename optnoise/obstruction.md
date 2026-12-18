# Equal response need not imply close entropies

Take the same matchings and put swaps everywhere except on the crossing gate in the second layer of each period. On period $j$ take that gate to be
$$
 \begin{pmatrix}\cos\theta_j&i\sin\theta_j\\i\sin\theta_j&\cos\theta_j\end{pmatrix}.
$$
The two inputs to it are fresh: in successive periods they come from sites $-(2j-1)$ and $2j$ when the cut is between 0 and 1. The two outputs propagate outwards by one site per subsequent layer. This follows immediately by following the alternating swaps, with no end reached by any relevant path. Thus the squared singular values of $B$ are $x_j=\sin^2(2\theta_j)$ plus zeros. Transposing the symmetric gate rather than adjointing it is essential.

Choose any even $m\le d$. Use $m$ values $x_j=1/2$ versus $m/2$ values $x_j=1$, the rest zero in both cases. Both have $T=m/2$, but the first entropy exceeds the second by
$$
 \frac m4\log\frac{(1+a/2)^2}{1+a}.
$$
One can take $m$ asymptotic to $2\sqrt{2d/\pi}$, so even at the typical response scale the discrepancy can have order $\sqrt d$. This rules out a deterministic uniform $O(1)$ approximation by a function of $T$ and $d$ alone. These are particular circuits in the support; the example supplies **no** lower bound on the probability of this discrepancy in Haar circuits.
