---
layout: bounce
title: "The sine-Gordon potential"
short: Sine-Gordon
potential: "V(x) = −4a³ cos(x/2a)"
status: complete
order: 3
script: /assets/research/bounces_check.py
summary: "A periodic potential with three saddles, and each one is an exact pair of kinks. The double instanton hops to the next well and gives +Γ. The instanton and anti-instanton make the complex bounce, which gives −Γ. The real bounce starts on the barrier and gives no rate without D → −D."
---

The potential is

$$
V(x) = -4a^3\cos\frac{x}{2a}, \qquad V' = 2a^2\sin\frac{x}{2a}, \qquad V'' = a\cos\frac{x}{2a}, \qquad V''' = -\tfrac12\sin\frac{x}{2a},
$$

with wells at $x = 4\pi a\,n$, barriers at $x = 2\pi a + 4\pi a\,n$, and barrier height $8a^3$. The normalisation is chosen so that the well curvature is $V''(0) = a$ and the rate at the untilted hilltop is $a$, playing the role of $2a$ in [the cubic](/research/bounces/cubic/). Kramers' rate over one barrier is

$$
\Gamma_K = \frac{a}{2\pi}\,e^{-8a^3/D} .
$$

Unlike the cubic there is a second well to escape *to*, and that changes the picture: there are three saddles, and they do three different jobs.

{% include sg-saddles.html %}

| | Saddle | Path | Separation of the two kinks | Contribution |
|---|---|---|---|---|
| 1 | Double instanton | well to the next well, real | $\theta^{\ast}$, real | $+\Gamma_K\,t$ |
| 2 | Instanton and anti-instanton (complex bounce) | well back to the same well, through infinity | $\theta^{\ast} \pm i\pi/\omega$ | $-\Gamma_K\,t$ |
| 3 | Real bounce | barrier back to the barrier, real | $\theta'$, real | none without $D \to -D$ |

The first two are the same pair of kinks with a real and a complex separation, and together they are the gain and the loss terms of the master equation for hopping along the lattice of wells. The third is the saddle the older literature used, and it fails here as it does in the cubic.

It helps to use the half-angle variable throughout:

$$
y = \frac{x}{4a}, \qquad \text{wells at } y = n\pi, \quad \text{barriers at } y = \tfrac{\pi}{2} + n\pi .
$$

## 1. Effective potential and first integral

$$
\Phi(x) = -4a^4\sin^2\frac{x}{2a} + 2Da\cos\frac{x}{2a} .
$$

The untilted part has hilltops of height zero at every well and every barrier; the Itô term lifts the well hilltops to $+2Da$ and lowers the barrier hilltops to $-2Da$. By periodicity all well hilltops are at exactly the same height, which is what makes the kink pair possible. The equation of motion and first integral:

$$
\ddot x = a^3\sin\frac{x}{a} + \frac{D}{2}\sin\frac{x}{2a}, \qquad \dot x^2 = 4a^4\sin^2\frac{x}{2a} - 2Da\cos\frac{x}{2a} + E .
$$

The hilltops are exactly at the wells and barriers, with no $O(D)$ shift, because $\Phi$ is a function of $\cos(x/2a)$ alone: $\Phi'$ carries a factor $\sin(x/2a)$. So $x_h = 0$ exactly, and

$$
E = \Phi(0) = 2Da, \qquad \omega^2 = -\tfrac12\Phi''(0) = a^2 + \frac{D}{4a} = a^2\kappa^2, \qquad \kappa \equiv \sqrt{1 + \delta^2}, \quad \delta^2 \equiv \frac{D}{4a^3} .
$$

$\delta$ is the small parameter of the problem: the noise strength relative to the barrier height, up to a factor.

## 2. Reduction to a quadrature

Substitute $u = x/2a$, then $y = u/2$, and use $\sin^2 u = 4\sin^2 y\cos^2 y$, $1 - \cos u = 2\sin^2 y$. At the well energy $E = 2Da$,

$$
\dot x^2 = 4a^4\sin^2 u + 2Da(1 - \cos u) = 16a^4\sin^2 y\,\big(\cos^2 y + \delta^2\big),
$$

so, with $\dot x = 4a\dot y$,

$$
\dot y = \pm\, a\,\sin y\,\sqrt{\cos^2 y + \delta^2} .
$$

