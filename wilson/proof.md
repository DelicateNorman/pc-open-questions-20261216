# Two-sided certificate for Wilson-window concentration

**Claim for review.** Let $w$ be a real, even Schwartz function of frequency $f\in\mathbb R$, with frequency step 1 and with
$$
\sum_{p\in\mathbb Z} w(x+p)w(x+p+2j)=\delta_{j0}
\quad(x\in\mathbb R,\ j\in\mathbb Z). \tag{1}
$$
The inverse Fourier kernel is $e^{2\pi i ft}$. The zero shift gives $\|w\|_2=1$ after integration. Both centroids are zero. Write
$$
J(w)=4\pi\sigma_f\sigma_t=2\|fw\|_2\,\|w'\|_2.
$$
Then
$$
\boxed{1.0203726701<\inf_w J(w)<1.0203726703.} \tag{2}
$$
This is a partial theorem with a finite interval certificate. It does not identify the exact optimum, prove attainment, or classify the optimizers.

## 1. Constraints and scale

Put $D_{jk}w(f)=e^{2\pi i kf}w(f-2j)$ for integers $j,k$. These displacements multiply by adding indices, without a phase, and $D_{jk}^*=D_{-j,-k}$. The Fourier coefficients in $x$ of (1) are the conditions
$\langle w,D_{jk}w\rangle=\delta_{j0}\delta_{k0}$ up to signs of indices. Conversely Fourier uniqueness gives (1) everywhere for Schwartz functions. The expectation for any real even vector is real and invariant under independent sign changes: conjugation reverses $k$ and parity reverses both indices.

On the even subspace of $L^2$, let
$$
H=-\partial_f^2/\pi+\pi f^2,\quad L=\partial_f^2/\pi+\pi f^2,
\quad H_s=H+sL,\quad -1<s<1.
$$
All differential expressions below may equivalently be used as quadratic forms on the common oscillator form domain. By minimizing the two weighted moments,
$$
J(w)=\min_{-1<s<1}\langle w,H_sw\rangle/\sqrt{1-s^2}.
$$
In fact for $x=\sqrt{(1+s)/(1-s)}$ the right hand expression before minimization is $\pi x\|fw\|^2+(\pi x)^{-1}\|w'\|^2$.
The normalized oscillator has eigenvalues $1+4i$ on the even subspace ($i\ge0$), by dilation of the Hermite oscillator. Its ground state is $g_x=x^{1/4}\exp(-\pi x f^2/2)$. The unitary $w(f)\mapsto 2^{-1/2}\widehat w(f/2)$ interchanges the two terms of $H$ and interchanges lattice directions up to sign. It preserves the admissible class. Hence it suffices to treat $s\ge0$.

For $3/5\le s<1$ one has $x\ge2$. The expectation of $D_{01}$ in $g_x$ is $e^{-\pi/x}$, while in $w$ it is zero. For two unit vectors the trace norm of the difference of their rank-one projections is $2\sqrt{1-|\langle g_x,w\rangle|^2}$, by restriction to their span. This bounds the difference of the expectations of any unitary. By the gap 4 the normalized energy is therefore at least $1+e^{-2\pi/x}\ge1+e^{-\pi}$, above (2).

## 2. A perturbation with zero expectation

Let $B_{jk}$ be the average of $D_{\pm j,\pm k}$ over the four signs, retaining repetitions. Form $V_s$ as the following linear combination. All decimals are exact.

| $(j,k)$ | coefficient on each indicated $B_{jk}$ |
|---|---:|
| $(1,0)$ | $0.4689576-0.85s$ |
| $(0,1)$ | $0.4689576+0.85s$ |
| $(1,1)$ | $0.11042868$ |
| $(2,0),(0,2)$ | $-0.0118604$ |
| $(2,1),(1,2)$ | $-0.00232644$ |
| $(2,2)$ | $-0.00011003$ |
| $(3,0),(0,3)$ | $0.00020371$ |
| $(3,1),(1,3)$ | $0.00005348$ |

The sum of absolute coefficients is convex and equals $1.07734197$ and $1.15942677$ at $s=0,3/5$ respectively. Thus $\|V_s\|<1.2$ throughout. $A_s=H_s+V_s$ is self-adjoint with compact resolvent on the even subspace, since the perturbation is bounded, self-adjoint and preserves parity. On admissible vectors it has the same expectation as $H_s$. Its second eigenvalue, counting multiplicity, is at least
$\beta_s=5\sqrt{1-s^2}-1.2$ by min-max.

