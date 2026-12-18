# The maximum: controlling many scales with one estimate

Use the [return notation](escape.md) and put
$$
 H_m=\max_{0\le k\le 2m}D_k,\quad
 M_K=\sup_{2^K\le m<2^{K+1}}\frac{\mathbb E_m H_m^2}{m}.
$$
We propose
$$
 M_K\le C(K+1),\qquad \sum_{K=0}^{J} M_K\le C(J+1).
$$
The second bound controls the average of the **worst** normalized second moments on successive dyadic bands. The first immediately gives $O(m\log(2m))$ for the expected squared gyration, since $R_m^2\le 2 H_m^2$ by the triangle inequality. Also, the proportion of bands up to $J$ with $M_K>A$ is at most $C/A$. This need not give boundedness on all bands.

## Localizing a convolution power

Fix $K$ and $2^K\le m<2^{K+1}$. Let $A=P/\rho$, $q_j=A^j\delta_e$, so $\|q_j\|_2^2=a_j$. Write $S_l$ for an ordinary sum of $l$ independent fair signs. For Chebyshev polynomials $T_j(\cos\theta)=\cos(j\theta)$ one has
$$
 A^l=\mathbb E\, T_{|S_l|}(A)
$$
by the cosine identity and functional calculus on $[-1,1]$. Each term has operator norm at most 1 and propagates by at most its degree. Keeping only $|S_l|\le r$ gives a contraction of propagation at most $r$, with error in operator norm $\le 2\exp(-r^2/(2l))$ by the sign tail bound. Thus, writing $U_l(R)=\|1_{|x|>R}q_l\|_2$,
$$
 U_{2l}(R+r)\le U_l(R)+2e^{-r^2/(2l)}\sqrt{a_l}
$$
for nonnegative real radii. This is the polynomial argument behind the Carne–Varopoulos bound; the norm version keeps the entire spatial tail.

For a tail parameter $u\ge0$, start with $r_0=1$. For $1\le i\le K$ take
$$
 L_i=b_{2^{K+1}}-b_{2^{i-1}},\quad
 r_i=\sqrt{2^i(L_i/2+2(K-i)+u+1)},\qquad
 s_j=\sum_{i=0}^j r_i\quad (0\le j\le K).
$$
Since $U_1(1)=0$, iterating the last inequality with $l=2^{i-1}$ yields
$$
 \frac{U_{2^j}(s_j)}{\sqrt{a_m}}
 \le\sum_{i=1}^j 2\exp(-2(K-i)-u-1)
 \le C\exp(-2(K-j)-u).
$$
Here we used $\sqrt{a_{2^{i-1}}/a_m}\le e^{L_i/2}$ to compare a short segment with the whole bridge.

## From cuts to the maximum

The displacement over any block of $l\le m$ successive letters has the same law as $D_l$, by cyclic invariance. Its tail above $s$ is at most
$$
 \frac{U_l(s)\sqrt{a_{2m-l}}}{a_m}\le \frac{U_l(s)}{\sqrt{a_m}}
$$
by the bridge formula and Cauchy–Schwarz. Consider the first $m$ steps, then the reversed, inverted last $m$ steps from the identity. For each $0\le j\le K$, take all complete aligned blocks of size $2^j$ in these halves, starting at multiples of $2^j$ in the respective order. There are at most $4\cdot 2^{K-j}$ in total. A union bound over those blocks and $j$ gives failure probability $\le C e^{-u}$ for the simultaneous bounds $s_j$ on their displacements.

Each prefix in either half decomposes in descending binary order into at most one aligned block of each size. Outside the exceptional event,
$$
 \frac{H_m}{\sqrt m}
 \le \frac1{2^{K/2}}\sum_{j=0}^K s_j
 \le C+C\sum_{l=0}^{K-1}(l+1)2^{-l/2}
 \sqrt{L_{K-l}+2l+u+1}.
$$
Here $r_0$ contributes $(K+1)2^{-K/2}$. Squaring by weighted Cauchy–Schwarz with the summable weights $w_l=(l+1)2^{-l/2}$ bounds $H_m^2/m$ by
$$
 C\left(1+u+\sum_{l=0}^{K-1}w_l(b_{2^{K+1}}-b_{2^{K-l-1}})\right).
$$
Integrate the exponential tail in $u$ and take the supremum of expectations in this band. Since $b_j\le 3d\log(j+1)$ this gives $M_K\le C(K+1)$ (including $K=0$ with an empty sum).

Finally, for fixed $l$, sum the differences over $l+1\le K\le J$. Each increment $b_{2^{h+1}}-b_{2^h}\ge0$ occurs at most $l+2$ times, giving a sum bounded by $(l+2)b_{2^{J+1}}$. Since $\sum_l (l+2)w_l<\infty$, this gives the second claimed bound. In particular, if the normalized return probabilities $a_j$ were known to satisfy $\sup_j a_j/a_{2j}<\infty$, the same proof would give $M_K=O(1)$ for all $K$ by bounding each difference by $C(l+2)$. Neither this doubling condition nor convergence of a gyration coefficient is assumed.
