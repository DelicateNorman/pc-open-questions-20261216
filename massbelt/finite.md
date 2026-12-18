# One explicit separation at p = 3

For every $0<\lambda\le e^{-1000}$ let $h=\log(1/\lambda)$ and $Q=\pi (27/4) h/\lambda$. We claim the following deliberately conservative estimates for the cost $\int|V|^3$ of reaching the spectral interval $[-\lambda,\lambda]$:

* Every radial potential costs at least $0.85 Q$.
* A belt potential costs at most $0.56 Q$.

Here and in the verifier use $2<e<3$, $\pi>3$, and $h^j e^{-\alpha h}\le1000^j 2^{-1000\alpha}$ for the indicated exponents ($1000\alpha\ge j$). The latter follows by monotonicity.

For [the radial argument](radial.md) take $\eta=1/20$, $\kappa\ge1/2$ and $D=1+2h\le3h$. There is room for the required partition since $4\lambda D<\eta$. The bound on the $p$th power of the best interval integral of $|V|$ is at most
$$
 \frac{(27/4)4\cdot27}{(1-2\eta)\eta}\, h^4 e^{-h}<1 .
$$
Also $\lambda<1/3$ and $w(r_*)/\lambda\le 3^4 2^{-2000}/\eta+27/2 <2^{50}\le\lambda^{-\eta}$. The radial multiplier $(1-2\eta)(1-\eta)(1-3\lambda^\eta)^2$ exceeds 0.85.

For [the belt](edge.md) take $a=1/2,\epsilon=1/20$. Then $W=2.1 h$, $R=e^{2h/5}$, $D=1.05\pi/(2\lambda)$. We have $W/R<10^{-4}$, $W>4$, $D>4R$. Dividing (1) there by $\lambda^2$, using $\ell\ge3/\lambda$, $k\le\lambda$, $4T=9$, bounds the squared relative residual by
$$
 24\left[18e^{-h/10}+3(250e^{-7h/5}+36000e^{-h/5})\right] < 1/21^2 .
$$
Since $k\le20\lambda/21$, the gap is below $\lambda$. The area estimate gives a cost ratio at most $(1.05)^2/2 + 2 e^{-h/5}/(3h)<0.56$. [verify.py](verify.py) checks these rational majorants. It does not discretize the Dirac operator or check the analytic lemmas.
