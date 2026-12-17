# Small attracting populations

[Question and references](statement.md) · [execution excerpts](trace.jsonl)

We propose the minimum-size question for the original equations of Hsiao, Lo and Wang [1]. The test is strict linear attraction modulo all continuous symmetries. Real locks, bounded-difference trajectories, and attraction only in a prescribed plane do not suffice. The following results are submitted for review:

* [Geometry and linearization](geometry.md): restrictions on noncollinear equilibria, splitting modes and the equal-spacing ansatz.
* [Three distinct states](three.md): complete parameterization of the candidates in this case by two positive tangents, and a rational stability test. There is a seven-site example.
* [Exclusion calculation](elimination.md): two exact polynomial sign computations prove that no configuration with at most three distinct states works at smaller sizes.

These claims leave four through six oscillators with at least four distinct states open. No conjecture about the exact minimum is needed.

## Exact witness

Run here with Python 3.12; the witness checker uses only the standard library.

    python3 -B verify.py witness.json

The four keys are n, groups, p and q. Groups is a list of three positive integer populations in increasing height order. The tangents p and q are pairs of positive coprime integers, numerator first. Integers are capped at $10^{30}$. The checker constructs the discriminant $G$ and strict margin $J$ of the [proof](three.md); the latter is a sign certificate, not a decay rate. The angles and heights themselves need not be rational. A rejection applies only to the given parameters.

For the shipped witness, in the proof's notation, $P=1/5,Q=8$, $e=3/5$, $U=9/26,V=9/65$ and $(u,v,z)/T=(157,103,67)/260$. An additional positive input is

    {"n":7,"groups":[1,5,1],"p":[6,1],"q":[9,8]}

## Further replays

Use Python without optimization, SymPy 1.14.0, NumPy 2.5.5 and mpmath.

    python3 -B cells.py
    python3 -B reverse.py
    python3 -B controls.py
    python3 -B physical.py
    python3 -B explore.py

The [first](cells.py) and [reverse](reverse.py) sign tests print True for exclusion and False with a witness for a nonempty open set. Both programs deliberately include positive controls at seven sites. [Controls](controls.py) test invalid inputs, reversal of populations, replication, and a polynomial identity with its discriminant factor on both sides of the feasible boundary.

[Full-flow check](physical.py) uses 88 decimal digits to solve a scalar height equation directly by bisection, choose real frequencies from the original vector field, rotate the imaginary axis, and finite-difference the 28-dimensional field. It tests four translations, two independent rotations and the remaining spectrum. This is a numerical diagnostic independent of the collective polynomial, not the existence certificate.

[Exploration](explore.py) samples a complex branch before testing transverse directions. For $t>0$ put $R^2=t-2\mathrm i$. Rescale a centered real frequency vector to $y$ such that $d_i=\sqrt{R^2-y_i^2}$ on the principal branch satisfies $\sum_i(2\Re d_i+t\Im d_i)=0$. This is a scalar bisection: as the common scale increases, each nonzero frequency makes the real part decrease and imaginary part decrease, from a positive total at zero scale to a negative one. Then $k=\sum_i d_i/R^2$ is real and positive. Taking $\exp(\mathrm i z_i)=(d_i+\mathrm i y_i)/R$ gives $\sum_i\sin z_i=0$ and $\sum_i\cos z_i=kR$. The displayed sample frequencies are $y_i$ up to the common factor $k$: the actual required frequencies are $k y_i$. The script searches only plane spectra and does not certify exclusions, transverse stability or completeness of this branch. Near two-group limits a nearly neutral mode makes floating-point sign decisions unreliable.
