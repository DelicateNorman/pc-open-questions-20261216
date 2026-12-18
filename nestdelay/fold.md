# Folding the dressed singlet metric

We use the ideal Bragg-chain metric of [Giovine-López et al., Theorem 4 and (20), (37), (40)](https://arxiv.org/abs/2612.08708v1), with phase a multiple of $2\pi$. Write $2m$ for the number of atoms, $m$ for the excitation number and $\delta=\gamma\tau$ for the delay parameter of **one spacing**. This is a projection probability, not a claim about dynamical convergence or partial trapping.

Let $D$ be the spin-zero subspace of $2m$ spins $1/2$ and $\Omega$ the normalized product of singlets on $(i,2m+1-i)$ for $1\le i\le m$. Work in excitation basis, with $s^-=s^x-i s^y$ the lowering matrix of amplitude one; $s^a$ are Pauli matrices divided by two. Write $L_r=\sum_{i=1}^r s^-_i$. On $D$ define the positive metric $G$ by
$$
 \langle\xi,G\xi\rangle
 =\sum_{k\ge0}\frac{\delta^k}{k!}
 \sum_{r_1,\ldots,r_k=1}^{2m-1}
 \|L_{r_1}\cdots L_{r_k}\xi\|^2. \tag{1}
$$
The zero term is the ordinary norm squared; terms vanish for $k>m$.

To see the normalization, write an atomic state as a square-free polynomial in commuting excitation markers with orthonormal square-free monomials. Replace marker $x_i$ by $x_i+\sqrt{\delta}\sum_{r\ge i}^{2m-1} b_r$. Photon monomials $b^\nu$ are orthogonal with squared norm $\prod_r\nu_r!$. A pair $i<j$ represented by $x_i-x_j$ now has photon amplitude $\sqrt{\delta}$ on the gaps $i,\ldots,j-1$. The overlap of two dressed pairs is the ordinary dot product of their signed endpoints plus $\delta$ times the length of their common interval in spacings. Products on disjoint pairs have the permanent overlaps of the paper: one may give the atomic variables the same factorial norm since no repeated atomic variable occurs within any product. Noncrossing perfect pairings span $D$ by the valence-bond basis theorem. Taylor expansion in the photon markers gives (1) since the atomic derivatives are the lowering operators; the multinomial coefficients account for ordered repeated $r$.

Call this dressing map $V$. It has identity vacuum component, so $V^*V=G\ge I$ and $V^*\Omega_{\rm vacuum}=\Omega$. The squared projection onto its image therefore is
$$
 F_m(\delta)=\langle\Omega,G^{-1}\Omega\rangle
 =\sup_{\xi\in D\setminus\{0\}}\frac{|\langle\Omega,\xi\rangle|^2}{\langle\xi,G\xi\rangle}.
 \tag{2}
$$
Here $G$ is an operator for the ordinary atomic inner product, not the matrix in the nonorthogonal pairing basis.

## Two actions on one half-chain

Let $\tau_m$ be the normalized trace on $m$ spins. Reverse the right half. Under $T\mapsto(T\otimes I)\Omega$, the space of matrices with Hilbert–Schmidt inner product $\tau_m(T^\dagger U)$ is isometric to the full spin space, $I$ maps to $\Omega$, and $D$ corresponds to matrices invariant under simultaneous spin conjugation. The orthogonal projection onto them is Haar averaging over rotations. These facts follow from the maximally mixed left marginal of $\Omega$ and its invariance under common rotations.

For $1\le j\le m$ let $\mathbf J_j$ be the three components of the left prefix spin and $J_j^-=J_j^x-iJ_j^y$. The prefixes in (1) become two lists of commuting operations:
$$
 T\mapsto J_j^-T\quad(1\le j\le m),
 \qquad T\mapsto T J_j^-\quad(1\le j<m).
$$
Indeed on a singlet the total lowering annihilates, and all lowerings commute, so **even inside a product** each prefix past the middle can be replaced by minus its complementary suffix. Acting on the right singlet partners then contributes a second minus sign by the singlet identity. We can now extend the resulting quadratic form to all matrices; it agrees with (1) on the invariant subspace only. Its compression, not the unrestricted operator, is inverted in (2).

For a left list product $A$ and right list product $B$, the norm squared of $ATB$ contributes the operator $T\mapsto A^\dagger A T B B^\dagger$. The reversed order on the right matters. Summing over all left/right words replaces $1/k!$ by $1/(p!q!)$ for $p+q=k$, because the actions commute. Thus the extended operator factors as left and right multiplication by positive matrices. The central prefix is included only once.
