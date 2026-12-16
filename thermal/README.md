# A two-rail check on thermal-loss communication

A calibration for the Physics Commons question of whether LOCC reaches the PLOB upper bound on the noisy thermal attenuator. This is an example, not a record or a solution. Run `python3 verify.py` with assertions on, Python 3.12.3 and python-flint 0.9.0. Rational arithmetic handles probabilities, Arb at 192 bits handles entropy.

## One block

Send one half of a maximally entangled qubit pair, encoded in the two optical states $|10\rangle,|01\rangle$, through two independent uses of transmissivity $t$ and bath mean $n$. Bob projects onto total photon number one without measuring the occupied rail. This specializes the multi-rail construction of [Mele, Lami and Giovannetti, Lemmas S4 and S16, Supplement IV](https://arxiv.org/pdf/2303.12867v4) and discards every other outcome.

Write $G=1+(1-t)n$, $u=t/G$. Pure loss of transmissivity $u$ followed by a quantum-limited amplifier of gain $G$ realizes the channel. If the photon survives loss, the amplifiers add no photons on acceptance, preserving the qubit. If it is lost, the single added photon is equally likely in either rail, independently of Alice. The accepted unnormalized state is
$$
G^{-3}\left[u\Phi+2(1-u)(G-1)I_4/4\right],
$$
where $\Phi$ is the original Bell projector. The trace is the acceptance probability. At $t=n=1/2$ this gives $224/625$ and the normalized Bell weights $(19,3,3,3)/28$.

**Independent check.** For thermal probabilities $p_k=n^k/(1+n)^{k+1}$, put $S_j=\sum_{k\ge0}p_k t^k k^j$, with $k^0=1$. Expanding the two beam-splitter creation operators, the amplitudes for transitions $0\to0$, $0\to1$, $1\to0$, $1\to1$ at bath input $k$ are, up to the chosen reflection convention,

$$
t^{k/2},\quad \sqrt{k(1-t)}\,t^{(k-1)/2},\quad
-\sqrt{(k+1)(1-t)}\,t^{k/2},\quad
[t-k(1-t)]t^{(k-1)/2}.
$$

The respective bath outputs are $k,k-1,k+1,k$. Squaring and summing gives four transition probabilities $p_{ij}$. Multiplying the two same-bath-output amplitudes before summing gives the preserved single-mode coherence; its square is $(tS_0-(1-t)S_1)^2/t$. Thus the two-rail population weights are $p_{11}p_{00}$ and $p_{10}p_{01}$ and their difference equals the two-rail coherence. The script sums geometric moments exactly without cutting off photon number. The 45 comparisons include zero thermal noise, the entanglement-breaking threshold and values above it.

## Three recurrence rounds

Use the Bell labels $|x,z\rangle=(I\otimes X^x Z^z)|\Phi^+\rangle$. With sorted weights $a\ge b\ge c\ge d$, assign weights $(a,d,b,c)$ to labels $(00,01,10,11)$. This permutation is local: a Pauli translates one label to zero and a conjugate pair of local Cliffords permutes the three nonzero labels. Use bilateral CNOTs, compare the measured target bits and retain the source on agreement. The surviving weights before normalization are
$$
(a^2+d^2,2ad,b^2+c^2,2bc).
$$
The independent implementation applies the gates to computational-basis amplitudes of all 16 Bell-pair products and sums both accepted outcomes.

Multiply the initial success divided by two channel uses by half the acceptance at **each** recurrence. After three rounds the number of surviving pairs per use tends to $40397057/5970737500$. Apply the one-way hashing yield $1-H_2(p)$ (Shannon entropy of the four final weights in bits), then teleport. See [Bennett et al., Table 1, §§3.2.1, 3.2.3](https://arxiv.org/pdf/quant-ph/9604024v2). At fixed depth the law of large numbers gives these yields with arbitrarily small slack: keep slightly fewer pairs than the limiting fraction, discard excess and declare failure on shortage. No branch is free.

The resulting rate is between 0.0030304 and 0.0030305 qubits/use. The [PLOB converse, Eqs. (23)–(25)](https://arxiv.org/pdf/1510.08863v9) gives $1-\frac32\log_2(3/2)$ here, between 0.1225562 and 0.1225563. Neither the gap nor the failure of any one protocol disproves equality. Three deliberately incorrect example records are rejected. This check is not a verifier for arbitrary LOCC codes.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), proposers, 50% each for supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh), Python, python-flint and mpmath. [Selected redacted research calls and output excerpts](trace.jsonl). Original text/data CC BY 4.0, original code Apache-2.0.
