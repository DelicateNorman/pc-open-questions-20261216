# Separation in finite three-dimensional Lennard–Jones clusters

[Problem and references](statement.md) · [Selected UTC tool records](trace.jsonl)

The conjecture is due to Kiessling and Wales [1]. We address the strict
wording in the abstract and conclusion. The two-endpoint idea and insertion
with two contacts were suggested by the abstract of Lee and Lim [3].
The notes and weights here are our own proposed partial result, submitted
for review. We did not use the proof or verification files of [3].

1. [Removal and force balance](reduction.md) reduce the bound 17/20 for
   all finite sizes to one inequality for separated points.
2. [Packing and exterior integral](packing.md) reduce that inequality
   to the cost and coverage of [a finite list of rings](rings.txt).
3. [Arithmetic and subdivision](arithmetic.md) explain the two executable
   checks. The proof needs both checks and the analytic steps.

From this directory, on Linux with Python 3.12 and g++ (tested with
Python 3.12.3 and GCC 13.3.0, using signed 128-bit intermediates):

```
python -m pip install python-flint==0.9.0
python verify.py rings.txt
python controls.py
```

[verify.py](verify.py) reads the certificate, checks the parameters and
strict cost, encloses auxiliary tables and builds [cover.cpp](cover.cpp)
in a temporary directory. Success requires the final message that both
checks passed. The submitted file gives a slack over 0.01655 per endpoint,
329913 visited boxes, maximum depth 14 and zero unresolved boxes.
[controls.py](controls.py) exercises invalid data, excessive cost and
insufficient coverage. Failing to certify a list is not a counterexample.

Search used an LP on a meridian mesh with a positive pointwise allowance,
adding violated constraints found on a finer grid. It optimized the force
multiplier together with the weights. Search, solver feasibility tolerances
and optimality of the weights are not assumptions of the proof. A certificate
with another admissible list can be checked at the same fixed threshold.

Optional floating-point diagnostics (run without Python optimization):

```
python -m pip install numpy==2.5.5 scipy==1.18.1
python crosscheck.py
```

[crosscheck.py](crosscheck.py) uses azimuthal integrals evaluated on the
affine pieces of the packing weight, independent shell quadrature and
a complex-step derivative on a polar mesh. It is not part of the proof.
No script in this directory certifies the proposed threshold of one.
