# Can extra interfaces improve the sixth-order coefficient?

The [question and references](statement.md) concern a binary string at fixed contrast and fourth-order dispersion. The minimum-count claim is a new proposal motivated by §6 of Lóczi and Ketcheson, not an attribution of that exact question to them.

* [Coefficient extraction](coefficients.md): transfer and periodic-corrector derivations.
* [Alternating samples](alternation.md): feasible counts, polynomial formulas and a global optimum for the first interval.
* [Arc estimates](gap.md): all equal repetitions, plus a quantitative gap at other values.
* [General strings](universal.md): auxiliary proof of the unconstrained upper bound in the cited Conjecture 11.14. This bound is **not** submitted as an open question.

These are arguments for review. None establishes minimum-count optimality on the open intervals in the statement.

## Exact check of a proposed disproof

Run from this directory with Python 3.12 (standard library):

```text
python3 -B verify.py four.json
python3 -B verify.py six.json
python3 -B verify.py eight.json
python3 -B exclude.py eight.json 600
```

Supply a JSON object with exactly four keys. All numbers are quoted rational strings. The array `widths` lists positive lengths starting with light and alternating, with sum 1/2 in each phase. Specify `delta` and the claimed `F` and `J` as in the statement. The first program compares exact layer transfers, direct piecewise integration and alternating-sample moments. It reports the coefficients and minimum pair count. The four-layer example attains the proven minimum at $F=7/16$; the six-layer example is feasible at $F=23/108$. The eight-layer one has $F=529/2401$ and requires only six layers for feasibility. Neither of the latter two is claimed optimal.

The second program accepts only a longer stack in the proposed range. The final argument is a positive box budget. Only success with a strict exclusion certifies a disproof. The eight-layer example is an **inconclusive** control (expected nonzero exit). A timeout, budget exhaustion or failure to certify yields no mathematical conclusion.

### Why the test works

Use the notation of [alternation.md](alternation.md). Work on two closed probability simplices of $N$ light and $N$ heavy conditional masses (twice their widths); adjacent phases alternate. Boundary vectors cannot realize the target $F$, even after compressing zero layers. For $i<j$ let $D$ be the sum of heavy masses following lights $i,\ldots,j-1$. In $\alpha$ and $S$ the pair of light masses contributes its product times $D(1-D)$ and $D^2(1-D)^2$ respectively. The reverse orientation gives the same term and cancels the factor $1/2$. For $T$ exchange phases and rotate the following gaps. The triple sum for $\beta$ is given after (3).

Start at the full box. Tighten each interval by subtracting the bounds on the sum of the other coordinates from one. Reject empty simplex intersections. Bound $D$ by direct and complementary sums. The quadratic on its interval has its minimum at an endpoint and maximum at an endpoint or $1/2$. Thus positive products give enclosures for $\alpha$, upper bounds on $S,T$ (also at most $\alpha/4$), and a lower bound on $\beta$. Use both phase orders. Reject boxes where $\alpha=(1-F)/12$ is impossible or where (3), evaluated with these bounds and the exact target $\alpha$, is strictly above the candidate $J$. Otherwise bisect a widest interval, retaining both closed children. All calculations use fractions.

Any strict disproof has a rational counterpart: approximate the longer stack within its two phase simplices and approximate $\delta$, using rationals and computing the resulting $F$ anew. The strict open interval keeps $N$ fixed eventually. If no strict advantage persisted, take a convergent subsequence of no-worse minimum-count competitors by compactness. Its limit would still be feasible and no worse at the original data by continuity, a contradiction. If the supremum is not attained, failure of the conjecture still gives a strict witness because the minimum-count optimum exists.

For such a rational witness a finite budget suffices in principle. Otherwise the finitely branching subdivision tree would have an infinite nested path. Widths tend to zero by longest-side bisection (tightening can only decrease them). Its limiting point satisfies both simplex constraints. The moment bounds converge to the exact moments, so it also satisfies the target $\alpha$ and has $J$ no greater than the witness, impossible. A singleton that survives would give the same contradiction. This argument gives no practical uniform budget and no decision method for a positive answer.

## Reproducibility and limits

* `python3 -B controls.py`: checks all 3,432 ordered stacks where each phase is partitioned into multiples of 1/8 of its own length, with one seeded contrast per stack. Tests enclosing intervals at these points, extremes of contrast, symmetries, repetitions, corrupted certificates and strict versus non-strict thresholds. At contrast 1/2 and F = 7/16 the subdivision routine proves J > 149/100 for four layers (1,591 boxes); it must not certify J > 957/640, since this value is attained.
* `python3 -B string_checks.py`: 384 general normalized stacks with 1–12 layers and eight repeated high-contrast examples.
* `python3 -B symbolic.py` (SymPy 1.14.0): integrate arbitrary four-layer profiles and check the two parabolic comparisons independently.
* `python3 -B probe.py` (NumPy 2.5.5, SciPy 1.18.1): illustrative local searches with 12 starts per count at 15 parameter pairs, allowing vanishing widths. The printed counts of widths above a threshold are **before** merging neighbors. In our run the best reported objectives at the three counts agreed to within 1e-9 in each row. Rounding, local extrema and nearly vanishing layers all preclude inferring a proof or a strict separation.

The programs test finite calculations. The analytic arguments and open status require independent review. The accompanying [redacted research excerpts](trace.jsonl) document sources, checks and limitations.
