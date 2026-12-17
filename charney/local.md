# An eight-column local test from temperature alone

This is a different partial result. It does not assume that all isotherms are regular, that the temperature distribution is stationary, or that the velocity is small. We ask only for a nonzero determinant at **one** regular space-time point. It is a sufficient condition. We have no argument that all nonstationary complete trajectories pass this test.

Use the equations, orientation and notation of [transport.md](transport.md). Work in a small space-time flow box with $g=\nabla S\ne0$, where $S=z-\theta/\gamma$ denotes a local lift. Write $D_b=b\cdot\nabla$, $b=Jg$, $H=\Delta S$, $A=|g|^2$.

## Constructing the observable matrix

Choose any local divergence-free $v$ with $v\cdot g=\kappa H-S_t=:q$. This involves only observed data: set $v=J\nabla\phi$ with $D_b\phi=-q$, prescribing zero values on a transverse section. Integrating along $b$ gives a smooth solution, depending smoothly on time. No velocity measurement on the section is required. The unknown correction to $v$ in a true solution must be $F(S,t)b$, locally, by tangency and divergence. This is the isotherm ambiguity familiar from passive scalar velocimetry; compare [Sharma et al.](https://arxiv.org/pdf/1904.04919v2).

Put $Y=D_bv$ and $B=D_b b$. Use these eight spatial functions, in order:
$$
\begin{aligned}
c_1&=A,\qquad c_2=H,\qquad c_3=-\nu A^2,\\
c_4&=(\kappa-2\nu)AH-2\nu g\cdot\nabla A,\\
c_5&=(\kappa-\nu)(H^2+2g\cdot\nabla H)-\nu\Delta A+2b\cdot Y,\\
c_6&=(\kappa-\nu)\Delta H+2\operatorname{curl}Y,\\
c_7&=b\cdot B=\tfrac12 D_b A,\qquad
c_8=\operatorname{curl}B=D_b H .
\end{aligned}
$$
Let $W$ have rows $(D_b^j c_i)_{i=1}^8$ for $j=0,\ldots,7$. Nonvanishing of $\det W$ is the test. It is unchanged by $v\mapsto v+G(S,t)b$: only $c_5,c_6$ change, by $2G c_7$ and $2G' c_7+2G c_8$ respectively, with factors constant along $b$.

## Derivation and reconstruction

Let $\mathcal R(v)=\operatorname{curl}(v_t+D_v v-\nu\Delta v+\mu v-\beta\theta e_z)$. For an actual solution $u=v+F b$, write $h=F_t+\mu F$ with $F_t$ at fixed level label. Since $(\partial_t+D_v)S=\kappa H$, incompressibility gives
$$
(\partial_t+D_v)(F b)=F_t b+\kappa J\nabla(FH)+F D_b v .
$$
Moreover $D_{F b}(F b)=F^2 B$ and $\Delta(F b)=J\nabla(F'A+FH)$. Thus
$$
-\mathcal R(v)=\mathcal R(u)-\mathcal R(v)
=\operatorname{curl}\big(h b+2F Y+F^2 B\big)
+\kappa\Delta(FH)-\nu\Delta(F'A+FH).
$$
Expanding by the product rule gives the dot product of $(c_1,\ldots,c_8)$ with
$$
(h',h,F''',F'',F',F,(F^2)',F^2).
$$
Every component of this last vector is constant along the contour at fixed time. Apply $D_b^j$ to both sides. If $W$ is invertible, solve with right side $(-D_b^j\mathcal R(v))_{j=0}^7$; in particular component six determines $F$. The determinant stays nonzero on a neighborhood, giving the velocity there. Equivalently evaluate at eight locations on a single local contour if the resulting value matrix is invertible, and use nearby sections for nearby labels. The derivative test is stronger than needed. Checking $W$ uses $S,S_t$; forming the reconstruction right side can also use $S_{tt}$. This argument concerns exact data, not a stable algorithm for noisy observations.

For full temperature histories shared by complete solutions, apply the [analyticity and backward uniqueness argument](propagation.md) to conclude equality everywhere in space and time. Only one nonsingular point on the shared history is needed.

## Nontriviality of the test

Here are polynomial witnesses, using local coordinates at the origin:
$$
S_1=z+xz+x^2+z^3+x^2z,\qquad S_2=x+z+2x^2z+2z^2,\qquad
\Phi=xz^2+x^2z+z^4 .
$$
Take the actual initial velocity $\lambda J\nabla\Phi$ and $S_t=\kappa H-u\cdot g$. We may evaluate $W$ using $v=u$ at this time, by the invariance proved above. The determinant is at most quadratic in $\lambda$. For each $S_j$ let $D_j,E_j$ be determinants with the same row differentiations and columns
$$
A,\ H,\ A^2,\ X,\ b\cdot Y_0,\ \operatorname{curl}Y_0,\ D_b A,\ D_b H ,
\qquad Y_0=D_b(J\nabla\Phi),
$$
taking $X=AH$ and $X=g\cdot\nabla A$ respectively. The quadratic coefficient is
$$
-2\nu\big((\kappa-2\nu)D_j-2\nu E_j\big).
$$
By exact polynomial operations ([curve.py](curve.py), [controls.py](controls.py)),
$$
D_1 E_2-D_2 E_1=109490048230081123649468730968177363908558848000000 .
$$
In particular for **every** $\nu,\kappa>0$ at least one witness has a nonzero quadratic coefficient. At least one of three distinct choices of $\lambda$ then gives a nonzero determinant.

These are finite jets, not nonperiodic solutions put on a torus. The matrix needs spatial derivatives of $S$ of order at most 11 and $v$ of order at most 9. For each polynomial $S_j-z$ and $\Phi$ replace $x,z$ by $P_{11}(\sin x),P_{11}(\sin z)$, where $P_{11}$ is the Taylor polynomial of $\arcsin$ through degree 11. This gives periodic analytic functions with the same Taylor data through order 11 at zero.

Correct the spatial mean of the periodic part of $S$ by adding a multiple of $\sin^{12}x$, whose jet through degree 11 vanishes and whose mean is positive. Set $\theta=\gamma(z-S)$ and take the rotated gradient of the periodic stream function for velocity. This is genuine mean-zero analytic initial data. Local smooth evolution follows, for example, by the usual mild contraction in $C([0,\epsilon];H^m)$ with $m$ large: multiplication in $H^m$ for $m>1$ and one heat-smoothed divergence give a factor $O(\sqrt{\epsilon})$ in the quadratic term. Take $m$ large enough for the derivatives above; continuity preserves a nonzero determinant on a small forward interval.

At a fixed spatial point nonvanishing is also open and dense in the ambient smooth mean-zero initial data with divergence-free velocity. With $v=u$ the test is polynomial in finitely many initial spatial derivatives. On a line segment to one passing example this is a nonzero polynomial of the segment parameter, so one can approach the original data through passing points. No density or even existence of passing points **on the set of complete bounded solutions** is deduced from this statement.

## Checking a finite jet

The [checker](jet.py) uses just the degree-11 jet of $S$ and degree-9 jet of $S_t$. The degree-9 jet of $q$ is then known. Solve $D_b\phi=-q$ through degree 9, prescribing zero values on a transverse axis. If $b_x(0)\ne0$, solve for increasing powers of $x$ within each homogeneous degree of $\phi$; otherwise invert $b_z(0)$ instead. This determines $\phi$ through degree 10 and thus $v$ through degree 9. Form the eight columns through degree seven and take their successive derivatives along $b$, discarding one Taylor degree per step. This certifies only the local determinant for the input coefficients. It does not certify that supplied measurements arise from an entire bounded solution.
