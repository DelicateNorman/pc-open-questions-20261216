# Two phases in twisted triangle gluings

[Open question](statement.md) · [selected execution records](trace.jsonl)

The proposed problem concerns the equal-weight center at growing fugacity. The fixed-argument problem of Fyodorov is treated in Ji et al. (sources [1–2] in the statement). Below are our arguments submitted for review, not claims of prior publication.

1. [Connected estimate](connected.md): a Gaussian translation deletes isolated linear pairs. This gives a first bound needing no fine control of the matrix direction.
2. [Phase diagram](phase.md): exponential formula for labelled components, the large-component fraction, the two vertex densities and the transition width.
3. [Sharp upper estimate](sharp.md): refine step 1 by treating only the two bonds around a leading coordinate as uncentered chi variables. Their joint size is constrained by a minor.
4. [Location to first order](shift.md): match the logarithmic term by retaining a two-site matrix and an independent Gaussian contribution. We have **not** determined the next constant or smaller terms.

## Finite certificates

Run here with Python 3.12, without optimization. The verification program uses the standard library. No network is needed.

    python3 -B verify.py example.json
    python3 -B table.py
    python3 -B small.py
    python3 -B pairs.py
    python3 -B rate.py
    python3 -B controls.py
    python3 -B localize.py

Only the last, optional stress test uses NumPy. The first command checks the strict bracket
$$
 16.774572461453873 < z_{32} < 16.774572461453874 .
$$
Input keys are exactly n (even integer 2 through 100 for resource control), lo and hi (pairs of positive coprime integers less than $10^{80}$, numerator first). Endpoints refer to $z_n$, **not** $c_n$. Build $M_n(z)=\sum_f v_f z^f$ as in the connected note. The checker evaluates $\sum_f (2\mathbf1_{f\ge n}-1)v_f z^f$ at both ends by clearing denominators, requiring strict negative then positive signs. Both sides have positive weight for $z>0$, and all powers in the upper sum exceed all powers in the lower. Hence the comparison has exactly one positive zero.

## How the counts are computed

[Transfer](transfer.py) reverses the tridiagonal chain so bond $j$ has square $W_j$ with chi-square law on $j$ degrees of freedom. With the next Gaussian diagonal denoted by $x$ and the current one by $a$, start $f_1(a)=1$ and iterate the formal series
$$
 g_{j,k}=E_a\left[a^k f_j(a)e^{t a^3}\right],\qquad
 f_{j+1}(x)=E_{a,W_j}\left[f_j(a)e^{t a^3} e^{3t W_j(a+x)}\right].
$$
At dimension $j$, $p![t^p]g_{j,0}=M_p(j)$ by Wick's rule. Store coefficients scaled by factorials; $E a^{2i}=(2i)!/i!$, odd moments vanish, and $E W_j^\ell=\prod_{h=0}^{\ell-1}(j+2h)$. Only $p+k\le n$ is needed for $g$, since $a^k$ from the next bond costs at least $k$ powers of $t$. At order $p$ in $f$ the degree in $a$ is at most $p$ with the same parity by simultaneous sign reversal. Euler's formula bounds $\deg M_n\le3n/2$, so interpolation at dimensions zero (value zero) through $3n/2$ is exact. [Table](table.py) checks a further dimension, total mass and the top coefficient (a partition into pairs with 24 choices each).

[Small sizes](small.py) use a separate boundary recurrence as in [2, §6.3]. Pick one side on a shortest circle of length $k$. For any other circle of length $b$ there are $2b$ ways to merge to length $k+b-2$. On the same circle there are $k-1$ joins to length $k-2$ and one split for each ordered pair of nonnegative lengths summing to $k-2$ when $k\ge2$. Each resulting zero length closes a vertex, multiplying by $z$. This follows by tracing the endpoint paths after the two possible bijections. The recursion matches all coefficients through 26 triangles; undoable union-find on labelled corners checks sizes 2 and 4 directly. The connected degrees are checked by removing the component of the first label.

[Pair removal](pairs.py) compares direct multinomial translation against subtracting the quadratic term in the exponential generating function. [Rate check](rate.py) recomputes the crossing and slope from the unsimplified factorial rates. [Controls](controls.py) reject incorrect brackets and compare signs to rational odds. [Localization tests](localize.py) include edge sites, almost rank-one blocks, conflicting large neighbors and random matrices. The decimal and matrix diagnostics are numerical. No finite replay certifies the asymptotics or rules out an expansion.
