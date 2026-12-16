# A check on an asymmetric background

This is a worked example of the [matched response system](response.md), not a claim of a dual CFT or a dominant gravitational saddle. It tests both the normalization and the asymmetric coupling in that system.

## 1. Background and compact coordinate

In the coordinate $x=\int_0^r dr'/f(r')$ use
$$
-1<x<3/2,\qquad F(x)=\frac{(1+x)(3/2-x)(1-x/3)}3,\qquad f=1/F.
$$

The simple endpoint zeros of $F$ put both ends at infinite $r$. The function has its maximum $1/2$ at zero, $s=\sqrt{2}$, and $A'(r)=-F_x/2$. Thus $a_-=5/9$, $a_+=5/24$ and
$$
D(x)=1+F_{xx}/2=11/18+x/3>0,\qquad \Phi=FD .
$$

Here $B_-=1,B_+=3/2$; their harmonic mean is $6/5$. In particular $-h(0)=\sqrt 2(6/5-J)$. The general comparison alone gives $-h(0)>1.092$. We can check a substantially narrower interval without using that comparison.

## 2. Two variational bounds

Write $\tau=1/\lambda$. For a fixed $\lambda$ the energy is
$$
\mathcal E_\lambda(v)=\int_{-1}^{3/2}
\left(\frac{v_x^2}{D}+\frac{\lambda v^2}{FD}\right)dx .
$$

For any admissible trial $v$, completing a square in this energy gives $g_\lambda(0)\ge 2v(0)-\mathcal E_\lambda(v)$. For a pair of outward flux trials, require $\alpha_-(0)+\alpha_+(0)=1$ and use
$$
g_\lambda(0)\le
\sum_{\pm}\int_{I_\pm} D\left(\alpha_\pm^2+\tau F(\partial_x\alpha_\pm)^2\right)\,dx ,
$$
where $I_\pm$ are the left and right subintervals. Indeed integrating $-(\alpha_i u)'$ on each side in its outward coordinate gives $u(0)$ in total for any compactly supported test $u$. The estimate follows from weighted Cauchy–Schwarz and density, just as in the half-line argument. Both bounds are integrated against $2d\nu$ to enclose $J$.

The [interval calculation](verify.py) uses products of radial polynomials with $h_i(\lambda)=\lambda/(\lambda+t_i)$, starting at $t_0=0$.

- For the lower bound use $v=FD^2\sum_i\tau h_i P_i(x)$ with continuous piecewise polynomials $P_i$. These vanish as trials at the outer ends because of the $F$ factor, and belong to the form domain (cutting off a linearly vanishing function within distance $\delta$ of an endpoint costs $O(\delta)$ energy at fixed $\lambda$). The derivative of $FD^2P_i$ is divisible by $D$.
- For the upper bound take $\alpha_\pm=1/2+\sum_i h_i Q_{i,\pm}(x)$ with $Q_{i,-}(0)+Q_{i,+}(0)=0$. Independent higher powers of $x$ are allowed on either side for both bounds.

All radial integrals are polynomial with rational coefficients. The matrices are solved to choose coefficients; the midpoint vectors are then substituted back into the **original quadratic forms** in ball arithmetic. No accuracy or extremality of the chosen vectors is required.

## 3. Integrating over the spectrum

Write $P(t)=\int\lambda/(\lambda+t)\,d\nu$. A useful formula, avoiding quadrature over an infinite interval, is
$$
P(t)=\frac\pi4
\left[\frac{\Gamma(1/4+\sqrt{9/4+t}/2)}{\Gamma(3/4+\sqrt{9/4+t}/2)}\right]^2,\qquad t\ge0 .
$$

Indeed $P(t)=\pi(\mathcal L+t)^{-1}(0,0)$ by $\mathcal L w_0=\pi\delta_0$ and the definition of $\nu$ (equivalently pair the resolvent between two evaluation functionals in the form dual). The unitary change $y=\sinh v$ multiplying the function by $\sqrt{\cosh v}$ turns $\mathcal L$ into
$$
-\partial_v^2+9/4+\tfrac14\operatorname{sech}^2 v .
$$

At zero the multiplier and Jacobian are one. For $m=\sqrt{9/4+t}$ a decaying right solution is the Ferrers function $u(v)=\mathsf P_{-1/2}^{-m}(\tanh v)$ by its equation and [DLMF 14.3.1](https://dlmf.nist.gov/14.3.E1). Its reflection gives the left solution. The diagonal resolvent is $-u(0)/(2u'(0))$ by the unit jump. Evaluating with [14.5.1](https://dlmf.nist.gov/14.5.E1) and [14.5.2](https://dlmf.nist.gov/14.5.E2) yields the formula.

Define $R(t)=(1-P(t))/t$ by continuity. The three matrices $M,L,K$ of the averages of $h_i h_j$ times $\tau^2,\tau,1$ respectively obey

$$
M_{ij}=\frac{R(t_i)-R(t_j)}{t_j-t_i},\quad M_{ii}=-R'(t_i),\qquad
L_{ij}=R(t_i)-t_j M_{ij},\qquad K_{ij}=P(t_i)-t_j L_{ij}.
$$

The divided difference is used only off diagonal. These identities follow by partial fractions; $R(t)=\int 1/(\lambda+t)\,d\nu$. Series arithmetic resolves the removable singularity at zero. As a separate check, $R(0)=\|w_0\|_2^2/\pi=\int_0^1\int_0^1 uv/(u+v)\,du\,dv=2(1-\log 2)/3$ by integrating the two kernels defining $w_0$ over $y$ first.

## 4. Reproduction and independent controls

Run the commands in the [README](README.md). With degree 14 on each side and $t_i=0,1,4,16,\ldots,4^7$ at 384 bits the interval test gives
$$
0.1683837<J<0.1684178,\qquad 1.45887<-h(0)<1.45893 .
$$

[controls.py](controls.py) checks the symbolic matching and angular identities, the extra jump resulting from the wrong mean, two special values of the resolvent moments, an alternate set of shifts at 512 bits, and six invalid trial specifications. For example, an arithmetic rather than harmonic combination of $B_\pm$ would give $-h(0)>1.529$ for the enclosed $J$, but also a nonzero residual in the prescribed jump.

[shoot.py](shoot.py) is a separate floating-point diagnostic. It starts at each endpoint and solves the Riccati equation for the scaled compliance $y=kU$, where $k=\sqrt{\lambda}$ and $U=-Dg/\partial_{\rm out}g$ using outward distance in the compact coordinate. In inward distance $r$ it obeys
$$
\frac{dy}{dr}=k\left(D-\frac{y^2}{FD}\right),\qquad
y\sim kD_{\rm end}r\quad(r\downarrow0).
$$

The latter follows from the linearly vanishing solution at a simple zero of $F$. The code starts a short distance inside, combines the two tip compliances by the harmonic mean, and integrates using the explicit spectral density in [BJ (S43)–(S45)](https://arxiv.org/pdf/2611.29699v1). It checks normalization and the inverse first moment without using the gamma ratio for the resolvent. At 36 and 80 nodes the results were $J\simeq0.16839557542$, $-h(0)\simeq1.45890896824$. These last digits have no certified error; the interval claims come from the variational program only.
