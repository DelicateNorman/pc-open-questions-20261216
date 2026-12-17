# A residual test for a finite lower bound

This is a way to check growth along **one specified solution** at stated times without estimating the derivative error of a trial. The solution must be known to exist through the times tested. The [program](verify.py) checks the rational implication below, not the analytic hypotheses, which must be justified separately.

Write $U=(E,B)$ in a fixed temporal gauge; $\partial_t A=E$. Take a smooth trial $(\bar A,\bar U)$ satisfying the same linear curvature boundary condition exactly. We need no trial Gauss constraint. Let $r_A,r_U$ be left minus right in
$$
 \partial_t A=E,\qquad \partial_t U=(-\operatorname{curl}_A B,\operatorname{curl}_A E)
$$
evaluated at the trial. Here $\operatorname{curl}_A=*_3d_A$ on one-forms. Write $a=A-\bar A,\ u=U-\bar U$, $\lambda>0$ fixed on all slabs. Supply an initial upper bound on $b=\|u\|_2+\lambda\|a\|_2$.

On each slab of length $\ell$, give bounds $M\ge\sup|\bar U|$, $R\ge\int(\|r_U\|_2+\lambda\|r_A\|_2)\,dt$, and require $\lambda^2\ge2M$. Then
$$
 b_{\rm end}\le e^{\lambda\ell}(b_{\rm start}+R).
$$
Indeed, subtract using $\operatorname{curl}_A$ on the error. The energy flux of the difference is zero. The leftover algebraic terms have joint norm at most $2|a||\bar U|$ by the cross-product bracket bound and antisymmetrization. Thus $\partial_t\|u\|_2\le 2M\|a\|_2+\|r_U\|_2$ and $\partial_t\|a\|_2\le\|u\|_2+\|r_A\|_2$ in the integrated sense, giving the result. Contiguous slabs may use different trials if their endpoint fields match.

At the end choose a smooth spatial derivative test tensor $V$ with $V_n=0$ on the derivative index. Supply
$$
 v\ge\|V\|_2,\quad v>0,\quad m\ge\|V\|_\infty,\quad
 q\ge\|D_{\bar A}^* V\|_2,\quad
 p\le|\langle D_{\bar A}\bar U,V\rangle_{L^2}|,
 \qquad k_-\le K\le k_+ .
$$
The derivative here is spatial. By integration by parts on $D_{\bar A}u$, and bounding $\langle[a,U],V\rangle$ by $\|a\|_2 K m$,
$$
 J^2\ge 2k_-^2+
 \left(\frac{[p-b_{\rm end}\max(q,k_+m/\lambda)]_+}{v}\right)^2 .
$$
Use nonnegative bounds. This test can see rapid oscillations as well as spatial concentration. An unbounded sequence of verified lower bounds for the same global solution would prove its growth. Proving the hypotheses for such a sequence is the hard part.

The JSON uses `weight` for $\lambda$, `error` for the initial bound, `slabs` for triples $(\ell,M,R)$, `energy` for $[k_-,k_+]$, `test` for $[v,m,q,p]$, and `claim` for the proposed lower bound on $J$. Use unsigned integers or fractions as strings. Each $\lambda\ell\le 1$ (subdivide as needed). At $z=\lambda\ell$ the checker uses the Taylor polynomial through degree 15 and bounds the tail by $2 z^{16}/16!$ since successive ratios are at most $1/17$. It rounds the new error **up** to a multiple of $10^{-40}$ after every slab.

## Calibration, not a growth example

Use a fixed unit color and the Killing one-form $p_0=x_1 dx_2-x_2 dx_1$ in ambient coordinates on the unit $S^3\subset\mathbb R^4$ with equator $x_4=0$. Set
$$
 P=\cos(2t)p_0,\quad Q=\tfrac12\sin(2t)\operatorname{curl}p_0,\quad
 E=(P-Q)/\sqrt2,\quad B=(P+Q)/\sqrt2,\quad A=-\partial_t E/4 .
$$
Indeed $\operatorname{div}p_0=0$, $\nabla^*\nabla p_0=2p_0$ by the Killing equation and Ricci curvature, so $\operatorname{curl}^2 p_0=4p_0$. These formulas give both evolution equations and $\operatorname{curl} A=B$. Reflection fixes $p_0$ and reverses its curl as a one-form, giving both wall conditions. This is a smooth global solution.

By coordinate symmetry $\|p_0\|_2^2=\pi^2/2$ on the hemisphere. Integration by parts (or even reflection to the sphere) gives $\|\nabla p_0\|_2^2=\pi^2$. Hence $K=\pi/\sqrt2$ and $J=2\pi$, evaluating at zero and using Abelian conservation. The covariant derivative is the tangential restriction of the ambient skew matrix, so $|\nabla p_0|\le\sqrt2$ and $|\operatorname{curl}p_0|\le2$. Thus $M=2$ suffices.

Take the trial to be this exact field, $\lambda=2$ and six half-unit steps. Test at $t=3$ with $V$ equal to $(\nabla p_0,0)$ in the rotated $(P,Q)$ basis. Its normal component on the derivative slot vanishes since the ambient matrix annihilates the fourth direction tangent to $S^3$ at the equator. One may take $v=22/7$, $m=2$, $q=5$ and $p=47/5$: the divergence has norm $\sqrt2\pi$ and the pairing is $\pi^2\cos 6$, using $3.14<\pi<22/7$ and $\cos 6\ge 1-2(\pi-3)^2$. Even allowing an initial error bound $1/100000$ and residual budget $1/1000000$ per step, the [example](example.json) certifies $J(3)\ge 4$. The exact value is larger because the test omits the time derivative term and allows slack.
