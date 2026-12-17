# Linearization, symmetries and few distinct states

Use the [model in the question](statement.md), with coupling absorbed into the units of time. We work at a stationary configuration; the real frequencies can always be set to cancel the real velocities. Only the three imaginary equations at each oscillator constrain the configuration. Frequencies sum to zero by antisymmetry. By a group we mean all oscillators with identical phase modulo $2\pi$ and identical imaginary position. They necessarily have equal frequencies.

## Which eigenvalues to test

An edge from $j$ to $i$ contributes the differential of the pair interaction applied to the variation at $j$ minus the variation at $i$. On the subspace of collinear imaginary positions $v_i=s_i u$ with a fixed unit vector $u$, the flow in the plane $z_i=w_i+\mathrm i s_i$ has interaction $\sin(z_j-z_i)$. This plane is invariant. At a collinear configuration the **negative** Jacobian splits into:

* the realification of the complex Laplacian with weights $\cos(z_j-z_i)$;
* two identical real transverse Laplacians $B$ with weights
$$
 b_{ij}=\cos(w_j-w_i)\,h(|s_j-s_i|),\qquad h(r)=\sinh(r)/r,\quad h(0)=1.
$$

Indeed first-order perpendicular changes have zero radial derivative away from the origin and the vector interaction has derivative $\cos(w_j-w_i)I_3$ at zero separation. For either Laplacian the diagonal is the row sum of weights over other sites and the off-diagonal is minus the weight. The complex translation gives two real zeros. Each transverse block must be positive semidefinite with kernel exactly $\operatorname{span}\{1,s\}$: the two zeros are respectively translation and rotation, and $Bs=0$ is precisely the imaginary stationarity condition. Thus a complex-plane solution alone cannot certify attraction in the full model.

For repeated states the space splits into the subspace constant within groups and the direct sum of within-group zero-sum spaces. This follows by permutation symmetry or direct summation of the identical edge blocks. In particular it is necessary to test the group-constant subspace, on which the weight from group $i$ to group $j$ is multiplied by the population of $j$.

## A warning about equal spacings

Hsiao, Lo and Wang [1] impose equal gaps for three oscillators in §4.2. There the two gaps do evolve identically at equal spacing. But in applying this idea to more oscillators near their Eq. (102), equal initial gaps do not in general remain equal. Even for purely real descending phases with common gap $z$, the interaction contribution to the derivative of gap $i$ is
$$
 -\sin(i z)-\sin((N-i)z)
$$
by subtracting the two sums. For $N=4$, $z=\pi/3$ and arithmetic frequencies, the first two gap velocities differ by $\sqrt3/2$ (by $\lambda\sqrt3/8$ with the paper's coupling). We do not interpret a count for the planar equation (102) as a count for the full system.

For the three-site equal-gap case $x+\mathrm i d$, $d>0$, imaginary stationarity gives $\cos x\sinh d=-\cos(2x)\sinh(2d)$. The case $\cos x=0$ is impossible. If $\cos x<0$, the transverse vector $(1,-2,1)$ has negative energy. If $\cos x>0$, the complex Laplacian has eigenvector $(1,0,-1)$ with eigenvalue of real part
$\cos x\cosh d+2\cos(2x)\cosh(2d)=-\cos x\sinh d\tanh d<0$.
This concerns attraction to the symmetry orbit under unrestricted perturbations.

## Rank obstruction

Let $r$ be the affine dimension of the imaginary positions. On all sites form $B$ as above using $\|v_j-v_i\|$ in place of $|s_j-s_i|$. The constant vector and each coordinate vector are in its kernel, giving rank at most $N-r-1$. When $r<3$, variations in a fixed direction normal to the affine span give a transverse block exactly as before, hence $B$ must be positive semidefinite.

* At three distinct positions forming a noncollinear triangle, even with arbitrary multiplicities, the matrix on group-constant vectors vanishes by the kernel test. All three pairwise cosines would be zero, impossible for three unit vectors in the plane.
* For four oscillators, $r=3$ similarly requires all cosines to vanish. For $r=2$ a candidate must have $B=bb^T$ of rank one. For indices with $b_i\ne0$, multiply the unit circle vector at $w_i$ by the sign of $b_i$. These vectors have strictly negative mutual inner products because $h$ is positive. Four such vectors cannot lie on a circle (the consecutive angles would all exceed $\pi/2$). If any $b_i=0$, its phase vector is orthogonal to every other one, so the others are parallel up to sign. There cannot be another zero entry, and the other three cannot have negative mutual products after signing. This rules out noncollinear candidates for $N=4$.
* With two distinct states and unequal heights, the between-group cosine must vanish by stationarity. The complex Laplacian on the relative motion then has purely imaginary eigenvalue. With three states and just two distinct heights, both states at the repeated height must have zero cosine to the singleton height. They are antipodal to one another, giving a negative transverse direction. The all-equal height case is excluded by the question.

It remains for up to three groups only to treat three distinct collinear heights. This is done in [the three-group calculation](three.md). The rank argument does not exclude four distinct collinear states or more general configurations at five and six sites.
