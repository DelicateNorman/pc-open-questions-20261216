# Where the critical cost goes

We give a tensor version to check the effect of changing the shape of a defect. Take the saturated case of [the concentration theorem](concentration.md). Put $\lambda=|D^s w|$, $\sigma=dD^s w/d\lambda$. Matrix derivatives have output index first. For $f:\Omega\to Y$ define
$$
 M_f=f_\#(Df\,Df^T\,dx),
$$
a positive semidefinite matrix measure on $\overline Y$; the pushforward integrates the density over preimages. Then
$$
 M_{u_j}\ \stackrel{*}{\rightharpoonup}\ M_u+(I-\sigma^T\sigma)\lambda.       \tag{2}
$$
In particular a unit inverse jump across a smooth surface, with unit normal $n$, contributes exactly its tangent projector $I-nn^T$ per unit area, not an isotropic matrix.

## Proof

Extract any weak-* limit $M$ on the compact closure, using bounded trace. We have $M\ge M_u$: test on any fixed vector with any nonnegative continuous weight, and apply weak lower semicontinuity to the corresponding rows of $Du_j$ multiplied by the square root of the weight evaluated at $u_j$. Those products converge weakly in $L^2$ by boundedness of the factors and convergence in measure. Moreover $M_u$ is absolutely continuous with respect to volume by $J_u>0$ and the area formula. The trace of $M-M_u$ has total mass $2\lambda(Y)$ by saturation and convergence of the volumetric integrals.

For every constant positive-determinant matrix $C$ apply the elementary cofactor inequality of that proof to $C Du_j$. Push forward by $u_j$ and use the inverse chain rule. With $:$ denoting the Frobenius pairing,
$$
 (C^TC): M_{u_j}+(\det C)^{2/3}\nu_j
 \ \ge\ 2|Dw_j\,\operatorname{adj} C|,\qquad
 \nu_j=(u_j)_\#(J_{u_j}^{2/3}\,dx).
$$
This uses $\operatorname{adj}(C Du_j)=(\operatorname{adj} Du_j)\operatorname{adj} C$. For Borel $A$,
$\nu_j(A)\le|\Omega|^{1/3}|A\cap Y|^{2/3}$ by Hölder and change of variables. Thus any weak-* limit of the $\nu_j$ is absolutely continuous (first use relatively open sets, then outer regularity). By lower semicontinuity of variation of the matrix measures on the open target, the limiting inequality on a volume-null carrier of $\lambda$ is
$$
 (C^T C): M\ \ge\ 2|\sigma\operatorname{adj} C|\,\lambda .
$$
At $I$ this uses the entire available excess trace, as $|\sigma|=1$ almost everywhere for $\lambda$. Thus $M-M_u=T\lambda$ with $\operatorname{tr}T=2$, with nothing left even on the boundary. Indeed a positive semidefinite measure is controlled by its trace.

By a countable dense family and continuity the inequalities for $T$ hold simultaneously for all such $C$, $\lambda$-a.e. The two sides agree at $I$. Differentiate with $C=I+sB$ at zero, from both signs. Since the derivative of the adjugate is $(\operatorname{tr}B)I-B$, this gives
$$
 2 B:T=2\big(\operatorname{tr}B-(\sigma^T\sigma):B\big).
$$
This determines $T$ and proves (2) independently of the extraction.

## Changing coordinates in the deformed body

Let $\Phi$ be a smooth orientation-preserving bi-Lipschitz change of the deformed coordinates extending to the closure, and suppose
$$
 H(at)\le C_K(1+H(t))\quad (a\in K,\ t>0)
$$
for every compact interval $K\subset(0,\infty)$. This holds for sums of positive and negative powers and is only needed here for changing volume. Then $\Phi\circ u_j\to\Phi\circ u$ strongly in $W^{1,p}$ for $1<p<2$. Also $H(J_{\Phi\circ u_j})\to H(J_{\Phi\circ u})$ in $L^1$ by convergence in measure, the displayed condition and uniform integrability from the concentration theorem. Hence $E_p$ is recovered, with the new boundary values. At exponent two there is instead the defect
$$
 \lim_j E_2(\Phi\circ u_j)-E_2(\Phi\circ u)
 =\int (D\Phi^T D\Phi):(I-\sigma^T\sigma)\,d\lambda ,
$$
by the chain rule and (2). The convergence of gradients at exponent two is weak by boundedness and convergence in measure.

The same proof works for a fixed bi-Lipschitz change smooth off a closed set of zero volume and zero $\lambda$ measure, with positive determinant a.e. Indeed neither the maps nor their limit hit the exceptional set on positive reference volume. The bounded derivative factors converge in measure after composition. For the measure limit, approximate away from a small neighborhood of the exceptional set and use the trace bound there, or use the bounded a.e.-continuous test theorem on the positive scalar measures obtained by polarization. We use this version for [a collar reparametrization](bubble.md).
