# A bound uniform in the dimension and the five ranks

We submit the following argument for review. Notation and physical order are as in the [statement](statement.md). Let $S=\sum_i P_i$ and $\lambda=\lambda_{\max}(S)$. For $\lambda>2$ we claim
$$
 (\lambda-2)\lambda(\lambda-1)^2\le 12M.
$$
In particular $\lambda-2\le6M$ always, including at $M=0$. No pair is assumed to commute except as forced by orthogonality.

## Reordering and local estimates

In **chord order** write $A_i=P_{2i}$, with indices modulo five. Thus $A_i A_{i+2}=0$ and $t_i=\|[A_i,A_{i+1}]\|=T_{2i}$. Since $2(i+2)=2i-1\bmod 5$,
$$
 M=\max_i t_i t_{i+2}.
$$
Use $D=S-2I$ and the orthogonal projection $Q_i=I-A_{i-1}-A_{i+1}$. Multiplying out and deleting zero products gives
$$
 A_i D A_i=-A_i Q_i A_i,\qquad A_i D A_{i+1}=0,\qquad
 A_i D A_{i+2}=A_i A_{i+1} A_{i+2}.
$$
Choose a unit top eigenvector $\psi$, put $a_i=\|A_i\psi\|$, so $\sum a_i^2=\lambda$. For $s=\pm1$ write
$$
 x_i^s=A_i A_{i+s}\psi,\quad e_i^s=(I-A_{i+s})x_i^s,\quad d_i^s=Q_i x_i^s.
$$
We have
$$
 \|d_i^+\|\le\|e_i^+\|\le t_i a_{i+1},\qquad
 \|d_i^-\|\le\|e_i^-\|\le t_{i-1} a_{i-1}.
$$
Indeed $e_i^s=[A_i,A_{i+s}]A_{i+s}\psi$ and $d_i^s=Q_i e_i^s$. There are also estimates using the score on the other side:
$$
 \|A_{i-1}x_i^+\|\le t_{i-1} a_{i+1},\qquad
 \|A_{i+1}x_i^-\|\le t_i a_{i-1}.
$$
Here $A_{i-s}x_i^s=[A_{i-s},A_i]A_{i+s}\psi$ because $A_{i-s}A_{i+s}=0$.

## Separating the cross terms

Use the sum of the ten directed terms
$$
 z=\sum_{i,s}x_i^s=(S^2-S)\psi=\lambda(\lambda-1)\psi .
$$
In $\langle z,Dz\rangle$ the same-site terms give $-\sum_i\|d_i^++d_i^-\|^2$, and neighboring sites contribute zero. Each remaining pair occurs once as $(i,i+2)$ up to reversal. Put
$$
 h_i^{su}=\langle x_i^s,Dx_{i+2}^u\rangle
 =\langle x_i^s,A_{i+1}x_{i+2}^u\rangle.
$$
We need twice the real part of their sum. For $x=x_i^s,\ y=x_{i+2}^u$ the four cases are
$$
\begin{aligned}
 h_i^{ss}&=-\langle e_i^s,e_{i+2}^s\rangle,\\
 h_i^{-+}&=\langle A_{i+1}x,A_{i+1}y\rangle,\\
 h_i^{+-}&=\langle A_{i-1}x,A_{i+3}y\rangle
             -\langle d_i^+,d_{i+2}^-\rangle .
\end{aligned}
$$
For the first line expand the two complements: $\langle x,y\rangle=0$, the two subtracted projections are mutually orthogonal, and only the one at $i+1$ contributes. For the last line expand $Q_iQ_{i+2}$: the common projection at $i+1$ contributes once with a minus sign, the two outer projections survive as a product, and the remaining terms vanish between $x$ and $y$. [words.py](words.py) also checks these identities without commuting the symbols.

Set aside just the final negative inner product. In order $++$, $--$, $-+$, $+-$, the four remaining terms are bounded in absolute value by $a_{i+s}a_{i+2+u}$ times, respectively,
$$
 t_i t_{i+2},\qquad t_{i-1}t_{i+1},\qquad
 t_{i-1}t_{i+2},\qquad t_{i-1}t_{i+2}.
$$
For $-+$ project the two $e$ vectors onto $A_{i+1}$; for $+-$ use the other-side estimates above. In detail, the right factor in $+-$ is $A_{i+3}x_{i+2}^-=[A_{i+3},A_{i+2}]A_{i+1}\psi$, so its edge index is $i+2$. Each product is at most $M$. For each choice of signs, $\sum_i a_{i+s}a_{i+2+u}\le\lambda$ by Cauchy–Schwarz. Including the factor two, these terms cost at most $8M\lambda$.

## The residual cycle

The same-site terms and the set-aside terms together equal
$$
 R=-\sum_{j=0}^9\|r_j\|^2-2\operatorname{Re}\sum_{j=0}^9\langle r_j,r_{j+1}\rangle ,
 \qquad
 r_j=\begin{cases}
 d_j^+ & j\text{ even},\\
 d_{j+1}^- & j\text{ odd}.
 \end{cases}
$$
Here $j$ cycles modulo ten and the $d$ subscripts modulo five. Even-to-odd links give $(d_i^+,d_{i+2}^-)$; odd-to-even links give $(d_i^-,d_i^+)$. Each type visits every site once. The important index is the edge of the score: $\|r_j\|\le t_j a_{j+1}$ for even $j$ and $\|r_j\|\le t_j a_j$ for odd $j$.

For nonnegative numbers $b_j$ on this cycle,
$$
 F(b)=\sum_j(b_j^2-2b_j b_{j+1}+2b_j b_{j+2})\ge0.
$$
To see this, pick two neighboring positive entries and subtract their minimum $m$ from both. If $b'$ is the result, expansion gives
$$
 F(b)-F(b')=2m(b_{j-2}+b_{j+3})\ge0
$$
for the chosen pair $j,j+1$. The two square terms and their mutual product combine into a difference squared, unchanged by the move. Repeating reduces the support until no adjacent pair is positive. All surviving terms are then nonnegative.

Taking $b_j=\|r_j\|$ thus gives
$$
 R\le-\sum b_j^2+2\sum b_j b_{j+1}
 \le 2\sum b_j b_{j+2}\le 4M\lambda .
$$
For the last step the even products are bounded by $M a_{j+1}a_{j+3}$ and the odd ones by $M a_j a_{j+2}$. In each parity the five indices traverse all residues modulo five and Cauchy–Schwarz gives $M\lambda$ before doubling.

Finally $(\lambda-2)\lambda^2(\lambda-1)^2=\langle z,Dz\rangle\le12M\lambda$. For $\lambda>2$ divide by $\lambda$ and use $\lambda(\lambda-1)^2>2$; for $\lambda\le2$ the desired comparison with $6M$ is immediate. This proves finiteness but does not identify the sharp coefficient.
