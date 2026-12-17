# Arithmetic constraints on the paired spectrum

**Partial result for review.** We obtain a lower bound of 6528 for the [problem](statement.md). This note gives the necessary conditions. [Enumeration](enumeration.md) describes the finite calculation; [rank.md](rank.md) supplies the last filter. The starting trace, square and Kramers identities are from Jonah [3] and Donahue [4]; we include details to fix conventions. No conjecture about the symmetry of an optimizer is used.

## The operator

Write $S$ for the 495 labels, $\epsilon_v\in\{1,-1\}$ for the assigned signs, $A=\sum_{v\in S}\epsilon_vP_v$ and $d$ for the violation count. Let $d_v$ count the violations through $v$. For the all-plus assignment $d=8020$ and all local counts are even. Every label lies on 119 lines. These finite facts are checked in two ways, by [bits](verify.py) and [matrices](matrices.py): loop over all distinct commuting pairs, retaining each unordered triple once. The all-plus local counts are obtained by counting the triples with negative product at each of their three labels.

Anticommuting cross terms in $A^2$ cancel. Commuting distinct pairs close on the third label by polarization of the quadratic form. Each unordered pair on a line contributes twice with the product sign of that line times the two assigned signs. Therefore
$$
 A^2=495I+\sum_{v\in S}(238-4d_v)\epsilon_vP_v,\qquad
 \frac{\operatorname{Tr}A^3}{32}=6(19635-2d).
$$
Here $\operatorname{Tr}A=0$, $\operatorname{Tr}A^2/32=495$ by Pauli orthogonality. The antiunitary given by complex conjugation followed by $Y$ on bit zero commutes with these Paulis and squares to $-I$. Each eigenspace is a sum of orthogonal pairs: take a unit vector and its orthogonal image, then repeat on the invariant orthogonal complement.

Counting one eigenvalue per pair, the 16 real numbers have sum zero and mean square 495. Their mean cube is at most $495\cdot14\sqrt{33}$: on this sphere in the zero-sum plane Lagrange multipliers give at most two distinct roots of one quadratic, and for $k$ positive entries the mean cube is $495^{3/2}(16-2k)/\sqrt{k(16-k)}$, maximal at $k=1$. Thus $d\ge6501$: at $6500$ the cube required is $39810$, and $39810^2>495^2\cdot196\cdot33$.

## Parity and the shift

Let $E=\{v:\epsilon_v=-1\}$ and let $w$ be the binary sum of its labels. Because 119 is odd, $d\equiv |E|\pmod2$. For each $v$, toggling itself changes the parity of $d_v$ and toggling any other commuting point does so exactly once. Thus, with $B$ the binary symplectic pairing,
$$
 d_v\equiv |E|+B(v,w)\pmod2.
$$

Take $a=5$ for even $d$ and $7$ for odd $d$, and put $C=(A+aI)/2$. This matrix has Gaussian integer entries. In fact the all-plus matrix plus $I$ is entrywise divisible by 4, as [matrices.py](matrices.py) also checks. For a direct proof fix an output and input computational basis vector. Their difference fixes the flip mask $x$; the phase masks $z$ in this entry satisfy at most one affine binary constraint from $Q=0$, now including the identity. The phase as a function of $z$ is a product of five factors $1+c_i z_i$, with $1+c_i\in\{\pm1,\pm i\}$. Each $c_i$ is divisible by $1+i$. In its expansion a monomial fixing $j$ bits to one sums to zero or a multiple of $2^{\max(0,4-j)}$ over the constraint. The total has at least four factors of $1+i$. The assigned flips subtract $2P_v$ and $a-1$ is even, proving integrality of $C$.
By Hermiticity the characteristic polynomial is in $\mathbb Z[x]$. It is the square of a monic real-rooted degree-16 polynomial $F$ by even multiplicities. This monic square root is rational by successive coefficient comparison and integral by Gauss's lemma.

## Power sums

Use integer Pauli coefficients to mean integer linear combinations of the Hermitian five-qubit Pauli basis **including the identity**. Squaring such a combination yields integer Pauli coefficients: cross terms either cancel or contribute even multiples. On multiplying two different such combinations the coefficients may be Gaussian integers, but in a Hermitian product they are real, hence integers. The scalar coefficient is normalized trace.

Set $T=C^2/2$. We have
$$
 2T=C^2=\frac{495+a^2}{4}I+
 \sum_{v\in S}\epsilon_v\frac{119+a-2d_v}{2}P_v .
$$
Its identity coefficient is even; the odd coefficients occur exactly on $H=\{v\in S:B(v,w)=1\}$. This follows from the shift and the parity formula.

**Claim.** $T^2$ has integer Pauli coefficients. Indeed in $(2T)^2$ the identity coefficient is $|H|$ modulo four. For a nonidentity output $z$ only unordered commuting pairs $v,v+z\in H$ can contribute nontrivially modulo four, each contributing two. For such pairs necessarily $Q(z)=0$ and $B(z,w)=0$. Under these conditions their ordered count is
$$
 \#\{v:Q(v)=0,\ B(v,w)=1,\ B(v,z)=0\}.
$$
This and $|H|$ are multiples of four: restricting to the affine linear constraints either gives the empty set or leaves at least eight binary variables, on which the condition $Q=0$ is quadratic or simpler. To see divisibility directly, write the zero indicator as half of one plus half of $(-1)^Q$, expanding the latter as a product of $1-2m$ over the constituent square-free monomials $m$ of the binary polynomial. A term selecting $j$ monomials has at least $j+\max(0,8-2j)\ge4$ factors of two in its sum over the cube, before division by two. Thus the unordered count is even and every coefficient of $(2T)^2$ is divisible by four.

For $\ell\ge0$ we now know $T^\ell$ has integer coefficients for even $\ell$, and at worst half-integer coefficients for odd $\ell$. In the latter case $2T^\ell$ has even coefficient sum: it is $(2T)(T^2)^{(\ell-1)/2}$ and $2T$ has this property. For this multiplication rule reduce Gaussian coefficients modulo $1+i$; all Pauli product phases then equal one, so the sum of coefficients modulo that prime is multiplicative.

Crucially, every power of $T$ is supported on the identity and $S$: these span a space closed under the symmetrized product $(XY+YX)/2$ by the same commuting-pair rule, and multiplying powers is such a product. On this support **all** coefficients of $2C$ are odd. Thus the scalar coefficient of $CT^\ell$ is in $\tfrac12\mathbb Z$ even for odd $\ell$, since the scalar coefficient of $(2C)(2T^\ell)$ is the dot product of the coefficient lists and is even.

Let $p_k$ denote the sum of $k$th powers of the 16 roots of $F$, so $p_k=16$ times the scalar coefficient of $C^k$. Substituting $C^{2\ell}=2^\ell T^\ell$ gives the necessary divisibilities
$$
 2^{\lfloor k/2\rfloor+3+\mathbf 1_{4\mid k}}\ \mid\ p_k \quad(k\ge1).
$$
In particular the first three values, also fixed by the traces above, are
$$
 p_1=8a,\quad p_2=4(495+a^2),\quad
 p_3=2[6(19635-2d)+3a\cdot495+a^3].
$$
We impose further restrictions on the [low-rank candidates](rank.md).
