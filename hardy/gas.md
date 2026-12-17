# The homogeneous Fermi ball

Use the [problem](statement.md) notation, in particular $b=3+a=2s$, $0<a<2$, and [the pair value](pair.md) $P(a)$. We adapt the whole-space plane wave trial from Visconti, §6, keeping the exchange term at all separations instead of estimating just the far field. All limits here have $a$ fixed. Write $T=3/(6+a)$ for limiting kinetic energy per particle and $V=V(a)$ for limiting interaction per particle.

## Fermi ball trial

Fill the momenta $p\in(2\pi/L)\mathbb Z^3$ inside the unit ball. Use a smooth real cutoff $w_L$ of the cube of side $L$ over a fixed-width boundary, so $w_L^2$ has periodization one under $L\mathbb Z^3$. One explicit product construction: along each axis set it equal to one up to distance $L/2-1$ from the origin, then to $\cos h(|x|-L/2)$, where $h$ is a smooth nondecreasing step from zero to $\pi/2$ on $[-1,1]$ satisfying $h(-t)=\pi/2-h(t)$. This is zero beyond $L/2+1$. The product gives orthonormal orbitals $L^{-3/2}w_L e^{ipx}$ by periodization.

Take their normalized Slater determinant. Density in the bulk is $\rho_L=N/L^3\to1/(6\pi^2)$. Its kinetic energy per particle tends to $3/(6+a)$ by Riemann sums: for each orbital, the law of the momentum shift $k$ has sixth moment $O(L^{-1})$ by Plancherel and the third derivatives of the cutoff supported on volume $O(L^2)$. The error in $|p+k|^{3+a}$ is bounded by a constant times $|k|+|k|^{3+a}$, uniformly for $|p|\le1$.

The interaction per particle tends to
$$
 V(a)=\frac{1}{3\pi}\int_0^\infty [1-\phi(r)^2]r^{-1-a}\,dr,\qquad
 \phi(r)=3(\sin r-r\cos r)/r^3 .
$$
Indeed the determinant formula (72), with the new exponent, gives an integral over displacements $z$ with prefactor $\rho_L/2$, kernel $|z|^{-3-a}$, normalized overlap $L^{-3}\int w_L(x)^2w_L(x+z)^2 dx$ tending to one and at most one, and factor $1-|\mathbb E_p e^{ipz}|^2$ for a uniform filled momentum. The last factor converges by Riemann sums and is bounded by $\min(1,2|z|^2)$ via a second independent momentum. This proves dominated convergence for precisely the open range used here.

For independent uniform $p,q$ in the unit ball, $1-\phi(r)^2=\mathbb E[1-\cos(r(p_1-q_1))]$. The distance $D=|p-q|$ has density $3t^2(1-3t/4+t^3/16)$ on $[0,2]$ by intersecting two balls. The angular average divides its $a$th moment by $1+a$. Finally
$$
 \int_0^\infty(1-\cos r)r^{-1-a}dr
 =\frac{\pi}{2\Gamma(1+a)\sin(\pi a/2)} .
$$
For instance take the Laplace representation of $r^{-1-a}$, integrate in $r$ first by Tonelli and evaluate $\int_0^\infty t^{a-1}/(1+t^2)\,dt$ by the beta integral. Consequently
$$
 A(a)\le F(a)=\frac{3}{(6+a)V(a)}
 =\frac{a(3+a)(4+a)\sqrt\pi}{4}\frac{\Gamma((3+a)/2)}{\Gamma(1-a/2)} .
$$

## A single crossover of these two bounds

By gamma duplication, putting $u=a/4$,
$$
 \frac{F}{P}=\frac{\sqrt{2\pi}}{64}a(3+a)(4+a)
 \frac{\Gamma(3/4+u)\Gamma(5/4+u)\Gamma(1/2-u)}
 {\Gamma(2+u)^2\Gamma(1-u)} .
$$
The derivative of its logarithm in $a$ is positive. The polynomial factors give more than $1/2+1/5+1/6$. The negative-argument-slope pair gives a positive derivative by increase of the digamma function. For the other two pairs use $\psi(x+1)-\psi(x)=1/x$ and monotonicity to bound the loss by
$$
 \tfrac14(4/3+4/7+4/5)<1/2+1/5+1/6 .
$$
The ratio goes from zero to infinity. The free gas therefore strictly beats the pair for all $a$ below a single crossing, in $(0.74854895974027151977,0.74854895974027151978)$ by [ball arithmetic](compare.py); at $a=1$ it instead gives $5$. The crossing is a statement about these two trial mechanisms only. The [correlated construction](packets.md) actually improves strictly on the free gas even at the crossing. Neither provides a uniform many-body lower bound. In particular this does not decide whether $A(1)=25/8$.
