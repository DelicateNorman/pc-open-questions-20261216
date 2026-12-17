# A contact certificate up to 736, and its limitation

Use the [finite model](statement.md) with $m=2n-1$. Write $p_n=\Pr(A\cap B)$. At position $i$ put a mark if
$$
 U_i=\min_{0\le j\le i}U_j,\qquad V_i=\min_{i\le j\le m}V_j .
$$
These are **weak** minima. Let $W_m$ be the event of at least one even and at least one odd mark.

By the [face argument](paths.md) an even mark implies $A$: follow any earlier visits to that record level back to the first visit on top, and later ones forward to the last visit on the bottom. The intervening first returns are edges of the prescribed color. An odd mark gives the same diagonal in orange, excluding $B$. Since $\Pr(A)=1/2$,
$$
 p_n\le\tfrac12-\Pr(W_m).
$$
The two marks need not be adjacent. We give an exact calculation of $\Pr(W_m)$ and a proof of its large-size behavior. This certificate proves the quarter bound for $1\le n\le736$; **its failure at 737 does not violate the conjecture**.

## Counting marks

Set $b_j=\binom{j}{\lfloor j/2\rfloor}$ and $c_j=b_j/2^j$ including $c_0=1$. This counts walks staying nonnegative: for each nonnegative final height subtract paths hitting $-1$ by reflecting to the first such hit, then telescope the binomial differences. Reversing and negating increments gives the same probability of ending at a weak minimum.

For specified marks $0\le i_1<\cdots<i_s\le m$ their joint probability is
$$
 c_{i_1}\left(\prod_{a=1}^{s-1} c_{i_{a+1}-i_a}^2\right)c_{m-i_s}.
$$
Indeed the first piece only requires $U$ to end at its minimum, the last only requires $V$ to stay above or at its starting level. Each inner piece requires both of these conditions. They suffice by chaining minima, and the underlying increments are independent.

For integer counts let $a_j=2^j b_j$, $g_j=b_j^2$. To count a hit among the multiples of $d$ (we need $d=1,2$), form on those indices
$$
 f_i=a_i-\sum_{\substack{0\le j<i\\ d\mid j}} f_j g_{i-j},\qquad
 H_d(m)=\sum_{\substack{0\le i\le m\\ d\mid i}} f_i a_{m-i}.
$$
This is inclusion-exclusion on the preceding display: $f_i$ collects initial strings of specified marks ending at $i$, with sign $(-1)^{s-1}$. Appending a mark reverses the sign; completing the suffix costs $a_{m-i}$. For odd $m$, reversing the height lists, recentering and interchanging the walks exchanges the two parities. Thus
$$
 4^m\Pr(W_m)=2H_2(m)-H_1(m).
$$

[verify.py](verify.py) computes every count and tests it against $4^{m-1}$ using [range.json](range.json) for the range and decimal checks. At $n=736$ and $737$ the floors of $10^{12}\Pr(W_m)$ are respectively $250020293335$ and $249998488405$. [controls.py](controls.py) includes invalid ranges, modified brackets and wrong stopping claims.

[series.py](series.py) checks the totals another way. Write $A(z)=\sum a_jz^j$, $G(z)=\sum g_j z^j$, $G_e$ for the even part of $G$. Summing over all nonempty sets of marks with alternating signs gives $A^2/G$ for a hit of either parity. For a set of marks restricted to one parity, all inner distances must be even. Summing the two restricted union counts gives $A^2/G_e$ (the first position selects the parity). The intersection has count series
$$
 A^2(G-G_e)/(G G_e).
$$
The script obtains the ballot numbers by propagating a walk killed below zero. To get coefficients through $h=1473$, it substitutes $2^{2h+2}$ for $z$ and works modulo its $(h+1)$-st power. The denominator has constant coefficient one, so inversion is valid. Each desired coefficient lies between zero and $4^h$, preventing carries in the result. It checks all 737 odd-length coefficients.

## Why this method eventually falls short

For all sites together, or for either fixed parity alone, the probability of a hit is asymptotic to $\pi/\log m$ as $m$ tends to infinity through odd values. Hence by inclusion-exclusion the same is true of $\Pr(W_m)$, **not** necessarily of $p_n$. Here is a proof.

Let $N$ count marks in the selected class, with spacing $d=1$ or $2$. By Stirling, $c_j\sim\sqrt{2/(\pi j)}$, and $c_j$ is between fixed positive multiples of $(j+1)^{-1/2}$. Thus $\mathbb E N=\sum_i c_i c_{m-i}\to 2/d$: the interior is a Riemann sum with integral
$$
 \frac2{\pi d}\int_0^1 \frac{dt}{\sqrt{t(1-t)}}=\frac2d,
$$
and sites within $\epsilon m$ of either end contribute $O(\sqrt{\epsilon}+m^{-1/2})$.

Given the first selected mark at $i$, the expected number of selected marks including that one is
$$
 F_d(l)=\sum_{\substack{0\le j\le l\\ d\mid j}} c_j^2 c_{l-j}/c_l,\qquad l=m-i .
$$
To check the conditioning, once $i$ is marked, absence of earlier selected marks is determined by increments up to $i$: for any earlier suffix test on $V$, the part after $i$ cannot lower the minimum. On the remaining segment $V$ is conditioned to stay above or at its start and $U$ is unconstrained. Equivalently, in the joint formula the ratio for adding $i+j$ is independent of any specified earlier marks, and the same holds after inclusion-exclusion.

We have $F_d(l)\sim 2\log l/(\pi d)$. Indeed the sum for $j\le l/2$ has $c_{l-j}/c_l=1+O((j+1)/l)$ by Stirling with relative error $O(1/l)$ at comparable arguments. The cumulative error is bounded, and the leading term follows by summing $c_j^2$ over multiples of $d$. For $j>l/2$ the sum is $O(l^{-1/2}\sum_{h=0}^{\lfloor l/2\rfloor}(h+1)^{-1/2})=O(1)$.

First hits with $l<m/(\log m)^4$ have total probability $O((\log m)^{-2})$ by the end estimate. They contribute $o(1)$ to $\mathbb E N$ since $F_d(l)=O(1+\log(l+1))$. On the rest of the first-hit events the conditional expectation is uniformly asymptotic to $2\log m/(\pi d)$. Comparing with $2/d$ proves the assertion.
