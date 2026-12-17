# Reading the half-density comparison in Kurt, Chapter 4

This note supplements [the original proof](../wilson/proof.md). T. Kurt's [Ottawa thesis](https://doi.org/10.20381/ruor-19749) predates the gravitational-wave application. Use printed pages 43–46, 56–57, 62 and 65 ([scan](https://ruor.uottawa.ca/bitstreams/c8e5723d-eebd-4775-9dcb-df15356cbcb6/download), PDF pages 66–69, 79–80, 85 and 88). The repository dates it to 2007; the title page is dated December 2006.

**Two distinct conclusions.** The orthogonalized Hermite approach really does beat the symmetric orthogonalized Gaussian. But 0.0811 (final) and 0.08114 (the entry through order 8) on p. 65 are too small for the continuous RMS product here, even allowing rounding to nearest at the stated precisions. We give a reconstruction below and a [separate bound](floor.md) independent of what coefficients, phases or integration limits may have been used in that numerical search.

## Matching the spaces

For a real even Schwartz pulse $g(t)$ set $w(f)=2^{-1/4}g(f/\sqrt2)$. This is a unitary dilation, preserving the product of RMS widths. Write $T_a u(x)=u(x-a)$ and $M_b u(x)=e^{2\pi ibx}u(x)$. Fourier expansion of the Wilson condition gives
$$
\langle w,M_k T_{2j} w\rangle=\langle g,M_{k\sqrt2}T_{j\sqrt2} g\rangle=\delta_{j0}\delta_{k0}.
$$
This is orthonormality on Kurt's square lattice with $T=F=\sqrt2$ (cell area two, density one half). It is also real orthogonality of the offset-QAM atoms
$i^{m+n} M_{n/\sqrt2} T_{m/\sqrt2}g$ on the denser grid. Indeed the inner product of two such atoms is real up to the phase
$i^{d+e+(m+m')e}$, by centering the product at the midpoint of the translations; $d=m'-m,e=n'-n$. Its exponent is odd unless both differences are even, when the remaining condition is exactly the sparse one. This argument does not cover arbitrary complex pulses.

## Which normalization?

Use the constant phase in Kurt (3.15), with one period of each variable. Write $b=1/\sqrt2$ and
$$
Q(\tau,\nu)=\sum_{r=0}^1\left|\sum_{n\in\mathbb Z}g(\tau+(n+r/2)\sqrt2)
 e^{2\pi i(n+r/2)\sqrt2\nu}\right|^2 .
$$
The target in (3.8) is $Q=\sqrt2$. The shifts in (3.9)–(3.10) act inside each component by characters $e^{2\pi i\sqrt2(j\nu+k\tau)}$. Thus $2^{1/4}/\sqrt Q$ gives the required multiplier. Equivalently the Fourier series of $Q/\sqrt2$ on the $b$-square has coefficients $\langle g,M_{k\sqrt2}T_{j\sqrt2}g\rangle$: integrate in $\nu$ first to select the index difference and unfold the two translates in $\tau$. Either choice of signs is equivalent here by real even symmetry.

**A literal alternative is not orthogonal.** Equation (3.18) on p. 46 prints $0<\nu,\tau<1$. With its variables, phases and prefactor as printed, $2^{5/4}=2^{1/4}/b^2$, so the upper limit for one period should be $b$, not 1. Folding that unit square into a period multiplies the intended symbol by $N(\nu)N(\tau)$ where $N(x)=1+\mathbf1_{(0,1-b)}(x)$ on $(0,b)$, away from endpoints. Fourier uniqueness in $L^2$ then gives output $Q_{\rm out}=\sqrt2 N(\nu)^2N(\tau)^2$ almost everywhere for the literal formula, assuming positive continuous $Q$. This is nonconstant even after any overall renormalization. Below we verify strict positivity for the seeds used. The discrepancy could be notational; we do not infer what code was run.


## Reproducible interpretation of Table 4.1

Use the standard physicists' polynomials $P_0=1,P_1=2x,P_{n+1}=2xP_n-2nP_{n-1}$. Take
$$
g(t)\ \propto\ e^{-\pi t^2}\sum_{d=0}^4 a_{4d}P_{4d}(\sqrt{2\pi}\,t),\qquad
(a_0,a_4,a_8,a_{12},a_{16})=(1,-0.0015,-0.000003,-2\cdot10^{-10},-2\cdot10^{-13}).
$$
These are exactly the printed coefficients, with **unnormalized** Hermites as indicated by the $H_4$ line of (4.4) and the Fourier symmetry discussion above it. The higher displayed polynomials are not all exact Hermites: for example $P_8(0)/256=6.5625$, whereas (4.4) gives 11.67 in the parentheses. The $H_{12}$ line also has ambiguous typography. We use the actual Hermite convention rather than guessing a literal polynomial. The text on p. 62 says coefficients were recalculated when adding terms: our prefixes are controls, **not** the unreported intermediate optimizers.

Here are continuous values enclosed by [energy.py](energy.py); each entry below has absolute error below $10^{-14}$. The pulse is always orthogonalized, not just normalized.

| Last order retained | $4\pi\sigma_t\sigma_f$ | $\sigma_t\sigma_f$ |
|:--|--:|--:|
| 0 (symmetric IOTA) | 1.023598775598299 | 0.081455402439641 |
| 4 | 1.020921590484253 | 0.081242358817404 |
| 8 | 1.020374730103894 | 0.081198841051047 |
| 12 | 1.020373467051820 | 0.081198740540556 |
| 16 (full table) | 1.020373528586355 | 0.081198745437319 |

Thus even the order-12 prefix gives a constructive upper bound below 1.020373468, close to but above the original two-sided interval. The slight reversal at 16 concerns only these rounded coefficients. We do not know the cause of the discrepancy on p. 65 or the precision and discretization of the underlying optimization.

## Exact energy after normalization

In Wilson coordinates let $u$ be the unit dilation of the seed, $D_{jk}=M_k T_{2j}$ and $H=-\partial_f^2/\pi+\pi f^2$. On a unit two-torus with coordinates $\theta$ let $R,E$ have Fourier coefficients
$$
 r_{jk}=\langle u,D_{jk}u\rangle,\qquad e_{jk}=\Re\langle Hu,D_{jk}u\rangle .
$$
Here $R$ includes its constant 1. Both series are smooth; the coefficients are real and even separately in each index (conjugation and parity). We verify $R>0$ below. Interpreting a Fourier series as the corresponding sum of $D$'s is multiplicative: all phases are 1. Let $B=R^{-1/2}$ and $w=Bu$. These smooth series act on Schwartz functions, by rapid decay of their coefficients. Since $\langle u,F u\rangle=\int RF$ for any such multiplier $F$, we have $\langle w,D_{jk} w\rangle=\delta_{j0}\delta_{k0}$. The prescribed symmetries give real even $w$. The unitary $Uw(f)=\widehat w(f/2)/\sqrt2$ fixes every order $4d$ Hermite function in these coordinates. It thus fixes $u$ and preserves $R$ by rotating displacement indices. Hence $Uw=w$, so the two oscillator terms are equal and $J(w)=\langle w,H w\rangle$.


For $X=\sqrt\pi f$ and $P=-i\partial_f/\sqrt\pi$, commuting either through $B$ gives the corresponding $\partial_{\theta_i}B/(i\sqrt\pi)$ since each commutator with $D_{jk}$ multiplies it by $2\sqrt\pi j$ or $2\sqrt\pi k$. Therefore $[B,[H,B]]$ is multiplication in this algebra by $2|\nabla B|^2/\pi$. In the expectation of $2BHB=B^2H+HB^2+[B,[H,B]]$ the first two terms together give twice the real part, so only the real parts of the mixed overlaps enter: $B^2$ has real Fourier coefficients. The mixed overlaps themselves need not be real. This gives
$$
J=\int_{\mathbb T^2}\left(\frac E R +\pi\,\frac{|G|^2}{R^2}\right),\qquad
G=\frac{\nabla R}{2\pi}.
$$
All integrals on the unit torus have mass one. It would be incorrect to drop the derivative term.

For the coefficients in [energy.py](energy.py) put $x=\sqrt\pi f$. Before dividing by the common squared norm write $u=e^{-x^2/2}p(x)$; the polynomial of $Hu$ is $h=p+2xp'-p''$. Completing the square gives, with $Z$ of density $e^{-z^2}/\sqrt\pi$,
$$
e^{-\pi(j^2+k^2)}\Re
\,\mathbb E\left[q(Z+\sqrt\pi(j+ik))\,p(Z+\sqrt\pi(-j+ik))\right],
\qquad q=p\text{ or }h .
$$
The phase $e^{2\pi i jk}$ is 1. This is Gaussian integration of polynomials of degree at most 32 and uses no lattice sampling.


## Why the integration is certified

Truncate $R,E,G$ to $|j|,|k|\le5$. By the generating-function estimate in [the original proof, §§3–4](../wilson/proof.md), for $\ell=\max(|j|,|k|)\ge6$, $t=2\pi\ell^2$, any displacement entry through order 16 has modulus at most
$$
 b_\ell=\exp(-t/2+256/t)t^{16}/16!.
$$
Indeed in the generating function each successive contraction costs at most $16^2/(t p)$ at contraction number $p$; the uncontracted magnitudes grow up to degree 16, and the majorant decreases with $t$ in this range. Only five normalized Hermite coefficients are used, and $\|Hu\|\le33$. Thus $8\ell\cdot 5\cdot33\cdot 2\ell\, b_\ell$ bounds even the sum over that shell for any one of $R,E,G_1,G_2$. The ratio to the previous shell (from $\ell$ to $\ell+1$) is at most $(1+1/\ell)^{34}\exp[-\pi(2\ell+1)]<1/2$. Twice the first bound is below $\epsilon=2\cdot10^{-19}$.


The program checks that the truncated series have coefficient sums in absolute value below $q=0.19$ for $R-1$, 2 for $E$, and 0.1 for each $G_i$. This proves positivity, with $R>0.8$ even on the segment between the exact and truncated values. On this segment use $|E|<2.1$, $|G_i|<0.11$. The sum of absolute partial derivatives of the integrand is at most
$$
1/0.8+2.1/0.8^2+4\pi(0.11)^2/0.8^3+4\pi(0.11)/0.8^2<20 .
$$
Thus truncation costs at most $20\epsilon$.

To integrate the truncated rational expression on an even $M\times M$ grid, expand the two reciprocal powers through degree $K=\lfloor(M-1)/5\rfloor-2$ in $1-R$. All retained frequencies have coordinate magnitudes at most $5(K+2)<M$, hence the grid mean equals the integral of this polynomial. At every point the discarded part is bounded by
$$
q^{K+1}\left(\frac{2}{1-q}+0.02\pi\left(\frac{K+2}{1-q}+\frac{q}{(1-q)^2}\right)\right).
$$
Pay this twice, for the mean and the integral. The code evaluates the rational expression itself, not the expansion, with outward balls at $M=160$. The cosine folding uses separate sign symmetry; the derivative of a cosine is handled by the sine row and its corresponding index. [direct.py](direct.py) instead constructs the pulse on square-lattice grids and integrates the two moments by FFT. This second check is numerical only.


## Sensitivity to the printed polynomials

For [one alternate reading](variant.py), take the decimals in (4.4) with an assumed plus sign before 162.42 on the $H_{12}$ line. Relative to the standard polynomials above in the variable $x=\sqrt{2\pi}t$, make just the additions
$$
\Delta P_8=256(11.67-6.5625),\quad
\Delta P_{12}=4096(0.0625 x^2-0.001875),\quad
\Delta P_{16}=-65536(0.06640625).
$$
Use the same five coefficients. This can break Fourier symmetry. Evaluate the two terms separately by using $X^2$ or $P^2$ in place of $H$ and only the corresponding term of the gradient square. Their polynomials are $x^2p$ and $h-x^2p$. If the two corrected expectations are $a,b$, then $J=2\sqrt{ab}$. The commutator proof is unchanged.

Here the Gaussian integrals use degree at most 34. Both $X^2u$ and $P^2u$ have Hermite support through 18 and norm below 36: by raising and lowering, a bound is $(\sqrt{16\cdot15}+33+\sqrt{17\cdot18})/2$. Use at most ten even modes on each side. In the tail estimate replace 16 by 18 (including $256\to324$), 5 by 10 and 33 by 36. The shell ratio is again below $1/2$ (exponent 38 instead of 34); twice the first shell is below $10^{-16}$. The verified series bounds are at least as good as above, so a radius $3\cdot10^{-15}$ covers truncation and quadrature together for each expectation. The product of widths lies between 0.08119872859266 and 0.08119872859268. This is a sensitivity check, not a claim to recover the original implementation.
