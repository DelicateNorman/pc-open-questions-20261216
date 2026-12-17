# A priori compactness without a ground-state hypothesis

Fix $d\ge3$. In this note
$$
\Omega=\{(\alpha,p):0<\alpha<d,\quad (d+\alpha)/d<p<\min(2,(d+\alpha)/(d-2))\}.
$$
Write $I_\alpha(x)=c_{d,\alpha}|x|^{\alpha-d}$ with the standard positive Riesz normalization, $A=I_\alpha*u^p$, $V=Au^{p-2}$. We study
$$
-\Delta u+u=A u^{p-1},\qquad 0<u\in H^1(\mathbb R^d).
$$
Use the individual-solution regularity and Pohozaev results of [Moroz–Van Schaftingen, Propositions 4.1 and 3.1](https://arxiv.org/pdf/1205.6286v1) and the symmetry theorem of [Fan–Li–Zhang, Theorem 1.1](https://arxiv.org/pdf/2611.02980v1) or [Xia–Zhang–Zhang, Theorem 1.1](https://arxiv.org/pdf/2611.05138v1). Thus we translate each solution to be radial decreasing about zero, and it is $C^2$, bounded and in $W^{2,r}$ for $1<r<\infty$. The potential $A$ is bounded and radially nonincreasing, by $u^p\in L^1\cap L^\infty$ and convolution of decreasing radial functions. None of these individual bounds is taken to be uniform.

**Claim.** For any sequence of parameters in a compact subset of $\Omega$ tending to $(\alpha,p)$ and any corresponding centered positive solutions, there is a subsequence converging strongly in $H^1$ and locally uniformly to a centered positive solution at $(\alpha,p)$. In particular all such solutions have uniformly bounded $H^1$ and $L^\infty$ norms. Compare [Li, Theorem 1.5](https://arxiv.org/pdf/2201.00368v1), which uses $p\ge2$ and kernel exponent $d-\alpha$ in our notation.

## 1. Bound the central potential by ruling out concentration

Set $M=u(0)$ and $b=V(0)\ge1$ by the equation at the maximum. Suppose along a subsequence $b\to\infty$, suppressing sequence indices until passage to the limit. Put
$$
v(x)=u(x/\sqrt b)/M,\quad
B(x)=A(x/\sqrt b)/A(0)=k(I_\alpha*v^p)(x),
\quad k=M^{2p-2} b^{-1-\alpha/2}.
$$
Then $v(0)=B(0)=1$, $0<v,B\le1$ and $-\Delta v+b^{-1}v=Bv^{p-1}$. Local elliptic estimates give precompactness in $C^1_{\rm loc}$ and a uniform positive lower bound on a ball about 0. Evaluating $B(0)$ on that ball bounds $k$ above. Pass to $k_n\to k\ge0$ and $v_n\to v$ locally; use $\alpha,p$ without subscripts for the limiting parameters below.

The possible potential from particles escaping to infinity cannot simply be dropped. In fact
$$
B_n\longrightarrow B=k I_\alpha*v^p+e,\qquad e\ge0,
$$
locally uniformly, with the first term interpreted as zero when $k=0$. To see this, truncate the convolution to $|y|\le R$. The truncated term converges locally uniformly by local convergence, integrability of the kernel uniformly near the diagonal and continuity away from it. At zero its limit increases to some $1-e\le1$. For $|x|\le R/2$ the ratio of the kernels at $x-y$ and $-y$ in the omitted region is $1+O(|x|/R)$ uniformly in the parameters. Since the entire normalized integral at zero is one, the bound proves the assertion on every compact set.

Thus $v(0)=1$, $-\Delta v=Bv^{p-1}$ and $v>0$ by the strong minimum principle. Testing with $\phi^2/v$ and completing a square gives
$$
\int B v^{p-2}\phi^2\le\int|\nabla\phi|^2\qquad(\phi\in C_c^\infty).
$$
Since $p<2$ and $v\le1$, an $e>0$ is impossible by dilating a fixed nonzero test to arbitrarily large balls. Therefore $e=0$ and $k>0$. For $x$ in the ball of radius $R$, the contribution from this same ball gives $B(x)\ge c R^\alpha v(R)^p$, for a constant $c>0$. Here one must **not** replace $v(x)^{p-2}$ by $v(R)^{p-2}$ in a lower bound. Instead apply the ball estimate at radius $|x|$ to obtain
$$
B(x)v(x)^{p-2}\ge c |x|^\alpha v(|x|)^{2p-2}.
$$
Using a rescaled nonzero test supported on $R/2<|x|<R$ gives
$$
v(R)\le C R^{-\gamma},\qquad \gamma=\frac{\alpha+2}{2(p-1)} .
$$
Since $p<(d+\alpha)/(d-2)$, we have $2\gamma>d-2$ and $\gamma s>d$ for $s=2dp/(d+\alpha)$. Hence $v\in L^s$, the Hartree integral $\int Bv^p$ is finite by Hardy–Littlewood–Sobolev (HLS), and $R^{-2}\int_{R<|x|<2R}v^2\to0$.

For precision, the massless Pohozaev contradiction here does not require $v\in L^2$. Take smooth cutoffs $\chi_R(x)=\chi(x/R)$ equal to 1 on $B_R$ and 0 outside $B_{2R}$, $0\le\chi\le1$. Testing the equation by $v\chi_R^2$ gives
$$
\int|\nabla(v\chi_R)|^2=\int B v^p\chi_R^2+\int v^2|\nabla\chi_R|^2.
$$
Thus $\nabla v\in L^2$ and $\int|\nabla v|^2=\int Bv^p>0$ by convergence of the cutoff gradient in $L^2$. Test next by $F_R\cdot\nabla v$ with $F_R(x)=x\chi_R(x)$, allowed by local $W^{2,2}$ regularity. The left side tends to $(2-d)\int|\nabla v|^2/2$ by integration by parts, bounded $DF_R$ and dominated convergence. With $g=v^p$ the right side is
$$
-\frac{k}{2p}\iint I_\alpha(x-y)g(x)g(y)
\left[\operatorname{div} F_R(x)+\operatorname{div} F_R(y)
+(\alpha-d)\frac{(F_R(x)-F_R(y))\cdot(x-y)}{|x-y|^2}\right]\,dx\,dy.
$$
Indeed symmetrize in $x,y$ after integrating by parts. One may first replace the kernel by $c_{d,\alpha}(|x-y|^2+\epsilon^2)^{(\alpha-d)/2}$, giving $|x-y|^2+\epsilon^2$ in the denominator inside brackets. For fixed $R$ the unsymmetrized original integral against $F_R\cdot\nabla g$ converges since $g$ is positive $C^1$ on that compact support and $I_\alpha*g$ is locally bounded. After symmetrization the bracket is uniformly bounded by the Lipschitz estimate and HLS supplies the integrable majorant. Send $\epsilon$ to zero and then $R$ to infinity. We get
$$
(d-2)\int|\nabla v|^2=\frac{d+\alpha}{p}\int Bv^p ,
$$
contradicting strict subcriticality. Thus $b$ is uniformly bounded. The same local lower bound for the normalized $v$ at $1\le b\le C$ still bounds $k$, hence $M$ and $A(0)=b M^{2-p}$ are uniformly bounded as well.

## 2. Control total mass through a gradient tail bound

At any $s\ge1$ compare $u$ outside the ball of radius $s$ with $w(r)=u(s)e^{-d(r-s)}$. Since
$$
(-\Delta+1)w=[1-d^2+d(d-1)/r]w<0
$$
and $(-\Delta+1)u\ge0$, the boundary values and decay at infinity give $u\ge w$. Taking the outward derivative at $s$ gives $0\le -u'(s)\le d u(s)$. Thus, with sphere area absorbed into constants, for $R\ge1$,
$$
\begin{aligned}
\int_{|x|>R}|\nabla u|^2
&\le C_d\int_R^\infty (-u')u\,r^{d-1}\,dr\\
&\le C_d\left(R^{d-1}u(R)^2+\int_R^\infty u^2 r^{d-2}\,dr\right)
\le \frac{C'_d}{R}\|u\|_2^2 .
\end{aligned}
$$
The last step uses radial monotonicity on the interior ball. The equation tested with $u$ and its Pohozaev identity give
$$
\|\nabla u\|_2^2=\frac{dp-d-\alpha}{d+\alpha-(d-2)p}\|u\|_2^2 .
$$
The ratio has a positive lower bound on our parameter compactum. Choose $R$ so the exterior estimate uses at most half that lower bound. The interior gradient is uniformly bounded on this fixed ball by local elliptic estimates using the bounds on $M,A(0)$. This proves the uniform $H^1$ estimate.

## 3. Strong compactness

Take a subsequence converging weakly in $H^1$ and locally in $C^1$; the radial compact embedding gives strong convergence in each fixed $L^r$ with $2<r<2d/(d-2)$. The exponents $s_n=2dp_n/(d+\alpha_n)$ stay strictly between these endpoints. In particular the Hartree integrals converge, as detailed in [the variable-exponent estimates](continuation.md), and the weak equation passes to the limit. Testing by the solutions identifies the limiting squared norm, giving strong $H^1$ convergence. The limit is nonzero since the same identity and HLS give $\|u_n\|_{H^1}^2\le C\|u_n\|_{H^1}^{2p_n}$ and $p_n$ is bounded away from one. The nonnegative limit is positive by the strong maximum principle. This proves the claim.
