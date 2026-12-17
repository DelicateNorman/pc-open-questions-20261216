# Stronger comparison in spin one half

For partitions with at most two rows the corresponding spin is $S=(\lambda_1-\lambda_2)/2$ (pad with zero). Dominance means larger spin. Suppose graphs on $p$ and $q$ sites each obey the comparison in these sectors with loss at most $K\ge1$. Add every edge between the groups at the same rate $w\ge0$. Then **the same loss works**, without increasing it to $3/2$.

By Schur–Weyl duality and the spin addition rule, the lowest energy at spin $S$ is the minimum over allowed subsystem spins $a,b$, $|a-b|\le S\le a+b$ in unit steps, of
$$
 E_a(G_1)+E_b(G_2)+w[pq/2+a(a+1)+b(b+1)-S(S+1)].
$$
Indeed $I-P_{ij}=I/2-2\mathbf S_i\cdot\mathbf S_j$, so the cross term follows by squaring the total spin (compare Mendonça [5, Eq. (17)]). Each subsystem Hamiltonian acts on the multiplicity space and is the identity on its spin factor in the tensor-product sense. Keep **all** allowed subsystem spins, not only the fully symmetric ones.

Fix a minimizing pair for spin $S$ and raise to $S'\ge S$. If $S'\le a+b$, keep the two spins: the cross term only decreases. Otherwise increase the two spins to $a'\ge a,b'\ge b$ with $a'+b'=S'$. This is possible in integer steps since the capacities $p/2-a$ and $q/2-b$ are nonnegative integers with sufficient sum. The new cross coefficient is $pq/2-2a'b'\le pq/2-2ab$, which is no larger than the old one. Each internal term increases by at most the allowed factor, and the cross term is nonnegative. Taking the minimum proves the assertion.

Starting with single sites gives ordinary ordering ($K=1$) on all graphs built by this weighted binary joining rule, including zero-rate joins. This does not assume that all edges emanating from a vertex have the same rate. For comparison, the six-cycle has lowest energies $5-\sqrt{13}$ at spin zero and $(7-\sqrt{17})/2$ at spin one [6, with energies doubled here], so the unrestricted ordering with $K=1$ fails.
