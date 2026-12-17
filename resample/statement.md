# Does critical survival in the heavy-tailed Derrida–Retaux model have a full resampling crossover?

### Origin

Newly posed from my own research

### Field

Statistical physics — hierarchical depinning, quenched disorder and noise sensitivity

### Statement

Assign independent copies of a nonnegative integer energy $X_0$ to the leaves of a complete binary tree of depth $n$. At every merge replace child energies $x,y$ by $(x+y-1)^+=\max(x+y-1,0)$. Let $X_j$ be the energy at any given vertex of height $j$ above the leaves. Assume
$$
 \mathbb E[(X_0-1)2^{X_0}]=0,\qquad
 2^k\Pr(X_0=k)\sim c\,k^{-(2+b)}\quad(k\to\infty),\qquad
 c>0,\quad 0<b\le2 .
$$
The first condition is criticality. Set $q_n=\Pr(X_n>0)$ and $P_n=\prod_{j=0}^{n-1}\mathbb E[2^{X_j}]$ (empty product one).

For a fixed $s\ge0$, independently at each leaf **keep** its value with probability $z=\exp(-s/P_n)$, otherwise redraw from the original law, independently of everything else. Compute the new root $X'_n$ by the same rule. Define the correlation
$$
 C_n(s)=\frac{\Pr(X_n>0,\ X'_n>0)-q_n^2}{q_n(1-q_n)} .
$$

**Prove or disprove:** for every such initial law there exists a continuous function $C:[0,\infty)\to[0,1]$ with $C(0)=1$, $0<C(s)<1$ for $0<s<\infty$ and $\lim_{s\to\infty}C(s)=0$, such that $C_n(s)\to C(s)$ for every fixed $s\ge0$. The function may depend on the law. The limit in depth is taken first.

### Best known result

We propose this two-copy question, motivated by the single-copy predictions in [1, §§7–8] and the noise-sensitivity viewpoint of [2]. We found no answer as of 17 December 2026 UTC. Chen and Shi [3, Theorem 1.1] proved $P_n\asymp n^b$ for $0<b<2$. Shmalo [4, Theorems 1.2–1.3] brackets the survival constant by a liminf and a limsup. The local limits in [5,6] assume a finite third tilted moment, which fails here even at $b=2$.

Our attached arguments for review give $q_n\sim b(b+2)/(2n^2)$ and $P_n\sim n^b/(dL(n))$ with explicit $d>0$, where $L(n)=1$ for $b<2$ and $L(n)=\log(e+n)$ for $b=2$. For the number $N_n$ of initial leaves whose path to the root has input sum at least one at every merge, we obtain $\mathbb E N_n^r\asymp P_n^r/n^2$ for every fixed positive integer $r$. This includes an endpoint logarithmic correction. The notes adapt ideas from [5–8]; these bounds do not decide the question.

### What has been tried

Expand the survival indicator in orthogonal components indexed by subsets of the independent leaves. Sample a nonempty subset with probability proportional to the squared norm of its component and denote its size by $K_n$. Then $C_n(s)=\mathbb E\exp(-s K_n/P_n)$. Using a killed random walk for a single redraw and comparing higher mixed differences with open paths, our notes give $\mathbb E K_n^r\asymp P_n^r$ for every fixed positive integer $r$. This gives tightness and keeps the correlation away from both zero and one at each fixed positive $s$. The bounds still allow several subsequential limits or a limiting atom at zero. Exact small-tree calculations cannot exclude either.

### Why it matters

In hierarchical depinning [1], the root records whether any energy survives the repeated cost of merging. Redrawing a small fraction of the microscopic disorder preserves the critical law in each copy but tests how reproducible that rare survival event is.

### How an answer can be checked

Equivalently, prove weak convergence of $K_n/P_n$ to a probability law on $(0,\infty)$ with no mass at zero, or give an admissible law violating the assertion. By the Laplace continuity theorem a full transform limit continuous at zero gives weak convergence, and the large-$s$ limit detects an atom at zero. A disproof could establish different subsequential correlations or persistent correlation as $s\to\infty$ after the depth limit. Analytic or formal proof is needed. The programs check finite survival and joint probabilities, scale products and spectral means exactly at rational keep probabilities for two critical infinite-support laws.

### Sources

1. B. Derrida and Z. Shi, [Results and conjectures on a toy model of depinning](https://doi.org/10.17323/1609-4514-2020-20-4-695-709), 2020, [§§7–8, (38)–(42)](https://arxiv.org/pdf/2005.10208v1).
2. I. Benjamini, G. Kalai and O. Schramm, [Noise sensitivity of Boolean functions and applications to percolation](https://doi.org/10.1007/BF02698830), 1999.
3. X. Chen and Z. Shi, [The stable Derrida–Retaux system at criticality](https://doi.org/10.1007/978-3-030-60754-8_12), 2021, [Theorem 1.1](https://arxiv.org/pdf/2006.06140v1).
4. Y. Shmalo, [Critical Derrida–Retaux recursions with nonuniversal survival probabilities](https://doi.org/10.5281/zenodo.24238463), 2026, preprint.
5. ChatGPT, directed by I. Kortchemski, [The critical window of the Derrida–Retaux model](https://hexagonmath.org/pdf/2612.02330v2), 2026, preprint, (1.2), Corollary 1.2 and §§2–3.
6. R. Ding, Z. He, Y. Liang, D. Wang and Y. Zheng, [Exact critical asymptotics for Derrida–Retaux recursions](https://github.com/iyalice/DR_Yaglom_lean/blob/e1432b127851396b7b449823fdbffdf0ccd35247/DR_Yaglom.tex), working manuscript, especially the string argument.
7. [Derrida–Retaux criticality research notes, H40–H41](https://github.com/jackelinemontalvo221-cyber/derrida-retaux-criticality/blob/78276a4f774d9b5bccebddac46a4ede821e31cb3/progress.md), 2026, marked open leaves in the finite-third-moment setting.
8. S. Kotani, [Krein's strings whose spectral functions are of polynomial growth](https://doi.org/10.1215/21562261-2366094), 2013, [pp. 2–4 of the preprint](https://arxiv.org/pdf/1304.6786v1).
