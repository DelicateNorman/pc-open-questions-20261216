# Atomic binding against a conducting plate

[Statement and references](statement.md). The question specializes Anapolitanos, Badalyan and Hundertmark's condition to a neutral atom and a perfect conductor. The following bounds are supplied for review; no priority claim is made. The general fixed-threshold problem remains open in our investigation.

## Normalization

Writing the coordinate in [1] as $x=2y$ scales its $-\Delta_x$ Coulomb Hamiltonian to half of the atomic-unit Hamiltonian in the statement, by unitary dilation. Thus $-1/64$ per electron at the plate in [1] is $-1/32$ here. Independently, the half-line Dirichlet operator $-\tfrac12 d^2/dz^2-1/(4z)$ is the radial hydrogen operator of charge $1/4$ in the zero-angular-momentum sector. Its nodeless eigenfunction $z e^{-z/4}$ has eigenvalue $-1/32$. Tangential kinetic energy has bottom zero. For several electrons, the repulsion in each pair dominates the attraction to the other electron's image because the reflected distance is greater. Separated tangential translates of compact approximations, antisymmetrized on disjoint supports, give the reverse threshold bound. See [1, Lemma 2.2].

## Proofs and limitations

- [Insertion](insertion.md) bounds the energy cost due to occupied orbitals by an integrated removal form. [Shell argument](shell.md) chooses the spatial scale from the density of an actual ionic ground state. It proves an explicit bound on **each** addition step; no convexity in electron number is assumed. Summing the estimates proves the desired strict gap whenever $k^3\ge216Z$ and slightly beyond. The final bounded-$k$ reduction invokes the reported asymptotic theorem [4]; the explicit estimate itself does not use that theorem.
- [Lithium](lithium.md) uses a one-determinant neutral upper bound and a correlated singlet Temple lower bound for the ion. The difference in these directions suffices. The bound is deliberately coarse; the first gap exceeds $0.035$ hartree. The two other gaps use the hydrogenic level and vacuum energy.
- At fixed $k$, the shell estimate degenerates as $Z$ grows. In particular neither the existence of a positive universal first-ionization bound [3] nor the large-removal asymptotic [4] gives the number required here by itself. The finite verification scripts do not check those papers or establish the general conjecture.

## Reproduction

From this directory use Python 3.12.3 with SymPy 1.14.0 and python-flint 0.9.0 (versions tested).

~~~sh
python -B verify.py 216 36
python -B shell_check.py
python -B signs.py
python -B neutral.py
python -B ion.py
python -B replay.py
~~~

- [verify.py](verify.py) checks the shell constants by rational arithmetic. With positive integers $Z,k$ it also tests the slightly stronger sufficient condition $((k+1)(2k+1))^3\ge72^3 Z^2$ from the exact sum. For example $216,36$ passes; $216,35$ does not. Failure means the estimate is insufficient. The test without arguments checks just the coefficients, including rejection of two inadequate constants.
- [shell_check.py](shell_check.py) integrates the two shell and momentum profiles, reevaluates the worst-case substitution in 186-bit ball arithmetic and compares all 180,300 integer cases through $Z=600$ with direct summation. It checks both sides of the sample cutoff and rejects five invalid inputs.
- [signs.py](signs.py) constructs the exterior-algebra matrices on three sites with two spin states. It checks the addition/removal commutator identity before taking the eigenstate expectation, on a complex test vector in each of five sectors. Reversing the sign or suppressing exchange fails. This is a finite algebra control, not a continuum argument.
- [neutral.py](neutral.py) and [ion.py](ion.py) implement the exponential and angular moments. [replay.py](replay.py) computes the neutral energy via radial potentials and bounds the ionic spectral polynomial via positive series with a tail estimate and 192-bit arithmetic. Only rational trial coefficients are used; no floating-point optimization output is needed to certify the inequalities.

[Timestamped research excerpts](trace.jsonl) give selected source and verification outputs, with actions described in words.
