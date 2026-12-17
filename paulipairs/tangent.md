# Why at most fifteen real directions remain after the short equations

Use the short rows of [the torus system](equations.md), with $p$
variables. Write $T$ for their **real** kernel. We show
$\dim T\le15$. This assertion is about the homogeneous equations;
we do not assume the original dyadic points form a manifold.

For $u\in T$ use the path $\theta^*+tu$. The short cancellation
blocks keep all signed commutations valid along it and each individual
or pair product monomial in its fixed frame with its fixed permutation.
Reversing the order of a pair merely multiplies by a fixed sign.
For a unitary path $h$ put
$$
 X_h(u)=-i\dot h(0)h(0)^\dagger .
$$
This is Hermitian. For a fixed $h$ as above all $X_h(u)$ commute,
since in the fixed frame the permutation cancels in this expression,
leaving a diagonal matrix. Write $X_i=X_{g_i}$ and evaluate all gates
below at $t=0$. Each $X_i(u)$ anticommutes with $g_i$ by differentiation
of $g_i^2=I$; in particular it is traceless.

Filter $T$ by $T_0=T$ and
$T_i=\{u\in T_{i-1}:X_i(u)=0\}$.
Set $B_i=X_i(T_{i-1})$. The derivative is injective on the coordinates
of its own generator: a transposition contributes the two opposite
diagonal velocities in its fixed frame. Thus $T_8=0$, and
$\sum_i\dim B_i=\dim T$.

For $i<j$ take $u\in T_{i-1}, v\in T_{j-1}$. Since $X_i(v)=0$,
differentiating the signed commutation in direction $v$ shows
$X_j(v)$ commutes with $g_i$. Hence $X_i(u)$ and $X_j(v)$ are orthogonal
in the trace inner product by conjugating both by $g_i$.

They also commute. The two velocities of $g_i g_j$ are
$$
 X_i(u)+g_i X_j(u)g_i^\dagger,\qquad g_i X_j(v)g_i^\dagger.
$$
They commute by the pair-product frame. The $X_j$ terms already
commute with one another, so $X_i(u)$ commutes with the second
velocity, which equals $X_j(v)$. This last step uses the pair
equations; mere signed commutation of the gates would not justify it.

The $B_i$ are therefore mutually orthogonal subspaces with all
members commuting, including within each subspace. Simultaneous
diagonalization embeds their direct sum into the space of traceless
real diagonal matrices of size sixteen, of dimension fifteen.
Thus the short rows have rank at least $p-15$.

## A control for the dimension argument

Without the failure witnesses this bound is attained. Use the usual
Pauli X and Z generators, the computational diagonal frame for all
words, and the original point with all phases zero. Vary the X
transposition phases on oriented edges of the four-dimensional cube.
Commuting two X images says precisely that the signed sum around
each square is zero modulo one. Commutation signs with Z impose no
new conditions, and every word is automatically monomial with the
right permutation. For the tangent system the 32 real edge variables
have 24 face equations of rank 17. Indeed a zero-curl assignment is
a gradient: path integrals from zero are independent of the chosen
bit flips by swapping adjacent distinct flips and cancelling repeated
ones. Vertex potentials modulo constants give dimension 15.
[rank.py](rank.py) checks the incidence ranks by rational elimination.
These directions illustrate the bound on short constraints, not the
existence of any non-GSC example.
