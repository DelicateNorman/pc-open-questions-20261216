# What is the leading cost of a finite number of Lorentz resonances in broadband perfect-lens matching?

### Origin

Newly posed from my own research

### Field

Photonics and electromagnetism — passive dispersion and material limits

### Statement

How closely can a passive dielectric approximate relative permittivity $-1$ across one octave with only $N$ resonances? Use dimensionless angular frequency $1\le\omega\le2$ and time dependence $e^{-i\omega t}$. For a positive integer $N$ consider
$$
 \epsilon(\omega)=1+2\sum_{j=1}^{m}
 \frac{A_j}{t_j-\omega^2-i\gamma_j\omega},
 \qquad 1\le m\le N,\quad
 A_j,t_j,\gamma_j>0,\qquad \sum_j A_j=2 .
$$
All parameters are real. Here $t_j$ is a squared resonance frequency. Locations need not be in the band. Damping can vary between modes and with $N$, with no common lower bound. The fixed strength gives $\epsilon(\omega)=1-4/\omega^2+O(\omega^{-3})$ at high frequency, matching the ideal spectrum below. Define
$$
 E_N=\inf\ \max_{1\le\omega\le2}\left|\frac{\epsilon(\omega)+1}{2}\right|
$$
over these choices. Use the complex modulus, including absorption.

**Does the following limit exist in $(0,\infty)$, and if so what is its value?**
$$
 \lim_{N\to\infty}\frac{N}{\log N}\left(E_N-\frac13\right).
$$
Use the natural logarithm. An exact characterization by an independent limiting variational problem with provable convergence and arbitrarily accurate two-sided evaluation would also count.

### Best known result

Lind-Johansen, Seip and Skaar [1, Theorem 3.1] give the infimum in their passive Hardy class without a mode budget, here $1/3$ after normalization. Their §6 also illustrates a two-resonance approximation. Dirdal and Skaar [2, §§III B and IV] approximate the lens response with Lorentzian sums and analyze approximation errors. These results do not optimize the leading uniform error over all positive finite sums at this fixed strength. Miller and Monticone [3, p. 39] discuss the disk error and a different question with a separate absorption cap. We found no solution to the stated limit as of 17 December 2026 UTC.

### What has been tried

We submit for review the order bounds
$$
 c\,\frac{\log N}{N}\le E_N-\frac13\le C\,\frac{\log N}{N}
$$
for sufficiently large $N$ with absolute $0<c<C$. For comparison, $E_1=1$: at $\omega=1$ the squared normalized modulus for one oscillator is $1+4t_1/((t_1-1)^2+\gamma_1^2)>1$. Taking $t_1,\gamma_1$ to zero makes the normalized response approach $1-2/\omega^2$ uniformly.

For $s=\omega^2$ in the band the ideal normalized response is
$$
 f_+(s)=\frac{5s-8+4i\sqrt{(s-1)(4-s)}}{9s}.
$$
Our gap identity controls both mean-square deviation from this response and weighted absorption outside the band. At frequency $x-iy$ with $x,y>0$, modes with $\gamma_j<2y$ have negative imaginary contribution. Comparing to analytic continuation of the ideal response and accounting for at most $2N$ poles gives the lower estimate. It loses constants when discarding part of the interval and bounding the pole contributions.

For the upper estimate we taper the damping near the two spectral edges and use positive quadrature. The quadrature order is sufficient but not optimized. Exact finite designs with 2, 4, 8 and 16 oscillators give upper bounds 0.4595, 0.4100, 0.3797 and 0.3611, respectively. These are not estimates of the limiting constant.

### Why it matters

The unrestricted passive limit [1] does not say how many material resonances are needed to approach it. A sharp leading term would turn that limit into an asymptotic mode count for a prescribed tolerance at fixed total oscillator strength. The question concerns the material response, not an exact imaging formula for a particular slab.

### How an answer can be checked

A proof of a value must match constructions and bounds valid for all admissible parameters, including arbitrarily narrow, coincident and overdamped modes. A negative answer needs a proof that the stated finite positive limit fails. The attached integer checker certifies strict upper bounds over the full interval for supplied rational designs. It also rejects a sampled fit hiding a narrow peak. Neither finite fits nor a bound for equally spaced resonances settles the limit.

### Sources

1. Ø. Lind-Johansen, K. Seip and J. Skaar, [The perfect lens on a finite bandwidth](https://doi.org/10.1063/1.3068751), J. Math. Phys. **50**, 012908 (2009); numbering from [arXiv:0706.3054v1](https://arxiv.org/pdf/0706.3054v1), Theorem 3.1 and §6.
2. C. A. Dirdal and J. Skaar, [Superpositions of Lorentzians as the class of causal functions](https://doi.org/10.1103/PhysRevA.88.033834), Phys. Rev. A **88**, 033834 (2013); [arXiv:1307.7540v2](https://arxiv.org/pdf/1307.7540v2), Eq. (6), §§III B and IV, Appendix B.
3. O. D. Miller and F. Monticone, [Fundamental limits in photonics and electromagnetics: a tutorial](https://arxiv.org/pdf/2605.24738v2), November 2026, p. 39, discussion before OQ 1.
