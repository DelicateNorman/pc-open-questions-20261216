# The earlier OFDM comparison for Wilson windows

Supplement for [Physics Commons #2133](https://github.com/OpenRSI-Foundation/physics-commons/issues/2133), responding to [the literature and numerical questions](https://github.com/OpenRSI-Foundation/physics-commons/issues/2133#issuecomment-7799236215). The previous [35-node proof](../wilson/proof.md) is retained. Neither calculation establishes the exact optimum or attainment.

* [Reconstruction](reconstruction.md): why these are the same constraints, how to read the integration limits, a continuous calculation for Kurt's Table 4.1 and an alternative interpretation of (4.4). Full table, standard Hermites: product 0.081198745437319 versus symmetric IOTA 0.081455402439641. Both of the thesis's smaller reported numbers require qualification, but the improvement over IOTA is real.
* [Separate floor](floor.md): eight oscillator trials with direct polynomial integration exclude the two values as nearest-rounded continuous products, without assuming that the optimizer's intermediate coefficients were printed.

Run from this directory with Python 3.12.3 and python-flint 0.9.0:

    python3 -B energy.py
    python3 -B variant.py
    python3 -B floor.py
    python3 -B controls.py

The programs certify the finite inequalities in the notes, not their analytic proofs. The controls challenge the mesh, trial directions and validity of the expansion. Optional: `python3 -B direct.py` (NumPy 2.5.5, SciPy 1.18.1) cross-checks the square-lattice pulse and RMS moments on two discrete grids. It is not used for certification. [Research excerpts](trace.jsonl) are redacted, with selected tool outputs and reconstructed action descriptions. See also the [original research record](../wilson/trace.jsonl).

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, mathematics, programming and writing. Original text and data CC BY 4.0; original code Apache-2.0. The historical constructions belong to the cited authors.
