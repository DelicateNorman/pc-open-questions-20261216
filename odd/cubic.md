# Transfer to the weighted energy

We cite the row estimate of Li–Li–Sun [1, pp. 60–61] as a mathematical input. We do **not** derive or independently certify their large row tables. Here is exactly the part needed, including the normalization. Work with real, mean-zero, solenoidal trigonometric polynomials on the $2\pi$ torus with probability Haar measure. Let $A=-\Delta$, $B(w,w)=\mathbb P((w\cdot\nabla)w)$ and $j=|k|^2$. In the notation of [1], use $1000h(j)$ for $j=1,\ldots,32$ equal to

~~~text
1000 1569 2042 2462 2847 3205 3543 3864 4171 4467 4752 5029 5297 5559 5814 6063
6307 6545 6779 7009 7235 7457 7676 7891 8103 8313 8519 8723 8924 9123 9319 9514
~~~

and $h(j)=.29j+.234$ for $j\ge33$. Thus $h(1)=1$ and $.29j\le h(j)\le j$. Define
$$
 X=\langle w,w\rangle,\quad J=\langle Aw,w\rangle,\quad
 Y=\langle h(A)w,w\rangle,\quad Z=\langle Ah(A)w,w\rangle.
$$
For $w\ne0$ let $P_k=jh(j)|\widehat w_k|^2/Z$ for $k\ne0$, $P_0=0$. Then $t=Y/Z$ in [the affinity bound](affinity.md), and $Q_k=h(j)|\widehat w_k|^2/Y$ off zero. Use $R_k=\sum_{p+\ell=k,\ p\times\ell\ne0}P_pP_\ell$ (ordered inputs).

The input from [1] is
$$
 |\langle B(w,w),h(A)w\rangle|
 \le \sqrt{Y}\, Z \sqrt{M_0}\sum_k\sqrt{Q_k R_k},\qquad M_0=.185955292 .
$$
See also the authors' fixed sources for [definitions](https://github.com/DavetheSlayer/OVNS-Lean/blob/9bd811d918c2387b82f482ce15b7cf6df1ccf3a6/OddViscousNS/Closed/Gram.lean#L92), [rowBound_M₀](https://github.com/DavetheSlayer/OVNS-Lean/blob/9bd811d918c2387b82f482ce15b7cf6df1ccf3a6/OddViscousNS/Closed/Row/Main.lean#L44) and [cubic_le_rowchain](https://github.com/DavetheSlayer/OVNS-Lean/blob/9bd811d918c2387b82f482ce15b7cf6df1ccf3a6/OddViscousNS/Closed/RowChain.lean#L434) with constant row price $M_0$. The factor 36 in the row **definition** is already accounted for in the chain. No factor for unordered pairs should be added.

Now $R_k\le(P*P)_k$ and the dropped pairs need not be restored in the original cubic. By (1) of the affinity note,
$$
 |\langle B(w,w),h(A)w\rangle|\le \kappa\sqrt Y\,Z,\qquad
 \kappa=.4098,\qquad \kappa^2-M_0(.9503)^2=\frac{134442939593}{25000000000000000}>0.
$$
This includes $w=0$ directly. The result replaces the coefficient $.416026$ of [1, Lemma 19.1] in **this metric**. It is enough to work at symmetric Galerkin cutoffs, since the output projector commutes with $h(A)$ and fixes the test field. See [the invariant regions](regions.md).
