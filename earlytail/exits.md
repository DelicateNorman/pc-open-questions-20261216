# The direction of an exit and the sign threshold

Use the [cell model](statement.md). Let $W$ be the time from gate 0 to the first of gates $-1,+1$ visited, including returns to 0. The two neighboring cells with the two outer gates absorbing form a finite transient problem on accessible interior states: every such state can reach absorption, so $W$ has an exponential tail. Write $Y$ for the exit sign.

## Exit symmetry

Consider attempts starting at 0 and ending on the first visit to any gate after at least one jump. An attempt can fail by returning to 0. Every successful positive attempt stays inside the cell on the right and pairs bijectively with a successful negative one, by reversing its jump sequence and translating by one period to the left. The ratio of the products of jump rates is $\pi_b/\pi_a=e^A$ by telescoping. The total-time densities have the same ratio: integrate over the initial gate holding time and one holding time per internal visit. The initial escape rate is the same, and internal exponential factors are matched by reversing the order of the internal visits. This includes a direct step with no interior visits. Concatenating any number of failed attempts before the success preserves the ratio by the strong Markov property.

Thus $W$ and $Y$ are independent, with $\Pr(Y=1)/\Pr(Y=-1)=e^A$. Faggionato and Silvestri [1] relate such independence to fluctuation symmetry; here detailed balance in the cut cell enforces it even with several simple routes. No restriction to exponentially distributed **total** exit times is made.

## Random sum

Successive exits to a different gate give independent copies of $(W,Y)$ by translation. Let $K$ be the number of steps for the biased sign walk to hit $+1$. Then $T$ has the law of the sum of $K$ independent copies of $W$, independent of $K$. The tail of $K$ decays exponentially since $K>j$ implies nonpositive displacement after $j$ steps. Hence $T$ too has a finite exponential moment. For $p=\Pr(Y=1)$ the generating function $G(z)=\mathbb E z^K$ satisfies $G=z(p+(1-p)G^2)$ by conditioning on the first step and $G(1)=1$. Differentiating $\log G(e^s)$ at zero gives
$$
 \mathbb E K=c,\quad \kappa_2(K)=cB,\quad \kappa_3(K)=cB(3c^2-1),
 \qquad c=\coth(A/2),\qquad B=c^2-1.
$$

Put $X=W/\mathbb EW$, $v=\operatorname{Var}(X)$, $u=\mathbb E(X-1)^3$. Composing the cumulant generating functions gives
$$
 \frac{\kappa_3(T)}{(\mathbb ET)^3}=\frac{u+3Bv+B(3B+2)}{c^2}.
$$
The time to hit gate $m>0$ is a sum of $m$ independent copies of $T$, so the sign also applies to macroscopic winding thresholds.

## Universal exclusion

By Cauchy–Schwarz, $\mathbb E X^3\ge(\mathbb E X^2)^2=(1+v)^2$ and hence $u\ge v^2-v$. Therefore a negative third cumulant requires
$$
 v^2+(3B-1)v+B(3B+2)<0.
$$
The discriminant is $1-14B-3B^2$. Since $B=\operatorname{csch}^2(A/2)$ this implies
$$
 A>2\operatorname{arsinh}\sqrt{\frac{3}{2\sqrt{13}-7}}
 \simeq 4.074608 .
$$
The infimum can only be asserted to be at least the displayed value. Equality in the moment estimate would require a law supported on zero and one other value. This is impossible for the passage of a fixed finite network, but it gives no uniform separation for a sequence of networks. If one allows arbitrary nonnegative waiting laws independent of direction, a two-point law at $0,1+v$ with mean one realizes the lower moment exactly; the discriminant condition is then sharp by taking $v=(1-3B)/2$ for $B$ below the positive discriminant root. Strictly positive two-point laws approximate this example. Realization by thermally driven Markov cells is a further constraint.
