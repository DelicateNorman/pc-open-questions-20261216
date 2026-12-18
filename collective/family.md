# Exact activation on a flat anticommuting family

For each $i=1,\ldots,n$ take both $\Gamma=Z_1\cdots Z_{i-1} X_i$ and $\Gamma=Z_1\cdots Z_{i-1}Y_i$. These $2n$ Hermitian Paulis anticommute pairwise. Their binary commutation matrix is the all-ones matrix plus the identity; it squares to the identity over the binary field since $2n$ is even. So the labels are independent.

Set $\rho=2^{-n}(I+t\sum\Gamma)$ with $0<t\le1/\sqrt{2n}$. The sum squares to $2n I$, proving positivity. Precisely the indicated nonidentity labels have nonzero bias, all equal to $t$. In [the frame formulation](orbit.md) this gives $M=t$. We claim
$$
 M_k=kt+\lfloor k/2\rfloor\,\max(0,2n t^2-2t).
$$
Separate processing gives $kt$. On each pair of copies one can use the $2n$ diagonal words $\Gamma_i\otimes\Gamma_i$. They commute since each sign is squared, and are independent by projection. That realizes the second option including a possible leftover singleton.

Discard zero-score words from an optimal independent frame. If a singleton occurs in copy $i$, every other word touching $i$ must carry that same label by commutation. Adding the singleton to such a word preserves independence and commutation and erases the factor, **increasing** the score because $0<t<1$. So singleton copies are isolated. Let $r$ copies remain. They support at most $nr$ words, worth at most $t^2$ each, proving the claim when $nt\le1$ and the desired bound for even $r$ when $nt>1$ (extra singleton pairs cost $2t$ rather than $2nt^2$).

Suppose $r$ is odd and $nt>1$. Look just at support-two words as edges between copies. If two words share both endpoints, they must have distinct labels at **both** endpoints (distinct at just one would anticommute). These two copies then touch no other endpoint in the edge graph, since a word meeting just one would have to use both of its different labels at once. Remove these isolated multiple-edge pairs, each containing at most $2n$ words. The remaining $s$ copies, with $s$ odd and positive, carry a simple graph. All incident edges at each vertex share the same label. A cycle would sum to zero in the binary representation. Hence at most $s-1$ such edges remain.

Thus there are at most $n(r-s)+s-1\le n(r-1)$ support-two words. With the total count at most $nr$ and all other weights at most $t^3$, the score from the $r$ copies is at most
$$
 n(r-1)t^2+nt^3\le n(r-1)t^2+t .
$$
Here $nt^2\le1/2$. This gives the odd case too. At $t=1/\sqrt{2n}$ the regularized ratio is $\max(1,\sqrt{n/2})$, attained at $k=2$. The same asymptotic lower bound for the supremum is approachable with full-rank states by taking slightly smaller $t$.
