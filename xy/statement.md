# Does a strictly uniform magnetic field destroy the overlap with a zero-field XY gauge glass in dimensions three and four?

### Field

Statistical physics — disordered magnets, spin glasses and magnetic-field chaos

### Statement

Prove or disprove the strict uniform-field counterpart of Corollary 2 proposed in [1, §III, Eq. (46)].

For $d\in\{3,4\}$ take the torus $(\mathbb Z/L\mathbb Z)^d$ with $L\ge3$ and $N=L^d$. Orient each nearest-neighbor bond once. Draw its phase $A_{xy}$ independently and uniformly modulo $2\pi$, with $A_{yx}=-A_{xy}$. For angle spins use
$$
 H_{A,h}(\theta)=-\sum_{\langle xy\rangle}\cos(\theta_x-\theta_y-A_{xy})-h\sum_x\cos\theta_x.
$$
The field is exactly the same vector at every site. At fixed $0<\beta<\infty$, conditional on the same $A$, draw $\theta$ and $\psi$ independently with Gibbs densities proportional to $e^{-\beta H_{A,h}}$ and $e^{-\beta H_{A,0}}$ respectively against product uniform angle measure. Put
$$
 Q_L=\frac1N\sum_x e^{i(\theta_x-\psi_x)} .
$$
For every fixed $h>0$, must
$$
 \lim_{L\to\infty}\mathbb E |Q_L|^2=0
$$
hold in both dimensions three and four? The expectation includes the two separately normalized thermal draws and the disorder. No assumption that a spin-glass phase exists is made.

### Best known result

Okuyama, Ohzeki and Nishimori [1] prove decay with **independent Rayleigh amplitudes** in a common direction. They explicitly leave constant amplitude open; see also [4]. Pei [2, December 2026] obtains a result for a uniform field plus independent Gaussian noise of any fixed positive strength, and other field laws with a Gaussian component after rotational averaging. A strictly uniform field has no such component [2, Remark 1.8 and §7]. We found no resolution for general fixed $h>0$ in dimensions three and four as of 17 December 2026 UTC.

**Remark (settled low dimensions).** For $d=1,2$ the McBryan–Spencer complex translation [5] applied to the zero-field replica gives decay of its two-point function uniformly in the bonds. Conditional independence and the unit bound on the field-replica correlation then imply $\mathbb E|Q_L|^2\to0$ by averaging over pairs. See the low-dimensional note in Materials. These cases are outside the question.

Our attached partial result for review, specialized to $d=3,4$ with the **strictly uniform** field, is
$$
 T_L=\frac1N\sum_x i\sin(\theta_x)e^{-i\psi_x},\qquad
 \lim_{L\to\infty}\mathbb E|T_L|^2=0,\qquad
 \limsup_{L\to\infty}\mathbb E|Q_L|^2\le\frac7{16}(\beta h)^4 .
$$
Here $T_L$ projects the field replica perpendicular to the field before forming the overlap. The proof uses angular integration by parts, a spin twist as in [1,3], a variance argument across scales in dimension four, and a second angular harmonic estimate. The full squared overlap thus vanishes in the ordered limit $h\downarrow0$ **after** the thermodynamic limsup. This does not settle its decay at a fixed nonzero field.

### Why it matters

If spin-glass order survives both with and without a field, vanishing of this overlap would imply a loss of correlation between their equilibrium configurations. A uniform experimental field is different from a field with site-dependent amplitudes [1,4]. Overlap decay alone does not prove or disprove the existence of an ordered phase.

### How an answer can be checked

Prove the limit in both dimensions for every allowed $d,\beta,h$, or exhibit fixed parameters and a subsequence with a strictly positive lower bound on the averaged squared overlap. A rigorous argument must preserve the common bonds, the two Gibbs normalizations and the order of limits. Neither symmetry forcing the first moment to vanish nor a bound that deteriorates as added noise goes to zero suffices. Numerical simulations can test finite-size predictions but a thermodynamic conclusion needs analytic or validated uniform estimates.

### Sources

1. M. Okuyama, M. Ohzeki and H. Nishimori, [Spin-glass order in a field requires magnetic-field chaos in XY gauge glasses for $d\le4$](https://arxiv.org/pdf/2611.14109v1), November 2026, Corollary 2, §III p. 8 and Appendix A.
2. Y. R. Pei, [Zero-temperature and noisy-field magnetic-field chaos in XY gauge glasses for d ≤ 4](https://doi.org/10.5281/zenodo.24994929), 9 December 2026, Theorems 1.6–1.7, Proposition 5.2 and §7.
3. P. Dario, M. Harel and R. Peled, [Quantitative disorder effects in low-dimensional spin systems](https://doi.org/10.1007/s00220-024-05081-9), 2024; [preprint](https://arxiv.org/pdf/2101.01711v3), §8.
4. H. Nishimori, [Physical interpretation of spin-glass models with correlated disorder](https://arxiv.org/pdf/2611.16765v1), November 2026, §VI.
5. O. A. McBryan and T. Spencer, [On the decay of correlations in SO(n)-symmetric ferromagnets](https://doi.org/10.1007/BF01609854), 1977.
