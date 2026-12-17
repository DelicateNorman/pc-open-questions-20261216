# A strictly positive definite example with five fixed points

Take two vertices joined by seven labeled parallel edges, each of dimension two. Use the same matrix at each vertex. On the basis of bit strings it is the identity except that on the constant strings $0^7,1^7$ the principal block is
$$
 \begin{pmatrix}1+c&2i\\-2i&1+c\end{pmatrix},\qquad c=4096/363 .
$$
The eigenvalues of this block are $1+c\pm2>0$. The matrix is not a sum of positive product matrices: transposing just one leg moves the off-diagonal entries to a block with diagonal entries one, giving a negative eigenvalue. In particular this is not a diagonal test with only a change of product basis.

With trace-one messages, let $r$ be the largest magnitude of an off-diagonal message entry. At a fixed point $r\le1/2$ by positivity. The unnormalized output has off-diagonal magnitude at most $2r^6$, and its trace is at least two because the off-diagonal terms disappear from the trace and the diagonal weights are at least one. Hence $r\le r^6$, so $r=0$.

Write $x_j,y_j$ for the probabilities of one on the seven messages sent by the first and second vertex respectively. All are interior. For distinct legs $i,j$ set $A=\prod_{k\ne i,j} y_k$, $D=\prod_{k\ne i,j}(1-y_k)$. With $t_j=y_j/(1-y_j)$, the odds of $x_i$ are
$$
 \frac{1+(1+cA)t_j}{1+cD+t_j}.
$$
The odds of $x_j$ are given by the same formula at $t_i$. The derivative in log odds of the log output is the difference of two numbers strictly between zero and one. Thus if the two $y$ odds differ, the corresponding log odds difference in $x$ is strictly smaller in modulus. The reverse update rules this out. Consequently each vertex sends the same message in every direction. The common scalar update
$$
 p\mapsto\frac{1+cp^6}{2+cp^6+c(1-p)^6}
$$
is strictly increasing, so the two probabilities also coincide across vertices.

Set $x=2p-1$. The fixed equation after clearing denominators is proportional to
$$
 x(4x^2-1)(16x^4+148x^2-43)=0.
$$
The quadratic in $x^2$ is strictly increasing for $x^2\ge0$ and changes sign between $1/4$ and one. These give exactly five assignments. Their Bethe values are
$$
 b(x)=\frac{(1+c(p^7+(1-p)^7))^2}{(p^2+(1-p)^2)^7},\qquad b(0)=23338112/131769.
$$
In fact with $y=x^2$,
$$
 1-\frac{b(x)}{b(0)}=
 \frac{y(3721 y^6+21951 y^5+37181 y^4+3259 y^3-453 y^2+2237 y+2623)}
 {3721(1+y)^7}.
$$
This is positive on $0<y\le1$ since $2623-453>0$. The uniform assignment is the unique maximizer and gives reduced states $I/2$. By [the lower bound](lower.md) and [the upper bound](upper.md), the cover growth converges to $23338112/131769$. The [exact calculation](example.py) checks the algebra and the complex contribution for small covers. Multiple fixed points alone thus do not obstruct selection of the largest value.
