# Finite criteria for the full uniqueness question

These reductions concern **all** Gibbs measures, not only stationary ones. They are distinct from the density checks. The criteria below have not been proved to select either answer in this model.

## An equivalent limit

Use centered boxes $B_n=[-n,n]^2\cap\mathbb Z^2$. Fix bits in the outer two layers $B_{n+2}\setminus B_n$. List all fillings of $B_n$ satisfying every local star rule centered in $B_{n+1}$; discard a boundary if the list is empty. Use uniform weights on each list. For $n>k$ define $d_{n,k}$ to be the maximum total variation distance between projections of any two such lists to $B_k$.

There is a unique Gibbs measure if and only if $d_{n,k}\to0$ for every fixed $k$. Indeed each actual Gibbs marginal on $B_k$ is a mixture of these projections. Their diameter bounds the diameter of their convex hull. Conversely, a sequence of separated pairs admits subsequential limits of both measures, extending the samples arbitrarily outside $B_{n+2}$. All star constraints hold in the limits because each eventually lies in the tested interior. Every fixed finite resampling identity against any exterior cylinder function holds eventually, since all rules involving the resampled sites are included and the law is conditionally uniform. These identities are local: the conditional probabilities use only the two-layer collar, and one can define them arbitrarily for empty lists. They pass to the limit and give the Gibbs specification by the cylinder monotone class argument. Separation on a fixed box persists. The same compactness argument with just one sequence gives existence; checkerboards make the lists nonempty.

The use of locally admitted boundaries, even without an extension test, therefore costs nothing in this limit. No single positive finite diameter disproves uniqueness.

## A finite sufficient condition

Take any fixed finite nonempty block $B$ and let $R$ consist of the sites at graph distance one or two from it, outside it. For each assignment on $R$ form the list of all fillings respecting the stars that intersect $B$; again omit empty lists. Suppose there are nonnegative numbers $c_j$, $j\in R$, satisfying
$$
 \sum_{j\in R}c_j< |B|
$$
and for each pair of retained assignments $\eta,\xi$ a coupling of the two uniform lists with
$$
 {\mathbb E}[\text{number of disagreements inside }B]
 \le\sum_{j\in R}c_j\,{\bf1}_{\eta_j\ne\xi_j}.
$$
This is a finite certificate: joint masses must be nonnegative with the two uniform marginals. One can minimize the sum of the $c_j$ by a rational linear program. No path through legal single-site changes of the exterior is assumed.

Here is a proof of sufficiency. Between two candidate Gibbs laws choose a coupling minimizing
$$
 A=\sum_{x\in\mathbb Z^2} w_x d_x,\qquad
 w_x=\exp(-\alpha\|x\|_1),\quad d_x=\Pr(\sigma_x\ne\tau_x)
$$
for small $\alpha>0$. Compactness and uniform convergence of the cost ensure a minimum. Resample the pair on $z+B$ using the proposed conditional coupling. The marginals stay unchanged by the Gibbs identities. Optimality therefore implies
$$
 \sum_{i\in B} w_{z+i} d_{z+i}
 \le \max_{i\in B} w_{z+i}\sum_{j\in R}c_j d_{z+j}.
$$
If $D$ is the graph diameter of $B\cup R$ measured in the whole lattice, the maximum is at most $e^{\alpha D}w_{z+j}$ for each $j\in R$. Sum in $z$ to get $|B|A\le e^{\alpha D}(\sum c_j)A$. Choose $\alpha$ small enough; then $A=0$ and the two laws coincide. Failure of this stronger test for any particular block does not imply nonuniqueness.
