# Exact curvature at the dual-axis circuit

This note concerns the [score in the question](statement.md), not a proof of its global maximum. We give an all-size local result for review. The two collective rotations and their Clifford optimality are from Nie, Zhang, Wu and Chen [1, Theorem 2, Proposition 7 and Eq. (27)](https://arxiv.org/pdf/2610.04621v2).

## 1. Single-axis losses

Use the one-qubit labels $0,1,2,3$ for $I,X,Z,Y$; the low bit is $x$, the high bit $z$. Addition is XOR. Write $[a,p]=x_a z_p+z_a x_p$ over $\mathbb F_2$, summed over sites for words. Put $\chi_a(p)=(-1)^{[a,p]}$. The Hermitian Pauli with label $a$ is denoted by $P_a$. Let $\mathcal F$ be the full-support words and $g(q)=3^{k-\mathrm{wt}(q)}$.

Write $C=U_*$ for the ordered product $e^{i\pi X^{\otimes k}/4}e^{i\pi Z^{\otimes k}/4}$. Its label permutation $M$ sends $p$ to $q$, where
$$
 v=\sum_j p_j,\qquad c(v_x,v_z)=(v_z+(k\bmod2)v_x,v_x),\qquad q_j=p_j+c(v).
$$
Indeed a quarter turn about $Z^{\otimes k}$ adds $v_x$ to all $z$ bits, and the subsequent $X^{\otimes k}$ turn uses the changed $z$ parity.

For any output word $a$ define
$$
 D(a)=\sum_{q\in M\mathcal F:\ [a,q]=1}\big(g(q)-g(q+a)\big).
$$
A commuting column is fixed; an anticommuting column splits into $P_q$ and $iP_aP_q$ with amplitudes $\cos t,\sin t$ up to an overall sign. Thus for **all** real $t$,
$$
 S_k(e^{itP_a/2} C)=s_k-\sin^2(t)D(a).
$$
In particular $D(a)\ge0$ also follows from [1] at $t=\pi/2$, since the turn there is Clifford.

**Loss theorem.** For $k\ge7$ the zeros consist precisely of the identity, single-site words, and $M$ applied to single-site words. The smallest **positive** value is
$$
 \Delta_k=\begin{cases}
  5^{k-2}-2\cdot 3^{k-2}+9,&k\text{ odd},\\
  3^k-1,&k\text{ even}.
 \end{cases}
$$
Both are positive in this range. For odd $k$ the minimizing words have exactly two nonidentity sites with different letters. For even $k$ the only minimizer is $Y^{\otimes k}$. Here and below we identify phase-free words and their labels.

## 2. Reducing all lengths to finite arithmetic

Let $n_j$ be the number of occurrences of $j$ in the axis word $a$. Introduce two bits $h,d$ and set
$$
 T_{hd}=\sum_{p\in\mathcal F}\chi_{ha}(Mp)g(Mp+da).
$$
The indicator of anticommutation is $(1-\chi_a)/2$, so $2D=\sum_{h,d}(-1)^{h+d}T_{hd}$. Resolve the input parity $v$ by inserting $\frac14\sum_u\chi_u(v+\sum_i p_i)$ for each $v$. All $v,u$ in this calculation are one-site labels. The sum at an axis letter $j$ is
$$
 b_j=\chi_{hj}(c(v))\left(
 4\,{\bf1}_{u+hj=0}-1+
 2\,{\bf1}_{c(v)+dj\ne0}\chi_{u+hj}(c(v)+dj)
 \right).
$$
Indeed each input letter is nonzero, with output weight factor 1 or 3, and the bonus 2 occurs only at $p_i=c(v)+dj$. Thus
$$
 8D=\sum_{v,u,h,d}(-1)^{h+d}\chi_u(v)\prod_{j=0}^3 b_j^{n_j},
 \qquad |b_j|\in\{1,3,5\}.
$$
The bases depend on the length only through parity.

For each count vector test exactly one of these assertions:

- Zero pattern: $8D=0$. Besides $n_0=k$ and $n_0=k-1$, the pattern for an input letter $j\ne0$ has $k-1$ occurrences of $c(j)$ and one of $j+c(j)$.
- Proposed minimizer: $8D-8\Delta_k=0$.
- Every other pattern: $8D-8\Delta_k>0$.

All tests are invariant in their choice of pattern under the tail replacements below, because they only distinguish counts 0, 1, 2 or larger, and the parity of the total. The expressions still have the same product form after subtracting the candidate minimum: use constant bases $(5,5,5,5)$, $(3,3,3,3)$ and $(1,1,1,1)$, and clear denominators by multiplying by 225.

### First certificate: signed products

Use representatives $r_j=0,\ldots,11$. Those below 10 are fixed and those equal to 10 or 11 represent $n_j=r_j+2t_j$ for arbitrary nonnegative integers $t_j$. A representative with sum below seven contains no admissible length. Evaluate each signed term at $r$ and group it by the absolute bases on the varying coordinates.

For an equality test, all grouped coefficients vanish. For strict positivity, divide the whole sum by $\prod 25^{t_j}$ over the varying coordinates. Every term scales by a factor in $(0,1]$. Keep negative terms at their full magnitude and keep only those positive terms with all varying absolute bases equal to five. This lower bound is strictly positive in every required box. [verify.py](verify.py) checks the integer comparisons: 9,790 fixed boxes and 10,736 unbounded ones, 20,526 in total.

### Independent certificate: path sums and forward differences

[replay.py](replay.py) uses representatives 0 through 9 with tails starting at 8. It obtains values from a direct sum rather than the character expansion. For each presumed shift $w$ and toggle $d$, initialize mass one at XOR zero and commutation bit zero. At each letter $j$ of the axis, branch over the three nonzero $p_i$, update the XOR by $p_i$ and the bit by $[j,p_i+w]$, multiplying by 3 if $p_i+w=dj$ and by 1 otherwise. At the end keep only bit one and the input XOR giving $w$; subtract the $d=1$ total from the $d=0$ total and sum over $w$. The zero pattern is generated directly by two consecutive transvections.

For each variable count $r_j+2t$, the sequence lies in the span of $1,9^t,25^t$. This also follows from the path sums: each letter transition on the eight states is a weighted sum of three commuting involutive translations, with eigenvalues signed sums of $1,1,1$ or of $1,1,3$. Use the nonnegative basis
$$
 1,\quad 9^t-1,\quad 25^t-9^t .
$$
From values at $t=0,1,2$, the coefficients times 384 are obtained by the rows $(384,0,0),(-66,68,-2),(9,-10,1)$. Apply this transformation in each varying coordinate. For strict boxes all resulting coefficients are nonnegative, and the constant one is positive. For equality boxes they are all zero. The program checks 38,206 coefficients. This proves the same classification using separate arithmetic.

## 3. The Hessian

Use the normalized Hilbert–Schmidt norm $\|H\|_2^2=2^{-k}\operatorname{Tr}H^2$ for Hermitian $H=\sum_a h_a P_a$. Write $R$ for the real orthogonal matrix of conjugation by $e^{iH}$ in the Hermitian Pauli basis. Since $C$ permutes that basis up to sign, column normalization gives the exact difference
$$
 s_k-S_k(e^{iH}C)=\sum_{q\in M\mathcal F}\sum_{x\ne q}
 (g(q)-g(x)) R_{xq}^2 .
$$
The generator $A$ of $R=e^A$ represents $i[H,\cdot]$. Its entry from $q$ to $x\ne q$ is zero unless $[x+q,q]=1$, and is then $\pm 2h_{x+q}$. Consequently the quadratic term of the score loss is exactly $4\sum_a D(a)h_a^2$, without mixed terms.

Let $\mathcal O$ be the orbit of $C$ under products of single-qubit unitaries on the left and right. The score is invariant under these actions, since local conjugations preserve each support subspace and the full-input projection and output weights are constant there. In left coordinates at $C$, the phase and the two sets of single-site generators are exactly the zero patterns above. They are disjoint Pauli directions for $k\ge7$, giving real dimension $6k+1$. Thus the kernel of the Hessian is precisely the orbit tangent space. On the normal complement the smallest eigenvalue of the **loss** Hessian is $8\Delta_k$.

## 4. A finite normal neighborhood

For $H$ in that normal complement we have the explicit bound
$$
 s_k-S_k(e^{iH}C)\ \ge\ 2\Delta_k\|H\|_2^2
 \quad\text{if}\quad
 \|H\|_{\rm op}\le\frac{\Delta_k}{4\cdot3^{2k-1}} .
$$

Indeed, with $\Pi$ the projection onto $M\mathcal F$ and $\|\cdot\|_F$ the ordinary Frobenius norm on transfer matrices, the generator satisfies
$$
 \|A\|_{\rm op}\le 2\|H\|_{\rm op},\qquad
 \|A\Pi\|_F^2\le4\cdot3^k\|H\|_2^2.
$$
The first follows from the commutator acting on the Hilbert–Schmidt space. For the second, each of $3^k$ columns uses each $h_a$ at most once. Integrating the orthogonal flow once and twice gives
$$
 \|(R-I)\Pi\|_F\le\|A\Pi\|_F,\qquad
 \|(R-I-A)\Pi\|_F\le\|H\|_{\rm op}\|A\Pi\|_F .
$$
Subtracting the quadratic term in §3 and using Cauchy–Schwarz on the difference of squares bounds the absolute error by
$$
 2\cdot3^{k-1}\|H\|_{\rm op}\|A\Pi\|_F^2
 \le 8\cdot 3^{2k-1}\|H\|_{\rm op}\|H\|_2^2 .
$$
The output identity row vanishes in both matrices for these columns, so $|g(q)-g(x)|\le3^{k-1}$ suffices. This proves the bound.

These normal perturbations and the left and right local actions fill a neighborhood: take a separate central phase, local traceless generators at the two ends and the normal exponential in between. The derivative at the origin spans all Pauli directions with no repetition, so the inverse function theorem applies. Thus $C$ is a strict local maximum modulo $\mathcal O$. The displayed radius is for the normal exponential, not a claimed radius in every parametrization. See also the [global results for special classes](circuits.md).
