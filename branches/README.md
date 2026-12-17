# Hirota's componentwise conjecture: two reductions and a counterexample screen

For review, 17 December 2026 UTC. The open conjecture belongs to Shi Zhenhua. For the general formulation and the eight-term convention see [Part I, Conjecture 1.1](https://arxiv.org/pdf/2611.04953v1), [Part II, (1.1) and §10](https://arxiv.org/pdf/2611.22194v1) and [Part III, (1.1), Conjecture 1.1, §10](https://arxiv.org/pdf/2612.20393v1). Part III studies both single components and entire dispersion varieties; the two hypotheses must be distinguished.

**Two proposed partial results.** Neither result settles the general conjecture.

1. [Two-end obstruction](obstruction.md). On any translated hyperbola $uv+u+v+h=0$ with $h\ne1$, no nonzero even polynomial satisfies the componentwise three-soliton identity. Thus this family cannot furnish a counterexample.
2. For $W=(1+u^2)v+u$, every nonzero even polynomial $P$ divisible by $W$ that satisfies the three-soliton identity on $W=0$ is $W[\alpha u+\beta v(uv+2)]$. Follow [the vertical end](necessary.md), [the centered limit and fusion](fusion.md), then [the fixed-phase classification](phase.md) in this order. The coordinate change is $P_{\rm scaled}(u,v)=P_{\rm original}(iu,iv)$; the last file is in original coordinates. In particular, scaling both momenta by the same large parameter is done **after** taking the first limit in the rational identity, not along the same degeneration. The converse, the common phase and the all-$N$ theorem for this family are **Shi's** Proposition 9.25, not new claims. The classification responds to Part II, Remark 9.26(iii) and Example 10.2.

The results require review of the proofs. The computations below are for error detection or conditional finite-dimensional claims only. Run in this directory with Python 3.12.3, SymPy 1.14.0 and python-flint 0.9.0, without disabling assertions.

    python3 -B check.py
    python3 -B audit.py
    python3 -B rank.py
    python3 -B controls.py

- check.py uses the eight original signs. For the two-end test multiply by $(1+T)^{4n}(1+cT)^{4m}$ and recover the leading coefficient by exact differences. The poles come from the second coordinate of the first momentum and the first coordinate of the second. It recovers 112 coefficients (13 cancellations) and tests 120 triples each on two known positive families.
- audit.py checks expansions, signs, the two-parameter phase and the primitive sixth-root fusion law. An early float-contaminated test of a zero remainder failed; exact division corrects it. pole.py and vertical.py are exploratory pole comparisons in the two coordinate systems, not proof steps. The expected specialization in vertical.py was corrected for an earlier sign error.
- rank.py checks the fixed-phase linear identity on the odd cofactor through degrees 15, 31 and 51. The sampled matrices have ranks 70, 270 and 700, respectively. Nonzero minors modulo the indicated primes lower-bound rational and complex rank, since the sample denominators are units. The two independent exact solutions give the reverse bound. This does not by itself justify arbitrary degree.
- controls.py tests 26 rejected inputs including the excluded repeated-factor example $u(v-u^3)^3$ (compare Part I, Theorems 5.1 and 6.10). For the three known good symbols and each $4\le N\le8$ it reaches the check that the higher residual is zero.

## Checking a candidate

Run python3 -B candidate.py file.json. A negative control, not a counterexample:

    {"A":[1,0,1],"B":[0,1],"K":[[1,0,1]],"points":[1,2,3,4]}

The curve is $C=A(u)v+B(u)$ with nonzero integer polynomials in ascending coefficient order, degree at most 12. The program checks coprimality and nonlinearity. Primitivity over $\mathbb C[u]$ and degree one in $v$ give absolute irreducibility. Each cofactor entry $[i,j,c]$ denotes $cu^iv^j$ (integer $c$, distinct monomials, at most 80, degree at most 14). The symbol is $P=CK$. Substitution $v=-B/A$ tests that $C$ does not divide $K$. The sum map is not needed for this test. Evenness and $P(0)=0$ are checked.

For three independent parameters the checker performs an exact polynomial identity test. Each evaluation involving a subset of momenta is homogenized in $v$ to $D=\deg_v P$, with denominator the product of the corresponding $A$ values. Each parameter enters the sum and two pair factors, so all eight terms have common denominator $(A_1 A_2 A_3)^{3D}$. The parametrization covers the entire affine curve. Finally the program computes the exact signed residual at the 4 to 8 integer parameters in points, excluding poles. A nonzero residual then contradicts the conjecture. Resource limits may restrict practical degrees; a failed search is not evidence of the positive implication. No genuine positive counterexample is known to us; the final success path cannot be exercised on one.

[Redacted trajectory excerpts](trace.jsonl) include exploratory results and corrections. Problem preparation and supporting work: Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions. OpenAI Codex (gpt-6.3-astra xhigh) assisted in literature screening, proof development, checks, programming and drafting. Original text/data CC BY 4.0, original code Apache-2.0.
