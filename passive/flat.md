# A nonradial contrast silent in two low tests

Use $r=|x|$, $z_0=|x_3|$ (a spatial coordinate, not the Laplace parameter). Write $b_R=\exp(-1/(R^2-r^2))$ for $r<R$ and zero otherwise. Take $a=\exp(-8z_0^{-1/3})$ off the plane $x_3=0$, extended by zero on it. Set
$$
 H=a(b_{3/4}-C b_{1/2}),\quad
 C=\frac{\int a b_{3/4}}{\int a b_{1/2}},\qquad
 n_1=1+\epsilon\Delta H,\quad n_2=1-\epsilon\Delta H .
$$
The functions are smooth; fix a sufficiently small $\epsilon>0$ for positivity and nontrapping, as in [finite.md](finite.md). The contrast $d=2\epsilon\Delta H$ has compact Poisson potential $G=2\epsilon H$. Thus all its harmonic moments vanish, and $\int G(n_1+n_2)=0$ because $\int H=0$. Both [speed-only tests](moments.md) pass. However the speeds cannot produce a common record for any two nonzero sources.

## Sign estimate

For $1/2<r^2<9/16$, put $w=9/16-r^2$ and $t=z_0^{-1/3}$ off the plane. Then $H>0$, $0<w<1/16$ and
$$
 \frac{\Delta H}{H}
 =\frac{4r^2}{w^4}-\frac{8r^2}{w^3}-\frac6{w^2}
 +\frac{64t^8-32t^7}{9}-\frac{32t}{3w^2}.
$$
The first three terms multiplied by $w^4$ exceed $3/2$. If $z_0\ge1/4$, then $1\le t<2$, so the fourth term is nonnegative and the last costs at most $(64/3)w^2$ after multiplication. If $0<z_0<1/4$, bound the fourth term below by $32t^8/9$. Completing the square in $t^4 w^2$ bounds the last two terms together, after multiplication by $w^4$, below by $-8t^{-6}=-8z_0^2$. Thus $\Delta H/H>w^{-4}$ throughout this shell off the plane.

Use any smaller open annular layer with closure in the shell, and cut off radially there from one to zero. On that layer $\log^- d$ is bounded by a constant plus $8z_0^{-1/3}$, so $p=5/2$ works. The [layer criterion](layers.md) separates the full observations. Any positive inverse power of $d$ is nonintegrable near the plane in this layer, by exponential flatness.

The zero plane runs from the core to the exterior. Indeed at the origin $b_{3/4}-C b_{1/2}<0$: on $r<1/2$ the ratio $b_{3/4}/b_{1/2}$ is strictly increasing in $r$, and $C$ exceeds its minimum by integration. Along the third axis sufficiently close to the origin, $\Delta H<0$ off the plane: the term from $a''/a$ grows as $(64/9)t^8$, multiplying that strictly negative factor, and dominates the bounded radial derivatives and the $O(t^4)$ first-derivative multiplier. Thus the origin belongs to the closure of the negative set. Any smooth compact cutoff equal to one there must have nonzero gradient somewhere on the zero plane on its way to the exterior. A strictly positive minimum on its gradient support is impossible. This demonstrates the purpose of the logarithmic estimate.
