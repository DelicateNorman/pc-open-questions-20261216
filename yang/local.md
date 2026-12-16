# A local bound for arbitrary complex perturbations of paired states

We give a partial result for review on the [even-dimensional Yang problem](statement.md). No hypothesis of fixed pairing on the perturbed inputs is imposed. The comparison uses the top exterior coefficient, making the holes a third argument. See also a [stronger separation in the balanced case](balanced.md).

## 1. Notation and claims

Let $a,b,c\ge1$, $m=a+b+c$, $V=\mathbb C^{2m}$, with the ordinary orthonormal determinant basis in each exterior power. For the fixed orthonormal basis $e_i$ put
$$
\omega=\sum_{j=1}^m e_{2j-1}\wedge e_{2j},\quad
Y_i=\frac{\omega^i}{i!\sqrt{\binom mi}},\quad
T(X_1,X_2,X_3)=[X_1\wedge X_2\wedge X_3].
$$
Brackets extract the coefficient of the ordered volume vector. The three **slots** have half-degrees $s_1=a,s_2=b,s_3=c$; we use slot indices even when half-degrees coincide. Put
$$
M=T(Y_a,Y_b,Y_c)=\frac{m!}{a!b!c!\sqrt{\binom ma\binom mb\binom mc}},
\qquad \tau=T/M.
$$
Use the product of the three unit spheres in $\wedge^{2s_i}V$. Let $\mathcal O$ be the orbit of $(Y_a,Y_b,Y_c)$ under simultaneous unitary change of basis and separate phases. On this orbit $|\tau|=1$. The conjectured global bound is $|\tau|\le1$. Define

$$
\begin{aligned}
 w_i&=\sqrt{s_i/(m-s_i)},\qquad W_{ii}=0,\quad W_{ij}=w_iw_j\quad(i\ne j),\\
 \rho&=\max_{i<j}\sqrt{\frac{(s_i-1)(s_j-1)}
 {(m-s_i-1)(m-s_j-1)}},\qquad
 \delta=\min\{1+\lambda_{\min}(W),1-\rho\},\\
 B&=\sqrt{\binom{2(a+b)}{2a}}/M .
\end{aligned}
$$

Here $B\ge1$ is a crude global bound on $|\tau|$: apply Cauchy–Schwarz over the splits of each output determinant in $X_1\wedge X_2$, sum, then pair with $X_3$. Write $D$ for distance to $\mathcal O$ in the ambient product Hilbert norm.

**Claim.** $\delta>0$. The Hessian of $|\tau|$ at the orbit vanishes precisely in the tangent directions to the orbit (on the product of spheres) and is at most $-\delta$ on unit normal directions within the spheres. Moreover:

- If $D\le\delta/(2B)$, then $|\tau|\le 1-\delta D^2/12$.
- Any global maximizer outside $\mathcal O$ has $D>\delta/2$, without the factor $B$.
- For the physical reduced-density-matrix version, the Yang state is a strict local maximizer modulo one-body unitaries and phase. A neighborhood is given in §5.

These are local or exclusion results. They do not show that every maximizer belongs to $\mathcal O$.

## 2. Orthogonal strings of exterior powers

Let $L$ denote multiplication by $\omega$ and $\Lambda=L^*$. On degree $d$,
$$
 [\Lambda,L]=(m-d)I.
$$
Indeed, for each pair the commutator of removal and insertion counts $+1,0,-1$ on an empty, singly occupied or doubly occupied pair. Distinct pairs commute. Call $P_d=\ker\Lambda$ in degree $d$ the primitive space. For $p\in P_d$ the commutator gives
$$
\Lambda L^r p=r(m-d-r+1)L^{r-1}p\quad(r\ge1),\qquad
\left\|\frac{L^r p}{r!}\right\|^2=\binom{m-d}{r}\|p\|^2
\quad(0\le r\le m-d).
$$
The next power vanishes, by the same norm recursion. There are no primitives above degree $m$, by the sign of the first norm recursion. For $d\le m$, $\dim_{\mathbb C} P_d=\binom{2m}d-\binom{2m}{d-2}$ (negative lower index means zero): $L$ is injective below the middle by the commutator norm identity, and $P_d$ is orthogonal to its image in degree $d$.

Thus each slot of half-degree $i$ is the orthogonal sum of the isometric images
$$
 U_{i,k}p=\frac{L^{i-k}p}{(i-k)!\sqrt{\binom{m-2k}{i-k}}},
 \qquad p\in P_{2k},\quad 0\le k\le\min(i,m-i).
$$
Spanning follows by splitting off $\ker\Lambda$ repeatedly; orthogonality follows by moving powers of $L$ across the inner product until a lowering operator kills the lower end of one string. The $k=0$ line is $Y_i$.

### Contractions with one slot fixed

