# What is the sharp power for convexity of Fisher information under planar heat diffusion?

### Field

Statistical mechanics and information theory — diffusion, entropy production and functional inequalities

### Statement

Determine the sharp planar heat-flow constant of Abu-Ajamieh and Huo [1, (1.7), §6].

Let $\mu$ be any Borel probability law on $\mathbb R^2$. For $t>0$ let $f_t$ be its convolution with the centered Gaussian of covariance $t\,\mathrm{Id}_2$. Thus $\partial_t f_t=\Delta f_t/2$. Define
$$
 I(t)=\int_{\mathbb R^2} f_t(x)|\nabla\log f_t(x)|^2\,dx .
$$
**Find the largest real $c_*$ such that**
$$
 I(t)I''(t)\ge c_*\,I'(t)^2
$$
for all such laws and times. Equivalently, find the least positive exponent $\alpha_*=1-c_*$ for which $I^\alpha$ is universally convex in time. No moment, smoothness, symmetry or log-concavity assumption is imposed on the initial law.

An exact value or a characterization yielding certified bounds of arbitrarily small prescribed gap would settle the question. The problem is the value of the constant, not attainment.

### Best known result

Zou, Fan, Gao and Wang [2] disprove the coefficient one by a hexagonal construction and ask for the sharp planar constant in a static density class. Here we use precisely the positive-time class of [1]. Abu-Ajamieh and Huo [1, October 2026] report
$$
 0.926764\le c_*<0.94176665012062 .
$$
Their lower bound uses a rational sum-of-squares identity, and their upper construction uses a sixth power of a periodic polynomial under a broad Gaussian envelope. We found no determination of $c_*$ as of 17 December 2026 UTC.

We submit for review the tighter interval
$$
 0.9267641<c_*<0.941766650120608 .
$$
We adjust the eleven Gram blocks of [1] and verify both the old and new polynomial identities exactly. The upper improvement is only in the last digits; two exact calculations give the same three integrals for a new profile. We also give a transfer in both directions to a fixed flat torus and a strict descent argument for every nonconstant strictly positive finite trigonometric polynomial raised to the sixth power.

### Why it matters

For rapidly decaying smooth solutions with integrable entropy, integrating the heat equation by parts gives $d(-\int f_t\log f_t)/dt=I/2$. The sharp power quantifies how much convexity of this entropy production rate survives in two spatial dimensions after log-convexity fails [1,2].

### How an answer can be checked

An upper bound needs admissible examples or a limiting construction. A matching lower bound needs control over every initial law. Our materials reduce the infimum to sixth powers of positive trigonometric polynomials of unrestricted degree and lattice harmonics. No fixed frequency cutoff or hexagonal symmetry reduction is presumed for the lower bound. The programs check one class of upper witnesses and the rational adjustment to [1]; the analytic transfer, variations and any assertion of sharpness require proof review.

### Sources

1. F. Abu-Ajamieh and X. Huo, [An exact computer-assisted lower bound for Fisher-information convexity along the two-dimensional heat flow](https://arxiv.org/pdf/2610.20653v1), 12 October 2026. Equations (1.7), (1.8), §§3–5 and the open questions in §6. [Source archive including the certificate](https://arxiv.org/src/2610.20653v1).
2. J. Zou, L. Fan, J. Gao and J. Wang, [A Hexagonal Counterexample to Log-Convexity of Fisher Information Along the Heat Flow](https://arxiv.org/pdf/2605.18081v3), 31 August 2026. Lemma 8, equation (95) and §7.3(i).
