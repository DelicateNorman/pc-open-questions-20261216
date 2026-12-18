# A high-temperature exclusion for Pei's imbalance problem

[Problem and sources](statement.md). The open hypothesis, percolation and imbalance implications are prior work. Our contribution for review is a sufficient condition for **absence** of imbalance for independent fair unit couplings. It does not establish a low-temperature phase.

1. [Star projection](star.md): the weighted degree-one estimate used in place of a denominator bound by one.
2. [Rational enclosure](certificate.md): a one-dimensional resolvent, degree truncation and coverage of all temperature and degree pairs in the test.
3. [Exponential row bound and balanced sectors](balance.md): recursion following Pei [1] and passage to periodic joint limits.

## Reproduce the certificate

Run from this directory with Python 3.12, standard library only. Leave assertions on in the independent checks.

```sh
python3 verify.py boxes.json
python3 determinants.py
python3 binomial.py
python3 cavity.py
python3 controls.py
python3 cover.py
```

* [Verifier](verify.py) and [input](boxes.json). The checker reads an even truncation depth between 2 and 80 and a list of at most 5,000 rectangles. Each row lists two thousandths of the scaled variable $D\beta^2$ as integer endpoints, and an inclusive interval of integer degrees. The last entry 0 means unbounded above. The cap on **encoded finite endpoints** is ten million, not a restriction on graph degree. Every cell must pass the exact contraction comparison and the rectangles must cover the required range without missing or doubling any degree on the interior of a temperature cell.
* [Generator](cover.py) outputs an admissible subdivision. [Controls](controls.py) regenerate that input and reject gaps, duplicates, insufficient truncation, overly broad bounds and malformed data.
* [Determinants](determinants.py) reverse the computation: forward determinants and principal minors instead of nested fractions, a different exponential tail and direct series for the higher odd levels, and a coverage sweep along the other axis. Depth 48 gives an additional tighter enclosure.
* [Binomial check](binomial.py) uses the exact discrete distribution rather than tridiagonal elimination, including explicit sign matrices at small degrees. [Cavity check](cavity.py) uses independent, fully locked, minimal absolute magnetization and frustrated-ring neighbor laws. With $\tanh\beta=1/b$, products of $b+\epsilon_i\sigma_i$ give the exact spin ratio by global flip symmetry. For the projection bound we use $1/b\le\beta$ in the decreasing resolvent, rounding the coefficient upwards. These are stress tests, not assumptions on cavity laws.
* [Redacted run excerpts](trace.jsonl). Scripts check the contraction and finite examples; the projection, graph recursion and infinite-volume arguments require mathematical review.