For any node, use its normalized trial vector $u$, put $\mu=\langle u,A_su\rangle$ and $R^2=\|(A_s-\mu)u\|^2$. For $\mu<\beta_s$ the lowest eigenvalue satisfies
$$
\lambda_0(A_s)\ge b_s=\mu-\frac{R^2}{\beta_s-\mu}.
$$
Indeed $(A_s-\lambda_0)(A_s-\beta_s)$ is spectrally nonnegative; taking its expectation and rearranging gives the bound. No spectral truncation assumption occurs here.

For each consecutive pair of certified nodes $a<b$, let $m=(a+b)/2$. At both $s=a,b$ the code checks
$$
b_s>1.0203726701\,(1-ms)/\sqrt{1-m^2}.
$$
The right side is a tangent majorant to $1.0203726701\sqrt{1-s^2}$. Every fixed unit-vector expectation of $A_s$ is affine, so it dominates that tangent throughout the interval. The minimum of the finitely many strict endpoint margins is positive. Together with the outer-scale estimate this proves the strict lower bound for the infimum.

## 3. Computing the full residual

In the normalized Hermite basis $h_n$ of $H$, $h_0=e^{-\pi f^2/2}$, the lowering operator is $a=(\sqrt\pi f+\partial_f/\sqrt\pi)/\sqrt2$ and $a h_n=\sqrt n h_{n-1}$. Then $L=a^2+(a^*)^2$, so $H_su$ has support up to index 120 when $u$ ends at index 118. The certificate lists 60 integer amplitudes on indices $0,2,\ldots,118$ per node; only the direction matters. The first entry of each row is $10^6s$.

For $z=\sqrt{2\pi}(j+ik)$ we have $aD_{jk}=D_{jk}(a+z)$. The coherent-state generating function for $M_{mn}=\langle h_m,D_{jk} h_n\rangle$ is
$$
\sum_{m,n\ge0}M_{mn}\frac{X^mY^n}{\sqrt{m!n!}}
=e^{-|z|^2/2}\exp(XY+zX-\bar zY).
$$
Indeed the ground overlap follows by Gaussian integration (phase $e^{2\pi i jk}=1$); the lowering identity and its adjoint give the two formal derivative equations. Thus row zero starts at $e^{-|z|^2/2}$, advancing by $-\bar z/\sqrt n$, and
$\sqrt m M_{mn}=zM_{m-1,n}+\sqrt n M_{m-1,n-1}$ with negative indices zero. For even rows and columns the sign average is the real part.

The checker expands
$$
R^2=\|H_su\|^2+2\langle H_su,V_su\rangle+\langle u,V_s^2u\rangle-\mu^2.
$$
In the square term, the finite coefficient arrays on the entire displacement lattice are convolved **before** computing matrix elements. The product is even in each lattice index and can be grouped by absolute indices. This evaluates the full norm, unlike squaring the compressed matrix. The linear and quadratic coefficients in $s$ are precomputed; the cross term with $H_su$ includes the extra row at 120.

## 4. Exact correction to an admissible window

Use the trial $u$ at $s=0$. Write $r_{jk}=\langle u,D_{jk}u\rangle$ and define
$$
\eta=\sum_{(j,k)\ne(0,0)}|r_{jk}|,\qquad
\tau=\sum_{(j,k)\ne(0,0)}(|j|+|k|)|r_{jk}|.
$$
The checker bounds these by $1.80\cdot10^{-7}$ and $8.15\cdot10^{-7}$. Here are the tail details.

For $l=\max(|j|,|k|)\ge13$, $t=|z|^2\ge t_l=2\pi l^2$. Expanding the generating function, the term with $p$ copies of $XY$ has modulus at most the modulus of the $p=0$ term times $(mn/t)^p/p!$. For $0\le m,n\le118$, $t^{m/2}/\sqrt{m!}$ is increasing in $m$. Thus by Cauchy–Schwarz on the 60 amplitudes,
$$
|r_{jk}|\le 60\,e^{-t/2+118^2/t}t^{118}/118!.
$$
This decreases with $t\ge t_{13}$. There are $8l$ points of weight at most $2l$. The ratio of consecutive shell majorants is bounded by
$(1+1/l)^{238}e^{-\pi(2l+1)}<1/2$
using $\log(1+1/l)\le1/l$. Twice the first shell bound is below $10^{-45}$, which is charged to both sums. All higher polynomial moments also converge.

Let $R=\sum_{(j,k)\ne0}r_{jk}D_{jk}$, and put
$$
w=(I+R)^{-1/2}u,\qquad h=w-u.
$$
This is well-defined via the binomial series in the absolutely summable coefficient algebra because $\eta<1$. To see the correction exactly, identify each $D_{jk}$ with the corresponding character on the two-torus, with Haar mass one. Then for any absolutely summable coefficient series $B$,
$\langle u,Bu\rangle$ is the constant Fourier coefficient of $(1+R)B$ since $r_{-j,-k}=r_{jk}$. Taking $B=D_{jk}(1+R)^{-1}$ proves all constraints, including normalization. Independent sign symmetry gives reality and evenness. The symbol of $1+R$ is smooth and positive, so its inverse square root is smooth with rapidly decreasing Fourier coefficients. Translations and modulations of $u$ have at most polynomial growth in each Schwartz seminorm; hence $w$ is Schwartz.

