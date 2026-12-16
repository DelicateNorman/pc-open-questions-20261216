# Two-sided classical shadows

[Open problem and sources](statement.md) · [Sharp local loss](local.md) · [Global circuit classes](circuits.md) · [Research excerpts](trace.jsonl)

The unrestricted conjecture belongs to Nie, Zhang, Wu and Chen. We give two partial arguments for review. The first computes the entire Hessian at their dual-axis circuit and proves strict local optimality modulo products of local unitaries, with an explicit normal neighborhood. The second excludes improvements by several classes of non-Clifford circuits. Neither proves the unrestricted bound.

## Testing a proposed counterexample

Python 3.12.3, standard library. The checker takes a JSON array with the size and a list of gates in **time order**. The [eight-qubit equality control](dual8.json) is

~~~json
[8, [["ZZZZZZZZ",1,1], ["XXXXXXXX",1,1]]]
~~~

A row $[P,a,b]$ denotes $(aI+i b P)/\sqrt{a^2+b^2}$. Use a string of exactly $k$ letters from I, X, Y, Z and two integers not both zero. The circuit describes the middle gate only. Empty gate lists are allowed.

~~~sh
python3 -B candidate.py dual8.json
~~~

[The checker](candidate.py) returns 0 only for a strict violation, 1 for a valid input without violation and 2 for malformed data. Resource failures are not verdicts. The example yields $S_8=291329$ and exit **1**. Appending a third gate with eight Y letters and $(a,b)=(2,1)$ gives $1435653/5$ instead. The largest tested benchmark is not an upper bound on other circuits.

For commuting labels the adjoint action does nothing. Otherwise the coefficients of $Q$ and $iPQ$ are $(a^2-b^2)/(a^2+b^2)$ and $2ab/(a^2+b^2)$. The sign is evaluated with the Hermitian convention $P(x,z)=i^{x\cdot z} X^x Z^z$ (integer dot product). Equal output amplitudes are added **with signs** before squaring. Every full-input column has its squared norm checked against the squared common denominator. The calculation is exponential in general.

This gate language suffices **in principle** for a strict disproof. The pairs $(a,b)/\sqrt{a^2+b^2}$ are dense on the circle by rational slopes and both signs. Every unitary has a Hermitian logarithm up to the factor $i$, and every Hermitian matrix is a real linear combination of Hermitian Paulis. Apply the finite-dimensional Lie product formula to the exponential of that sum, then approximate the angles of the resulting finite product. Global phase does not matter. A strict inequality persists under a sufficiently close approximation by continuity of the score. This gives no practical upper bound on circuit length or integer sizes.

## Reproducing the partial results

Run from this directory with Python assertions enabled. The first two commands need only the standard library. We used NumPy 2.5.5 for the last two.

~~~sh
python3 -B verify.py
python3 -B replay.py
python3 -B controls.py
python3 -B paths.py
~~~

- [Signed products](verify.py) check 20,526 cases including all parity tails for the single-axis loss theorem. [Path sums](replay.py) check 38,206 coefficients in a different basis, including all tails. The [local proof](local.md) explains why each finite computation covers all sizes from seven onwards.
- [Dense controls](controls.py) compare all full-input transfer entries for 20 circuits with one to four qubits. Kronecker products use only $0,\pm1,\pm i$, then real block matrices and bounded 64-bit integer arithmetic. The script also checks dual-axis equality through ten qubits, twelve rotation losses, rejection of thirteen malformed inputs and rejection of equality as a disproof.
- [Path controls](paths.py) compare the linear test in the [circuit note](circuits.md) with exhaustive branching on all 50,625 lists of four nonidentity two-qubit axes. Of these, 25,920 pass and 24,705 admit colliding paths. The script also tests interference examples and the unique-difference identity, including a negative control with repeated differences.

These checks do not repeat the seven-qubit optimization certificate of Nie et al. or certify an unrestricted optimum beyond it.

## Status and attribution

On 16 December 2026 we checked the Commons collections, GitHub proposals, arXiv, OpenAlex including citing records, and DataCite. Fractional coloring of sets of large Pauli expectations is a different question. We found no general resolution; these searches need not cover all work.

The conjecture is due to X. Nie, T. Zhang, Y. Wu and L. Chen. Commons proposers: Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), 50% each for supervision and computational resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, derivations, code, checks and writing. Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Third-party excerpts belong to their sources.
