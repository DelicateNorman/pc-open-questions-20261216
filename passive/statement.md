# Can one complete passive wave trace determine both a smooth sound speed and an unknown initial pressure?

### Field

Acoustics and mathematical physics — thermoacoustic tomography, inverse wave problems

### Statement

Settle the following smooth three-dimensional case of the joint uniqueness question of Knox and Moradifam [1, after Eq. (20)]; see also [2,3].

Let $B$ be the open unit ball in $\mathbb R^3$. A speed $c$ is smooth, real and strictly positive on $\mathbb R^3$, with $c-1\in C_c^\infty(B)$. Require nontrapping: for $H(x,\xi)=c(x)^2|\xi|^2/2$, every Hamiltonian trajectory with $\xi(0)\ne0$ has $|x(t)|\to\infty$ as $t\to\pm\infty$. The initial pressure $f$ is any nonzero real member of $C_c^\infty(B)$ and need not have a fixed sign. Solve on the **whole space**
$$
 c(x)^{-2}\partial_t^2 u-\Delta u=0,\qquad
 u(0,x)=f(x),\qquad \partial_tu(0,x)=0 .
$$
The only measurement is $u(t,\theta)$ for every $t>0$ and $\theta\in\partial B$. There is no prescribed boundary forcing or assumed relation between pressure and speed.

For any two admissible pairs, does equality of these measurements imply $c_1=c_2$ and $f_1=f_2$? Equivalently, since the source is unique at known speed, do distinct admissible speeds have disjoint ranges except for the zero record when the source spaces include zero?

### Best known result

Finch and Hickmann [3] connect range separation to interior transmission spectra and treat ordered profiles and the nontrapping radial class. Knox and Moradifam [1] derive a harmonic moment identity for nonzero weighted source mass. Kian and Uhlmann [4] obtain joint uniqueness under structural comparisons between the speeds, including local ordering. Kian and Liu [5] cover classes of piecewise constant inclusions. Moradifam [6] treats a prescribed constitutive relation; his November 2026 paper [2] explicitly says the general problem remains open and recovers sparse source locations and weighted amplitudes. We found no general resolution in the stated smooth class as of 17 December 2026 UTC.

Our attached partial results for review allow $d=c_1^{-2}-c_2^{-2}$ to change sign. For example, after interchanging indices if needed, suppose $d\ge0$ outside a concentric inner ball and on an open annulus surrounding that ball $\log^-d=\max(0,-\log d)$ belongs to $L^p$ for some $p>2$ (value $+\infty$ at zero). Then the ranges separate. The argument uses a meromorphic continuation, an energy comparison at large positive Laplace parameters and a subharmonic estimate. It does not require nonzero source mass. Conversely, for every prescribed finite Taylor order at zero, distinct nonradial speeds can match all those coefficients of the transformed trace for the same nonnegative pressure while their full records differ.

### Why it matters

In passive imaging the pressure encodes the event to be reconstructed, and the speed determines how its signal propagates. The question asks whether a single ideal acquisition can separate the two in principle without a second calibration or a material law [2,6].

### How an answer can be checked

A positive answer must exclude every nonzero common record, including sign-changing sources and nonordered nonradial speeds. A counterexample must verify smoothness, compact support, ray escape and exact equality for every receiver and all times. For example, equality of the Laplace traces on a positive open interval suffices by analyticity and uniqueness of the transform. Instability, a single transmission eigenvalue, a finite list of matching moments or a small numerical residual does not suffice. The attached verifier tests a finite-order example only; the full assertion needs expert proof review.

### Sources

1. C. Knox and A. Moradifam, [Determining both the source of a wave and its speed in a medium from boundary measurements](https://arxiv.org/pdf/1803.06750v3), Theorem 1.1 and discussion after Eq. (20).
2. A. Moradifam, [Localization of Sparse Passive Sources with Unknown Wave Speed from Low-Frequency Boundary Data](https://arxiv.org/pdf/2611.39884v1), 29 November 2026, abstract and §1.
3. D. Finch and K. S. Hickmann, [Transmission Eigenvalues and Thermoacoustic Tomography](https://arxiv.org/pdf/1306.5481v1), Definitions 2.2 and 2.6, Theorem 3.5, §§3–5.
4. Y. Kian and G. Uhlmann, [Determination of the sound speed and an initial source in photoacoustic tomography](https://arxiv.org/pdf/2302.03457v1), Theorems 2.1–2.2; [journal version](https://doi.org/10.1090/tran/9467).
5. Y. Kian and H. Liu, [Uniqueness and stability in determining the wave equation from a single passive boundary measurement](https://arxiv.org/pdf/2507.10012v3), Theorems 2.1–2.3.
6. A. Moradifam, [Simultaneous Recovery of the Initial Source and Sound Speed for the Wave Equation under a Constitutive Constraint](https://arxiv.org/pdf/2607.19799v1), July 2026, §§1–2.