With $c = \cos y$ this is $\int \dfrac{dc}{(1 - c^2)\sqrt{c^2 + \delta^2}} = \mp a\,t$, and the substitution $c = \delta\sinh\phi$ turns it into $\int \dfrac{d\phi}{1 - \delta^2\sinh^2\phi} = \dfrac{1}{\kappa}\,\mathrm{artanh}\big(\kappa\tanh\phi\big)$. Hence every solution at this energy satisfies

$$
\kappa\tanh\phi = \tanh\big(\kappa a(t - t_0)\big), \qquad \cos y = \delta\sinh\phi,
$$

and the three saddles are three choices of the complex constant $t_0$, together with the branch of the square root.

## 3. The turning points

$\Phi(x) = 2Da$ reduces to $\sin^2 y\,(\cos^2 y + \delta^2) = 0$: the wells themselves (the double roots), and

$$
\cos y = \pm i\delta, \qquad\text{i.e.}\qquad x_t = 2\pi a \pm 4a\,i\,\mathrm{arsinh}\,\delta = 2\pi a \pm 2i\sqrt{\frac{D}{a}} + O(D^{3/2}) .
$$

A conjugate pair a distance $\sim\sqrt D$ off the barrier, as in the cubic, but now sitting exactly above the barrier rather than slightly beyond it.

## 4. One kink, three pairs

The building block is the sine-Gordon kink,

$$
K(u) = 4a\arctan e^{u}, \qquad \cos\frac{K(u)}{2a} = -\tanh u ,
$$

which runs from a well ($K = 0$) to the barrier ($K = 2\pi a$) as $u$ goes from $-\infty$ to $+\infty$. At $D = 0$ the instanton is $K(at)$. In the variable $\cos(x/2a)$ a kink is exactly a $\tanh$, which is what makes this potential as tractable as the cubic, where the kink is a $\tanh$ in $x$ itself.

All three saddles are exact pairs of kinks. With

$$
\omega = a\kappa, \quad \kappa = \sqrt{1+\delta^2}, \qquad \omega' = a\kappa', \quad \kappa' = \sqrt{1-\delta^2}, \qquad \sinh\frac{\omega\theta^{\ast}}{2} = \frac1\delta, \qquad \sinh\frac{\omega'\theta'}{2} = \frac{\kappa'}{\delta},
$$

so that $\theta^{\ast} = \omega^{-1}\log(16a^3/D) + O(D)$ and likewise $\theta'$, they are

$$
\boxed{\;
\begin{aligned}
\textbf{1. Double instanton:}\quad & x = K\big(\omega(t + \tfrac12\theta)\big) + K\big(\omega(t - \tfrac12\theta)\big), && \theta = \theta^{\ast} \\[4pt]
\textbf{2. Complex bounce:}\quad & z = K\big(\omega(t + \tfrac12\theta)\big) - K\big(\omega(t - \tfrac12\theta)\big), && \theta = \theta^{\ast} \pm \frac{i\pi}{\omega} \\[4pt]
\textbf{3. Real bounce:}\quad & x = 2\pi a - \Big[K\big(\omega'(t + \tfrac12\theta')\big) - K\big(\omega'(t - \tfrac12\theta')\big)\Big], && \theta' \text{ real}
\end{aligned}\;}
$$

