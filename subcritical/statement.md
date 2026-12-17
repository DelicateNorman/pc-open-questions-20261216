# Can weak limits of homeomorphisms lower the elastic energy infimum in 3D when 1 < p < 2?

### Field

Nonlinear elasticity — compressible solids, singular deformations and the Lavrentiev phenomenon

### Statement

Consider the question in [1, p. 2, third remark after Theorem 1.1], in the three-dimensional homeomorphism model of [2, pp. 2–3]. Can a **strict energy gap** occur?

Choose a bounded connected open set $\Omega\subset\mathbb R^3$, $1<p<2$ and a finite positive convex function $H:(0,\infty)\to(0,\infty)$ with
$$
 H(t)\to\infty\quad(t\downarrow0),\qquad H(t)/t\to\infty\quad(t\to\infty).
$$
Extend $H$ by $+\infty$ on $t\le0$. On $W^{1,p}(\Omega;\mathbb R^3)$ set
$$
 E_p(f)=\int_\Omega (|Df|^p+H(\det Df))\,dx ,
$$
with the Frobenius norm. Let $b:\overline\Omega\to\mathbb R^3$ be a homeomorphism onto its image with $E_p(b)<\infty$, Lusin property (N) (null sets map to null sets), and $|b(\partial\Omega)|=0$ in three-dimensional volume.

Let $\mathcal H_b$ consist of all finite-energy $W^{1,p}$ maps that extend to homeomorphisms of $\overline\Omega$ onto their images, have property (N), and equal $b$ on the entire boundary. For one fixed finite $C>E_p(b)$ define
$$
 \mathcal W_C=\{u:\ \exists f_j\in\mathcal H_b,\ E_p(f_j)\le C\ \text{for every }j,\quad
 f_j\rightharpoonup u\ \text{in }W^{1,p}\}.
$$

Do some such data satisfy
$$
 \inf_{f\in\mathcal H_b} E_p(f) \ >\ \min_{u\in\mathcal W_C} E_p(u) \ ?
$$
Give one example or prove equality for all the stated data. The minimum exists by [2, Theorem 1.1]. The left infimum is unchanged by imposing the cap there, since $b$ is an admissible competitor below it. On the right one evaluates the original energy of the limit, not the infimum of limiting energies of sequences. No surface penalty is added.

### Best known result

Campbell, Doležalová and Hencl [2, 2025, Theorem 1.1 and Corollary 3.4] give weak lower semicontinuity, attainment in the larger class and weak continuity of the Jacobian there. Lower semicontinuity alone allows a strict drop. Barchiesi et al. [1, March 2026] obtain a gap for quadratic gradient growth, including a homeomorphism variant with data prescribed on a collar (§4.2), and explicitly ask about the lower powers. The inverse-variation theory [3,4] identifies a critical concentration cost for the Conti–De Lellis dipole. We found no general answer for the above subquadratic problem as of 17 December 2026 UTC.

Our attached partial result for review rules out a class of mechanisms. On bounded Lipschitz bodies with fixed image, suppose an a.e. injective target $u$ of finite $E_2$ has fixed-boundary bi-Lipschitz approximants converging weakly in $H^1$ with $E_2$ tending to $E_2(u)+2|D^s u^{-1}|$ (total singular inverse variation). Then those maps recover $E_p(u)$ for every fixed $1<p<2$. We also bound the remaining excess when the critical cost is not sharp. Under additional hypotheses the notes treat smooth changes of the target coordinates, including nonspherical dipoles. We do not assume all minimizers have these properties.

### Why it matters

A strict gap would mean that allowing weak-limit deformations lowers the predicted minimum stored energy even when creating a true empty cavity by concentration of Jacobian mass is excluded by the energy bound [1,2]. The question tests whether the obstruction from quadratic elasticity survives the change of exponent.

### How an answer can be checked

For a positive answer certify the domain, boundary map, density, exponent and cap, a weakly convergent sequence of admissible maps obeying that cap, and a lower bound on **all** admissible homeomorphisms strictly above the energy of its limit. A singular weak limit or a strict drop along just one sequence does not establish the gap. A negative answer could construct energy-matching competitors for a minimizer for every data set. Expert proof review or formal verification is needed; the linked programs check finite identities and constants.

### Sources

1. M. Barchiesi, D. Henao, C. Mora-Corral and R. Rodiac, [A Lavrentiev phenomenon in the neo-Hookean model](https://arxiv.org/pdf/2603.22873v1), 24 March 2026, especially p. 2, §2.2, §4 and Appendices A–B.
2. D. Campbell, A. Doležalová and S. Hencl, [Mission p < n − 1: Possible — Nonlinear Elasticity Beyond Conventional Limits](https://arxiv.org/pdf/2506.07543v2), 2025, (1.1)–(1.4), Theorem 1.1, §3.
3. M. Barchiesi et al., [On the lack of compactness in the axisymmetric neo-Hookean model](https://doi.org/10.1017/fms.2024.9), Forum of Mathematics, Sigma 12 (2024), Theorem 1.2 and §3.
4. M. Barchiesi et al., [A relaxation approach to the minimization of the neo-Hookean energy in 3D](https://doi.org/10.1137/23M1614547), SIAM Journal on Mathematical Analysis 56 (2024), [preprint](https://arxiv.org/pdf/2311.02952v2), §§2–4.
