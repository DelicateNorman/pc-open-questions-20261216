# Mode estimate on the transformed ball

Use the fields, signs and matrix $A$ in [the shape estimate](shape.md). All angular norms and integrals use probability measure $\sigma$ on $S^2$. Write $\Pi_j$ for degree $j$ projection, $\Pi_{\le j}$ for the indicated sum. Use spectral Sobolev norms with weights $(1+j(j+1))^s$ on squared coefficients.

**Claim.** For $f=\sum_{j\ge3} f_j$ with $f_j=\Pi_j f$, the distributions $T_A f_j$ in the ball are polynomials of degree at most $j-2$, mutually orthogonal in $L^2_w$ (probability density proportional to $1-|x|^2$), orthogonal to constants. For fixed $t$ and all $A$ sufficiently near $I$,
$$
 \|T_A f_j\|_{L^2_w}\ge c(1+j)^{-1}\|f_j\|_2,\qquad
 j\ge3,\quad t\ne1/(2j+3).
$$
The constant may depend on $t$ but not on $j$. At $A=I$ and $t=1/(2j+3)$ the real kernel in degree $j$ consists precisely of real parts of complex multiples of $(x_1+i x_2)^j$ on the sphere. These statements for the linearized map concern fixed-interior derivatives, not deformations that preserve exact uniformity.

## Ridge formula

For one even, degree-zero multiplier $m$ the interior layer output is
$$
 T_m f_j(x)=-\int_{S^2} Z_j''(\omega\cdot x)\, m(\omega) f_j(\omega)\,d\sigma(\omega).
$$
Here $Z_j$ is the ordinary Legendre polynomial, $Z_j(1)=1$. To check constants, use inverse Fourier factor $(2\pi)^{-3}$ and polar coordinates: the kernel is
$-(2\pi)^{-1}\int m(\omega)\delta''(\omega\cdot x)d\sigma(\omega)$
as distributions (extend the radial integral to the full line by evenness and halve it). Slicing the sphere carrying density $f_j\,dS$ at $\omega\cdot y=s$ gives $2\pi Z_j(s)f_j(\omega)$ by circular averaging, for $|s|<1$. Differentiating twice gives the formula; the endpoint distributions do not meet compact subsets of the open ball. In particular the formula also works for multipliers containing a constant.

Project the uniform measure on $S^6\subset\mathbb R^7$ to the first three coordinates. Its density is proportional to $1-|x|^2$. Since $Z_j''=3C_{j-2}^{5/2}$ (Gegenbauer notation), the ridges restricted to $S^6$ are spherical harmonics of degree $j-2$. With directions padded with zeros the addition theorem gives
$$
 \langle Z_j''(\omega\cdot x), Z_j''(\eta\cdot x)\rangle_w
 =\frac{15}{2j+1} Z_j''(\omega\cdot\eta).
$$
Indeed the dimension at degree $n=j-2$ is $(2n+5) C_n^{5/2}(1)/5$ and the normalized zonal function is $C_n^{5/2}(s)/C_n^{5/2}(1)$. Different degrees are orthogonal.

Twice using $Z_{k+1}'-Z_{k-1}'=(2k+1)Z_k$, with $Z_1'=1$, expands $Z_j''$ in $Z_k$ with coefficients $(2k+1)(j-k)(j+k+1)/2$ for $k=j-2,j-4,\ldots\ge0$. The addition theorem now on $S^2$ yields
$$
 \|T_m f_j\|_w^2=\frac{15}{2j+1}
 \sum_k \frac{(j-k)(j+k+1)}2\|\Pi_k(m f_j)\|_2^2 .
$$
All included weights are bounded below by a positive constant independent of $j$. Evenness implies that these are all the projections through $j-2$.

## What the tensor entries measure

Let $p=A^{-T}\omega$, $z=p_3$, $D=|p|^2$. After bounded changes of the vector and matrix output indices, ignoring overall signs, the symbols are
$$
 \omega_i z/D,\qquad \omega_i\omega_k(z^2/D-t)/D.
$$
Write $U=z f_j/D$ and $V=(z^2/D-t)f_j/D$. Thus the output norm dominates, up to constants independent of $j$,
$$
 \|\Pi_{\le j-1} U\|_2 + \|\Pi_{\le j} V\|_2 .
$$
To see this, for any function $q$ of parity $b\bmod 2$ with $b\ge1$,
$$
 \|\Pi_{\le b}q\|_2^2
 \le 3\sum_i\|\Pi_{\le b-1}(\omega_i q)\|_2^2 .
$$
Degrees above $b$ do not contribute, those through $b-2$ survive in full, and the retained fraction for degree $b$ is $b/(2b+1)$. Indeed for a solid harmonic $H_b$, the lower part of $x_i H_b$ on the sphere is $\partial_i H_b/(2b+1)$, by subtracting $|x|^2$ times this expression to make the product harmonic. Summing the squared derivatives gives $(b^2+b(b+1))\|H_b\|_2^2$ by radial differentiation and spherical integration by parts. Cross terms vanish after summing, since $\sum\omega_i^2=1$ and only the highest input loses any components. Apply this inequality once for $U$ and twice for $V$. Conversely zero of both projected norms forces zero output by degree counting.

## Uniformity in the input degree

At $A=I$ use the orthonormal complex harmonics of azimuthal order $m$. The usual associated Legendre recurrence for multiplication by $s=\omega_3$ has squared lowering and raising coefficients
$$
 a_m^2=\frac{j^2-m^2}{(2j-1)(2j+1)},\qquad
 b_m^2=\frac{(j+1)^2-m^2}{(2j+1)(2j+3)} .
$$
The two projections control respectively the lowering component and the degree $j$ diagonal coefficient $a_m^2+b_m^2-t$. Since
$b_m^2=1/(2j+3)+(2j-1)a_m^2/(2j+3)$,
they control $|1/(2j+3)-t|$ times the input norm (use $a_m^2\le a_m\le1$ with nonnegative roots). At equality only $m=\pm j$ can survive; both do, since there is no lowering then. For fixed nonzero $t$ away from its one possible exceptional degree, the gap has a positive infimum. The projected operators change in norm by $O_t(\|A-I\|)$ simply by the sup norm of the multiplier change. This proves even a constant bound in that case.

For $t=0$, pair $V$ with $f_j$ itself. The pairing is at least $c\|z f_j\|_2^2\ge c'\|f_j\|_2^2/(2j+3)$ by rotating the polar axis to the direction of $z$ as a linear form, and using the same raising coefficient. Since $f_j$ is retained by $\Pi_{\le j}$ this proves the stated weaker bound, including at perturbed matrices. This completes the mode estimate.
