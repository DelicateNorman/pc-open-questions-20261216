# Exact correction of seven lost photons in two modes

Physics Commons literature proposal, 16 December 2026. The minimum for one logical qubit is not decided here. We supply an independent upper-endpoint calculation and a restricted, exact candidate checker.

## Common equations

Use unnormalized amplitudes $\sqrt{\binom Nw}f_w$ and $\sqrt{\binom Nw}g_w$ on $|N-w,w\rangle$. Removing $t-i$ photons from mode one and $i$ from mode two leaves the coefficient at remaining weight $h$ equal to

$$
\sqrt{\binom{N}{h+i}\frac{(N-h-i)!}{(N-t-h)!}\frac{(h+i)!}{h!}}f_{h+i}
=\sqrt{\frac{N!}{(N-t)!}\binom{N-t}{h}}f_{h+i}.
$$

Different total losses land in orthogonal subspaces. For each fixed order, the cross overlaps must vanish and the two diagonal overlaps divided by their respective initial squared norms must agree for every **ordered** pair of splits. This is exact correction for the specified error span, not correction of the unbounded tail of a physical channel. The equal-loss-rate no-jump factor on the fixed-number input contributes only scalars for each monomial.

## Upper endpoint: existence, not rounded amplitudes

Run `python3 verify.py` with python-flint 0.9.0 (tested on Python 3.12.3 with assertions enabled). The parameters come from [Short, §10, Proposition 10.1](https://github.com/sevenevesai/SymmetricCodes/blob/4f27deb94ac2210f546a69379b8e2af6c063a537/pi-six-bound/paper/main.pdf), [DOI](https://doi.org/10.5281/zenodo.25184729), CC BY 4.0. We reconstructed the five real columns by a generating-function recurrence, with complex parameters encoded by nine real coordinates. The word supports lie at weights 0 and 1 modulo 4, respectively; reversal of the weights preserves the norm.

Unlike a test of the centre alone, this uses an exact existence argument. Build real quadratic matrices for all orders zero through seven by taking real and imaginary parts of both overlap conditions and symmetrizing. The 816 rows have cumulative ranks 0, 1, 1, 2, 3, 5, 6, 8. Rational row reduction gives an eight-equation basis $F$; the first coordinate stays fixed. At the supplied centre $v$, the Jacobian $J$ in the other coordinates is invertible. If $A_i$ denotes the symmetric matrix representing $(J^{-1}F)_i$, the checks give

$$
\|J^{-1}F(v)\|_\infty<9/25,\qquad
2\max_i\sum_{j,k=1}^8 |(A_i)_{jk}|<10^{-10}.
$$

Thus the map on the eight free coordinates subtracting $J^{-1}F$ has derivative zero at the centre and infinity-norm Lipschitz constant below $10^{-10}$ on the unit box about it. It maps that box into itself. Its fixed point satisfies all 816 equations, and a real component of the first word stays nonzero on the box by the triangle inequality. An order-eight equation cannot vanish anywhere in the box by the exact quadratic Taylor bound. A flipped sign in the imaginary coordinates fails the centre test. The centre is **not** itself asserted to be the code.

## Lower endpoint: replay of the source certificates

We used [Short's pinned release](https://github.com/sevenevesai/SymmetricCodes/tree/4f27deb94ac2210f546a69379b8e2af6c063a537), not the earlier numerical construction as evidence of exactness. From its repository root the author's corresponding checks are:

```sh
python3 -BS pi-eight-bound/replay.py 0 43 44 45 46
python3 -BS pi-eight-bound/fortynine.py
python3 -BS pi-eight-bound/challenge.py
python3 -B pi-eight-bound/interval.py 0 43 44
```

For 45 and 46 we ran the same integer checks with the final independent spin blocks distributed to workers after the common input checks and detection construction. All 89 and 91 blocks respectively passed. The scalar and three-copy checks through 44 also passed, as did the separate interval implementation through 44 and the author's 16 rejection controls. Below eight a full loss is among the required errors and its products span all matrix units. We rely on Short's representation-theoretic reduction for the lower exclusions; rerunning its finite certificates is not an independent proof of that reduction.

## Testing a proposed code

Run `python3 candidate.py` for controls or `python3 candidate.py example.json` for a proposed 47- or 48-photon code. Use a JSON object with integer field `N` and `words` containing two lists. Each list has at most one entry per occupied weight: `[w,x,y,s]` means the Fock coefficient $(x+iy)\sqrt{s}$, **without** an extra binomial factor. Each integer is limited to 512 bits in magnitude, $s>0$ and $x,y$ are not both zero. Independent common rescalings of the two orthogonal words are immaterial. Example of an input that **must fail**:

```json
{"N":47,"words":[[[0,1,0,1]],[[47,1,0,1]]]}
```

The program constructs the unnormalized loss outputs directly. Products of radicals are grouped by rational square class: $\sqrt r/\sqrt k$ is rational iff $rk$ is a square, and the distinct squarefree radical representatives are linearly independent over the rationals (the sign characters in the multiquadratic field are distinct). It cross-multiplies by the exact norms. The restricted format is only a sufficient witness language. Failure is no obstruction to other amplitudes, and this checker does not cover general algebraic numbers or interval proofs.

Controls include the length-64 spaced binomial construction and a logical basis change of it. Indeed the weights $8j$ have alternating even/odd binomial mass $\binom8j$; the eighth finite difference annihilates every degree-seven polynomial and the spacing prevents off-diagonal overlaps. Reducing the spacing to six at length 48 preserves those diagonal moments but creates a cross term at order six. Eight invalid inputs were rejected. On the 48- and 64-photon examples repeated annihilation at 100 decimal digits gave the same 816 zero/nonzero judgments as the radical arithmetic.

[Selected dated checks](trace.jsonl). Proposers: Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh), Python, python-flint and mpmath. Our original text and data are CC BY 4.0, original code Apache-2.0. The pinned papers, numerical inputs and third-party implementations are credited to their authors.
