# Computer-assisted exit lemma

This supplies the finite exclusion used in [grammar.md](grammar.md). The proof uses [arc.cpp](arc.cpp) and the rational error calculations in [verify.py](verify.py); see [instructions](README.md). The independent center integrations are diagnostics only.

**Claim.** Start at $x=0$, $0<y<2\pi$, with velocities $v(y)(\cos A,\sqrt3\sin A)$ as defined in the grammar proof, $0\le A<\pi/2$. There is a time $T\le35/8$ with $\max_i|z_i(T)|>2\pi$ and no $0<t\le T$ with $x(t)=0,\ y(t)\le0$. The time can depend on the initial point.

## The flow and the event tests

With $P=I-\mathbf1\mathbf1^T/3$ on three coordinates the equations are
$$
z''=-3P\sin z,\qquad z=(2x,y-x,-y-x),\qquad z_1+z_2+z_3=0.
$$
Every component has acceleration bounded by 4; this holds for $y$ as well. For any pair, its difference $u$ measured from any level $2\pi j$ satisfies $u''+b(t)u=0$ with $b\le3$. Indeed in suitable lifts $u=2x$ and $b=(\sin x/x)(2\cos x+\cos y)$ with the continuous value at zero. One may shift the other differences by whole turns to preserve zero sum. Two zeros of a nonidentically zero $u$ have separation at least $\pi/\sqrt3$ by integration by parts and the Dirichlet Poincaré inequality. This excludes a return to $x=0$ through time $14/8$ since initially $\dot x>0$.

The code covers an enclosing rectangle in $(y,A)$ using width $1609/256>2\pi$ and height one quarter of that width. Start with $16\times8$ equal rectangles. Each unsuccessful test splits both intervals at their midpoints. All subdivisions are exact; hitting the depth limit or losing divisibility is an error. Only points in the stated domain need satisfy the claim.

