# Which periodic pair-coincidence words occur in the classical three-rotor system at energy 11/2?

### Field

Classical mechanics — Hamiltonian chaos and symbolic dynamics

### Statement

Krishnaswami and Rameshan [1, §7, question (2)] ask for a characterization of the periodic coincidence sequences in the numerically chaotic regime. Consider the pair-only case at the energy of their Figure 7. No assumption of ergodicity is part of the problem.

Let three distinguishable rotors have angles $\theta_i\in\mathbb R/(2\pi\mathbb Z)$ and momenta $p_i=\dot\theta_i$. Use the Hamiltonian
$$
H=\tfrac12\sum_{i=1}^3p_i^2+\sum_{1\le i<j\le3}(1-\cos(\theta_i-\theta_j)),\qquad
\sum_i p_i=0,\qquad H=11/2 .
$$
At a coincidence record the index of the rotor **not** in the coincident pair. Thus $1,2,3$ mean respectively that pairs $(2,3),(3,1),(1,2)$ pass through each other. Require only isolated pair coincidences, no triple coincidences and infinitely many events in each time direction. Read every event in time order.

Characterize the nonempty finite words $w$ on $\{1,2,3\}$ for which some such trajectory has bi-infinite code $w^{\mathbb Z}$, up to shift. The word need not be primitive. It is the sequence that must be periodic; do not require a periodic phase point. Give a necessary and sufficient rule on words, for instance a terminating decision procedure with proof. Rephrasing the original infinite-time shooting problem is not a classification.

### Best known result

In [1, October 2026, §6] the proposed grammar excludes adjacent repeats and otherwise allows every pair-only word. A simulation at $E=5.5$ in [1, Fig. 7] reached 186 different length-seven words, against a predicted 192.

Our accompanying argument and computer-assisted checks, supplied for review, give a stricter necessary condition at this energy: besides adjacent repeats, every block $abcabca$ with $a,b,c$ pairwise distinct is impossible. In fact exactly 186 length-seven blocks are possible across trajectories. This finite-language result does not imply that a typical orbit sees them all, or that the surviving blocks have periodic continuations. We also give an existence proof for alternating periodic codes. Thus alternating $1,2$ is possible indefinitely, whereas repeating $123$ is impossible. We found no full classification as of 16 December 2026.

### Why it matters

These rotors model coupled Josephson phases [1,2]. A classification would distinguish genuine dynamical exclusions from the very slow discovery of rare words, and test how much of this continuous motion a discrete grammar can capture.

### How an answer can be checked

Apply the criterion across the join between periods and check invariance under cyclic shifts, reversal, relabeling and repetition of the input. The attached tests provide both realizable and forbidden examples. A positive answer for a word must ensure the full infinite code, including the order of events and absence of extra coincidences. A negative answer must rule out nonperiodic trajectories with that periodic code as well. The general proof needs expert review.

### Sources

1. G. S. Krishnaswami and A. Rameshan, [Symbol sequences from three-rotor coincidences and their word-complexity](https://doi.org/10.1063/5.0354972), Chaos **36**, 103140 (2026). [arXiv v2](https://arxiv.org/pdf/2606.25766v2), §§2–4, 6–7, in particular Fig. 7 and question (2) on p. 26.
2. G. S. Krishnaswami and H. Senapati, [Classical three rotor problem: Periodic solutions, stability and chaos](https://doi.org/10.1063/1.5110032), Chaos **29**, 123121 (2019).
