# What the finite tests decide

Throughout, references are to the [statement](statement.md). Rank is over the reals unless a modulus is given.

## Generic rank and a terminating test at each size

Use the real span of all iterated bracket fields, evaluated pointwise. Every entry is rational with denominators nonzero in the positive orthant. The largest evaluation rank $r$ is also the dimension after taking the span over rational functions: one nonzero minor suffices, and a nonzero polynomial cannot vanish on an open orthant. Thus $r$ holds on a dense open set, even the complement there of a proper algebraic set. By homogeneity $g^TX=g^TY=0$ and brackets also kill $M$. Hence $r\le m-1$.

On this regular set the pointwise span is a smooth involutive distribution (choose a local frame from bracket fields and apply the product rule). Frobenius gives exactly $m-r$ independent local smooth first integrals, as in [3, Theorem 3.3]. Conversely any integral annihilated by $X,Y$ is killed by all brackets. At rank $m-1$, $M$ is a submersion and supplies the single transverse coordinate locally. No assertion about connectedness of the regular set or reaching boundary points is needed.

Here are finite bounds for a symbolic disproof search. Put $D=\det K$ for the grounded matrix. Work with $D^2X,D^2Y$; both are polynomial of degree at most $2n-1$ by Cramer's rule. This multiplication does not change the rational span of the Lie closure: iterating the bracket product rule gives one inclusion, and multiplying back by the reciprocal gives the reverse.

Start with the span of these two polynomial generators over $\mathbb Q(g)$. Repeatedly adjoin brackets of each generator with the current basis, keeping independent columns. The two generators are independent: varying $a$ against $b$ with $a+b$ fixed changes $x$ by $K^{-1}\delta a$, which has arbitrary first two entries. Jacobi reduces all brackets to nested brackets with generators; the product rule ensures that a stationary rational span stays stationary (cf. [3, §3]). There can be at most $m-3$ strict increases, so words of length at most $m-2$ suffice. Indeed if every step up to then increases rank we already have $m-1$.

A polynomial bracket of length $\ell$ has degree at most $1+(2n-2)\ell$ by differentiation. Thus one even has a finite integer grid: take all such nested words, and compute all maximal candidate minors of size $m-1$ on
$$
 \{1,\ldots,d+1\}^m,\qquad d=(m-1)[1+(2n-2)(m-2)].
$$
Vanishing of all tests is equivalent to generic deficiency by iterated univariate interpolation. This expensive symbolic alternative uses **all** words up to the cutoff, not just a chain evaluated at one point. Likewise one can certify deficiency by exhibiting a rational subspace of dimension less than $m-1$ containing both generators and stable under their brackets with its basis. A plateau of numerical ranks at a single point does not certify deficiency.

## Short positive certificates

In edge order high inputs, low inputs, then lexicographic interior pairs, use the $n$ by $m$ matrix $B$ with columns $e_i$ for input edges and $e_i-e_j$ for interior edges. Put $a_0=(1,\ldots,1,0,\ldots,0)^T$ with $n$ ones. Then
$$
 K=B\operatorname{diag}(g)B^T,\quad R=K^{-1},\quad
 x=RB\operatorname{diag}(g)a_0,\quad d_0=a_0-B^T x,\quad z_i=B^TR e_i .
$$
The balance differential gives $dx=RB\operatorname{diag}(d_0)\,dg$. Hence $X=d_0\odot z_1$, $Y=d_0\odot z_2$. With $P=B^TRB$, differentiation once more gives
$$
 DX=-\operatorname{diag}(d_0)P\operatorname{diag}(z_1)
     -\operatorname{diag}(z_1)P\operatorname{diag}(d_0).
$$

Let $G'=X(G)$, $G(0)=g$, $W'=-W DX(G)$, $W(0)=I$. For any field $Z$,
$$
 \frac{d}{dt}\{W Z(G)\}=W [X,Z]\bigl(G\bigr).
$$
Thus successive ordinary Taylor coefficients of $W Y(G)$ are $\operatorname{ad}_X^jY(g)/j!$. In [verify.py](verify.py) stack the row $X^T$ followed by these rows for $0\le j\le m-3$ and delete the **last** column. A nonzero determinant proves full generic rank. The first $m-1$ columns are a convenient choice because the omitted conductance is positive. The bounded checker demands the nonzero minor itself, not merely a claimed rank.

At positive integer $g$, compute these rational recurrences modulo a prime $p>m$ with $K(0)$ invertible modulo $p$. The recurrence for the inverse series is obtained by equating coefficients in $KR=I$; all other divisions in computing the rows use integers between 1 and $m-3$. Thus reduction commutes with their computation. Nonzero modulo $p$ implies nonzero over the rationals. The converse need not hold. A failed witness says nothing conclusive.

[forward.py](forward.py) instead works with boundary voltages $+1,-1$ (divide the response gradients by two), reverses interior edge orientations, and differentiates both the voltage and adjoint linear solves with respect to initial data. This gives the forward flow Jacobian $J=\partial G/\partial g$. The program solves $JV=Y(G)$ coefficient by coefficient with $J(0)=I$ and checks every entry against the first calculation, then computes minors using SymPy's finite field domain. A separate [small-size check](algebra.py) differentiates scalar rational functions and Lie words directly at $n=2$.

Integer safety: the checker is restricted to $2\le n\le12$, $m\le90$, $p\le4093$. Positive integer inputs up to $10^9$ are reduced before array products. Matrices and vectors stored in coefficient lists are reduced after each step. For both transport codes the longest convolution sums at most 90 products with at most 90 summands per entry, each bounded by $(p-1)^2$. Even allowing two such sums, a further incidence multiplication and an extra modular factor before reduction, $2\cdot90^3\cdot4093^3<2^{63}$. Gaussian elimination reduces after each operation. Algebraic sample constraints in [algebra.py](algebra.py) use Python integers before conversion (even the unreduced voltages are at most $6\cdot19\cdot2002$); subsequent elimination there only uses reduced residues. The symbolic and scale tests use arbitrary precision.
