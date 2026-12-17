# Supercritical stability of spinless fermions

The [problem](statement.md) is the three-dimensional case of a question posed by Visconti. We use $b=2s=3+a$, $0<a<2$; the pair potential is counted **once** per unordered pair. The following partial results are submitted for review. They do not give the sharp function $A(a)$.

## Bounds and their scope

1. [Pair](pair.md). A Schur test with an annular sharpness sequence and a dimension shift give the exact two-body constant $P(a)$ in these conventions.
2. [Gas](gas.md). Orthonormal plane waves with smooth whole-space cutoffs give $F(a)$. The ratio $F/P$ is strictly increasing through one. For use in the calculation, the distance density there gives $\mathbb E D^a=9\cdot2^{3+a}/((3+a)(4+a)(6+a))$.
3. [Occupations](occupations.md). No reshaping of a homogeneous momentum occupation with $0\le n\le1$ lowers this particular functional below $F(a)$. This is not a comparison with every Slater determinant.
4. [Correlated trial](packets.md) and [matrix element](overlap.md). A positive fraction of all occupied orbitals is organized into pairs. Each pair mixes with an empty pair. The kinetic cost is quadratic in the amplitude, but the interaction gain has a strictly positive linear term. Consequently $A(a)<F(a)$ even at the crossing.
5. On the **closed** band $0.74854895974\le a\le0.74854896$, use $t=0.000026$ in (1) of [packets.md](packets.md). The two interval calculations below certify $R(a,t)+7\cdot10^{-9}<\min(P(a),F(a))$. To the left of this band the sign of $F-P$ follows from monotonicity and the bracket in [gas.md](gas.md). Thus $A(a)<P(a)$ throughout $0<a\le0.74854896$. The upper endpoint here is just a certified cutoff, not a proposed transition. For instance at $a=1$ the pair gives $25/8$, and the small mixing used in the band does not beat it.

## Reproduction

Run from this directory with Python 3.12.3, python-flint 0.9.0, SymPy 1.14.0 and NumPy 2.5.5 (versions used here).

~~~sh
python -B compare.py
python -B verify.py 0.74854895974 0.74854896 0.000026 0.000000007 32
python -B independent.py
python -B controls.py
python -B wedge.py
python -B integral.py
~~~

- [compare.py](compare.py) integrates the distribution of a projected momentum difference directly, checks the gamma expressions at 31 interior points, and brackets the crossing by two signs at rational arguments, using 230-bit Arb arithmetic.
- [verify.py](verify.py) accepts the certificate **LO HI T GAP CELLS**. The first four numbers are rational (decimal strings or fractions), the last is an integer from 1 to 10,000. It checks $0<\mathrm{LO}\le\mathrm{HI}<2$, nonnegative amplitude and gap, and proves the strict gap to both benchmarks by evaluating (1) on balls enclosing equal subintervals at 220 bits. No arguments uses the certificate above. A failed comparison, including one caused by excessive interval width, is not a disproof.
- [independent.py](independent.py) uses 330 bits and 65 subintervals. It integrates the ball distance polynomial symbolically. It uses $C_a=\pi^{3/2}\Gamma(1-a/2)/((a/2)2^a\Gamma((3+a)/2))$ and $P=16\big((1+a/4)\Gamma(1+a/2)\cos(\pi a/4)\big)^2/\pi$, by gamma reflection and duplication, and compares after clearing the positive denominators. Both interval calculations rely on Arb.
- [controls.py](controls.py) checks both endpoints and rejects ten invalid or uncertified claims, including a larger gap, excessive mixing and the proposed improvement at fourth order.
- [wedge.py](wedge.py) evaluates a separate nine-site model of two switching blocks plus one spectator by all 126 position configurations. It compares every one- and two-body matrix element in this four-determinant subspace to the reduced formulas, then rejects four incorrect cross terms. This exact finite check tests the signs and multiplicities, not convergence of the packets.
- [integral.py](integral.py) is a floating-point diagnostic at $a=1$. It computes the overlap both in frequency space and by spatial quadrature using the inverse transform of the squared triangle. In one dimension the autocorrelation is $4(1-\operatorname{sinc}(z/2))/(\pi z^2)$. The two calculations give approximately $0.001455216206$, above the analytic lower bound $0.000491218960$. These numerical values are not used to certify the inequalities.

[Selected research outputs](trace.jsonl) include UTC times, source checks and described tool actions. The surname hits in the Commons search concern the Coulomb jellium problem PC-594, including GitHub issue 138.
