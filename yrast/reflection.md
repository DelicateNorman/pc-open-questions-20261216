# The moving reflection symmetry holds up to a single endpoint

KMS (42) and the argument following (43) give the classical symmetry and a quantum frequency pairing. Here we include the form factors and bound the unpaired endpoint. Use the notation of [the mode reduction](reduction.md). For all real $\tau$,
$$
\sup_z|R_N(q\tau+z,\tau)-R_N(q\tau-z,\tau)|
\le \frac{8B(1+\log N)}{qN}.
$$
In the centered moment tests, all odd powers of $v-q$ agree with the classical limit up to an error at most $(2B+q)^k/N$ for each $m,k$ with $k$ odd.

**Proof.** First, the Bethe rays have representatives real under the antiunitary map $\psi(X)\mapsto\overline{\psi(-X)}$: it maps each plane-wave term to the same momenta, conjugates and reverses the ordering sectors, and preserves the contact and periodic boundary conditions. These conditions determine the ray for the given distinct rapidities: on an ordered chamber each swap of neighboring rapidities multiplies the coefficient by a fixed nonzero two-body scattering phase, so one coefficient fixes all. This argument does not assume a simple energy eigenvalue. Since the density at zero is invariant under the antiunitary, its matrix elements in these representatives are real. Consecutive nonzero matrix elements can be made positive by successive signs, so all $f_{p,m}$ in the chosen chain are real.

The unitary reflection and boost $\psi(X)\mapsto e^{iq\sum_i x_i}\psi(-X)$ maps the $p$ ray to $N-p$ for $1\le p\le N-1$. Indeed it sends the ordered rapidities to $q-x_{N+1-j}^{(p)}$, solving the reflected Bethe equations; the exchange conditions are preserved. It leaves the density at zero invariant. The phases it introduces on $1,\ldots,N-1$ are all the same: apply the transformation to consecutive pairs, on which both relevant form factors are positive. Therefore for $1\le p\le N-m-1$,
$$
f_{N-m-p,m}=f_{p,m},\qquad v_{N-m-p,m}=2q-v_{p,m}.
$$
For the second equality expand $E_{N-p}=E_p+q^2(N-2p)$. An index paired with itself has $v=q$. Since $R_{1-s}=R_s$ and $u(1-s)=2q-u(s)$ on the classical side, all odd centered moments vanish there. Only $p=0$ remains on the quantum side, giving the moment bound and reducing item 2 of the mode theorem to the even centered moments alone.

For the spatial statement, each pair contributes a real cosine coefficient in the moving frame. The unpaired contribution to the difference is bounded by $4N^{-1}\sum_{m=1}^{N-1}|f_{0,m}|$. By Cauchy–Schwarz in the first-particle decomposition,
$$
|f_{0,m}|^2\le \sum_j a_{0j}^2\sum_j a_{m,j+m}^2=1,\qquad
m|f_{0,m}|\le\sum_j (|j|+|j+m|)a_{0j}a_{m,j+m}\le 2B/q.
$$
Summing the harmonic series up to $N-1$ proves the estimate, uniform even at arbitrarily long times. This does not prove convergence to the classical profile.
