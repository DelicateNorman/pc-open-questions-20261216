# A transverse overlap theorem and a weak-field limit

References and the original model are in the [question](statement.md). This note gives a partial result for review. The field is **strictly uniform**, even in finite volume. We do not add noise to it. The transverse projection is taken **before** multiplication by the conjugate zero-field spin.

Let $N=L^d$. Write $\theta,\psi$ for the field and zero-field replicas, with $h>0$ along the real axis. Define
$$
 Q=N^{-1}\sum_i e^{i\theta_i}e^{-i\psi_i},\qquad
 T=N^{-1}\sum_i i_{\rm c}\sin(\theta_i)e^{-i\psi_i},
$$
where $i_{\rm c}=\sqrt{-1}$ (we also use the usual $i$ in exponents). Averages below include bonds and both replicas.

**Theorem.** For $1\le d\le4$ and fixed $0<\beta,h<\infty$ the following bounds hold:
$$
 \mathbb E|T|^2\longrightarrow0,\qquad
 \limsup_{L\to\infty}\mathbb E|Q|^2
 \le\min\{1,\tfrac7{16}(\beta h)^4\}.
$$
Here $\beta$ is the inverse temperature of the field replica. Consequently for fixed $\beta$,
$$
 \lim_{h\downarrow0}\limsup_{L\to\infty}\mathbb E|Q|^2=0.
$$
The first bound is $O_{\beta,h,d}(L^{-d(4-d)/(2(8-d))})$ for $d<4$ and $O_{\beta,h}(1/\sqrt{\ln\ln L})$ for $d=4$. The proof allows a zero-field replica at any positive temperature, even depending on size. The constants in the transverse bound need not stay bounded as $h\downarrow0$. The result does not prove the proposed vanishing for each fixed $h>0$.

## Gauge reduction

Use the same gauge principle as [1, §II] and [2, Proposition 5.2]. Set
$$
 B_{ij}=A_{ij}-\psi_i+\psi_j,\qquad
 \phi_i=-\psi_i,\qquad s_i=e^{i(\theta_i-\psi_i)},\quad r_i=e^{i\phi_i}.
$$
Regard complex numbers also as planar vectors with their real Euclidean inner product. The joint law of $(A,\psi)$ is invariant under adding arbitrary fixed site angles to $\psi$ and their oriented differences to $A$, by Haar bonds and covariance of the normalized zero-field Gibbs law. Since this fixes $B$ and translates $\phi$ arbitrarily, $\phi$ is product Haar independently of $B$. Equivalently, average that invariance over all site shifts. No independence of the transformed bonds among themselves is needed.

Conditional on $B,\phi$, the $s_i=e^{i\alpha_i}$ have Gibbs law with Hamiltonian
$$
 -\sum_{\langle ij\rangle}\cos(\alpha_i-\alpha_j-B_{ij})-h\sum_i r_i\cdot s_i .
$$
Writing $\tau_i=i_{\rm c}r_i$ and $P_i=\tau_i\tau_i^\top$ in real coordinates, we have
$$
 Q=N^{-1}\sum_i s_i,\qquad T=N^{-1}\sum_i P_i s_i .
$$
The latter follows by rotating $i_{\rm c}\sin\theta_i$ by $-\psi_i$. A reflection identity gives
$$
 Q=2T+D,\qquad D=N^{-1}\sum_i e^{2i\phi_i}\overline{s_i}.
$$
Indeed $s_i-2P_i s_i$ reflects $s_i$ about the line spanned by $r_i$. In particular $T$ is not just the imaginary part of $Q$.

We work at **arbitrary fixed $B$**. The [angular estimate](torque.md), with its [four-dimensional argument](four.md), controls the thermal second moment of $T$ averaged over $\phi$. The [second harmonic estimate](harmonic.md) bounds the corresponding second moment of $D$ by $1/N+(7/16)(\beta h)^4$. Apply the $L^2$ triangle inequality to $2T+D$ and then take the stated limits. All bounds are uniform in $B$, proving the theorem after averaging over the transformed bonds.
