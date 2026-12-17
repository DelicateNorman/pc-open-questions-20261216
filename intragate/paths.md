# A path bound at D = 2

Use [the Haar model](haar.md). For $D=2$ we claim $Q_2(L)\ge 2^{-73}$. The constants here are intentionally loose.

First remove the last $\min(72,L/2)$ left pins and their incident edges, in both partition functions. This means deleting fields, not setting their pinned signs to plus. If $Q'$ denotes the resulting ratio, then $Q_2\ge e^{-2\cdot72J_{\rm wire}}Q'=2^{-72}Q'$ by termwise bounds. If no negative pin remains, $Q'=1$.

Expand every remaining edge factor as $\cosh J(1+\sigma_i\sigma_j\tanh J)$ and sum all unpinned spins. With plus pins the result after a common scalar is the positive sum over all edge sets **even at every unpinned vertex**, with product weights $x$ per wire (including output edges) and $y$ per bridge. The numerator simply inserts $(-1)^b$ where $b$ counts the incident selected edges at negative pins. Under the probability distribution proportional to those positive weights,
$$
Q'=1-2\Pr(b\text{ odd}).
$$
Odd $b$ requires a selected simple path from a negative pin to a positive pin: each connected component has an even number of selected pin endpoints. For each fixed simple path, deleting its edges from any set containing it preserves evenness off the pins and is injective. The probability of containing that path is at most its product weight.

Starting at a pin costs $x$. On entering a gate along a wire, the path can leave on at most one other wire at that vertex, or cross the internal bridge and leave on one of at most two wires. The sum of continuation weights through one gate is bounded by
$$
a=x(1+2y)=77/81<1 .
$$
This is a local bound even if the path later visits the other vertex of a previously visited gate. Dead ends have no continuation. Each passage between wires changes the **site** label by at most one, including at the sides where a wire may skip an idle layer.

The sum of weights of all terminal simple paths from one pin with at least $h$ gate passages is at most $x a^h$. Indeed after exactly $h$ continuations the total prefix weight is at most that amount. Extending nonterminal prefixes cannot increase it because the sum of the outgoing factors is at most one, and terminal paths stop at their first pin. The graph and all simple paths are finite.

For a remaining negative pin at site $j$ the distance to the first positive pin is $L/2+1-j\ge73$. The union bound therefore yields
$$
\Pr(b\text{ odd})\le\sum_{h\ge73}x a^h=\frac{x a^{73}}{1-a}<\frac14 .
$$
Consequently $Q'>1/2$, proving the claim for all even sizes. The proof does not apply at $D=3$, where $x(1+2y)=41/32>1$. The latter inequality is not a proof of the opposite phase.
