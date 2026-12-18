# Global stationary brackets

We bound the infimum over **all** horizontal wave numbers. The [shooting determinant](shooting.md) at $\sigma=0$ has no dependence on $p$. For each row of [bounds.json](bounds.json), let $d=u/v$ in lowest terms. The certificate gives a lower value $a$, upper value $b$, two values of $q$ (a splitting point and an upper witness), an enclosing box $[0,Q]\times[0,R_{\max}]$ in $(q,R)$, and truncation parameters $N,L,B$. The checker verifies the [tail inequalities](shooting.md) on this entire box. It also checks
$$
 Q^2>R_{\max}\max(d,1-d)
$$
so outside the box in wave number the [energy inequality](model.md) rules out any right-half-plane mode at the heating levels of interest.

[The recurrence](minors.py) for scaled Taylor coefficients computes the integer polynomial $F$ equal to $N!$ times the degree-$N$ **spatial** truncation evaluated at $z=1$. Its variables are $q$ and $y=R/v$. In the $0\to5$ move, the constant and linear factors (before the degree multiplier) are $q y(v-u)$ and $-q y v$. When $q=0$ the determinant is $z^5/12$; the constant coefficient is checked.

## Certifying the lower value

Check strict positivity of $10^{16} F-N!$ for $0\le y\le a/v$ and $q\in[0,Q]$. For an integer polynomial $P$ of degree at most $m$ in one variable, split at $C/D>0$ using
$$
 D^m(1+t)^m P\left(\frac{C}{D}\frac{t}{1+t}\right),\quad
 D^m P\left(\frac{C}{D}(1+t)\right).
$$
These cover the left and right intervals for $t\ge0$. Strict coefficient positivity including degree $m$ in the first expression covers the limiting endpoint. The expressions are obtained by scaling coefficients and shifting by one, with coefficient reversal before and after the shift in the left case.

Use the left transformation in $y$ with cut $a/v$, then both in $q$ at the supplied splitting point. Require every coefficient positive in both rectangles after transformation. Although the polynomial sign on the right extends to arbitrarily large $q$, the Taylor bound is used only up to $Q$. A split close to the stationary minimum is helpful: a positive polynomial with a very low interior minimum can have mixed coefficient signs without splitting.

## Upper witness

Evaluate the same $F$ at the supplied $q$ and $y=b/v$, clearing denominators. Require $10^{16} F<-N!$. The exact determinant is now strictly negative there, positive at the lower value for this $q$. By continuity a stationary mode exists in between. Compactness gives a strict lower bound on the stationary infimum as well.

## Independent endpoint test

[scalar.py](scalar.py) rebuilds the endpoint determinants, without using the exterior recurrence. Use the scalar sixth-order equation
$$
 w^{(6)}=3q w^{(4)}-3q^2 w''+(q^3+Rq(1-d))w-Rq z w .
$$
Initial free derivatives are of orders 2, 3 and 5, with $w=w'=0$ and $w^{(4)}=2q w''$. Output rows are $w,w',w^{(4)}-2q w''$. The change of initial free coordinates to those of the first-order system has diagonal $-1,-1,1$ and determinant 1; the output differs only by a multiple of the first row. Thus the determinants agree. Compute the series of all nine entries, multiply as polynomials with 512-bit Arb coefficients and take degrees through $N$ of the resulting determinant. The same Cauchy bound applies. This tests the signs at the witness only, not the whole rectangle.

## Result

| $d$ | strict $R_s$ bracket | positive coefficients | strict $d^5 R_s$ bracket |
|---|---|---:|---|
| 1/2 | (37325.17, 37325.18) | 8214 | (1166.4115, 1166.4119) |
| 2/5 | (115275.22, 115275.23) | 12512 | (1180.4182, 1180.4184) |
| 1/4 | (1206881.8, 1206881.9) | 38080 | (1178.5955, 1178.5957) |

In particular the scaled **stationary** threshold is not monotone in the unstable fraction. Only the first row is asserted here also to bracket first neutral onset independently of Prandtl number, using [exchange](exchange.md).
