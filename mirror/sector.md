# Why a familiar resonant model misses the mixed wall

A tempting strategy is to use the pure magnetic spherical ansatz on the full Einstein cylinder (Chatzikaleas–Smulevici, Eq. (1.8); von Terzi, Eqs. (4.7)–(4.8); see [sources](statement.md)). Here is an obstruction even before any averaging.

On an angular chart write this connection in the usual singular angular gauge as
$$
 A=W T_1 d\theta + (\cos\theta\,T_3+W\sin\theta\,T_2)d\phi ,
 \qquad [T_i,T_j]=\epsilon_{ijk}T_k,\quad W=W(t,\chi)\in\mathbb R .
$$
Assume a smooth solution up to the wall with this form for all positive times. Then $F_{t\chi}=0$ and $F_{\theta\phi}=(W^2-1)\sin\theta\,T_3$. The wall condition $P_n=0$ forces $W^2=1$ there. So its boundary value is a fixed sign $a$; in particular $W_t=0$ there. Then $Q_{\rm tan}=0$ forces the mixed spatial components $F_{\chi\theta},F_{\chi\phi}$ to vanish, hence $W_\chi=0$ there.

The reduced equation is
$$
 W_{\chi\chi}-W_{tt}=(W^3-W)/\sin^2\chi.
$$
With $z=\pi/2-\chi$ treated as evolution time, $W-a$ solves a linear wave equation with potential $(W^2+aW+a^2-1)/\cos^2 z$ and zero Cauchy data at $z=0$. For each $z<\pi/2$, $t>z$, the backward triangle to the wall is compact in $\chi>0,t>0$; the potential is bounded there. Ordinary one-dimensional wave uniqueness on this triangle (or the energy estimate with a mass term and Gronwall) gives $W=a$. Thus for $t>\pi/2$ the curvature vanishes everywhere by smoothness. Conservation forces it to vanish at all times.

This excludes that particular reduction, not general equivariant fields. In particular a long trajectory in the resonant model associated to that ansatz is not a witness for our question.
