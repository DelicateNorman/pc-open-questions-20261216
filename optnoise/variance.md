# Bounded nonvanishing response fluctuations

With the conventions of [mean.md](mean.md) we claim, for each fixed $p\ge2$,
$$
 \|T-ET\|_p\le C_p,\qquad
 \liminf_{d\to\infty}\operatorname{Var} T>0.
$$
This is about the derivative in $a$ of **twice** the entropy at $a=0$. It does not assert uniformity of the Taylor remainder for fixed $a$.

First bound $A-EA$. With $h_i=p_i-q_i$, $f_i=1-2q_i$, we have
$$
 A-EA=\sum_i f_i h_i -\sum_i(h_i^2-Eh_i^2).
$$
The second term has bounded $L^p$ norm by (2) in [entry.md](entry.md): $2\sum_i \|h_i\|_{2p}^2\le C_p$. The first is a centered trace against a deterministic smooth input diagonal. Bounding its entries separately would lose a power of depth.

Reveal gates in **reverse** order. After $r$ layers the observable is a random conjugate $H_r$ of $P$ as in (2), now for $r$ layers; $H_0=P$. The weight obtained by averaging the unrevealed input layers on $\operatorname{diag} f$ is diagonal. At the input pair of the next gate its two values differ by at most $C/\sqrt L$. Indeed adjacent differences of $q$ are bounded this way by the binomial estimate. After one pair averaging, neighboring pair values differ by at most twice the original Lipschitz bound, and each subsequent offset averaging takes the mean of neighboring values, preserving that bound between consecutive pairs. This also holds in the constant tails. All randomness relevant to the step lies within the stated chain; averaging an input profile may equivalently be done on the infinite line, as $f$ is constant beyond distance $L$ on each side and we apply at most $L$ extra layers.

Each martingale difference is a trace of the current two-site block of $H_r$ against a randomly conjugated traceless two-site weight of norm $O(1/\sqrt L)$. In fact averaging that conjugation replaces a weight by its scalar part, so the scalar part of **either** matrix makes no contribution. On a gate at $y$ the traceless part of the block has $L^p$ norm at most
$$
 C_p (r+1)^{-1/4}e^{-c_p y^2/(r+1)}.
$$
Use (2) for the centered entries; the deterministic diagonal difference satisfies the sharper bound with exponent $-1/2$ by the same binomial estimate, including $r=0$ by the single jump. Thus the sum of squared increment norms is at most
$$
 \frac{C_p}{L}\sum_{r=0}^{L-1}(r+1)^{-1/2}
 \sum_y e^{-c_p y^2/(r+1)} \le C'_p .
$$
By the martingale inequality this bounds the centered trace in $L^p$.

Condition now on $H$. Reveal the added phases in index order. The difference at $j$ in the phase part of $T$ is minus twice the real part of $z_j\sum_{i<j}H_{ij}^2\bar z_i$. Apply the same martingale inequality first to the inner linear sum of independent centered variables and then to the outer sum. This gives
$$
 \|T-A\|_{L^p(z)}^2\le C_p\sum_{i\ne j}|H_{ij}|^4 .
$$
By Minkowski in $L^{p/2}(H)$ and (2), the right side has norm at most $C_p\sum_{i\ne j}\|H_{ij}\|_{2p}^4=O_p(1)$ (a deterministic bound depending on $p$). Here $T$ uses the added phases. This proves the upper estimate.

Finally $E\sum_{i\ne j}|H_{ij}|^2=ET\sim\sqrt{L/\pi}$ by the mean computation. Outside the square $|i|,|j|\le M\sqrt L$, (2) bounds the expected off-diagonal sum by $C\sqrt L e^{-cM^2}$ for $M\ge1$. Choose $M$ large and fixed. Inside are $O_M(L)$ entries with total expected squared mass at least $c'\sqrt L$ for all large $L$. Cauchy–Schwarz and Jensen give a positive constant lower bound on $\sum_{i\ne j}E|H_{ij}|^4$, hence on $\operatorname{Var}T$.

## What transfers to entropy

The inequalities $x-x^2/2\le\log(1+x)\le x$ for $x\ge0$ and the spectrum of $BB^\dagger$ in $[0,1]$ give
$$
 0\le T-2S_2/a\le aT/2,\qquad a>0.
$$
Consequently if $a\sqrt d\to0$, the normalized entropy $2S_2/a$ differs from $T$ by $o(1)$ in every fixed finite $L^p$, including in standard deviation. For fixed $a>0$ the mean and typical scale are $\sqrt d$: with probability $1-O_m(d^{-m})$ for every fixed $m$, $T$ is between, for example, half and twice its leading asymptotic (choose $p>2m$), and
$$
 \log(1+a)T\le 2S_2\le aT.
$$
The interval between these two multiples still has order $\sqrt d$ at fixed $a$. It cannot provide the sought variance estimate.
