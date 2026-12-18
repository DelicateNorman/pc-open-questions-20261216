# An open set of lenses with maximum 31 over the entire source plane

## Claim for review

Take the lens parameters of the first example $W_{\rm col,31}$ of [Jung, pp. 1–2](https://doi.org/10.5281/zenodo.25340120), namely
$$
 A=(1711,5361)/1000,\quad B=(704,2676)/1000,\quad
 M=(6886191,1474379)/457000,\quad
 N=(21903/4570,838/2285),\quad \beta=457/557 .
$$
We allow **every** complex source $w$. At most 31 distinct physical images occur, even counting degenerate ones, and 31 simple images occur at zero. In fact this maximum over sources holds throughout some open neighborhood of the lens in the full space of positive masses, planar pole positions and distance ratio. We give no numerical radius and no claim for arbitrary lenses. Jung's collinear theorem concerns a different slice: varying collinear lenses **and a source on that same line**.

## Obstruction

Use the [real resultant](criterion.md) $R(h;s,t)$, with $s+it=w$. If a real polynomial $p$ has only real roots, then for $\Im z>0$
$$
 \Im(p'(z)\overline{p(z)})=-\Im z\, |p(z)|^2
   \sum_{p(r)=0}\frac{1}{|z-r|^2}\le0
$$
where roots are counted with multiplicity. This is just the logarithmic derivative. A **strictly positive** value excludes both the zero polynomial and real-rootedness. For the resultant that implies at most 31 physical images, including at projection collisions or a drop in degree.

## Four compact squares

The lens is real, so conjugating an image conjugates the source. It suffices to cover the same-sign quadrants, including the axes. For each $\sigma=\pm1$ take
$$
 (s,t)=\sigma\frac{u}{1-u}(1,v)\quad\text{or}\quad
 (s,t)=\sigma\frac{u}{1-u}(v,1),\qquad 0\le u<1,\quad 0\le v\le1.
$$
Here $v$ is a chart variable, not the previous elimination variable. Set $p(h)=(1-u)^{17}R(h;s,t)$. A term $R_{ij}(h)s^i t^j$ becomes
$$
 R_{ij}(h)\sigma^{i+j}u^{i+j}(1-u)^{17-i-j}v^\ell
$$
where $\ell=j$ in the first chart and $i$ in the swapped chart. This polynomial extends to the closed square.

Each record in [cover.json](cover.json) has the form
$[[a,b,n,m],[c,d,e]]$. It specifies
$$
 [a,a+1]/2^n \ \times\ [b,b+1]/2^m,\qquad z=(c+id)/e,\qquad d,e>0.
$$
The four arrays are in order negative unswapped, negative swapped, positive swapped, positive unswapped. Within each array the rectangles are inside the unit square with pairwise disjoint interiors and total area one. This covers the **closed** square since the finite union is closed and any nonempty relatively open complement has positive area.

On each rectangle we certify $\Im(p'(z)\overline{p(z)})>0$ throughout, with the witness $z$ held fixed. Specifically substitute
$$
 u=\frac{a+(a+1)X}{2^n(1+X)},\qquad
 v=\frac{b+(b+1)Y}{2^m(1+Y)}
$$
and multiply by $e^{66}(2^n(1+X))^{34}(2^m(1+Y))^{34}$. The resulting polynomial has **all** $35^2$ coefficients positive. This proves positivity in the interior and also at endpoints, by taking constant or leading coefficients in either variable. The [actual checks](README.md) use 124, 33, 74 and 79 boxes. All finite sources are covered, not merely a grid of test points.

## Stability under moving the lenses

Use the unnormalized determinant when varying lens parameters. Its coefficients are polynomial in the real lens data. Normalizing by a nonzero real constant at the reference lens only changes each sign polynomial there by a positive factor. The uniform degree bounds 33 and 17 from [the criterion](criterion.md) ensure the same finite coefficient tests still make sense throughout parameter space. All strict tests persist simultaneously in some open neighborhood. This certifies both same-sign quadrants there. For opposite signs, conjugate **both** the source and the lens, restricting the neighborhood to its intersection with its conjugate. This still contains the real reference lens and is open. No reflection symmetry of the perturbed lens itself is needed.

Finally [count.py](count.py) gives a squarefree degree-33 polynomial with 31 real roots at zero source for the reference lens. Thus 31 simple images persist at that same source in some possibly smaller open neighborhood by the real implicit function theorem. Together these arguments prove the claim. A separate rational example with noncollinear poles is included as a finite test, not asserted to lie inside the unspecified neighborhood.
