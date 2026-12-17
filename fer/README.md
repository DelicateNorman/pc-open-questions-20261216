# Convergence of the Fer product for qubits

[Question and references](statement.md). The exact radius remains undetermined here. Bagnasacco and Giovannetti [1] found the sharp one-step bound. Our proposed partial result is a strict improvement of the guarantee by comparing **two** steps.

1. [Pauli map and one-step loss](step.md): derivation of the weight, calibration up to a first visit, and contraction below the old scale.
2. [Two-step comparison](two.md): a bound on the change of direction that prevents two nearly extremal steps in succession.
3. [Numerical scale](scale.md): an independent enclosure of the old threshold via a supporting line. The analytic improvement does not use this decimal enclosure.

## Reproduce

Run in this directory with assertions enabled (tested on Python 3.12.3):

~~~sh
python verify.py
python -m pip install python-flint==0.9.0 numpy==2.5.5 scipy==1.18.1
python radius.py
python controls.py
~~~

* [verify.py](verify.py) checks the constants with rational arithmetic, including the strict final separation and rejection of five overstrong intermediate or final targets. No dependencies.
* [radius.py](radius.py) uses ball arithmetic, polynomial error bounds and certified quadrature, with all inequalities checked before rounding. The numeric guarantee is $K_1\le6.210593535582$.
* [controls.py](controls.py) checks signed vector formulas against direct Pauli matrix exponentials and 32-point quadrature, including zero, parallel, small-radius and reversed-axis controls. It also integrates a planar trajectory from [1, §IV] near the single-step optimum. The speed factor at the last $10^{-5}$ of the parameter uses its endpoint limit. The test gives $K_1,K_2$ near $6.21059$ and $K_3$ near $3.68101$. All controls are diagnostics only.

On 17 December 2026 UTC we compared the three current arXiv PDFs with the cited versions, searched related papers and author records, OpenAlex, DataCite, Zenodo, Crossref, GitHub, Hexagon and the Commons catalogs and issues. The general Hermitian guarantee and no-go results for certain exact terminations do not determine the sharp qubit threshold. See the [research excerpts](trace.jsonl). The analysis is for review, not a formal proof certificate or an exhaustive literature claim.