For half-degrees $i,j,l$ with sum $m$, freeze the last slot at $Y_l$. Unequal primitive levels give zero pairing. Indeed the total power of $L$ on the two primitive factors is $m-k-k'$, larger than $m-2\max(k,k')$ for distinct levels, and we can place it all on the higher primitive. For the same level put
$$
 C_k(p,q)=\left[p\wedge q\wedge\frac{\omega^{m-2k}}{(m-2k)!}\right].
$$
This is a symmetric complex bilinear form with unitary matrix in an orthonormal basis. To see this, $p\mapsto L^{m-2k}p/(m-2k)!$ is isometric. The top pairing on complementary whole exterior powers is an isometry to the linear dual, a signed permutation on determinant coordinates. For this input it annihilates the other primitive levels of degree $2k$ by the same excess-power argument. Restricting to $P_{2k}$ therefore retains its full norm.

Substituting the normalizations gives
$$
\begin{aligned}
 \tau(U_{i,k}p,U_{j,k}q,Y_l)
 &=R_{ij,k}C_k(p,q),\\
 R_{ij,k}&=\frac{(m-2k)!\ i!\ j!}{m!\ (i-k)!\ (j-k)!}
 \sqrt{\frac{\binom mi\binom mj}{\binom{m-2k}{i-k}\binom{m-2k}{j-k}}},\\
 R_{ij,k}^2&=\prod_{r=0}^{k-1}
 \frac{(i-r)(j-r)}{(m-i-r)(m-j-r)} .
\end{aligned}
$$
Even degrees permit any slot ordering. The factors in the product are below one, since $m-i=j+l$ and $m-j=i+l$. The singular value at level zero is 1 and is simple. Level one has the off-diagonal weights of $W$. At levels $k\ge2$ each entry is at most $\rho$ times the corresponding level-one weight; absent levels contribute zero.

## 3. The Hessian and its kernel

Work at the displayed triple. Independent phases are symmetries of $|\tau|$ and remove the pure phase tangent directions. For horizontal tangent vectors $h_i\perp_{\mathbb C}Y_{s_i}$ let $B_{ij}(h_i,h_j)$ denote $\tau$ with these arguments in slots $i,j$ and the remaining slot paired. There is no linear term, by §2. Along $(Y_{s_i}+t h_i)/\|Y_{s_i}+t h_i\|$ with $t$ real, the second derivative of $|\tau|$ at zero is
$$
 -\sum_i\|h_i\|^2+2\operatorname{Re}\sum_{i<j}B_{ij}(h_i,h_j).
$$
Since the function is invariant, the entire orbit consists of critical points. Differentiating the vanishing differential along the orbit shows the Hessian kills orbit tangents, including the removed phases.

The symmetric matrix $W$ has eigenvector $(\sqrt{s_i(m-s_i)})_i$ of eigenvalue 1. Its other two eigenvalues are the roots of $\lambda^2+\lambda+2(w_1w_2w_3)^2=0$ by trace and determinant. They are both strictly between $-1$ and zero. Thus $\delta>0$, since also $\rho<1$. On any level $k\ge2$, bounding the bilinear forms by products of norms and using the top eigenvalue of $W$ gives a Hessian bound of $-(1-\rho)$ times the squared norm on that level.

For level one, use the real inner product underlying the complex space. The real form $\operatorname{Re} C_1(p,q)$ is represented by a self-adjoint orthogonal real operator $J$ (unitarity and symmetry in §2). It is antilinear, hence anticommutes with multiplication by $i$; its two eigenspaces have equal real dimension $\dim_{\mathbb C} P_2$. The Hessian is $-I+W$ on the three copies of each positive direction and $-I-W$ on the negative ones. Its horizontal kernel therefore has real dimension $\binom{2m}2-1$, and all nonzero eigenvalues are at most $-\delta$.

This horizontal kernel is exhausted by simultaneous $SU(2m)$ motions. In fact an infinitesimal generator $A$ sends $\omega$ to a primitive two-form $p$ since $\Lambda p=\operatorname{tr} A=0$ by expanding in the pairs. Its action on $Y_j$ is $L^{j-1}p/((j-1)!\sqrt{\binom mj})$, injective in $p$ for $1\le j<m$ by §2. In odd-then-even order, the kernel of $A\mapsto p$ satisfies
$$
 A S+S A^\top=0,\qquad S=\begin{pmatrix}0&I\\-I&0\end{pmatrix}.
$$
Together with $A^*=-A$ this gives blocks $(B,C;-\overline C,\overline B)$ with $B^*=-B$ and $C^\top=C$. Their real dimension is $m^2+m(m+1)$. Subtracting from $4m^2-1$ gives precisely $\binom{2m}2-1$. The central phase of $U(2m)$ contributes no further directions beyond the three independent phases.

## 4. Explicit neighborhood and exclusion radius

