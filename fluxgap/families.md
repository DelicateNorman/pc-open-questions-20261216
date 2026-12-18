# Deterministic families and a barrier at six

Let $Q=2^n$. The question allows **all** binary alternating trilinear forms. Two restrictions help explain why reducing the leading constant is not immediate.

## Linear parameter spaces

Consider any linear assignment $a\mapsto\tau_a$ from $\mathbb F_2^d$ into the alternating 3-forms on $V=\mathbb F_2^n$, $d\ge n-2$. It need not be injective. For fixed independent $u,v$, the linear map $a\mapsto\tau_a(u,v,-)$ has image in a space of dimension $n-2$. Therefore
$$
 \frac1{2^d-1}\sum_{a\ne0} r(\tau_a)\ge
 3Q-2+(Q-1)(Q-2)\frac{2^{d-n+2}-1}{2^d-1}.
$$
The first term counts dependent ordered pairs. For $d=n$ this lower bound is $6Q-8$. In particular **if all nonzero parameter choices have the same rank**, no sequence of such $n$-parameter families goes below six in the limit. This applies, for example, to taking the scalar trace against $a$ of a trilinear determinant whose rescaling by field elements permutes the nonzero parameters transitively. The average alone is not a bound for the best parameter.

## Moore family

The binary trace monomial at step one and coefficient one has been studied in [3, Theorem 6]. See [4] for an earlier proposal to use the trace determinant for the deterministic construction question of [1]. We give a count for variable step and coefficient. For $n\ge4$, identify $V$ with $\mathbb F_Q$. Set $q=2^j$, $1\le j<n$, $\gcd(j,n)=1$, and write
$$
 \tau_a(u,v,w)=\operatorname{Tr}_{Q/2}
 \left(a\det\begin{pmatrix}u&v&w\\u^q&v^q&w^q\\u^{q^2}&v^{q^2}&w^{q^2}\end{pmatrix}\right)
 \quad(a\in\mathbb F_Q^*).
$$

For $j=1$ this is the third polarization of $\operatorname{Tr}(a x^7)$: expanding $x\,x^2 x^4$ gives the six terms of the determinant. The polar form of the first derivative in direction $u$ is precisely $\tau_a(u,-,-)$, giving the kernel comparison with [3].

With $e=q^2+q+1$, write any independent pair as $(u,ut)$, $u\ne0,\ t\notin\{0,1\}$. Put $s=t^q+t$, $b=a u^e$. On the third argument $uz$, the trace test is
$$
 \operatorname{Tr}\big(b(s y^q+s^q y)\big)=0\quad\text{for all }y=z^q+z.
$$
The image in $y$ is exactly the trace-zero hyperplane: the kernel is the binary field and the trace of each image is zero. By nondegeneracy of trace and Frobenius invariance this test is $(bs)^{q^{-1}}+bs^q\in\mathbb F_2$, with inverse exponent denoting inverse Frobenius. Raise to $q$ and multiply by $s^q$ to obtain
$$
 h+h^q\in\{0,s^q\},\qquad h=b s^{q+1}.
$$
Thus the nonzero possibilities for $h$ are $1,t^q,(t+1)^q$. Each contributes equally after summing over $t$: substitute $1/t$ or $1/(t+1)$ in the first case and use $s(1/t)=s(t)/t^{q+1}$ and $(q+1)^2=e+q$, absorbing the $e$-th power into $u$.

Here $\gcd(e,Q-1)$ is one if $3\nmid n$ and seven otherwise, by $\gcd(2^{3j}-1,2^n-1)=2^{\gcd(3j,n)}-1$ and $\gcd(q-1,Q-1)=1$. If $3\nmid n$, every nonzero $a$ gives exactly
$$
 r(\tau_a)=3Q-2+3(Q-2)=6Q-8 .
$$
This also follows by equality in the linear-parameter average and transitivity.

If $3\mid n$, let $\chi$ generate the group of complex multiplicative characters trivial on seventh powers. Orthogonality counts the solutions for $u$ by summing these seven characters on $a^{-1}s^{-(q+1)}$. Since $t\mapsto s$ is two-to-one onto the trace-zero hyperplane and $q+1$ is prime to seven,
$$
 r(\tau_a)=6Q-8+3 Z(a),\qquad
 Z(a)=\sum_{h=1}^{6}\chi^{-h}(a)
 \sum_{s\ne0}\chi^{-(q+1)h}(s)(-1)^{\operatorname{Tr}(s)} .
$$
Indeed the factor for trace zero is $1+(-1)^{\operatorname{Tr}(s)}$ after accounting for the two preimages, and the constant part sums to zero for each nontrivial character. The inner sums have modulus $\sqrt Q$: in the squared modulus substitute one variable equal to the other times $u$; the inner additive sum over the second variable is $Q-1$ at $u=1$ and $-1$ otherwise. Thus $Z$ is real, constant on each seventh-power coset and bounded in absolute value by $6\sqrt Q$. On the seven cosets it has mean zero and mean square $6Q$ by character orthogonality. At least one value is $\le-\sqrt Q$: otherwise the seven positive quantities $Z+\sqrt Q$ would have sum of squares strictly smaller than the square of their sum, whereas both are $49Q$.

Consequently in these dimensions the family achieves
$$
 \min_{a\ne0} r(\tau_a)\le6Q-8-3\sqrt Q,
$$
but every choice, including varying coprime Frobenius steps, has ratio tending to six as $n$ grows.
