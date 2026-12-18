# Linear response: exact mean

Use the two staggered layers per period in the question. Label sites near the cut by integers, left ending at 0. Write $L=2d$ for the **number of layers**, $P$ for the left projection and $H=U^\dagger P U$. The left-to-right cross block of $UU^T$ (rows left, columns right) is $B$. Set $T=\operatorname{Tr} BB^\dagger$. With $a=\sinh^2(2s)$ we have $2S_2=\operatorname{Tr}\log(I+aBB^\dagger)$ by [Shou et al. (2.2)](https://arxiv.org/abs/2604.14277v2) and unitarity.

Put $p_i=H_{ii}$. The right invariance of the first layer permits adding independent uniform phases on the input. With their **squares** denoted by $z_i$, still independent uniform phases, the law of $T$ is that of
$$
 k-\operatorname{Tr}(H Z\bar H Z^*)=
 A-\sum_{i\ne j}H_{ij}^2 z_j\bar z_i,\qquad
 A=\sum_i p_i(1-p_i)=\sum_{i\ne j}|H_{ij}|^2,
$$
where $k$ is the number of left sites, $Z=\operatorname{diag}z$. In particular
$$
 ET=EA,\qquad \operatorname{Var}T=\operatorname{Var} A+\sum_{i\ne j} E|H_{ij}|^4 .
$$
The second identity uses orthogonality of the ordered, nonconstant characters; the sum is real. A single order of an unordered pair would undercount by two.

The first matching has gate centers at odd integers $x$ (gate sites $x,x+1$), the last at even integers. A column supported on one side after propagation has deterministic diagonal 0 or 1 and zero off-diagonal row in $H$. Thus only columns within $L$ sites of the cut matter. Their cones fit inside the chain in the question ($k=4d+2$); extend to the infinite line for counting.

For **one** column a Haar gate splits the incoming squared norm with a uniform fraction in $[0,1]$, independently at each gate, by unitary invariance and the normalized complex Gaussian construction. Conditional on these fractions the column mass evolves like a probability. A path moves to the next center by $+1$ or $-1$; at the last split use another fictitious center, negative exactly on left outputs. Two conditionally independent paths starting at the same center give $E p_i(1-p_i)$ as the annealed probability of ordered opposite sides. They use the same fractions, even though independent given these fractions.

Half their absolute center separation $D$ starts at 0. At positive separation it moves down, holds, or moves up with probabilities $1/4,1/2,1/4$. From zero it goes up with probability $2\int_0^1 u(1-u)\,du=1/3$ and holds otherwise. For displacements $b,c$ of the two paths, there are $(c-b)_+/2$ odd starting centers with first path left, second right. The displacement law does not depend on that start. Each center has two input sites. Summing and using exchangeability yields
$$
 ET=E D_L .
$$
No joint law of the columns as independent random splits was assumed.

For this walk at all integer times let $F(z)=\sum_{m\ge0}\Pr(D_m=0)z^m$. The return generating function starting at 1 is $h=z(1+h)^2/4$, i.e. $h=(1-u)/(1+u)$ for $u=\sqrt{1-z}$, by the first step and the skip-free descent. First return from zero gives
$F=(1-2z/3-zh/3)^{-1}=3/[u(2+u)]$.
The drift vanishes except at 0, where it is $1/3$. Hence
$$
 \sum_{m\ge0} z^m E D_m=\frac{z}{u^3(2+u)},\qquad
 E T=\sqrt{L/\pi}-\tfrac14+O(L^{-1/2}).
$$
Indeed the first two terms are $z/(2u^3)-z/(4u^2)$ and the remainder $z/[4u(2+u)]$ is $O(L^{-1/2})$ in coefficients: rationalize to $z(2/u-1)/[4(3+z)]$ and convolve with a geometric series. Use the central binomial coefficients and Stirling's formula for the leading term. Substitution of independent paths even at coincidence would miss the constant.
