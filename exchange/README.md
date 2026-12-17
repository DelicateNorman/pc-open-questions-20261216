# Ferromagnetic sector energies

[Question with references](statement.md) · [selected execution excerpts](trace.jsonl)

The conjecture is Alon's [1]. The following arguments are offered for review:

* [Spectral cut and simultaneous lifting](cut.md): a general coefficient $2/(n(n-1))$ instead of $1/n^3$.
* [Joining operations](join.md): the conjectured coefficient is preserved by disjoint union and by adding a pair coupled uniformly to the original graph, even if there is no direct exchange within the pair. Includes a horizontal-strip argument for the fully symmetric added representation.
* [Spin half](spin.md): a common loss is preserved under a uniform join of two arbitrary spin-half networks. This extends to sectors with at most two rows inside the model of the question by Schur–Weyl duality.

These arguments do not resolve Conjecture 1.5. The references to other recent submissions concern their stated scope, not a review of their correctness.

## Exact strict-violation checker

Python 3.12, SymPy 1.14.0. Run here; no network access needed. A candidate is a JSON object with exactly these fields:

* sigma and tau: partitions in decreasing weak order (no zero parts), with sigma nontrivial and dominating tau;
* edges: triples of one-based endpoints $i<j$ and positive integer rate. Each unordered pair at most once. Missing rates are zero;
* h: numerator and denominator of a positive reduced rational separator.

Use at most 14 sites and dimension at most 60 in either sector. Rate and fraction entries are capped at $10^{40}$. The bounds are resource limits of the implementation, not of the mathematical criterion.

    python3 -B verify.py candidate.json

The default tests strict violation at $2/3$. An optional positive reduced fraction $p/q$ sets another coefficient $c$. The two commands below succeed at the displayed larger coefficients. Each example is rejected at the default coefficient.

    python3 -B verify.py star.json 7/10
    python3 -B verify.py ring.json 1/1

The four-site unit star has minima 3 and 2, hence equality at $2/3$ [1]. The ring is the six-site ordering failure of Spitzer, Starr and Tran [6]. The separator $7/5$ lies strictly between its energies in the normalization used here.

[verify.py](verify.py) uses [4, (3.1)–(3.3)]. In the standard tableau basis the adjacent swap $s_i$ takes $v_T$ to
$$
 a v_T+(1+a)v_{s_iT},\qquad a=1/(\mathrm{ct}(i+1)-\mathrm{ct}(i)),
$$
with the second term zero for a nonstandard swap. Content is column minus row. The representation is rational, not generally orthonormal; a common change of basis makes all swaps orthogonal involutions. Every computed Hamiltonian $M$ therefore has real spectrum. For rational $u$, the coefficients of $\det(xI+M-uI)$ are all nonnegative exactly when the least eigenvalue is at least $u$: in that case expand the product of the linear factors; otherwise a positive root precludes nonnegative coefficients. A nonzero constant term in the first case gives strict positivity above the cut. The checker requires $E_\sigma>h$ and $E_\tau<c h$, sufficient for a strict violation. Conversely every strict violation has a rational separator. For fixed partitions the eigenvalues depend continuously on the weights, so integer weights suffice after perturbation and scaling, ignoring implementation caps.

## Other replays

Use Python without optimization (assertions enabled). Only the last script needs NumPy (tested with 2.5.5).

    python3 -B controls.py
    python3 -B strips.py
    python3 -B spectra.py
    python3 -B cuts.py

[Controls](controls.py) test equality, very close thresholds and invalid inputs. [Strips](strips.py) enumerates dominance pairs of sizes 3 through 13 and checks both the strip construction and the inequality when the internal representation changes.

[Spectra](spectra.py) computes the entire characteristic polynomial in three ways: seminormal matrices, the two-site decomposition, and group algebra powers evaluated by the Frobenius character formula followed by Newton identities. For the last method the alternating sum over row permutations assigns each distinguishable cycle of a permutation to one row with the required shifted size. This is coefficient extraction from the product of the Vandermonde determinant and the power sums of the cycle lengths. It also compares direct seven-site sector spectra with tensor sums of two spin systems.

[Cuts](cuts.py) checks equality paths by exact characteristic polynomials, then samples weighted Laplacians and sector comparisons in floating point. Only the exact computations certify finite claims. No enumeration or simulation here settles the universal inequality.
