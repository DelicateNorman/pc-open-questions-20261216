# One step of local Coulomb contact in three dimensions

[Question and sources](statement.md) · [Selected research checks](trace.jsonl)

Ballard and Iurlano's higher-dimensional question is specialized here to a flat disk on a homogeneous body facing a rigid obstacle. The following partial results are submitted for mathematical review. They leave the all-data, arbitrary-friction question open.

1. [Pressure approximation and existence](existence.md). Write $d=(\lambda+2\mu)/\mu$. We obtain existence for $f<\sqrt3\,d$ without rotational symmetry.
2. [Elastic compliance](elasticity.md). Both singular kernels persist up to the rim. The rest is compact because the flat face extends beyond the contact region.
3. [Concentration estimate](energy.md). The Fourier bound and the odd-kernel bound involve the same unknown tangential energy with opposite signs. Combining them controls the error in the normal contact condition.
4. [Radial pressures](radial.md). Angular averaging and a log-radius transform raise the sufficient range to $f<2S d$ for rotationally symmetric problems. Thin-scale annuli show sharpness for this particular pairing estimate even on weakly null sequences of dominated fields.
5. [Exact constants](constants.md) and [a manufactured solution](example.md). With $\lambda=\mu=1$, the symmetric cutoff is about $6.56532$. At $f=7$ the sign estimate fails on some dominated fields, while other data have an explicit solution with stick, slip and separation. Neither observation settles solvability for all data.

## Checks

Tested with Python 3.12.3, SymPy 1.14.0 and python-flint 0.9.0. In this directory run:

~~~sh
python -B verify.py
python -B algebra.py
python -B example.py
~~~

* [verify.py](verify.py) certifies rational comparisons with strict thresholds, and sufficient inequalities for positive defects on annuli. A failed comparison need not mean the opposite holds. The annulus check concerns the elastic kernels, not admissibility for fixed loads.
* [algebra.py](algebra.py) derives the Fourier symbol from the field equations, rejects the opposite relative phase, checks the polynomial identities used for the tail and compares against an Arb enclosure using the independent gamma integral. An early draft had the wrong sign in the relation between the two depth coefficients. The checked relation is $D=iB$ with the stated Fourier convention.
* [example.py](example.py) checks volume and traction formulas and matching derivatives of the piecewise polynomial example. It rejects reversed and doubled displacement profiles. Continuum existence and the limiting argument require the proofs, not just the finite checks.

## Literature status

We located the topic through Bo Ni's [Open Problems in Mechanics](https://generativemechanicslab.github.io/mechanics-open-problems/) index (CO01), then followed the primary sources. We checked the latest PDFs of [1,2] against the cited arXiv versions on 17 December 2026 UTC. Additional searches included HAL, Crossref, OpenAlex citation lists, DataCite, Zenodo, GitHub and Hexagon; some broad OpenAlex queries were rate limited. [4] explicitly distinguishes failure of unrestricted weak-product convergence from failure of contact existence. Its matched-interface hypothesis is not used here. [Mehennaoui, December 2026](https://doi.org/10.5281/zenodo.25303409) discusses unbounded coefficients and nonlocal laws; the present problem keeps a finite constant coefficient and the actual unknown pressure. The Commons rolling-contact problem PC-90024 concerns shakedown under a given load. No search establishes that no solution exists in the literature.
