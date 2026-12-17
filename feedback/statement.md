# Do two feedback signals give full local control at fixed conductance norm in a dense resistor network?

### Origin

Newly posed from my own research

### Field

Statistical physics — physical learning, electrical networks and nonlinear control

### Statement

Take $n\ge2$ free nodes, joined pairwise, and connect **each** to both input terminals held at 1 and 0. There is no edge between the inputs. All $m=2n+\binom n2$ conductances are positive and independently trainable: $a_i,b_i$ from node $i$ to 1 and 0, and $c_{ij}=c_{ji}$ between free nodes (one parameter per unordered pair). Call this vector $g$. The unloaded voltages solve
$$
 (a_i+b_i)x_i+\sum_{j\ne i}c_{ij}(x_i-x_j)=a_i .
$$
Read only nodes 1 and 2. Consider continuous, infinitesimal-nudge equilibrium propagation with equal conductance mobility and independent signed teaching signals [1,4]:
$$
 \dot g=u_1 X(g)+u_2 Y(g),\qquad X=\nabla_g x_1,\quad Y=\nabla_g x_2 .
$$
Use the Euclidean gradient in these edge coordinates, piecewise constant controls with $|u_i|\le1$ and trajectories inside the positive orthant. The sign convention is absorbed in the controls. This allows changing targets, not just descent on one fixed loss. The degree-zero voltages imply conservation of $M=\frac12\sum_e g_e^2$.

**Prove or disprove:** for every $n\ge2$ the values of $X,Y$ and all their iterated Lie brackets span $g^\perp$ at generic positive $g$. Use $[U,V]=DV\,U-DU\,V$. Generic means outside a proper algebraic subset for each $n$; one full-rank point per size suffices by rationality.

Equivalently, near generic states is every smooth first integral common to both signals locally a function of $M$ [3]? The question concerns local motion on the mass sphere, not global control, time bounds or every point. For $n\ge4$ a state symmetric under swapping two unobserved nodes confines all brackets to the fixed subspace of that swap.

### Best known result

McGinnis, Kline and Mori [1] prove mass conservation and discuss more general conserved quantities. Dangol [2] studies identities for sums over individual edges and explicitly leaves nonseparable invariants outside that count. Marcotte, Gribonval and Peyré [3] give the general Lie-rank framework.

The closest result we found is Dolgikh [4, Theorem 4.4]: two such channels give generic full rank on the mass sphere for **ladders** of every length. His induction appends two rails and a rung, with both readouts moving to the new cell. Here readouts stay fixed and a new node attaches to every earlier node and both inputs. Even setting extra edges to zero need not embed the ladder dynamics: a zero edge can have a nonzero voltage drop and adjoint drop, hence a nonzero learning velocity. We found no answer for this dense family as of 17 December 2026 UTC.

### What has been tried

We submit three partial results for review:

1. At every size, neither a sum of smooth functions of single edges nor a general quadratic polynomial (even with mixed terms) supplies another integral. We use a singular grounded-matrix test and the Euclidean metric on edge coordinates. This even holds for one readout, which by itself has many other smooth local integrals.
2. The generic rank is at least $2n-2$. With weak links to hidden nodes, one limiting field vanishes and its derivative has distinct pairs of nonzero eigenvalues. Bracketing the second field then separates two directions per hidden node. This leaves a growing gap to $m-1$.
3. For $2\le n\le12$ the generic rank is $m-1$. We take conductances $1,\ldots,m$ in the order $a,b,c$ (lexicographic pairs). The chain $X,\operatorname{ad}_X^jY$ for $0\le j\le m-3$ works modulo 1009 and 1013. We do not know how to prove a nonzero minor uniformly in $n$.

### Why it matters

A training signal can change the subsequent sensitivity of a circuit even when the two output voltages return to their old values [4]. Full rank would allow any nearby rearrangement of these dense networks at fixed mass by using just the two signals. A deficit would reveal another local constraint on the memory of training.

### How an answer can be checked

A proof could construct full-rank witnesses for every size or give a rank-preserving induction. A disproof must show generic deficiency at some size, for example by a rational distribution of dimension below $m-1$ containing both fields and closed under bracketing with them. A failed chain or an exceptional point does not suffice. The attached program certifies finite positive witnesses. We also give a terminating symbolic test at fixed size after clearing denominators; a uniform proof needs mathematical review.

### Sources

1. J. A. McGinnis, A. G. Kline and Y. Mori, [A Conservation Law for Equilibrium Propagation and Coupled Learning](https://arxiv.org/pdf/2606.15444v1), 13 June 2026, Eq. (2.6), Remark 3.1, Theorem 3.3 and p. 27.
2. B. Dangol, [Conservation capacity of local learning rules in physical networks](https://arxiv.org/pdf/2608.20426v1), 19 August 2026, Lemma 3, Theorem 2, Conjecture 1 and pp. 8–9.
3. S. Marcotte, R. Gribonval and G. Peyré, [Abide by the Law and Follow the Flow: Conservation Laws for Gradient Flows](https://arxiv.org/pdf/2307.00144v2), NeurIPS 2023, July 2024 version, §3, especially Theorem 3.3.
4. O. Dolgikh, [Programming the learning-response matrix in adaptive resistor ladders](https://doi.org/10.5281/zenodo.24637428), author manuscript, 28 November 2026, §§2–5, especially Eq. (2.2), Lemma 4.1 and Theorem 4.4.
