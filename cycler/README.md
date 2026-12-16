# A saddle-center with a vertically stable neighborhood

[Problem and sources](statement.md) · [Return map proof](fold.md) · [Research excerpts](trace.jsonl)

**Partial result for review.** In the equal-mass circular restricted problem there is a local saddle-center of primitive symmetric $(1,1)$ cyclers. Its Jacobi constant is about $3.634060155175$. The local elliptic side sufficiently near birth is also vertically stable. The [proof](fold.md) extends this local conclusion to all mass ratios sufficiently close to equality. This does **not** establish maximality on an entire component or answer the universal question. No assertion of priority is intended.

## Reproduction

Python 3.12.3, python-flint 0.9.0. From this directory run:

~~~text
python3 -B verify.py
python3 -B controls.py
~~~

The first is a fixed, self-contained interval proof, with no stored numerical integration data. It takes about half a minute on the test machine. The second exercises the acceptance conditions, including singular and uncertain Jacobians, a root on the boundary, failures of the geometric tests, and vertical resonances. For a separate **nonrigorous** comparison using SciPy 1.18.1 and NumPy 2.5.5, run:

~~~text
python3 -B regular.py
~~~

## What is enclosed

Use the coordinates in [the proof](fold.md). At equal masses take $x(0)=A$, $y(0)=0$, $u(0)=B$, with
$$
v(0)=-\sqrt{A^2+1/|A+1/2|+1/|A-1/2|-C-B^2}.
$$
The perpendicular shot has $B=0$. Use independent unknowns $(A,C,T)$, with $T$ the quarter time. The closed box has half-width $10^{-24}$ in each variable and exact decimal center

~~~text
-0.5150314471971521041284804276136673231872
 3.6340601551749855565034553006019302838210
 0.7497639102866850553757164842637366932042
~~~

Let subscripts on the flow denote derivatives at fixed time. At time $T$ solve
$$
L=(x,v,G)=0,\qquad G=u v_A - \dot v x_A .
$$
The return to $x=0$ has $u>0$. After varying the hit time to keep $x=0$, the second section coordinate $F=v$ satisfies $F_A=G/u$. Thus at the root
$$
b=y_B-v x_B/u,\quad F_C=v_C-\dot v x_C/u,\quad
F_{AA}=(G_A-G_T x_A/u)/u .
$$
The code computes $G_T=\dot u v_A+u(\dot v)_A-\ddot v x_A-\dot v u_A$ using the directional derivative of the vector field.

The point and box integrations each use 100 steps. With $M$ a verified invertible point preconditioner, the verifier bounds each row's
$$
\sum_j |(I-M L')_{ij}|+|(M L(\text{center}))_i|/10^{-24}<1 ,
$$
using the Jacobian on the box. The largest observed upper bound was below $1.4\cdot10^{-13}$. The map $z\mapsto z-M L(z)$ is a contraction taking the closed box into its interior; its unique fixed point solves the equations. The proof uses ball comparisons, not the printed decimals.

| Quantity | Value (rounded) |
| --- | ---: |
| $b$ | 0.04596686637 |
| $F_C$ | 2.563175269 |
| $F_{AA}$ | 1503.349284 |
| $-F_{AA}/F_C$ | −586.518332 |
| Vertical full-period index | −0.953763951 |

[verify.py](verify.py) requires strict positive signs in the first three rows, curvature between −587 and −586 and vertical index between −0.954 and −0.953. See [fold.md](fold.md) for the unrestricted planar return, the vertical index and the extension in mass ratio.

The tubes give $r_i^2>0.00022$ throughout. They prove $y<0$ after launch up to the hit (on the initial step use $v<0$), and on every step either $x<0$ or $u>0$. Thus each zero of $x$ crosses in the positive direction; the final one is the only one. Reflecting gives exactly one crossing of each outer section with the specified sign and just one passage each way across $x=0$. The return at $4T$ is primitive since its initial section occurs only once per period. The orbit is internal: on radius $6/5$ the maximum of $2\Omega$ is $(6/5)^2+1/(6/5-1/2)+1/(6/5+1/2)<7/2$ by convexity in $x$, so this circle is forbidden.

This verifies the inner-passage condition too: $l=0$, and $2\Omega(0,y)=y^2+2/\sqrt{1/4+y^2}$ is below $7/2$ on $1/2\le |y|\le 6/5$ (its only interior critical radius there is a minimum). Therefore the crossing has $|y|<1/2$. From there towards zero the expression increases, starting strictly above $C$ because $u>0$.

## Error control

[flow.py](flow.py) propagates coefficients in the **parameter** monomials $1,\Delta A,\Delta C,\Delta B,\Delta A^2,\Delta A\Delta C$ about $B=0$. The omitted monomials form an ideal; the retained slots are exact differential equations for derivatives, with a factor of $1/2$ in the square coefficient. Two independent vertical initial columns $(1,0)$ and $(0,1)$ evolve with the tidal coefficient $-(r_1^{-3}+r_2^{-3})/2$.

Each step of length $h$ first encloses the extended ODE by finding a box $D$ with $Y_0+[0,h]f(D)$ strictly inside $D$. The right side is smooth there (both squared distances positive), so continuation and the first-exit argument justify the tighter image as a tube. The step selection uses floating point only to propose a dyadic length. Every step is checked; the last step uses the remaining time interval.

In normalized **time** $\tau=(t-t_0)/h$, the step uses terms through order $N-1$ at the initial box plus the order-$N$ coefficient evaluated on the entire tube, by Taylor's theorem component by component. Here $N=51$ for the center and 43 for the box. For squared distance $r$ and $g=r^{-3/2}/2$, differentiate $2rg'=-3gr'$ to obtain
$$
2k r_0 g_k=-\sum_{j=1}^k(2k+j)r_j g_{k-j}.
$$
This is an identity of time coefficients in the parameter algebra. All enclosures use Arb at 264-bit working precision.

## Separate check

[regular.py](regular.py) instead makes the Levi-Civita change $x+1/2=p^2-q^2$, $y=2pq$, $dt=(p^2+q^2)\,ds$ and uses the canonical Hamiltonian multiplied on the energy shell by $p^2+q^2$ after adding $C/2$. It computes section derivatives by complex perturbations with hit-time correction, differences the first derivative at two spacings, and multiplies reversal matrices directly. It recovers the table above and, independently, the journal's Table I equal-mass period 2.930671187154 and indices −0.5989, −0.8281. The period 8.792013561462247 in the arXiv v3 equal-mass row is three times the primitive one. The Table I example and the certified fold are **different** initial conditions. We do not certify a connecting path.
