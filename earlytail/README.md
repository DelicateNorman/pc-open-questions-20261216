# Negative passage-time skewness with a single driving affinity

[Question and sources](statement.md). Submitted for review: a lower obstruction from [the exit law](exits.md), positivity with [only one simple route](route.md), and [finite counterexamples to universal positivity](cells.md). The exact threshold is open as far as we can tell.

## Checking an upper certificate

Run in this directory with Python 3.12 (standard library only, assertions enabled):
```sh
python3 verify.py cells.json
python3 tilt.py
python3 controls.py
```

[verify.py](verify.py) reads a nonempty JSON list as in [cells.json](cells.json). For each path with a direct shortcut, specify the positive integer `delays` in phase order starting at the gate (length $2\le n\le512$ for this implementation). Give `r` in $(0,1)$, positive `shortcut`, `affinity_below` and negative `third_below` as [numerator, positive denominator] pairs of integers. The exact rate convention is in [cells.md](cells.md). The last two inputs are strict upper bounds on $A$ and on $\kappa_3(T)/(\mathbb ET)^3$ respectively. The latter has the sign of skewness but is normalized by the **mean** cubed. The checker uses a one-sided bound on the logarithm, so it can decline a tight valid upper bound. Only the certificates in this family are checked; neither the size cap nor the rate restrictions are part of the question.

The strongest supplied case has $n=100$, $r=843/1000$, $d=157/5000$. We certify $A<17.079$ and normalized third cumulant below $-5\cdot10^{-6}$. All three examples also pass [tilt.py](tilt.py), a direct first-passage calculation by a different method. [controls.py](controls.py) checks false claims and malformed inputs, common rescaling of holding times and 108 extra comparisons including absent shortcuts, nearly unbiased motion, asymmetric delay profiles and two-edge paths. Printed decimals are for inspection only.

## Supplement: comparison with the bare path

The sharp skewness and kurtosis lower envelopes in the prose of Wampler and Barato [2] concern a different topology from the shortcuts in the question. Here is our derivation for review, building on Petkov [3] and the four-state proposal [4]. It is not a premise for our threshold interval.

* [Passage normalization, two Hermitian tilts and sharpness](passage.md)
* [Critical-value variation and the two low orders](ring.md)
* [All integer orders at least three](orders.md) and the [four-factor lemma](four.md)

Using SymPy 1.14.0:
```sh
python3 benchmark.py
python3 coefficients.py
```

[benchmark.py](benchmark.py) compares characteristic-polynomial differentiation with [one-step renewal](renewal.py) for 135 finite rings through order ten. The latter multiplies single-level MGFs $M_i$ determined by conditioning on the first jump:
$$
 M_i=\frac{u_i}{u_i+w_{i-1}-z-w_{i-1}M_{i-1}}.
$$
At each positive Taylor degree the unknowns occur in a linear cyclic system with multiplier $\prod w_i/\prod u_i<1$. The script also compares against **every** candidate smaller homogeneous period in 960 finite tests using exact rational powers of the affinity ratio. [coefficients.py](coefficients.py) checks the coefficient identities through 20, and tests a counterexample to a tempting stronger estimate: for factors $1,1/3,1/3,1/3$ the ratio $C_4/C_3=125/148$ is below $7/8$, but above the required $3/4$. Finite tests do not replace the proofs.

[Redacted tool records](trace.jsonl).
