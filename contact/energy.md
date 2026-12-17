# A bound for the part of the energy lost in weak convergence

We use planar coordinates on the flat contact patch in the [problem](statement.md), with all tractions extended by zero. Set
$$
 K(z)=|z|^{-1},\qquad L(z)=-z/|z|^2,\qquad
 P(p)=\int p(K*p),\quad Q(q)=\sum_{i=1}^2 P(q_i),\quad
 M(p,q)=\int p(L*q).
$$
In $M$, take the dot product of the vector kernel with the tangential traction. The integrals denote pairings, or ordinary double measure integrals when absolutely convergent. We have suppressed a common $1/(2\pi)$ from the physical kernels.

On distributions supported on the closed patch the norm $P^{1/2}$ is equivalent to that of $X^*$ for $X=H^{1/2}(D)$ with the restriction norm. Indeed the adjoint of restriction is isometric for the quotient norm, and
$$
 P(p)=\frac{1}{2\pi}\int_{\mathbb R^2}\frac{|\widehat p(\xi)|^2}{|\xi|}\,d\xi,
 \qquad \widehat p(\xi)=\int e^{-i x\cdot\xi}\,dp(x).
$$
The low-frequency integrand is controlled by testing on a fixed compact cutoff times a plane wave, uniformly for $|\xi|\le1$; high frequencies present no difference. Here $\widehat K=2\pi/|\xi|$ (integrate the Gaussian transforms in $K(z)=\pi^{-1/2}\int_0^\infty t^{-1/2}e^{-t|z|^2}\,dt$), and $\widehat L=2\pi i\xi/|\xi|^2$ by the logarithmic fundamental solution and homogeneity. In particular
$$
 |M(p,q)|^2\le P(p) Q(q).
$$

For a positive finite measure, the energy formula follows by Tonelli using that same Gaussian mixture on both sides. It precludes atoms. If $|q|\le f p$ for constant $f\ge0$, the double integrals are absolutely convergent and $Q(q)\le f^2P(p)$. For clarity, Fourier and physical-space pairings agree also for $L$: smooth both measures by the same radial nonnegative compact mollifier. The doubly smoothed kernel tends pointwise to $L$ off zero and is bounded by $C/|z|$ uniformly (separate distances less than twice the smoothing support radius by scaling). Fourier convergence follows by dominated convergence in the energy norms.

## Two bounds for the same defect

Take $p_j\ge0$, $|q_j|\le f p_j$, converging weakly in the indicated dual spaces to $p,q$. Their masses are bounded by testing pressures against one; hence convergence also holds weak-star as measures on the closed disk, and domination passes to the limit. Take a subsequence along which $P,Q,M$ converge and denote by $P_d,Q_d,M_d$ the limits minus the values at $p,q$. By bilinearity these are the limits evaluated on the differences. Thus $P_d,Q_d\ge0$ and
$$
 M_d^2\le P_d Q_d .
$$
Direct domination of the *differences* is not available.

For the second bound, keep only distances near zero using any continuous cutoff $0\le h\le1$ equal to one near zero and zero above distance $\epsilon$. Denote these integrals by a subscript $h$. For any single admissible pair write $q=v p$, $|v|\le f$. Interchanging the integration variables and using oddness gives
$$
\begin{aligned}
 |M_h|^2
 &\le \tfrac14 P_h\iint h(|x-y|) K(x-y)|v(y)-v(x)|^2\,dp(x)dp(y)\\
 &\le \tfrac12 P_h(f^2 P_h-Q_h).
\end{aligned}
$$
First take the sequence limit. All the complementary kernels with factor $1-h$ are continuous on the product of the compact supports, so their integrals converge (approximate by sums of separated products). The three near-diagonal limits are therefore the defects plus the near-diagonal integrals for the limiting measures. Next send $\epsilon$ to zero: the latter integrals vanish by absolute integrability. We obtain
$$
 2 M_d^2\le P_d(f^2P_d-Q_d).
$$
Adding the two inequalities gives **$|M_d|\le fP_d/\sqrt3$**. The same bound holds for an individual pair, taking $h=1$. This argument does not require weak continuity of the mixed term itself.
