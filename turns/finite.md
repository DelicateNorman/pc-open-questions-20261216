# Rewriting the cost and checking the long way around

References and notation are in [the question](statement.md).
The hopping restriction guarantees (H2') of [1] **also on the real
energy axis**. A real segment with a regular crossing contains $1$
or $-1$ strictly in its interior. Its total length $4\alpha\le1$
therefore precludes zero. Non-real segments avoid zero automatically.
The exponential potential has nowhere vanishing derivative and every
local logarithm continues along such a segment. We take the extension
domain to be the entire complex plane, with no univalence assumption.

For a complex number $z=\cos p$,
$(|z+1|+|z-1|)/2=\cosh(\Im p)$ by the half-angle identities.
Thus the interval integrand is exactly the absolute imaginary momentum
in [1, §10.1]. For an inverse point of $w$ the height is
$-\log|w|/\theta$, independent of the sheet. On each admissible part
of the energy segment, use its monotone real momentum coordinate in
[1, Lemma 10.2]. This gives the stated switch cost and the global
circle test. On energies with no crossing the sum of the interval
term and $\log\alpha$ gives the frozen potential, by [1, Lemma 4.2].

## A two-crossing chart outside the common-inverse criterion

Set $\alpha=1/4$, $\varphi=\pi/2$, $\theta=39\pi/20$, $E=X+iY$.
Suppose $0<Y<\sin(9\pi/20)$ and $|X|+\sqrt{1-Y^2}<2\alpha$.
The two crossings occur at angular displacements
$$
 s_1=\pi/2-\arcsin Y,\qquad s_2=3\pi/2+\arcsin Y.
$$
They are at positions $s_j/\theta$, the negative real coordinate
first. Both belong to the open sampled arc. Along the upper half-plane
chord from that first intersection to the second, continuous argument
**decreases** by $\pi-2\arcsin Y$. The real sampled positions instead
increase in argument by $\pi+2\arcsin Y$. These differences disagree by
$2\pi$. Thus there cannot be a common holomorphic inverse along the
whole segment giving both sampled positions, as would be supplied by
a univalent domain in [1, §10.6]. Each local inverse separately continues,
as required by (H2'). This does not mean that the formula is false.

Writing $A,B,C$ for the interval costs in order, the first crossing
can only use $p=0$ (cost $U$) and the second only $p=\pi$ (cost $W$).
The list of costs is
$$
 \mathrm{RDR}:A+C,\quad\mathrm{DRD}:B,\quad
 \mathrm{DDR}:U+C,\quad\mathrm{RDD}:A+W,\quad\mathrm{DDD}:U+W.
$$

## Finite comparisons

[verify.py](verify.py) uses 128-bit Arb arithmetic for the prediction.
At displacement $s$ let $z=(E-i e^{is})/(2\alpha)$. For integration
use
$$
 p=\pi/2+i\log(\sqrt{1-z^2}+iz).
$$
Along this path real $z$ occurs only at the two interior crossings,
where $-1<z<1$. On the slit plane the principal square root has
real part greater than $|\Im z|$ (square both sides, or use
$|1-z^2|>|z|^2-1$). Thus the indicated logarithm is analytic there.
The signs of $\Im p$ on the three intervals are $+,-,+$, since
$0<\Re p<\pi$. On the exterior chord portions $\log|w|$ is nonnegative
and its integrand is evaluated as half the log of
$(X-2\alpha\cos p)^2+Y^2$. In both quadratures square roots and logs
receive the complex analyticity flag. Overlapping balls are insufficient
to certify a strict inequality.

For the finite matrix the program uses leading principal determinants
$D_{-1}=0,D_0=1$,
$$
 D_{j+1}=(E-V(j/N))D_j-\alpha^2D_{j-1}
$$
from expansion along the last row. At precision $3N+160$ bits it
recomputes parameters from rationals and encloses the complex recurrence
including its geometric progression for $V$. It requires a nonzero
determinant ball and tests
$N\,|N^{-1}\log|D_N|-F|$ against the specified strict upper bound.
For the three [examples](examples.json) the upper bound is one and
$N=800$. The finite tests make no assumption on the size of this
difference at any other length.
