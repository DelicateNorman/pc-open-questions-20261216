# Why the residual matters

Here is an infinite split example for the [block theorem](profiles.md) **without** its equality hypothesis. It illustrates the hypotheses, not a minimizing sequence or a counterexample to attainment.

Let $G$ denote the vacuum projector, and $Q$ the thermal state of mean occupation one. In the number basis $Q_{kk}=2^{-k-1}$, $k\ge0$ (other entries zero), with purity $1/3$. Its Wigner density is $e^{-|z|^2/3}/(3\pi)$, for example by averaging displaced vacua with displacement density $e^{-|z|^2/2}/(2\pi)$ (the resulting Poisson mixture has the stated geometric law). Use primary labels $x_0=0,\ x_n=4^{-n}$ for $n\ge1$ and include a separate label $y_{ij}=(x_i+x_j)/2$ for every $i<j$. The new labels are distinct from each other and from the primaries by finite base-four expansions: each nonzero digit of a midpoint is a 2 and there are one or two such digits.

Construct an unnormalized positive matrix on label space tensored with the oscillator, using label basis vectors $e_x$:

1. Put $u_0=1,\ u_n=2^{-n}/32$ for $n\ge1$, $v=\sum u_i e_{x_i}$. Add $|v\rangle\langle v|\otimes G$, and diagonal blocks $2u_i u_jG$ at $y_{ij}$ for $i<j$.
2. For every $n\ge1$ add
$$
 d_n |e_{x_0}+e_{x_n}\rangle\langle e_{x_0}+e_{x_n}|\otimes Q,
 \qquad d_n=16^{-n}/1024,
$$
and $2d_n Q$ on the diagonal at $y_{0n}$.

All terms are positive operators and the trace sum is
$$
 Z=(33/32)^2+4/(15\cdot1024)=16339/15360 .
$$
Divide by $Z$. The weight at zero is $15361/16339>7/8$. At any active off-diagonal midpoint the profile is a nonnegative combination of the vacuum and thermal densities times $1+\cos\varphi$, where $\varphi$ is the phase of the pair. The other profiles are just diagonal. Thus all midpoint tests pass. The component entropy is finite: each summand is a scalar times a fixed Gaussian with the scalars bounded by geometric sequences or products thereof, and the corresponding sums of $-s\ln s$ are finite (also for the factors $1+\cos\varphi$, using boundedness of $x\ln x$ on $[0,2]$). Entropy is subadditive for sums of nonnegative densities in this unnormalized convention.

The total rank and even the ranks of all blocks $(x_0,x_n)$ are infinite. The inverse-first-distance sum of the masses diverges: each pair $x_0,x_n$ contributes at least $1/(1024Z^2)$ since $w_{x_0}\ge1/Z$ and $w_{x_n}\ge u_n^2/Z$. The sum with squared denominator diverges as well. Every injective additive relabeling merely rescales these dyadic gaps. Even the uncorrected sum $\mathcal R_0$ diverges, by the vacuum term alone.

Factor the matrix using a separate auxiliary summand for each positive term, with one column for the first pure product and square roots for the thermal terms. Project onto that first column with $T$. The off-diagonal residuals are just $d_nQ/Z$ for $x_0,x_n$ and their reversals. Hence
$$
 \mathcal R_T=\frac{2}{3Z^2}\sum_{n\ge1}\frac{d_n^2}{x_n^2}
 =\frac{2}{45\cdot1024^2 Z^2}=\frac{10}{266962921}.
$$
The block theorem therefore excludes equality $L=c_*$ for these data. The example tests the extra reach of the criterion, not whether other methods might already exclude this family.
