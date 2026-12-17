# What is used from the critical literature

Numbering follows [the question](statement.md). The [concentration](concentration.md) and [tensor](tensor.md) arguments are independent of any specific dipole construction. The [surface theorem](bubble.md) takes a spherical recovery sequence as input. Its conclusions are for **any** such sequence satisfying the stated hypotheses.

* Reference [3], Theorem 1.2 (journal pp. 5–6), gives the critical bi-Lipschitz approximation on $B(0,3)$, a Dirichlet excess $2\pi$, convergence of the determinant penalty and a unit jump of the third inverse component across $\Gamma$. Note the integrability hypothesis (1.8). Its Figure 3 illustrates an extension. An identity trace on $\partial B(0,4)$ is **not** a clause of that theorem.
* For the fixed-trace version in a ball of radius four, the relevant input is the account in [1, §2.2, Appendices A and B]. Specifically use the stated positive Jacobian, injectivity and full geometric image, the formula $F(v)=E_2(v)+2\pi$ and the recovery assertion immediately following it, together with Appendix B(i)–(iii) for the boundary and bi-Lipschitz conditions. Here $F$ adds twice the singular inverse variation. The inverse jump already accounts for its entire singular variation: the third component has singular variation $\pi$ on the sphere of area $\pi$, and the total singular variation is also $\pi$. A unit jump of the third component and equality of those variations force unit vector jump length and no other singular part. The two formulas in [bubble.md](bubble.md) are exactly the radial profiles of regions a and e in Appendix A.
* We use these as cited inputs, not an independent verification of the construction in those papers. We do not require the specific interpolation in Appendix C of [1] or assert that a recovery on a smaller ball automatically preserves prescribed values in a surrounding shell.

A concrete volumetric law within [1, (1.2), (1.4)] is $H(t)=t^{4/3}+t^{-1/4}$. It also satisfies the compact scaling bound of [tensor.md](tensor.md). The power inequalities are strict: $4/3<3/2$ and $1/4<1/3$. No claim here applies this dipole to a law for which the critical energy diverges.

## Two tests of the surface coefficient

An axial stretch $\Phi(y)=(y_1,y_2,2y_3)$ takes $\Gamma$ to a prolate spheroid. For $s$ the third component of the unit normal to $\Gamma$, the squared tangential Frobenius norm (sum of the two squared stretches) is $5-3s^2$, and the surface Jacobian is $\sqrt{4-3s^2}$. Since $\Gamma$ has area $\pi$ and uniform $s$ on $[-1,1]$ in normalized area, the direct-sequence excess is $4\pi$. The optimized excess is
$$
 2\pi\int_0^1\sqrt{4-3s^2}\,ds
 =\pi(1+4\pi/(3\sqrt3))<4\pi.
$$

A smooth twist rotates the two horizontal coordinates about the vertical axis by angle $\kappa(2y_3-1)$ at fixed height. It preserves volume and $\Gamma$. Its tangential differential in orthonormal frames is a shear of magnitude $|\kappa|(1-s^2)$: differentiate the azimuthal shift along a meridian and multiply by the radius of that latitude. Its direct critical excess is $\pi(2+8\kappa^2/15)$ but the optimized one remains $2\pi$. Both target changes have zero subcritical recovery excess under the hypotheses. These examples concern specified deformations, not global minimizers.
