# A two-sided bound for a matched linear response problem

This note addresses a restricted comparison suggested by [Basu and Jejjala (BJ), Supplement S3–S5, especially the paragraph before (S69)](https://arxiv.org/pdf/2611.29699v1). BJ assume reflection symmetry in the wall coordinate. We give a mathematical statement without that symmetry, **conditional on the following response equations and matching conditions**. The trial kernel and running maximum are from BJ. The matching of the residual, the two unequal compliances and their joint bound are the steps studied here.

## 1. Hypotheses and claim

Let $r\in\mathbb R$, $f=e^{2A}>0$ smooth, $s=\sqrt{f(0)}$ at a global minimum, and
$$
\Phi=f^{-1}-A''>0,\qquad B_\pm=\int_0^\infty f(\pm r)^{-1}\,dr<\infty .
$$

At each end assume $f\to\infty$, $\pm A'(\pm\infty)=a_\pm>0$. Then $\int_0^\infty\Phi(\pm r)\,dr=B_\pm-a_\pm$. Set $d=1/s$ and $\mathcal H(x,y)=2xy/(x+y)$ for positive $x,y$.

**Angular weight.** On $L^2(\mathbb R,dy)$ take the positive operator
$$
\mathcal L=2-\partial_y((1+y^2)\partial_y)
$$
from the closed energy form $Q(w)=\int (2|w|^2+(1+y^2)|w'|^2)\,dy$ (closure of compactly supported smooth functions). Define
$$
w_u(y)=\int_u^1 \frac{v^2\,dv}{y^2+v^2},\quad
d\nu(\lambda)=\frac{\lambda}{\pi}\,d\langle w_0,P_\lambda w_0\rangle ,
$$
where $P_\lambda$ is the spectral resolution of $\mathcal L$. Since $\mathcal L w_0=\pi\delta_0$ and $w_0(0)=1$, $Q(w_0)=\pi$ and $\nu$ is a probability measure. The identities follow directly from $w_0=1-|y|\arctan(1/|y|)$, including the jump of the derivative at zero; $w_0=O(|y|^{-2})$ at infinity. Equivalently, in BJ (S43)–(S50), $y=\sinh v$, $\lambda=k_p^2$ and $d\nu=\pi\rho(p)\,dp/k_p^2$.

**Radial Green function.** For $\lambda$ in the spectrum, let $g_\lambda$ represent evaluation at $r=0$ in the energy space given by the closure of smooth compactly supported functions with squared norm
$$
\mathcal E_\lambda(u)=\int_{\mathbb R}
\frac{|u'|^2+\lambda |u|^2/f}{\Phi}\,dr.
$$

Thus $-(g_\lambda'/\Phi)'+\lambda g_\lambda/(f\Phi)=\delta_0$ with decaying ends. Define $z$ everywhere and $j,\eta$ almost everywhere (no value of $\eta$ at the source is needed):
$$
z(r)=2s\int g_\lambda(r)\,d\nu,\quad
j=z'/\Phi,\quad
\eta(r)=2s\int\frac{\lambda g_\lambda(r)}{f(r)\Phi(r)}\,d\nu .
$$

**Axis and endpoints.** Assume a continuous, locally absolutely continuous lapse perturbation $h$ along the axis obeying
$$
\big[f(h'-A'\eta)\big]'=\eta\quad\text{on the whole line},\qquad
h-A'j\longrightarrow0\quad(r\to\pm\infty).
$$

The equation is distributional: **no additional point source** in this flux. These are model assumptions, motivated by BJ (S19) and (S28)–(S31) with vanishing boundary scalar source. They do not set the one-sided derivatives of $h$ to zero. The branch at either end and the absence of additional tip data matter.

**Theorem for this system.** Put $J=2\int g_\lambda(0)\,d\nu$. Then $B_\pm>d$ and
$$
\begin{aligned}
-h(0)/s &=\mathcal H(B_+,B_-)-J,\\
0<J&\le \mathcal H(B_+-d,B_--d),\\
-h(0)&\ge 1+
\frac{(B_+-B_-)^2}{(B_++B_-)(B_++B_--2d)} .
\end{aligned}
$$

The last estimate follows by subtraction. If a classical replica calculation gives this system and identifies $c_{\rm cap}/c_{\rm eff}=-h(0)$ as in BJ (10), it implies the conjectured lower bound at that order. We do not derive these hypotheses for every asymmetric saddle. In particular we make no claim about existence, stability, dominance, the change to uniform scalar gauge, or the absence of extra interface data for a given physical theory. The transparent limit with $\Phi=0$ is outside this theorem.

## 2. Matching without a reflection assumption

Here are regularity details for the Green averages. The inequality $|u(r)|^2\le(\int_r^\infty\Phi(t)\,dt)\mathcal E_\lambda(u)$ follows by integrating the derivative to the right (and likewise to the left). This ensures continuity of evaluation, existence by Riesz representation, and decay at both ends. For fixed positive $\lambda$ the energy norms are equivalent locally in the parameter, and the inverse forms depend continuously on it by bounded perturbation. In particular the averages are measurable. The same arguments work on each half-line, allowing a free trace at the tip.

The representer is nonnegative by testing against the negative part, and positive at the origin since evaluation is nonzero. On each open half-line the flux $g_\lambda'/\Phi$ is nondecreasing, nonpositive on the right and nonnegative on the left by decay. Its jump at zero is $-1$. Its absolute value is therefore bounded by 1, and the integral of $\lambda g_\lambda/(f\Phi)$ over the two open halves is at most 1. These bounds justify integration of the weak equations, give $\eta\in L^1$, $z(\pm\infty)=0$, and
$$
j'=\eta-2s\delta_0 .
$$

The source mass is fixed by the angular normalization: projecting the source $2\pi s\delta_0(r)\delta_0(y)$ of BJ (S20) onto $\mathcal L^{-1}\delta_0=w_0/\pi$ gives $2s\delta_0(r)$. The average $z$ corresponds to evaluating the angular inverse on the axis, and $\eta$ corresponds to the unprojected response there after division by $f\Phi$.

Let $H=h-z-A'j$. Since $A'(0)=0$ there is no jump in $A'j$, and
$$
fH'=f(h'-A'\eta)-j,\qquad
(fH')'=2s\delta_0,\qquad H(\pm\infty)=0.
$$

This uses only $\Phi+A''=1/f$. In $x=\int_0^r f^{-1}$ the residual $H$ is continuous and affine on $[-B_-,0]$ and $[0,B_+]$, with the right slope minus the left slope equal to $2s$. Therefore
$$
H(0)=-s\mathcal H(B_+,B_-),\qquad h(0)=H(0)+z(0).
$$

This proves the first identity. Conversely this construction gives the unique axis solution for the stated data. Replacing $\mathcal H$ by the arithmetic mean would produce a slope jump larger by $s(B_+-B_-)^2/(2B_+B_-)$ unless the lengths coincide.

**Alternative flux check.** Use outward coordinates separately on both sides. Let $D_i=f(h'-A'\eta)$, $j_i=z'/\Phi$ now using outward derivatives, $i=+,-$. Put $\Xi_i(r)=\int_r^\infty \Phi_i$ on that side. Then $D_i'=j_i'=\eta_i$ off the tip, $\sum_i D_i(0)=0$, $\sum_i j_i(0)=-2s$. The identity $A_i'(r)+\int_r^\infty f_i^{-1}=a_i+\Xi_i(r)$ follows by differentiation and the endpoint limit. Integrating $h'$ gives

$$
-h(0)=B_iD_i(0)+\int_0^\infty(a_i+\Xi_i)\eta_i\,dr-a_i j_i(\infty).
$$

Integrate the $\Xi_i j_i'$ term by parts, using $\int\Phi_i j_i=-z(0)$. This reduces the right side to $B_i(D_i(0)-j_i(0))-z(0)$. Divide by $B_i$ and sum to recover the matched result. No equal split of the Green flux was used.

## 3. Bounding the subtraction

For a fixed spectral value let $m_\pm$ be the infimum of the respective half-line energies for a function equal to one at the tip and zero at infinity, using the same form closure as above. Let $R_\pm=1/m_\pm$. Then
$$
2g_\lambda(0)=\frac{2}{m_++m_-}=\mathcal H(R_+,R_-).
$$

Indeed the full-line unit-trace minimum is $1/g_\lambda(0)$ by Riesz representation and equals the sum of the half-line minima. The halves glue with no derivative constraint on trial functions; approximate by compactly supported functions with trace corrected by a fixed bump and smooth the join on a compact neighborhood of the regular tip. By the formula $\mathcal H(u,v)=\min_t 2(t^2u+(1-t)^2v)$ the harmonic mean is concave and increasing. Thus $J\le\mathcal H(\int R_+\,d\nu,\int R_-\,d\nu)$.

On either side take outward distance $r$, suppress the side label and put
$$
C=(A')^2+1/f,\quad T=A'/\sqrt C .
$$

Since $C'=-2A'\Phi$, we have $(\sqrt C)'=-T\Phi$. Hence
$$
B-d=\int_0^\infty(1-T)\Phi\,dr>0.
$$

It remains to show $\int R\,d\nu\le B-d$. We detail the one-sided trial bound from BJ S5 since their full-line factor of $1/2$ should **not** be used as a one-sided normalization here.

Take a locally absolutely continuous trial $\alpha_\lambda(0)=1$. Integrate $-(\alpha_\lambda v)'$ against the half-line for a compactly supported unit-trace $v$. Weighted Cauchy–Schwarz and then density give
$$
R\le\int_0^\infty \Phi\left(\alpha_\lambda^2+
\frac{f}{\lambda}(\alpha'_\lambda)^2\right)\,dr .
$$

Use $U(r)=\max_{0\le t\le r}T(t)$. It is locally Lipschitz and $0\le U<1$. Almost everywhere either $U'=0$ or $U=T$ and $U'=T'>0$. At points of increase
$$
T'=(1-T^2)(C-\Phi)/\sqrt C,\quad
f=1/[C(1-T^2)],\quad f(U')^2\le 1-U^2 .
$$

Take the angular trial $w_{U(r)}$ from §1. In the spectral representation of the cyclic subspace generated by $w_0$, let $\alpha_\lambda(r)$ correspond to the orthogonal projection of $w_{U(r)}$, with $w_0$ represented by the constant one. This real spectral representation uses the measure $\pi\,d\nu/\lambda$. Projection commutes with the spectral resolution and can only decrease either norm below. Consequently
$$
\int \left(\alpha_\lambda^2+\frac{f}{\lambda}(\alpha'_\lambda)^2\right)d\nu
\le\frac1\pi\left[Q(w_U)+(1-U^2)\|\partial_U w_U\|_2^2\right]=1-U .
$$

Here the identity is BJ (S61)–(S64). For $0<u<1$ one has
$$
\mathcal L w_u=\frac{2u^3(1-u^2)}{(y^2+u^2)^2},\qquad
\partial_u w_u=-\frac{u^2}{y^2+u^2}.
$$

The derivative has squared norm $\pi u/2$. Pairing the first identity with $w_u$ by integration gives $Q(w_u)/\pi=(1-u^2)\int_u^1 v(v+2u)/(v+u)^2\,dv=1-3u/2+u^3/2$. Their sum with the indicated weights gives $1-u$, including zero by continuity.

For domain details, $u\mapsto w_u$ is continuously differentiable in $L^2$ up to $u=0$ with zero derivative there, by the displayed derivative and its norm. On compact $r$ intervals the spectral trial therefore has a square-integrable weak $r$ derivative in $L^2(\pi\,d\nu/\lambda)$ and trace one. Fubini and the one-dimensional Sobolev representative give the required local absolute continuity and trace for almost every $\lambda$. Tonelli and $1-U\le1-T$ now bound the mean trial energy by $B-d$. This proves the remaining estimate, and the two-sided result follows by concavity.

This proof bounds the response of a given linear system. A derivation for a specific asymmetric holographic interface would still have to verify the axis flux and end conditions, including the choice of physical conformal arcs, and the replica hypotheses leading to the capacity formula. See also [the worked example](example.md) and [the general question](statement.md).
