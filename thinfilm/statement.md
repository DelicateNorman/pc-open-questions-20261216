# Do higher-order entropies protect positive thin films all the way down to mobility exponent 9/4?

### Field

Fluid dynamics — capillary thin films, degenerate diffusion and film rupture

### Statement

On $\mathbb T=\mathbb R/(2\pi\mathbb Z)$ consider the surface-tension driven film equation
$$
 \partial_t h+\partial_x(h^n\partial_x^3 h)=0 .
$$
For smooth positive periodic $h$ put $\xi_j=\partial_x^j h/h$. For a fixed real $n$, seek an integer $m\ge1$, numbers $\kappa>0$ and $0<\alpha\le(2m-1)(n-3/2)$, and a real $C^1$ function $F$ on $\mathbb R^m$ such that, for every $\lambda>0$,
$$
 F(\lambda\xi_1,\lambda^2\xi_2,\ldots,\lambda^m\xi_m)
 =\lambda^{2m}F(\xi_1,\ldots,\xi_m).
$$
Require that
$$
 \mathcal S[h]=\int_{\mathbb T} h^\alpha F(\xi_1,\ldots,\xi_m)\,dx
 \ \ge\ \kappa\int_{\mathbb T} h^{\alpha-2m}(\partial_x h)^{2m}\,dx
$$
for every such $h$, and that $\mathcal S[h(t)]$ is non-increasing along every smooth positive solution for as long as it stays positive.

Prove or disprove that such data exist for **every** $9/4<n<87/38$. All the data may depend on $n$. This is the remaining interval of the entropy conjecture of Hilder and Jansen [1, Conjecture 1.1 and Definition 2.1]. A proof of global positivity alone would not establish existence of these entropies.

### Best known result

Hilder and Jansen [1, December 2026, §§1–4] prove existence for $n\ge87/38$ and nonexistence for $n\le9/4$. Their polynomial construction reaches $87/38$ at order 15 [2]. For $3/2<n<3$, if $F(0,\ldots,0,z)=\beta z^2$ with $\beta\ne0$, their Corollary 4.3 forces
$$
 n\ge n_m:=\frac94+\frac{9}{4(4m-3)} .
$$
They explicitly leave open the possibility of avoiding this bound without the condition on $F$.

For review, our note proves this order bound for **all polynomial densities through order six**, using the travelling-wave ODE and adjoint identity in [1]. This rules out those polynomial orders in the interval asked about. It leaves higher orders and the general $C^1$ class open. We found no general resolution as of 16 December 2026.

### Why it matters

The mobility exponent describes the interaction of a thin viscous film with its substrate. Such an entropy, combined with an inverse-height estimate, prevents the film from touching zero and gives global positive classical solutions for strictly positive initial heights in $H^1(\mathbb T)$ [1, Theorem 2.3].

### How an answer can be checked

A construction could cover the interval by families with increasing orders, proving uniform coverage down to but excluding $9/4$. For example, the two weighted integration-by-parts identities of [1, Proposition 3.1] reduce a sufficient certificate to pointwise inequalities. Polynomial identities, sums of squares and exact interval bounds can be checked mechanically. A negative answer needs a single allowed $n$ and an obstruction for **every** order, exponent and admissible density, including non-polynomial ones. Failure of a finite search does not suffice.

### Sources

1. B. Hilder and J. Jansen, [Positivity of solutions to the thin-film equation for n ≥ 87/38](https://arxiv.org/pdf/2612.22845v1), Conjecture 1.1, Definition 2.1, Theorems 2.3, 3.2 and 4.2, Corollaries 4.3 and 4.9, Appendix A.
2. B. Hilder and J. Jansen, [Verification files and data for the same preprint](https://github.com/Bastian-Hilder/global-existence-thin-film-CAP/tree/2c68439255eafc9a3304a8bf570fb8dd7854be27).
