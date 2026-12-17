# Excluding 6501 through 6527

For each proposed integer $d$, let $F(t)=\sum_{i=0}^{16}e_i t^{16-i}$ be the real-rooted monic integer polynomial from [the arithmetic argument](arithmetic.md), with $e_0=1$. Newton's identities are
$$
 p_k=-ke_k-\sum_{j=1}^{k-1}e_j p_{k-j},\qquad 1\le k\le16.
$$
The first three powers fix the first three coefficients. At each subsequent depth $k$, divisibility of $p_k$ gives one linear congruence on $e_k$; both programs include all solutions. The real-rooted test uses
$$
 F_k(t)=\frac{F^{(16-k)}(t)}{(16-k)!}
 =\sum_{i=0}^k\binom{16-i}{k-i}e_i t^{k-i}.
$$
Every such derivative must have only real roots by Rolle's theorem, counting multiplicities. Write $F_k=f+e_k$. Its derivative is known from the parent.

## Finite interval for a coefficient

Each root of $F$ has absolute value at most $\sqrt{p_2}<48$, so $|e_k|\le\binom{16}{k}48^k<2^{120}$. If $f'$ has a multiple root, it must be a root of $f+e_k$: away from the roots of a real-rooted polynomial its logarithmic derivative has strictly negative derivative. At a root of multiplicity $m$ the derivative has multiplicity $m-1$. Thus $\gcd(f',f'')$ must divide $f+e_k$ over the rationals. This either specifies a single integer or excludes the parent.

Otherwise one can narrow the interval using
$$
 (f(t)+e_k) f''(t)\le \frac{k-1}{k} f'(t)^2 \le f'(t)^2
$$
at any real $t$. Indeed apply Cauchy–Schwarz to the $k$ reciprocal differences from the roots and extend by continuity. The first implementation uses the weaker version, the second the stronger. Numerical roots only suggest rational test locations; evaluation and rounding of the resulting bounds are exact. Missing a good test location could cause a wider search or an explicit error, not an exclusion.

## Independent real-root checks

* [sieve.py](sieve.py) forms the symmetric coefficient matrix of
$$
 \frac{p(x)p'(y)-p(y)p'(x)}{x-y},\quad p=F_k .
$$
For a real-rooted polynomial this kernel equals the sum over roots $\alpha$ with multiplicity of $[p(x)/(x-\alpha)][p(y)/(y-\alpha)]$. Its matrix $B$ in monomials must therefore be positive semidefinite, so $\det(tI+B)$ has nonnegative coefficients. Only necessity is used.
* [sturm.py](sturm.py) forms the divided derivatives afresh and uses the negative polynomial remainder sequence starting with $p,p'$, with only positive rescalings. If the gcd degree is $g$, all roots real would give $k-g$ distinct real roots. By Sturm's theorem the variation drop from negative to positive infinity must then be $k-g$. There are at most $k-g$ steps since degrees strictly decrease down to $g$. Hence each step drops exactly one degree and all leading coefficients must be positive (zero variations at positive infinity). For repeated roots one may divide the entire chain by its common monic gcd first; the variations at each infinity are unaffected and the simple roots after division have the usual crossing signs since the second entry carries positive multiplicity factors there.

## Result

The [counts](counts.txt) give numbers of retained prefixes at depths 4 through 16, stopping immediately at zero. Through 6527, only $6520,6522,6524,6526$ have complete polynomials before the [rank filter](rank.md): respectively 1, 1, 4, 9. None pass it. Thus every assignment violates at least 6528 lines.

At 6528 there is one remaining spectral candidate after all tests:
$$
 t^{12}(t^4-40t^3-240t^2-416t-224).
$$
This is a boundary control only. We do not infer that such a matrix or an assignment realizing that spectrum exists.
