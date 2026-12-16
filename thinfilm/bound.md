# An order obstruction without a genericity assumption through order six

**Result for review.** In the [problem](statement.md), let $3/2<n<3$ and suppose the density $F$ is polynomial. If $1\le m\le 6$, admissibility implies
$$
 \alpha\ge\frac{2mn}{3},\qquad
 n\ge n_m=\frac94+\frac9{4(4m-3)} .
$$
The second inequality follows by combining the first with $\alpha\le(2m-1)(n-3/2)$. In particular $n_6=33/14>87/38$.

[Hilder and Jansen](https://arxiv.org/pdf/2612.22845v1), henceforth HJ, prove this for every order under their genericity condition $F(0,\ldots,0,z)=\beta z^2$ with $\beta\ne0$ (Definition 4.1 and Theorem 4.2(c)). We use their travelling wave and adjoint identity to reach polynomial densities whose quadratic term may vanish. We make no claim here for general non-polynomial densities.

## 1. Leading term modulo derivatives

Use $D=\partial_x$. Give $D^jh$ weight $j$ and ordinary degree one for $j\ge1$. A weight-$2m$ polynomial in the normalized derivatives leads to the integral of a sum
$$
 \sum_{d=2}^{2m} h^{\alpha-d}P_d(Dh,D^2h,\ldots),
$$
where each $P_d$ has degree $d$ and weight $2m$. Degree one cannot occur originally since $F$ uses derivatives only up to $m$. We allow higher derivatives in equivalent expressions obtained by integration by parts.

Work in increasing degree. If $P_d=DQ$ for a polynomial in the **positive-order derivatives only** of degree $d$ and weight $2m-1$, replace its term under the integral by
$$
 -(\alpha-d)h^{\alpha-d-1}(Dh)Q.
$$
This increases the degree by one and preserves weight. It also preserves the local Euler derivative since the difference is a total derivative. Stop at the first nonzero class $P=P_d$ modulo such derivatives. If all terms disappear, the entropy is zero on every periodic input, impossible by coercivity on any nonconstant positive input.

For clarity, associate to a monomial $\prod_{i=1}^d D^{j_i}v$ the symmetrization of $\prod_i k_i^{j_i}$ in $d$ variables (average over permutations); extend linearly to the symbol $A$ of $P$. This is an isomorphism onto homogeneous symmetric polynomials of degree $2m$ divisible by $\prod k_i$. Applying $D$ multiplies the symbol by $\sum k_i$. Vanishing of $A$ on $\sum k_i=0$ is exactly the zero class: divide by this linear factor; the quotient remains symmetric and divisible by $\prod k_i$ since $d\ge2$.

Consequently
$$
 I(v)=\int_{\mathbb T} P(Dv,D^2v,\ldots)\,dx
$$
is not identically zero. Otherwise polarize the form, complexify, and insert $d$ integer-frequency Fourier modes with frequencies summing to zero. The resulting symbol vanishes on the entire integer lattice of the hyperplane (the common factor $i^{2m}$ is harmless), hence identically there. For $h=1+s v$ with fixed smooth real $v$,
$$
 {\cal S}[h]=s^d I(v)+O(s^{d+1}).
$$
Positivity for either sign of small $s$ implies $d$ is even and $I(v)\ge0$ for every $v$. The entropy production inequality, in the convention of HJ Lemma 4.5(a), similarly gives
$$
 DI(v)[D^4v]\ge0. \tag{1}
$$
Indeed the production is the first variation of $\mathcal S$ in the direction $D(h^n D^3h)=sD^4v+O(s^2)$. All expansions are of smooth finite jet expressions near $h=1$. Here $DI$ denotes the directional derivative of the functional.

## 2. The necessary flat-end identity

Suppose for contradiction that $\alpha<2mn/3$. We use HJ Proposition A.1 and Corollary 4.9 with their profile exponent $3/n$. Their reflection symmetry holds automatically because every monomial has even weight. They provide a smooth positive wave $H$ with
$$
 H'''=(1-H)H^{-n},\quad H(0)=2,\quad
 (H-1,H',H'')\longrightarrow0\quad(x\to-\infty),
$$
and, for the Euler derivative $\mathcal E\mathcal S$ of the original density, the identity
$$
 Z=H^n D(\mathcal E\mathcal S[H]),\qquad
 Z'''=\big(n-(n-1)H\big)H^{-n-1}Z . \tag{2}
$$
The strict exponent inequality is exactly the hypothesis $(3/n)\alpha<2m$ for this identity. It is an identity on the line, not an assertion of finite total entropy there.

Let $X=(H-1,H',H'')$. Choose $x_j\le-j$ maximizing $|X|$ on $(-\infty,-j]$, and let $s_j=|X(x_j)|$. These positive maxima exist by decay and uniqueness for the wave ODE. Pass to a subsequence with $X(x_j)/s_j$ converging to a unit vector. Then $v_j(x)=(H(x_j+x)-1)/s_j$ converges smoothly on compact intervals to a nonzero real $v$ satisfying
$$
 v'''=-v,\qquad |(v,v',v'')|\le1\quad(x\le0).
$$
Indeed $v_j'''=-(1+s_j v_j)^{-n}v_j$ and the limiting solution extends globally, so standard continuous dependence and differentiation apply. Boundedness on the negative half-line removes the root $-1$. Thus $v$ is a real combination of the conjugate modes $e^{\lambda_\pm x}$, $\lambda_\pm=(1\pm i\sqrt3)/2$, with both coefficients nonzero. In particular $v''=v'-v$.

Put
$$
 E_P(v)=\sum_{\ell\ge1}(-D)^\ell
 \frac{\partial P}{\partial (D^\ell v)} .
$$
Evaluating the equivalent density from §1 on $1+s_jv_j$ gives $s_j^{1-d}\mathcal E\mathcal S[1+s_jv_j]\to E_P(v)$ smoothly on compact intervals. Differentiating a positive-order jet lowers its degree by one; derivatives hitting the undifferentiated prefactor contribute only to higher orders. Thus (2), translated and divided by $s_j^{d-1}$, gives
$$
 (D E_P(v))'''=D E_P(v).
$$
But $E_P(v)$ is a sum of modes with exponents
$$
 k\lambda_+ + (d-1-k)\lambda_- ,\qquad 0\le k\le d-1.
$$
They are distinct, all with real part $(d-1)/2>0$. For even $d$ none has real part $1$ or $-1/2$, the real parts of cube roots of unity. No exponent is zero. Therefore $E_P(v)=0$. Because both mode amplitudes are nonzero and the exponents distinct, each coefficient of the homogeneous polynomial in the two mode amplitudes vanishes separately. We obtain the **polynomial identity**
$$
 E_P(v)=0\quad\text{after substituting }v''=v'-v,\quad
 (v,v')\text{ arbitrary}. \tag{3}
$$
The passage from two amplitudes to $(v,v')$ is invertible over $\mathbb C$. This step needs both modes, which is why we selected a real, backward-bounded nonzero solution.

## 3. Two finite rank calculations

Here are the ranks of (3) on the quotient in §1. Each entry is **dimension / rank**, in order $d=2,4,\ldots,2m$.

| $m$ | entries |
|---:|:---|
|1|1/1|
|2|1/1, 1/1|
|3|1/1, 1/1, 1/1|
|4|1/1, 2/2, 1/1, 1/1|
|5|1/1, 3/3, 2/2, 1/1, 1/1|
|6|1/1, 4/3, 4/4, 2/2, 1/1, 1/1|

[Direct calculation](jet.py): enumerate the unordered $d$ positive indices summing to $2m$. Subtract the count at $2m-1$ for the dimension since the total derivative is injective by its symbol. To get the rank, in each monomial remove one factor at a time, say of order $j$, apply $(-D)^j$ to the remaining product and sum. Use $v=x,v'=y$ as formal variables with $D=y\partial_x+(y-x)\partial_y$. The derivatives of $v$ starting at order zero cycle through $x,y,y-x,-x,-y,x-y$. Record the coefficients in degree $d-1$. Total derivatives have zero Euler derivative, so the rank of this full matrix is the quotient rank.

[Polarized calculation](polarize.py): write $e_j$ for the elementary symmetric functions in $d$ frequency variables. By the fundamental theorem of symmetric polynomials a basis on the hyperplane $e_1=0$ is $e_d$ times all monomials of weight $2m-d$ in $e_2,\ldots,e_d$, assigning weight $j$ to $e_j$. The polarized Euler derivative on $d-1$ exponentials is obtained by inserting a last frequency equal to minus their sum into $A$ and multiplying by $d$: the formal integration by parts supplies that last frequency. Hence (3) amounts to evaluating each basis element with the first $d-1$ frequencies chosen from $\lambda_\pm$. Divide all frequencies by $\lambda_-$, making the two values $1,\omega$ with $\omega^2+\omega+1=0$. The common scalar factor and the nonzero $e_d$ can be dropped. Use counts of $\omega$ from $0$ to $d/2-1$; exchanging the two modes gives the conjugate equations before rescaling. The code stores the two coefficients of $1,\omega$ as two real rows (equivalent to taking real and imaginary parts). This gives the same table.

## 4. Eliminating the exceptional line

The only kernel is one-dimensional at $(m,d)=(6,4)$. It is spanned modulo derivatives by
$$
 W(u)^2,\qquad u=v',\qquad W(u)=u u^{(4)}-u'u'''.
$$
Indeed $v'''=-v$ implies $u'''=-u$ and $u^{(4)}=-u'$, so $W$ vanishes identically on the modes, and the Euler derivative of its square vanishes too. For $u=\cos x$ we have $W=1$, showing the class is nonzero. Thus $I(v)$ is a strictly positive multiple of $\int W(v')^2$ by §1.

Take $u(x)=\sum_{j=1}^{12} a_j\cos(jx)$ with
$$
 (a_j)=(5470,1458,1048,792,87,-126,-59,10,16,3,-2,-1).
$$
It has a periodic primitive $v$. With brackets denoting the average over one period and $w=D^4u$, exact multiplication gives
$$
 16\langle W(u)\,[w u^{(4)}+u w^{(4)}-w'u'''-u'w''']\rangle
 =-716884344849750576232 .
$$
This is $16\langle W(u)\,DW(u)[D^4u]\rangle$. Since $D^4 v$ induces the variation $D^4 u$, this strictly negative value contradicts (1). See [the two exact calculations](README.md). This exhausts the possible leading terms and proves the stated order obstruction. In particular the argument does not assume that a polynomial certificate has any specific sum-of-squares representation.
