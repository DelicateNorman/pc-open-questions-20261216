# Ring example and a size-dependent upper estimate

Notation is as in the [statement](statement.md). Put $q=d-1$, $m=dn/2$, and $F=\log(\varepsilon/S_d(n))$.

## A necessary constant in degree four

Double each edge of a cycle on $n\ge3$ sites. Balance forces the number of clockwise arrows on each double bond to be the same. With one clockwise arrow per bond there are $2^n$ choices. With zero or two there is one choice each. The simple cycles are the $n$ digons and the $2^n$ choices going all the way around. Therefore
$$
 \varepsilon=2^n+2,\qquad L=n/9+(2/3)^n,\qquad
 \lim_{n\to\infty}F/L=9\log(4/3)>2.58.
$$
For the last inequality use $\log(4/3)>2(1/7+(1/7)^3/3)$. Thus any universal $c_4$ must be at least this limit. In comparison the two-vertex example [1, §7] gives $(3/2)\log(8/3)$. The [finite certificate](example.json) tests the claim that $F/L>2.57$ at length 12. This family gives no divergence.

## A weaker bound valid on all networks

Independently at each vertex pair the incidences uniformly. Following these pairings partitions the edges into closed trails. Let $X$ be their number. The circuit identity [1, (2.2)] is $\varepsilon/S_d(n)=\mathbb E 2^X$: orienting each trail gives two choices and each orientation is compatible with $((d/2)!)^n$ pairings, including the loop convention.

For any positive integer $h$, at most $m/(h+1)$ trails have length exceeding $h$. Each remaining trail contains at least one simple cycle of length at most $h$ (cut at a first repeat), and different trails give distinct cycles by edge disjointness. Their total number is at most $q^h L$. Hence
$$
 F\le(\log 2)\left(q^h L +\frac{m}{h+1}\right).
$$
This gives $F=o(n)$ if $L=o(n)$ for fixed $d$, by taking $h$ near $\tfrac12\log_q(n/L)$. It does not bound $F/L$ uniformly. Conversely [1, Theorem 1.1] implies that $F=o(n)$ requires $L=o(n)$.
