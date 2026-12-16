# Open questions in physics

**Additional proposals** (each directory contains its own checks, limitations and sources):

- [Must the number of cubic Picard–Fuchs generators for a toric Calabi–Yau threefold be zero or maximal?](toric/README.md)
- [Do higher-order entropies protect positive thin films all the way down to mobility exponent 9/4?](thinfilm/README.md)
- [Does the Neumann gap tend to 1/4 at the condensation threshold of microcanonical Brownian motion?](critical/README.md)
- [Can a non-Clifford middle unitary improve two-sided classical shadows of full-support Pauli strings?](shadow/README.md)
- [Is the square of the unbiased Casati–Prosen triangle map ergodic for every irrational kick?](trianglemap/README.md)
- [Does Yang pairing maximize the largest eigenvalue of every even fermionic reduction?](yang/README.md)
- [Can the real Morse index of a planar Ginzburg–Landau vortex exceed n(n−1)?](vortex/README.md)
- [Do uniformly random full packings of square plates on the cubic lattice have simultaneous sublattice order?](plates/README.md)
- [Does the capacity of entanglement grow at least as fast as entropy across a conformal interface?](interface/README.md)
- [Which parity-odd third-order metric field equations exist in higher dimensions?](lovelock/README.md)
- [Can finite spin glasses beat the thermodynamic QAOA energy at infinite-size optimal angles?](qaoa/README.md)
- [Does the Legendre formula give the full massive scalar triangle in de Sitter?](triangle/README.md)
- [Do the reflection zeros of a coated conducting sphere satisfy the odd-moment bound at every multipole order?](sphere/README.md)
- [At fixed purity, can all cross-cut pair concurrences outperform symmetric pairs?](concurrence/README.md)
- [Can row permutations and phases give any three-qubit unitary an antipodal spectrum?](antipodal/README.md)
- [Does an infinite XY ladder retain a zero-energy component of a domain wall?](pinning/README.md)
- [Can rewiring a finite Ising cover delay the first Lee–Yang zero?](covers/README.md)
- [Are torus dimer winding polynomials elementary-positive at fixed edge counts?](dimers/README.md)
- [Does a single planar Brownian trajectory admit only one chronological loop-erased arc?](erasure/README.md)
- [Does a driven rough disk attain unbounded mean energy at equal physical time?](rough/README.md)
- [What is the sharp stretch for loss of boundary quasiconvexity under plane compression?](crease/README.md)
- [Do the long-time and rare-collision limits of a heat current commute?](piston/README.md)
- [What is the least photon number for exact correction of seven losses in two modes?](seven/README.md)
- [Can local operations and two-way classical communication attain the thermal-loss PLOB bound?](thermal/README.md)
- [Does the Brownian survival exponent for one leader and three pursuers have a rational value?](brownian/README.md)

Physics Commons literature proposals, 16 December 2026. **These are finite checks and partial results, not complete solutions or official answer verifiers.** Each question is attributed to its source below. The named contributors propose the formulations for the Commons; they do not claim to have originated the cited conjectures.

- Xinglang Zhang (Independent Researcher), proposer — 50%
- Zhiqing Cui (HKUST), proposer — 50%

Equal supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with the literature search, mathematics, checks, code and drafts. For the first four examples below: Python 3.12.3; SymPy 1.14.0 for the unitary example only. Run the following from this directory with assertions enabled.

```sh
python3 shells.py
python3 entanglement.py
python3 graph.py
python3 polymer.py
```

**Three-dimensional bond percolation.** [Feng §6](https://arxiv.org/pdf/2612.24674v1) asks for a uniform lower bound on the cost of joining arms, formulated as a probability ratio. For the sup-norm shell of radius m, counting sites by volume difference gives 24m²+2; counting outward edges by face gives 6(2m+1)². The program also compares exhaustive connectivity and inclusion-exclusion on a 12-bond subgraph of the first two shells. Opening two edges gives nine ways to cross both regions separately, but only three join. This finite graph illustrates the contact-set issue; its probabilities are not those of the full lattice.

**Maximal entanglement.** [Sawicki, Borówka and Życzkowski, Conjecture 7.1](https://arxiv.org/pdf/2612.09574v1). The six-level controlled addition gate is a permutation. Applying it to the normalized vectorized identity repeats the second index twice on each of three outputs. Its nonzero squared Schmidt coefficients are all 1/3. For the Fourier input the transformation only multiplies rows by phases, so purity stays 1/6. The script compares matrix unitarity with two partial traces, also rejecting a product input. No claim for arbitrary six-level gates follows.

**Graph-state verification.** [Li, Wu, Li and Zhu, Discussion and Proposition 3](https://arxiv.org/pdf/2612.17315v1). An exhaustive binary compatibility calculation matches direct product-basis amplitudes for every labelled simple graph on one to four vertices, all Pauli settings and all syndromes, including zero (84,750 comparisons). Local Z errors swap X or Y outcomes and preserve Z support. All amplitudes are unnormalized Gaussian integers of small magnitude. For a single edge, XZ, ZX, YY with equal weights give gap 2/3. Changing YY to XX lowers it to 1/3. Always using Z on an extra isolated qubit leaves a syndrome completely undetected. This enumeration is exponential, not an efficient all-graph construction.

**Polymer in a ball.** [Bernard, Conjecture 1 and Appendix B.1](https://arxiv.org/pdf/2612.14802v1). At radius 3/2 the interior has 19 sites. Forward path enumeration agrees coefficient by coefficient with reverse subset recursion with and without the centre. Both boundary steps count. The auxiliary numerical evaluation uses fugacity 1/5 solely to catch normalization errors; it is not a critical-fugacity estimate. The proposed limit takes lattice spacing to zero before shrinking the relative probe radius.

[Selected timestamped research calls and output excerpts](trace/actions.jsonl) retain UTC times and abbreviated actions from the Codex session. They include a corrected bracket error in the graph script and the decision to withhold an unrelated candidate after finding public solution claims. Private context and unrelated output are omitted. No third-party papers or code are bundled.

Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Cited papers and third-party excerpts belong to their respective authors.
