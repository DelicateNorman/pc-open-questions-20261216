# Lithium: a small explicit certificate

Use $-\Delta/2$ atomic units as in the [question](statement.md). For $Z=3$ we give a direct bound with a short polynomial trial. The aim is a reproducible separation, not spectroscopic accuracy or priority.

## Upper bound for the neutral atom

Use a normalized determinant with core $f(r)=e^{-8r/3}$ in each spin state and $g(r)=(1-10r/9)e^{-2r/3}$ in one spin state, with the constant unit spherical harmonic and each radial factor normalized in $r^2dr$. The radial overlap is zero, by $\int r^j e^{-cr}dr=j!/c^{j+1}$ on the positive axis. With $a=8/3$, the core one-body sum is $a^2-6a$. The valence one-body expectation is $-259/351$. The core direct term is $5/3$, the mixed direct term is $104/375$ per core electron and the single same-spin exchange term is $512/121875$. These follow by averaging the Coulomb kernel to $1/\max(r,q)$, splitting into $r>q$ and $r<q$ and using the same exponential moments; [neutral.py](neutral.py) gives the finite sums. Thus
$$
 E_3(3)\le -8127458/1096875 < -7.405 .
$$

## Lower bound for the two-electron ion

The hydrogenic sum without repulsion has a unique fermionic ground determinant (the two spins fill the ground orbital). Above it the energy is at least $B=-9/2-9/8=-45/8$. The positive repulsion and the min-max principle leave at most one spectral direction below $B$. Hence a trial with mean $\mu<B$ and variance $v$ gives
$$
 E_3(2)\ge\mu-\frac{v}{B-\mu}.
$$
Indeed below $B$ the ground level exists by the trial and the dimension bound. The spectral polynomial $(H-E_3(2))(H-B)$ is nonnegative, yielding this inequality. Only the form of the polynomial on the operator domain is needed.

Put $r=|x_1|$, $q=|x_2|$, $u=|x_1-x_2|$, $s=r+q$, $t=r-q$. Use a spin singlet with symmetric spatial factor
$$
 \psi=e^{-3s}p,\qquad p=1+2u/5+s/8+t^2/9 .
$$
This belongs to $H^2$: second derivatives are bounded by exponentially decaying polynomial weights times a sum of constants and inverse distances in three dimensions, which are locally square integrable. The weak derivatives have no surface terms at coalescence, as can be seen by removing small tubes and using bounded first derivatives there.

Here are the calculation details. Write $D_r=\partial_r-3$, $D_q=\partial_q-3$ acting before substitution of $s,t$. The chain rule gives
$$
 e^{3s}H\psi=
 -\tfrac12(D_r^2+D_q^2+2\partial_u^2)p
 -D_rp/r-D_qp/q-2p_u/u+
 (1/u-3/r-3/q)p
 -\frac{r^2-q^2+u^2}{2ru}D_r p_u
 -\frac{q^2-r^2+u^2}{2qu}D_q p_u.
$$
Let $w=rqu$ and $F=wp$, $G=w e^{3s}H\psi$. By angular integration the measure is $8\pi^2 w\,dr\,dq\,du$ on $|t|\le u\le s$. In the products $F^2,FG,G^2$ sum monomials $s^i t^j u^k$ (even $j$) with the following weights, dropping the common $8\pi^2$:
$$
 4\frac{(i+j+k-1)!}{6^{i+j+k}}L_{jk},\qquad
 L_{jk}=\int_0^1\frac{z^j}{1-z^2}\int_z^1 h^{k-1}\,dh\,dz.
$$
Indeed the measure after division by $w^2$ is $dr\,dq\,du/w$ times the exponential. Set $t=sz,u=sh$, folding to $t\ge0$ to cancel the factor $1/2$ in the Jacobian. For $k=0$ one gets $\pi^2/8-\sum_{1\le l<j,\ l\ {\rm odd}}1/l^2$. For $k>0$ one gets $(A_j-A_{j+k})/k$, with $A_m=\int_0^1(z^m-1)/(1-z^2)\,dz$ given by $A_0=0$, $A_1=-\log 2$, $A_{m+2}=A_m-1/(m+1)$.

Dividing by the norm, [ion.py](ion.py) obtains
$$
 \mu=-285502295/39260536,\quad
 v=-\frac{17573304216585505}{1541389687007296}
 -\frac{8087040}{4907567}\log2 +\frac{6298560}{4907567}\pi^2.
$$
Use $\pi<22/7$ and $\log 2>56/81$ (two terms of the positive series for $2\operatorname{atanh}(1/3)$). This gives $E_3(2)>-7.37$.

[Independent calculation](replay.py): cancel the nuclear terms on the exponential first. For $L_{jk}$ expand $1/(1-z^2)$ and integrate in the reverse order to get the positive sum of $1/((j+2n+1)(j+k+2n+1))$ for $n\ge0$. The tail from $n=L>1$ is below $1/(4(L-1))$ by integral comparison. With $L=20000$ this certifies $\langle H-B\rangle<0$ and $\langle (H+7.37)(H-B)\rangle<0$ directly. For the neutral calculation solve for the radial Coulomb potential of each source first, then integrate against the other factor.

## Three transfers

For one electron the gap exceeds $7.405-7.37=0.035>1/32$. For two and three use $E_3(1)=-9/2$ and $E_3(0)=0$ respectively, giving gaps greater than $2.905$ and $7.405$. This proves all three strict tests for lithium.
