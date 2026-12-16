# Uniform square plates on the cubic torus

[Question and sources](statement.md) · [Exponential upper tail by resampling pairs](bound.md) · [Research excerpts](trace.jsonl)

Rakala et al. study a fully packed lattice with three orientation weights. At equal weights every tiling has the same probability. We use the head of a positive plaquette, **not** the vertex with numerically smallest coordinates after reduction modulo the side. Thus a plate spanning coordinates $L-1,0$ starts at $L-1$ in that axis. With their notation our $M_L$ is $\omega^2/729$. It is directly the product in Mandal et al. (17), but that paper allows vacancies. We do not interchange close packing and an infinite-volume limit. In particular, at fixed volume sending the vacancy weight to zero in their (1) leaves exactly the uniform full packings: at least one such tiling exists, their weights tend to one, and all terms with a vacancy vanish.

A useful negative control is a mixture over translates and rotations of a single uniform array of horizontal plates starting at even in-plane coordinates. The two in-plane components have absolute value $1/4$, and the third is zero by cancellation. Mixing gives $\mathbb E\ell_i^2=1/24$ in **every** direction and $M_L=0$ identically. This is not uniform sampling over tilings.

## Reproducing the checks

Python 3.12.3 (standard library, assertions enabled) and GNU C++ 13, C++20 mode. Run in this directory:

~~~sh
python3 -B verify.py
python3 -B controls.py
g++ -std=c++20 -Wall -Wextra -O3 -o cover cover.cpp
./cover > hist.txt
python3 -B slices.py hist.txt
~~~

[verify.py](verify.py) checks the internal box by listing subsets of four faces, the matching partition at coarse sides 3 through 11, and the rational constants. [controls.py](controls.py) reconstructs the cell contacts from the actual covered sites. It checks all eight alignments, a configuration attaining the deterministic maximum and a zero-product control, seam flips and 72 further flips at $L=6,8,10$, and rejects six missing or overlapping covers. The flips are tests, not a sampler. Its independent accounting for the bound uses $T$, the number of edges between affected cells, in the notation of [the proof](bound.md):

$$
31B-12N-2Y=31(B-D)+9(D-2J)+2(2T-D).
$$

All three terms are nonnegative. As a separate probability check, the log moment generating function of a sealed edge is $\log[(2e^{9s}+9e^{-2s})/11]$; its value and slope vanish at zero and its second derivative is at most $121/4$ by the variance of a tilted two-point law. Summing over $m$ independent pairs and optimizing at $s=-4u/(121m)$ gives the same lower-tail exponent as in the proof.

## Exact $4^3$ benchmark

Both enumerations count labeled-site tilings, without dividing out translations. Group by the sorted absolute values of $V\ell_i$.

- [cover.cpp](cover.cpp) fills the first uncovered site and tries each possible plate covering it. For the origin only, it fixes one plate and multiplies each bin by 12. Indeed all 12 choices are related by axis permutations and reflections fixing the origin. For a reflection of axis $i$ the head parity reverses on plates spanning that axis only; the remaining head signs in that axis sum to zero by full packing. Thus the absolute components are preserved up to permutation. The site bit mask uses exactly 64 bits.
- [slices.py](slices.py) works entirely with plane subsets, without the factor of 12 or any symmetry reduction. A plate crossing a seam between layers has a domino footprint, shared by those layers. Record each seam's occupied sites and count all its domino tilings with head imbalances. Incoming and outgoing masks must be disjoint; cover their complement by horizontal squares. Count each bridging plate on its outgoing layer only. Compose two transitions with opposite signs for the height imbalance, then join two such paths in a cycle, matching masks. This counts seam fillings once since the incoming layer only needs to know the sites already covered. There are 10,750 possible seam masks, 82 horizontal masks and 20,551 ordered allowed transitions.

The 71 histogram bins agree. Exact results:

$$
Z_4=23\,441\,184,\qquad
\mathbb E M_4=\frac{9711925}{16386575302656},\qquad
\mathbb E\omega^2=\frac{786665925}{1820730589184}\quad(L=4).
$$

The small torus is not used in the probability proof, which starts at side six. The checks cannot certify a positive limit.

## Scope and attribution

On 16 December 2026 we checked arXiv, OpenAlex (including citations of the two Physical Review E articles), DataCite, GitHub and the three Commons collections. The 2026 result of He explicitly distinguishes positive attraction from the hard-plate simulations. We found no rigorous resolution for the uniform isotropic tiling measure. Indexing may be incomplete.

The physical prediction comes from the papers cited in [the question](statement.md). Commons proposers: Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), 50% each for supervision and computational resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, arguments, code, checks and writing. Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Third-party excerpts belong to their sources.
