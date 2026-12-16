# Third-order parity-odd metric tensors: a symbol bound and dimension five

[General question](statement.md) · [Navarro and Navarro (NN), arXiv:2612.24992v1](https://arxiv.org/pdf/2612.24992v1)

**Partial results for review.** We derive a restriction on the leading symbol that strengthens NN (4.3), and propose a proof that in dimension **five** the parity-odd space is zero for every signature. Thus in five dimensions the full oriented space has basis $L_0,L_1,L_2$ in NN (1.1). This does not classify all higher dimensions. The argument uses NN's reduction; in particular it does not assume realizability of symbols.

## 1. The reduction we use from NN

Write $g_j$ for the coordinate array of metric derivatives of order $j$. By NN Lemma 2.1, a rule as in the question is polynomial in $g_3$ of degree at most $n-1$. If the top degree is $m>0$, NN Lemmas 4.1 and 4.2 and Proposition 4.4 inject the associated graded space into a sum of special-orthogonal invariant spaces $\mathrm{Div}_{d,m}$. Here $d$ counts differentiations in $g_2$ at a flat jet, and $m$ counts those in $g_3$. In particular some leading symbol must be nonzero. If $m=0$, NN Proposition 2.3 already excludes an odd part.

Use the cotangent space $V$ with its inverse metric. A symbol is encoded by a polynomial $\Psi$ tested against

- $d$ second-order slots $a_i^2\otimes b_i^2$;
- $m$ third-order slots $u_j^2\otimes p_j^3$;
- an output test $u_0^2$.

Powers are symmetric powers. The symbol is symmetric under permutations within each list of slots. It has the indicated degrees, and polarization recovers it from this polynomial. Write $L=\operatorname{span}(p_1,\ldots,p_m)$ and $W=V/L$. In particular, NN Definition 4.3 gives these necessary conditions:

1. For fixed other arguments $\Psi$ evaluates an alternating $(m+1)$-form on $\mathrm{Sym}^2 W$ at $[u_0]^2,\ldots,[u_m]^2$.
2. It vanishes when a class $[u_j]$ equals any $[a_i]$ or $[b_i]$.
3. It is invariant under $a_i\mapsto a_i+\lambda b_i$.

The symbols of an odd rule transform by the determinant character under the full orthogonal group: orientation reversal changes the rule's sign. Thus $-I$ gives $m\equiv n\pmod 2$ by total degree. This observation selects only the odd part.

## 2. Plane kernels in arbitrary dimension

Assume the $p_j$ independent, which suffices by density. Put $h=n-m$ and $N=h(h+1)/2$. In particular $N\ge m+1$ is necessary. For fixed slots other than the $u_j$, let $\beta$ denote the alternating form in §1.

The rule for $a_i\mapsto a_i+\lambda b_i$ together with bidegree $(2,2)$ gives symmetry under interchange of $a_i,b_i$ by NN Lemma 2.2. Therefore a change of frame in that pair multiplies the form by the square of the determinant (shears, swaps and scalings generate the group). Consequently the **entire** plane $A_i=\operatorname{span}([a_i],[b_i])$ in $W$ supplies kernel vectors $x^2$ for $\beta$. Indeed any nonzero combination can be placed in the first position and §1 applies; polarize the other arguments. Thus $\sum_i\mathrm{Sym}^2 A_i$ lies in the kernel.

For $h\ge4$, the resulting necessary condition is

$$
3d+m+1\le N .
$$

To see this, the annihilator of the sum of symmetric squares is the space of quadrics on $W$ vanishing on $d$ general planes, or projectively $d$ general lines in $\mathbb P^{h-1}$. The Hartshorne–Hirschowitz theorem at degree two gives dimension $\max(0,N-3d)$; see [Aladpoosh and Catalisano, Theorem 1.1](https://arxiv.org/pdf/1708.07610v2). Generic maximal rank over the complex numbers also holds over the reals since a nonzero minor is a nonzero polynomial with real coefficients. The quotient must still support an alternating $(m+1)$-form. This improves the $2d$ count in NN (4.3). For $h=3$ a quadric vanishing on distinct planes is divisible by each defining linear equation; the quotient dimensions for $d=0,1,2,\ge3$ are $6,3,1,0$. For $h=2$ a single general plane fills $W$; $h\le1$ cannot support the alternating form.

**Degree-two check independent of the line theorem.** Work over the complex numbers. Projective quadrics of rank $k$ have dimension $k(2h-k+1)/2-1$ by choosing the radical and a nondegenerate form on the quotient. For a fixed such quadric, a plane on it has image of dimension $j=0,1,2$ modulo the radical. In the Grassmannian of planes of dimension $2(h-2)$ these strata have respective codimensions $2k,k,3$ when nonempty:

- For $j=0$ choose a plane inside the radical.
- For $j=1$ choose a line in the radical (dimension $h-k-1$), an isotropic line in the quotient ($k-2$), and a lift modulo the first line ($h-k-1$).
- For $j=2$ an isotropic plane in a nondegenerate $k$-space has dimension of choices $2(k-2)-3$ (the three Gram equations are independent by nondegeneracy); a lift contributes $2(h-k)$.

For $k=1$ only $j=0$ occurs. Thus each plane costs at least two dimensions for $k=1,2$ and three for $k\ge3$. Counting incidences with $d$ planes, the generic projective fiber has dimension at most the maximum of $2h-2-2d$ and $N-1-3d$, with negative bounds meaning the corresponding incidence cannot dominate. The first bound is negative for $d\ge h$ and for $d\le h-1$ it does not exceed the second since $(h-1)(h-2)/2\ge h-1$. This proves the same formula, as each plane imposes at most three linear conditions.

## 3. Dimension five: preliminary reductions

Now $n=5$. The parity and degree bounds give $m=1$ or $3$. For $m=3$ one has $N=3<4$. For $m=1$ write $p=p_1$, $u=u_0$, $v=u_1$. Then $\dim W=4$, $N=10$ and $d\le2$. The latter fact also follows without a dimension count: three general planes contribute at least nine independent squares, as witnessed in a basis $a,b,c,e$ by the planes with bases $(a,b),(c,e),(a+c,b+e)$. The mixed terms from the third plane are independent modulo the first two symmetric squares.

We can argue in Euclidean signature, allowing complex coefficients. Indeed all the polynomial equalities used here extend by complexification, and any fixed signature is carried to the Euclidean form by a complex change of basis. The infinitesimal invariance identities extend to the complexified orthogonal Lie algebra, hence after that change of basis to invariance under the connected compact group $\mathrm{SO}(5)$. The odd total degree gives the determinant character on $\mathrm O(5)$ using $-I$. Vanishing on real test vectors in this basis implies polynomial vanishing. The quotient-space conditions here are polynomial identities: for example substitute $u=a_i+\lambda p$ for the coincidence test and add a multiple of $p$ to $u$ for the descent test.

**Case $d=0$.** A reflection fixes the three arguments $p,u,v$ and reverses orientation, forcing zero.

**Case $d=1$.** Denote the pair by $a,b$. The polynomial vanishes on dependent lists $p,u,v,a,b$ by reflection and is divisible by their determinant. We use here and below that the singular square matrices form the irreducible determinant hypersurface, whose real rank-one-deficient points are dense in the algebraic sense (one may factor through a space of dimension one less). The quotient is orthogonally invariant, linear in each of $u,v,a,b$, symmetric in $u,v$ and alternating in $a,b$. For fixed nonzero $p$ restrict $u,v$ to $p^\perp$, which suffices for the original polynomial by descent. By polarization test the quotient at $v=u$. This gives an alternating bilinear form in $a,b$ invariant under every orthogonal map fixing $p,u$.

Reflections of individual axes perpendicular to $p,u$ confine it to the span of $p\wedge u$ after metric identification, and reflection of $u$ kills this last possibility since the evaluation is quadratic in $u$. Thus the quotient on the restricted list is zero and so is the original polynomial.

## 4. Dimension five: two second-order slots

Write the pairs as $(a,b),(c,e)$ and their projected planes as $A,B$. Generically $W=A\oplus B$, and the kernel already contains $\mathrm{Sym}^2 A+\mathrm{Sym}^2 B$. Thus $\beta$ factors through the mixed summand $A\otimes B$ of $\mathrm{Sym}^2 W$. Suppress projection brackets and let $\odot$ denote the symmetric product. Consider

$$
\Xi(p,a,b;c,e)=\beta(a\odot c,a\odot e).
$$

The dependence of $\beta$ on the two frames and $p$ is implicit. This is a polynomial, by polarization. It suffices to show $\Xi=0$ for all inputs:

- Changing the frame of $A$ changes $\beta$ only by a nonzero factor. Thus we would have vanishing on two mixed terms with any common first factor. Swapping the two slots (a symmetry of the differential) gives the corresponding vanishing for a common second factor.
- In the basis $a\odot c,a\odot e,b\odot c,b\odot e$, only the entries $14$ and $23$ could then survive. Testing the common factors $a+b$ and $c+e$ makes both their difference and sum zero. Vanishing for generic frames suffices by polynomiality.

### Factoring the pseudoscalar

A frame change of $(c,e)$ multiplies $\Xi$ by the **cube** of its determinant: two powers from the slot and one from the alternating evaluation. We may therefore use orthonormal $c,e$ spanning a fixed two-plane $P$ in the original five-space. Put $T=P^\perp$, so $\dim T=3$. Write the original vectors in $P\oplus T$ as

$$
p=(P_0,Z),\qquad a=(A_0,U),\qquad b=(X,D).
$$

For a block orthogonal transformation $(g_P,g_T)$ of the three variable arguments, $\Xi$ transforms by $\det g_T$: the full determinant character is divided by $(\det g_P)^3$ to restore the fixed frame. In particular a reflection on $T$ shows that $\Xi$ vanishes when $Z,U,D$ are dependent. As in §3 it follows that

$$
\Xi=\det(Z,U,D)\ H(P_0,Z;A_0,U;X,D).
$$

The quotient $H$ is invariant under $\mathrm O(P)\times\mathrm O(T)$. The degrees of $\Xi$ in $p,a,b$ are $3,4,2$, so those of $H$ are $2,3,1$. The shear $b\mapsto b+\lambda a$ preserves both $\Xi$ and the determinant, hence $H(p,a,a)=0$ by linearity in its last vector.

### Why a first derivative must vanish

Fix $Z\ne0$, $p,b,A_0$ and let $U=\lambda Z+\epsilon Y$. In $W$ the class of $a$ is then $c'+\epsilon y$ where $c'$ comes from $A_0-\lambda P_0\in P$. For $c'\ne0$ change the fixed frame of $P$ to use this vector first. The frame factor is independent of $\epsilon$. Now, modulo the kernel of the form at the current $\epsilon$,

$$
2a\odot c'=a^2+(c')^2-(a-c')^2\equiv-\epsilon^2 y^2,\qquad
a\odot e'\equiv\epsilon y\odot e'.
$$

Here $e'$ completes that frame. Both squares in the first sum are in the kernel, as is $c'\odot e'$. Thus $\Xi=O(\epsilon^3)$; there is no pole from the varying $\beta$, whose evaluations are polynomial. The conclusion about its first three coefficients holds also for the exceptional frame by polynomiality. For generic $Y,D$ the determinant vanishes to exactly first order, giving

$$
H|_{U=\lambda Z}=0,\qquad \partial_U H|_{U=\lambda Z}=0
$$

for all values of the parameters by polynomiality. More explicitly, the constant term and the directional derivative vanish for all $Y$ with $\det(Z,Y,D)\ne0$, then for all $Y,D$ by density. The argument used a generic nonzero $Z$ and extends as a polynomial identity.

### Elimination without computation

Setting $\lambda=0$ shows that every term in $H$ contains degree at least two in $U$. Differentiating the value identity with respect to $Z$ and using the derivative identity shows that $\partial_Z H$ also vanishes for $U=\lambda Z$. For fixed $U$ these identities hold at $Z=tU$ for every $t\ne0$, hence also $t=0$. Every term has degree at least two in $Z$, and therefore exactly two, with no $P_0$ dependence. For fixed nonzero $U$, the quadratic dependence on $Z$ has $U$ in its radical, so we may replace $Z$ by its orthogonal projection onto $U^\perp$.

Split by the two components of $b$. In the $X$ part invariance under $-I_P$ requires one factor of $A_0$ (there is room for at most one); in the $D$ part it requires none. In $H(p,a,a)=0$ the two parts have degrees two and zero in $A_0$, so each vanishes separately there.

The first part is an orthogonally invariant bilinear form in $A_0,X$ with zero diagonal, hence zero by reflections. The second is linear in $D$ for fixed $Z,U$. Take $Z\perp U$ as justified above. Reflections fixing $Z,U$ restrict its representing vector to their span. Reflection reversing $Z$ removes the $Z$ component since $H$ has degree two in $Z$. Its value at $D=U$ is zero, removing the $U$ component. This proves $H=0$ and therefore $\Xi=0$. The zero-vector cases follow by continuity.

All leading symbols allowed in dimension five now vanish. By the injection in NN Proposition 4.4 there can be no positive third-derivative degree, and NN Proposition 2.3 eliminates the remaining odd part. This use of the injection requires no converse.

## 5. Independent checks on the elimination

Run with Python 3.12.3, assertions enabled. The first check uses only the standard library. The second also uses SymPy 1.14.0 and python-flint 0.9.0.

~~~sh
python3 -B verify.py
python3 -B crosscheck.py
~~~

These rank calculations are independent of the last reflection argument, **not** of the necessary identities for $H$. By the first fundamental theorem for orthogonal invariants (e.g. [Lehrer and Zhang, Theorem 3.1](https://arxiv.org/pdf/1612.03998v1)), a spanning list for $H$ consists of products of three scalar products, each in $P$ or $T$, using the slots $p,p,a,a,a,b$. This follows by separate polarization and orthogonal contraction in each block. There are 22 distinct products before imposing the constraints; spanning suffices.

[verify.py](verify.py) generates integer rows from $H(p,a,a)=0$ and the two identities at $U=\lambda Z$. It varies all five components of $a$: the derivatives in $A_0$ vanish too, because the value identity holds for every $A_0$. The weights $1,-8,8,-1$ at $-2,-1,1,2$ give 12 times the derivative of a cubic along that line. The first 22 rows have full rank modulo 1009, hence also in characteristic zero. The sampled equations are necessary for every admissible polynomial, so finite evaluation gives an exact certificate. Among the 48 sampled equations, omitting the slopes gives rank 19, and omitting the shear gives rank 20.

For example, with all dots taken in $T$,

$$
(Z\cdot U)\left[(U\cdot U)(Z\cdot D)-(Z\cdot U)(U\cdot D)\right]
$$

passes the shear and value conditions. At orthogonal unit $Z,D$ and $U=Z+tD$ it equals $-t$, failing the derivative condition. This is a control on the **reduced constraints**, not a tensor solution.

[crosscheck.py](crosscheck.py) computes the first minor over the integers (residue 406 modulo 1009). For a separate check it regenerates contractions by matching labelled slots, then compares polynomial coefficients on the restricted inputs

$$
p=(r,s,1,0,0),\quad a=(1,0,t,h,0),\quad b=(b_0,b_1,b_2,b_3,0).
$$

Use the shear identity and the constant and linear coefficients in $h$ at zero. This gives a different 48-by-22 integer matrix, again of rank 22. No assumption that the slice meets every orbit is needed: it already gives full column rank. Finally the three-plane example in §3 gives rank nine directly.

## Scope and credit

As of 16 December 2026 we found no full classification in the Commons data and proposals, recent arXiv literature, INSPIRE, DataCite, OpenAlex or public GitHub. The source was recent and indexing incomplete; in particular the exact DOI lookup in OpenAlex returned no record at check time. The general question belongs to Alberto Navarro and José Navarro.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), Commons proposers, 50% each for supervision and computational resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with searches, derivations, code, verification and writing. [Selected research excerpts](trace.jsonl). Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Third-party excerpts belong to their sources.
