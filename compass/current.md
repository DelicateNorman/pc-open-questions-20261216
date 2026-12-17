# Local current correction

Let $e_i$ denote lattice unit vectors, $c=\mathbb E_\mu\cos(\theta_{e_1}-\theta_0)$, and $j_{x,i}=\sin(\theta_{x+e_i}-\theta_x)$. The selected zero-field law is translation and cubic invariant and satisfies the finite-range Gibbs conditional specification: these properties pass to the iterated weak limits since each finite conditional kernel acts continuously on local continuous functions and the field tends to zero.

## Full score and loss outside the block

Take any finitely supported real profile $u$ equal to one on $B_R$. Rotate every spin $x$ by $t u_x$. This pushes the marginal on $B_R$ along exactly the required angle family. In a finite set containing the support and its neighbors, condition on the outside. The log density of the translated variables has derivative at zero
$$
 S=\beta\sum_{x,i}(u_{x+e_i}-u_x) j_{x,i}.
$$
This is also the full score, since the outside law is unchanged. Differentiating the normalization twice and then averaging gives $\mathbb E S^2=\beta c\,\mathcal E(u)$ by cubic invariance. The observed score is $\mathbb E(S\mid B_R)$ by differentiation under the marginal integral. Thus
$$
 J_R=\beta c\,\mathcal E(u)-\mathbb E\operatorname{Var}(S\mid B_R)
 \le\beta c\,\mathcal E(u).
$$
Taking the infimum yields $J_R\le\beta c C_R\le\beta C_R$. All differentiations here involve only finitely many translated variables and uniformly bounded trigonometric derivatives at fixed support.

## A family of improvements

For $A=\{1,\ldots,l\}^3$ let
$$
 T_i(A)=\sum_{x:\{x,x+e_i\}\cap A\ne\varnothing} j_{x,i},\qquad
 v_l=\mathbb E_\mu\operatorname{Var}_\mu(T_1(A)\mid A^c).
$$
Each touching bond, including internal bonds, is counted once. Reflection and permutation of coordinates about the center of $A$ imply that the **averaged** conditional covariance matrix of the three currents is $v_l I$. We claim
$$
 \limsup_{R\to\infty}\frac{J_R}{\kappa R}
 \le K_{\rm loc}:=\beta c-\beta^2\sup_{l\ge1}\frac{v_l}{(l+1)^3}.
$$

Fix $l$ first. Write $u_x=\phi(x/R)$ for a smooth compactly supported profile equal to one near the solid unit cube. In the array $A+(l+1)z$, $z\in\mathbb Z^3$, take the cubes disjoint from $B_R$ with at least one touching bond of nonzero increment. Only finitely many matter and no two cubes have a bond joining them. Condition on their complement, a larger observation than $B_R$. This lower-bounds the expected conditional variance in the loss term. By the Gibbs property the cubes are then independent, and the conditional variance of the score is the sum of the individual conditional variances from the bonds touching each cube. Given the complement, the law inside each cube is precisely its ordinary Gibbs kernel with its nearest outside spins fixed, so the averaged variance is computed using $\mu$ as in $v_l$.

At a corner $a$ of such a cube each touching increment in direction $i$ equals $R^{-1}\partial_i\phi(a/R)+O_{l,\phi}(R^{-2})$. Since $l$ is fixed and the currents are bounded, the averaged conditional variance contribution is
$$
 \beta^2 R^{-2} v_l |\nabla\phi(a/R)|^2+O_{l,\phi,\beta}(R^{-3}).
$$
One may include all cubes in a fixed rescaled bounding box, giving zero actual variance on inactive cubes; cubes meeting $B_R$ lie in the constant plateau for large $R$. Riemann sums over the array therefore subtract $\beta^2 v_l R\int|\nabla\phi|^2/(l+1)^3+o(R)$ from the full score bound. The full energy is $R\int|\nabla\phi|^2+o(R)$. First pass to the limit in $R$, then take the infimum over $\phi$ and finally over these upper bounds indexed by $l$. Their coefficients cannot be negative since $J_R\ge0$.

For $l=1$ the spacing-two array can be replaced by one parity class of sites, of density $1/2$. Thus the upper bound can also use $\beta c-\beta^2 v_1/2$.

This is a strict improvement: $v_1\ge e^{-24\beta}$. A site given its neighbors has density at least $e^{-12\beta}$ relative to uniform. Its conditional variance of the sum of the two directed sines is at least $e^{-12\beta}$ times the uniform variance, by minimizing squared errors over constants. That uniform variance is $1-\cos(\theta_{e_1}-\theta_{-e_1})$ for the central site at zero. Condition now on all but the plus neighbor and use the same density bound on this nonnegative function. No assertion is made that the local correction exhausts the missing variance.
