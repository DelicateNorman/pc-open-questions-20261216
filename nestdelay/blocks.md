# A three-axis bound in the joint regime

Again set $a=\sqrt\delta\downarrow0$, $ma\to\infty$. We claim
$$
 \liminf\frac{-\log F_m(a^2)}{ma}\ge\sqrt{3/2}.
$$

## Block compression of the gap indices

Fix $C>0$ and a nonnegative integer truncation $k$. Take $l=\lfloor C/a\rfloor$ and $b=\lfloor(m-1)/l\rfloor$ full blocks each of length $l$ in the folded half-chain. Use only the corresponding $bl$ entries of **each** list in [fold.md](fold.md). Keeping a subset decreases the positive quadratic form. In each such block replace the lowering prefixes by their deviations from the block mean. This can only further decrease the form: at word length $r$ the vector of all outputs, indexed by the ordered list of gap labels, has an orthogonal projection applied in each of the $r$ indices, since the evaluation of a word is multilinear. This also explains why the factorial weights are unchanged.

Centering kills the common contribution of all preceding sites in each block, leaving only within-block prefixes. Operators on different blocks commute and the Hilbert–Schmidt spaces factor. Grouping words by the blocks of their letters produces precisely the product of their reciprocal factorials. Keep only words of total degree at most $k$ **within each block**, not across all blocks. The extended form is then the tensor product of $b$ copies of the uncompressed centered block operator of [gaussian.md](gaussian.md) with the identity on unused spins. This argument uses the full sum (1), whose restriction to the singlets has vanishing higher terms. Equivalently, after centering any longer word still lowers spins on disjoint left and right lists in the original picture and vanishes on a singlet if it uses more than $m$ letters.

Call the block operator $H_z\ge I$. Rotate its lowering axis to $x,y$ to obtain $H_x,H_y$. All use the same rotation over the blocks. For invariant matrices $T$, the three product forms have identical expectation because $T$ is fixed by global spin conjugation. Thus on invariant vectors the full metric dominates, as quadratic forms,
$$
 D_b=\tfrac13\big(H_x^{\otimes b}+H_y^{\otimes b}+H_z^{\otimes b}\big)
$$
with the unused factor understood. No independent rotation within each block has been assumed.

## Tensor-compatible geometric mean

For strictly positive matrices write
$$
 A\#_t B=A^{1/2}(A^{-1/2} B A^{-1/2})^t A^{1/2},\qquad
 M(A,B,D)=(A\#_{1/2} B)\#_{1/3}D.
$$
The weighted mean commutes with taking tensor powers and with simultaneous inversion. It is monotone in each argument: by the scalar integral for $x^t$ and spectral calculus the binary mean equals
$$
 \frac{\sin(\pi t)}{\pi}\int_0^\infty
 s^{t-1}(A^{-1}+s B^{-1})^{-1}\,ds,\quad 0<t<1 .
$$
It lies below the weighted arithmetic mean by the scalar bound applied after congruence. Hence $D_b\ge M(H_x,H_y,H_z)^{\otimes b}$. Bounding the variational denominator this way and then allowing **all** trial matrices, not just invariant ones, gives
$$
 F_m(a^2)\le
 \big\langle I_l,M(H_x^{-1},H_y^{-1},H_z^{-1}) I_l\big\rangle^b . \tag{3}
$$
Here $I_l$ is the unit vector represented by the identity matrix on $l$ spins, and the scalar product uses normalized trace. We have not replaced an inverse of a compression by a compression of an inverse as an equality.

## Computing the one-block bound

Add $\epsilon I$, $\epsilon>0$, to each inverse in (3). This gives an upper bound and keeps the functional calculus of the means on fixed compact intervals away from zero: all arguments and intermediate means are between $\epsilon I$ and $(1+\epsilon)I$ by monotonicity. Now $l\to\infty$, $l^2a^2\to C^2$. The bounded-operator result of [gaussian.md](gaussian.md) gives the limit of the regularized scalar as
$$
 E\left[\prod_{n=x,y,z}
  \big(E_k(C^2 Z_n(B^0))^{-1}+\epsilon\big)^{1/3}\right],
 \qquad B^0(t)=B(t)-\int_0^1B(s)\,ds.
$$
These are three axes of the **same** Brownian path, because all block observables act on the same matrix space. Since $b/(ma)\to1/C$, taking negative logs gives a lower bound on the liminf by minus the log of this expectation divided by $C$. Send $\epsilon$ to zero, then $k$ to infinity by dominated convergence. The three transverse squares sum to twice the full squared norm, so the expectation becomes
$$
 E\exp\!\left(-\tfrac{C^2}3\int |B^0|^2\right)
 =\left(\frac{\sinh(C\sqrt{2/3})}{C\sqrt{2/3}}\right)^{-3/2}.
$$
Indeed the centered covariance in one component on the mean-zero subspace is the inverse of the Neumann Laplacian there: for a zero-mean test function the Brownian covariance solves $-u''=f$ with $u'(0)=u'(1)=0$, then centering fixes the additive constant. Its eigenvalues are $(j\pi)^{-2}$ for $j\ge1$. Integrate the Gaussian modes and use the Euler product for sinh. Lastly send $C\to\infty$, yielding the claimed constant. All block and regularization parameters were held fixed during the simultaneous chain limit. This is one-sided: discarding the means and relaxing the space of trial vectors need not be lossless.
