# Entropy and modular-energy fluctuations across an interface

[Problem statement](statement.md) · [Two-sided response comparison](response.md) · [Bounds for a smooth asymmetric example](example.md)

The general conjecture belongs to [Kusuki, Suzuyama and Tang (KST), Eq. (4)](https://arxiv.org/pdf/2610.02309v1). We give two restricted arguments for review. The first uses a sufficient condition on a mode spectrum. The second proves a bound for an explicit asymmetric **linear response problem**, extending a comparison in [Basu and Jejjala (BJ)](https://arxiv.org/pdf/2611.29699v1) under stated hypotheses. Neither shows that the hypotheses hold for all unitary conformal interfaces.

## Replica normalization

At fixed cutoff let $F(n)=\log\operatorname{Tr}\rho^n$. Assume finite moments and differentiability near one. Expanding $F(1)=0$ through quadratic order gives

$$
F'(1)=-S,\quad F''(1)=C,\quad
\left.\frac{d}{dn}\frac{F(n)}{(1-n)(1+1/n)}\right|_{1}=\frac{S-C}{4}.
$$

Dividing by $\ell=\log(L/\epsilon)$ yields the factor $1/24$ in the question. This does not differentiate a pointwise large-size limit. Positivity and Rényi monotonicity alone are insufficient. For example, a maximally mixed spectrum on $2^m$ levels with $\ell=m$ has a nonzero entropy coefficient and zero variance. There is no claim that this is a conformal interface.

## A sufficient mode-counting condition at every positive real index

For this argument alone, assume $f(n)$ is the coefficient of $\ell$ in $F(n)$ for $n>0$, with the derivatives used here also giving the coefficients of the corresponding derivatives. This is an extra assumption. The coefficient of the entropy of the normalized tilted state $\rho^n/\operatorname{Tr}\rho^n$ is $a(n)=f(n)-nf'(n)$ and that of its capacity is $-na'(n)=n^2 f''(n)$.

Suppose $a(n)$ is a sum of independent-mode integrals $\int_0^\infty h(nE)\,dN(E)$ with positive counting measures per unit $\ell$. Here $h$ is a decreasing continuously differentiable single-mode entropy, with vanishing integration-by-parts boundary terms and convergent integrals. A sufficient condition on each component is that **$N(E)/E$ be nondecreasing**, where $N$ is the cumulative count. Then

$$
n a(n)=\sum\int_0^\infty x[-h'(x)]\frac{N(x/n)}{x/n}\,dx
$$

is nonincreasing. Thus for the tilted states as well, the capacity coefficient is at least the entropy coefficient. With a differentiable ratio, strict positivity of its derivative on an interval where $-h'$ is positive gives strictness at $n=1$ (restrict the difference quotient to a compact subinterval). A linear count gives equality.

There is also a finite-index conclusion. Since $(f(n)/n)'=-a(n)/n^2$,

$$
\frac{f(n)}{(1-n)(1+1/n)}=
\frac{\int_1^n [u a(u)]\,du/u^3}{2\int_1^n du/u^3}.
$$

The right side is half a weighted average of a nonincreasing function between 1 and $n$, so it is nonincreasing for all $n>0$, including across 1 by continuity.

For the free boson and Majorana examples in KST (S4) put $\sigma=+1,-1$ respectively and let $s$ be the square root of transmission. For $0<s\le1$, use the pushforward of $dx/\pi^2$ by $E=2\omega(x)$ with

$$
\omega_B=\operatorname{arsinh}(\sinh x/s),\qquad
\omega_F=\operatorname{arcosh}(\cosh x/s).
$$

The condition follows from $\omega-x\omega'\ge0$, the inequality in KST (S6): the ratio $x/\omega(x)$ increases, and below a fermionic gap the mode count is zero. In the bosonic case $\omega'$ decreases from $1/s$ to 1; in the fermionic case $\omega\ge x$ and $\omega'\le1$. For $s<1$ the inequalities for $x/\omega$ are strict at positive $x$. For $s=0$ both coefficients vanish. Finite products of such sectors give sums of the coefficients.

## Direct checks

[free.py](free.py) uses Acb integration with branch checking. For $z=nE$ the entropy and variance functions are
$$
h(z)=-\sigma\log(1-\sigma e^{-z})+\frac{ze^{-z}}{1-\sigma e^{-z}},
\qquad
-z h'(z)=\frac{z^2e^{-z}}{(1-\sigma e^{-z})^2}.
$$

At $n=1$ integrate each against $6\,dx/\pi^2$. For $0<x<\delta\le1/2$ the entropy is bounded by $1-\log x$ (use $E\ge2x$ and the bosonic maximum), and the variance by one. For $x>M\ge1$, both are bounded by $4(2x)^2e^{-2x}$ since $z^2e^{-z}$ decreases for $z\ge2$. The program adds an absolute radius, before normalization, of

$$
\delta(2-\log\delta)+(8M^2+8M+4)e^{-2M}.
$$

It checks both endpoints and $s=1/16,3/5,999/1000$, including the two sum rules of KST (S9). At the interior controls it also checks the opposite strict signs of $c_{\rm cap} c_{\rm LR}-c_{\rm eff}^2$ in the two families [BJ (S117)–(S120)], using $c_{\rm LR}=c s^2$ with the appropriate central charge. This extra comparison shows why an upper bound valid in the gravitational examples cannot simply be imported into the general question.

## Reproduction and status

With Python 3.12.3 and assertions enabled, run in this directory. Use python-flint 0.9.0 for the first three programs, also SymPy 1.14.0 for controls, and NumPy 2.5.5 and SciPy 1.18.1 for the separate floating-point computation.

~~~sh
python3 -B free.py
python3 -B verify.py
python3 -B controls.py
python3 -B shoot.py
~~~

The last three concern the [response theorem](response.md) and [worked example](example.md). They do not verify a CFT realization.

On 16 December 2026 we checked the Commons collections and GitHub issues, arXiv, INSPIRE, DataCite, OpenAlex and public GitHub. The two indexed citing papers we found were BJ and [Gramaglia et al.](https://arxiv.org/pdf/2611.39186v1); the latter treats the different inequality $c_{\rm LR}\le c_{\rm eff}$ and mentions the capacity bound as a direction for further research. Indexing can be incomplete.

The conjecture is by Kusuki, Suzuyama and Tang. Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), Commons proposers, 50% each for supervision and computational resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, derivations, checks, code and writing. [Selected research excerpts](trace.jsonl). Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Third-party excerpts belong to their sources.
