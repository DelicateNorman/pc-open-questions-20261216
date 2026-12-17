# Positive Choquard profiles below quadratic power

These are supporting arguments for expert review of an open problem from [Xia, Zhang and Zhang](https://arxiv.org/pdf/2611.05138v1) (XZZ). They are **not** a full solution. At fixed dimension $d\ge3$ we consider $0<\alpha<d$ and
$$
1+\alpha/d<p<\min\{2,(d+\alpha)/(d-2)\}.
$$
The question is whether all positive finite-energy solutions of $-\Delta u+u=(I_\alpha*u^p)u^{p-1}$ are unique modulo translations and have only translational real zero modes. The kernel is $I_\alpha(x)=\Gamma((d-\alpha)/2)|x|^{\alpha-d}/(2^\alpha\pi^{d/2}\Gamma(\alpha/2))$.

## Arguments and dependencies

* [Uniform estimates and compactness](compactness.md) for **all** centered positive solutions over compact subsets of this range. Normalize by the central effective potential, account for a possible contribution from infinity in the rescaled convolution, and estimate the gradient tail in the original variables. Compare [Li, Theorem 1.5](https://arxiv.org/pdf/2201.00368v1) on the other side of $p=2$.
* [Radial continuation and signed count](continuation.md). Freeze the convolution as an external coefficient and solve a sublinear minimization problem. The solution count is finite and locally constant wherever all positive solutions have trivial radial kernel. Using XZZ Theorem 1.2 as an **external input**, uniqueness and radial nondegeneracy persist on some open neighborhood of each admissible Newtonian pair. At every regular parameter the alternating count by radial Morse index is $-1$, by joining it to such a pair. Even this count allows three solutions with indices $1,2,1$.
* [Angular reduction](angular.md) explains how the angular arguments of [Fan, Li and Zhang, §4.3](https://arxiv.org/pdf/2611.02980v1) and XZZ §8 apply here. Only a radial zero mode can obstruct nondegeneracy. Applying angular comparison only off the diagonal also treats $0<\alpha\le1$.

These use the cited symmetry theorems and [Moroz–Van Schaftingen](https://doi.org/10.1016/j.jfa.2013.04.007) for existence, individual regularity and the massive Pohozaev identity. The preprint results are used as stated, not independently certified here. The neighborhood sizes are not explicit; e.g. no inference that $(d,\alpha,p)=(3,1,3/2)$ is in one is justified. No argument rules out the entire exceptional set or decides uniqueness at every pair.

## Independent checks and limitations

* In the rescaled problem a constant surviving from the far field would give $-\Delta v\ge e v$ since $v\le1$ and $p<2$. Independently of the Picone test in the proof, integrating against the positive first Dirichlet eigenfunction on a ball gives $e\le\lambda_1(B_R)$ (the outward eigenfunction derivative is negative). This is impossible as $R\to\infty$. For the massless virial coefficient, the Hartree integral under $v(x)\mapsto v(\mu x)$ scales as $\mu^{-d-\alpha}$ by two Jacobians and the kernel homogeneity; this agrees with the symmetrized cutoff computation. The latter justifies the identity without differentiability of the dilation curve in energy norm.
* The coefficient $1-a=2-p$ in the comparison estimate is positive but vanishes at the excluded endpoint. Using the wrong endpoint for the tangent to the concave power reverses a required inequality. [audit.py](audit.py) checks scaling symbolically, 8,280 interior rational samples, 4,140 excluded endpoints and 792 exact weighted secant tests on a graph, including 198 crossing pairs. The wrong tangent is also checked.
* [angular.py](angular.py) compares the integrated Bessel series with direct Gegenbauer quadrature at 55 decimal digits: 72 evaluations in four dimensions (3, 4, 7, 8), two radius ratios, including orders below and at 1. Relative discrepancies below $10^{-40}$ are diagnostic, not interval bounds.
* [count.py](count.py) is a deliberately different two-site problem. Take $p=3/2$, replace the local operator by identity plus a graph Laplacian with edge weight $\ell$, and the convolution by the symmetric matrix with diagonal 1 and off-diagonal $1/16$. With positive unknowns $(m,mx^2)$ eliminate $m$, isolate all positive polynomial roots and check positivity before using the Hessian sign. A separate energy differentiation matches the split $B-D$. For $\ell=1/8$ the determinant signs are $-,+,-$; for $\ell=1/2$ there is only one negative sign. At $7/17$ a triple root has zero determinant; the script marks it singular, **not** degree zero. The graph has no continuum interpretation for deciding uniqueness. It tests that the counting argument detects opposite signs and does not mistake an odd count for uniqueness.

Run with assertions enabled, Python 3.12.3, SymPy 1.14.0, mpmath 1.3.0:

    python audit.py
    python count.py
    python angular.py

No numerical check here certifies an infinite-dimensional kernel, an arbitrary profile or a bifurcation. [Redacted research excerpts](trace.jsonl) are selected timestamped tool results with short descriptions. Prepared for Physics Commons by Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions. Text/data CC BY 4.0, code Apache-2.0.
