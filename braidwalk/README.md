# A collective size statistic for a closed locally free word

[Question and sources](statement.md). The weighted gyration question is our proposal. The sequential braid model and its locally free approximation come from the cited literature. In particular, we do not identify a segment's word length with a tagged strand's transverse span.

Arguments for review:

1. [Trace reduction and a ball estimate](traces.md).
2. [Escape at central cuts](escape.md), giving a diverging lower bound on the expected squared gyration at fixed width.
3. [A multiscale upper bound](maximum.md) on the maximum distance, with a stronger bound averaged over length bands.
4. [Exact finite checks and input format](finite.md). These do not decide the asymptotic question.

From this directory run Python 3.12 with assertions enabled. Only the standard library is used.

```sh
python3 -B verify.py claims.json
python3 -B piles.py
python3 -B diagrams.py
python3 -B controls.py
```

The [checker](verify.py) recomputes the [six sample cases](claims.json) using [lexical normal forms](walk.py). The [second program](piles.py) uses dependence markers and backward counts. [Direct diagram enumeration](diagrams.py) checks the first two cases, including deduplication of different cancellation histories. [Controls](controls.py) test corrupted data and exactly solvable boundaries. [Run excerpts](trace.jsonl) give the exact output at the submitted parameters.
