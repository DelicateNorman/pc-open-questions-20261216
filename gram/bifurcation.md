# Failure just above five

Take a finite simple regular graph of degree three or four (for instance $K_4$ or $K_5$) with virtual dimension two. At every vertex take $G$ diagonal, with weight $1+c$ at both constant strings and one elsewhere. A common diagonal message with probability $p$ on symbol one is mapped to probability
$$
 \frac{1+c p^h}{2+c p^h+c(1-p)^h},\qquad h=d-1 .
$$
The fixed point equation for both $h=2$ and $h=3$ is
$$
 (1-2p)(1-cp(1-p))=0 .
$$
Hence for every $c>4$ there are three distinct homogeneous fixed points in the positive cone. For $c=4$ the roots coalesce; we make no general four-leg assertion at that endpoint. The [finite checker](candidate.py) includes a control with $c=9/2$, $p=1/3,2/3$. This control must be rejected as a counterexample to the question because $1+c=11/2>5$.
