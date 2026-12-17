# From conditional means to typical densities

Let $a=0.3179$, $b=0.3311$, $\delta=10^{-7}$. Fix any Gibbs measure in the [question](statement.md), not necessarily translation invariant. For a translate of the seven-square use the two local functions from [the certificate proof](density.md). Conditionally on the whole exterior,
$$
 {\mathbb E} F_L\ge a+\delta,\qquad {\mathbb E} F_U\le b-\delta.
$$
Each function takes values in $[-0.6,1.6]$ by the table bound, so the range length is at most $w=2.2$.

For an integer $r\ge1$ average the local functions over windows with lower-index corner in $Q_r=\{0,\ldots,r-1\}^2$. Denote either resulting average by $\overline F$ and the actual occupied fraction on $Q_r$ by $X_r$. Then
$$
 |\overline F-X_r|\le 13/r.
$$
Indeed each offset in the uncorrected window average shifts $Q_r$ by at most six in each direction, changing its density by at most $12/r$ (count sites lost or gained, not their sum). Each strip difference telescopes to two boundary lines. Both directions together cost at most $4\cdot30000/(200000r)$.

Split the anchors into 81 classes by their two coordinates modulo nine. Distinct windows in one class are at graph distance at least three. Conditional on everything outside their union, their fillings are independent: each constraint involves a star of diameter two, hence touches at most one of these windows, and uniform sampling on the union factorizes. In particular the conditional mean bounds still hold in each factor.

For an upper tail let $Y_z=F_U(z)-(b-\delta)$; for a lower tail use $Y_z=a+\delta-F_L(z)$, where the argument denotes the window anchor. For each class $C$ and $t\ge0$ the conditional version of Hoeffding's lemma and then averaging give
$$
 {\mathbb E}\exp\left(t\sum_{z\in C}Y_z\right)
 \le \exp(t^2 w^2 |C|/8).
$$
Use Hölder with exponent 81 on the product over the classes (no independence across classes). The moment generating function of the full sum is at most $\exp(81 t^2w^2 r^2/8)$. Optimizing the exponential bound, for any $s>0$,
$$
 \Pr\{X_r>b-\delta+13/r+s\ \text{or}\ X_r<a+\delta-13/r-s\}
 \le 2\exp\left(-\frac{2r^2s^2}{81w^2}\right).
$$
By summability for every positive rational $s$, almost surely
$$
 a+\delta\le\liminf_r X_r\le\limsup_r X_r\le b-\delta .
$$
The argument also applies to a deterministic sequence of shifted squares. It does not assert a simultaneous bound over all placements at a given size.

The same finite tail bound holds with a fixed compatible exterior for a finite Gibbs box containing all windows, for example $Q_{r+6}$: the conditional laws on the unions remain uniform. This gives a typical-density statement without assuming uniqueness of the infinite-volume limit. A single scalar density interval cannot distinguish two phases having similar densities.
