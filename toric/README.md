# Cubic Picard–Fuchs generators: a six-parameter census

[Question and references](statement.md) · [General bound](center.md) · [Finite proof](census.md) · [Research excerpts](trace.jsonl)

**Result for review.** For all **16,608** classes in the deposited six-parameter list we get **16,381** with $N_3=0$ and **227** with $N_3=5$. No intermediate value occurs in this list. The calculation uses the vertices, the toric residue formula of Batyrev and Materov, and the full-family dimensions in Kotlewski and Stepniczka (KS). It does not recompute the classification of reflexive polytopes, test favorability of the catalogue, or produce complete Picard–Fuchs ideals. It leaves the unrestricted conjecture open.

KS Table 4 reports 16,381 zero, 223 five and four undetermined at six parameters. Thus our aggregate result fills the four remaining slots on the five side. The archive's per-class field is less complete than Table 4: in the pinned class file below, 16,033 entries have c3 zero, 212 have five and 363 are null. Our counts agree with every non-null field, splitting the null group into 348 zero and 15 five. We do not infer which four of those 15 were undetermined in Table 4.

## Reproduction

Python 3.12.3 and python-flint 0.9.0 for the census; SymPy 1.14.0 additionally for the independent algebraic candidate test. Run from this directory. For a quick example of each branch:

~~~sh
python3 -B verify.py --verbose 011bd46d2179 13b0c3564edc
python3 -B controls.py
~~~

To reproduce all classes, with process count adjustable:

~~~sh
python3 -B verify.py --jobs 4
~~~

Use --verbose to print each class ID and count. Use --part modular or --part symbolic to run one branch only. With no selection, success should give:

~~~text
Verified 16608 classes. N3 counts: [(0, 16381), (5, 227)]
~~~

[Settings](settings.json) select an algorithm, not a trusted conclusion. Each listed class must pass [symbolic elimination and associativity](algebra.py). The four fields are reverse pivot order, index of the retained point to move to first position, row term cap and reversal of the four lattice coordinates. All other classes must pass the [nonzero minor test](residue.py). A failed assertion, exception, resource failure or unprocessed class is not a result. The [driver](verify.py) and [lattice routines](lattice.py) use explicit checks. No network access is needed to run the checks.

We also scanned the entire list at a different prime (1,000,003) and parameter choices using center equations instead of multiplying quadrics. All per-class modular bounds agreed with the 1,000,033 test. The two prime tests alone **cannot certify five**. The symbolic proof uses exact identities, with no inference of generic vanishing from repeated sampling.

## Data and attribution

[classes.jsonl.gz](classes.jsonl.gz) is an abbreviated, reordered extract of **Michael Stepniczka and Sören Kotlewski, toricpf 1.0.0 data (2026)**, [Zenodo 24211100](https://doi.org/10.5281/zenodo.24211100), used and redistributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The three fields are GLSM ID, representative index and ordered vertices. We omitted the authors' operators, counts and all other fields. To rebuild or compare from the h11_6 tarball:

~~~sh
python3 -B extract.py toricpf-data-1.0.0-h11_6.tar.gz
~~~

[extract.py](extract.py) checks the archived SHA-256 before reading only h11_6/classes.jsonl.gz. [lattice.py](lattice.py) checks the SHA-256 of the *uncompressed* extract. One row is one class. The overall theorem is relative to these listed inputs and to the geometric results cited in the proofs.

## Checking a proposed intermediate cubic

~~~sh
python3 -B candidate.py synthetic.json
~~~

[candidate.py](candidate.py) takes a JSON array $[n,\text{terms},\text{claimed count}]$ with $n\ge3$. Each term $[i,j,k,e,c]$ adds $c z^e$ to the **tensor entry** $F_{ijk}$ and its distinct permutations. Use zero-based sorted indices, $n$ nonnegative integer exponents and integer $c$. Common scalar denominators can be cleared. It requires rank-$n$ contraction and calculates the center rank by exact linear algebra over the rational function field. Exit 0 verifies an intermediate algebraic count matching the claim, not a toric origin. Exit 1 rejects invalid or failed claims.

The [synthetic input](synthetic.json) returns one. [controls.py](controls.py) also tests a parameter-dependent transition, invalid algebraic claims, a composite modulus, dropped necessary equations, and a corrupted structure constant whose added term vanishes at one specialization.

## Status and credits

On 16 December 2026 we checked the Commons collections and GitHub proposals, the source preprint and data, arXiv, OpenAlex, DataCite, Hexagon and GitHub. We found no general resolution. Searches may miss relevant work. The rational Hodge conjecture and the classical count at a single limiting point are different questions.

The conjecture is due to Sören Kotlewski and Michael Stepniczka. Commons proposers: Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), 50% each for supervision and computational resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, derivations, code, checks and writing. Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). The class data are attributed above. Third-party excerpts belong to their sources.