At steps of $h=1/8$, track a center $(Z,W)$ in the zero-sum planes and an upper error $e$ in the norm
$$
\rho^2=\frac{3\|z-Z\|^2+\|z'-W\|^2}{6}.
$$
Projection to one zero-sum coordinate costs at most $\sqrt{2/3}$ in Euclidean norm, hence $|z_i-Z_i|\le 2e/\sqrt3<1.16e$ for $e>0$. The same bound holds on $y=(z_2-z_3)/2$. For each step after time $14/8$, either $z_1$ or $y$ must have both center endpoint values greater than $1.16$ times the larger endpoint radius plus $1/128$, allowing for rounding. Then it stays positive throughout: the linear interpolation error is at most $4h^2/8=1/128$. The exit test is that some absolute center difference exceeds $6.2832+1.16e$. Thus one need not locate the first exit.

## Growth of the initial error over one step

First use the **exact** solution restarted from the center. The difference from any true trajectory in its ball solves $\delta z''=-M(t)\delta z$ on the plane, with $M$ the segment average of $3P\operatorname{diag}(\cos z_i)P$ there. Its eigenvalues are in $[-3,3]$. If the smaller one is $\lambda(t)$, differentiation of the squared norm and Cauchy–Schwarz give
$$
\rho'\le \frac{3-\lambda(t)}{2\sqrt3}\rho .
$$
So through one step $\rho\le e^{\sqrt3 h}e_{\rm in}<1.25 e_{\rm in}$ for nonzero input radius. Each cosine on the segment therefore differs from the restarted one by at most $1.5e_{\rm in}$.

For three cosine values $r_i$ the smaller plane eigenvalue is
$$
L(r)=\sum_i r_i-\sqrt{\tfrac12\sum_{i<j}(r_i-r_j)^2}.
$$
This follows by taking the trace and determinant on the plane. It is concave as a minimum of linear forms and is 3-Lipschitz in the maximum norm. The restart has initial component speeds at most $11/2$ (checked), hence at most $6$ during the step. Along it each cosine has second derivative bounded by $6^2+4=40$. Its linear interpolation error averaged in time is bounded by $40h^2/12$. Replacing its final value by the computed endpoint cosine costs less than $10^{-6}$ in argument error as shown below. Together these cost less than $0.054$ before the Lipschitz factor.

Thus a lower bound on the time-average of $\lambda$ is
$$
\Lambda=\max\{-3,\ [L(r_{\rm start})+L(r_{\rm end})]/2-3(0.054+1.5e_{\rm in})\},
$$
using lower estimates of both $L$ values at computed centers. Use $u\ge h(3-\Lambda)/(2\sqrt3)$ rounded up with factor $100/2771$ in place of $1/(16\sqrt3)$. Since $0\le u<0.22$, the growth factor is at most $1+u+3u^2/5$. The new radius is this factor times the previous one plus $0.000002$ for local error, rounding outward.

## Taylor restart and fixed-point arithmetic

Time is scaled by $h$. For one component let $Z_j,S_j,C_j$ be the Taylor coefficients of the angle, sine and cosine. For $k\ge1$,
$$
S_k=\sum_{j=1}^k jZ_j C_{k-j}/k,\qquad C_k=-\sum_{j=1}^k jZ_j S_{k-j}/k.
$$
For the vector of three coefficients $Z_{k+2}=-3h^2 P S_k/((k+1)(k+2))$. The first two angle coordinates are updated through degree 11 and the velocities through degree 10. The last coordinate in each plane is imposed by zero sum.

At any point of the exact restarted step absolute coefficient bounds are
$$
a_1=6h,\quad b_0=1,\quad
b_k=\sum_{j=1}^k j a_j b_{k-j}/k,\qquad
a_{k+2}=4h^2 b_k/((k+1)(k+2)).
$$
Here $a$ bounds positive-order angles and $b$ either trigonometric series. Taylor's theorem gives remainder bounds $a_{12}$ for position and $12a_{12}/h$ for velocity.

The code uses signed integers in units $\eta=2^{-42}$. Products use signed 128-bit intermediates and arithmetic right shift. A scaled product or an integer division costs at most $\eta$ in absolute rounding error; unscaled integer sums and multiplications are exact. Use the indicated sanitizer build. The bounds also keep the product conversions small: the input angles are checked within 16, trig inputs are divided by 16, and computed positive-order angle and trig coefficients stay below 2 in absolute value by the following recurrences. The step rejects excessive speeds or accumulated errors. The only floating-point operation that influences a certificate is a square-root **guess**. Integer inequalities in root() ensure an upper square root with error at most $3\eta$ (including zero).

* Trig: divide the argument by 16, evaluate the degree-16 sine and cosine series term by term and double four times. Before doubling, the complex error is bounded by the input rounding, the sum of term errors $e_0=0$, $e_j=2\eta+e_{j-1}/j$, and $2/17!$. A doubling replaces an error $t$ by at most $t(2+t)+4\eta$. The resulting error is below $10^{-9}$, well below the code's tiny allowance of $\lfloor 2^{42}/10^8\rfloor\eta$.
* Coefficients: take $\alpha_1=\eta$, $\beta_0=10^{-9}$ for absolute rounding errors. For $k\ge1$ use
$$
\beta_k=2\eta+\sum_{j=1}^k j[\alpha_j(b_{k-j}+\beta_{k-j})+a_j\beta_{k-j}]/k .
$$
For $k\ge0$ use $\alpha_{k+2}=\eta+4h^2\beta_k/((k+1)(k+2))$. These count the rounded products and final divisions; the row absolute sum of $3P$ is 4.
* [verify.py](verify.py) checks with fractions that the two independent coordinate errors, including truncation, are each at most $10^{-8}$ in position and $6\cdot10^{-7}$ in velocity. For either quantity the third error is at most twice the respective bound. The resulting norm error is below $10^{-6}$, inside the local allowance. The endpoint cosine interpolation estimate above uses only the position bound.
* Lower eigenvalues: the square root in $L$ is taken upwards for the computed cosines (four extra units before division cover three product roundings and the halving). Subtracting four tiny allowances covers the trig errors. In the average eigenvalue calculation eight units cover integer halvings and the error-radius term. For growth, five extra units in the factor cover the rounded square and division by five; four units more in the final sum cover product rounding.
* Initial data: the half-widths are $dy,dA$ in the two parameters. The position part of the norm is at most $dy$. In the orthogonal velocity coordinates $(\dot x,\dot y/\sqrt3)$ the norm is Euclidean. Since $|v'|\le1/\sqrt{3/2}<0.83$, velocity error before center rounding is at most $0.83dy+v(y_{\rm center})dA$. The computed speed differs by less than one tiny allowance (square-root input error below $2\cdot10^{-9}$ and speed at least $\sqrt{3/2}$ before rounding). The code adds one tiny to that speed and 16 units to the velocity bound, rounds the sum of squares up before root(), and adds 16 tiny allowances for computing both velocity coordinates.
* Event tests: the padding in half() covers integer truncation in $1.16e$ and in $Y=(Z_2-Z_3)/2$. The exit threshold exceeds $2\pi$ even before adding the radius. [verify.py](verify.py) checks the numerical comparisons with rational bounds for $\pi$.

The certified cover has 148,130 leaves, maximum subdivision depth 9 after the initial grid and latest exit test at step 35. An unresolved box is a failure, never a positive decision.
