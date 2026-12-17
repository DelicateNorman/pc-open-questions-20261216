# A certified two-copy minimax interval

The [checker](verify.py) verifies a strict bracket of width $10^{-38}$ from [one witness](witness.json):
$$
 0.02059278442842577876855670356020510786
 < \beta_2 <
 0.02059278442842577876855670356020510787 .
$$
The following argument explains all tests. Work in computational order $00,01,10,11$. Write $\sigma=\begin{pmatrix}p&x+\mathrm i y\\x-\mathrm i y&1-p\end{pmatrix}$.

## Upper witness

Let $v=(-a,b,b,1)^T$, $w=(0,1,-1,0)^T$ and $D=1+a^2+2b^2$. Take
$$
 M=\frac{vv^T+(a+b^2)ww^T}{D}.
$$
These vectors are orthogonal; the checker imposes $a>0$ and $0\le2(a+b^2)\le D$, so this is an effect. Its acceptance on $\sigma^{\otimes 2}$ is
$$
 f(p,x)=\frac{a^2p^2+(1-p)^2+(4b^2+2a)p(1-p)+4b(1-p-ap)x-4ax^2}{D}.
$$
In particular the antisymmetric weight cancels the dependence on $y$. The null evaluation is $f(1/2,9/20)$. Maximize over **all** real $x$, relaxing positivity: use $x=b(1-p-ap)/(2a)$. The resulting quadratic in $p$ has leading coefficient $(1-a)^2(1+b^2/a)/D\ge0$, so its maximum on the cap interval occurs at an endpoint. Testing both gives a uniform upper bound.

## Lower witness

Now use $p=19/20$, $x$ from the certificate and both signs of $y$ with $y^2=p(1-p)(1-t)-x^2\ge0$ for the certified $t>0$. These define states since their determinant is $t p(1-p)$. Average the two tensor squares to get $\Omega$. Put $H=t\rho^{\otimes2}-\Omega$. Every effect with power at least $1/2$ has worst false acceptance at least
$$
 t/2-\operatorname{Tr} H_+ ,
$$
where $H_+$ is the positive part. Indeed its expectation on $\Omega$ cannot exceed the worst case, and $\operatorname{Tr}MH\le\operatorname{Tr}H_+$.

Both terms commute with swap and cancel in the antisymmetric sector because $\det\rho=p(1-p)$. On the symmetric sector the checker forms the quadratic-form matrix $L$ of $H$ in the columns $e_{00},e_{01}+e_{10},e_{11}$. Negativity of the first two-dimensional restriction leaves at most one positive eigenvalue. For the proposed lower endpoint $l$, put $u=t/2-l$. With $u>0$, a positive determinant of $u\operatorname{diag}(1,2,1)-L$ implies strict positive definiteness: the first two leading principal minors are already positive. Thus $\operatorname{Tr}H_+<u$, proving the lower claim. No solution of optimality equations is assumed.

The [independent check](full.py) works on the full four-dimensional tensors. It counts roots of the characteristic polynomial by exact methods and checks the upper comparison as a quadratic in $x$ using the sign of its discriminant throughout the cap. The finite optimum is distinct from the worst-case KL rate $V_2$ of [1].
