# What the open branches imply about resampling

Use the assumptions of [product.md](product.md) and notation of [paths.md](paths.md). Let $f={\bf1}_{X_n>0}$ on the independent leaves, $q_n=\mathbb E f$. For a leaf set $S$ write $f_S$ for its orthogonal product-space component:
$$
 f_S=\prod_{i\in S}(I-E_i)\prod_{i\notin S}E_i f,
$$
where $E_i$ averages only leaf $i$. These are orthogonal projections since the factors commute and $E_i(I-E_i)=0$; expanding the identity gives $f=\sum f_S$. Define the positive integer $K_n$ by
$$
 \Pr(K_n=j)=\frac{\sum_{|S|=j}\mathbb E f_S^2}{q_n(1-q_n)},\quad j\ge1.
$$
Here $0<q_n<1$ because a leaf above $n$ suffices, whereas all leaves can vanish ($\zeta_0=\sum_{k\ge2}(k-1)w_0(k)>0$). With probability $z$ independently keep each leaf, otherwise redraw independently from the same law. The correlation of the two survival indicators is $\mathbb E z^{K_n}$, by applying $\prod_i(z I+(1-z)E_i)$ to these components.

## Exact first derivative and order

Define $D_j(k)$ here, independently of the transform notation in the product proof, by summing over single-leaf redraws:
$$
 D_j(k)=2^k\sum_i\Pr(X_j>k,\ X_j^{[i]}\le k),\quad k\ge0.
$$
The superscript means resample just leaf $i$. At depth zero $D_0(k)=2^k t_{k+1}(1-t_{k+1})$ for $t_l=\Pr(X_0\ge l)$. Conditioning on the unchanged sibling mass $h$ gives
$$
 D_{j+1}(k)=\sum_{h=0}^{k+1}w_j(h)D_j(k+1-h);
$$
both subtrees contribute and the factor two is canceled by the tilt. A larger sibling forces both events of survival above $k$ regardless of the redrawn subtree. Thus $D_j/P_j$ obeys the linear propagation in [paths.md](paths.md). The initial sequence is nonzero and $O((k+1)^{-2-b})$ by the assumed tail. Hence
$$
 D_n(0)\asymp P_n/(n+1)^2.
$$
Taking the squared norm of $(I-E_i)f$ gives the expectation of conditional variance, precisely the probability of crossing from success to failure upon that redraw. Consequently
$$
 \mathbb E K_n=D_n(0)/(q_n(1-q_n))\asymp P_n .                   \tag{12a}
$$
We used $q_n\sim b(b+2)/(2n^2)$ from [identify.md](identify.md).

## Positive integer moments

Fix an $r$-element subset $B$ of leaves and let $\Delta_B f$ be the mixed difference over old and independently redrawn values in these $r$ coordinates. The sum of $\mathbb E f_S^2$ over $S\supset B$ is
$$
 \|\prod_{i\in B}(I-E_i) f\|_2^2=2^{-r}\mathbb E[(\Delta_B f)^2],
$$
by applying the one-coordinate squared-difference identity successively. If the mixed difference is nonzero, each coordinate in $B$ changes the event on at least one edge of the redraw cube. At the larger, successful endpoint of that edge its path to the root must be open: if the two inputs summed to zero at any merge along the path, reducing that leaf could not change the output. Openness persists when any leaves increase. Thus every marked path is open at the corner given by **all coordinatewise maxima**, even if the witnessing edges were different.

The law of a maximum of two independent samples assigns each set at most twice its original probability. Bounding $|\Delta_B f|\le 2^r$ and summing over $B$ gives
$$
 q_n(1-q_n)\mathbb E\binom{K_n}{r}\le 4^r\mathbb E\binom{N_n}{r}.
$$
By (11), (12a), and Jensen, $\mathbb E K_n^r\asymp P_n^r$ for every fixed positive integer $r$.

For $z=e^{-s/P_n}$ the correlation is therefore the Laplace transform of a tight family $K_n/P_n$. For each fixed $s>0$ it stays bounded away from zero by Jensen's inequality, and bounded away from one by the first and second moments and Paley–Zygmund. It tends to one if $s\to0$ by $1-e^{-x}\le x$. All subsequential limits have positive finite mean, all fixed moments converge along any weakly convergent subsequence by uniform integrability, and no limit is concentrated entirely at zero. This does **not** rule out a partial atom at zero, or prove that distinct subsequences have the same limit. In particular order bounds on all the moments do not settle the [question](statement.md).
