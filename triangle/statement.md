# Does the Legendre formula give the full massive scalar triangle in de Sitter for every principal-series mass?

### Field

Theoretical cosmology — inflationary bispectra and quantum field theory in de Sitter space

### Statement

Ahmed and Hasan [1] conjecture an exact formula for the triangle loop of a scalar coupled in pairs to the inflaton. Test their identification on the entire principal series. In Hubble units the internal mass squared is $9/4+\mu^2$, $\mu>0$. Take three positive external magnitudes $k_i$ obeying strict triangle inequalities. In sums below $(i,j,l)$ runs over cyclic permutations of $(1,2,3)$.

**Prove or disprove $C_{\rm ODE}=C_{\rm sp}$ for every such mass and triangle.** The two sides below use the differential equations for the Legendre formula [1] and an independent spectral representation [2]. All positive real bases use real logarithms.

**Spectral side.** For $p_i>0$ put $D_i=k_i^2+(p_j+p_l)^2$, $R=\sqrt{D_1D_2D_3}$ and

$$
w=\frac{(p_1+p_2)(p_2+p_3)(p_3+p_1)+\sum_i p_i k_i^2}{R},
\qquad A=\frac{p_1p_2p_3}{4\pi R}\int_0^\infty\frac{du}{w+\cosh u}.
$$

Use the vertex

$$
L(k;p,q)=\frac{(1+2i\mu)k(pq)^{i\mu}}{\pi}
\int_0^\pi\frac{(\sin\theta)^{2i\mu}\,d\theta}{(k^2+p^2+q^2-2pq\cos\theta)^{3/2+i\mu}} .
$$

Then $C_{\rm sp}=16\pi^2\int_{(0,\infty)^3} A\,\Re\!\left[\prod_{\rm cyc}L(k_i;p_j,p_l)\right]\,d^3p$. The two conjugate terms of [2] have been combined.

**ODE side.** Write $E=\sum k_i$, $h_i=E-2k_i$, $x_i=2k_i/E$ and $y_i=1-x_i$. Set $d=1/2-i\mu$ and $\psi=\Gamma'/\Gamma$,

$$
D=d^2[\psi'(1+d)-\psi'(1-d)],\quad
\alpha=\tfrac{d^3}{2}[\psi''(d)+\psi''(1-d)],\quad
w_0=-\tfrac12[1+(\pi d/\sin\pi d)^4+D^2].
$$

Use column vectors, with $e_i$ the coordinate vectors, and define

$$
S_0=\begin{pmatrix}0&2&0\\0&0&1\\0&0&0\end{pmatrix},
\qquad S_1=\begin{pmatrix}-2&-2&0\\1&0&-1\\0&2&2\end{pmatrix}.
$$

Take the solution analytic at $y=0$ of

$$
U'=d\left(\frac{S_0}{y}+\frac{S_0+S_1}{1-y}\right)U+\frac{d e_3}{1-y},\qquad U(0)=\alpha e_1.
$$

Put $V(x)=U(1-x)+(D,1/2,0)^T$, $H(x)=-\int_0^{1-x}\frac{U_1(y)}{1-y}\,dy$ and $V^i=V(x_i)$.

For each $i$, hold $b=x_l$ fixed and vary $t$ from 0 to $t_i=y_i/(x_jx_l)<1$. Along the path put $J=V((1-b)/(1-bt))$, $K=V^l$, $r=b/(1-bt)$ and $s=r-1/(1-t)$. Take the solution $Q$ analytic at $t=0$:

$$
Q'=d\left(\frac{S_0}{t}-\frac{S_1}{1-t}\right)Q+
2d\begin{pmatrix}
K_1s-Dr\\
(J_1+J_2)r-(K_1+K_2)s\\
-(J_1+2J_2-K_3)r+(K_1+2K_2-J_3)s
\end{pmatrix},
$$

$$
Q(0)=[w_0+2d(H(1-b)+H(b))]e_1 .
$$

Set $g_i=V^j_2+V^l_2-1/2$ and $W^i=Q(t_i)+(0,g_i,-g_i-V^j_3-V^l_3)^T$. Finally put

$$
\begin{aligned}
N_i&=-1/4+(V^j_2+V^j_3+V^l_2+V^l_3+W^i_3)/2,\\
M_{jl}&=-N_i-W^i_1/2-W^i_2,\\
F_i&=-V^i_1-2V^i_2-2V^i_3-\sum_{a\in\{j,l\}}(V^a_3+W^a_2+W^a_3),\\
C_{\rm ODE}&=d^{-2}\sum_{\rm cyc}\left[
\frac{2k_i M_{jl}}{(h_jh_l)^2}-\frac{2k_i N_i}{(E h_i)^2}+\frac{F_i}{E h_jh_l}\right].
\end{aligned}
$$

The target is the full expression in [1, Eq. (10)], including its analytic background. No extrapolation to folded triangles, light masses or massless limits is required.

### Best known result

Ahmed and Hasan [1, 1 December 2026] solve their reconstructed differential system in terms of Legendre functions, check it against loop integrations and reproduce the squeezed signal. They explicitly leave its identification with the complete loop conjectural. Chen, Qin and Yin [2, 14 December 2026] derive a three-dimensional spectral integral from the loop. Their representation supplies the other side of this identity; it does not derive the differential system of [1]. No general proof or counterexample was found in our 16 December 2026 search.

### Why it matters

This would determine whether the full one-loop contribution to the inflationary bispectrum can be recovered from differential equations built from a single massive line [1,2]. The full momentum dependence is needed for bispectrum templates, beyond the leading signal in very unequal configurations [2, §7].

### How an answer can be checked

A proof could derive the same differential system with the specified boundary data from the spectral integral, justifying all differentiations and endpoint terms. This needs expert review. A counterexample may specify rational positive momenta and mass parameter $\mu$ with disjoint rigorous enclosures. The notes give a Taylor remainder bound, spectral tail and box estimates, and a replay program. Its conservative spectral enclosure is inconclusive on the example. A separate floating-point quadrature agrees with the ODE at six test points to within $2.2\times10^{-12}$ absolute; this is not an error guarantee.

### Sources

1. T. Ahmed and S. M. Hasan, [A Legendre Representation of the Massive Cosmological Triangle](https://arxiv.org/pdf/2612.00699v1), 1 December 2026, Eqs. (6)–(10), Conclusions, End Matter C–E and Tables S8, S11. [Source including ancillary evaluator](https://arxiv.org/src/2612.00699v1).
2. Q. Chen, Z. Qin and Y. Yin, [The massive scalar triangle in de Sitter](https://arxiv.org/pdf/2612.21264v1), 14 December 2026, Eqs. (1.1)–(1.2), (4.4)–(4.9), (5.7), (C.3), §7 and footnote 12.
