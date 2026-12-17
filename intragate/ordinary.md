# What can be said without tilting the circuit law?

Use [the setup](haar.md), $m=L/2$, $b_L=\lfloor L/4\rfloor+1$. The following statements are for **equal weighting** of independently sampled circuits.

1. The half-chain Schmidt rank is $D^{b_L}$ almost surely. Thus the Hartley entropy grows linearly at **both** dimensions.
2. For every even $L\ge2$ and $D=2,3$,
$$
\frac{1-2D/(D^2+1)}{[D(D+1)]^2}
\le S_D(L)\le b_L\log D .
$$
For $4\mid L$ or $L=2$ the lower bound can be replaced by $-\log[2D/(D^2+1)]$.

These do not settle a bounded second Rényi mean at $D=2$ or a linear one at $D=3$.

## Rank

A gate splits into two three-leg tensors linked by a $D$-dimensional bond, by retaining the $D$ allowed rows of $U$ and columns of $V$. The tensor graph is the primal graph in [dual.md](dual.md), where the minimum unit edge cut is $b_L$. Each crossed leg has dimension $D$, so matrix rank across the banks is at most $D^{b_L}$ by summing over cut indices.

For attainability by unrestricted tensors we use the routing argument of [Cui et al., Theorem 3.8](https://arxiv.org/pdf/1508.04644v3). Take $b_L$ edge-disjoint paths by the integral max-flow min-cut theorem, joining leaves in opposite banks. One can glue each bank for the flow calculation and take simple paths between the two glued vertices. Route the index unchanged along each path and fix every unused edge to basis index zero. This makes the output a product of $b_L$ unnormalized maximally entangled pairs and fixed unused legs. The corresponding minor of size $D^{b_L}$ is nonzero. The path tensors are allowed to connect two incoming legs or two outgoing legs. They are **not** claimed to be unitary gates.

That minor is a holomorphic polynomial in independent full matrix entries of all the gate factors. It is not identically zero: arbitrary retained rows and columns can be filled in arbitrary complex matrices, with initial contracted legs fixed to zero. The unitaries are Zariski dense here: in each factor take a real basis of skew-Hermitian matrices, which is a complex basis of all complex matrices. Compose with the exponential in these coordinates. Vanishing on unitaries would imply vanishing for real coordinates, then for complex coordinates by the one-variable identity theorem successively, hence on an open neighborhood of identity matrices. This would make the polynomial zero. On the connected product of unitary groups its squared modulus is therefore nontrivial real analytic and its zero set has Haar measure zero. Normalization does not change rank. The entropy upper bound follows by Cauchy–Schwarz on the Schmidt probabilities.

## Entanglement left by the last crossing

Consider the final gate crossing the cut (on bond $m$), in layer $T$ if $m$ is even and $T-1$ otherwise. Delay its independent output Haar unitary $V$ until all subsequent operations disjoint from its two sites have been applied, also moving disjoint gates within layers as needed. If $m$ is odd and $L>2$, save the two final same-bank gates that touch these two sites until after $V$. If $L=2$ the final even layer is empty. This reordering is on the unnormalized ket. Normalize just before $V$; this is legitimate almost surely by the same analyticity argument. The resulting pure input is independent of $V$ and any saved gates.

On the two crossing sites the Haar average of the one-site swap is
$$
\frac{D}{D^2+1}(I+\mathrm{Swap}_{\rm pair}),
$$
by projecting onto the span of identity and the pair swap (both traces against the one-site swap are $D^3$). Taking the swap on the rest of the left bank as well, the average purity just after $V$ is $D/(D^2+1)$ times the sum of the purities of the left bank excluding its crossing site and of the left bank enlarged by the right crossing site. Each is at most one. With no saved gates this gives the claimed logarithmic bound by Jensen.

With saved gates write $v$ for the normalized vector after $V$ and $v'$ for the unnormalized vector after the saved gates. Let $W$ be the swap on the whole left bank between two copies. Then
$$
\|v'\|^4(1-P_A(v'))=\langle(v')^{\otimes2}, (I-W)(v')^{\otimes2}\rangle ,
$$
where $P_A$ means purity **after** normalization. Each saved gate acts within a bank, hence in two copies commutes with $W$. Its output unitary drops out. Its effect on the right is insertion of $(U^\dagger P U)^{\otimes2}$, which averages to an operator with eigenvalues $D(D\pm1)/[n(n\pm1)]$ on the symmetric and antisymmetric subspaces, $n=D^2$. The smaller is $1/[D(D+1)]$. Both insertions commute with the positive operator $I-W$ and are independent. Since $\|v'\|\le1$,
$$
\mathbb E_{\rm saved}[1-P_A(v')]\ge [D(D+1)]^{-2}(1-P_A(v)).
$$
Average over $V$ and use $-\log x\ge1-x$. This yields the uniform constant. No assumption that a particular postselected local operation increases entanglement was used.

## A two-qubit distinction

At $L=2$ the final normalized vector is Haar on $\mathbb C^{D^2}$ independently of $N$, by the final $V$. Thus $Q_D(2)=2D/(D^2+1)$ by the same swap computation. For $D=2$ the first row of the Haar vector reshaped as a two-by-two matrix has squared length $s$ of density $6s(1-s)$ (normalize four independent complex Gaussians). The two row directions are independent uniform unit vectors independent of $s$, so their squared overlap $u$ is uniform on $[0,1]$. Hence the squared length $x^2$ of the Bloch vector of the first qubit is $1-4s(1-s)(1-u)$ by taking the determinant. Given $s$, its square is uniform on $[(1-2s)^2,1]$. Mixing gives density $3x^2$ for $x\in[0,1]$. The purity is $(1+x^2)/2$, so integration by parts gives
$$
S_2(2)=2\int_0^1\frac{x^4}{1+x^2}dx=\pi/2-4/3
>\log(5/4)=F_2(2).
$$
Independence of the norm by itself does not commute logarithm with averaging. This finite discrepancy cannot decide the large-size scaling.
