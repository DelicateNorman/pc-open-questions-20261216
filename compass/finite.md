# What the reader bounds certify

Write $M_R=M_R(\beta,\mu)$ and $D_R=e\exp(2M_R)/(\pi\kappa R)$ as in the [problem](statement.md). For every selected law there and $\beta>2G(0)$, the [lower](lower.md), [upper](upper.md) and [spatial](current.md) arguments give
$$
 \beta-2G(0)\le\beta m^2\le\liminf D_R\le\limsup D_R
 \le\beta c-\beta^2\max\left\{v_1/2,\ \sup_{l\ge1} v_l/(l+1)^3\right\}<\beta.
$$
In particular $M_R=\tfrac12\log R+O_\beta(1)$. The limiting envelopes of $D_R/\beta$ tend to one as $\beta\to\infty$. This says nothing by itself about equality with the pinned stiffness at a fixed temperature. Nevertheless, if $\beta_c-\beta_w>2G(0)$ with $\beta_w>0$, the colder block beats a warmer block of radius $R+o(R)$ by a nonvanishing information gap. For this last statement use only the warm upper bound, valid even with no assumption of positive magnetization there.

## Finite-size comparison

Choose $R\ge2$, integer $s\ge0$, $0<\delta<1$, $0<w<2\pi$. Define $B=\beta_c-2G_{\rm up}>0$ with the explicit Green upper bound in [capacity.md](capacity.md), and $k_-=4\pi$, $k_+=4\pi\sqrt3$. Consider
$$
 q=\frac1{B(1-\delta)^2}+\frac{k_+R\pi^2}{2}\exp(-B k_- R\delta^2/2),
$$
$$
 V=\left(\sqrt q+\pi\sqrt{2k_+/R}\right)^2+\frac{k_+\pi^2}{6R},
 \qquad U=\beta_w\frac{R+s+1/2}{R}+\frac{\pi}{w k_- R}.
$$

By the finite capacity bounds, $\kappa R v_R/2\le q$ for the cold error estimate of [lower.md](lower.md). Exponentiating the quantized lower bound gives $1/D_R\le V$ there. On the warm side $(J_{R+s}+\pi/w)/(\kappa R)\le U$. Thus for independent choices of the selected laws at the two inverse temperatures,
$$
 M_R(\beta_c,\mu_c)-M_{R+s}(\beta_w,\mu_w)
 \ge -\tfrac12\log(VU)-\frac{w\log 2}{2\pi}.
$$
The two experiments have their own label budgets $R$ and $R+s$. This compares information optima, not individual noisy samples or the mutual information of just one fixed warm reader.

[verify.py](verify.py) evaluates this last lower bound by ball arithmetic. At $R=2^{24}$, $s=4096$, $\beta_c=5$, $\beta_w=4$, $\delta=1/1024$ and $w=1/4096$ radians, the expression is approximately $0.04028015$ and certifies a gap **strictly greater than $1/25$ nat**. [rational.py](rational.py) gives an independent rational check: use $G(0)<0.281$, enclose square roots by upward integer rounding, bound $e^{-x}<15!/x^{15}$ for $x>0$, use $\pi/(w k_- R)=1/(4wR)$, and check $VU\exp(2/25+w\log(2)/\pi)<1$ with a Taylor polynomial plus geometric tail. This is a large finite witness, not the smallest possible block or a numerical calculation of the thermodynamic stiffness.
