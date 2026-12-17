# A bound on the overlap of two spectral distributions

We use the notation of [the problem](statement.md). This part is independent of the PDE. It replaces the affinity estimate in Li–Li–Sun [1, §19.1], after their row calculation. The new ingredient is an average against a positive definite function.

Let $P$ be a probability mass function on $\mathbb Z^3$ with $P_0=0$. Put
$$
 t=\sum_{k\ne0}P_k/|k|^2,\quad x_k=t|k|^2,\qquad
 Q_0=0,\qquad Q_k=P_k/x_k\quad(k\ne0).
$$
Then $t>0$ and $Q$ is a probability. Let $0\le R_k\le(P*P)_k$. We claim
$$
 \sum_k\sqrt{Q_k R_k}\le 0.9503 . \tag{1}
$$
The law need not be even, though the physical one is.

Take $c=9503/10000$, $\lambda=19/20$, and
$$
 f(x)=\frac{14}{1000}+\frac{200}{1000}(1+23x/24000)^{-24}
                   +\frac{1074}{1000}(1+231x/24000)^{-24}.
$$
Write $f_0=f(0)=1.288$. Two facts suffice:
$$
 \sum_k f(x_k)(P*P)_k\le\frac12\left(f_0+\sum_k P_k f(4x_k)\right), \tag{2}
$$
$$
 \lambda+x(2c-\lambda-f_0/2)-x f(4x)/2-1/f(x)>0
 \qquad (x\ge0). \tag{3}
$$
Indeed, twice the left side of (1) is at most $\sum_k Q_k/f(x_k)+\sum_k R_k f(x_k)$ by AM–GM. Use (2), divide (3) by $x$ for $x>0$, and average under $P$. The term $\lambda\sum_{k\ne0}P_k/x_k$ equals $\lambda$ and the $f(4x_k)$ terms cancel. This proves (1).

## Proof of (2)

There is a positive measure $\omega$ of mass $f_0$ on $\mathbb R^3$ such that
$$
 f(t|k|^2)=\int\cos(\xi\cdot k)\,d\omega(\xi).
$$
Use an atom for the constant and for each factor $(1+a x)^{-24}$ take the mixture of centered Gaussians of covariance $2atv I$ under the probability density $v^{23}e^{-v}/23!$ on $v>0$. This follows by the Gaussian characteristic function and one gamma integral.

For independent $K,K'$ of law $P$, at every $\xi$ one has
$$
 \mathbb E\cos(\xi\cdot(K+K'))=(\mathbb E\cos(\xi\cdot K))^2
 -(\mathbb E\sin(\xi\cdot K))^2
 \le \mathbb E\cos^2(\xi\cdot K).
$$
Use the double angle formula and integrate. Bounded integrands and finite mass justify the exchanges.

## Two exact checks of (3)

* [Integer substitutions](verify.py). With $p_r=(24000+23rx)^{24}$ and $q_r=(24000+231rx)^{24}$ put $D_r=p_rq_r$, $N_r=14D_r+24000^{24}(200q_r+1074p_r)$. Thus $f(rx)=N_r/(1000D_r)$. Multiplying (3) by $10000 N_1D_4$ gives
$$
 (9500+3066x)N_1D_4-5xN_1N_4-10^7D_1D_4 .
$$
This polynomial has degree 97. On each consecutive interval with endpoints from $0,1/2,3/4,1,2,4,8,16,32,64,128,256$, substitute $x=(l+h u)/(4+4u)$ where $l,h$ are four times the endpoints. All coefficients after multiplication by $(4+4u)^{97}$ are strictly positive, including the leading coefficient for the right endpoint. The translation $x=256+u$ has all positive coefficients too. The script also checks that lowering the proposed constant to $0.9502$ with this same weight and multiplier fails (3) at $15/16$. This is not a counterexample to (1) with a smaller constant.
* [Direct rational intervals](interval.py). On $[l,h]$ bound the positive linear term at $l$ and replace $x f(4x)$ by $h f(4l)$ and $1/f(x)$ by $1/f(h)$, using monotonicity. Bisection certifies $[0,256]$ in 1,622 leaves. On the remaining ray use $f(4x)\le f(1024)$ and $1/f(x)\le 500/7$. This calculation never forms the degree-97 polynomial.
