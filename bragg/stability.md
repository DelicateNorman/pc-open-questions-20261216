# Zero-temperature stability via random interval splitting

We submit this argument for review for the **specific rotation and interactions** in the [question](statement.md). It concerns the zero-temperature questions in [2–5], not a proof of order at positive temperature.

Write $\rho=(\sqrt2-1)/2$, so $1/5<\rho<5/24$. An occupied pair at positive distance $r$ is penalized when $\|r\rho\|_{\mathbb R/\mathbb Z}\ge\rho$. This includes 1, 2, 3 but excludes 4 and 5. Let $Z$ count all-empty five-site windows, and $P_r$ count penalized pairs with left endpoint specified and separation $r$. Use
$$
 E_\alpha=Z+\sum_{r\ge1}r^{-\alpha}P_r .
$$
For a shift-invariant law take all counts per site in expectation. For a finite change of a zero-energy configuration take total counts on the line, including interactions crossing the changed region.

**Claim.** For $1<\alpha\le2$ the absolute particle excess $|D|$ satisfies
$$
 |D|\le3125 E_\alpha .
$$
For invariant laws $D=\mathbb E X_0-\rho$. For finite changes it is the signed number added. In particular adding an energy $-\mu$ per particle with $|\mu|<1/3125$ preserves the ground state. We also discuss arbitrary small fixed-range perturbations and prove instability for a particle reward at $\alpha>2$.

## Local phase increments

At each integer $i$ let $t_i$ be the last occupied site in $[i-4,i]$. If there is none, call the site invalid and put $t_i=i$. Write $a_i=i-t_i$. For $i<j$ put
$$
 g=t_j-t_i=(j-i)+a_i-a_j,\qquad
 d_{ij}=\rho g-\operatorname{nint}(\rho g),
$$
where nearest integer has no tie. The $t_i$ are nondecreasing: after an empty window, the next representative must be the next site. Mark a pair $(i,j)$ bad if either site is invalid or the two representatives are distinct and form a penalized pair. Write its indicator as $B_{ij}$.

For neighbors $0\le g\le5$. We have
$$
 \left|d_{i,i+1}-\rho(1+a_i-a_{i+1})+X_{i+1}\right|\le B_{i,i+1}.
$$
Indeed rounding gives 0 or 1. For good endpoints and a good pair, either the representative stays put and $X_{i+1}=0$, or an occupied site advances it by 4 or 5, rounding to 1.

For $i<j<k$ the carry $d_{ij}+d_{jk}-d_{ik}$ is an integer of magnitude at most one. It is zero when all three pairs are good since all three absolute increments are then below $\rho<1/3$. Thus its magnitude is bounded by the sum of the three bad indicators.

## Why inverse squares suffice

Recursively split an integer interval $[0,n]$ into two at a uniformly chosen interior point, continuing until unit edges. Equivalently give internal points independent uniform priorities on $[0,1]$ and always split first at the lowest remaining priority in the interval. Telescoping the triangle carries expresses
$$
 \sum_{i=0}^{n-1}d_{i,i+1}-d_{0n}
$$
as their sum. Every interval edge is used in at most two triangles, once as parent and once as child. For $[i,j]$ of length $r=j-i\ge1$ to arise, its endpoints other than 0 or $n$ must precede all $r-1$ interior points in priority. This is also sufficient. Its probability is $2/(r(r+1))$ for two internal endpoints, $1/r$ if exactly one is internal, and one for the root.

For invariant laws let $b_r=\mathbb E B_{0r}$. Take expectations, divide by $n$ and send $n\to\infty$. The parent increment is bounded, and the boundary edges cost at most $O(\log n)/n$ after normalization. Therefore
$$
 |\mathbb E d_{01}|\le4\sum_{r\ge1} b_r/r^2,\qquad
 |D|\le5\sum_{r\ge1} b_r/r^2
$$
by the adjacent formula and stationarity of $a_i$.

For a finite change, now put $b_r=\sum_i B_{i,i+r}$ in the modified configuration. Compare the two telescoping identities on $[-n,n]$ around the fixed change. In the reference configuration there are no bad pairs or carries. Root increments and endpoint offsets agree for large $n$. A bad pair must meet the fixed finite set of sites where the five-site input changed. Consequently the two sets of edges incident to the boundary have expected cost $O(1/n)$, since at most a fixed number of them can be bad and their lengths grow like $n$. The interior edges cost at most $4\sum b_r/r^2$. Applying the adjacent estimate to the change of the sum gives the same second inequality for the total particle excess, without normalization.

