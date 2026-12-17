# Finite replacement with two cumulative inequalities

Consider an interval $(0,L)$ with integrable vector of data $G$ (finitely many entries) and integrable scalar increments $R_i$, $i=1,2$. Let
$$
 C_i(z)=c_i+\int_0^z R_i(y)\,dy\le0\qquad(0\le z\le L).
$$
Assume that at each interior point at least one inequality is strict. At each endpoint assume either that one inequality there is strict or that near that end at least one increment has fixed weak sign almost everywhere. Then one may replace Lebesgue measure by a finite positive atomic measure in the interval preserving the integrals of $G,R_1,R_2$, with the same prefix inequalities in the order of the atoms. The atoms may be taken in any prescribed full-measure set. We can include the constant one in $G$.

## One inequality on a subinterval

Keep the initial and final levels $a,b\le0$ of that scalar inequality. Add two artificial points before and after this subinterval, with weight one and increments $a$ and $-b$. The augmented measure now has zero total increment and all cumulative increments starting at zero are nonpositive.

Write $R$ for the augmented increments and $\tau$ for the augmented measure. The two positive measures $R_-\tau$ and $R_+\tau$ have equal mass, and the former has at least as much mass in every prefix. Couple them by increasing quantiles: the negative point $x$ is always before the positive point $y$ almost surely, since the measures are mutually singular. Each element of coupled mass contributes the two-atom measure
$$
 \frac{\delta_x}{|R(x)|}+\frac{\delta_y}{R(y)} .
$$
This has zero total increment and all prefix increments nonpositive. Integration over coupled mass recovers $\tau$ away from $\{R=0\}$ by the marginal identities. On that zero set use the individual point masses integrated against $\tau$. This also covers vanishing coupled mass.

Normalize each of these one- or two-atom measures by its mass, putting the same factor on the mixing measure. The latter is finite because its total mass is that of $\tau$. Hence after overall normalization the data of $\tau$ are an average of the data of these probability measures. Include all desired functions (extended by zero at the artificial points), both increments on the original interval, and the individual indicator functions of the two artificial points. Integrability follows by applying the same decomposition to absolute values. The construction can omit any null set of ordinary points.

In finite dimensions an integrable barycentre belongs to the convex hull, not just its closure: in the relative interior this follows by approximating vertices of a small enclosing simplex in the affine hull; on the relative boundary a supporting hyperplane carries the distribution almost surely, reducing dimension. Separation first puts the mean in the closed hull. Thus Carathéodory gives an exact finite mixture of the normalized measures. Restore total mass. Both artificial atoms retain weight one and each paired contribution has nonpositive prefix increments, even when pairs interlace. Removing the artificial points gives the required replacement for one inequality.

## Both inequalities

Include $|R_1|,|R_2|$ in the data. On a short interval at either end use the one-inequality construction for the other coordinate: the fixed-sign coordinate remains monotone between its unchanged nonpositive levels. Choose the two end intervals disjoint. On the remaining compact middle interval $\max(-C_1,-C_2)$ has a positive minimum $\epsilon$ by continuity. Take a finite partition so fine that the integral of $|R_1|+|R_2|$ in each piece is less than $\epsilon$, using absolute continuity of the integral. On each piece one coordinate starts at or below $-\epsilon$; it stays nonpositive after any replacement preserving the variation bound. Enforce the other by the one-inequality argument. The original levels at partition points are unchanged, so concatenation proves the claim. All ordinary partition endpoints can be omitted as null sets.

At an endpoint where strict slack replaces the sign assumption, take the integral of the absolute increment of the slack coordinate over the end interval smaller than that slack. Preserve that integral and enforce the other inequality. For the right endpoint this works backwards because the end level is preserved. This construction needs no lower bound on the size of individual increments. It provides no a priori bound independent of the data on how fine the middle partition must be.
