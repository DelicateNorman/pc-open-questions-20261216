# An explicit pair first separated at order six

Here the Taylor order is for $U$, the Laplace field **divided by** $z$ as in [continuation.md](continuation.md), measured at $|x|=1$. We give a quantitative example independent of the topological argument in [finite.md](finite.md).

Choose any nonzero radial nonnegative $C_c^\infty$ pressure $f$ supported in $r<1/5$. Put
$$
 \eta(r)=\exp[-1/(1-(6r-3)^2)]\quad (1/3<r<2/3)
$$
and zero elsewhere. Set $q(x)=(1+\omega_3/2)\eta^{(6)}(r)$, $x=r\omega$, $n_\pm=1\pm\epsilon q$. Take $L\ge1$ bounding both $|q|$ and $|r\partial_r q|$, and $\epsilon=1/(100L^2)$. The check below gives a possible integer $L$. These two speeds $c_\pm=n_\pm^{-1/2}$ are positive, smooth and nontrapping: the ray derivative in [finite.md](finite.md) is positive on nonzero covectors since $n_\pm+r\partial_r n_\pm/2>0$.

Near zero the Neumann series gives
$$
 U_+-U_-=-2\sum_{j\ge1,\ j\ {\rm odd}}\epsilon^j z^{2j}(G_z q)^j G_z f .
$$
On the support of $q$, direct angular integration gives
$$
 G_z f(r)=A(z)e^{-zr}/r,\qquad
 A(z)=\int_0^\infty f(t)t^2\frac{\sinh(zt)}{zt}\,dt,\qquad A(0)>0.
$$
At a receiver $\theta\in S^2$, write $h=\theta_3$. Integrating the azimuth at fixed $\theta\cdot\omega$ replaces $\omega_3$ by $h(\theta\cdot\omega)$. Use $d=|\theta-r\omega|$, so $\theta\cdot\omega=(1+r^2-d^2)/(2r)$, and then $d=1+rv$. This gives
$$
 G_z(qG_z f)(\theta)=A(z)\sum_{k\ge0}\frac{(-z)^k}{k!}
 \int\eta^{(6)}(r) T_k(r,h)\,dr ,
$$
$$
 T_k(r,h)=\frac r2\int_{-1}^1[1+r(1+v)]^k
 \left[1+\frac h4(-2v+r(1-v^2))\right]dv .
$$

$T_k$ has degree at most $k+2$ in $r$, with $[r^6]T_4=8h/21$. Integrating by parts six times shows exact equality of orders zero through five everywhere on the sphere. In the sixth-order difference, after factoring out $-2\epsilon$, the first contribution at $h=1$ is
$$
 \frac{80}{7} A(0)\int\eta(r)\,dr .
$$
The interval $|6r-3|\le1/2$ gives $\int\eta\ge e^{-4/3}/6>1/54$. The only other term is $\epsilon^2(G_0 q)^3G_0 f$. As $\sup_B G_0 1_B=1/2$ by Newton's theorem and $|G_0 f|\le3A(0)$ on the annulus, this has modulus at most $3\epsilon^2 L^3 A(0)/8$. This is strictly smaller. Thus the order-six coefficient differs at the north pole. Dropping the cubic term without a bound would not justify that assertion.

## Derivative certificate

Set $x=6r-3$, $w=1-x^2$, $P_0=1$. For $|x|<1$,
$$
 \eta^{(k)}(r)=6^k e^{-1/w} w^{-2k}P_k(x),\qquad
 P_{k+1}=w^2P'_k+(4kxw-2x)P_k .
$$
All derivatives vanish at the interval ends. In particular $P_6(1)=64$ gives strict positivity just inside the outer edge. The contrast changes sign (its radial sixth derivative factor has zero integral and is not zero), and its angular dependence and annular support exclude radial symmetry. Write $D_k=6^k(2k)!\sum_i |[x^i]P_k|$. The exponential series gives $e^{-1/w}w^{-2k}\le(2k)!$, so $L=1+2(D_6+D_7)$ works. The [certificate checker](verify.py) checks a proposed pair of rational parameters $L,\epsilon$ by these estimates. The [angular replay](angular.py) uses distance moments directly and checks the derivatives by series composition.
