# A whole band on the two-vertex graph

**Claim for review.** In [the question](statement.md), take $p=1/2$,
$t=1$ and $H$ with zero diagonal and off-diagonal $-a$.
Then $A-S_{r_*}>1/100$ throughout $3/2\le a\le3$.
This is a normalized moment gap. It is not a claim about any optimal gap.

Set $k=a^2$. Here $b_t=1/(4+k)$. Conditional on the other site's
Cauchy variable $v$, the negative imaginary part by the Schur formula is
$e/(e^2+(f+V_o)^2)$, with
$$
 c=\frac1{1+v^2},\qquad e=1+kc,\qquad f=-kvc,\qquad
 D=(e+1)^2+f^2=4+(4+k)kc .
$$
Thus $e/(b_t D)=1+k/D$. In the [scalar identity](scalar.md),
$R=D/(e+1)^2\ge1$ and
$\chi(RU)\ge\chi(U)/\sqrt R$ by the formula for $\chi$.
Use the increasing convex function $(1-y)^{-1/2}$ and Jensen, first
conditionally. With $\mu=\mathbb E\chi(U)=2-4/\pi$ we get
$$
 A\ge\frac2\pi\int_0^{\pi/2}
 \sqrt{\frac{1+k/D}{1-\mu/\sqrt D}}\,d\theta,
 \qquad c=\cos^2\theta .
$$
Here $\theta=\arctan|v|$ is uniform. The integrand is increasing
in $\theta$.

For the field, by exchange symmetry and concavity, replacing its two
weights by $1/2,1/2$ can only increase the expected square root (average
the weights and their swap). The uniform average has the scalar law with
pin $4r_* b_t$ by [the pin identity](pinned.md). Consequently
$$
 S_{r_*}\le \mathbb E
 \left(1-\tfrac12\chi\left(\frac{(4+k)T}{8r_*}\right)\right)^{-1/2}.
$$
This upper expression decreases in $k$ and increases in $r_*$. At
$a=2$ the original weights are uniform, so this step is an equality.
All gamma expectations here have the form
$(2/\sqrt{\pi})\int_0^\infty e^{-x^2}g(x^2)\,dx$ with $g$ decreasing,
positive and at most $\sqrt2$.

## Two independent enclosures of these bounds

* [verify.py](verify.py) uses Arb at 112 bits. With the same gamma
  substitution it brackets $r_*$ strictly between 0.1205271316390378 and
  0.1205271316390380 by comparing $\mathbb E\chi(T/r)$ with $\mu$ at
  the two endpoints. The integral to 9 uses complex ball quadrature
  with analyticity checks for both square roots. A possible tail
  $\sqrt2\,\operatorname{erfc}(9)$ is included. For a coupling piece
  $[l,h]$, use $k=l^2$ and the upper root endpoint for the field.
  In the angular left sum take $D$ at $h^2$ in the denominator factor
  $1-\mu/\sqrt D$, and use the smaller endpoint value for $k/D$ in the
  numerator since its derivative has sign $4-k^2c$. This needs only
  the endpoints, even if a piece crosses the maximum.
  [band.json](band.json) uses 48 pieces and 256 angles.
* [integer.py](integer.py) works with integer multiples of $10^{-12}$,
  rational operations and integer square roots. It uses 96 pieces
  $[a/64,(a+1)/64]$ with integer $96\le a<192$, 512 left angles,
  the **lower** endpoint for the numerator $k$ in $k/D$, and the
  upper endpoint for both occurrences of $D$. For an upper bound on
  $c$ use $3.14159$ instead of $\pi$ and the degree-12 upper Taylor
  polynomial for cosine (alternating tail); square this nonnegative
  upper bound. The bounds on $\pi$ use Machin's identity with alternating
  series. All positive square roots use floor by integer square root,
  adding one unit when rounding up. All divisions round in the indicated
  direction, e.g. round $\sqrt D$ up then $\mu/\sqrt D$ down.
  For the Gaussian factor on $[0,4]$ use
  $(1-x^2/N)^N\le e^{-x^2}\le(1+x^2/N)^{-N}$ with $N=2^{24}$,
  by repeated squaring with outward rounding. The spacing is $1/2048$.
  A right sum with omitted positive tail proves
  $\mathbb E\chi(T/(61/500))>\mu$, hence $r_*<61/500$.
  Use this weaker root bound for the field, a left sum with
  $(1-\chi(v)/2)^{-1/2}=\sqrt{1+1/\sqrt{1+v}}$, and add $10^{-6}$
  for the tail: bound the integrand factor by 2 and insert $x/4\ge1$
  in the Gaussian integral beyond four.

The scripts bound the same continuum of couplings. Each needs fewer
than two hundred thousand angular evaluations for the supplied claim.
Their mesh minima are minima of **lower bounds**, not estimates of
the true minimum. The comparison steps above require analytic review.

## Diagnostic from the original laws

[diagnostics.py](diagnostics.py) integrates both Cauchy angles on the
Anderson side. On the field side let $h=2rt b_t$, $w=rW_{12}$.
Draw the first diagonal $d_1$ from the pivot law with parameter $h+w$;
given it draw the second Schur pivot $D_2$ with $k_2=h(1+w/d_1)$.
Then $\psi_2=k_2/D_2$, $\psi_1=(h+w\psi_2)/d_1$.
Each pivot is integrated in the normal coordinate in the pin note.
The omitted probability beyond $[-9,9]^2$ is at most $4\Phi(-9)$,
where $\Phi$ is the standard normal CDF (odd weights cancel in the two
tails, including conditionally). For $p\le1/2$ the omitted expectation
is at most $\sqrt{(1+t)4\Phi(-9)}$ by Cauchy–Schwarz and the unit mean.
The quadrature errors in this diagnostic are **not** certified and
the diagnostic is not used in either enclosure.