Choose a closest orbit triple by compactness, and use symmetry to bring it to the displayed one. Write $X_i=d_i Y_{s_i}+h_i$ with $d_i\in[0,1]$ and $h_i\perp_{\mathbb C}Y_{s_i}$; the independent phases ensure this choice. Put
$$
 R^2=\sum_i\|h_i\|^2=\sum_i(1-d_i^2),\qquad D^2=2\sum_i(1-d_i).
$$
Then $D^2/2\le R^2\le D^2$. The displacement from a nearest point is real orthogonal to the tangent of the orbit. Removing each radial term $(d_i-1)Y_{s_i}$ preserves that orthogonality. Thus §3 implies
$$
 \operatorname{Re}\sum_{i<j} B_{ij}(h_i,h_j)\le(1-\delta)R^2/2.
$$
Moreover $\sum_{i<j}|B_{ij}|\le R^2/2$: use §2 and Cauchy–Schwarz across levels to bound by $W_{ij}\|h_i\|\|h_j\|$, then apply the eigenvalue bound.

Let $G$ be the true maximum of $|\tau|$, so $1\le G\le B$. Expand $\tau(X)=Z+\tau(h_1,h_2,h_3)$, where
$$
 Z=d_1d_2d_3+\sum_{i<j}d_{k(i,j)}B_{ij}
$$
and $k(i,j)$ is the remaining slot. For $R\le1/2$, the product of the $d_i$ lies between $1-R^2$ and $\exp(-R^2/2)\le1-R^2/2+R^4/8$. Restoring the factors $d_{k(i,j)}$ in the quadratic part changes it by at most $R^4/2$ since $1-d_i\le R^2$. Thus
$$
 5/8\le1-3R^2/2\le\operatorname{Re}Z
 \le1-\delta R^2/2+5R^4/8,\qquad
 |\operatorname{Im}Z|\le R^2/2.
$$
The modulus costs at most $(\operatorname{Im}Z)^2/(2\operatorname{Re}Z)\le R^4/5$ beyond the real part. The cubic term is bounded by $G\prod_i\|h_i\|\le G R^3/(3\sqrt3)$. In particular
$$
 |\tau(X)|\le 1-\delta R^2/2+33R^4/40+G R^3/(3\sqrt3).
$$

If $D\le\delta/(2B)$, use $G\le B$, $\delta\le1$ and $33/160+1/(6\sqrt3)<1/3$. The loss is at least $\delta R^2/6\ge\delta D^2/12$. Alternatively, at a global maximizer with $0<D\le\delta/2$, move the cubic term with $G$ to the left. Then
$$
 1-R^3/(3\sqrt3)\le G(1-R^3/(3\sqrt3))
 \le1-\delta R^2/2+33R^4/40<1-R^3/(3\sqrt3),
$$
a contradiction.

## 5. Back to a pure many-fermion state

With the convention $\langle u,v\rangle=\sum\overline u_I v_I$, identify a unit physical state $\Psi$ in degree $2(a+b)$ with the unit complementary form $Z$ in degree $2c$ by
$$
 [X\wedge Y\wedge Z]=\langle\Psi,X\wedge Y\rangle.
$$
This signed conjugate complement is antiunitary. It sends $Y_{a+b}$ to $Y_c$ and intertwines simultaneous basis changes up to a phase by the determinant rule. Maximizing the squared right side over the first two unit inputs gives the largest reduced eigenvalue in the trace-$\binom{2(a+b)}{2a}$ convention. Indeed, for fixed $X$, the squared norm of the vector with entries $\langle\Psi,X\wedge e_J\rangle$ is the quadratic form of the reduction at $X$ (equivalently use the determinant flattening in the question).

Let $\epsilon$ be the distance of the state to the paired orbit in its own unit sphere, allowing phase, and $r=W_{12}<1$. We claim the reduced eigenvalue is at most $M^2$ if
$$
 \epsilon\le (1-r)\delta^2/(32 B^3),
$$
strictly less unless the state is on that orbit. By symmetry assume $\|Z-Y_c\|=\epsilon$. For unit $X,Y$ with $|\tau(X,Y,Z)|\ge1$ we have $|\tau(X,Y,Y_c)|\ge1-B\epsilon$. Put $p=|\langle X,Y_a\rangle|$ and $q=|\langle Y,Y_b\rangle|$. The contraction calculation of §2 gives
$$
 1-B\epsilon\le pq+r\sqrt{(1-p^2)(1-q^2)}
 \le1-(1-r)(2-p^2-q^2)/2.
$$
Consequently $D^2\le\epsilon^2+2(1-p)+2(1-q)\le\epsilon^2+4B\epsilon/(1-r)\le\delta^2/(4B^2)$. Section 4 forces $D=0$ whenever the assumed value at least one occurs. Conversely a paired triple attains one. Compactness ensures the two-input maximum is attained.

This is a local statement for pure states. The conjecture remains a global optimization over all unit inputs. It is equivalent for the global upper bound to allow mixtures, by linearity of reduction and convexity of the largest eigenvalue.
