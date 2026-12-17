# What is the sharp supercritical Hardy coupling for spinless fermions in three dimensions?

### Field

Mathematical physics — stability of quantum matter, many-body inequalities

### Statement

Determine the three-dimensional supercritical limit left open by F. L. A. Visconti [1, Theorem 1, Eq. (8) and comment (b)].

Fix $0<a<2$ and put $b=3+a=2s$. For $N\ge2$ consider complex scalar wave functions $\Psi\in H^s((\mathbb R^3)^N)$ of norm one, antisymmetric under every particle exchange, with **no spin variables**. Define
$$
 K_N(\Psi)=\sum_{i=1}^N\int |p_i|^b|\widehat\Psi(P)|^2\,dP,\qquad
 V_N(\Psi)=\sum_{1\le i<j\le N}\int\frac{|\Psi(X)|^2}{|x_i-x_j|^b}\,dX .
$$
Here $X=(x_1,\ldots,x_N)$, $P=(p_1,\ldots,p_N)$ and the Fourier transform is unitary with phase $e^{-iP\cdot X}$. Each unordered pair is counted once; there is no kinetic prefactor. Determine the function
$$
 A(a)=\lim_{N\to\infty}\kappa_N(a),\qquad
 \kappa_N(a)=\inf_\Psi K_N(\Psi)/V_N(\Psi).
$$
Equivalently, find the largest $g$ for which $K_N-gV_N\ge0$ for every $N$ and every admissible state. The exponent is fixed as $N$ grows. An exact formula or a characterization with provably converging upper and lower evaluations would answer the question. Restating the infimum over particle numbers would not.

### Best known result

Visconti [1, 9 December 2026] proves monotonicity in $N$ and a positive uniform lower bound, hence existence of $A(a)>0$, and explicitly leaves its value open. The critical logarithmic law in [1, Eq. (7)] concerns $a=0$. The two-dimensional result [2] is also critical. We found no determination of this three-dimensional supercritical function as of 17 December 2026 UTC.

For comparison, the odd relative-coordinate Hardy inequality gives the exact two-particle value $P(a)$, and a filled Fermi ball gives the many-particle upper bound $F(a)$:
$$
 P(a)=2^{4+a}\left(\frac{\Gamma(2+a/4)}{\Gamma(1/2-a/4)}\right)^2,\qquad
 F(a)=\frac{a(3+a)(4+a)\sqrt\pi}{4}\frac{\Gamma((3+a)/2)}{\Gamma(1-a/2)}.
$$
Our attached partial results for review derive both expressions, optimize over homogeneous momentum occupations, and use correlated two-particle switches in orthogonal packets to obtain $A(a)<F(a)$ throughout the interval. The comparison also gives $A(a)<P(a)$ for $0<a\le0.74854896$, including a small interval where the gas alone no longer beats the pair. We have no matching many-body lower bound. In particular, at fourth order ($a=1$), $F=5$ and $P=25/8$; whether the latter is sharp uniformly in $N$ is not decided by this comparison.

### Why it matters

The coupling separates nonnegative energy from collapse: a negative expectation at any finite particle number scales to minus infinity under compression. The supercritical regime tests how much stability comes from pairwise antisymmetry and how much the sharp threshold changes when many particles correlate [1].

### How an answer can be checked

For a proposed value, prove the lower form inequality for **all** antisymmetric states and all particle numbers, then give states with quotient converging to that value. A fixed finite cluster approaching it would also suffice for the upper bound. Certified brackets should include a proof that their width goes to zero. A single finite-particle trial can disprove a proposed lower bound. Symmetry, form domains, cutoff errors and the passage from a finite or homogeneous model to the whole space require proof. The supplied interval checker verifies explicit upper-bound improvements only; it does not test general optimality.

### Sources

1. F. L. A. Visconti, [Critical fermionic Hardy inequalities](https://arxiv.org/pdf/2612.15229v1), 9 December 2026. Eqs. (3), (4), (6), Theorem 1, comment (b) after (8), Eq. (9) and §6.
2. M. R. Schulz, [Sharp constant in 2D critical fermionic Hardy inequality](https://arxiv.org/pdf/2611.34845v1), 25 November 2026. Background on the critical case.
