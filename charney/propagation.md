# From one patch at one time to the complete trajectory

Assume the setting of [transport.md](transport.md), in particular equal temperatures for the entire history. Here are details of two standard parabolic arguments for this setting.

**Spatial analyticity.** On a bounded interval starting at $t_0$, put $Y=(u,\theta)$, $a=t-t_0$, and
$$
X_K(t)=\sum_{k\in\mathbb Z^2} e^{a\min(|k|,K)}|\widehat Y_k(t)|,
$$
using the sum of component moduli. At $t_0$, $X_K(t_0)\le B$ with $B\ge1$ uniform by the $H^2$ bound and summability of $(1+|k|^2)^{-2}$. The multiplier weight is submultiplicative under convolution. Project out the pressure by the bounded Fourier matrices of the Leray projector. The quadratic terms are divergences of products by incompressibility, and all nondiffusive linear terms are of order zero. In Duhamel's formula the time increment of the weight is absorbed using, for $0<h\le1$ and $\delta=\min(\nu,\kappa)$,
$$
(1+|k|) e^{h|k|-\delta h |k|^2}\le C h^{-1/2}.
$$
For the initial term omit $1+|k|$, giving a constant bound. Thus for $0\le a\le1$,
$$
X_K(t)\le C B+C\int_{t_0}^t(t-s)^{-1/2}(X_K(s)+X_K(s)^2)\,ds .
$$
These truncated weighted norms are continuous; $C\ge1$ is independent of $K,t_0$. By a first crossing of $2CB$, $X_K$ stays below that value for a uniform positive time (choose the integral estimate with that bound strictly below $CB$). Take $K\to\infty$. Choosing $t_0$ a little earlier than any given observation time proves an exponential Fourier moment there, hence real analyticity. In particular equality on a nonempty open spatial patch at one time implies equality on the entire torus at that time.

**Both time directions.** Projecting the velocity difference gives $w_t+\nu Lw=F$ with $L=-\Delta$ and $\|F\|_2\le C(\|w\|_2+\|\nabla w\|_2)$ on any fixed compact time interval, using smoothness of the two velocities and equality of the temperature forcing. The norms here are $L^2$. Forward uniqueness follows by the energy test and Gronwall. To see backward uniqueness, suppose $w$ is nonzero at a time and vanishes later. Up to the first such zero put $Q=\langle Lw,w\rangle/\|w\|_2^2$. Then
$$
Q'=\frac{-2\nu\|(L-Q)w\|_2^2+2\langle(L-Q)w,F\rangle}{\|w\|_2^2}
\le C'(1+Q).
$$
So $Q$ remains bounded, and
$$
(\log\|w\|_2^2)'=-2\nu Q+2\langle w,F\rangle/\|w\|_2^2
$$
is bounded below. The norm cannot reach zero on this finite interval, a contradiction. No well-posed backward initial value problem is assumed.