A kink plus a kink climbs from the well, crosses the barrier and carries on to the next well. A kink minus a kink climbs and comes back: an instanton followed by an anti-instanton. These are not approximations for well-separated kinks. They are the exact solutions of the equation of motion at every $D$, provided the rate is $\omega$ (or $\omega'$) and not $a$, and the separation takes the value shown. The only difference between the first two is the separation: the instanton and anti-instanton form a solution only when their separation is complex.

**In terms of tanh.** Taking the cosine turns each pair into a pair of $\tanh$ profiles:

$$
\boxed{\;
\begin{aligned}
\textbf{1 and 2:}\quad & \cos\frac{x}{2a} = 1 - \kappa\Big[\tanh\omega\big(t + \tfrac12\theta\big) - \tanh\omega\big(t - \tfrac12\theta\big)\Big], \qquad \theta = \theta^{\ast} \ \text{ or } \ \theta^{\ast} \pm \frac{i\pi}{\omega} \\[4pt]
\textbf{3:}\quad & \cos\frac{x}{2a} = -1 + \kappa'\Big[\tanh\omega'\big(t + \tfrac12\theta'\big) - \tanh\omega'\big(t - \tfrac12\theta'\big)\Big]
\end{aligned}\;}
$$

This is the form of the cubic's instanton and anti-instanton pair, $-1 - \tanh(\tau - \theta/2) + \tanh(\tau + \theta/2)$, with one change: the amplitude is $\kappa$ and the rate is $\omega$, both of which tend to their $D = 0$ values. In this variable the double instanton and the complex bounce are *one formula*. Shifting $\theta$ by $\pm i\pi/\omega$ shifts each argument by $\pm i\pi/2$, which turns $\tanh$ into $\coth$:

$$
\cos\frac{z}{2a} = 1 - \kappa\Big[\coth\omega\big(t + \tfrac12\theta^{\ast}\big) - \coth\omega\big(t - \tfrac12\theta^{\ast}\big)\Big] .
$$

It is real for real $t$, and it has poles at $t = \mp\tfrac12\theta^{\ast}$: the path goes through infinity twice.

![The three saddles of the sine-Gordon potential. Top row: x(t) for the double instanton, the complex bounce (real and imaginary parts) and the real bounce. Bottom row: cos(x/2a), with the two tanh or coth profiles that add up to it.](/assets/img/sg-three-saddles.png)

*Derivation.* For any $m$, $\arctan e^{u+m} + \arctan e^{u-m} = \tfrac{\pi}{2} + \arctan\dfrac{\sinh u}{\cosh m}$ and $\arctan e^{u+m} - \arctan e^{u-m} = \arctan\dfrac{\sinh m}{\cosh u}$. So the three pairs are $x = 2\pi a + 4a\arctan\big(\delta\sinh\omega t/\kappa\big)$, $z = 4a\arctan\big(\pm i\kappa/\delta\cosh\omega t\big)$ and $x = 4a\arctan\big(\delta\cosh\omega' t/\kappa'\big)$, which are the solutions of §2 for the three choices of $t_0$ and energy. The $\tanh$ form follows from $\tanh(u+v) - \tanh(u-v) = 2\sinh 2v/(\cosh 2u + \cosh 2v)$.

## 5. Case 1: the double instanton

Take $t_0$ real in §2. The solution is

$$
\cos\frac{x}{4a} = -\frac{\delta\sinh(\omega t)}{\sqrt{1 + \delta^2\cosh^2(\omega t)}}, \qquad\text{that is}\qquad x = 2\pi a + 4a\arctan\frac{\delta\sinh\omega t}{\kappa} ,
$$

which runs from the well $x = 0$ at $t = -\infty$ through the barrier at $t = 0$ to the next well $x = 4\pi a$ at $t = +\infty$. It is real, it has no turning point, and it is a kink followed by a kink: the first climbs with the help of the noise, the second runs down the far side for free. The stay near the barrier top lasts $\theta^{\ast} \approx \omega^{-1}\log(16a^3/D)$. As $D \to 0$ it tends to the classical double kink of the untilted problem.

Nothing goes wrong for this saddle. Its action is real, its fluctuation determinant is positive, its two kinks repel, and the integral over their separation converges on the real axis (§8). It gives Kramers' rate with a plus sign.

## 6. Case 2: the instanton and anti-instanton, the complex bounce

Now ask for a path that climbs and comes back to the same well. With a real separation the kink and the anti-kink attract, and there is no solution. With $\theta = \theta^{\ast} \pm i\pi/\omega$, equivalently $t_0 = \pm i\pi/2\omega$ in §2, there is:

$$
\cos\frac{x}{4a} = \frac{\delta\cosh(\omega t)}{\sqrt{\delta^2\sinh^2(\omega t) - 1}}, \qquad\text{that is}\qquad z = 4a\arctan\frac{\pm i\,\kappa}{\delta\cosh\omega t} .
$$

This is the complex bounce, and it does something the cubic one does not. The denominator vanishes at

$$
\omega t = \pm\,\mathrm{arsinh}\frac{1}{\delta} = \pm\tfrac12\omega\theta^{\ast} \equiv \pm\,\omega s_1, \qquad s_1 = \frac{1}{2\omega}\ln\frac{16a^3}{D} + O(D),
$$

so $\cos y$ has simple poles at two real times, and $y(t)$ itself goes to complex infinity there. Reading the formula from left to right in $t$:

- For $t < -s_1$: $\cos y > 1$, so $y$ is purely imaginary: $\mathrm{Re}\,x = 0$, the path sits over the *well* and moves along the imaginary axis from $x = 0$ at $t = -\infty$ out to infinity at $t = -s_1$.
- For $-s_1 < t < s_1$: $\cos y$ is imaginary, so $\mathrm{Re}\,y = \pi/2$: $\mathrm{Re}\,x = 2\pi a$, the path sits over the *barrier*, comes in from infinity, reaches the turning point $x_t = 2\pi a \pm 2i\sqrt{D/a}$ at $t = 0$, and goes back out to infinity at $t = s_1$.
- For $t > s_1$: back over the well, returning from infinity to $x = 0$ as $t \to +\infty$.

![The sine-Gordon complex bounce for four values of D: Re z steps between the well and the barrier, Im z has logarithmic spikes at the two jumps, and the path in the z-plane runs along the two vertical lines Re z = 0 and Re z = 2πa through infinity.](/assets/img/sg-complex-bounce.png)

The real part of $x(t)$ is a step function: $0$, then $2\pi a$ for a time $2s_1 = \theta^{\ast}$, then $0$. The jump is exactly half a period of $V$ for every $D$: it is not a small-$D$ artefact. The time spent over the barrier is the real part of the separation, and the imaginary part $\pm\pi/\omega$ is what lifts the path off the real line. Which side of each pole the imaginary part spikes to is the choice of which side of the pole the $t$-contour passes, the same choice as the $\pm i\pi$ in the action below; the figure takes the branch with $\operatorname{Im} z \le 0$ throughout, as in the thesis. The conjugate path has the imaginary parts reversed.

**Why it is nonetheless correct.** Three observations.

1. *It solves the equation of motion.* On each of the three intervals the closed form satisfies $\ddot x = -\tfrac12\Phi'(x)$ and conserves $E = 2Da$; numerically, with $a = 1$, $D = 0.05$, the finite-difference residual is about $10^{-5}$ away from the poles and the energy is conserved to the same order. The poles at $\pm s_1$ are singularities of $x(t)$ as a meromorphic function of $t$, not failures of the solution: in the variable $c = \cos y$, in which the first integral is polynomial, the solution is smooth across them.
2. *The action is finite, and its ambiguity is exactly $\pm i\pi$.* Near $t = s_1$ the closed form gives $\cos^2 y = 1 + \kappa^2/f(t)$ with $f = \delta^2\sinh^2(\omega t) - 1$ vanishing linearly, so $\cos y \sim (t - s_1)^{-1/2}$, $y \sim \pm\tfrac{i}{2}\ln\big(1/(t - s_1)\big)$, and the kinetic term has a double pole. Expanding the Laurent series one order further (the first integral makes $\dot x^2 = E - \Phi$ a rational function of $f$, so this is mechanical) gives

   $$
   \dot x^2 = -\frac{4a^2}{(t - s_1)^2} - \frac{D}{t - s_1} + O(1), \qquad \text{so}\qquad \frac{2\dot x^2 - E}{4D} = -\frac{2a^2}{D\,(t - s_1)^2} - \frac{1}{2\,(t - s_1)} + O(1) .
   $$

   The residue of the action density is exactly $-\tfrac12$ at each pole, independent of $D$ and $a$ (checked numerically by a contour integral around the pole: $-0.5000$ for $a = 1$, $D = 0.05$). The double-pole part integrates to a finite, well-defined number however the $t$-contour is deformed around $s_1$; the simple pole contributes $\pm i\pi$ depending on which side of it the contour passes. So the real part of $S$ is the finite part of the real-line integral, unambiguous, and $S$ as a whole is defined up to $\pm i\pi$ per pole. That is the same $\pm i\pi$ that labels complex saddles in the Behtash–Dunne–Schäfer–Sulejmanpasic–Ünsal framework, showing up here in the saddle itself. The two poles together give $0$ or $\pm 2\pi i$, so $e^{-S}$ is single-valued either way: the discontinuous bounce has a well-defined weight.
3. *Periodicity makes the jump invisible to the physics.* Every quantity that enters the escape rate is a function of $x$ only through $\cos(x/2a)$ and $\sin(x/2a)$, which are entire in $x$ and single-valued along the path. The jump in $\mathrm{Re}\,x$ by half a period is a jump between two points that the potential cannot distinguish from one another once $\mathrm{Im}\,x \to \infty$: $\cos(x/2a) \to \infty$ either way, and the path is continuous on the Riemann sphere of the natural variable $\cos(x/2a)$.

The discontinuity is a statement about the coordinate, not about the saddle. The $x$-plane is the wrong place to draw it; the $c$-plane is the right one, and there the complex bounce is as tame as the cubic's.

## 7. Case 3: the real bounce

There is no real turning point at the well energy, so there is no real bounce that starts at the well. There is one that starts at the barrier. At the barrier energy $E = \Phi(2\pi a) = -2Da$ the first integral becomes $\dot y^2 = a^2\cos^2 y\,(\sin^2 y - \delta^2)$, real where $\sin y > \delta$, and the same substitution (with $\delta^2 \to -\delta^2$ and $y \to \tfrac{\pi}{2} - y$) gives

$$
\sin\frac{x}{4a} = \frac{\delta}{\sqrt{1 - \kappa'^2\tanh^2(\omega' t)}}, \qquad\text{that is}\qquad x = 4a\arctan\frac{\delta\cosh\omega' t}{\kappa'} ,
$$

which leaves the barrier at $t = -\infty$, turns at $\sin y = \delta$ (a distance $4a\arcsin\delta \approx 2\sqrt{D/a}$ from the well, on the real axis) at $t = 0$, and returns to the barrier. As a pair it is an anti-kink followed by a kink, with a real separation $\theta'$. It exists only for $D < 4a^3$.

This is a perfectly real saddle, and it is the one that the older calculations used. It has three problems.

1. *It is the wrong path.* It starts and ends on the barrier. It describes a particle placed at the top that falls towards the well and climbs back, not a particle that leaves the well. The cubic has the same saddle, with the same defect.
2. *It is unstable.* Its fluctuation determinant is negative (§8): there is one soft direction along which the action decreases. That direction is the separation of the two kinks. The action as a function of the separation is $32a^3 + \mathcal V_{\rm RB}(\theta)$ with $\mathcal V_{\rm RB} = -64a^3e^{-\omega'\theta} - 4D\omega'\theta$, whose critical point is real but is a *maximum*, and the integral over $\theta$ along the real axis diverges at both ends.
3. *Its weight has the wrong dependence on $D$.* Its action is the complex bounce's with $D \to -D$ (§8), so $e^{-S/4D}$ is $e\,(16a^3/D)\,e^{-8a^3/D}$ where the complex bounce has $e^{-1}(D/16a^3)\,e^{-8a^3/D}$. Put into the first three factors of the rate formula of §9 as it stands, the real bounce gives an imaginary number of order $D^{-2}e^{-8a^3/D}$.

Replacing $D$ by $-D$ in its action, its determinant and its frequency turns every one of them into the corresponding expression for the complex bounce, and that substitution is how the rate used to be obtained. The complex bounce is what the substitution was standing in for, and it needs no substitution.

## 8. Actions, determinants and the quasi-zero mode

**Actions.** With $S = 2\int \dot x^2\,dt - HT = 4\int \sqrt{E - \Phi(x)}\,dx - HT$ along the half-path, all three saddles integrate in closed form. Writing $\sigma_\pm = \sqrt{1 \pm \delta^2}$,

$$
S_{\rm II} = -H_0 T + 32a^3\sigma_+ + 4D\log\frac{\sigma_+ + 1}{\sigma_+ - 1}, \qquad
S_{\rm CB} = -H_0 T + 32a^3\sigma_+ + 4D\log\frac{1+\sigma_+}{1-\sigma_+}, \qquad
S_{\rm RB} = -H_2 T + 32a^3\sigma_- - 4D\log\frac{1+\sigma_-}{1-\sigma_-} .
$$

The complex-bounce logarithm has a negative argument, and that is the whole of its imaginary part: $S_{\rm II} = \operatorname{Re} S_{\rm CB}$ exactly, and $\operatorname{Im} S_{\rm CB} = \pm 4\pi D$, the sign fixed by the choice of turning point. The real-bounce action is $S_{\rm CB}$ with $D \to -D$, term by term. Expanding in $D$, with $-HT$ dropped,

$$
S_{\rm CB} = 32a^3 + 4D \pm 4i\pi D + 4D\log\frac{16a^3}{D} + \frac{D^2}{4a^3} + O(D^3), \qquad
S_{\rm RB} = 32a^3 - 4D - 4D\log\frac{16a^3}{D} + \frac{D^2}{4a^3} + O(D^3),
$$

and $S_{\rm II}$ is $S_{\rm CB}$ without the $\pm 4i\pi D$. The $D\log(1/D)$ term is the interaction of the two kinks. Numerically, direct integration of $4\int\sqrt{E-\Phi}$ along a straight line from the well to the complex turning point reproduces $S_{\rm CB}$ to all printed digits, including the $4\pi D$, and the expansions are accurate to $O(D^3)$: the residual at $a=1$ falls from $10^{-3}$ at $D = 0.4$ to $2\times10^{-9}$ at $D = 0.005$.

**Fluctuation determinants.** The fluctuation operator about a saddle is $\hat{\mathcal M} = -d^2/dt^2 - \tfrac12\Phi''(x_{\rm cl})$, with the exact zero mode $\dot x_{\rm cl}$ removed and the result normalised by the free operator $-d^2/dt^2 + \omega_0^2$ at the hilltop. McKane and Tarlie's boundary-perturbation formula for the ratio of determinants, adapted to the stochastic action (which is four times the quantum one, hence a factor $-\tfrac14$), reduces in the $T \to \infty$ limit to

$$
\lim_{T\to\infty}\frac{1}{\langle\dot x_{\rm cl}|\dot x_{\rm cl}\rangle}\,\frac{\det{}'\hat{\mathcal M}}{\det\hat{\mathcal M}_0} = \frac{1}{2\omega_0\,\alpha_-\alpha_+}, \qquad \dot x_{\rm cl} \sim \alpha_-e^{\omega_0 t}\ (t\to-\infty), \quad \dot x_{\rm cl} \sim \alpha_+e^{-\omega_0 t}\ (t\to+\infty):
$$

only the asymptotic amplitudes of the zero mode are needed. For $x = 4a\arctan(A\cosh\omega t)$ the derivative is $4aA\omega\sinh\omega t/(1 + A^2\cosh^2\omega t)$, so $\alpha_\pm = \pm 8a\omega/A$ and $\alpha_-\alpha_+ = -64a^2\omega^2/A^2$; for the double instanton, with $\sinh$ in place of $\cosh$, the two amplitudes have the same sign. Putting in $A^2$ and $\omega^2$ gives closed forms:

$$
\frac{1}{\langle\dot x|\dot x\rangle}\frac{\det{}'\hat{\mathcal M}}{\det\hat{\mathcal M}_0}
= +\frac{D}{16\sqrt a\,(4a^3 + D)^{5/2}}\ \ \text{(double instanton and complex bounce)}, \qquad
= -\frac{D}{16\sqrt a\,(4a^3 - D)^{5/2}}\ \ \text{(real bounce)},
$$

both $\pm D/512a^8 + O(D^2)$. The double instanton is positive because its zero mode does not change sign. The complex bounce is positive too, even though its operator is not Hermitian. The real bounce is negative because its zero mode changes sign, the signature of the single soft unstable direction. The numbers from the master formula with the amplitudes read off the closed-form solutions agree with these expressions to all printed digits at $a = 1$, $D = 0.4$ and $D = 0.05$.

**The quasi-zero mode: two potentials, two contours.** Promote the separation of the two kinks to a collective coordinate $\theta$. The action of a pair from the well at separation $\theta$ is $S = 32a^3 + \mathcal V(\theta)$ with

$$
\mathcal V_\pm(\theta) = \pm\,64a^3\,e^{-\omega\theta} + 4D\omega\,\theta ,
$$

the upper sign for the kink plus kink (the double instanton, II) and the lower for the kink minus kink (the instanton and anti-instanton, IA). The $64a^3$ is four times the single-kink action $16a^3$, and the sign is the sign of the interaction: two kinks repel, a kink and an anti-kink attract. For II, $\mathcal V_+' = 0$ gives $e^{-\omega\theta^{\ast}} = D/16a^3$, so $\theta^{\ast} = \omega^{-1}\log(16a^3/D)$ and $\mathcal V_+(\theta^{\ast}) = 4D + 4D\log(16a^3/D)$, exactly the $O(D)$ terms of $S_{\rm II}$. For IA, $\mathcal V_-' = 0$ needs $e^{-\omega\theta} = -D/16a^3$: the critical points are complex, $\theta = \theta^{\ast} \pm i\pi/\omega$, and $\mathcal V_- = 4D + 4D\log(16a^3/D) \pm 4i\pi D$ there, exactly the $O(D)$ terms of $S_{\rm CB}$ including its imaginary part. These are the two separations of §4.

The two sectors then differ in one place only. The II integrand

$$
e^{-\mathcal V_+/4D} = e^{-\omega\theta}\exp\!\Big(-\frac{16a^3}{D}\,e^{-\omega\theta}\Big)
$$

decays at both ends of the real $\theta$-axis, double-exponentially to the left and exponentially to the right, $\operatorname{Im}\mathcal V_+ = 0$ along it, and $\theta^{\ast}$ is a minimum. The real line is already the Lefschetz thimble. With $\xi = e^{-\omega\theta}$,

$$
I^{\rm II}_{\rm QZM} = \int_{\mathbb R} d\theta\, e^{-\mathcal V_+/4D} = \frac{1}{\omega}\int_0^\infty d\xi\, e^{-(16a^3/D)\,\xi} = \frac{1}{\omega}\,\frac{D}{16a^3}\,\Gamma(1),
$$

exact. The IA integrand is the same expression with the sign of the double exponential reversed, and it blows up as $\theta \to -\infty$ on the real line: this is the divergence that was once forced to converge by flipping $D \to -D$ by hand. The steepest-descent contours through the complex critical points are the lines $\mathbb R \pm i\pi/\omega$, on which $e^{-\omega\theta}$ changes sign, the integrand becomes the II one again, and

$$
I^{\rm IA}_{\rm QZM} = e^{\mp i\pi}\,\frac{1}{\omega}\,\frac{D}{16a^3}\,\Gamma(1).
$$

Which sign contributes is fixed by the intersection numbers of the real line with the two dual thimbles, exactly as in [the cubic](/thimble/); the magnitude is the same as in the II sector. Neither integral is Gaussian. The Gaussian estimate at the critical point is $I_{\rm Gauss} = e^{-\mathcal V(\theta^{\ast})/4D}\sqrt{8\pi D/\mathcal V''(\theta^{\ast})} = \dfrac{D}{16a^3}\,\dfrac{\sqrt{2\pi}}{e\,\omega}$, so

$$
\frac{I_{\rm QZM}}{I_{\rm Gauss}} = \frac{e}{\sqrt{2\pi}}
$$

in both sectors: the same factor as in the cubic.

## 9. The assembled rate

The contribution of a saddle to the probability, relative to staying in the well, is

$$
\frac{1}{\sqrt{4\pi D}}\;\Big[\frac{1}{\langle\dot x|\dot x\rangle}\frac{\det{}'\hat{\mathcal M}}{\det\hat{\mathcal M}_0}\Big]^{-1/2}\; e^{-S'/4D}\;\frac{I_{\rm QZM}}{I_{\rm Gauss}}\;\times\; t ,
$$

where $S'$ is the action without $-HT$, the factor $t$ is the integral over the time at which the event happens, and the last ratio corrects the Gaussian treatment of the separation. To leading order in $D$ the four factors are

| Factor | Double instanton | Complex bounce |
|---|---|---|
| $1/\sqrt{4\pi D}$ | $\dfrac{1}{2\sqrt{\pi D}}$ | the same |
| determinant, $\big(D/512a^8\big)^{-1/2}$ | $\dfrac{16\sqrt2\,a^4}{\sqrt D}$ | the same |
| $e^{-S'/4D}$ | $\dfrac{D}{16a^3 e}\,e^{-8a^3/D}$ | $e^{\mp i\pi}$ times the same |
| $I_{\rm QZM}/I_{\rm Gauss}$ | $\dfrac{e}{\sqrt{2\pi}}$ | the same |
| **product** | $+\dfrac{a}{2\pi}\,e^{-8a^3/D}$ | $-\dfrac{a}{2\pi}\,e^{-8a^3/D}$ |

Every power of $D$ and every numerical factor cancels, the $e$ from the action against the $e$ from the quasi-zero mode, and what is left is Kramers' rate:

$$
\boxed{\;\text{double instanton: } +\Gamma_K\,t, \qquad \text{complex bounce: } -\Gamma_K\,t, \qquad \Gamma_K = \frac{a}{2\pi}\,e^{-8a^3/D} .\;}
$$

The phase $e^{\mp i\pi} = -1$ of the complex bounce is not a sign that anything has gone wrong, and the rate is not imaginary. The complex bounce enters the probability of still being in the well as $-\Gamma_K t$, and the $-1$ from the contour is precisely the minus sign in front of $\Gamma_K$: the instanton and anti-instanton *deplete* the well, and the thimble knows it. The double instanton enters the probability of being found in the next well as $+\Gamma_K t$. No $D \to -D$ is used anywhere, and there is no error factor.

**The two together.** A particle in well $n$ can hop right or left, each a double instanton, and it can bounce off the right or the left barrier, each a complex bounce. Summing over any number of events, the probabilities $P_n$ of the wells obey

$$
\frac{dP_n}{dt} = \underbrace{\Gamma_K\big(P_{n+1} + P_{n-1}\big)}_{\text{double instantons}} \;\underbrace{-\,2\Gamma_K P_n}_{\text{complex bounces}} ,
$$

a random walk on the lattice of wells. The real saddles supply the gain and the complex saddles supply the loss, and probability is conserved because the two have the same magnitude. The walk has diffusion constant $\Gamma_K(4\pi a)^2$, so the path integral predicts

$$
D_{\rm eff} = 8\pi a^3\,e^{-8a^3/D} .
$$

**Check against the exact result.** For a particle in a periodic potential the diffusion constant is known exactly (Lifson and Jackson): $D_{\rm eff} = D/\big(\langle e^{V/D}\rangle\langle e^{-V/D}\rangle\big)$, the averages taken over one period. For the cosine both averages are the Bessel function $I_0(4a^3/D)$, so

$$
D_{\rm eff}^{\rm exact} = \frac{D}{I_0(4a^3/D)^2} = 8\pi a^3\,e^{-8a^3/D}\Big(1 - \frac{D}{16a^3} + O(D^2)\Big).
$$

The leading term is the prediction, and the correction is the first term beyond the one-loop calculation done here.

| $D/a^3$ | exact $\div$ prediction | $1 - D/16a^3$ |
|---|---|---|
| 0.5 | 0.9670 | 0.9688 |
| 0.3 | 0.9807 | 0.9813 |
| 0.2 | 0.9873 | 0.9875 |
| 0.1 | 0.9937 | 0.9938 |

The same number follows from the exact mean first-passage time out of the interval between the two neighbouring wells, which the script computes as an independent check.

## 10. Comparison with the cubic

| | Cubic | Sine-Gordon |
|---|---|---|
| Kink | $\tanh$ in $x$ | $\tanh$ in $\cos(x/2a)$ |
| Hilltop shift | $x_h = -a - D/2a^2 + \dots$ | none: $x_h = 0$ exactly |
| Well energy | $4Da + O(D^2)$ | $2Da$ exactly |
| Rate $\omega$ | $\sqrt{6x_h^2 - 2a^2} \approx 2a$ | $a\sqrt{1 + D/4a^3}$ exactly |
| Turning points | $-x_h \pm i\sqrt{2(x_h^2 - a^2)}$ | $2\pi a \pm 4ai\,\mathrm{arsinh}\,\delta$ |
| Real bounce from well | no | no |
| Real bounce from barrier | yes, unstable | yes, unstable |
| Double instanton | no (nowhere to go) | yes, gives $+\Gamma_K t$ |
| Complex bounce | bounded, smooth | through infinity, $\mathrm{Re}\,x$ discontinuous |
| Separation of the pair | $\omega^{-1}\big[\ln(8a^3/D) \pm i\pi\big]$ | $\omega^{-1}\big[\ln(16a^3/D) \pm i\pi\big]$ |
| Quasi-zero-mode factor | $e/\sqrt{2\pi}$ | $e/\sqrt{2\pi}$ |
| Result | $-\Gamma_K t$ | $-\Gamma_K t$ and $+\Gamma_K t$ |
