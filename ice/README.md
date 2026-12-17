# Pauling correction versus weighted cycles

[Question and sources](statement.md) · [High-girth reduction](reduction.md) · [Doubled ring and weaker upper bound](ring.md) · [Mixed degrees](irregular.md)

The question is Conjecture C of Srimani, Verstraëte and Yang. We submit the accompanying arguments for review. A finite example supplies a necessary lower bound on any proposed constant, not a resolution of the conjecture.

From this directory, use Python 3.12 with assertions enabled. No external packages are needed.

```sh
python3 -B verify.py example.json
python3 -B controls.py
python3 -B small.py
python3 -B plug.py
python3 -B caps.py
```

[verify.py](verify.py) expects three fields as in [example.json](example.json):

* **n**: vertex count from 1 to 12;
* **edges**: at most 40 pairs of zero-based vertex labels, one per edge copy, repeated labels for loops;
* **lower**: a numerator and positive denominator for a positive rational threshold to beat strictly.

The graph must have common even degree at least four. The size caps are implementation limits. The program counts labeled orientations by keeping the remaining quotas for outgoing edges and multiplying by binomial choices for parallel copies. It counts loops and digons separately, then extends paths from their least vertex by subset dynamic programming. On closing a simple cycle it divides out reversal. For logarithms it removes powers of two and uses the positive series for twice the inverse hyperbolic tangent on [0,1/3]; after 20 terms the tail is bounded by twice the first omitted power divided by 41 and by one minus the squared argument. Displays after the decision are approximate. The comparison uses only rational arithmetic.

[controls.py](controls.py) probes invalid data, graph relabeling and log enclosures. [small.py](small.py) independently compares every choice of edge tails and enumerates directed vertex orders on small graphs. [plug.py](plug.py) uses two finite projective incidence graphs as replacement examples, checks all balanced port assignments by integral flows, and tests replacements of loops and multiple edges. [caps.py](caps.py) examines the terminal-piece argument with artificial small cutoffs. The asymptotic cutoff in the proof need not equal any of these test sizes. See [selected execution records](trace.jsonl).
