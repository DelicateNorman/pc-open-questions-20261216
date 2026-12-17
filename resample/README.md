# Survival under a partial redraw of the disorder

[Statement and sources](statement.md) · [Resampling bounds](noise.md) · [Redacted research excerpts](trace.jsonl)

We ask about two copies of the binary critical Derrida–Retaux tree with the same marginal law. The open issue is convergence of a whole correlation curve, including loss of correlation at the far end of the limiting curve. We propose this question here. The single-copy and open-path predictions in Derrida and Shi are background.

## Analytical results submitted for review

Read the following in order. The proofs use the inverse uniqueness theorem for strings, not a numerical extrapolation. The arguments in these notes have not been independently peer reviewed.

1. [Tilted product](product.md): compare a centered generating function at two scales. This includes the logarithmic endpoint. We write $a_n\asymp b_n$ for upper and lower bounds by fixed positive multiples for large $n$.
2. [Local estimates](local.md): a tail induction and a convolution estimate give compactness without a finite third tilted moment.
3. [Entrance data](entrance.md): compare two frequencies before taking an early-time limit, so the unknown term at zero energy cancels.
4. [Identify the limit](identify.md): use Kotani's inverse uniqueness to recover the limiting dynamics. This gives the predicted single-copy survival constant. The [scale prefactor](constant.md) follows from a separate integral calculation.
5. [Open paths](paths.md): propagate factorial moments and a marked leaf. At $b=2$ the product has a logarithmic denominator, which enters all positive integer moments.
6. [Independent redraws](noise.md): bound the sizes of the spectral subsets. Even the whole family of moment *order bounds* leaves the stated question open.

Constants in inequalities may depend on the initial law and on fixed exponents or frequencies. The criticality convention and the tilted weights are defined in [product.md](product.md); the local convolution is on strictly positive indices, whereas the marked walk includes the zero index.

## Exact test cases with infinite support

For $b=1,2$ take $a_k=k^{-b}$ and $d_k=a_k-2a_{k+1}+a_{k+2}$ for $k\ge1$. Define the tails
$$
 t_k=\Pr(X_0\ge k)=2^{1-k}d_k,\quad k\ge1.
$$
These are valid since the second differences are positive and decreasing (integrate the positive decreasing second derivative over a unit square), with $d_1<1$. Also $d_k\sim b(b+1)k^{-2-b}$ and $2^k\Pr(X_0=k)=2d_k-d_{k+1}\sim b(b+1)k^{-2-b}$. Tail summation gives
$$
 \mathbb E[(X_0-1)2^{X_0}]=-1+\sum_{k\ge1}k d_k=0,\qquad
 g_0=\mathbb E2^{X_0}=1+\sum_{k\ge1}d_k=2-2^{-b}.
$$
Both sums telescope; the boundary term $k(a_k-a_{k+1})$ tends to zero. Thus these are critical examples at $\alpha=2+b=3,4$ in the notation of the survey.

At height $j$ in a depth-$n$ tree cap energies at $n+1-j$. Reaching this value guarantees survival even if all remaining siblings have energy zero. At a merge the cap decreases by one, so capping commutes with the update followed by the new cap. This gives the **exact** survival event in both copies. For the product, never tilt a capped law: compute $g_{j+1}=(g_j^2+\Pr(X_j=0)^2)/2$ from the exact starting value. The zero mass is unaffected by capping. The same caps preserve all single-redraw threshold events needed to compute the spectral mean by the first derivative in [noise.md](noise.md).

Run in this directory, Python 3.12:

```text
python3 -B verify.py cubic.json
python3 -B verify.py quartic.json
python3 -B recheck.py
python3 -B identities.py
python3 -B scale.py
```

* The first three commands use the standard library. The JSON records specify integer depth (0 to 9 for this small-instance checker), integer b (1 or 2), rational keep probability z in [0,1] and all five claimed values as quoted fractions. The checker computes survival, the scale product, the mean spectral size, the probability both roots survive, and their correlation. The joint law starts as a mixture of the diagonal and the independent product, then merges independent child pairs. For positive z the parameter s in the question equals $-P_n\log z$; the finite checks use rational z directly.
* The independent program sums over all retained-coordinate masks and all capped input configurations through depth two, checks mixed-difference bounds using open-leaf counts, and reconstructs correlation polynomials from exact samples through depth six. It tests eleven invalid records. For the polynomial test, the number of leaves bounds the degree. Nonnegative coefficients summing to one and agreement of the derivative at one are necessary checks.
* The fourth command uses SymPy 1.14.0 to check algebraic identities in the generating-function and string calculations. The fifth uses mpmath 1.3.0 with 110-digit arithmetic to compare the entrance constants with the decaying modified Bessel solution at four exponents. These last numerical residuals are diagnostics without rigorous error enclosures.

No program here certifies an asymptotic assertion. A proposed solution must control arbitrary depth and the full class of initial laws for a positive answer, or rigorously disprove the claim for some admissible law.
