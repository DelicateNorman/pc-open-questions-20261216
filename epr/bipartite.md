# Bipartite graphs: absolute accuracy from six-vertex counting

References are in the [statement](statement.md). This is an application of Chen and Liu [3, C.6–C.7], conditional only on using their published preprint theorems as stated. We give the reduction for the augmented interaction, including its additive constant. It even permits edge-dependent rational $b_e\in[-1,1]$ on bipartite graphs. The open problem concerns a common fixed parameter on unrestricted graphs.

## Rotations

Use the exact projector normalization of Eq. (2) in [1]. In particular
$$
2K_b=bI+XX+bYY-ZZ
$$
where $XX=X\otimes X$, etc. Conjugating both sites by $R=(I-iX-iY-iZ)/2$ cycles $X\to Y\to Z\to X$. Now conjugate by $X$ on one color class of a bipartite graph. Every interaction becomes
$$
D_b=(bI-XX-YY-bZZ)/2 .
$$
For $0<t\le1/4$, the computational basis matrix of a linear step is
$$
I-tD_b=\begin{pmatrix}
1&0&0&0\\
0&1-tb&t&0\\
0&t&1-tb&0\\
0&0&0&1
\end{pmatrix}.
$$
The three weights $1,1-tb,t$ satisfy all triangle inequalities: $|tb|\le t$ and $t\le2-tb$. Equality is allowed in [3, C.16]. The stronger squared triangle inequalities are not assumed.

## Trace reduction

If $W=\sum_e w_e=0$, the energy is zero. Otherwise set $\Delta=U-L>0$, choose inverse temperature $\tau=8(n+1)/\Delta$, and set
$$
s=2\tau W,\qquad m=\lceil\max(1,4s,20s^2)\rceil,\qquad t_e=\tau w_e/(2m).
$$
One sweep has a gate $I-t_eD_{b_e}$ on each edge in some order. Let $F$ be the product in that order, $B=FF^\dagger$, and use $m$ repetitions of this symmetric double sweep. All gates are positive definite since $\|D_b\|\le2$ and $t_e\le1/4$. The trace is independent of the basis when rotations are applied consistently.

For completeness, adapt [3, Eq. (32)] to terms of both signs. With $H'$ the rotated Hamiltonian, put $\delta=s/m\le1/4$. In $B$ the sum of the norms of deviations of individual gates from identity is at most $\delta$. Expanding in the given order yields
$$
\|B-I+\tau H'/m\|\le e^\delta-1-\delta\le\delta^2,\qquad
\|B-I\|\le e^\delta-1\le2\delta.
$$
The tail after first order in the logarithm has norm at most $4\delta^2$ by the convergent series. Hence $\|m\log B+\tau H'\|\le5s^2/m\le1/4$. The ordered eigenvalues of these Hermitian matrices differ by at most $1/4$ when comparing $m\log B$ with $-\tau H'$. Exponentiating **eigenvalues** and summing bounds $|\log\operatorname{Tr} B^m-\log\operatorname{Tr}e^{-\tau H_b}|$ by $1/4$.

Make one four-valent node for each gate occurrence. Connect consecutive occurrences along every qubit cyclically through the trace. Every active qubit occurs at least twice; no self-loops are needed, and parallel edges are allowed. Isolated qubits multiply the trace by two apiece. Direct a wire along time for bit 1, against time for bit 0. The incoming indicators at a node are
$$
(i,j,1-k,1-l)
$$
for column bits $i,j$ and row bits $k,l$. Number conservation is the two-in rule. Incoming pairs $12,34$ have weight 1; $13,24$ have weight $t_e$; $14,23$ have weight $1-t_e b_e$. Thus the full partition function including isolated factors is precisely the trace of the product, without signs or unknown normalization.

Apply [3, Corollary C.16] to relative error $1/4$. The network size $2m|E|$ is polynomial under the promises. All local weights are strictly positive rationals of polynomial bit length; a supported local pair is immediate and products have polynomial bit length and logarithmic range. The partition matroid oracle in [3, C.6] only checks incidence counts. Thus [3, Remark A.4] applies as for their EPR reduction, with polynomial worst-case bit complexity and success probability at least $3/4$.

For trace estimate $T$ including isolated factors, on success the log error against the true Gibbs trace is at most $1/4+\log(4/3)<1$. Also, writing $E_0=\lambda_{\min}(H_b)$,
$$
-\tau E_0\le \log\operatorname{Tr} e^{-\tau H_b}\le -\tau E_0+n\log2.
$$
Consequently $-\log T/\tau$ has absolute error below $\Delta/8$. A further $\Delta/8$ for numerical evaluation still allows classification by the midpoint. For a nonpositive estimate return an arbitrary answer. For positive rational $T$, binary range reduction to $[1,2]$ and the series for $2\operatorname{arctanh}((x-1)/(x+1))$ there suffice to compute the logarithm to the needed precision in polynomial time.

## Unrestricted graphs: known comparisons

* At $b=1$, all zeros annihilate each positive term. At $b=0$, the first rotation alone gives $(-XX+YY)/2$, satisfying [2, Eqs. (1)–(2)] even at equality. Rescale weights globally as needed. At $b=-1$, $K_b=-2|\phi^-\rangle\langle\phi^-|$, converted to the negative ordinary EPR projector times two by applying $\operatorname{diag}(1,i)$ at every site. Use [3, C.7].
* For quantum computation, omit the known scalar $bI/2$ per unit weight. The original $-ZZ$ term is ferromagnetic and dominant because the transverse block has norm $\max(1,|b|)=1$ before the common factor. Use [4, Definition 1 and Corollary 1], including at zero fields, then restore the scalar. Polynomial-time quantum computation is not the requested classical guarantee.
