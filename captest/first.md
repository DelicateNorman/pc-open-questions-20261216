# Why the leading rate alone cannot reveal a collective gain

These are proposed arguments for review in the model of Ng [1, §§II–VII, Open Problem 1]. The problem we pose is the [finer qubit limit](statement.md). We do not treat the following first-order claims as open in our proposal.

Use natural logs. A fixed finite-dimensional arm emits independent copies of a state $\rho$. Take a known effect $F=\sum_{i=1}^d f_i P_i$ with distinct eigenvalues, spectral probabilities $p_i=\operatorname{Tr}P_i\rho$, and $\operatorname{Tr}F\rho<b<\max f_i$. The classical information number is
$$
 K=\min_{q:\sum f_i q_i\ge b}D(p\|q),\qquad
 D(p\|q)=\sum_{i:p_i>0} p_i\log(p_i/q_i).
$$
Here $q$ is a probability vector. The number is positive by compactness and lower semicontinuity, and finite since full-support vectors with mean strictly between $b$ and $\max f_i$ exist. They approximate the optimum by mixing them into a minimizer.

We show that against the i.i.d. alternative $\sigma$ satisfying $\operatorname{Tr}F\sigma\ge b$, the optimum false-acceptance exponent at any fixed null acceptance in $(0,1)$ is $K$, even with collective tests. We then address two logically different issues: the worst-case KL of a single joint measurement, and **pointwise** consistency with feedback and arbitrary quantum memory.

## Common-phase bound

Fix one of those full-support vectors $q$ with strictly larger mean than $b$, and put $K_q=D(p\|q)$. For each missing block $p_i=0$ take any state $\tau_i$ supported on that block. Define
$$
 A=\sum_{p_i>0}\sqrt{q_i/p_i}\,P_i,\qquad
 U_\theta=\sum_i e^{\mathrm i\theta_i}P_i,\qquad
 \sigma_\theta=U_\theta\left(A\rho A+\sum_{p_i=0} q_i\tau_i\right)U_\theta^* .
$$
These states all have spectral law $q$. Average $\sigma_\theta^{\otimes m}$ over normalized Haar measure on the $d$-torus, with one phase vector for all copies. The average $\Omega_m$ is block diagonal for the joint counts $t=(t_i)$ of spectral labels. Indeed between two words the phase is the character of the count difference. Write $\Pi_t$ for each count projector and $R_m=\rho^{\otimes m}$. Positivity makes the rows and columns of $\rho$ in any missing block zero. On counts using only positive $p_i$,
$$
 \Pi_t \Omega_m \Pi_t=\exp(-l_t)\Pi_t R_m\Pi_t,\qquad
 l_t=\sum_{i:p_i>0} t_i\log(p_i/q_i).
$$
For $\delta>0$ let $P$ sum the supported count projectors with $l_t\le m(K_q+\delta)$. Then $\operatorname{Tr}[(I-P)R_m]=o(1)$ by the classical law of large numbers. By Cauchy–Schwarz on the sum of the vectors $R_m^{1/2}\Pi_t v$ for any $v$ (the pinching inequality),
$$
 P R_m P\ \preceq\ (m+1)^d \exp(m(K_q+\delta))\Omega_m.
$$

Thus for every effect $M_m$ the Hilbert–Schmidt triangle inequality applied to $\sqrt{M_m}(P+I-P)\sqrt{R_m}$ gives
$$
 \sqrt{\operatorname{Tr} M_m R_m}
 \le o(1)+\left[(m+1)^d e^{m(K_q+\delta)}
 \int\operatorname{Tr} M_m \sigma_\theta^{\otimes m}\,d\theta\right]^{1/2}.
 \tag{1}
$$
In particular a worst-case exponent strictly above $K$ forces the null acceptance to vanish by taking $K_q$ close to $K$ and then $\delta$ small.

## Attainment and fixed blocks

Conversely measure $F$ and accept if the empirical distribution is within $m^{-1/4}$ of $p$ in total variation. Null acceptance tends to one. The probability of a type $u$ under any law $q'$ in the cap is at most $\exp[-mD(u\|q')]$ by the multinomial formula (compare with the same type under $u$). Compactness and joint lower semicontinuity give a minimum divergence at least $K-o(1)$ in this shrinking neighborhood against the cap. Summing over at most $(m+1)^d$ types proves achievability.

Now take any **fixed** $l$-copy finite-outcome POVM, with output laws $P_\rho,P_\sigma$ under the respective tensor powers. Independent repetitions allow the same empirical test with the compact alternative family of output laws. If $\inf_\sigma D(P_\rho\|P_\sigma)>lK$, the resulting test on multiples of $l$ would contradict (1). Measuring the spectral labels individually gives equality. Thus $V_l=K$ in [1, Remark 6], including $l=2$, with the measurement chosen before the alternative. This does not identify the reverse minimax value where the measurement may depend on the alternative.

## A trigonometric estimate

