# Kinetic versus uniform jamming in two dimensions

Take even L, N=L², and the nearest-neighbor square torus. X counts sites accepted in one pass through a uniform permutation, accepting iff no neighbor was accepted earlier. Y counts occupied sites in a uniformly sampled maximal independent set. Neither law conditions on a fixed density. We ask for an exponential advantage in the **lower** tail for the uniform ensemble up to N/3 and in the **upper** tail for sequential adsorption from N/3 onward.

The following partial arguments are for review. They leave two open bands, not just finitely many thresholds.

* [Two strip counts](strips.md) for the exponential growth of the number of maximal independent sets. Includes a counterexample to an earlier attempted strip constraint, which is **not used**.
* [Pointwise probabilities](tails.md) give the ratios on the sparse (≤0.282) and dense (≥0.432) ends.
* [Middle interval](middle.md) covers [0.3311, 0.34779] by concentration, using a [previous certificate](../jammed/density.md). Take the minimum of the positive exponents and the maximum of the starting sizes.

Run from here under Python 3.12 with assertions enabled; standard library only. The auxiliary static calculation uses C++17.

```
python3 verify.py
python3 controls.py
python3 independent.py
python3 seams.py
python3 small.py
g++ -O2 -Wall -Wextra -std=c++17 ../jammed/verify.cpp -o check-window
./check-window ../jammed/cuts.txt
```

* [Verifier](verify.py) recomputes the exact [fixed certificate](certificate.json); pass another path to check a copy. This checks just the finite inputs, not a proof of the conjecture. [Controls](controls.py) alter the fractions, dimensions and other fields. For the central static bound also run the last two commands above against the sibling directory **at this same commit** (4,208,078 states, 373,204 oriented classes, minimum strict slacks 1,928 and 1,562, largest group 144).
* [Independent calculation](independent.py) counts the 161 terminal sets containing the center, reverses the direction of the diamond recursion, builds each strip graph from occupied-row pairs with a different labeling of the seam, and uses a different positive starting vector and power. Exact comparisons precede decimal display.
* [Seams](seams.py) checks the Frobenius identity at nine small sizes, the missing-edge example, and the sign of the local truncation on periodic samples. The random tests are diagnostic only.
* [Tiny tori](small.py) counts priority permutations by first accepted site (fix the first site by translation, multiply by N) and counts uniform terminal sets by one color. After an acceptance, the remaining available sites keep their relative order; the factorial quotient inserts all discarded labels. For L=4,6 there are 42 and 3,644 terminal sets. Sequential lower tails are strictly smaller for each nontrivial cutoff at these sizes. The L=4 case also checks every configuration probability independently against both single-set inequalities before relaxation. These finite checks cannot settle a uniform exponential rate.
* [Selected tool records](trace.jsonl).
