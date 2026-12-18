# Finite-degree Gaussian approximation

Use the normalized trace and Hilbert–Schmidt space of [fold.md](fold.md). Write $X_m^a(t)=2 J^a_{\lfloor mt\rfloor}/\sqrt m$ for $0\le t\le1$, $a=x,y,z$. The commuting limit variables $B^a(t)$ are the coordinates of standard three-dimensional Brownian motion started at zero. All statements in this note concern **fixed** degrees. We give the details because a limit of moments of the dressed metric by itself would not justify inversion.

## Polynomial vectors

A cylinder polynomial $p$ uses finitely many times; let $p_m$ denote any fixed word-order realization in the $X_m$. For every fixed ordered product, including adjoints, traces converge to the Gaussian expectations. Expand in site indices. A singleton index kills a term by tracelessness. In degree $2r$ the leading assignments partition into pairs of equal sites with different sites for different pairs: after normalization they contribute the Wick sum with covariance $\delta_{ab}\min(t,u)$, since the normalized trace of two Pauli matrices is $\delta_{ab}$. Requiring distinct pair sites costs $O_r(1/m)$: drop the distinctness condition and bound repeated-site choices by $O_r(m^{r-1})$. The other nonzero assignments have at most $r-1$ different sites. Odd degrees give $O_r(m^{-1/2})$ in degree $2r+1$ (including constants depending on the word). All estimates are uniform in the time labels. Thus all fixed finite Schatten norms of polynomial vectors stay bounded, using higher even moments. The same calculations apply to finite products of normalized discrete time sums, with the limit given by the corresponding integrals: after pairing, the covariance functions are continuous and the floor errors uniform. They also apply after Haar-averaging any words over simultaneous rotations, by bounded-degree multilinearity.

Call vectors $v_m$ approximable by a Gaussian variable $v$ if for every $\epsilon>0$ some cylinder polynomial $p$ gives
$$
 \|v-p\|_{L^2}<\epsilon,\qquad \limsup_m\|v_m-p_m\|_{2,\tau_m}<\epsilon .
$$
This relation preserves inner products between approximable sequences by Cauchy–Schwarz. It includes the integrated polynomial vectors above: approximate the limiting time integrals by fixed Riemann sums; the squared error converges to the corresponding Gaussian squared error by expanding the mixed products. Use invariant polynomials and averaged realizations when working in the invariant subspace.

## Sector truncations

Set $\delta=\lambda_m/m^2$ with $\lambda_m\to\lambda\ge0$. Keep the terms of **total** degree at most $K$ in (1). Write $H_m$ for the resulting positive operator, either on all matrices after folding or compressed to the invariant subspace. It is at least the identity. Define
$$
 Z_n(B)=\tfrac12\int_0^1 (|B(u)|^2-(n\cdot B(u))^2)\,du,\qquad
 E_K(x)=\sum_{k=0}^K x^k/k! .
$$
With lowering axis the unit vector $n$, the uncompressed $H_m$ applied to $p_m$ is approximable by $h p$, where $h=E_K(\lambda Z_n)$. Indeed each squared lowering contributes $m/4$ times a transverse square, each gap sum contributes a factor $m$, and the two half-chain lists give the factor two (the single missing endpoint vanishes at each fixed degree). In the commuting limit the adjoint order no longer matters. For the compressed operator and invariant $p$, use $h=\int_{S^2} E_K(\lambda Z_n)\,d\nu(n)$ by averaging, with $\nu$ uniform probability on the sphere.

We will also use a centered variant on a block of $m$ sites. In each list take all $m$ prefixes and subtract their arithmetic mean from each. This is orthogonal projection in the gap index. All the arguments above apply with $B$ replaced by $B-\int_0^1 B$, since the centering just introduces additional normalized sums. We work uncompressed for this variant.

## Inverses at fixed truncation

Cylinder polynomials are dense in each finite $L^p$ of Brownian law. One proof is to approximate first by functions of finitely many rational times (the increasing finite sigma fields generate the path sigma field). In finite Gaussian dimension, a dual $L^q$ function annihilating all polynomials has identically zero Laplace transform by Hölder and the entire power series, so is zero by Fourier uniqueness. Averaging over rotations contracts these norms and preserves cylinder polynomials. In particular the invariant versions are dense among invariant functions.

If $v_m$ is approximable by $v$, then $H_m^{-1} v_m$ is approximable by $v/h$. Indeed first consider an input cylinder polynomial $p_m$. Choose a cylinder polynomial $q$ approaching $p/h$ in $L^4$, so $\|p-hq\|_2$ is small since $h\in L^4$ and $h\ge1$. Use
$$
 \|H_m^{-1}p_m-q_m\|_2\le\|p_m-H_m q_m\|_2
 \longrightarrow \|p-hq\|_2
$$
where the arrow refers to the norm on the right. Extend to approximable inputs using the common contraction bound. No density of polynomials in the law of $h$ itself is required. In particular any fixed product of these inverse contractions for different axes can be applied successively. Continuous functions of self-adjoint, uniformly bounded such operators pass to the corresponding pointwise functions by uniform polynomial approximation on a common compact spectral interval. The same applies recursively to sums, products and continuous functional calculus of bounded operators whenever the argument of the latter is self-adjoint. This last assertion will only be used with a fixed positive regularizer.
