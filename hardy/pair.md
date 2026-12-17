# The exact two-particle scale

Use $0<a<2$, $b=3+a=2s$ as in the [problem](statement.md). We give the normalization argument in full; compare the odd Hardy inequality discussed in Visconti, Eq. (9), and its references.

## A radial estimate

In dimension $m>2s$ the best constant in
$$
 \|(-\Delta)^{s/2}v\|_2^2\ge H_m\||x|^{-s}v\|_2^2
$$
even on the radial subspace is
$$
 H_m=2^{2s}\left(\frac{\Gamma((m+2s)/4)}{\Gamma((m-2s)/4)}\right)^2.
$$
Here the Fourier phase is $e^{-ix\cdot p}$. To see this, use the kernel
$$
 K_t(x)=c_t|x|^{t-m},\qquad c_t=\frac{\Gamma((m-t)/2)}{2^t\pi^{m/2}\Gamma(t/2)},\qquad 0<t<m.
$$
It gives the multiplier $|p|^{-t}$ by convolution: integrate the heat kernel at time $u$ against $u^{t/2-1}du/\Gamma(t/2)$, and substitute $|x|^2/(4u)$ in the integral. The heat semigroup and the beta integral give $K_t*K_r=K_{t+r}$ for $t+r<m$.

Put $Tf(x)=|x|^{-s}(K_s*f)(x)$ and $w(x)=|x|^{-m/2}$. Then
$$
 Tw=(c_{m/2+s}/c_{m/2})w=H_m^{-1/2}w,
 \quad T^*w=(c_{m/2}/c_{m/2-s})w=H_m^{-1/2}w .
$$
The weighted Schur test gives the norm bound on $L^2$. Applied to $f=(-\Delta)^{s/2}v$ this yields the inequality. More explicitly, one can first use smooth Fourier data away from zero and then approximate in $H^s$ and apply Fatou. For sharpness take $f_R=w\,1_{\{e^{-R}<|x|<e^R\}}$. For any fixed $M<R$ and $e^{-R+M}<|x|<e^{R-M}$, $Tf_R/w$ is bounded below by the integral giving $Tw/w$ restricted to $e^{-M}<|y|/|x|<e^M$. By scaling and rotation this bound is independent of $x$ and increases to $H_m^{-1/2}$ as $M\to\infty$. The smaller annulus carries fraction $1-M/R$ of the squared norm. Let $R$ and then $M$ tend to infinity. The corresponding radial $v_R=K_s*f_R$ belongs to $H^s$: the multiplier is locally square integrable, $\widehat f_R$ is bounded, and $f_R\in L^2$.

## Odd functions in three dimensions

On a normalized spherical harmonic $Y_\ell$, write the function as $r^\ell v(r)Y_\ell(\omega)$. Its radial measure for $v$ is $r^{m-1}dr$ with $m=3+2\ell$. The Laplacian acts by $v''+(m-1)v'/r$. For the odd channels $\ell\ge1$, this unitary correspondence (using the normalized constant harmonic in dimension $m$) also identifies the self-adjoint operators. Indeed smooth radial functions compactly supported away from zero form a core for the radial Laplacian in $m\ge5$: average a smooth compact core over rotations and cut out a ball of radius $\epsilon$, with second-derivative error in norm $O(\epsilon^{m/2-2})$. Thus the common restriction is essentially self-adjoint, and the correspondence applies to fractional powers as well. The weighted norms match directly.

The constants $H_m$ increase with $m$, by monotonicity of the logarithmic derivative of $\Gamma$. Only odd harmonics occur; $m=5$ is the minimum and $s<5/2$ ensures the radial argument applies. The sharp one-coordinate odd constant is therefore $H_5$.

## Two particles

Let $P$ and $q$ be conjugate to $(x_1+x_2)/2$ and $x_1-x_2$. The symbol $|P/2+q|^b+|P/2-q|^b$ is at least $2|q|^b$ by convexity. The relative wave is odd. Conversely take a normalized center wave packet tending to zero momentum times a fixed odd near-extremizer, then take the extremizing limit. Dominated convergence in the first step follows by scaling a Schwartz packet and using the bound by a constant times $|P|^b+|q|^b$. Hence
$$
 \kappa_2=P(a):=2H_5=2^{4+a}\left[\frac{\Gamma(2+a/4)}{\Gamma(1/2-a/4)}\right]^2 .
$$
In particular $P(1)=25/8$. Applying the two-particle inequality to each pair at fixed remaining positions also shows finiteness of the potential form for each finite $N$ and gives $\kappa_N\ge P(a)/(N-1)$. The latter bound degenerates with $N$.
