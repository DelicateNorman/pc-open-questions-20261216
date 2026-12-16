# Periodic words of three rotors

[Open problem and references](statement.md) · [Geometry, entropy and examples](grammar.md) · [Exit lemma](exit.md) · [Selected research excerpts](trace.jsonl)

At zero center-of-mass momentum and energy $11/2$, we obtain a computer-assisted exclusion of $1231231$ and its five other relabelings. Together with the analytical no-repeat rule and positive witnesses, this explains the length-seven count of 186 in Fig. 7 of Krishnaswami and Rameshan [1]. It implies that the proposed entropy $\log 2$ per event is too high here. These are accompanying results for review. They **do not** give a necessary and sufficient periodic-word criterion, prove ergodicity, or settle the exact length-eight count.

## Reproduction

Tested with GCC 13.3 on x86-64 Linux (signed arithmetic right shift, 128-bit integer extension), Python 3.12.3, python-flint 0.9.0, NumPy 2.5.5 and SciPy 1.18.1. Run in this directory, using an interpreter with those dependencies.

~~~sh
python -B verify.py
g++ -std=c++17 -O3 -Wall -Wextra -fsanitize=undefined -fno-sanitize-recover arc.cpp -o arc
./arc --boxes > boxes.txt
python -B check_boxes.py boxes.txt
python -B witness.py
python -B controls.py
~~~

Require success of each step.

* [verify.py](verify.py) uses exact fractions to check the constants of the [interval proof](exit.md). [arc.cpp](arc.cpp) works on a fixed-point grid with a ball estimate for trajectories starting anywhere in a parameter rectangle. It tests an entire half-turn alternative, not a selection of initial conditions. Running without the optional flag just prints counts.
* The expected counts at depths 0 through 9 after the initial tiling are 31, 84, 207, 729, 6214, 21368, 15911, 30203, 45731 and 27652. There are no unresolved boxes. The latest exit test is at step 35, time $35/8$.
* [check_boxes.py](check_boxes.py) verifies the grid partition by exact areas and ancestor checks. Its separate floating-point replay of all 148,130 centers uses $(x,y)$ and fourth-order Runge–Kutta at step $1/128$. The smallest sampled opposite-ray margin after time $14/8$ was above 2.88, the endpoint exit margin above 0.25, and the maximum measured endpoint energy error below $2.3\cdot10^{-9}$. These numerical margins are diagnostic, not the interval proof.
* [witness.py](witness.py) checks the [19 representatives](seeds.txt) with 156-bit Arb balls and a different Taylor integrator. The last line must report 186 distinct words with exactly the six permutations of 1231231 missing. [controls.py](controls.py) independently integrates the original three rotor angles with DOP853, checks the same orbits of words, and exercises seven rejection cases.

The mathematical arguments for the coding, error estimates, exclusion, recurrence and alternating orbit require review in addition to running the checks.

## Scope of the literature check

As of 16 December 2026, we found no classification answering [1, §7, question (2)] at the stated energy. Searches covered arXiv, Crossref, OpenAlex, DataCite, Hexagon, GitHub and Physics Commons. We checked the [November preprint revision](https://arxiv.org/pdf/2606.25766v2) for the statement and Fig. 7, and the journal metadata. The [right-special word project](https://github.com/the-omega-institute/trureturing/pull/20869) concerns the ultra-high-energy quasiperiodic coding in a different section, not this finite-energy classification. Searches cannot exclude unindexed work.
