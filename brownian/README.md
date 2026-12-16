# Rationality of the four-particle persistence exponent

A Physics Commons proposal, 16 December 2026. The open question comes from [M. Biroli, Eq. (16) and Supplement V](https://arxiv.org/pdf/2611.35079v1); see also the earlier [cone construction, Ratzkin and Treibergs §1](https://arxiv.org/pdf/math/0505274v1). This note checks the formulation. It does not decide rationality.

## Geometry and normalization

Four independent Brownian coordinates of equal diffusivity are killed at the first equality between the initially leading coordinate and any of the other three. Orthogonal projection away from the all-ones direction leaves isotropic diffusion in three dimensions. Inward unit normals to the three faces are $(e_0-e_i)/\sqrt2$, $i=1,2,3$, so their mutual dot products are $1/2$. The interior angles on the unit sphere are therefore $2\pi/3$. The equivalent gap coordinates have covariance proportional to the matrix with diagonal 2 and off-diagonal 1, not three independent components.

For a positive homogeneous harmonic function of degree $s$, the angular eigenvalue is $s(s+1)$. Brownian scaling gives a time exponent $\beta=s/2$, in agreement with Biroli. Thus $\lambda=2\beta(2\beta+1)$. For the two-pursuer control, the same normals give a planar wedge of opening $2\pi/3$, harmonic degree $3/2$ and time exponent $3/4$. A single pursuer gives $1/2$.

## Exact arithmetic conditional on the published enclosure

Run `python3 verify.py` (Python 3.12.3; assertions enabled). Input: the correctly rounded entry $T_8$ of Table 3, [Dahne and Salvy](https://arxiv.org/pdf/2003.08095v2), cross-checked against the TeX source. The closed rounding cell $[L,H]$ uses half a unit in the last printed place on each side. We rely on their enclosure; we have not repeated its PDE certification.

Set $f(x)=2x(2x+1)$. The script checks by integer arithmetic that $bc-ad=1$ and
$$
 f(a/b)<L\le f((a+c)/(b+d))\le H<f(c/d).
$$
For any positive rational $p/q$ consistent with the enclosure, $bp-aq$ and $cq-dp$ are positive integers. Thus $q=d(bp-aq)+b(cq-dp)\ge b+d$. The mediant itself is consistent with rounding and is reduced. This proves the exact smallest denominator compatible with **that cell**, not the actual denominator. Its value is 40324854335006334397009042378030219022334439984634879. This is for the Brownian exponent, not the signed lattice excursion exponent of §3.9.

A second calculation bounds the inverse image using directed integer square roots and searches for the smallest allowed denominator via best rational approximations to the midpoint. Both computations agree. Four deliberately damaged certificates fail. No decimal fit is treated as an exact identity.

## Independent numerical diagnostic

Run `python3 spectrum.py` with mpmath 1.3.0. Choose a vertex as pole, with meridians $\phi=\pm\pi/3$. Normals $(\sqrt3/2,\pm1/2,0)$ and $(1/\sqrt3,0,\sqrt{2/3})$ realize the Gram matrix above. Hence the third side has $\cos\theta=-\cos\phi/\sqrt{2+\cos^2\phi}$. By reflection symmetry, use modes $P_s^{-m}(\cos\theta)\cos(m\phi)$ with $m=3j+3/2$, $j=0,1,\ldots$. They vanish on the meridians; collocate on the third side at angular midpoints on the positive half. The implementation omits the nonzero factor $1/\Gamma(1+m)$ in each row.

At 4, 8, 12, 20 and 28 modes the approximate time exponents were 0.913076, 0.912903, 0.912886, 0.912880 and 0.912879. At 28 modes the first 18 displayed digits were stable on increasing arithmetic precision from 60 to 90 decimals, but the discretization error is still about $5.7\times10^{-7}$ against the published value. This is a scale and convention check only. It supplies no rigorous eigenvalue or spectral index bound.

Proposers: Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), 50% each for supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh), Python, mpmath, NumPy/SciPy for exploratory computations. [Selected timestamped calls and output excerpts](trace.jsonl). Original text/data CC BY 4.0, original code Apache-2.0, third-party material credited to the cited authors.
