# A diffusive application of the open-chain constant

We give a connection with Guo, Wen, Seis and Doering [4, Eqs. (3), (7)–(9), (11)] for independent review. This application concerns the **integrated** enstrophy constraint without an instantaneous cap. It is not a claim for the full advection-diffusion PDE or for a fixed highest shell. We do not assume that the fitted branches in their Fig. 7 are global optimizers.

Index from zero, put $k_j=2^{j/2}$, $\lambda_j=k_j^2=2^j$, take diffusivity one, and absorb $k_j$ into the velocity control $u_j$. Consider
$$
 \dot\theta_j=u_{j-1}\theta_{j-1}-u_j\theta_{j+1}-\lambda_j\theta_j,\qquad \theta(0)=e_0.
$$
Use real controls concentrated on any finite path starting at 0, of arbitrary length; missing boundary terms vanish. Write
$$
 M(T)=\inf\left(\sum_j\lambda_j^{-1}\theta_j(T)^2\right)^{1/2},
 \qquad\int_0^T\sum_j u_j^2\,dt\le T .
$$
This is our budget convention. It allows leaving energy unspent. In the variable finite path class one can always append isolated empty shells and spend any surplus on an edge between two of them with no effect. Equivalently the infimum covers square-integrable controls on the full half-line: finite truncations converge in the control norm, and the mild solution is continuous in that norm. Indeed the diagonal semigroup is contractive and the skew part has operator norm bounded by $\sqrt2\|u(t)\|$. Picard iteration of the integral equation converges by the ordered simplex bound with factorial denominators; the same bound applied to the difference gives continuity by $L^1$ convergence in time of the perturbations.

**Claim.** Along $L=2^n$, $T=3L$,
$$
 \log M(T)=-LT+\ell^2 n^2+o(n^2),
$$
where $\ell$ is the asymptotic exact transfer length per edge in the [question](statement.md). In particular there are feasible controls with decay faster than a fixed exponential along this sequence. The coefficient is the square of the open-chain constant; we have not replaced that constant by the packet infimum.

## 1. Energy required to climb

Work on any finite path, padding by zeros when necessary. Uniqueness in the linear dynamics makes the norm positive. Put
$$
 p_j=\theta_j^2/\|\theta\|^2,\quad P_i=\sum_{j>i}p_j,\quad
 R=\sum_j\lambda_j p_j=1+\sum_i\delta_iP_i,\quad \delta_i=\lambda_{i+1}-\lambda_i=2^i.
$$
Then $I(t)=-\log\|\theta(t)\|=\int_0^t R$. Across cut $i$,
$$
 \dot P_i\le 2|u_i|\sqrt{P_i(1-P_i)}-2\delta_i P_i(1-P_i).
$$
Indeed the mean damping above the cut exceeds that below by at least $\delta_i$ and the flux is at most the geometric-mean bound; the formula also holds at empty sides. Completing squares twice gives
$$
 2\delta_i P_i(t)\le E_i:=\int_0^T u_i^2,\qquad
 \int_0^T \delta_i^2 P_i(1-P_i)\,dt\le E_i .
$$
For the second inequality use $\dot P_i\le u_i^2/\delta_i-\delta_iP_i(1-P_i)$ and $P_i(0)=0$.

Thus $R\le 1+T/2$. For $i\ge n$ the first $i+1$ cuts require energy at least $2(2^{i+1}-1)P_i(t)$, hence $P_i\le 0.9$ for sufficiently large $n$. The second inequality gives
$$
 \int_0^T(R-L)_+\,dt
 \le\int_0^T\sum_{i\ge n}\delta_iP_i\,dt
 \le 10\sum_{i\ge n} E_i/\delta_i\le30.
$$
Finally $1/R\le\sum p_j/\lambda_j\le1$ by Jensen, so replacing the log final mix-norm by $-I(T)$ costs only $O(n)$ uniformly over the paths.

## 2. A compulsory initial transit

For a lower bound on the log norm it suffices to treat controls satisfying $I(T)\ge LT-4n^2$ since $\ell\le\pi/2$. Thus
$$
 \int_0^T (L-R)_+\,dt\le4n^2+30.
$$
Set $k=\lceil 10\log_2 n\rceil$ and $m=n-k$. At a time when $R\ge L-4n^2/T$, the energy bound above cut $m-1$ gives
$$
 \sum_{i\ge m} E_i\ \ge\ 2(R-\lambda_m)\ \ge\ 2L-o(L).
