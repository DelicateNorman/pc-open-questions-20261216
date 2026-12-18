# Exchange at equal temperatures and beyond

Use [the notation and bounds](model.md) and [the parity response](half.md). We submit the following result:

* For $1/2\le d\le1$ and each $q>0$ the first neutral mode is stationary and simple as a temporal eigenvalue at that $q$.
* For some $\epsilon>0$, the **global** first neutral mode is stationary also for $1/2-\epsilon<d<1/2$, uniformly over $0<p<\infty$. This does not give an explicit $\epsilon$.

## Fixed wave number

Split $w,\theta$ into their even and odd parts about the midplane, on the upper half. Multiplication by $b$ becomes
$$
 M_d(x)=\begin{pmatrix}d-1/2&x\\ x&d-1/2\end{pmatrix}.
$$
Let $S,T$ now denote diagonal pairs of the mechanical and thermal inverses. Eliminating temperature, the eigenvalue equation on the pair of velocities is
$$
 w=R K(\lambda)w,\qquad
 K(\lambda)=q S_{(1-\mu)\lambda} T_{\mu\lambda} M_d.
$$
This compact family on a pair of $L^2$ spaces is analytic in $\lambda$ near zero and continuous also in $q,d,\mu$ there, for positive $q$. For example the untransformed ordinary boundary systems have analytic fundamental matrices and invertible boundary matrices at zero. $K(0)$ does not depend on $\mu$.

If $d>1/2$ the kernel of $K(0)$ is strictly positive in all blocks almost everywhere. By the Perron theorem for positive compact integral operators (Jentzsch), its spectral radius $\rho$ is positive, algebraically simple with positive right and left eigenfunctions. At $d=1/2$ the diagonal blocks vanish, but the off-diagonal blocks $U,V$ are strictly positive. Apply the theorem to $UV,VU$ and take the positive square root of the common spectral radius. The two products have identical nonzero spectra with multiplicity, and the second component of a positive-eigenvalue eigenvector is determined by the first. There can be no Jordan chain there since squaring would give one for the block diagonal square. Thus $\rho$ still has the properties used here, even though $-\rho$ is present.

The first positive stationary value is $1/\rho$. For $\Re\lambda\ge0$ and $\lambda\ne0$, if $w=R K(\lambda)w$ then
$$
 |w|\le R K(0)|w|
$$
with strict inequality on a set of positive measure. Indeed both response factors satisfy kernel domination and at least one strictly does, even for $\mu=0$ or $1$. The nonnegative matrix $M_d$ sends a nonzero nonnegative pair to a nonzero pair. Pairing with the positive left eigenfunction shows $R\rho>1$.

At the stationary point the continuation $\kappa(\lambda)$ of the simple eigenvalue $\rho$ has strictly negative derivative: for left and right positive eigenfunctions $\phi,v$,
$$
 \kappa'(0)=\langle\phi,K'(0)v\rangle/\langle\phi,v\rangle<0
$$
by the negative derivative kernels and the weights $1-\mu,\mu$. Locally all relevant zeros are given by $R\kappa(\lambda)=1$ (separate the simple eigenvalue by a spectral circle). This gives a simple real root for nearby real parameters by the implicit function theorem and conjugation symmetry. The root moves to the right as $R$ increases. This proves fixed-$q$ exchange; minimizing the stationary threshold over $q$ is legitimate by compactness. There is no assertion that the minimizing $q$ is unique.

## Perturbing the temperatures

Suppose there is no uniform neighborhood. At $d_*=1/2$ choose a global minimizing wave number squared $q_*$, which exists since each fixed-$q$ threshold is finite and the compact bounds apply. Its simple positive stationary eigenvalue continues at fixed $q_*$ for nearby $d$, so
$$
 \limsup_{d\to d_*}R_s(d)\le R_s(d_*).
$$
In particular the global stationary infimum stays finite and attained.

If there were nonreal neutral modes at $R_j\le R_s(d_j)$, $d_j\to d_*$, the compact bounds give a subsequence with $R_j,q_j,\mu_j,\lambda_j$ converging, $q>0$ and $0\le\mu\le1$ at the limit. This uses the **scaled** frequency, so even very small or very large Prandtl numbers are covered. The limit solves the equations at a heating no larger than $R_s(d_*)$. The comparison at equal temperatures forces equality, a minimizing wave number and $\lambda=0$. But near this limiting point the local continuation just proved allows only real roots, a contradiction.

Likewise any sequence of stationary minimizers approaching $d_*$ limits along subsequences to stationary minimizers there, so nearby they too have the simple crossing property at fixed wave number. This proves the stated extension. The argument does not assume a spectral gap between nearby wave numbers.

For $d<1/2$, the diagonal entries of $M_d$ are negative. Replacing them by absolute values compares with a different physical temperature gradient, and continuing a root locally cannot rule out an earlier complex pair far from the reference point. We do not have a global continuation argument on this side.
