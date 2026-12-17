# An eight-node check separating both numbers on p. 65

This shorter certificate is designed only to test the discrepancy in [Kurt, Chapter 4](https://doi.org/10.20381/ruor-19749). It does **not** depend on reconstructing a particular pulse. It gives
$$
4\pi\cdot 0.08115 < 1.0200 < J_*.
$$
Hence neither 0.0811 to four decimals nor 0.08114 to five decimals (nearest rounding) can be the true continuous RMS product of any admissible pulse. Digits merely truncated to four places would not justify such precision: a value like 0.081198745… also starts with 0.0811. The argument does not assume a rounding convention for the author.

[The program](floor.py) uses the variational method of our [original proof](../wilson/proof.md) but changes the potential, the trial dimension and mesh, and the way all inner products are computed. Its 11-entry trial directions were obtained by shortening and rounding the earlier witnesses. No matrix table, eigenvalue, or numerical bound from the earlier calculation is input.

For clarity, the test is as follows. Use $x=\sqrt\pi f$, with unitary scaling. Put
$$
H_s=-(1-s)\partial_x^2+(1+s)x^2,\quad
V_s=(0.47-0.85s)B_{10}+(0.47+0.85s)B_{01}
+0.11B_{11}-0.012(B_{20}+B_{02}).
$$
Here $B_{jk}$ averages the four displacements $D_{\pm j,\pm k}$, with $D_{jk}=M_kT_{2j}$ in the original $f$ coordinate. Each maps the even subspace into itself after averaging. The Wilson constraints imply zero expectation for all these averages. We test every $s\in[0,0.6]$. The sum of absolute coefficients is convex, at most 1.154 on that interval, so $\|V_s\|<1.2$.

On even functions the first two oscillator eigenvalues are $\sqrt{1-s^2}$ and $5\sqrt{1-s^2}$ by dilation. Hence the second eigenvalue of $A_s=H_s+V_s$ is at least $\beta=5\sqrt{1-s^2}-1.2$. Use a unit vector $v$ at a node and set
$$
m=\langle v,A_sv\rangle,\quad d=\|H_sv\|^2+2\Re\langle H_sv,V_sv\rangle+\langle v,V_s^2v\rangle-m^2.
$$
If $m<\beta$, the lowest eigenvalue is at least $m-d/(\beta-m)$ by taking the expectation of the nonnegative operator $(A_s-\lambda_{\min})(A_s-\beta)$. The code checks this gap strictly. It computes $V_s^2$ by full lattice convolution ($D_{jk}D_{ab}=D_{j+a,k+b}$); squaring a finite Hermite compression would not suffice.

Nodes are in millionths. Trial entries multiply $P_n(x)/\sqrt{2^n n!}$ for $n=0,2,\ldots,20$ times the ground Gaussian, with the whole vector then normalized. The polynomial formula in the code is the factorial expansion of the physicists' Hermite polynomial. The overlaps use the translated Gaussian integral in [reconstruction.md](reconstruction.md), now including $\|H_sv\|^2$ of polynomial degree at most 44. For $v=p(x)e^{-x^2/2}$ the polynomial of $H_sv$ is $(1-s)(p+2xp'-p'')+2sx^2p$. The Gaussian moments are $(2j)!/(4^j j!)$. This directly tests the differential operator without a recurrence for displacement entries.


For adjacent nodes let $r$ be their midpoint. At each endpoint the lower estimate strictly exceeds $1.0200(1-rs)/\sqrt{1-r^2}$. Every fixed test-vector expectation is affine in $s$, so the same holds throughout, with the minimum of finitely many positive endpoint margins. This line dominates $1.0200\sqrt{1-s^2}$ by concavity.

Finally $J$ is the minimum of $\langle H_s\rangle/\sqrt{1-s^2}$ for $|s|<1$, by minimizing the sum of reciprocally weighted moments. Negative scales reduce to positive ones by the scaled Fourier transform preserving the constraints. For $s\ge0.6$ let $a=\sqrt{(1+s)/(1-s)}\ge2$. The oscillator ground state in $f$ is $a^{1/4}e^{-\pi a f^2/2}$, with modulation expectation $e^{-\pi/a}$ versus zero for admissible $w$. The trace norm between their two rank-one projectors is twice the square root of the mass of $w$ orthogonal to that ground state (diagonalize on their span). It dominates this expectation difference. The normalized gap 4 gives energy at least $1+e^{-2\pi/a}\ge1+e^{-\pi}$. This covers all remaining scales.

Thus even a different orthogonalization of the thesis seed cannot give either small number as a nearest-rounded value while meeting all the stated constraints. The shorter bound is only for this comparison; the sharper interval uses the larger original certificate.
