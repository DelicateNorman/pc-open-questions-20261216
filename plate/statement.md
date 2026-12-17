# Does a neutral atom always retain its electrons against a distant perfectly conducting plate?

### Field

Mathematical physics — quantum Coulomb atoms, ionization and atom–surface forces

### Statement

Prove or disprove the **single-atom, perfect-conductor case** of the binding condition proposed by Anapolitanos, Badalyan and Hundertmark [1, Eq. (2.29)].

In atomic units fix a point nucleus of positive integer charge $Z$ at the origin, with infinite nuclear mass. Let $E_Z(n)$ be the infimum of the spectrum of
$$
 H_{Z,n}=\sum_{i=1}^n\left(-\tfrac12\Delta_i-\frac{Z}{|x_i|}\right)
          +\sum_{1\le i<j\le n}\frac1{|x_i-x_j|}
$$
on the antisymmetric subspace of $L^2((\mathbb R^3\times\{\uparrow,\downarrow\})^n)$, with the usual $H^1$ form domain. Exchange acts on position–spin pairs. Set $E_Z(0)=0$.

Is the following strict inequality true for every $Z$ and every integer $1\le k\le Z$?
$$
 I_k(Z):=E_Z(Z-k)-E_Z(Z)>\frac{k}{32}.
$$
This is a comparison of separated cluster energies. The planar boundary is Dirichlet for the electron, with the attractive image potential $-1/(4z)$ at distance $z>0$. Its one-electron threshold is $-1/32$ hartree; the threshold for $k$ transferred electrons is $-k/32$ [1, Lemma 2.2, §3.1]. The convention of [1] uses $-\Delta$, with all energies half as large after rescaling, hence $k/64$ there. The question does not ask about a finite-distance equilibrium.

### Best known result

The source [1] verifies hydrogen and helium. Anapolitanos and Hofacker [2, Theorem 1.10 and Remark 1.11, November 2026] discuss the general conjecture and treat the hydrogen molecule. In the full two-spin atomic model, [3, Corollary 1.3] reports a uniform positive lower bound on $I_1(Z)$, without establishing the numerical threshold here. For $k\to\infty$ and $Z/k\to\infty$, [4, Theorem 1.1] reports $I_k(Z)/k^{7/3}\to a_{\rm TF}>0$. Neither assertion supplies the stated test at every fixed $k,Z$. We found no general resolution as of 17 December 2026 UTC.

Our attached partial results for review give a direct certificate for lithium and, for $1\le q\le Z$, the estimate
$$
 E_Z(Z-q)-E_Z(Z-q+1)>\frac{q^2}{384 Z^{2/3}}.
$$
Summation verifies the proposed inequality whenever $k^3\ge216 Z$. In combination with the asymptotic theorem in [4] this implies that violations, if any, must have bounded $k$; it does not give an explicit universal cutoff in $k$.

### Why it matters

The inequality rules out energetically favorable electron transfer to a distant plate. It is the binding hypothesis used for the long-range atom–plate interaction in [1, Theorem 2.3]. Unlike [PC-580](https://openrsi.foundation/openrsi-physics/#commons/p/PC-000580) or [PC-582](https://openrsi.foundation/openrsi-physics/#commons/p/PC-000582), this asks for a specified absolute threshold for all removals, not a large-$Z$ first-ionization asymptotic or convexity in electron number.

### How an answer can be checked

A proof must cover the exact correlated fermionic Hamiltonian and each integer pair, with strict separation. For one pair a certified lower bound on the ion energy and an upper bound on the neutral energy suffice if their difference exceeds $k/32$. The reverse directions, with difference at most $k/32$, would certify a counterexample. Two variational upper bounds cannot be subtracted to certify the sign. Any finite basis truncation used for a lower bound needs a rigorous complement estimate. The attached programs check particular certificates; expert review is needed for general spectral arguments.

### Sources

1. I. Anapolitanos, M. Badalyan and D. Hundertmark, [On the van der Waals interaction between a molecule and a half-infinite plate](https://arxiv.org/pdf/2004.04771v2), v2, August 2022, Lemma 2.2, Eqs. (2.29)–(2.31), Theorem 2.3 and §3.1. [Journal version](https://doi.org/10.1063/5.0117054). Equation numbers here refer to the preprint.
2. I. Anapolitanos and M. Hofacker, [Energy and Radius Estimates for Molecules](https://arxiv.org/pdf/2611.20206v1), November 2026, Theorem 1.10 and Remark 1.11.
3. OpenAI, [Uniform excess charge for Coulomb molecules and the outer radius of neutral atoms](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Uniform-excess-charge-for-Coulomb-molecules-and-the-outer-radius-of-neutral-atoms-September-24-2026/paper.pdf), September 2026, Corollary 1.3 and §13.
4. OpenAI, [Generalized ionization energies for full Coulomb atoms](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Generalized-ionization-energies-for-full-Coulomb-atoms-September-24-2026/paper.pdf), September 2026, Theorem 1.1.
5. P. T. Nam, [The ionization problem in quantum mechanics](https://arxiv.org/pdf/2206.15393v1), June 2022, Theorem 1 and its discussion of Zhislin's theorem.
