# A degree-33 test with no generic-source caveat

Use the [cleared equations](projection.md). Put $z=h-v+iv$, $q=h-v-iv$. Here $h=x+y$ and $v=y$ on the physical plane. Let $f=(F+G)/2$ and $g=(F-G)/(2i)$ in these coordinates, and define
$$
 R(h)=\operatorname{Res}_v(f,g).
$$
Both have degree nine in $v$ with constant nonzero leading coefficients $-16,16$, from $z(zq)^4$. In particular this projection does not create roots by loss of leading degree.

When $R$ is not identically zero, its root multiplicity at $h_0$ is the sum of the algebraic intersection lengths over that fiber. Here is the algebra. Over $\mathbb C[h]$, divide $f$ by its leading constant and quotient by it in the polynomial ring in $v$. The resulting free module has basis $1,v,\ldots,v^8$. Multiplication by $g$ has determinant a nonzero constant times $R$ by the product formula for resultants. Its cokernel is the quotient by both equations. In Smith form, the powers of $h-h_0$ in the invariant factors sum to the determinant order, giving the dimension of the generalized $h_0$ component. Splitting that finite algebra by the eigenvalues of multiplication by $v$ gives the sum of local lengths.

For the distinct parameters of the cap argument, $\deg R=33$. For **all** parameters, $\deg R\le33$ or $R=0$ identically, since the higher coefficients are polynomial functions of the real data that vanish on an open dense set. Any real simple root corresponds to exactly one physical image: its single preimage must be real in $(h,v)$ by conjugation; length one means a nonsingular Jacobian (the two linear terms span the cotangent space). Real roots of higher multiplicity do not necessarily give even one physical image. The number of physical images over a real value never exceeds its multiplicity.

## Consequences

* If the degree is 33 and the polynomial is squarefree, the number of real roots is exactly the number of physical images and all are regular. No recovery of the second coordinate or rejection by floating tolerances is necessary.
* Even for a singular source, a nonzero $R$ with one nonreal conjugate pair allows at most 31 distinct physical images. Count real roots **with multiplicity** for this implication.
* The existence question has an exact rational search formulation. If 32 or 33 nondegenerate physical images exist, rotate all pole and source positions, and hence all images, so those images have distinct $h$ projections (exclude finitely many directions). These inequalities and images persist, so perturb to rational real and imaginary parts, rational positive masses and rational $\beta$ with all pole positions and source pairwise distinct. There are now at least 32 distinct real values among 33 roots counted with multiplicity. The remaining unit of length must be real. To ensure simplicity, one can choose the perturbation off the discriminant of $R$: it is a polynomial in the real data, nonzero at the [verified origin example](count.py), so its zero set has empty interior. The rational parameters may also be taken with the four poles in noncollinear position. This proves that an affirmative answer is equivalent to the existence of rational data with a degree-33 projection having 33 distinct real roots. It does not supply a bound on denominators. The converse follows from the simple-root test.
* For a fixed lens, the dependence of $R$ on $(s,t)=(\Re w,\Im w)$ has total degree at most 17. Each of 18 Sylvester rows is affine in these variables. In degree 18 only the source-dependent parts would participate, but they both have $v$-degree at most eight and the leading column of that determinant is zero.

A nonzero constant normalization of $R$ independent of $h,s,t$ has no effect on the tests.
