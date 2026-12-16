# Winding sectors of superposed torus dimers

[Pylyavskyy, Conjecture 1.3](https://arxiv.org/pdf/2612.21013v1) asks whether every fixed-overlay winding enumerator on a line is a nonnegative integer polynomial in the elementary symmetric functions. Theorem 1.2 proves Schur positivity. Proposition 4.1 treats two colors: all essential alternating cycles in a double dimer are parallel up to orientation. On their line the independent switches give a monomial in $e_1,e_2$ times a power of two. A transverse line can only retain decompositions with both heights at the same intersection. For [annular graphs, Theorems 1.5–1.6](https://arxiv.org/pdf/2611.29860v2), the result holds through four colors. An annular argument cannot simply ignore the second torus winding.

## Check a proposed example

Python 3.12.3, standard library. Run from this directory:

```sh
python3 -B verify.py cube.json
python3 -B crosscheck.py
```

Replace [cube.json](cube.json) with another instance. Output keys $(b_1,\ldots,b_r)$ denote $\prod_j e_j^{b_j}$. A negative printed coefficient for a valid map would be a candidate disproof, to be independently replayed. An empty dictionary is the zero polynomial. A validation error or exhausted resources give no verdict.

* **black**, **white**: one list per vertex giving the cyclic order of its incident edge IDs, using a common surface orientation. Each ID from 0 to $E-1$ must occur once per side. Parallel edges have distinct IDs.
* **lift**: an integer pair for each edge in ID order, its signed seam crossings from black to white. **origin** and **direction** specify a line in the coordinates of raw matching sums, with a primitive direction. To use relative homology with reference $M_0$, subtract the raw sum for $M_0$ from both each height and the origin. This does not change any exponent.
* **multiplicity**: nonnegative integer per edge. The sum at every vertex must be the same positive integer $r$. Such a bipartite overlay decomposes by successively removing perfect matchings (Hall's condition follows by counting incident edges). Whether a decomposition survives the line restriction is a separate question.

### Why the tests suffice for this input class

1. The two rotation lists define an orientable ribbon graph. The checker requires connectivity. A face step crosses an edge and takes the cyclic successor at the other end. Capping the resulting boundary circles gives a closed connected orientable surface. $V-E+F=0$ tests for a torus.
2. Signed lifts sum to zero around each face, hence define a map from integral first homology to $\mathbb Z^2$. Integrate along a spanning tree from a root and subtract the resulting vertex differences from every edge lift. The surviving vectors generate the image: they are periods on fundamental cycles. The gcd of all two-row determinants must be one, which by Smith normal form means the image is the whole lattice. The domain is free of rank two, so this is an isomorphism. A basis reversal simply changes coordinates.
3. Enumerate one incident edge per black vertex with no repeated white endpoint. Determine the first occupied height from **all** matchings on the line, not just those using edges present in the overlay. Recursively choose one allowed matching per color and subtract one from its edge counts without a multiplicity factor. A zero remainder counts one ordered tuple.
4. The lexicographically leading exponent of a symmetric polynomial is weakly decreasing, say $\lambda$. Put $\lambda_{r+1}=0$. The product $\prod_{j=1}^r e_j^{\lambda_j-\lambda_{j+1}}$ has this leading monomial with coefficient one. Subtract the exact leading coefficient times that product and continue. This triangular procedure works with negative integers as well. The routine expands every term; it is intended for small instances.

The checker supports connected cellular embeddings encoded by rotations. It is not a checker for all possible proofs, disconnected graphs or a prescribed noncellular embedding.

## Independent checks and attempted failures

**Cube.** Reconstructing [Fig. 2](https://arxiv.org/pdf/2612.21013v1), take two rows of four vertices. IDs 0–3 are the bottom horizontal edges in order starting at the left end, 4–7 the top ones. Each row closes across the seam. IDs 8–11 are rungs from left to right, the two outer ones crossing the other seam. The lower left vertex is black. Horizontal seam contributions on 3 and 7 are $-1,+1$; vertical ones on 8 and 11 are $-1,+1$.

Among nine perfect matchings, five have raw sum zero and four give the four unit coordinate vectors with either sign. With all edges used once, the horizontal line at zero admits 18 of the 24 ordered colorings: 12 copies of exponent $(1,1,1)$ and one of each permutation of $(2,1,0)$. Hence $F=e_1e_2+9e_3$.

[The independent script](crosscheck.py) builds the graph from its abstract cube geometry. Instead of a matching search rooted at black vertices, it filters all four-edge subsets. It then takes unrestricted Cartesian powers and groups by overlay, enforcing the line for each member. For one through five colors, on $y=0$, $x=0$ and $x+y=1$ (directions $(1,0),(0,1),(1,-1)$), the two routes agree for all 4,113 overlay-line pairs, including 1,138 with nonzero enumerator. There are 151 distinct nonzero polynomials. For each it checks the expansion on $\{0,1,2\}^r$ using an independent recurrence for the elementary functions. Each side has individual variable degrees at most two (checked on the output via the total number of elementary factors), so the grid verifies the identity exactly.

**Honeycomb.** Use black and white vertices in cells $(i,j)\bmod(3,4)$. Each black site connects to white sites in its own cell and one step east or north. Take the same-cell matching as reference. The slice with one vertical winding gives $3+48t+30t^2$, as in [1, Fig. 1]. With each edge used once and three colors, we get

$$
F=6e_2^2+72e_1e_3,\qquad F(1,1,1)=270.
$$

A second enumeration directly assigns the six color permutations at each black site subject to distinct colors at each white site. It computes the two windings by dividing each color's total east and north steps by three and four respectively: the summed endpoint differences in the base cell coordinates cancel for a perfect matching. Its ordinary monomial counts match, and the elementary expansion passes the same grid test.

**Controls.** A synthetic $s_{(2,1)}$ gives $e_1e_2-e_3$ as required. This tests sign handling and is not a proposed dimer polynomial. The program also rejects nine malformed maps or overlays, including nonprimitive periods, a nonzero facial sum, wrong genus and disconnected rotations. An empty slice gives zero. Tripling a single central cube matching still gives $e_3$ because the first occupied height is computed before restricting multiplicities.

We also changed coordinates in the cube example. Reflecting the first coordinate and reversing the line direction gives the same result, as does replacing every lift $(x,y)$ by $(2x+y+4,x+y-3)$ and using origin $(16,-12)$ with direction $(2,1)$.

## Status and credits

Screened Commons, public GitHub issues and repositories, arXiv, OpenAlex and DataCite on 16 December 2026, including the toric and cylindrical papers above and searches on the interval-product conjecture. No matching solution located; finite checks and searches cannot prove the conjecture or establish that no proof exists.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), Commons proposers, 50% each for supervision and computational resources. The conjecture is due to Pavlo Pylyavskyy. OpenAI Codex (gpt-6.3-astra xhigh) assisted with research, formulation, calculations, code and writing. [Selected research excerpts](trace.jsonl). Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Third-party excerpts remain attributed to their sources.
