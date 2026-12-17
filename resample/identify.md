# Uniqueness via the spectral measure

This step adapts the string argument of Ding, He, Liang, Wang and Zheng, [Exact critical asymptotics for Derrida–Retaux recursions](https://github.com/iyalice/DR_Yaglom_lean/blob/e1432b127851396b7b449823fdbffdf0ccd35247/DR_Yaglom.tex), section on rigidity. The two-frequency law [(10)](entrance.md) replaces the cubic Taylor coefficient used there. We invoke Kotani, [arXiv:1304.6786v1](https://arxiv.org/pdf/1304.6786v1), pp. 2–4, including the spectral representation for (1.1) and inverse uniqueness, Theorem 1.

Use the strictly increasing string coordinate $\xi(t)=\int_1^t Y(s)ds$ with range $(l_-,l)$; let
$$
 M(\xi(t))=\int_0^t Y(s)^{-1}ds,\quad M'(\xi(t))=Y(t)^{-2}.
$$
Extend $M$ by zero on the left if $l_-$ is finite ($b<1$), and by infinity at and after $l$ if $l$ is finite ($b>1$). Its total mass is infinite. At the left endpoint, $|\xi(t)|=O(1+|\log t|+t^{1-b})$, so $\int_{-\infty}^0(1+\xi^2)dM<\infty$, using $dM=dt/Y(t)$ and $b\le2$. Thus both the entrance and stronger square-integrability hypotheses hold. There is a unique spectral measure since the right endpoint of support plus total mass is infinite.

For $p>0,\lambda=-p^2/4$ define
$$
 \Phi(t,p)=\exp(-\tfrac12\int_0^t Z(s,p)\,ds),\qquad
 f_p(\xi(t))=\frac{2}{p^2}Y(t)Z(t,p)\Phi(t,p).
$$
By (8), $f_p'=-\Phi$ in the string coordinate, $f_p''=-\lambda M'f_p$, and $f_p\to0$ at $l$ by $Z\le p$. Extend linearly to the left with slope $-1$ if necessary (the finite endpoint value exists by bounded slope). Let $\varphi_\lambda$ be the entrance solution in Kotani with value one and derivative zero at $-\infty$. For $\lambda<0$ it is positive, nondecreasing and at least one. In particular $\varphi'_\lambda(\xi)=O(M(\xi))$ near the left endpoint. Since $f_p=O(1+|\xi|)$ there, $f_p\varphi_\lambda'-f_p'\varphi_\lambda=1$ by constancy and the left limits. Integrating $(f_p/\varphi_\lambda)'=-\varphi_\lambda^{-2}$ from $\xi$ to $l$ identifies $f_p$ with the right solution in Kotani (2.4).

Kotani's characteristic function is $h(\lambda)=\lim_{\xi\to-\infty}(\xi+f_p(\xi))$. If $l_->-\infty$ the expression is constant on $\xi\le l_-$; otherwise the limit exists by the square-integrability condition. Equivalently convergence here follows by integrating $1+f_p'=1-\Phi=O_p(t^{1+\gamma})$ against $d\xi=Y(t)dt$. Since $Y Z(\Phi-1)=O_p(t^{1+2\gamma-b})=o(1)$ at zero, (10) gives
$$
 h(-p^2/4)-h(-q^2/4)=2K(p,q)\qquad(p,q>0).
$$
This determines the spectral measure. Indeed Kotani's representation on p. 2 implies that for $z>0$ the values
$$
 \frac{h(-z)-h(-1)}{1-z}
   =\int_0^\infty\frac{d\sigma(s)}{(s+1)(s+z)}
$$
are fixed (by continuity at one). The measure $d\sigma/(1+s)^2$ is finite. Pushing it forward by $s\mapsto1/(1+s)$, the displayed values determine all its moments by expansion at $z=1$, hence the measure by polynomial density on $[0,1]$.

Kotani's Theorem 1 now fixes $M$ up to translation. This fixes $Y$ without ambiguity, since
$$
 t=\int_{l_-}^{\xi(t)}\sqrt{M'(r)}\,dr,\qquad
 Y(t)=1/\sqrt{M'(\xi(t))}.
$$
Both expressions use the positive continuous density inside the support. In particular $A=-Y'/Y$ is unique. The right solution (2.4) and $f'_p=-\Phi$ then determine $Z$ uniquely by $Z=-2\partial_t\log\Phi$, hence $u$ by Laplace uniqueness and continuity. Thus the entire sequence converges locally uniformly.

Rescaling from $N$ to $\lfloor sN\rfloor$ for fixed $s>0$, the product limit satisfies $Y(st)=s^{-b}Y(t)$ by slow variation of $L$ and (1) (bounded rounding in the indices is harmless). Consequently $A(t)=b/t$. From (8), $U(t,p)=Z(t,p)-p+A(t)$ satisfies
$$
 U_t=pU+\tfrac12 U^2+A'-\tfrac12 A^2.
$$
Integrate from $r$ to $s$, $0<r<s$. As $p\to\infty$, $U\to0$ and $pU\to u(t,0)$ uniformly on this interval by continuity and (7). Therefore $u(t,0)=-A'+A^2/2=b(b+2)/(2t^2)$. Finally by (7) and geometric domination,
$$
 n^2\Pr(X_n>0)=\sum_{k\ge1}2^{-k}n^2 w_n(k)\longrightarrow b(b+2)/2.
$$
This is the conjectured heavy-tail survival constant for the binary system, including $b=2$. The limit also gives a uniform local profile $u(t,x)=t^{-2}u(1,x/t)$ by the same rescaling; in this normalization its boundary value at time one is $b(b+2)/2$, with no extra factor four.
