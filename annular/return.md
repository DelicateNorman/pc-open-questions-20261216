# A necessary condition for a second critical wave

References [1–3] are in the [statement](statement.md). This is a partial result for review, not a proof of Conjecture 9.1.

**Reduction.** Fix admissible data and a cutoff as in the statement. The positive half is connected, and locally at the bifurcation point all other members satisfy $\alpha>\alpha_c$ ([1], Theorems 5.8, 6.2 and 7.29). If there is no nontrivial member with $\alpha=\alpha_c$, the subset with $\alpha<\alpha_c$ is relatively open and relatively closed: its closure cannot contain the initial point by the local result. It must be empty. This does not require the punctured component to be path connected.

Hence any failure implies a **noncircular return to the same parameter** $\alpha_c$, possibly different from the offending wave. We bound such a return. In fact the estimates below apply to any smooth noncircular graph solving the problem at $\alpha_c$ with $\min S<R_0<\max S$ and $Q_{\alpha_c}(S)>0$. Crossing is from [1], Theorem 6.2(a) for the component in question.

**Claim.** Write $T(\phi)$ for log radius on the outer boundary in conformal angle, with crest at zero as in [1], §7.1.1. Brackets are averages over a full period in $\phi$. Then
$$
 0<\gamma-\min T<0.083,\qquad
 0<\sqrt{\langle(T-\langle T\rangle)^2\rangle}<0.045,\qquad
 |2\langle T\cos\phi\rangle|<0.060.
$$
The root mean square is centered at the conformal mean, not at $\gamma$. We first derive analytic bounds, then certify these rounded constants over all $0<\gamma<1$ in [cells.md](cells.md).

## Comparing with the double-root flux

Abbreviate $Q=Q_{\alpha_c}$, $B=R_0/\sinh\gamma=1+\coth\gamma$, $b=\gamma B$, $\mu=\gamma\coth\gamma-1>0$. For $t=\log S$ put $y=1-t/\gamma$, $z=e^{-\gamma y}-1$. We have
$$
 Q(S)/c_0=1-2Bz+(R_0^2/c_0)z^2\le (1-Bz)^2.
$$
Since $R_0^2/c_0<B^2$, the surface cannot reach $z=1/B$. It crosses $z=0$, so $1-Bz>0$ throughout. The direction of this comparison depends on the flux hypothesis.

With $U(t)=-\tfrac12\log(e^{2t}Q(e^t)/(R_0^2c_0))$ we get
$$
 U(t)+(1+\mu)y \ \ge\ V(y):=b y-\log(1+B(1-e^{-\gamma y})).
$$
We have $V(0)=V'(0)=0$ and
$$
 V''(y)=\frac{\gamma^2 B(1+B)e^{-\gamma y}}{(1+B-Be^{-\gamma y})^2}>0
$$
decreasing on the domain where the log exists. Thus $V(y)/y^2=\int_0^1(1-s)V''(sy)\,ds$, extended at zero, decreases with $y$, including negative $y$. Any upper bound $u>0$ on all $y$ gives $V(y)\ge k y^2$ for $k=V(u)/u^2$ or any smaller positive number.

## Trough iteration

At the trough $t_*=\min T$ the strict comparison in [1], Proposition 3.2 gives $e^{2t_*}t_*^2 Q(e^{t_*})>p_0^2$. Indeed in the concentric subannulus up to this trough, $\Psi-(1-\log R/t_*)$ vanishes on the inner circle and is nonnegative and not identically zero on the outer one. Hopf's lemma at contact gives a strictly more negative radial derivative for $\Psi$ there; the surface is horizontal in log coordinates. This gives the strict inequality by Bernoulli's law.

For $y_*=1-t_*/\gamma\in(0,1)$ this reads $-\log(1-y_*)+U(t_*)<0$. Using $-\log(1-y_*)\ge y_*+y_*^2/2$ gives
$$
  y_*<\mu/(k+1/2).
$$
Start with $u=1$ and repeat the curvature bound and this update six times. Nothing depends on convergence of the iteration.

## A constraint from the inner boundary

Lift the conformal map of the annulus to $W(s+i\phi)=\log R+i\theta$ on $0\le s\le L$, normalized as in [1], Lemma 7.1. Here $L$ is the log of the outer radius of the reference annulus with inner radius one. The lift has increment $2\pi i$ per period, $\Re W=0$ at the bottom and $\Re W=T$ on top. Its derivative never vanishes, including on the smooth boundaries; $D(\phi)=W'(i\phi)>0$ is real. Thus $\langle W'\rangle=1$ on each line and $\langle T\rangle=L$. The analytic logarithm of $W'$ is periodic (its increment vanishes on the bottom), so the mean of its real part is independent of $s$ by Cauchy–Riemann. In particular, putting $E=-\langle\log D\rangle\ge0$, the surface equation gives
$$
 -E=\langle\log|W'(L+i\phi)|\rangle
 =\log(\gamma/L)+\langle U(T)\rangle .
$$
Indeed the pulled-back stream function is $1-s/L$ and the physical map has derivative of magnitude $e^T|W'|$ there.

Write $a=2\langle T\cos\phi\rangle$ and $m=\langle D\cos\phi\rangle$. The first cosine coefficient of $\Re W$ is $a\sinh(s)/\sinh(L)$ by harmonicity and the two boundary values. Differentiating at zero gives $m=a/(2\sinh L)$. Since $D>0$ and $\langle D\rangle=1$, $|m|<1$. Jensen applied to $D|1-me^{i\phi}|^2$, whose mean is $1-m^2$, gives
$$
 E\ge -\log(1-m^2)\ge m^2.
$$
Here $\langle\log|1-me^{i\phi}|\rangle=0$ by the convergent log series.

## Combining the constraints

Set $Y=1-T/\gamma$, $d=\langle Y\rangle=1-L/\gamma$. The exact mean identity implies
$$
 \mu d\ge -\log(1-d)-d+k\langle Y^2\rangle+E .
$$
Since $d<1$, the log remainder is nonnegative even before knowing the sign of $d$. The noncircular wave has $\langle Y^2\rangle>0$, so $d>0$ and $L<\gamma$. Now the remainder is at least $d^2/2$. Writing $\sigma^2=\langle(T-L)^2\rangle$, we obtain
$$
 k\sigma^2/\gamma^2 + a^2/(4\sinh^2\gamma)
 \le \mu d-(k+1/2)d^2
 \le \frac{\mu^2}{4(k+1/2)} .
$$
By projection $\sigma^2\ge a^2/2$. Thus with $j=\gamma/\sinh\gamma$,
$$
 \gamma-t_*<\frac{\gamma\mu}{k+1/2},\qquad
 \sigma\le\frac{\gamma\mu}{2\sqrt{(k+1/2)k}},\qquad
 |a|\le\frac{\gamma\mu}{2\sqrt{(k+1/2)(k/2+j^2/4)}} .
$$
One may use the final $k$ of the trough iteration in all three estimates. The last inequality uses the bottom moment as well as the variance. None of these estimates bounds the full Hölder norm by the local uniqueness radius; the return has not been ruled out.
