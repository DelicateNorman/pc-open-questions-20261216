# A real projection that counts physical images

Let $P(z)=U(z)/D(z)$ where $D(z)=(z-A_1)(z-A_2)$ and $U(z)=M_1(z-A_2)+M_2(z-A_1)$. Superscript $*$ conjugates coefficients only. Define $S$ in the same way from $(B_j,N_j)$. The two complex coordinates in the doubled system are $z,q$, independent except on the physical slice $q=\bar z$. The first equation and its involute are
$$
 z-w-P^*(q)-S^*(q-\beta P(z))=0
$$
and the conjugate-coefficient equation with $q,z$ exchanged. These are the zero-shear two-plane lens equations; see [An, §2](https://arxiv.org/abs/2610.25594v1) and [Jung, Eq. (1)–(2)](https://doi.org/10.5281/zenodo.25340120) for real poles and source. Use positive real masses, $0<\beta<1$ and distinct poles on each plane.

Put $R_j=(q-\bar B_j)D(z)-\beta U(z)$. The cleared polynomial is
$$
 F=((z-w)D^*(q)-U^*(q))R_1R_2
 -D^*(q)D(z)(N_1R_2+N_2R_1).
$$
Call its involute $G$. On the physical slice no spurious root is introduced. At $D=0$, $D^*=0$, $U\ne0$ and $F=-U^*(q)\beta^2U(z)^2\ne0$. Otherwise if $R_j=0$, the other $R$ is nonzero and so is $F$. At an actual image clearance multiplies the real Jacobian determinant by the squared modulus of a nonzero denominator.

## A short independent cap argument

First assume that the four pole positions and the source are pairwise distinct. On $\mathbb P^1\times\mathbb P^1$ the bidegrees are $(5,4)$ and $(4,5)$. Their intersection number, provided there is no common component, is $5^2+4^2=41$. On $z=\infty$ the two leading coefficients are
$$
 D^*(q)(q-\bar B_1)(q-\bar B_2),\qquad
 (q-\bar w)D^*(q)^2.
$$
There is no intersection at the double infinity, by the leading monomial $z^5q^4$ of $F$. At $q=\bar A_i$, use $s=1/z$ and $r=q-\bar A_i$. The local form $s^5 F$ is a nonzero multiple of $r-M_i s$ to first order. In $s^4G$ the degree-two part is
$$
 (\bar A_i-\bar w)((D^*)'(\bar A_i))^2 (r-\beta M_i s)^2.
$$
Indeed the term containing the second-plane numerator has a factor $s D^*(q)$ and one more first-order vanishing factor. Along the smooth first branch the displayed quadratic has nonzero second-order coefficient since $\beta\ne1$. Hence the intersection length is exactly two. By involution there are two more double intersections on $q=\infty$. A common curve would meet at least one infinity fiber (some coordinate projection is nonconstant) and contradict these finite local lengths. Thus the total affine length is $41-8=33$, including any nonphysical solutions. This uses the elementary intersection formula on the product of two lines: the two fiber classes square to zero and intersect each other once.

The cap of 33 on **nondegenerate** physical images also holds without the auxiliary distinctness assumptions: any finite list persists on a common neighborhood by the real implicit function theorem, so perturb to the case above. The complex count bound is known from the mixed-volume literature; this argument is an alternative check for this profile.
