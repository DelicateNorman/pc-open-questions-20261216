# How large can the transverse permittivity of a uniaxial composite be in the MC normal direction?

### Field

Electromagnetism — quasistatic homogenization and optical composites

### Statement

Determine the sharp upper bound on the transverse response in the following direction of the complex plane. This is a single support value of the open optimal-bounds problem posed by Deshmukh and Milton [1, §3 and p. 26]. Use their Figure 6(a) data: two isotropic phases with scalar permittivities $a=-4+i$, $b=4+3i$ and phase-$a$ volume fraction $f=2/5$.

On the three-dimensional unit torus take any measurable indicator $\chi$ of mean $f$ and set $\epsilon=b+(a-b)\chi$. For every constant field $e$, solve
$$
\nabla\cdot[\epsilon(e+\nabla u_e)]=0,\qquad
\epsilon_* e=\langle\epsilon(e+\nabla u_e)\rangle
$$
with periodic zero-mean potential $u_e$. Here brackets denote the cell average. Take the closure of the resulting effective tensors and allow every tensor $\operatorname{diag}(\lambda,z,z)$ in that closure. Thus uniaxial symmetry is required of the limiting tensor; the axial response $\lambda$ is free. There is no restriction to laminates.

In the notation of [1, Eqs. (4), (7)] let
$$
M=b+\frac{2fb(a-b)}{2b+(1-f)(a-b)}=\frac{-22+46i}{13},\qquad
C=\frac{fa+(1-f)b+(f/a+(1-f)/b)^{-1}}2=\frac{244+3071i}{485}.
$$
What is the exact value of
$$
H_*=\sup_z H(z),\qquad H(z)=\operatorname{Re}\frac{z-(M+C)/2}{i(C-M)}\,?
$$
This measures displacement perpendicular to the chord from $M$ to $C$ in units of its length.

### Best known result

The classical Bergman–Milton bound [1,2] gives $H_*\le(\sqrt{1261}-19)/60\simeq0.27517603$. Deshmukh and Milton [1, July 2025 preprint, journal publication February 2026] numerically fit circular arcs and propose two rank-four laminate families. Their conclusion explicitly calls for rigorous optimal bounds.

Our accompanying calculations for review give
$$
0.253010996 < H_* \le (\sqrt{1261}-19)/60.
$$
At these data the two particular trees in [1, Fig. 5(a,b)], including their prescribed final symmetrization, both satisfy $H\le0.252$ for all allowed weights. A deeper tree of rank at most six already exceeds this. Thus optimizing just those trees cannot suffice. The target is the true support, without assuming the boundary is circular. We found no determination of this value as of 16 December 2026.

### Why it matters

The real and imaginary parts of the response enter the tradeoff between optical response and loss in the composite design problem [1]. A sharp bound here would distinguish the classical outer estimate from the actual performance attainable by varying geometry at fixed composition.

### How an answer can be checked

Prove a bound for every admissible microstructure and give cells or limiting constructions approaching it. Alternatively give a proved procedure yielding matching upper and attainable lower bounds to any prescribed tolerance. A checker can evaluate rational laminates by harmonic and arithmetic means [1,3] and verify polynomial inequalities. The general upper argument and any claimed reduction of the class require proof; samples of the boundary alone cannot certify optimality.

### Sources

1. K. J. Deshmukh and G. W. Milton, [Bounds on the Uniaxial Effective Complex Permittivity of Two-phase Composites and Optimal or Near Optimal Microstructures](https://arxiv.org/pdf/2507.09398v1), §§2–3, Figs. 3(d), 5, 6(a) and conclusion, p. 26. Numbering and open-status citation refer to this version. [Journal publication](https://doi.org/10.1016/j.jmps.2025.106429), J. Mech. Phys. Solids **208**, 106429 (2026).
2. G. W. Milton, [Bounds on the complex permittivity of a two-component composite material](https://doi.org/10.1063/1.329385), J. Appl. Phys. **52**, 5286–5293 (1981).
3. G. W. Milton, [The Theory of Composites](https://doi.org/10.1017/CBO9780511613357), Ch. 9, Cambridge University Press (2002).
