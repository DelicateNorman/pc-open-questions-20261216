# How much do backward steps help?

[Problem and sources](statement.md) · [Lower bound in the volume limit](lower.md) · [Finite expansion and list reduction](lists.md)

The proposed problem is the upper-bound question of Zhang [1]. The two arguments here are submitted for review, not claims of acceptance. The lower bound has a very small constant and a restricted range. It does not imply the proposed upper bound.

## Coordinates and normalization

In [1, Proposition 2.3] the dual runs from the top left to the bottom right in an $n$ by $n$ array of vertices. The only initial edge goes right and the only final one goes down. After removing the two pendant edges the traversable square has $1\le i,j\le n-1$. This follows by checking the four crossings in [1, §2.3]: at $i=0$ or $j=0$ the other prospective links cross deleted boundary edges or lie outside the primal lattice. A loop can be removed without lowering score. Thus both optima add the same two endpoint scores to those on the square, and we take
$$
 (x,y)=(i-1,n-1-j),\qquad m=n-2 .
$$
Every remaining nearest-neighbor edge crosses one different primal bond, so the indicators are still independent. The excess is unchanged, and $m/n$ tends to one. Equivalently, in the primal network the unrestricted score including the endpoint terms is $2n-2$ minus the maximum open flow. Primal paths may share vertices but not edges.

## Replay

Run from this directory using Python 3.12 with assertions enabled. All programs use the standard library.

```sh
python3 -B verify.py sample.json
python3 -B controls.py
python3 -B primal.py
python3 -B switch.py
python3 -B quad.py
python3 -B constants.py
```

- [verify.py](verify.py) takes a JSON object with integer **side** from 1 to 512, **marked** as distinct triples of tail coordinates and direction E or N, and the two claimed integer scores **U**, **M**. It checks both by recomputation. For any walk the number of forward steps minus backward steps is $2m$. Its score is therefore $2m$ minus the number of unmarked forward steps. Minimize this count by shortest paths with zero cost on every reverse arc. For the monotone score optimize over the last step. The [sample](sample.json) gives 6 versus 4.
- [controls.py](controls.py) tests wrong claims, malformed data, reflections and extreme configurations.
- [primal.py](primal.py) enumerates all primal cuts, restricting to those with no incoming arcs for the monotone comparison. At $n=4$ the gap is positive in 480 of 16,384 colorings as in [1, Remark 2.1]. It also checks unrestricted scores via integral augmenting paths.
- [switch.py](switch.py) tests local placements, outside configurations and simultaneous shortcuts. [quad.py](quad.py) checks the four-mark count by listing subsets and comparing the strict cases with the optimization over lists.
- [constants.py](constants.py) checks the arithmetic estimates in the lower proof. None of the finite tests substitute for its probabilistic argument.

See [selected dated check outputs](trace.jsonl). Bracketed references are in the [statement](statement.md).
