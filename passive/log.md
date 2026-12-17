# Local control by a weighted mass

Here is the elementary version of a Domar-type logarithmic growth argument used for the [layer](layers.md). For related classical results see Y. Domar, [On the existence of a largest subharmonic minorant of a given function](https://doi.org/10.1007/BF02589497), and [arXiv:1102.1136v2, Theorem A](https://arxiv.org/pdf/1102.1136v2). We give the details because our majorant is an integral constraint that can involve a different field at every parameter.

Let $S\subset\mathbb R^3$ be bounded and open, $K\Subset S$, $d\ge0$, $\int_S(\log^-d)^p<\infty$ for some $p>2$. For continuous nonnegative subharmonic $v$ on $S$ with $\int_S dv\,dx\le1$ (the integrand is the product $d(x)v(x)$), there is a uniform bound $\sup_K v\le C$. Indeed $\log^+v\le\log^+(dv)+\log^-d$ almost everywhere and $(\log^+ t)^p\le(p/e)^p t$. Thus $\int_S(\log^+ v)^p$ is uniformly bounded.

For $j\ge2$ let $E_j=\{2^{j-1}\le v<2^{j+1}\}\cap S$. The overlap is at most two, so $\sum_{j\ge2}j^p |E_j|$ is uniformly bounded. Hölder gives
$$
 \sum_{j\ge J}|E_j|^{1/3}
 \le\left(\sum_{j\ge J}j^p|E_j|\right)^{1/3}
     \left(\sum_{j\ge J} j^{-p/2}\right)^{2/3},
$$
which tends uniformly to zero as $J\to\infty$.

At a point with $2^j\le v<2^{j+1}$, consider a ball centered there with volume $4|E_j|$. The volume is positive by continuity. If its closure lies in $S$, this ball must contain a point with $v\ge2^{j+1}$: otherwise its average is at most $(3/4)2^{j-1}+(1/4)2^{j+1}=(7/8)2^j$, contradicting subharmonicity. By continuity we can take the next point with value exactly $2^{j+1}$. Choose $J$ so large that the sum of all these radii for $j\ge J$ is less than half the distance from $K$ to the complement of $S$. Any value at least $2^J$ on $K$ would start an iteration giving unbounded values on a compact subset of $S$. This proves the claim.

For example a factor $\exp(-|x_3|^{-1/3})$ extended by zero across $x_3=0$ has an integrable $p$th power of its negative log on a bounded layer for $p=5/2$. It is smooth and flat on the entire plane, and no positive inverse power of this weight is locally integrable there.
