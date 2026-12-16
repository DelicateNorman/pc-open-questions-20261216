# The equal-degree case: a one-third overlap test for any higher optimum

With $a=b=c=d\ge1$ in [the trilinear formulation](local.md), the one-particle dimension is $6d$, the physical particle number $4d$ and the reduction order $2d$. Write $Y=Y_d$ and $\mathcal P$ for the unitary orbit of $Y$, allowing phases.

**Claim.** If a strict violation exists for these parameters, there is a unit $X\in\wedge^{2d}\mathbb C^{6d}$ attaining the **global** maximum of $|\tau|$ at $(X,X,X)$ such that
$$
 \max_{P\in\mathcal P}|\langle P,X\rangle|<1/3.
$$
In particular the search for a superior *maximum* can be restricted to diagonal triples with small overlap. This does not say that every violating triple must be far from every paired input individually.

## 1. Reduction to a diagonal maximizer

Here $T$ is complex symmetric because the degrees are equal and even. For completeness we prove the symmetric tensor norm reduction directly. Among all maximizing triples choose one maximizing the sum of the three squared pairwise overlaps. Rephase two inputs $x,y$ to have real nonnegative inner product, leaving $z$ as the third. If $x,y$ are not proportional, write
$$
 x=\alpha u+\beta v,\quad y=\alpha u-\beta v
$$
using the normalized sum and difference, orthogonal unit vectors $u,v$ with $\alpha,\beta>0$ and $\alpha^2+\beta^2=1$. Then $\tau(x,y,z)=\alpha^2\tau(u,u,z)-\beta^2\tau(v,v,z)$. The triangle inequality forces both new triples to maximize. The weighted average of their overlap scores exceeds the original by $1-|\langle x,y\rangle|^2$, by the parallelogram identity. This contradicts our choice. All inputs are proportional, as needed.

## 2. Nearest paired input

For **any** diagonal maximizer choose the basis and phase so a closest paired input is $Y$, and write
$$
 X=pY+h,\qquad p=\langle Y,X\rangle\in[0,1],\quad h\perp_{\mathbb C}Y .
$$
The modulus $G=|\tau(X,X,X)|$ is unaffected. Since $X$ maximizes the linear functional in the last slot in modulus, that functional is a multiple of $\langle X,\cdot\rangle$. Hence
$$
 Gp=|\tau(X,X,Y)|=|p^2+\tau(h,h,Y)|.
$$

Use the levels of [§2 of the local bound](local.md). The level-one part of $h$ lies entirely in the **negative** real eigenspace of $J$. Indeed in the equal-degree case the simultaneous special-unitary tangents are precisely $(v,v,v)$ with $v$ in the positive eigenspace (identified by $U_{d,1}$): the eigenvector of $W$ at 1 is constant. Nearest-point orthogonality removes all these directions from $h$. If the squared norm of its first level is $q$, the contribution of this level to $\tau(h,h,Y)$ is $-q/2$, real. To check reality, $\operatorname{Re} C_1(v,v)=-\|v\|^2$ there and $|C_1(v,v)|\le\|v\|^2$.

The remaining levels contribute in modulus at most $\kappa(1-p^2-q)$, where $\kappa=(d-1)/(2(2d-1))<1/4$ is the level-two contraction bound (zero when absent). Thus
$$
 Gp\le |p^2-q/2|+\kappa(1-p^2-q)
 \le \max\left\{p^2+\frac{1-p^2}4,\ \left|\frac{3p^2-1}2\right|\right\}.
$$
The second inequality maximizes a convex function on $0\le q\le1-p^2$ at an endpoint. Both endpoint bounds are at most $p$ for $1/3\le p\le1$: subtracting $p$ from the first gives $(p-1)(3p-1)/4$, and $-2p\le3p^2-1\le2p$ on this interval. Therefore $G>1$ forces $p<1/3$.

## 3. Example

At $d=2$ this is a problem on unit complex 4-forms in twelve orbitals. The squared benchmark is $12/5$. At any higher diagonal optimum the squared overlap with **every** unitary image of $Y_2$ must be below $1/9$. The argument does not construct such a form or exclude the low-overlap region.
