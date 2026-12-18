# Formulation and compactness

These arguments are submitted for review. We use the Boussinesq layer, not a coupled liquid-metal battery. Let $z$ increase upward from 0 to 1. With uniform heating scaled to one, the conductive temperature is
$$
 T(z)=T(0)+(1-d)z-z^2/2,\quad -T'=b(z)=z-1+d.
$$
Thus the top fraction $d$ is unstably stratified, the top heat flux is $d$ and the bottom outward flux is $1-d$. The two temperatures are prescribed, with difference $1/2-d$. We hold this dimensionless profile fixed when varying buoyancy. In layer-depth and thermal-diffusion units the linearization is
$$
 p^{-1}\partial_t\boldsymbol u=-\nabla P+\Delta\boldsymbol u+R\theta\boldsymbol e_z,\qquad
 \partial_t\theta=\Delta\theta+b w,\qquad\nabla\cdot\boldsymbol u=0,
$$
with Prandtl number $p>0$, internal Rayleigh number $R>0$, vertical velocity $w$ and temperature fluctuation $\theta$. The dimensional temperature unit is volumetric heating times depth squared divided by thermal conductivity. If instead using the drop across the unstable region and that region's depth, the resulting Rayleigh number is $R d^5/2$. This explains our use of $R d^5$ up to a constant.

## Spectrum

After horizontal Fourier transform with $q=k^2>0$, pressure elimination and the substitution $\partial_t=\sigma$, put $A=-\partial_z^2+q$. Then
$$
 A(A+\sigma/p)w=Rq\theta,\qquad (A+\sigma)\theta=bw,\qquad w=w'=\theta=0\quad(z=0,1).
$$
The transverse velocity decouples and decays. For $q=0$ the vertical velocity vanishes and diffusion is stable. In the first equation $A$ is a differential expression; one must **not** square the Dirichlet operator to impose no slip.

Define $R_s(d)$ as the infimum of $R>0$ over all $q>0$ for which there is a stationary mode ($\sigma=0$), with empty infimum infinite. The question concerns the first neutral mode, not spectral reality at all heating levels. The [analytic determinant](shooting.md) detects all such normal modes, including oscillatory ones.

For bounds uniform in $p$, write
$$
 \mu=p/(1+p),\qquad \sigma=\mu\lambda,\qquad \sigma/p=(1-\mu)\lambda.
$$
We include $0\le\mu\le1$ in estimates, allowing one of the equations to be quasistatic. For $\Re\lambda\ge0$, $h=\pi^2+q$, testing with $w$ and $\theta$ and taking real parts gives
$$
 h^2\|w\|\le Rq\|\theta\|,\qquad h\|\theta\|\le\|b\|_\infty\|w\|.
$$
Indeed $\langle w,A^2w\rangle=\|Aw\|^2$, and $\langle w,Aw\rangle\ge h\|w\|^2$ by Dirichlet Poincaré. Either norm vanishing gives the zero solution. Consequently
$$
 h^3\le Rq\max(d,1-d),\qquad
 |\lambda|\le 2 Rq\max(d,1-d)/h^2 .
$$
For the second inequality take absolute values instead: the first left bound can be replaced by $|\lambda|(1-\mu)h\|w\|$, the second by $|\lambda|\mu\|\theta\|$, since the remaining real terms only increase the modulus. Use these replacements one at a time and add the resulting bounds.

Thus below bounded $R$ only a compact interval of positive $q$ and a bounded region of the closed right half-plane need be checked. Every finite stationary infimum is positive and attained by continuity of the determinant. Moreover, a growing mode at some fixed $q$ requires a neutral mode at or below that heating, by continuity and the argument principle on a sufficiently large right half-disk as $R$ is increased. For this statement one can use the first-order system with the scaled thermal variable in [shooting](shooting.md): at $R=0$ its thermal equation decouples, and both homogeneous equations are invertible in the closed right half-plane. Even when the determinant is constructed using a variable scaled by $R$, its continuation to zero therefore has no spurious zero there.

## Check with a different boundary

For free-slip isothermal boundaries, replace $w'=0$ by $w''=0$. Then $w,Aw,A^2w$ have zero endpoint values by the equations, so one can use the Dirichlet power. Testing the eliminated equation
$$
 A(A+\mu\lambda)(A+(1-\mu)\lambda)w=Rq b w
$$
with $w$ at $\lambda=i\omega$ gives $\omega\|Aw\|^2=0$ from its imaginary part. This works even with a sign change in $b$. The argument fails for no slip because the third power produces boundary terms.
