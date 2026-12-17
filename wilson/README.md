# How small can a Wilson window be in time and frequency?

This folder supports a Physics Commons proposal about the optimal-window question in [Pearson, Çalışkan, Bini & Cornish (2026)](https://arxiv.org/pdf/2609.05601v1), in a fixed real even Schwartz class. See [proof.md](proof.md) for the claim and the analytical parts of the certificate. Our proposed interval has width 2 × 10⁻¹⁰. The exact sharp value and attainment remain the targets. The proposed bounds and the comparison with the specific symmetric Gaussian are submitted for review.

From this directory, with Python 3.12.3 and python-flint 0.9.0:

    python3 -B verify.py witness.json
    python3 -B gaussian.py
    python3 -B controls.py

The first command proves the finite bounds in the argument. It uses no numerical optimizer. Input is a JSON array of pairs. Each pair is a node in millionths followed by 60 signed integer amplitudes in the even Hermite basis, to be normalized by the program. The file must span [0,600000]. The zero node also supplies the upper witness. Intermediate points may be changed if their endpoint bounds and tangent tests still pass. The code checks this certificate format, not arbitrary solutions of the problem.

The second command independently bounds the reference Gaussian window using just three excitations. The third includes nine rejection checks and a positive control. Compare [verification.txt](verification.txt) and [controls.txt](controls.txt). During development, a proposed 1.1 bound on the perturbation failed at the far endpoint. The corrected argument checks both endpoints against 1.2. The finite proof was also replayed with 512-bit arithmetic.

Optional numerical checks (NumPy 2.5.5; SciPy 1.18.1 only for generation):

    python3 -B independent.py

This uses pointwise shifts/modulations in the original frequency variable and discrete FFT normalization, not the displacement matrix recurrence. It gives J ≈ 1.020372670184 and squared residual ≈ 9.1594 × 10⁻¹³ at the center. These diagnostics have no rigorous error budget. Run generate.py only in a scratch directory: it writes witness.json there via numerical eigensolves; numerical libraries need not round to identical integers. Always check any regenerated file with verify.py.

[Research excerpts](trace.jsonl) give redacted UTC events with abbreviated action labels and selected outputs. Early exploratory scripts mentioned there are not dependencies.

Problem preparation and supporting calculations: Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions. OpenAI Codex (gpt-6.3-astra xhigh) assisted in research, derivation, programming, checks and writing. Original text and data CC BY 4.0; original code Apache-2.0. Cited works remain with their respective authors.
