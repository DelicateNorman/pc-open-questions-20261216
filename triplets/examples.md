# Linearity is insufficient: two published designs

These are tests of an **extra** readout condition. They do not contradict ideal rigidity as proved by Li and Liu [1]. We use zero-based indices, and retain every triple of a specified label except for three displayed deletions. [changes.py](changes.py) checks the replacements. The data links point to the commit cited in [1].

## Eight labels on 24 paths

Use the order-eight Latin example of [1, Supplement S2], from Wanless's catalogue, as encoded in the [periodic certificate](https://github.com/xliu2022/xliu2022.github.io/blob/1fa53f858121889bf3fef00c86e52ab27573a257/GHZ_supplementary_data/retained_v11/prior_v10/prior_v9/prior_v8/verification/prior_periodic_certificate.json) under `eight`. Number symbols a through h by 0 through 7. In row order the first listed transversal uses columns $(0,2,3,1,5,7,4,6)$ and symbols $(7,3,1,6,2,0,5,4)$.

Remove $(0,0,7),(1,2,3),(4,5,2)$ and insert $(0,2,2),(1,5,1),(4,0,3)$ from transversals indexed 2, 7 and 4. The rows and columns remain exact; symbol 7 is missing and 1 doubled. The script checks the change to the stated first transversal; membership of the three replacements can be read from the linked data.

## Twelve labels on 117 paths

Use [the 117-path source list](https://github.com/xliu2022/xliu2022.github.io/blob/1fa53f858121889bf3fef00c86e52ab27573a257/GHZ_supplementary_data/examples/twelve_linear_on_117.json) of [1, Supplement S5]. In this paragraph only, indices are global in $0,\ldots,116$. In matching index 5 remove
$$
 (0,60,96),\quad (3,40,87),\quad (31,70,107)
$$
and add
$$
 (0,70,87),\quad (3,60,107),\quad (31,40,99)
$$
from indices $10,8,9$ respectively. The last group loses 96 and doubles 99. The script reconstructs the full list from Eq. (S4.2): use periods 13 and 3, slope 2, $\delta=\beta=1$, shifts $0,1,2,4,5,8$ and codes $7,6,4,5,1,3$, least significant bit first. We verified agreement of the 468 triples with the pinned source list.

Both changes keep the number of emitting sources fixed. A single reassignment from the doubled to the missing path would produce an all-ones reported occupancy.
