# A stability identity for the one-octave optimum

For the [problem](statement.md) write $F(\omega)=(\epsilon(\omega)+1)/2$ and $d=1/3$. We use the squared-frequency plane and the branch
$$
 Q(z)=\sqrt{(z-1)(z-4)},\quad Q(z)/z\to1,\qquad
 f(z)=\frac{5z-8+4Q(z)}{9z}
$$
off $[1,4]$. The sign on $(-\infty,1)$ is negative for $Q$; at 0 the function $f$ has a pole. On the band the upper value of $Q$ is $iR(s)$, $R(s)=\sqrt{(s-1)(4-s)}$. The identity
$$
 (5z-8)^2-16Q(z)^2=9z^2
$$
implies $|f_+(s)|=d$ and rules out finite zeros of $f$. This is the normalized disk benchmark corresponding to [1, Theorem 3.1] for frequency ratio two. We give the argument needed here including stability, without assuming the ideal spectrum belongs to the finite class.

## Oscillator strength

Since $Q(0)=-2$ and $Q(z)=z-5/2+O(1/z)$ at infinity, subtracting the pole and using the jump across the cut gives
$$
 f(z)=1-\frac{16}{9z}+\int_1^4\frac{\rho(t)}{t-z}\,dt,\qquad
 \rho(t)=\frac{4R(t)}{9\pi t}.
$$
Indeed the difference after subtraction has zero jump, removable endpoints (the density vanishes like a square root), and vanishes at infinity. The $-2/z$ term in the expansion of $f$ gives total band mass $2/9$. Thus the total strength two in the question matches the ideal high-frequency coefficient.

## Exact gap

Use the probability measure $d\nu(s)=ds/(\pi R(s))$ on $[1,4]$. For an admissible finite sum write $G(z)=F(\sqrt z)$ in the open upper half-plane with the square root there in the first quadrant. Put
$$
 H(z)=1/(Q(z)f(z)).
$$
It is real and positive on $(0,1)\cup(4,\infty)$: $f$ is negative on the former and positive on the latter, as seen at the band edges. On the cut $H_+=-i\overline{f_+}/(d^2 R)$.

The product $GH$ is analytic above the real axis (each oscillator has poles strictly below the **frequency** axis). It is $1/z+O(1/z^2)$ at infinity and has at worst inverse square-root singularities at 1 and 4. Near zero it is bounded since the resonances have strictly positive squared centers and $H$ vanishes. On the negative real axis $G$ and $H$ have real upper boundary values. Integrate over a large upper semicircle and its diameter, indenting at 0, 1 and 4. The arc contributes $i\pi+o(1)$. Taking imaginary parts gives
$$
 \int_1^4 \operatorname{Re}(G\overline{f_+})\,d\nu
 =d^2+\frac{d^2}{\pi}\int_{(0,1)\cup(4,\infty)}
 H(s)\operatorname{Im}G(s)\,ds .
$$
Here $G(s)$ on the positive axis denotes $F(\sqrt s)$. Equivalently,
$$
 \int_1^4 (|G|^2-d^2)\,d\nu
 =\int_1^4 |G-f_+|^2\,d\nu+
 \frac{2d^2}{\pi}\int_{(0,1)\cup(4,\infty)} H\operatorname{Im}G\,ds. \tag{1}
$$
Both terms are nonnegative, and the last is strictly positive. Write $e=\max_{[1,2]}|F|-d>0$. For $e\le1$, (1) yields
$$
 \int_1^2 |F(x)-f_+(x^2)|^2 dx\le C e,\qquad
 \sum_j\frac{A_j\gamma_j}{(1+t_j)^2+\gamma_j^2}\le C e. \tag{2}
$$
Indeed the probability density in frequency is bounded below. For the second estimate restrict the last integral to $[5,6]$, where $H$ is bounded below by a positive constant and
$$
 \operatorname{Im}G(s)=\sum_j
 \frac{A_j\gamma_j\sqrt s}{(t_j-s)^2+\gamma_j^2s}.
$$
The constants do not depend on the number, strengths, locations or dampings of the oscillators.
