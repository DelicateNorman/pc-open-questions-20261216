# When are the isotherms regular?

Use the circle coordinate $S=z-\theta/\gamma$ from [transport.md](transport.md). Two elementary arguments let us dispense with a separate noncriticality hypothesis in two cases.

## Bounded distribution density

If the pushforward of area by a smooth map to the circle on the two-torus has a bounded density, the map has no critical point.

Take a local real lift at a putative critical point, with value $s_0$. A rank-one or zero Hessian is impossible. In coordinates diagonalizing the Hessian, Taylor's theorem gives
$$
|S-s_0|\le C(x^2+(|x|+|z|)^3).
$$
On a box of widths proportional to $\epsilon^{1/2}$ and $\epsilon^{1/3}$ this is at most $\epsilon$ for suitably small fixed proportionality constants. The area is of order $\epsilon^{5/6}$, inconsistent with the $O(\epsilon)$ mass of that arc. At a nondegenerate saddle, Morse coordinates give $S-s_0=xy$ with area density bounded below in a small coordinate box. The strip $|xy|<\epsilon$ in the box has area at least a constant times $\epsilon\log(1/\epsilon)$, again impossible. Remaining critical points would be nondegenerate extrema, isolated, hence finitely many by compactness. Each has gradient index $+1$, contradicting total index zero by Poincaré–Hopf. The gradient is a global vector field since local lifts differ by constants.

Thus if the area distribution of $S$ has a time-independent bounded density, it is a submersion at each time. Its smooth coarea density $M$ is then equal everywhere to a common smooth representative and is uniformly bounded. The uniqueness conclusion of [transport.md](transport.md) applies.

## A stationary or horizontally translating temperature

Suppose $\theta(x,z,t)=\theta_0(x-a(t),z)$ with smooth $a$. In the moving frame $S_0=z-\theta_0/\gamma$ satisfies
$$
\kappa\Delta S_0=(u(x+a(t),z,t)-a'(t)e_x)\cdot\nabla S_0
$$
at any fixed time. Thus $|\Delta S_0|\le C|\nabla S_0|$. We include a direct periodic argument showing $S_0$ has no critical points.

Let $h=\partial_x S_0-i\partial_z S_0$ and $\bar\partial=(\partial_x+i\partial_z)/2$. Then $\bar\partial h=\Delta S_0/2=q h$ for a bounded measurable complex function $q$: take the quotient wherever $h\ne0$ and zero elsewhere. Write $q_0$ for its spatial mean. Solve $\bar\partial B=q-q_0$ with periodic mean-zero $B$. For example take $B=4\partial\Delta^{-1}(q-q_0)$ with $\partial=(\partial_x-i\partial_z)/2$ using the periodic mean-zero inverse. Periodic elliptic $L^p$ regularity gives $B\in W^{1,p}$ for each finite $p>1$, hence a bounded continuous representative.

Now $\bar\partial(e^{-B}h)=q_0 e^{-B}h$ weakly by the Sobolev product and chain rules. On Fourier modes $e^{i(kx+lz)}$ the multipliers $(ik-l)/2$ are all distinct. The product is not identically zero since $\partial_z S_0$ has mean one. It must therefore be a nonzero multiple of one Fourier mode, which has no zeros. This proves the claim.

Consequently the distribution is stationary with a smooth bounded density, so the velocities agree. A stationary observed temperature even forces a stationary velocity: compare an arbitrary time translate with the original solution. A horizontally translating observation with constant speed forces the same translation law for the velocity, by combining time translation with a compensating spatial translation.
