# Pair excitations strictly improve the Fermi ball bound

Use the whole-space trial in [gas.md](gas.md) and $b=3+a$, $0<a<2$. Write $T=3/(6+a)$, $V=T/F(a)$ and define
$$
 f=\frac{3}{32\pi},\qquad
 M_0=C_a\,a\,3^{a-2}\,\frac{(2/3)^3}{(4\pi)^3},\qquad
 C_a=\frac{2\pi^2}{(1+a)\Gamma(1+a)\sin(\pi a/2)} .
$$
For every real $t\ge0$ the following upper bound holds:
$$
 A(a)\le R(a,t):=
 \frac{T+2f\,2^b\,t^2/(1+t^2)}
 {V/(1+t^2)^2+2f M_0\,t/(1+t^2)}.                         \tag{1}
$$
In particular $A(a)<F(a)$: at zero the right side equals $F(a)$ and has strictly negative derivative. Together with [the occupation comparison](occupations.md), the construction improves strictly on **all** the homogeneous occupation quotients defined there. We do not assume the existence of a homogeneous many-body minimizer.

## Orthonormal blocks

Take $L=8\pi m$ for integers $m\to\infty$, $D=2m+1$, $e=(1,0,0)$. Around each center $\pm e/2,\pm3e/2$ take the cube of $D^3$ momenta obtained by adding $2\pi k/L$ for $k\in\{-m,\ldots,m\}^3$. The cubes are disjoint. The two inner cubes are wholly occupied in the original unit ball, while the outer two are empty and contained in $|p|<2$.

Change basis in each cube by the discrete Fourier transform. Label the packets by $y=L j/D$, $j\in\{-m,\ldots,m\}^3$. At center $ce$ the packet is $e^{icx_1}g_{L,y}(x)$ with
$$
 g_{L,y}(x)=\frac{w_L(x)}{(LD)^{3/2}}\sum_k e^{2\pi i k\cdot(x-y)/L}.
$$
The envelope is real. This is an exact unitary change of the cutoff plane waves; packets need not have disjoint spatial support. Use the labels at distance at least $\sqrt L$ from every cube face in position space. Their count $B_L$ satisfies
$$
 B_L\sim D^3,\qquad B_L/N\longrightarrow f
$$
since $D/L\to1/(4\pi)$ and $N/L^3\to1/(6\pi^2)$.

For each used label form two unit two-fermion determinants $u_y$ and $v_y$, ordered by the signs $+,-$ of their carriers, from the inner and outer packets respectively. Replace $u_y$ by $(u_y+t v_y)/\sqrt{1+t^2}$. Use the exterior product over all such blocks with the unchanged occupied orbitals, normalized so a product of orthonormal one-particle vectors is a unit determinant. Equivalently expand in unit determinants in fixed block order. The resulting $N$-particle vector is normalized by orthogonality, antisymmetric and smooth with compact support. Every term has exactly $N$ particles.

## Energy bookkeeping

Write $p_t=t^2/(1+t^2)$. Diagonal terms in the determinant expansion are averages over independent switches with probability $p_t$ per block. A one-particle operator cannot connect distinct determinants here, which always differ in at least two occupied orbitals. Discarding removed kinetic energies gives the upper bound $T+2f\,2^b p_t$ on the limiting superior kinetic energy per particle. Indeed the sum of kinetic energies of the two whole outer cube bases is bounded by $2D^3(2^b+o(1))$ by trace invariance and the uniform plane-wave estimate. Dropping unused packets from this sum can only reduce it.

For the positive interaction $W(x,x')=|x-x'|^{-b}$ the diagonal contribution is at least $(1-p_t)^2$ times the original expectation. Each pair of old orbitals survives with probability at least that large and each pair contribution is nonnegative, being the expectation in its normalized wedge. For the off-diagonal part a two-particle operator can connect only determinants differing in exactly one block. Its matrix element for the sum over unordered pairs is
$$
 M_{L,y}=\langle u_y,Wv_y\rangle.
$$
Indeed, integrating out the spectators leaves matching orbitals by orthogonality. For a fixed block the relevant pair positions have the same ordering in bra and ket, so the sign is positive. The $\binom{N}{2}$ choices of pair cancel the reciprocal factor from normalized determinants. One can first truncate $W$ to a bounded potential and then pass to the limit by finite form norms. Summing both directions and all spectator occupations gives exactly $2t/(1+t^2)$ times $\sum_y M_{L,y}$, with the sum over used blocks.

The [packet integral](overlap.md) proves $M_{L,y}\to M\ge M_0>0$ uniformly over used labels. This gives the denominator of (1) as a lower bound on the limiting inferior interaction energy per particle. The denominator is positive, and $A$ is bounded above by the trial quotient along this sequence, which proves (1). No estimate of the rate of convergence of the unknown optimal constants is needed.
