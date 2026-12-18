# Checking the negative third cumulant

[The checker](verify.py) handles the following subclass of [cells](statement.md). Take a path $0,1,\ldots,n$ with $n\ge2$ and an additional edge $0n$. Choose positive delays $m_0,\ldots,m_{n-1}$, write $m_n=m_0$, and fix $0<r<1$, $d>0$. From $i$ to $i+1$ use rate $1/m_i$, in reverse $r/m_{i+1}$. On the shortcut use $d/m_0$ forward and $d r^n/m_0$ backward. Detailed balance on the cell holds with weights $m_i r^{-i}$. The overall affinity is $-n\log r$.

## Absorption equations

For the first exit time from the central gate to either neighboring gate set $u_j(x)=\mathbb E_x W^j$, $-n<x<n$. Use $u_0=1$ and absorbing values zero for $j>0$. The backward equations multiplied by $m_{x\bmod n}$ read
$$
 (1+r+{\bf1}_{x=0}d(1+r^n))u_j(x)-u_j(x+1)-r u_j(x-1)
 =j m_{x\bmod n}u_{j-1}(x).
$$
Indeed only the central gate has direct jumps to both absorbing gates. The transient system is nonsingular by almost sure absorption with exponential tail. [verify.py](verify.py) solves for $j=1,2,3$, verifying every row by substitution, and uses [the random-sum identity](exits.md) with $c=(1+r^n)/(1-r^n)$. To verify $A$, expand $2n\operatorname{artanh}((1-r)/(1+r))$ with the positive series and bound its remainder by a geometric series using the first omitted denominator.

## Tilted determinant, an independent computation

Let $L(s)=\mathbb E_0 e^{-sT}$, $z=-\log L(s)$ and $\rho=r^n$. For $i\le n$ write $f_i=\mathbb E_i e^{-s\tau_n}$ where $\tau_n$ is the first hit of $n$. Then $f_{i-n}=L(s)f_i$ for $0\le i\le n$ by translation and a compulsory visit to zero. Thus in the one-cell equations $f_n=e^z f_0$, $f_{-1}=e^{-z}f_{n-1}$, $f_{-n}=e^{-z}f_0$. The shortcut contributes $d(1+\rho-e^z-\rho e^{-z})$ to the central diagonal.

Define $P_{i:j}$ as the determinant of the interior tridiagonal block over sites $i$ through $j$, with diagonal $1+r+s m_i$ at $i$, upper diagonal $-1$ and lower diagonal $-r$. An empty block has determinant one. Write $P=P_{1:n-1}$. The tilted matrix must be singular. Expand at gate 0: the two adjacent return pairs give $-r(P_{2:n-1}+P_{1:n-2})$, and full traversals give $-e^z-\rho e^{-z}$. This includes both path-edge channels in the two-phase case by expanding the off-diagonal product. Rearranging yields
$$
 F(s)=\frac{(s m_0+1+r)P-r(P_{2:n-1}+P_{1:n-2})-(1+\rho)}
 {(1-\rho)(1+dP)}
 =\sinh z+c(\cosh z-1).
$$
If $F(s)=a s+b s^2+g s^3+O(s^4)$ then series inversion gives
$$
 \frac{\kappa_3(T)}{(\mathbb ET)^3}=3c^2-1-6c b/a^2+6g/a^3 .
$$
[tilt.py](tilt.py) uses the trailing-row continuant recurrence and cubic series division to compare this exact expression with the absorbing calculation. This is a direct calculation for **one-sided** passage, rather than the time to either gate.

The class allows clock heterogeneity without changing the affinity: multiplying all outgoing rates at a vertex by the same factor only changes its weight. We used numerical optimization to search the delay profiles and then rounded to positive integers. The certificates use the resulting explicit choices directly. They are upper bounds on the required affinity, with no claim that an optimizer has this topology.
