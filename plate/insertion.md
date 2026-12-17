# Adding an electron with control of the exclusion cost

Use $-\Delta/2$ units throughout; see the [question](statement.md) for references. Write $E_n=E_Z(n)$ and take $M=Z-q$ with $1\le q\le Z$. The case $M=0$ is elementary, so assume $1\le M<Z$. Take a normalized ground state $\Psi$ with density $\rho$ of mass $M$ and spin-space one-body density matrix $\gamma$ of trace $M$. Here we use Zhislin's theorem for positive ions (e.g. [5, Theorem 1]). Sending an electron to infinity gives $E_{n+1}\le E_n$; alternatively strict binding holds in the range used. Set $I=E_M-E_{M+1}\ge0$.

## The identity

For a spin orbital $f\in H^1$, not necessarily normalized, let $a^\dagger(f),a(f)$ be fermionic creation and annihilation, with $\{a(f),a^\dagger(f)\}=\|f\|^2$. Put
$$
 D_+(f)=\langle a^\dagger(f)\Psi,(H_{M+1}-E_M)a^\dagger(f)\Psi\rangle,\qquad
 D_-(f)=\langle a(f)\Psi,(H_{M-1}-E_M)a(f)\Psi\rangle .
$$
These are quadratic forms. We have $D_+\ge-I\|f\|^2$ by the variational principle and the anticommutation relation; $D_-\ge0$ by energy monotonicity. The difference satisfies
$$
 D_+-D_-=\langle f,(h+\rho*|\cdot|^{-1}-X_\gamma)f\rangle,\quad
 h=-\Delta/2-Z/|x|,\quad X_\gamma(X,Y)=\gamma(X,Y)/|x-y|.              \tag{1}
$$
Here $X=(x,\sigma)$, $Y=(y,\tau)$ include spin. Exchange is nonnegative: decompose the positive $\gamma$ into orbitals and use positivity of the Coulomb quadratic form on each product of an orbital with $\bar f$. Equivalently integrate the same Coulomb forms with orbitals $\sqrt M\,\Psi(X,X_2,\ldots,X_M)$ over spectator coordinates. Absolute convergence follows by Cauchy–Schwarz from the direct term, which is finite by the Coulomb form bound.

For the signs in (1), write $H$ for the collection of particle-sector Hamiltonians. The left side is the expectation in $\Psi$ of
$$
 \{a(f),[H,a^\dagger(f)]\}.
$$
In fact the two terms with $H$ next to $\Psi$ on the left or right use its eigenvalue, and the term with the annihilation state has a minus sign. The one-body commutator yields $\langle f,hf\rangle$. For the interaction, the commutator with creation is the integral of
$$
 |x-y|^{-1} f(X) a_X^\dagger a_Y^\dagger a_Y
$$
over both coordinates with spin summation. The two choices of created particle cancel the factor $1/2$ in the ordered-pair sum. Anticommuting $a(f)$ through this expression gives $\bar f(X)a_Y^\dagger a_Y-\bar f(Y)a_X^\dagger a_Y$ in place of the three operators. The expectation yields direct minus exchange as stated.

For a form-level justification of this notation, first evaluate the double bracket (before using any eigenvalue) on finite sums of wedges of smooth compactly supported orbitals, with $f$ also smooth and compactly supported. The evaluations use just the one- and two-orbital matrix elements on their finite-dimensional span: taking that span in each matrix element is valid because creation and annihilation by $f$ and their adjoints preserve its exterior algebra. The computation above is then finite matrix algebra. These wedges are dense in the antisymmetric form domain by tensor approximation and projection. At fixed particle numbers the wedge and partial-contraction maps are continuous in the $H^1$ norms, by the product rule and Cauchy–Schwarz. The one-body and Coulomb forms are continuous there by the ordinary Hardy inequality. Thus the identity extends before applying the weak eigenvalue equation to $\Psi$.

## Total removal cost

Take a real compactly supported Lipschitz function $\eta(x)$ and $f_{p,\sigma}(x)=\eta(x)e^{ip\cdot x}e_\sigma$ for the two orthonormal spin vectors. For every momentum region $\mathcal P$,
$$
 \sum_\sigma\int_{\mathcal P} D_-(f_{p,\sigma})\frac{dp}{(2\pi)^3}
 \le \int\left(\frac{Z\eta^2}{|x|}+\frac12|\nabla\eta|^2\right)\rho(x)\,dx .       \tag{2}
$$
By nonnegativity enlarge the integral to the whole momentum space. Since annihilation contracts the first variable with $\bar f$ and the factor $\sqrt M$, Plancherel gives the all-momentum value
$$
 M\langle \eta(x_1)\Psi,(H_{M-1}^{(2,\ldots,M)}-E_M)\eta(x_1)\Psi\rangle .
$$
One can apply Plancherel separately to the norm, derivatives in the remaining variables and each nonnegative Coulomb weight in those variables, all finite. Use the weak equation against $\eta(x_1)^2\Psi$ and take real parts. This test need not be antisymmetric: the Hamiltonian commutes with the antisymmetrizer, so projecting the test vector does not change either side of the weak equation against $\Psi$. The displayed value is
$$
 M\left[-\tfrac12\|\nabla_1(\eta(x_1)\Psi)\|^2
 +\left\langle\left(\tfrac12|\nabla\eta(x_1)|^2+
 \frac{Z\eta(x_1)^2}{|x_1|}-\eta(x_1)^2\sum_{j=2}^M |x_1-x_j|^{-1}\right)\right\rangle_\Psi
 \right].
$$
Dropping the two nonpositive terms gives (2). The gradient penalty is essential here. The [shell choice](shell.md) uses (2) without any spherical symmetry assumption on $\Psi$.
