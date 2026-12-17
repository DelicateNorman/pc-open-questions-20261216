# The normal trace on a flat patch

This establishes the local formula used in the [existence proof](existence.md) with the kernel convention of [energy.md](energy.md). It agrees with [4, §2.1] in the [references](statement.md). Take the body locally in $z>0$, outward normal $-e_3$. Normal pressure $p$ means a Cartesian traction $+p e_3$; $q$ is the tangential traction. Define the compliance $W(p,q)$ as the outward normal trace on the patch of the elastic displacement with just these tractions, all other forces zero and the same clamp.

We claim
$$
 W(p,q)=\frac{-a K*p + b L*q}{2\pi}+J(p,q),\qquad
 a=\frac{\lambda+2\mu}{2\mu(\lambda+\mu)},\qquad
 b=\frac{1}{2(\lambda+\mu)},
$$
where $J:X^*\times (X^2)^*\to X$ is compact. Both $a,b$ are positive.

For the whole half-space, rotate a nonzero planar frequency to $(k,0)$, $k>0$. In the longitudinal and vertical directions write the displacements as $(A+Bz,C+Dz)e^{-kz}$. The Navier equations give $B=-k(\lambda+\mu)(A+iC)/(\lambda+3\mu)$ and $D=iB$. Applying minus the third column of stress gives
$$
 \binom{\widehat q_1}{\widehat p}=
 \frac{2k\mu}{\lambda+3\mu}
 \begin{pmatrix}\lambda+2\mu&-i\mu\\i\mu&\lambda+2\mu\end{pmatrix}
 \binom A C .
$$
Inverting and taking $-C$ gives multiplier $-a/k$ on $p$ and $ib/k$ on the longitudinal component of $q$. Transverse traction gives transverse displacement $\widehat q_2 e^{-kz}/(\mu k)$, without normal displacement. This proves the kernel signs.

Here is a localization justification including the contact rim. The half-space field $U$ just constructed depends boundedly on the data in $H^1$ on bounded half-balls. For frequencies $k\ge1$ its Fourier magnitude is bounded by a constant times $(1+kz)e^{-kz}(|\widehat p|+|\widehat q|)/k$ and that of its gradient by the same bound without $1/k$. Integrating the squared bounds in $z$ uses precisely the high-frequency negative half-norm. For $k<1$, the transforms of the supported data are uniformly bounded by the dual norm; $1/k$ is locally integrable in the frequency plane, so inverse transformation bounds field and gradient pointwise for bounded $z$. The weak equations with compactly supported test fields follow by Fourier integration for smooth tractions and passage to the limit by mollification on the plane.

Choose a smooth scalar cutoff $\chi$ supported in the flat neighborhood, equal to one around the **closed** patch, away from the clamp, and extend $\chi U$ by zero outside that neighborhood in the body. In the elastic form, replacing $a_{\rm el}(\chi U,v)$ by $a_{\rm el}(U,\chi v)$ leaves terms of the types
$$
 \int (\partial\chi) U\,\partial v,\qquad \int (\partial\chi)\partial U\,v
$$
with fixed tensor coefficients. These are compact as maps of the traction data into $V^*$: use Rellich on $U$ for the first type, and the adjoint of the compact local embedding of $V$ into $L^2$ for the second. The form with test $\chi v$ gives exactly the prescribed loads. Applying the bounded inverse of the clamped elastic form to the residual, then tracing, proves compactness of $J$. No regularity of the mixed boundary problem at the clamp edge beyond its energy estimate is used.
