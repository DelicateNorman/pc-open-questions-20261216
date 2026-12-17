# Exact crossover bounds

For $x=c=1$ in [the chain pressure](pressure.md), the following bounds avoid inferring a limit by curve fitting:
$$
 0.769<F(1,1)<0.773 .
$$
Use $R=12$, $K=K_R(1,1)$. In a long open chain tile the **bonds** into groups of $R-1$ consecutive bonds so neighboring groups share one endpoint site. Give each block
$$
 H=K-(X_1+X_R)/2 .
$$
The sum gives the full operator except for two outside half-fields of total norm at most one, on lengths $1+m(R-1)$. By the Rayleigh bound, $F(1,1)\le\lambda_{\max}(H)/(2(R-1))$. For any strictly positive vector $z$ this is at most
$$
 \frac{1}{4(R-1)}\max_i\frac{(2Hz)_i}{z_i}
$$
by nonnegativity of the matrix and the maximum row sum after diagonal similarity.

For the lower bound tile **sites** into disjoint groups of length $R$ and take a product of identical normalized real trial vectors $p$. Each connecting bond has expectation
$\langle X_R\rangle_p\langle X_1\rangle_p/2$:
the two one-site off-diagonal entries of a real reduced density matrix coincide and each equals half its flip expectation. Thus
$$
 F(1,1)\ge
 \frac{\langle K\rangle_p+\langle X_R\rangle_p\langle X_1\rangle_p/2}{2R}.
$$
This expression only uses rational operations on the entries of an **unnormalized** integer vector since expectations divide by its squared norm.

[bounds.py](bounds.py) generates integer witnesses by rescaled iteration and checks the strict targets by exact fractions. The iteration need not converge. [recheck.py](recheck.py) instead flips alternate bits, uses nearest-neighbor hopping on tensor slices, starts from the all-ones tensor, and takes unrounded integer powers for 65 steps. It checks 4096 strict upper inequalities by cross multiplication and checks the product trial independently. Both constructions use enhanced endpoint fields to find the trial vector only; its bulk energy is always evaluated with $K$. Rejection of a stricter target only tests the witness and is not evidence against that target.