Suppose $0\le g_T\le1$ on a fixed $d$-torus, of trigonometric degree at most $m=O(\log T)$ in each coordinate. If $g_T(\theta)=o(T^{-1+\eta})$ at every fixed point for each $\eta>0$, then
$$
 \limsup_{T\to\infty}\frac{\log\sup_\theta g_T(\theta)}{\log T}\le -1.
 \tag{2}
$$
The degree bound matters: pointwise consistency alone gives no such conclusion for arbitrary functions. Fix $0<\eta<1$ and put $b_T=\Pr\{g_T>T^{-1+\eta}\}$ for uniform phases. Then $b_T\to0$ by bounded convergence. Multiplying by the character $\prod z_i^m$, $z_i=e^{\mathrm i\theta_i}$, gives a polynomial $B$ of individual degrees at most $2m$, with boundary modulus $g_T$.

On the torus of radius $0<s<1$, apply the one-variable Poisson upper bound to the separately subharmonic function $\log(|B|+\epsilon)$ successively in each variable. The product kernel is bounded by $C_s=((1+s)/(1-s))^d$ and integrates to one. Bounding the boundary values on the good set by $\log(T^{-1+\eta}+\epsilon)$ and on the exceptional set by $\log(1+\epsilon)$, then sending $\epsilon\downarrow0$, gives
$$
 \max_{|z_i|=s}\log |B(z)|\le -(1-\eta)(1-C_s b_T)\log T.
$$
For any one-variable polynomial $P_0$ of degree at most $2m$, apply the maximum principle to $z^{2m}P_0(1/z)$ on radius $1/s$. This shows that moving from radius $s$ to 1 costs a factor at most $s^{-2m}$. Doing so for all $d$ variables costs at most $s^{-2md}$. Divide the log bound by $\log T$, take the limsup first at fixed $s,\eta$, then let $s\uparrow1$ and $\eta\downarrow0$. This gives (2), including zero polynomials with $\log0=-\infty$.

## Adaptive policies

Use [1, §II]: finitely many arms, independent fresh finite-dimensional states, a unique best arm of mean $b<\max f_i$, all means positive, classical arm selections, arbitrary record-controlled instruments and quantum memory, and expected pseudo-regret $o(T^\eta)$ for every fixed instance and every $\eta>0$. Fix a suboptimal arm, leaving all other arms fixed. Take $0<a<1/K$, $m=\lfloor a\log T\rfloor$, and choose the fixed $q$ above and $\delta>0$ with $a(K_q+\delta)<1$.

The event that this arm is pulled at most $m$ times by round $T$ is represented by a single effect on $m$ copies of its state. Preload the copies in an inaccessible queue. Run the policy, handing out the next copy on demand, aborting and declaring the event false if copy $m+1$ is requested. All other arms and randomness are fixed ancillary resources. This is a binary experiment on the initial queue; linearity and positivity give an effect independent of the queue state. It does not require a joint state conditional on a postselected number of copies.

Under each fixed $\sigma_\theta$ the arm is uniquely best by the same strictly positive gap above $b$. On the event above at least $T-m$ selections lose at least that gap each. Thus consistency gives the pointwise hypothesis of (2) for the event probability. Its trigonometric degrees are at most $m$ by the queue representation. Therefore the average alternative probability in (1) is at most $T^{-1+o(1)}$. Equation (1) forces the original event probability to tend to zero.

The liminf expected pulls divided by $\log T$ is therefore at least $a$. Taking $a\uparrow1/K$ and invoking the matching spectral policy of [1, Theorem 3] gives the value $1/K$ in the notation of its Open Problem 1. The argument covers horizon-dependent policies obeying the same consistency condition. It gives no conclusion for coherent queries in superposition over the arms, a different model.

## Direct check of attainability

Here is an alternative threshold using only types. Sample each arm once, using the spectral measurement throughout. At round $t\ge3$, for an arm with $l$ observations and empirical law $u$, use the largest mean over all laws $q'$ with
$$
 lD(u\|q')\le\log t+3\log\log t+(d+2)\log(l+1).
$$
Choose any arm of maximal index. On an infinite pre-sampled tape for the best arm the probability of excluding its true law at any sample size in round $t$ is at most $\sum_{l\ge1}(l+1)^{-2}/(t\log^3 t)$ by the type bound above. These probabilities are summable in $t$. Except on such rounds, a chosen suboptimal arm has its empirical information number at threshold $b$ at most the right hand side divided by $l$.

For fixed $\epsilon>0$ and $l\ge(1+\epsilon)\log T/K$, that quotient is at most $K-\delta_\epsilon$ for some $\delta_\epsilon>0$ uniformly for $3\le t\le T$ and large $T$, since $\log(l+1)/l$ tends to zero. By lower semicontinuity this requires $u$ outside a fixed neighborhood of $p$. Its tape probability is exponentially small in $l$ by finite-alphabet concentration, and each pre-pull count is used at most once on pulls of that arm. Summing shows that the expected count is at most $(1+\epsilon)\log T/K+O_\epsilon(1)$ for each fixed instance. This also verifies consistency of the policy.
