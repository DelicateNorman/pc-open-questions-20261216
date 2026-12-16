# Extremal characteristic gluing: finite thresholds and the smooth question

[Open question](statement.md) · [Threshold proof](threshold.md) · [Pulse](pulse.md) · [Matching](matching.md) · [Transverse conditions](jets.md) · [Two smoothness tests](smooth.md) · [Research excerpts](trace.jsonl)

**Proposed result for review.** In the Minkowski-to-extremal null-data model with free initial radius, our proof gives $e^2-m^2>1/4$ as the necessary and sufficient condition for any **specified finite** matching order, with $e,m$ in final-radius units. The question asks for one profile at all orders, even just for $m=0$ and some $e$. No such profile or impossibility theorem is claimed.

The proof uses ordinary analysis and Borsuk–Ulam; the scripts are checks on specific steps, not a formalization of the argument. In particular they neither compute a topological zero nor prove smooth gluing. There is no claim about all collapse spacetimes.

## Reproduction

Tested with Python 3.12.3. Run from this directory:

~~~text
python3 -B verify.py
python3 -B verify.py 3/4 1/4 3
python3 -B controls.py
python3 -B algebra.py
python3 -B nonlinear.py
python3 -B comparison.py
~~~

* [verify.py](verify.py) uses exact rational arithmetic. Optional arguments are $e,m,k$. It checks the explicit scale inequalities below. [controls.py](controls.py) includes 49 positive plans and 23 failures, including equality at the threshold and overlapping supports.
* [algebra.py](algebra.py) uses SymPy 1.14.0 to differentiate the obstruction in real coordinates with variable coefficient, integrate the two long-profile pieces, and verify compatibility of the transport equations.
* [nonlinear.py](nonlinear.py) uses python-flint 0.9.0 for a separate rigorous late-stage check. [comparison.py](comparison.py) is a floating-point check by a different method using SciPy 1.18.1.

## Rational certificate

For $\delta=e^2-m^2-1/4>0$ the generator takes $\lambda=(2e^2+K)/(4e)$, then integers $A,B$ just above the two bounds in [pulse.md](pulse.md). It checks $H$, support spacing $h$, sphere size $N$ and the inequalities in [matching.md](matching.md). In the code, spacing is $h$, late is $x$, start is $\beta$, rate is $c$, and length is $d$. Cancel common powers of $\sigma=2^{-hN}$ analytically rather than forming them. For $e=3/4,m=1/4,k=3$ this gives $A=86$, $B=218$, $N=7$, $hN=2156$. Close to the threshold even $hN$ can be extremely large; these bounds are for existence, not efficient simulation.

Failure means this plan does not pass these sufficient tests. For example, shortening the default early log width by 1,000 in this example still works, but shortening by 10,000 fails the mass-cost test.

## Independent nonlinear example

Here $e=3/4,m=1/4,\lambda=21/32,X=1/4096$. This is a **different**, shorter $H^1$ pulse with ramps linear in log time $z=\log t$, on $[-46,23]$. It is an independent check of the late-stage mechanism, not the pulse used to set the general rational budgets. Write $\phi=\sqrt X f$:
$$
f=
\begin{cases}
(z+46)\exp(-i\lambda z)&-46\le z<-45,\\
\exp(-i\lambda z)&-45\le z<0,\\
\exp((-1/2-i e)z)&0\le z<22,\\
(23-z)\exp((-1/2-i e)z)&22\le z\le23.
\end{cases}
$$
Solve backwards from $r=Q=1$, $r_t=0$ at the right. The same integral bound as in [matching.md](matching.md) gives $1-K_0 X\le r\le1$ and $1-H_0 X\le Q\le1$. Here $K_0=1+46\lambda^2+1/4+e^2+9/4+e^2$ bounds $\int |f_z|^2 dz$, and $H_0=46e\lambda+2e^2$ bounds the nonnegative integrated charge source before the radius factor. These follow by integration on the first three pieces and bounding the last by its maximum over one unit of log time.

Set $R=t(1-r)/X$, $P=t^2r_t/X$, $Z=t(1-Q)/X$. In **backward** log time the derivatives are
$$
\dot R=-R+P,\qquad \dot P=-2P+S,\qquad
\dot Z=-Z+U,\quad
S=t r |f_z|^2,\quad U=e t r^2\operatorname{Im}(f\overline{f_z}).
$$

Over a step of length $h$ put $\gamma=\exp(-h)$. With constant sources the next values are
$$
\left(\gamma R+\gamma(1-\gamma)P+\tfrac12(1-\gamma)^2 S,\
\gamma^2P+\tfrac12(1-\gamma^2)S,\
\gamma Z+(1-\gamma)U\right).
$$
The time-convolution kernels are nonnegative, so inserting interval source bounds gives enclosures even for nonconstant sources. Allowing $\gamma$ to range up to 1 encloses each entire cell. In forward log time the gain density divided by $X$ is
$$
\frac{dD}{dz}/X=(Z-R)(r+Q)/r^2-m^2 r^2 t|f|^2 .
$$
The code sums cellwise lower bounds forward. The lower bound is linear inside each cell, so positivity at the mesh nodes after launch proves strictly positive gain at every interior time after launch as well.

With 150-bit Arb arithmetic and 17,664 cells we obtain $(r-t r_t-Q)/X>1.18$ at launch and total gain $(D_{\rm end}-D_{\rm start})/X>4$. The negative controls change the initial cutoff, final cutoff, resolution or focusing. They show failure of certification, not necessarily failure of physics. A DOP853 calculation instead evolves the deficits without the powers of $t$ and gives about 1.48204 and 4.57425. It is not used for any proof.
