# The sign of finite-size corrections to QAOA on a pure spin glass

We use the conventions of [Khan, Boulebnane, Larson and Shaydulin (KBLS), §IV A](https://arxiv.org/pdf/2612.19258v1), including the ordered tuples with repetitions and maximization. See the [problem statement](statement.md).

**Partial theorem submitted for review.** At depth one, for every integer $q\ge2$ and every global infinite-size maximizer, the coefficient of $1/n$ in the disorder-averaged energy density is strictly negative. For $2\le q\le32$ we additionally verify, by two interval methods, that the finite-size density is strictly below its thermodynamic limit for **every** integer $n\ge1$. These statements do not establish the full conjecture.

With Python 3.12.3 and python-flint 0.9.0, assertions enabled, run from this directory:

~~~sh
python3 -B verify.py
python3 -B partitions.py
python3 -B controls.py
~~~

## 1. Depth-one energy

Write $\theta=2\beta$, $s=\sin\theta$, $c=\cos\theta$, and for now take $\gamma>0$. Put $t=4\gamma^2$, $a=e^{-t/2}$, $z=c+ias$. For $w=1/n$, define

$$
E_d(w)=\exp\left[-\frac{t}{4qw}(1-(1-2dw)^q)\right],\quad E_d(0)=a^d,
$$

$$
F_j(w)=\sum_{\substack{1\le d\le j\\d\ {\rm odd}}}
\binom jd c^{j-d}s^d(-1)^{(d-1)/2} E_d(w).
$$

Let $P_{q,j}(1/n)$ be the probability of exactly $j$ odd occupancies after $q$ independent uniform site choices. Starting from $P_{0,0}=1$, each new choice takes $j$ to $j-1$ with probability $jw$ and to $j+1$ with probability $1-jw$. This defines polynomials in $w$. Then

$$
v(w)=\frac{\sqrt t}{q}\sum_j P_{q,j}(w)F_j(w),\qquad
v_n=v(1/n),\qquad v_\infty=v(0)=\frac{\sqrt t}{q}\Im z^q .
$$

Here is a derivation of KBLS (56)–(57) in this normalization. Use the Gaussian path sum in §5 below, with the output spin fixed to $+1$. The insertion of the $q$th power of the bra-to-output overlap chooses $q$ independent sites. Only the sites chosen an odd number of times carry a bra-spin multiplier. At an unmarked site the two unequal bra/ket assignments cancel and the two equal assignments contribute 1. At a marked site the equal assignments contribute $c$, the unequal ones $-is$. With $d$ disagreements the Gaussian attenuation is $E_d$, since the bra-to-ket overlap is $1-2d/n$. The ket insertion is the conjugate. The factor $i\gamma/q$ on the difference gives the claimed sign and prefactor. At $w=0$ all choices are distinct. Since $(1-(1-2dw)^q)/w$ has a removable singularity, this extension is analytic at zero for each fixed $q$ and schedule.

## 2. Global optimization at depth one

The preceding sum changes sign under $\gamma\mapsto-\gamma$ (restore $2\gamma$ for $\sqrt t$), or under $s\mapsto-s$. Changing the sign of $c$ multiplies it by $(-1)^{q-1}$, because $j$ has the parity of $q$ and $d$ is odd. These symmetries are the same for finite and infinite size. Thus maximize the absolute thermodynamic value with $0\le\theta\le\pi/2$ and positive $\gamma$, and then restore the maximizing sign. A maximum exists: the energy vanishes uniformly as $\gamma\to0$ and as $\gamma\to\infty$ (each imaginary term contains $a$), and positive values occur.

For fixed $t>0$, put $\phi=\arg z\in[0,\pi/2]$. The objective up to its prefactor is

$$
|\sin(q\phi)|\,[1+(e^t-1)\sin^2\phi]^{-q/2}.
$$

The envelope decreases strictly. Folding any later lobe back to $\arcsin|\sin(q\phi)|/q$ preserves the sine magnitude and improves the envelope at nonzero values. The maximum is interior to $0<q\phi<\pi/2$, since the derivative is negative at its right endpoint. Thus $\Im z^q>0$ for the maximizing representative.

Set $x=\tan\phi$, $y=\tan((q-1)\phi)$. Differentiating in $\theta$ gives $s\,\Im z^{q-1}=ac\,\Re z^{q-1}$, so $y=ac/s$, $x=as/c$, and $\Im z^q=(a/s)\Re z^{q-1}$. Differentiating in $t$ at fixed $\theta$ then gives $qt s^2=1$. Hence

$$
xy=e^{-t},\qquad t=\frac{1+y/x}{q},\qquad
\log(xy)+\frac{1+y/x}{q}=0 .
$$

The last function increases strictly from $-\infty$ to a positive value. Indeed $\log(xy)$ increases, and $y/x$ is nondecreasing because $\sin(2(q-1)\phi)\le(q-1)\sin(2\phi)$ in the specified interval (differentiate the log ratio). At $q\phi=\pi/2$, $xy=1$. Thus there is only one maximizing representative. Any sign changes taking it to another positive maximum leave the entire finite-size formula unchanged.

## 3. The leading correction for all orders

Let $c_1=v'(0)$ in the $w$ variable. To first order $P_{q,q}=1-\binom q2w+O(w^2)$ and $P_{q,q-2}=\binom q2w+O(w^2)$, with all other terms $O(w^2)$, by counting one repeated pair. Also $E'_d(0)=a^d t(q-1)d^2/2$. Writing $R=\Im z^{q-2}/\Im z^q$, we get at the maximizing angles

$$
\frac{c_1}{v_\infty}=\binom q2\left[
R-1+t\left(s^2-(q-1)a^2s^2 R\right)
\right].
$$

In fact the binomial sum weighted by $d^2=d+d(d-1)$ comes from the imaginary part of $qias z^{q-1}-q(q-1)a^2s^2 z^{q-2}$. The first term uses $as\Re z^{q-1}/\Im z^q=s^2$. Dividing $z^{q-1}$ by $z$ and applying §2 gives $R=(c^2-s^2)/|z|^2$. Substituting $t s^2=1/q$ now yields

$$
\frac{c_1}{v_\infty}=\binom q2\frac{s^2}{|z|^2}
\left[\left(t-\frac1q\right)(1-(q-1)a^2)-1\right].
$$

Put $u=(q-1)\phi$. Since $y/(1+y^2)=\sin u\cos u<u\le(q-1)x$, we have $y(1-(q-1)xy)<(q-1)x$. Using $a^2=xy$ and $t-1/q=y/(qx)$ shows that the square bracket is less than $-1/q$. This proves strict negativity for **every $q\ge2$**, hence the inequality at sufficiently large $n$ for each such $q$. It does not control the higher coefficients, whose signs need not agree.

As a check, $q=2$ gives $t=1$, $s^2=1/2$, $v_n/v_\infty=(1-1/n)e^{1/(2n)}$ and $c_1/v_\infty=-1/2$ as in KBLS §III C. The values for $q=2,\ldots,8$ reproduce the first row of their Table III at the displayed precision.

## 4. Two certificates covering every size at orders 2 to 32

Both checks use outward-rounded balls (Arb). No sign test uses a tolerance. They check each of $1\le n<q$ separately and cover the **continuous** range $0<w\le1/q$ for the rest, so no extrapolation from a size cutoff is needed. The second method uses different angle variables, counting, near-zero bounds and subdivision, but shares the interval library and the depth-one identity.

**Occupancy walk.** [verify.py](verify.py) brackets $2q\phi/\pi$ by 112 bisections at 208 bits using the monotone equation of §2. It then uses the probability recursion of §1, capping occupancies at $n$ only when $n<q$ is a fixed integer. On a subinterval away from zero it compares an upper enclosure of $v(w)$ with a lower enclosure of $v_\infty$. On the interval starting at zero it instead proves $v'(w)<0$ throughout, differentiating the probability recursion and the geometric sum

$$
\log E_d(w)=-\frac{td}{2q}\sum_{r=0}^{q-1}(1-2dw)^r.
$$

This last test also recovers the derivative at zero independently of the simplified formula in §3. The run used 496 individual sizes and 24,001 terminal intervals. The recursion fails explicitly if the subdivision limit is reached without a certificate.

**Set partitions.** [partitions.py](partitions.py) instead brackets $t$ at 256 bits. For $q=2$ use $t=1$. Otherwise solve

$$
(q-1)\arctan(a/\sqrt{qt-1})=\arctan(a\sqrt{qt-1})
$$

with opposite endpoint signs verified in $[1,q]$ and 140 bisections. Indeed any root there gives $\phi=\arctan(a/\sqrt{qt-1})$ and $y=a\sqrt{qt-1}$. The two angles $\phi,(q-1)\phi$ are positive and their tangent product is $a^2<1$, so $q\phi<\pi/2$. The equation of §2 and uniqueness follow. Use $\theta=\arcsin(1/\sqrt{qt})$.

Count partitions of the $q$ labelled draws into $b$ nonempty blocks with $j$ odd blocks, writing the counts $C_{q,b,j}$. A block of size $m$ containing the first label gives $\binom{q-1}{m-1}C_{q-m,b-1,j-(m\bmod2)}$ possibilities. Assigning these blocks to distinct sites yields

$$
P_{q,j}(w)=\sum_b C_{q,b,j}\, w^{q-b} L_b(w),\qquad
L_b(w)=\prod_{r=0}^{b-1}(1-rw).
$$

This holds at all positive reciprocal integers and hence as a polynomial identity. For $n<q$ we directly count the assignments with $b\le n$. For the continuous cover put $T=F_q(0)$, $B_b=\sum_j C_{q,b,j}$ and $H_b(w)=\sum_j C_{q,b,j}F_j(w)$. As the total probability is one, the second check bounds

$$
\frac{q(v(w)-v_\infty)}{w\sqrt t}
=L_q(w)\frac{F_q(w)-F_q(0)}w
+\sum_{b<q}w^{q-b-1}L_b(w)(H_b(w)-B_b T).
$$

The $b=q$ term contains exactly one partition, all singletons. At zero the divided differences are evaluated by expanding $(\log E_d(w)-\log E_d(0))/w$ as a polynomial and multiplying by the exponential of an interval covering both log values, by the mean value theorem. Away from zero use direct division. The program checks strict negativity throughout, splitting intervals at one third instead of half. It certified the same 496 individual sizes and used 6,083 terminal intervals.

## 5. General-depth checks for specified schedules

[paths.py](paths.py) implements KBLS (14)–(22) using **interleaved** bra and ket slots. For example:

~~~python
from paths import compare
print(compare(2, 3, ['0.3','0.6'], ['0.5','0.24']))
~~~

Arguments are $q,n$, cost angles and mixer angles in radians. Use integers, rational strings, fractions or Arb intervals. The outputs enclose the finite and limiting expectations and compare them. The comparison **does not test global optimality**. Even a certified strict excess at a suboptimal schedule is not a counterexample.

A row $a$ consists of $2p$ signs: two per cost layer. Simultaneous negation of the full history on one site preserves every overlap and every mixer matrix element. Fix both equal final spins to $+1$ on each site, cancelling the initial factor $1/2$ per site. Let $f(a)$ be the product of the mixer elements connecting successive times, including the final spins: $\cos\beta_j$ for equal signs, $i\sin\beta_j$ for a bra flip and $-i\sin\beta_j$ for a ket flip. Put $\Gamma=(\gamma_1,-\gamma_1,\ldots,\gamma_p,-\gamma_p)$.

With $n$ such rows, let $R_{uv}$ be the average of $a_u a_v$ over rows, $R_{fu}$ the average of $a_u$. The joint Gaussian characteristic function and its first derivative give the contribution

$$
\left(\prod_{\rm rows}f(a)\right)
\exp\left(-\frac{n}{2q}\sum_{u,v}\Gamma_u\Gamma_v R_{uv}^q\right)
\frac{i}{q}\sum_u\Gamma_u R_{fu}^q .
$$

Sum over row multiplicities with the multinomial coefficient. The number of multisets is $\binom{n+4^p-1}{n}$, expensive even at modest parameters.

For the limit, start with the two-by-two all-ones matrix $G$. At layer $m$ use histories, phases and mixers for the first $m$ layers only. Compute

$$
r_u=\sum_a a_u f(a)\exp\left(-\frac12\sum_{i,j}\Gamma_i\Gamma_j G_{ij}^{q-1}a_i a_j\right).
$$

Adjoin two identical final rows and columns given by $r$ and a two-by-two all-ones corner. At the last layer take $(i/q)\sum_u\Gamma_u r_u^q$. This is the thermodynamic recursion of [Boulebnane et al., Supplement Theorem S2.2](https://arxiv.org/pdf/2609.40309v1), in the covariance convention above. Both checks require the path normalization to contain one and the imaginary part of the physical energy to contain zero.

## 6. Independent controls and status

[controls.py](controls.py) compares the history sum with the occupancy computation and its limit for $2\le q\le32,\ 1\le n\le5$ (155 comparisons). It also checks 12 two-site schedules of depths two and three including a zero mixer, by a different reduction:

- At $n=2$ and odd $q$, each tuple reduces to one spin, yielding two independent fields of variance $1/q$.
- At $n=2$ and even $q$, each tuple reduces to a constant or a pair. The nonconstant coefficient has variance $1/q$ by binomial parity. The constant drops out on average. In the two-dimensional subspace spanned by uniform states of each pair parity, the mixer is $2X$ and the cost up to that constant is $J Z$.

Thus the two-site energy density is $\mathbb E[J\langle Z\rangle]/m$, using mixer $mX$ with $m=1$ or 2 respectively and $J$ Gaussian of variance $1/q$. Rotate the Bloch vector about $Z$ by $2\gamma_jJ$ and about $X$ by $2m\beta_j$, tracking finite Fourier sums. Average each term with $\mathbb E[J e^{iuJ}]=(iu/q)e^{-u^2/(2q)}$. These enclosures overlap the path results with radii below $10^{-23}$.

A sign control is $q=n=2$, $p=1$, $\gamma=1$, $\beta=\pi/8$. The ratio of the two densities is $e/2>1$ by §1, but $t=4$ is not optimal. The code detects this excess, reports an inconclusive comparison at a tie, and rejects six malformed inputs. A separate exploratory multistart search at depth two is not used as a certificate.

We checked the Commons collections and GitHub proposals, arXiv, OpenAlex, DataCite and public GitHub on 16 December 2026. No general resolution was found; indexing may be incomplete. The closest keyword hits PC-1054 and PC-5975 ask about computational advantage and random MAX-k-XORSAT, respectively, not this sign problem.

The conjecture is due to Khan, Boulebnane, Larson and Shaydulin. Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), Commons proposers, 50% each for supervision and computational resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with literature searches, derivations, checks, code and drafting. [Selected research excerpts](trace.jsonl). Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Third-party excerpts belong to their sources.
