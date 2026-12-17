# From one elastic field to two scalar tests

Conventions for all the proofs in this folder. Translate and rotate so the simple stress direction is $e=e_3$, $S=aI+d e e^T$, $d\ne0$. Put
$$
 \beta=(\lambda+\mu)/(\lambda+2\mu),\qquad
 t=\frac{a\mu}{(\lambda+\mu)d}.
$$
Physical positivity implies $0<\beta<1$. Let $\chi$ be the inclusion indicator. Use the **positive** Newton potential $N=(-\Delta)^{-1}\chi$ and define $P$ by multiplier $\xi_3^2/|\xi|^4$ on $\chi$. Both are convolutions with even, locally integrable kernels of degree $-1$; for $P$ use $\partial_{33}(|x|/(8\pi))$. Their gradients are continuous by local integrability of derivatives and continuity of translations in local $L^1$; their Hessians are in $L^2$ by Plancherel.

Under the Fourier convention $\partial_j\mapsto i\xi_j$, the equilibrium system gives
$$
 \widehat u=-\frac{i}{\mu|\xi|^2}
 (I-\beta\,\xi\xi^T/|\xi|^2) S\xi\,\widehat\chi ,
 \qquad \mu u=\beta d\nabla W-d e\,\partial_3N,\quad W=P-tN .
$$
Indeed the longitudinal inverse stiffness is $1/(\lambda+2\mu)$ and the transverse one $1/\mu$. This is the finite-energy decaying solution; the positive symbol gives uniqueness in the homogeneous energy space. Compare Yuan–Huang–Wang (1)–(7), with the opposite sign convention for their Newton potential.

Uniform symmetric gradient gives affine displacement on the connected open inclusion: $\partial_{ij}u_k=\partial_i\varepsilon_{jk}+\partial_j\varepsilon_{ik}-\partial_k\varepsilon_{ij}$. The skew derivatives of the last formula for $u$ thus give constant $\partial_{13}N,\partial_{23}N$. Its divergence, using $\Delta P=\partial_{33}N$ and $\Delta N=-1$ inside, gives
$$
 \mu\operatorname{div}u=d[(\beta-1)\partial_{33}N+\beta t].
$$
Consequently the exact, equivalent interior tests are

* $\nabla\partial_3 N$ is constant;
* $D^2W$ is constant.

In particular $W$ is a single quadratic polynomial (degree at most two) there. Conversely these two tests imply affine displacement by the same formula. No convexity, boundary regularity beyond the problem assumptions, second loading or invertibility of $S$ was used. Every entry tested is a fixed linear combination of displacement gradient entries and the indicator, by the same identities globally with $1$ replaced by $\chi$.