For the coefficients of $(1+R)^{-1/2}-1$, the absolute sum is bounded by
$d=(1-\eta)^{-1/2}-1$ and the weighted sum by
$b=\tau/[2(1-\eta)^{3/2}]$:
in power $n$ the weighted sum is at most $n\tau\eta^{n-1}$ by subadditivity. Therefore $\|h\|\le d$. The energy norm $\|H^{1/2}v\|$ is the norm of $(v'/\sqrt\pi,\sqrt\pi f v)$. Applying $D_{jk}$ adds to this pair a term of norm $2\sqrt\pi\sqrt{j^2+k^2}\|v\|$, up to unitary action. It follows that
$$
\|H^{1/2}h\|\le E=d\sqrt{\langle u,Hu\rangle}+2\sqrt\pi b.
$$

At the central node use $\|u+h\|=\|u\|=1$ and $\langle w,V_0w\rangle=0$. For this paragraph let $\rho=\|(A_0-\mu)u\|$. Then
$$
\begin{aligned}
J(w)&\le\langle w,A_0 w\rangle\\
&=\mu+2\Re\langle h,(A_0-\mu)u\rangle+\langle h,(A_0-\mu)h\rangle\\
&\le \mu+2\rho d+E^2+1.2d^2,
\end{aligned}
$$
using $\mu>0$. The last number is below $1.0203726703$ by interval arithmetic. The subtraction of $\mu$ in the cross term makes the correction small despite the much larger norm distance.

## 5. Scope

The scalar estimates and function-space arguments above require mathematical review. The supplied code verifies the finite inequalities with outward balls; it does not formalize the analysis. In particular, the two diagnostic FFT grids are not used in proving (2). The interval gives accuracy in the second-moment product, not in the number of pixels required for a reconstructed signal.

## 6. Comparison with the symmetric Gaussian window

This separate calculation only concerns the fixed $\nu=1/2$ Gaussian construction of [Pearson et al., Eqs. (1)–(5), (7) and Appendix A](https://arxiv.org/pdf/2609.05601v1). There is no minimization over the parameter of that family here.

For $u=h_0$, $r_{jk}=\exp[-\pi(j^2+k^2)]$. The window of Section 4 is the normalized tight window from this seed. Indeed, if $T$ synthesizes $e^{\pi imf}u(f-n)$, then $TT^*=2(I+R)$: summation over $m$ gives the step-2 Dirac comb with factor 2, and $\sum_n u(f-n)u(f-2j-n)$ has Fourier coefficients $r_{jk}$. This calculation is justified by Fourier series on Schwartz inputs and extends by boundedness. The Zak multiplier for $TT^*$ is $2\sum_{r=0,1}|\sum_l u(f+r+2l)e^{2\pi ila}|^2$, so its extrema give $A,B$ of their (4), with the rescaling of (5). The Gram kernel of (3) is $T^*T$. Synthesizing each finite sum first, $T(I-2T^*T/(A+B))^i=(I-2TT^*/(A+B))^iT$ yields the binomial series for $\sqrt2(TT^*)^{-1/2}u$. This argument requires no inverse on the nullspace of $T$.

The scaled Fourier unitary in Section 1 fixes $h_0$ and interchanges the two lattice directions up to sign. Thus it fixes this corrected window $w_G$, so the two oscillator energies agree and $J(w_G)=\langle w_G,H w_G\rangle$. In gaussian.py, discard shells $l\ge3$ in $R$, costing at most $2\cdot24e^{-9\pi}<3\cdot10^{-11}$ in coefficient norm by a geometric bound. The full coefficient norm is below $0.19$. For the inverse square root, keep degrees 0 through 8. Absolute binomial coefficients are at most one, so the combined error in the vector norm is at most
$$
0.19^9/0.81+3\cdot10^{-11}/0.81^2<4\cdot10^{-7}
$$
by telescoping the powers. The program uses finite convolutions and $M_{n0}$ from Section 3. It bounds the exact three Hermite amplitudes including this error. Positivity of every omitted excitation gives
$$
J(w_G)\ge 1+\sum_{n\in\{4,8,12\}}2n|\langle h_n,w_G\rangle|^2>1.0234 .
$$
Thus that specific window is strictly suboptimal for (1). The comparison says nothing about other localization criteria or other choices of lattice.
