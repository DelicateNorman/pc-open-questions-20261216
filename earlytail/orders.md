# Extension: all standardized integer cumulants

This supersedes the fixed low-order sign test in [ring.md](ring.md). Use its notation and [passage normalization](passage.md). For $n\ge2$ define
$$
 B(z)=W'(z)=\sum_{i\ge0} b_i z^i,\qquad V=b_1,\quad b_0=1 .
$$
Then $n!\,b_n/V^{(n+1)/2}$ is the standardized cumulant of order $n+1$ for a full period. The limit for a large entropy threshold, multiplying the standardized cumulant by $q^{(n-1)/2}$, has one more factor $A^{(n-1)/2}$.

Every $b_i$ is positive. Indeed
$$
 B(z)=\frac{F'(-z)}{\sqrt{(F(-z)+k)(F(-z)+1/k)}}
 =\int_k^{1/k}\frac{F'(-z)}{F(-z)+t}
 \,\frac{dt}{\pi\sqrt{(t-k)(1/k-t)}} .
$$
The equality near zero follows by the cosine substitution. All intermediate translates have negative real zeros by the alternating inequalities. For each such $t$ the integrand before the measure is a sum of $1/(a-z)$ over the roots $-a$, counted with multiplicity, and these are bounded away from zero uniformly in $t$ for fixed $F$.

Along any one-critical-value variation parameterized by $p$ as in [ring.md](ring.md), use $y=y_j$ and put
$$
 C(z)=B(z)/(1-yz)=\sum_{i\ge0} C_i z^i .
$$
Thus $C_1=V+y$. We have $\dot W(z)=-z^2 C(z)$ so $\dot b_i=-(i+1)C_{i-1}$ for $i\ge1$. Consequently
$$
 \frac{d}{dp}\left(b_n/V^{(n+1)/2}\right)
 =(n+1)V^{-(n+3)/2} D_n,\qquad
 D_n=b_n-VC_{n-1}=C_n-C_1 C_{n-1}.
$$
At a fixed polynomial $D_n$ strictly decreases with the chosen $y$, since $C_{n-1}=\sum_{j=0}^{n-1} y^{n-1-j} b_j$. The same first-order argument now forces every possible non-tight local minimum to have **only** the last constraint slack, with $D_n=0$ there.

## Four endpoints and the second variation

Suppose this happens. In $B(z)$ every tight critical point supplies a double zero of one translated polynomial, canceled after taking the square root by one factor of $F'(-z)$. This accounts for $2(m-2)$ of the $2m$ roots. The only remaining numerator factor $1-yz$ is removed in $C$. Thus
$$
 C(z)=\prod_{j=1}^4(1-\lambda_j z)^{-1/2}
$$
for four positive numbers. Set $a=C_1=\frac12\sum_j\lambda_j$.

First $\lambda_{\max}\ge a$. Otherwise write $h_i=\tfrac12\sum_j\lambda_j^i$ for $i\ge1$. The logarithmic derivative gives $nC_n=\sum_{i=1}^n h_i C_{n-i}$. Therefore
$$
 n(C_n-a C_{n-1})=\sum_{i=2}^n(h_i-a h_{i-1}) C_{n-i}<0,
$$
a contradiction. The [four-factor coefficient lemma](four.md) gives $(j+1)C_{j+1}\ge j\lambda_{\max}C_j\ge j a C_j$. Hence
$$
 j C_j\le (n-1) C_{n-1} a^{j-(n-1)}\quad(0\le j\le n-2).
$$

Differentiating $(1-yz)C=B$ and using $\dot W=-z^2 C$ gives
$$
 \dot C_{n-1}=\sum_{j=0}^{n-2}(\dot y-2-j)C_j y^{n-2-j}.
$$
For the last critical point $\dot y\ge2$. Thus
$$
 \dot D_n=-(n-1)C_{n-1}-V\dot C_{n-1}
 \le (n-1)C_{n-1}
 \left[-1+\frac Va\sum_{i=0}^{n-2}(y/a)^i\right]<0
$$
because $a=V+y$ and $0<y<a$. This contradicts a local minimum and forces complete tightness at the minimum in each degree that realizes the global minimum. Compactness, the Chebyshev argument, and the fast-block construction give the uniform-ring envelope for **every** fixed integer cumulant order at least three. This is submitted as a derivation for review, not as a prior literature result. It concerns cells consisting of one bare path only.
