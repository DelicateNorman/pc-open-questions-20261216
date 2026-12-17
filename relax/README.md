# Finite state models on two supporting lines

[Problem and references](statement.md) · [Selected research excerpts](trace.jsonl)

We study the exact finite-attainment question in Aznagulov [1], not the stronger finite-dictionary assertion. These partial results are supplied for review:

* [Two-line compression](two.md) replaces a weak limiting stationary law carried by two supporting lines by a finite model with the same first and second moments. The approximating laws need not themselves be carried by the two lines.
* [Ordered pairing](pairs.md) constructs the cross edges by matching quantiles of weighted mass. The two cumulative inequalities come directly from monotone tests, even at ties. This handles parallel lines, intersecting lines, a possible atom at the intersection and zero transverse force.
* [Finite replacement](replacement.md) preserves the inequalities. The key is that two nontrivial ordered portions cannot both balance separately unless the support is already finite.
* [Moment saturation](moments.md) proves finite attainment whenever the unrestricted capacity equals the bound obtained by imposing only the three moment identities. This gives a necessary condition for any counterexample. Strict inequality can occur.
* [Quadrilateral](quad.md) characterizes the weak limits with optimal smaller variance $11/2$ for the polygon of [1, Theorem 8.3]. This recovers the first transition of that theorem by bounding the masses on the two faces and gives all saturating laws, including diffuse ones. It is not a new value for that capacity.

The proof does not reduce arbitrary optimizing laws to two supporting lines, give a uniform state budget or decide general finite attainment.

## Reproduction

Tested with Python 3.12.3 and SymPy 1.14.0. Run here:

~~~sh
python -B verify.py laws.json
python -B controls.py
python -B quad.py
~~~

[verify.py](verify.py) reads a list of rational cases as in [laws.json](laws.json), with layout coordinates $z=B x+c$, original modal coordinates $x=(u,v)$, and rows $z_1,z_2,p$. The center $c$ is given by the field named “center”. For “axes” use the two nonnegative coordinate axes (positive center coordinates need not be scaled to one); for “parallel” use levels zero and one. Use integers or rational strings. For valid inputs the program reconstructs a model if possible, prints the two moments and lists undirected conductances by zero-based site indices. An edge of conductance $J$ gives rate $J/p_i$ out of site $i$. It checks balance in the original coordinates. This is a test of a proposed law on the stated lines: it does not check containment in a separately specified polygon or optimize over other stationary laws.

[controls.py](controls.py) uses an independent exact feasibility test: enumerate bases of the matrix of all possible edge forces and solve for nonnegative conductances. It agrees on 288 generated four-site inputs and four small named examples. Both positive and negative cases occur in every generated layout. The near-threshold negative example holds masses and sites fixed. Changing a positive edge by $10^{-50}$ also fails the direct balance check. [quad.py](quad.py) verifies the derivative and moment identities and computes the breakpoint without taking it as input. We separately replayed the author's ancillary quadrilateral check in [1] and compared the masses and conductances at $455/118$. The finite programs do not check the infinite-support theorem.

## Search record

On 17 December 2026 UTC we checked the arXiv version and ancillary files, the public follow-up manuscript [2], the author's arXiv titles, OpenAlex citations, DataCite, Zenodo, Crossref, Hexagon, public GitHub work and Commons records. [2] describes its result as asymptotic. The nearby PC-90064 concerns hidden dissipation and finite observations. The searches do not rule out unindexed work. For the 381 instances reported in [1] we checked the size of the supplied collection, not the entire set of proofs.
