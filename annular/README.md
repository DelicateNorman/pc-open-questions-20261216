# Annular gravity waves

* [Open problem and sources](statement.md)
* [Conditional bounds on a return to criticality](return.md) and [certification over the depth range](cells.md)
* [Research excerpts](trace.jsonl)

The conjecture is Wang's. The conditional bounds are supplied for review. The formulas apply to the log radius in the conformal angle, not to the radial displacement in physical angle. They do not prove that such waves exist or that they are excluded.

## Conventions and status

We take the interior cutoff formulation of [1], Theorem 5.8. The two constraint minima on the starting circle are $\gamma$ and $R_0c_0$, since $h=e^{\gamma(1+p)}-1$. Thus we make the second restriction explicit: merely requiring $\delta<\gamma$ need not suffice. For example $\gamma=0.3,\ c_0=0.1,\ \delta=0.2$ would exclude that circle. The orientation via the interior sign agrees with [1], Proposition 5.5. For the question quantified over cutoffs, endpoint conventions make no difference: a component obtained by closing in the ambient parameter interval times the Hölder space at positive cutoff $\delta$ is contained in the corresponding interior component at every sufficiently small $\delta'<\delta$. Both constraint minima are continuous; the larger-cutoff closure lies inside the smaller open set and its relative closure of noncircular solutions. Connectedness and the common starting point give the inclusion. Conversely, relative closure gives a subset of ambient closure.

As of 17 December 2026 UTC we checked the title, arXiv versions, related author papers, OpenAlex citations, DataCite, Crossref, Zenodo, GitHub, Hexagon and the Commons problem and issue lists. The Open Lemma catalog entry labels the conjecture open; this is not evidence independent of the original paper. In [3], $k=1$ and zero forcing and relative vorticity give $\alpha_1=\alpha_c$ but the lower bound of Theorem 4.19(iii) is $\alpha_0=\alpha_\circ$. No search can establish absence of other work.

## Reproduce

From this directory using Python 3.12.3:

~~~sh
python rational.py
python -m pip install python-flint==0.9.0 numpy==2.5.5
python verify.py
python controls.py
~~~

The rational comparison needs only the standard library. The Arb check should certify three bounds over 128 cells and reject three tighter targets. The separate rational inequalities use 200 cells. The controls use explicit conformal maps, including a circle and a case with negative first coefficient, and scalar tests on both sides of the flux threshold. These diagnostic maps are not asserted to satisfy Bernoulli's equation. The diagnostic tests are floating point, not part of the proof. Run without Python optimization so their assertions are active.
