# Lower bound from a finite reader

Use the states and radii of the [question](statement.md). Take the selecting field along the first spin coordinate, and set $m=\mathbb E_\mu S_0^{(1)}>0$. Reflection in the field axis gives zero transverse mean. By Giuliani–Ott [2, Prop. 1.2, (5)–(6)] in the specified limit,
$$
 m^2\ge1-2G(0)/\beta,\quad
 \mathbb E_\mu \exp\left(\sum_x v_x\cdot (S_x-\mathbb E S_x)\right)
 \le \exp\left(\frac{\sum_{x,y}G(x-y)v_x\cdot v_y}{2\beta}\right)
$$
for finitely supported vector tests. Their sum over positive lattice directions counts each undirected bond once. We take $\beta>2G(0)$ throughout these bounds. No pointwise asymptotic of the correlation function is assumed.

Form $Y=\sum_{x\in B_R}a_x S_x$ with the [capacity weights](capacity.md) and write $\Phi=\arg Y$. Finite marginals have smooth densities by the Gibbs conditional law; at least one weight is nonzero, so $\mathbb P(Y=0)=0$. In the selected state, each centered component has the sub-Gaussian bound with variance parameter $1/(\beta C_R)$. In particular, for $0<\delta<1$,
$$
 \mathbb E_\mu |\Phi|^2\le
 v_R=\frac{1}{\beta C_R m^2(1-\delta)^2}
       +\pi^2\exp[-\beta C_R m^2\delta^2/2].
$$
Indeed on $Y_1\ge m(1-\delta)$ use $|\Phi|\le |Y_2|/[m(1-\delta)]$ with the principal angle convention. Use Chernoff on the complement. In the common-angle experiment the two angles are the uniform shared rotation plus independent identically distributed errors with this second moment.

Use $R$ equal sectors, with labels in $\mathbb Z/R$. Both labels are uniform and their mutual information is at least $\log R-H(D)$, where $D$ represents the label difference by its smallest absolute residue with a fixed tie rule. Its $L^2$ norm is bounded by
$$
 \|D\|_2\le \frac{R}{2\pi}\sqrt{2v_R}+1.
$$
To see this, use unwrapped readings with the same shared angle; subtracting the two floors costs at most one label, and taking a shortest residue only helps. The unwrapped error difference has variance twice the individual variance and zero mean. Adding independent uniform jitter on $[-1/2,1/2]$ turns $H(D)$ into differential entropy and adds $1/12$ to the variance. The Gaussian maximum entropy bound gives
$$
 M_R\ge\log R-\tfrac12\log\left[2\pi e\left(
  \left(\tfrac{R}{2\pi}\sqrt{2v_R}+1\right)^2+\tfrac1{12}\right)\right].
$$
Take $\delta=R^{-1/4}$ and use $C_R\sim\kappa R$. Then
$$
 \liminf_{R\to\infty} \frac{e\,\exp(2M_R)}{\pi\kappa R}\ge\beta m^2.
$$

For a sharper sufficient condition, keep the sub-Gaussian longitudinal tail but replace the first numerator $1/(\beta C_R)$ in $v_R$ by the true transverse variance $\operatorname{Var}_\mu Y_2$. If $\limsup C_R\operatorname{Var}_\mu Y_2\le m^2/\rho$ for some $\rho>0$, the same proof gives $\rho$ in place of $\beta m^2$. This is a condition on a two-point function, not a claim that its sharp amplitude is known.
