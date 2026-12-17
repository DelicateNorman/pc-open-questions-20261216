# A rate test at a pure–thermal XXZ junction

Does the long-time lower limit of the initially pure side's entropy divided by time exceed 3/8 nats per unit time? We pick this rational threshold to separate two estimates in [Sabadini and Alba, Table II](https://arxiv.org/pdf/2611.15409v1). Their physical setup, conjecture and numerics are theirs. The threshold test, reduction and short-time certificates here are for review. We have no answer at arbitrarily late times.

* [Bounds and reduction](bounds.md): thermodynamic limit, a bound uniform in segment length on the entropy rate, a reduction to one rational sequence, and instructions for checking the finite certificates.
* [Short-time term](onset.md): separate normalization check by entanglement perturbation theory.
* [Literature and limits](status.md) and [selected research log](trace.jsonl). The log uses UTC, abbreviated action descriptions and redacted tool excerpts. PDF extraction drops some mathematical symbols (in particular the square root over 2 in the spin triplet); consult the equations and the original PDF.

Run in this directory using Python 3.12.3 and python-flint 0.9.0:

    python3 -B finite.py samples.json
    python3 -B controls.py

The first verifies seven strict intervals on the infinite-chain ratio using an eight-spin evolution with error bounds. Record format: a JSON list of up to 12 arrays [half length (2 or 4), time numerator, time denominator, Taylor degree, lower bound in millionths, upper bound in millionths]. Positive times at most one, denominator at most 10000, Taylor degrees 1 to 60. The program may reject valid claims it cannot certify. The second checks 23 invalid cases and one positive control. For an independent numerical comparison with eight and twelve spins:

    OPENBLAS_NUM_THREADS=1 python3 -B replay.py

This last check uses NumPy 2.5.5 and SciPy 1.18.1; it is not an ingredient in the proof. No program here verifies the infinite-time quantifiers.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions. OpenAI Codex (gpt-6.3-astra xhigh) assisted with the research, proof, code and writing. Original text/data CC BY 4.0; original code Apache-2.0. Prior work remains with the respective authors.
