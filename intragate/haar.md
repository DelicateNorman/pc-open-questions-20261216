# The exact two-copy model for projected Haar gates

Use an even number $L\ge2$ of $D$-level sites, open ends, all inputs zero, $T=2L$ layers. A layer $t$ applies independent $V P U$ gates on bonds $(i,i+1)$ with $1\le i<L$, $i\equiv t\bmod 2$. Here $P=I_D\otimes|0\rangle\langle0|$ and $U,V$ are independent Haar unitaries of size $n=D^2$. Gate choices are not reweighted. This fixes a schedule for the conjecture of [Matsuo and Ohzeki (MO), §§II, VI](https://arxiv.org/pdf/2612.12874v1). Let $\Psi$ be the unnormalized output and define
$$
N=\|\Psi\|^2,\quad A=\{1,\ldots,L/2\},\quad
R=\operatorname{Tr}\left[(\operatorname{Tr}_{A^c}|\Psi\rangle\langle\Psi|)^2\right],
\quad P_A=R/N^2 .
$$
$N>0$ almost surely: the squared norm is real analytic on the connected product of unitary groups and equals one at the identity choices. Normalizing after each projection gives the same final ray.

The question concerns $S_D(L)=\mathbb E[-\log P_A]$. We prove a comparison theorem for
$$
Q_D(L)=\frac{\mathbb E R}{\mathbb E N^2},\qquad F_D(L)=-\log Q_D(L).
$$
**Theorem.** $F_2(L)$ is bounded independently of $L$, whereas $F_3(L)=\Theta(L)$. This is for the actual Haar gates, without making the Gaussian substitution. The difference is in the observable: $Q_D$ is the mean purity under sampling tilted by $N^2$, and the log is taken **after** the average. See [the qubit bound](paths.md), [the qutrit bound](dual.md) and [the ordinary-average results](ordinary.md).

## Local integration

On two copies write $\Pi_0=I,\Pi_1=\mathrm{Swap}$. The Gram matrix on a space of dimension $k$ is
$$
G_k=\begin{pmatrix}k^2&k\\ k&k^2\end{pmatrix}.
$$
The Haar conjugation twirl is the Hilbert–Schmidt projection on their span, by the symmetric and antisymmetric decomposition. Explicitly an operator $X$ is sent to $\sum_{i,j}\Pi_i(G_n^{-1})_{ij}\operatorname{Tr}(\Pi_j X)$. This is the two-copy case of the Haar permutation rule in [Jian et al., (10)–(11)](https://arxiv.org/pdf/1908.08051).

Twirl first on one side of the gate, insert $P^{\otimes2}$ on ket and bra, then twirl on the other side. Since $P$ is a rank-$D$ projector, the intervening traces are
$\operatorname{Tr}(\Pi_i P^{\otimes2}\Pi_j P^{\otimes2})=(G_D)_{ij}$. Thus a gate has one input spin and one output spin with internal edge matrix
$$
C=G_n^{-1}G_DG_n^{-1}.
$$
In the two eigendirections $(1,\pm1)$ this matrix has eigenvalues $\lambda_\pm=D(D\pm1)/[n(n\pm1)]^2$. In particular
$$
y=\frac{C_{00}-C_{01}}{C_{00}+C_{01}}=\frac{\lambda_-}{\lambda_+}
=\frac{D-1}{D+1}\left(\frac{D^2+1}{D^2-1}\right)^2,\qquad
H=\frac{C_{00}}{C_{01}}=\frac{1+y}{1-y}.
$$
All the entries are positive for $D=2,3$. A wire connecting different gates has weight $G_D$, since $\Pi_i$ on a pair factors into the same permutation on each site. An idle site continues the same wire up to its next gate or the final boundary. At an original product input either permutation has expectation one. At the top a trace or a swap creates a fixed spin 0 or 1, connected by a single $G_D$ edge. This uses the swap identity for $R$, with identity on all sites for $N^2$.

Discarding constants **common to both expectations**, use spins $\pm1$ with identity $+1$ and swap $-1$. An edge with equal-to-unequal weight ratio $h$ has coupling $J=\frac12\log h$ and weight proportional to $\exp(J\sigma_i\sigma_j)$. Thus
$$
Q_D=\frac{Z_{-+}}{Z_{++}},\qquad
x=\tanh J_{\rm wire}=\frac{D-1}{D+1},
$$
where the numerator has minus pins on the left half, plus on the right, and the denominator has all plus pins. Internal edges have $\tanh J_{\rm bridge}=y$.

| $D$ | $x$ | $y$ | $H$ |
|---|---|---|---|
| 2 | $1/3$ | $25/27$ | $26$ |
| 3 | $1/2$ | $25/32$ | $57/7$ |

The two inverse Gram matrices are essential. Replacing the split gate by two independent Gaussian tensors as in MO instead gives internal ratio $D$. In particular the ordinary isotropic honeycomb Ising critical point alone does not answer even this two-copy Haar question.
