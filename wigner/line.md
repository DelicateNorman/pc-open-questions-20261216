# Why two or more labels contradict equality

This is the line argument of [2, §6], with the integrability input now coming from [(1) via (3)](trace.md). Use the notation of [profiles.md](profiles.md). All plane integrals here use ordinary Lebesgue measure.

For any probability vector $p$,
$$
 -\sum p_i\ln p_i\ge2\ln 2\,(1-\sum p_i^2).
$$
Indeed for a binary vector with imbalance $x$, the entropy equals $\ln 2-\sum_{k\ge1} x^{2k}/(2k(2k-1))\ge(1-x^2)\ln 2$, as the coefficients sum to $\ln 2$. Merging entries $u,v$ reduces entropy by at least $4uv\ln 2/(u+v)\ge4uv\ln 2$ when $u+v>0$, so induction gives the finite case. Group the tail in one entry and pass to the limit for the countable case.

For $M>0$ apply this to $F_i/F$ wherever $F>0$. Using $\pi F\le M$ gives $G\ge 2(\ln 2) C/M$. Also $C<M^2/2$ since the sum of the component squared integrals is positive. Thus
$$
 G+(M-1)^2-d(M)
 \ge 2(\ln 2)C/M+M(M-1-\ln M)
 \ge [2-2(1+\ln(M/2))/M]C\ge C.
$$
The last step uses $\ln x\le x-1$. If $C>0$ the bound is strict: at the only potential equality $M=2$ the preceding step is strict. At $M=0$ the bound holds with both sides zero. Since $\mathbb E[G-d(M)]\le0$, for almost every $b$,
$$
 \mathbb EC(b)\le\operatorname{Var}M(b)
$$
strictly if the left side is positive. One cannot integrate two potentially divergent quantities and infer a contradiction. We choose a line of finite integral.

For a unit vector $e$, take $e^\perp$ rotated counterclockwise by a right angle and set
$$
 K_{ij}(p)=\int_\mathbb R g_{ij}(qe+pe^\perp)\,dq,\qquad \nu_i=K_{ii}.
$$
The entries exist almost everywhere by the midpoint bound. For each finite submatrix $K$ is positive semidefinite almost everywhere: its Fourier transform with kernel $e^{-isp}$ is $\operatorname{Tr}(A_{ij}D(se))$, so it is the density matrix of spectral measures of the generator of this displacement group. More explicitly, any scalar compression in the label coordinates gives a positive operator and hence a nonnegative spectral measure; uniqueness of Fourier transforms of finite measures identifies its density. Use countably many rational complex vectors and continuity. Thus if $t_k=(t_i+t_j)/2$,
$$
 |K_{ij}|^2\le\min(\nu_i\nu_j,\nu_k^2)\le\nu_k(\nu_i+\nu_j)/2;
$$
an absent midpoint gives zero.

For almost every direction modulo sign the following right hand side is positive and finite:
$$
 \int_{\mathbb R}\mathbb E C(se)\,ds
 =2\pi\sum_{i<j}\frac{\int\nu_i\nu_j\,dp}{\Delta_{ij}}.
$$
Indeed the equality is a change of variables in the translated overlap. Integrating $\int\nu_i\nu_j$ over a half-circle with angle measure gives $\iint f_i(x)f_j(y)/|x-y|\,d^2x\,d^2y$ by polar coordinates on the difference. This is positive and at most $3w_i w_j$: use $f_j\le w_j/\pi$ inside distance one and the total mass outside. Now apply (3), Tonelli and polar coordinates also to avoid any exceptional planar null sets.

On such a line the phase variance and one-dimensional Plancherel give
$$
 \int_\mathbb R\operatorname{Var} M(se)\,ds
 =4\pi\sum_{i<j}\frac{\int |K_{ij}|^2\,dp}{\Delta_{ij}}
 \le 2\pi\sum_{i<j}\frac{\int\nu_i\nu_j\,dp}{\Delta_{ij}} .
$$
There are two ordered pairs for each unordered pair in the variance. Each parent $(i,j)$ contributes at most half of each corresponding term for $(i,k)$ and $(k,j)$ on the right, since the lengths halve. Each half pair has at most two parents, one extending in either direction. This estimate also gives the needed square integrability before applying Plancherel. It contradicts the strict inequality on a set of positive line measure. With a single label the only profile is the nonnegative Wigner function of a trace-one positive operator and its entropy is $c_*$.
