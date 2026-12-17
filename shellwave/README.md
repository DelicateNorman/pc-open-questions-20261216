# From exact transfers to repeatable packets

[Question and sources](statement.md) · [UTC tool excerpts](trace.jsonl)

This is a newly posed comparison of two open-path infima. The traveling
profiles and numerical costs motivating it belong to [1–3]. A finite
shift uses an initially empty site and leaves an empty site at the other
end. A cyclic or antiperiodic trajectory is not automatically such a shift.

We submit these partial results for review:

1. [Open-chain bounds](speed.md). The cumulative-cut bound of [3] can
   be made strictly stronger by controlling its time average. Our explicit
   gain is very small.
2. [A seven-site construction](pulse.md) with length below 1.130308.
   The data are original rational Bernstein coefficients, chosen after
   numerical exploration (Gaussian cumulative profiles, then optimization
   of the integrated squared coupling cost with SciPy). No stationarity
   or optimality of this profile is assumed.
3. [Correction lemma](correction.md). An ordering observable for two
   orthogonal solutions bounds the cost of repairing endpoint errors.
4. [Application to diffusive shell mixing](diffusion.md). For a sequence
   of horizons under a time-integrated budget, the asymptotic open-chain
   length determines a second term in the logarithm of the mix-norm.
   This is a separate consequence of the chain analysis. No claim of a
   common highest shell, no instantaneous enstrophy cap, and no transfer
   of the conclusion to a fluid PDE. The question can be read without
   the application.

## Reproduction

Use Python 3.12 with assertions enabled. From this directory run:

```
python verify.py
python verify.py pulse.json --cost 1.130308
python controls.py
python checks.py
python independent.py
python pairs.py
```

The first four commands use only the standard library. [verify.py](verify.py)
accepts a JSON object like [pulse.json](pulse.json), with an integer scale
from 1 through 10^15 and 22 strictly increasing integer coefficients
starting at zero and ending at the scale. The proof specifies how they
build the three polynomial pieces. The cost argument is a positive
rational number, with decimal strings interpreted exactly. A pass proves
a strict upper bound for W; rejection or unresolved quadrature does not
give a lower bound for W. This tests just one family, not all widths.
The included packet needs 53 integration boxes. The square root of its
action lies strictly between 1.13030709900 and 1.13030709901.

The controls include 18 invalid records or duplicate keys and two false
ceilings on particular actions. [checks.py](checks.py) tests 720 finite
configurations including single-site states and signed flows. It checks
the ordering, cut and damping identities directly by rational arithmetic.

The last two commands use python-flint 0.9.0 and mpmath 1.3.0 respectively.
[independent.py](independent.py) encloses the action using all six cuts.
[pairs.py](pairs.py) checks an illustrative sequential protocol (using
two-site transfers throughout, not the optimal block construction).
It compares the tangent substitution in the time integral with 63-digit
quadrature for three transfers at each of five horizons. The integrated
loss is the average of the two damping rates times the duration by
reflection of the angle. These numerical checks do not prove asymptotics.