Finally
$$
 b_r\le 2Z+\sum_{0\le a,b\le4} P_{r+a-b},
$$
with $P_\ell=0$ for $\ell\le0$. Indeed if the endpoints are valid their offsets determine the sampled pair. Both invariant expectation and total counts permit translating its left endpoint. For each fixed offset pair, $\ell=r+a-b>0$ satisfies $\ell\le5r$ and is distinct for different $r$. Thus
$$
 \sum b_r/r^2\le4Z+625\sum_{\ell\ge1}P_\ell/\ell^2
 \le625 E_\alpha.
$$
This proves the claim.

## Extension to any fixed interaction range

A zero-energy reference is the coding
$$
 X_j(u)=\mathbf 1_{[0,\rho)}(u+j\rho\bmod1).
$$
Two hits have mutual circular distance less than $\rho$. Any five successive phases hit the arc: the circular gaps of $0,\rho,2\rho,3\rho,4\rho$ have maximum $\rho$. The same zero costs hold on the shift closure.

For a window of length $w$, add four sites at either end. If that padded interval has no internal violation, the central word occurs in a coding. Indeed all occupied phases $j\rho$ lie in a single arc of length less than $\rho$: lift about any one of them to $(-\rho,\rho)$, where a span at least $\rho$ would be forbidden since $2\rho<1-\rho$. Choose a translated half-open coding arc containing them. Every empty central site is flanked by occupied sites with gap at most five, by the rule on five zeros. It cannot be an extra hit since two coding hits are separated by at least four sites. This also shows that the zero-energy configurations are exactly the shift closure. The invariant measure there is unique: the frequencies of each length-$w$ cylinder are the lengths of the corresponding phase sets by uniform equidistribution of irrational rotations. The convergence is uniform in the starting phase (approximate interval indicators from above and below by continuous functions, then trigonometric polynomials), hence passes to the closure.

Every function $F$ on length-$w$ words agrees on legal words with an affine function $c+\sum_{j=0}^{w-1}u_j X_j$. Indeed the $w+1$ breakpoints on the phase circle are $-j\rho$ and $(1-j)\rho$ for the indicated $j$. The $w$ indicators have jump vectors given by differences of successive unit vectors along a path through the breakpoints. They span all zero-sum jumps, and the constant supplies the remaining dimension. All functions use the same right-continuous convention.

The affine part changes in expectation or in total by $(\sum u_j)D$. Any nonzero residual needs a padded violation, so its change is bounded by its sup norm times $(w+8)^3 E_\alpha$: an internal violation costs at least $(w+8)^{-2}$ and occurs in at most $w+8$ translates. Thus every fixed-range perturbing term changes by at most a constant times $E_\alpha$. Applying this to the finite list of word indicators gives stability for sufficiently small perturbations of all their coefficients. For energy densities of arbitrary bi-infinite sequences the comparison follows by taking limits of spatial empirical measures along subsequences, truncating interactions first and using summability to bound the remaining tails. No threshold uniform in $w$ is claimed.

## Faster decay: a competing rotation

For $\alpha>2$ increase the coding density from $\rho$ to an irrational $\rho+\varepsilon<1/4$, changing both the rotation and the arc length. Five zeros remain impossible. At a penalized distance $r$ the pair frequency in the trial law is
$$
 \big(\rho+\varepsilon-\|r(\rho+\varepsilon)\|_{\mathbb R/\mathbb Z}\big)_+ .
$$
It is at most $(1+r)\varepsilon$ by Lipschitz continuity. For each fixed penalized $r$ it is eventually zero: equality $\|r\rho\|=\rho$ occurs only at $r=1$, which still has zero frequency. Since $\sum(1+r)r^{-\alpha}$ converges, the cost is $o(\varepsilon)$. Any positive particle reward therefore beats the reference at sufficiently small $\varepsilon$. This also gives an improving finite change by replacing a long interval with the trial coding: boundary costs per site vanish by summability (truncate at fixed range first). The argument does not apply at $\alpha=2$.
