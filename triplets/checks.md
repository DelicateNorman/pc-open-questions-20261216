# Finite tests and proof of the seed checks

## Certificate format

Use a JSON object with only one key, `labels`. Its value is a list of $d$ arrays, each containing $m$ triples of **integers**. In each triple the index order is first, second, third part, using $0,\ldots,m-1$ separately in each part. No other data are needed. [verify.py](verify.py) supports $1\le d\le m\le14$ for small instances (exponential time and memory, so dense cases may be costly). It checks the exact input types and ranges, distinctness of all triples, each label's matching condition, and projection injectivity on each pair of parts by [linearity](tests.md).

It next counts in three orientations. For each choice of possibly defective group, the other two groups must be exact. Use one as rows $i=0,\ldots,m-1$, with sets $B$ of used columns in the other exact group and $C$ of used symbols in the possibly defective one. Put $i=|B|$. The two outputs count completions with zero and one defect. Initially evaluate the empty state by:

* If $i-|C|>1$, return $(0,0)$.
* If $i=m$, return $(1,0)$ for $|C|=m$ or $(0,1)$ otherwise.
* Else sum the outputs at $(B\cup\{b\},C\cup\{c\})$ over all triples of row $i$ with $b\notin B$.

Each selection counted has a unique order by row and each branch uses a different source. The pruning is safe since $i-|C|$ cannot decrease. It is unnecessary to store which symbol is doubled. Memoization reuses completion counts; it never collapses distinct choices in the sum. The perfect count must be $d$ and each defect count zero. For dimension one the ideal test has just one selection.

## Independent enumeration

[holes.py](holes.py) omits one first path in turn. Among the remaining first paths it picks one with fewest available triples, branches over the triples through it, and removes their other two paths from further use. This enumerates every matching of size $m-1$ once (a fixed tie choice at each node suffices). It groups by the three uncovered paths and verifies that the hole triples containing any pair from a source are precisely the sources, each with count one. For each such source a partial matching is already known by removing it from its own label, so the [holes criterion](tests.md) applies.

[Six labels](six.json) use Li and Liu's seed from [1, Supplement S4.1], checked against the formula $(a,2a+s,-3a-s)$ modulo 13 for $s=0,1,2,4,5,8$. Direct counts are 6 perfect, 0 single-defect in each group. The hole enumeration gives 1,456 partial matchings over 169 different triples of holes, of which 78 are the source triples and have count one. [family.py](family.py) applies both tests to the smaller four-label seeds, checks an entire first graft of part size 14 and checks sizes through 200 for availability and label structure. The general conclusion uses [the proof](graft.md), not enumeration up to a cutoff.

For small grafts, [graft.py](graft.py) compares the obstruction count against all subsets and the three projection counts. It checks 27 interfaces at sizes 3 and 3 and five more at sizes 5 and 3. [controls.py](controls.py) checks two-label subfamilies of the counterexample, changes of order and fourteen rejections including the five-shift Latin square, an example with a repeated pair, the defective graft and malformed data.

The programs run locally without network calls. None decides unboundedness. The examples based on larger published networks are **negative** witnesses; see [the source changes](examples.md) for what is verified about them.