$$
So at most $L+o(L)$ energy is available on the first $m$ edges. Let $t_*$ be the first time $I=n$. It exists by monotonicity, and $Lt_*-n\le4n^2+30$.

Restore the energy dissipated at its own site by setting
$$
 q_j(t)=\theta_j(t)^2+\int_0^t2\lambda_j\theta_j(s)^2\,ds .
$$
These are probabilities with currents $2u_i\theta_i\theta_{i+1}$. Keep sites $0,\ldots,m-1$ and merge the others at $m$. The square roots $x_i$ of the resulting probabilities solve the inviscid equations with controls
$$
 v_i=u_i\,\theta_i\theta_{i+1}/(x_i x_{i+1}),\qquad 0\le i<m ,
$$
zero at zero denominator. Indeed $|v_i|\le |u_i|$, and the current equations divide by $2x_i$ where positive. To justify absolute continuity, first take roots with a positive regularizer added under the root. The derivatives are bounded by $|u_{i-1}|+|u_i|$ (omit nonexistent edges), so the limit is absolutely continuous, with zero derivative almost everywhere on its zero set. Both incident controls vanish there.

At $t_*$ the total probability left of site $m$ is at most
$$
 e^{-2n}+2\lambda_m t_*=O(n^{-8}).
$$
Thus $x(t_*)$ differs from $e_m$ by $O(n^{-4})$ in Euclidean norm. After rescaling this path to unit time its control norm is at most $\sqrt{t_*(L+o(L))}=O(n)$. The [endpoint correction](correction.md) now gives
$$
 \ell m\le d_m\le\sqrt{t_*(L+o(L))}+o(1).
$$
Consequently $LT-I(T)\ge Lt_*-n-30\ge(\ell^2-o(1))n^2$, as needed.

## 3. Matching construction

Fix an arbitrary $\varepsilon\in(0,1/2)$ and choose a fixed block of $b$ edges with $d_b/b<\ell+\varepsilon$. Use an exact unit-time inviscid control of $L^2$ norm below $b(\ell+\varepsilon)$, reparametrizing as needed.

For this fixed block exact **normalized** transfer persists, with norm below $b(\ell+2\varepsilon)$, under a sufficiently small diagonal damping matrix in the unit-time equation. Indeed the normalized endpoint is continuously differentiable in finite control variations and the damping entries by the integral equation, and its derivative at zero damping in control directions is onto the tangent space by the ordering identity in [the correction proof](correction.md). Restrict to finitely many directions mapping to a tangent basis and apply the implicit function theorem in a sphere chart. This is a local statement at fixed $b$; no estimate uniform in block size is required.

Traverse $\lfloor m/b\rfloor$ blocks using time
$$
 a=\frac{b n(\ell+2\varepsilon)^2}{(1-\varepsilon)L}
$$
per block. In rescaled time the damping is bounded by $a\lambda_m=o(1)$; time compression divides the unit-time action by $a$. The total cost is therefore at most $(1-\varepsilon)L$ and the total time at most $n^2(\ell+2\varepsilon)^2/((1-\varepsilon)L)$.

For the remaining $k+O(b)$ edges use exact two-site transfers one at a time. With direction $(\cos\alpha,\sin\alpha)$ at edge $i$ the dynamics are $\dot\alpha=u_i-\delta_i\sin\alpha\cos\alpha$. Set $v=L/n$ and $u_i=2\delta_i\sin\alpha\cos\alpha+v$ until $\pi/2$ is reached from zero. Duration $a_i\le\pi/(2v)$, and
$$
 \int u_i^2\,dt=4\delta_i\int_0^{\pi/2}\sin\alpha\cos\alpha\,d\alpha+v^2a_i
 \le2\delta_i+\pi v/2.
$$
These last transfers take $o(n^2/L)$ time and use at most $2L+o(L)$ energy. The total is within budget for large $n$. This schedule uses the angles of known deterministic solutions, so it can be prescribed in advance.

Stay at site $n$ for the rest of the time. Since $R\ge0$ during the transfers and $R=L$ thereafter, this attains
$$
 LT-I(T)\le \left(\frac{(\ell+2\varepsilon)^2}{1-\varepsilon}+o(1)\right)n^2 .
$$
Take the large-$n$ limit first and then send $\varepsilon$ to zero. This proves the stated expansion for the infimum, without assuming it is attained.
