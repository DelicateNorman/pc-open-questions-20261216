# The gap is positive at every finite rank

We work only with the algebraic one-loop [problem](statement.md). Use $G$ for both the four-tensor and its action on real symmetric matrices, $(GZ)_{ij}=G_{ijkl}Z_{kl}$, with repeated indices summed. Matrix and tensor inner products sum over **ordered** indices. Write $E=\|G\|_F^2$, $B=GI$, $L=\operatorname{tr}B$. The identity matrix is $I$.

## Operator identities

Set
$$
 R_{ij}=\sum_{abc}G_{iabc}G_{jabc},\quad
 F^{ab}_{ij}=G_{ijab},\quad
 K(Z)=\sum_{ab}F^{ab}Z F^{ab}.
$$
Then $R=K(I)\succeq0$ and $\operatorname{tr}R=E$. The fixed point equation reads
$$
 G-G^2=2K .
$$
Indeed the first pairing is $G^2$ and both crossed pairings on symmetric inputs give $K$. In particular $G B=B-2R$ and $L=\|B\|_F^2+2E>0$ (compare Herzog–Stergiou, Eq. (S45)). Consequently $L\le N$ by Cauchy–Schwarz. Also $\|G\|_F\le3\|G^2\|_F\le3\|G\|_F^2$ from the three pairings, so $E\ge1/9$ for a nonzero solution. This last norm bound is Hogervorst–Toldo, Eq. (3.3) in [3].

## Minimization and the residual

For a unit vector $v$ put $P=vv^t$, $V=GP$, $h=\|V\|_F^2$, $r_v=v^t Rv$. Then $G[v^4]=3h$. If $h=0$, $(G-G^2)P=2K(P)$ gives $K(P)=0$. Thus every $F^{ab}v$ vanishes, so every tensor entry with one slot along $v$ vanishes. Split off this common kernel. The remaining quartic is strictly positive on a compact unit sphere, hence the minimum defining $Q$ exists, and we may use only active directions when minimizing.

If $B\succeq0$, $Q=0$. Otherwise for each $v$ with $v^tBv=-\beta<0$, the minimum of $U(tv)=-\beta t^2+6ht^4$ is attained at $t^2=\beta/(12h)$. Thus $Q$ is the largest $Q_v=\beta^2/(hL)$ over these directions. Set
$$
 \tau=\beta/h,\qquad D=B+\tau V,\qquad \Delta_v=L(1-Q_v).
$$
By self-adjointness $\langle B,V\rangle=-\beta-2r_v$, whence
$$
 \boxed{\Delta_v=2E+4\tau r_v+\|D\|_F^2}.
$$
Also $\operatorname{tr}D=L-\tau\beta=\Delta_v$ and $v^t Dv=2\beta$. At a minimizing $x=\sqrt{\tau/12}\,v$, $D$ is half the Hessian of $U$.

As an independent sign check, for $Y$ a centered Gaussian with covariance $I/12$, Wick's rule gives $48\,\mathbb E\,G[(x+Y)^4]=L+24U(x)>0$ at every $x$ for a nonzero fixed point. This check alone is not a uniform asymptotic bound.

## Uniform estimate

The contraction $T:G\mapsto GI$ on fully symmetric tensors has adjoint given by averaging the six placements of $Z\otimes I$. Tracing again gives $TT^*Z=((N+4)Z+I\operatorname{tr}Z)/6$, of largest eigenvalue $(N+2)/3$. Thus $L=\|B\|_F^2+2E\le (N+8)E/3$. With $\Delta=L(1-Q)\ge2E$ (also when $Q=0$),
$$
 N(1-Q)\ge\frac{6N}{N+8}.
$$
The tensor norm and partial trace here pertain to the rescaled coupling $G=\lambda_{\rm quartic}/\epsilon$; no estimate on higher orders is used.
