# Testing the full massive scalar triangle

The [statement](statement.md) specifies a principal-series version of the identification conjectured by [Ahmed and Hasan (AH), Eq. (10)](https://arxiv.org/pdf/2612.00699v1). We compare it with the radial spectral integral of [Chen, Qin and Yin (CQY)](https://arxiv.org/pdf/2612.21264v1). No resolution is claimed. Below, all momenta are real and form a strict triangle; $\nu=i\mu$ with $\mu>0$.

Run inside this directory with Python 3.12.3 and python-flint 0.9.0 (assertions on). Only the last program needs NumPy 2.5.5 and SciPy 1.18.1.

~~~sh
python3 -B verify.py
python3 -B enclose.py
python3 -B controls.py
python3 -B quadrature.py
~~~

## 1. Conventions and change of variables

AH use $x_i=2k_i/E$; CQY use $k_i/E$. The shape normalization in CQY footnote 12 is $S=-k_1k_2k_3 C/(64\pi^2)$, consistent with the vertex conversion in AH End Matter E. In Hubble units CQY (1.2) gives $S=-k_1k_2k_3/8$ times the integral summed over the two conjugate orders. This yields the factor $16\pi^2$ on the real part in the statement. The angular form of $L$ is CQY (C.3); the kernel follows by substituting $1+\chi_i=D_i/(2p_jp_l)$ in (4.7)–(4.8), then using (5.7). Here $w>0$. We use only the real momentum representation; there is no assumption about the numerical branch test (5.8) for complex momentum ratios. Nor do we insert a light mass directly into an integral requiring endpoint subtractions.

In AH End Matter C, $\lambda=(1-x)/x=y/(1-y)$, so $\partial_y\log\lambda=1/y+1/(1-y)$ and $\partial_y\log(1+\lambda)=1/(1-y)$. This gives the stated $U$ equation after the constant shift. Integrating $-U_1(y)/(1-y)$ term by term gives AH (C7) for $H$.

For AH (D1)–(D2) set $t=-\Lambda_i=(x_j+x_l-1)/(x_jx_l)$ and keep $x_l=b$ fixed. The identity $1-t=y_j y_l/(x_jx_l)$ puts the target in $(0,1)$. Now

$$
x_j=\frac{1-b}{1-bt},\qquad y_j=\frac{b(1-t)}{1-bt}.
$$

Hence $d\log x_j=r\,dt$ and $d\log y_j=s\,dt$ in the notation of the statement. AH's two one-forms $\omega_j,\omega_l$ are $-r\,dt,s\,dt$. Substitution gives the $Q$ equation with $Q=W^i-g$ and the boundary value in the statement; the regular homogeneous solution transports $e_1$ to the symmetric square of the regular line solution. Finally AH (D3) and (10) give the assembly. We use the unprojected equation as printed. AH's ancillary program prints its real part.

## 2. An enclosure for the differential expression

[verify.py](verify.py) uses a folded-edge Taylor series also for the pair, without quadrature or singular line solutions. The two systems have the form

$$
Y'=\left(\frac{T}{z}+\frac{A_0}{1-z}+\frac{bA_1}{1-bz}\right)Y.
$$

For the vertex, $z=y$, $b=0$, and the state is $(U,H(1-y),1)$. For the pair, $z=t$, and the state is $(J-(D,1/2,0)^T,Q,K,1,D)$. The moving shifted vertex satisfies
$$
\frac{d}{dt}\widetilde J=-\frac{d S_0\widetilde J}{1-t}
-\frac{bd(S_1\widetilde J+e_3)}{1-bt},
$$
since its $\lambda=y_j/x_j=b(1-t)/(1-b)$. In both systems $T$ acts as $dS_0$ on one triple and is zero elsewhere, $T Y_0=0$, and $T^3=0$. For the row-sum norm $\|T\|\le 2|d|$ and $\|A_0\|+\|A_1\|\le M=1+40|d|$. Indeed the vertex regular block has norm at most $1+5|d|$; in the pair system the two regular matrices have maximal absolute row sums at most $12|d|$ and $20|d|$ respectively (the last source row includes the two constant slots).

Equating powers defines a unique regular solution:
$$
(nI-T)Y_n=A_0\sum_{j<n}Y_j+A_1\sum_{j<n}b^{n-j}Y_j,\qquad n\ge1.
$$

For $n>2|d|$, putting $P_n=\sum_{j\le n}\|Y_j\|_\infty$ gives $\|Y_n\|_\infty\le MP_{n-1}/(n-2|d|)$. Thus $P_n$ grows at most polynomially, proving convergence for $|z|<1$. At positive $z$ put $g=N+1-2|d|$. If $g>0$ and $z(1+M/g)<1$, then

$$
\left\|\sum_{n>N}Y_n z^n\right\|_\infty\le
\frac{P_N z^{N+1} M}{g[1-z(1+M/g)]}.
$$

This follows by iterating $P_n\le(1+M/g)P_{n-1}$ after $N$. Add that radius separately to both real and imaginary parts. Acb carries all previous errors, including the initial vertex and edge primitive enclosures. The code checks the moving vertex against a direct evaluation at the destination.

## 3. Bounds for the spectral side

[enclose.py](enclose.py) evaluates the **original** (4.4) hypergeometric expression at box centers (including division by $\Gamma(1+i\mu)$), with the kernel integral evaluated as $\arccos(w)/\sqrt{1-w^2}$, equal to 1 at $w=1$ and to $\operatorname{arcosh}(w)/\sqrt{w^2-1}$ above 1. The following estimates include the discarded region and the variation between centers.

Put $m=\min k_i$, $M_k=\max k_i$, $B=\sqrt{1+4\mu^2}$ and $C_*=\sqrt{9/4+\mu^2}$. For $D_\pm=k^2+(p\pm q)^2$ and $R_0=(D_++D_-)/2$, the angular integral gives

$$
|L(k;p,q)|\le B L_0(k;p,q)
\le \frac{Bk}{\sqrt{D_+}D_-}.
$$

Here $L_0$ is the same vertex at $\mu=0$. For the second step, Euler transformation of (4.4) at order zero gives

$$
L_0=\frac{k\sqrt{R_0}}{D_+ D_-}
\,{}_2F_1(1/4,-1/4;1;4p^2q^2/R_0^2).
$$

The argument is in $[0,1)$ and every coefficient after the constant is negative. Also $0<A\le1/64$: the integral defining $A$ is bounded by $\int_0^\infty\operatorname{sech}(u)\,du=\pi/2$, and each ratio $\sqrt{p_jp_l}/\sqrt{D_i}\le1/2$.

**Excluded region.** Order the three spectral variables as $a,a+b,a+b+c$ for $a,b,c\ge0$ (six unit-Jacobian sectors). All three $D_+\ge m^2+4a^2$, and the three absolute differences are $b,c,b+c$. Since $m^2+(b+c)^2\ge\sqrt{(m^2+b^2)(m^2+c^2)}$, the absolute integrand including the prefactor is at most

$$
\frac{\pi^2 B^3 M_k^3}{4}
(m^2+4a^2)^{-3/2}(m^2+b^2)^{-3/2}(m^2+c^2)^{-3/2}.
$$

The three factors integrate to $1/(2m^2),1/m^2,1/m^2$ respectively. This proves absolute convergence. Outside $[\ell,H]^3$ either $a<\ell$ or one of $a,b,c$ exceeds $H/3$. For a factor $(m^2+j^2u^2)^{-3/2}$ the normalized mass above $v$ is $1-jv/\sqrt{m^2+j^2v^2}\le m^2/(2j^2v^2)$. The normalized mass of the first factor below $\ell$ is at most $2\ell/m$. The omitted contribution is therefore bounded by

$$
\frac{3\pi^2 B^3 M_k^3}{4m^6}
\min\left(1,\frac{2\ell}{m}+\frac{81m^2}{8H^2}\right).
$$

**Inside a box.** Let $U_*$ bound $16\pi^2 A\prod B L_0$ there. Use the three vertex bounds with the lower endpoints of the sums and minimum distances of the respective intervals for the differences. For the kernel, bound each ratio also by $\sqrt{p_{j,\max}p_{l,\max}}/k_i$ and take the smaller of the two bounds.

From CQY (4.6), $A$ is $p_1p_2p_3$ times a positive momentum integral for a physical triangle. Each mass enters through one factor $p_i/(q_i^2+p_i^2)$ whose absolute logarithmic derivative is at most $1/p_i$; hence $|\partial_{p_i}A|\le A/p_i$. For $L$, differentiate the angular integral. The power of $p$ gives $\mu/p$, and

$$
\frac{2|p-q\cos\theta|}{k^2+p^2+q^2-2pq\cos\theta}\le 1/k
$$

by completing a square. Thus $|\partial_p L|\le B L_0(\mu/p+C_*/k)$. These differentiations on compact positive parameter sets have integrable majorants by the same inequalities. For the full real integrand $I$,

$$
|\partial_{p_i} I|\le U_*\left[\frac{1+2\mu}{p_{i,\min}}+C_*\left(\frac1{k_j}+\frac1{k_l}\right)\right].
$$

Multiply each bound by its half-width and sum to enclose the error at the box center. Intersect with $[-U_*,U_*]$, multiply by the volume and sum. The integral interval is real, while the ODE enclosure is complex.

**Use and limitations.** For example, in Python:

~~~python
from enclose import compare
print(compare((1,'1.2','0.9'), '0.5', depth=4, subdivisions=2, terms=850, bits=320))
~~~

Use rationals (integers, fractions or decimal strings). The cube runs from $m2^{-\mathrm{depth}}$ to $m2^{\mathrm{depth}}$ with the specified number of subdivisions per factor of two. Cost grows cubically in the number of panels per axis. Only DISJOINT is evidence of a discrepancy. An overlap, resource limit or exception does not decide the question.

A strict discrepancy persists at rational data. The majorant above is uniform locally in the external data, and the ODE series converge locally uniformly by §2. Thus both expressions are continuous. At a fixed rational example one can first make the tail small, then refine the fixed cube, then increase precision. The gradient bound is finite on a fixed cube, the ODE remainder goes to zero, and the center functions are evaluable to arbitrary accuracy (the hypergeometric argument is strictly below one). This is an existence argument for finite enclosures, not an efficiency guarantee for this implementation. In particular its coarse spectral interval on the equilateral control at $\mu=1/2$ has radius about 11.9, orders of magnitude too wide to confirm agreement to the digits below.

## 4. Checks independent of the identification

[controls.py](controls.py) verifies the following:

- Integrate CQY (B.7) after $\xi=t/(1-t)$ rather than using the closed kernel. Check three spectral triples, including coincident large spectral parameters.
- Compare six untransformed hypergeometric vertices with the angular representation. For Acb integration we pair the angles $\theta,\pi-\theta$ and truncate at $\epsilon=2^{-120}$. The omitted integral before the external prefactor has modulus at most $2\epsilon/k^3$. All nine comparisons give overlapping balls with radii below $10^{-31}$.
- Reverse the mass index, scale all momenta by 10, and permute them six ways, increasing precision and series length. After conjugation and multiplication by $10^3$ the enclosures agree at the unequal-side example with $\mu=1$. Reject a perturbed target, eight invalid or insufficient requests, and an artificial discrepancy check with an offset of 20 (the shifted result is disjoint, the original comparison inconclusive).

[quadrature.py](quadrature.py) is a separate **floating-point diagnostic**. It sorts the spectral variables into six sectors as in §3 and uses Gauss–Legendre panels for the minimum and successive gaps. It evaluates Euler-transformed vertices by spline interpolation in $(D_+D_-/R_0^2)^{1/8}$. No differential-equation values enter the integral. The initial grid had a discrepancy of order $10^{-6}$ at $\mu=2$; splitting the oscillatory endpoint panel before increasing the order improved convergence. Here are the real ODE values rounded for display and observed absolute differences with 12 or 18 nodes per panel (1,024 or 2,048 spline intervals).

| Triangle | $\mu$ | ODE | 12 nodes | 18 nodes |
|---|---:|---:|---:|---:|
| 1, 1, 1 | 0.5 | 0.0322600197571599 | 1.05e-13 | 3.51e-16 |
| 1, 1, 1 | 1 | −0.0417951141913012 | 2.70e-11 | 4.11e-16 |
| 1, 1, 1 | 2 | −0.0121170517216065 | 2.24e-8 | 2.12e-12 |
| 1, 1.2, 0.9 | 0.5 | 0.0290467184025645 | 6.92e-14 | 3.03e-16 |
| 1, 1.2, 0.9 | 1 | −0.0379177784681471 | 2.02e-11 | 3.50e-16 |
| 1, 1.2, 0.9 | 2 | −0.0109776824742000 | 7.94e-8 | 1.36e-12 |

The ODE values reproduce AH Table S8 to its displayed precision. Independently running the [AH ancillary program](https://arxiv.org/src/2612.00699v1) with mpmath 1.3.0 at the unequal-side example and $\mu=1$ gave −0.0379177784681471. The digits of the floating-point comparison are **not** certified integral errors.

## Status and credit

On 16 December 2026 we checked the Commons collections and issue bodies, arXiv, DataCite, INSPIRE, OpenAlex and public GitHub. The two indexed citing papers were CQY and [the trispectrum paper citing the mass expansion](https://arxiv.org/pdf/2612.10554v1). We did not find a general resolution; indexing may be incomplete.

Credit for the conjecture belongs to Ahmed and Hasan; the independent spectral representation is by Chen, Qin and Yin. Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), Commons proposers, 50% each for supervision and computational resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with literature searches, calculations, code and writing. [Selected research excerpts](trace.jsonl). Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Third-party excerpts belong to their sources.
