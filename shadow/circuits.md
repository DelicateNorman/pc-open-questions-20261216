# Some global classes of non-Clifford middle unitaries

We use the [score of the question](statement.md), the [Pauli conventions and single-axis loss](local.md), and the all-Clifford result of Nie et al. [Theorem 2](https://arxiv.org/pdf/2610.04621v2). These results are for review. They cover restricted classes for every number of qubits, without requiring small angles.

## 1. A sufficient test for replacing rotations by classical choices

Allow any Clifford gates interleaved with Pauli rotations. Move the Cliffords to the input end by conjugating the axes, absorbing any sign into the angle. Write $a_i$ for the resulting labels in **time order** and $\theta_i$ for the angles: gate $i$ is $\exp(i\theta_i P_{a_i}/2)$. Ignore identity axes.

A label $p$ just after the Clifford part branches at step $i$ according to its current commutation bit. A commuting label stays put, with amplitude one. An anticommuting label either stays (amplitude $\cos\theta_i$) or adds $a_i$ (amplitude $\pm\sin\theta_i$). A history is the binary vector $b$ recording additions. Define the strictly lower triangular binary matrix $L$ by $L_{ij}=[a_i,a_j]$ for $j<i$, zero elsewhere. The commutation bit just before step $i$ is $[a_i,p]+(Lb)_i$.

**Test.** For every nonzero binary relation $r$ with $\sum_i r_i a_i=0$, set $d=Lr$. Check the following linear system over $\mathbb F_2$ in $p,b$:
$$
\begin{aligned}
 [a_i,p]+(Lb)_i+d_i b_i&=1+d_i &&(r_i=1),\\
 b_i&=0 &&(r_i=0,\ d_i=1).
\end{aligned}
$$
If **each** such system is inconsistent, the entrywise squares of the entire Pauli transfer matrix are a convex combination of those for Clifford gates. Hence $S_k\le s_k$. This includes all independent axis lists.

**Proof.** Two histories $b$ and $b+r$ with the same endpoint must give a relation. If $r_i=1$, only the history that adds $a_i$ must have commutation bit one. For $b_i=1$ this is the first history; for $b_i=0$ it is the second, whose bit differs by $d_i$. This gives the first equation. If $r_i=0$ and $d_i=1$, at most one can add, so neither can, giving the second equation. We omit other constraints; consistency by itself is not a certificate of interference.

With no collisions, every squared amplitude is a single path probability. Independently use the identity or the Clifford quarter turn about $a_i$ with probabilities $\cos^2\theta_i,\sin^2\theta_i$. On commuting labels these options agree. On anticommuting labels they give precisely the two transitions. The distribution on Clifford circuits is common to every input column, proving the assertion.

**Examples and limits.** Among commuting axes, if no nonempty even-size subset sums to zero, the test passes by summing the first equations over a relation. The test can also certify several dependencies: take disjoint pairs of sites and within each pair use the two $Z$ axes and their product. Summing equations just on one complete triple of a nonzero relation gives $0=1$. For a noncommuting example, $XI,ZI,IX,YX$ passes. Just checking for odd relation length would not suffice: for $X,Z,Y$ with input $Z$, both the history with no additions and the history with all three additions can return to $Z$.

## 2. Arbitrarily many rotations in a two-dimensional binary span

If the effective axes span at most two binary dimensions then $S_k\le s_k$.

For commuting axes combine all rotations about each repeated axis. At most three distinct nonzero axes remain, and the only possible relation is a triple. Section 1 applies.

Otherwise take anticommuting generators $A,B$ in the span. Their logical Pauli basis is $I,A,B,iAB$ up to signs. The binary span is symplectically nondegenerate, so every label is uniquely the sum of a label commuting with this span and a logical label. Every rotation in question commutes with the former Pauli and acts on the latter by an orthogonal transformation of the three traceless Hermitian logical Paulis. This same three-by-three rotation acts on every coset, up to basis signs that disappear on squaring. It fixes the identity member of the logical basis.

The entrywise squares of the three-by-three rotation form a doubly stochastic matrix and hence a mixture of permutations. For example, a positive-entry perfect matching exists by the row and column sums and Hall's theorem; subtract its minimum weight and repeat with the residual common row and column sum. Each permutation is realized on labels by Clifford quarter turns about $A$ and $B$, which supply two generating transpositions, leaving the commuting factor fixed. Thus the whole squared transfer is again a Clifford mixture, though not necessarily the independent choices of §1.

It follows in particular that arbitrary Clifford circuits with at most **three** additional Pauli rotations of arbitrary angle cannot beat the score: three independent labels fall under §1, and all other lists this short under §2.

## 3. Pauli expansions with unique differences

Let $C$ be any Clifford of optimal score $s_k$, with label permutation $M$. Consider $U=VC$ where $V=\sum_{a\in A}v_aP_a$ is unitary. Assume that distinct unordered pairs of different elements of $A$ have different sums in binary label space. This is the Sidon condition with diagonal pairs omitted. It is not an independence assumption on the angles used to synthesize $V$.

Then with $D_C$ defined as in [§1 of the local note](local.md), using this $C$, one has exactly
$$
 s_k-S_k(VC)=4\sum_{\{a,b\}\subset A,\ a\ne b}|v_a|^2 |v_b|^2 D_C(a+b)\ge0 .
$$
To prove it, fix a pair and put $W=v_a\overline{v_b}P_aP_b$. At label $a+b$ the identity $VV^\dagger=I$ gives $W+W^\dagger=0$, by uniqueness. In $VP_qV^\dagger$ the same two ordered products contribute
$$
 \left(\chi_b(q)W+\chi_a(q)W^\dagger\right)P_q
 =\left(\chi_b(q)-\chi_a(q)\right)WP_q .
$$
The squared magnitude is $4|v_a|^2|v_b|^2$ if $[a+b,q]=1$, and zero otherwise. Each nonzero shift has been accounted for separately. Column normalization assigns all other probability to $q$ itself. The loss formula follows. Each $D_C$ is nonnegative because a Clifford quarter turn cannot improve an optimal Clifford.

For example, take $V$ proportional to $I+i\sum_j t_j A_j$ for distinct pairwise anticommuting nonidentity Hermitian Paulis and real coefficients. It normalizes by $\sqrt{1+\sum_j t_j^2}$. The unique-difference hypothesis holds provided there are no three distinct generators summing to zero in label space: four distinct generators cannot sum to zero since one of them anticommutes with the other three. At $k=8$, with identities on the last six sites, [paths.py](paths.py) uses
$$
 V=(I+i(2XI-ZI+3YX+2YZ))/\sqrt{19}
$$
and the dual-axis $C$. Its direct score is $99440297/361$.

Omitting uniqueness can invalidate the formula. The two commuting local quarter turns on $XI$ and $IX$ have a four-term expansion with equal coefficient magnitudes, with repeated sums. They cost zero on the output side. The invalid sum of separate losses would charge $D(XX)/2=13440$ at eight qubits (implicit identity padding). This is a counterexample to that shortcut, not to the conjecture.
