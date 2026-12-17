# Finite classification for all nonzero complex activities through range eight

**Claim for review.** Modulo scalars, at ranges 1 through 4 the space of charges is zero. At each of ranges 5 through 8 it has dimension two at $z=-1$ and zero at all other $z\ne0$. The two representatives at $-1$ work at every circumference $N\ge5$. Here a range bound means *at most*, on the uncompressed density as in [the question](statement.md). Only eventual commutation is used for the upper bounds.

**Lower bound.** Take the [integer coefficients](minus.json) as written in the [word basis](reduction.md), padding each word to five letters with identities on the right. A second formula reverses every word. The first contains UDIUD but not DUIDU, and conversely for the second. They are independent modulo scalars on the large rings. The final checks in [rank.py](rank.py) use [verify.py](verify.py) to sum the full transformed columns for each, at $z=-1$, with no rescaling. All coefficients are zero. This finite integer identity suffices by the reduction. For $5\le N\le14$ [direct.py](direct.py) tests the original commutators instead. The lower bound on eventual dimension does not require independence on small rings.

**Upper bound.** In the system of the reduction clear negative exponents by multiplying each column $w$ by $z^{\max(0,-d(w))}$. This is an invertible change of variables at every allowed activity, including $-1$. The kernel coordinates of the rescaled matrix must be multiplied by these factors to recover coefficients in the original basis.

[rank.py](rank.py) reads [piv4.json](piv4.json) and [piv8.json](piv8.json), lists of output words to select and input words to pivot on, plus extra output words. The empty string denotes the identity output. No numerical matrix entries are supplied. Restricting to selected equations can only increase nullity.

Construct these rows by the replacement rule. After eliminating earlier pivots, require each prescribed pivot to be a nonzero rational multiple of a power of $z$. Divide out rational constants and cancel common powers of $z$ as convenient. To remove coefficient $a$ using pivot $z^e$, multiply the row by $z^e$ and subtract $a$ times the pivot row; common powers in the two multipliers can be cancelled first. These operations preserve ranks at every $z\ne0$.

* Range 4: 39 columns, 39 such pivots.
* Range 8: 1,869 columns, 1,860 such pivots. For the remaining nine variables reduce the 16 extra rows. At $-1$ the resulting $16\times9$ matrix has rational rank seven. This gives nullity at most two.
* The first 43 maximal minors of that small matrix (nine-row subsets in lexicographic order of their indices in the extra list) have monic gcd
$$
 z^{45}(z+1)^6.
$$
Thus at every other nonzero activity some minor is nonzero and the rank is full. The exponents here refer to these particular minors with the specified elimination conventions, not the invariant factors of the original system.

One evaluation uses fraction-free elimination with checked exact divisions, where determinant signs do not matter. A second, [interpolate.py](interpolate.py), shares the reduced matrix but computes each determinant from scratch at integers $0,\ldots,b$, where $b$ is the sum over columns of the largest entry degree in the column (using zero for a zero column). The determinant expansion proves this degree bound, so exact Newton interpolation is sufficient. Evaluating the residual polynomials at zero for this purpose makes no assertion about the original commutator there.

The nested spaces of densities give all intermediate ranges. No growth pattern in this table is used to infer a result at range nine or beyond.
