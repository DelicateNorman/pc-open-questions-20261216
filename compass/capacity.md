# Normalizations and bounds for lattice capacity

Use the [question](statement.md) conventions, $G=(-\Delta)^{-1}$ with Fourier symbol $(2\sum_{j=1}^3(1-\cos k_j))^{-1}$, and $\mathcal E(u)=\sum_{x,j}(u_{x+e_j}-u_x)^2$. Put
$$
 C_R=\inf_{u=1\ \text{on } B_R}\mathcal E(u)
     ={\bf 1}^{T}G_{B_R}^{-1}{\bf 1},\qquad
 a=G_{B_R}^{-1}{\bf 1}/C_R.
$$
The infimum uses finitely supported real lattice functions. In a finite enclosing box with zero exterior, minimizing at fixed values on the block gives the Schur complement of the Dirichlet Laplacian. Its inverse is the block of the box Green function. Exhaust space and use transience (the killed walk Green functions increase entrywise to $G$); the limiting block is positive definite by Fourier integration. This also proves $\sum_x a_x=1$ and $a^T G_{B_R} a=1/C_R$.

In the normalization of [1, (40)–(42)] there is a useful finite sandwich for the cube:
$$
 4\pi\le\kappa\le4\pi\sqrt{3},\qquad
 \kappa R\le C_R\le\kappa(R+1/2).
$$
The first bounds follow by enclosing balls and the capacity $4\pi r$ of a radius-$r$ ball (use the exterior profile $r/|x|$, or Cauchy–Schwarz on each ray). For the lower bound on $C_R$ interpolate $u$ trilinearly on each unit cell. Each partial derivative interpolates the four parallel edge increments with convex weights. Squaring and integrating costs at most one fourth the sum of those squared increments; each edge belongs to four cells. The interpolant is one throughout the solid cube. Dilating slightly then mollifying shows its energy is at least the smooth-test capacity $\kappa R$ by scaling.

Conversely take a smooth compactly supported function equal to one near the cube of radius $R+1/2$. Average over each unit cell centered at a lattice site. The resulting values are one on $B_R$. Each increment is an average of the corresponding derivative over that cell and a shift $s e_j$ with $s$ uniform in $[0,1]$. Jensen and the tiling at each fixed shift bound their total energy by the continuum energy. Taking the infimum proves the upper bound.

## A certified input for finite examples

In three dimensions $G(0)=(1/6)\sum_{j\ge0}p_{2j}$, where $p_{2j}$ is the simple random walk return probability. This follows by pairing positive and negative values of $\chi=\sum_i\cos k_i/3$ in the Fourier integral and expanding $1/(1-\chi^2)$. Counting opposite steps along each axis gives
$$
 p_{2j}=\frac{(2j)!}{36^j}\sum_{a+b+c=j}(a!b!c!)^{-2}
 =\frac{\binom{2j}{j}}{36^j}\sum_{k=0}^j\binom{j}{k}^2\binom{2k}{k}.
$$
For $j\ge1$, integrate $\chi^{2j}$ on the positive half of the Brillouin zone and double. Use $1-\chi\ge 2|k|^2/(3\pi^2)$ on $[-\pi,\pi]^3$ and dominate by a Gaussian integral on $\mathbb R^3$ with exponent $-4j|k|^2/(3\pi^2)$. Thus $p_{2j}\le (3\pi)^{3/2}/(32 j^{3/2})$. The tail after $j=64$ is at most $(3\pi)^{3/2}/128$ before division by six. [Two](verify.py) [calculations](rational.py) give $G(0)<0.281$.
