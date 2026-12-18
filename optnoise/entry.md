# Centered projection entries

On the infinite line let $H=U^\dagger P U$ for $L\ge1$ alternating layers in either order, and $P$ the step at zero. For $p\ge2$ fixed, write $q_i=EH_{ii}$. Then
$$
 \|H_{ij}-q_i\delta_{ij}\|_p
 \le C_p(L+1)^{-1/4}\exp[-c_p(i^2+j^2)/(L+1)]. \tag{2}
$$
This statement also applies to time-reversed circuits with adjointed gates, since the inverse Haar gates are independent Haar. Cones that cannot reach the cut from a given site leave a deterministic row of this projection.

We use the martingale bound $\|\sum D_b\|_p^2\le(p-1)\sum\|D_b\|_p^2$ for real differences and twice this constant for complex ones. Indeed for real $X,Y$ the second derivative of $\|X+tY\|_p^2$ is bounded by $2(p-1)\|Y\|_p^2$: differentiate, drop the nonpositive term and apply Hölder to $E|X+tY|^{p-2}Y^2$. One may add a positive constant inside the outer power and then send it to zero. The first derivative at zero vanishes for a martingale increment $Y$ over a past sum $X$. Integrate and iterate.

Reveal the gates in forward order, one at a time. Averaging all remaining gates **backwards** on $P$ keeps it diagonal, replacing each pair of values by its average. Thus $EH$ is diagonal. For a gate at $y$ after $r$ layers let $b=L-r$. The difference of the two future-averaged values at its outputs has magnitude at most
$$
 C b^{-1/2}\exp(-c y^2/b).
$$
For $b=1$ only the crossing gate can have nonzero difference. Otherwise the two adjoining next centers differ by two, and the averaged final step profile is the simple-walk convolution of a step (possibly one half-weight tie at the origin) for $b-2$ moves. Taking the difference leaves at most two point masses, so the bound follows from the binomial estimate in [spread.md](spread.md).

Let $u_i,u_j$ be the two incident column restrictions at this gate. The martingale increment is
$u_i^\dagger (g^\dagger M g-\tfrac12\operatorname{Tr}(M) I)u_j$
where $M$ consists of those two future values. Other gates in the layer are disjoint. Its $L^p$ norm is at most
$$
 C_p b^{-1/2}e^{-c y^2/b}
 (r+1)^{-1/2} e^{-c_p((y-i)^2+(y-j)^2)/(r+1)}
$$
by Cauchy–Schwarz and (1) on each squared incident norm. No independence is needed here.

Put $a=r+1$. Square this estimate. Half the exponential yields the desired spatial decay by $y^2/b+(y-i)^2/a\ge i^2/(a+b)$ and similarly for $j$, adjusting constants. Summing the remaining Gaussian in $y$ costs at most $C_p\sqrt{\min(a,b)}$. Finally
$$
 \sum_{a+b=L+1,\ a,b\ge1}
 \frac{\sqrt{\min(a,b)}}{ab}\le C (L+1)^{-1/2}
$$
by dividing at the midpoint. The martingale bound proves (2). All sums of relevant differences are finite by propagation.
