"""Figure for https://vedan1999.github.io/research/bounces/sine-gordon/ : the three saddles of the
sine-Gordon potential as kink pairs, in x(t) and in the variable C = cos(x/2a), where each kink is a tanh.

Run:  python sg_figures.py      (writes ../img/sg-three-saddles.png)
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

a, D = 1.0, 0.05
delta = np.sqrt(D/(4*a**3)); kap = np.sqrt(1 + delta**2); om = kap*a; kp = np.sqrt(1 - delta**2); omp = kp*a
th = 2*np.arcsinh(1/delta)/om; thp = 2*np.arcsinh(kp/delta)/omp
t = np.linspace(-9, 9, 6001)
RE, IM, INK, MUT = "#ffa160", "#5fd6e8", "#f2efe8", "#8f8a7f"
plt.rcParams.update({"font.family": "serif", "mathtext.fontset": "cm", "font.size": 11, "text.color": INK, "axes.labelcolor": MUT,
                     "axes.edgecolor": MUT, "xtick.color": MUT, "ytick.color": MUT, "figure.facecolor": "black", "axes.facecolor": "black", "savefig.facecolor": "black"})
fig, ax = plt.subplots(2, 3, figsize=(13.2, 6.6), sharex=True)

def levels(axis, labs):
    for y, lab in labs:
        axis.axhline(y, color=MUT, lw=0.6, ls="--"); axis.text(-8.8, y + 0.25, lab, color=MUT, fontsize=9)

# 1. double instanton
x = 4*a*(np.arctan(np.exp(om*(t + th/2))) + np.arctan(np.exp(om*(t - th/2))))
ax[0, 0].plot(t, x, color=RE, lw=2.2); levels(ax[0, 0], [(0, "well"), (2*np.pi*a, "barrier"), (4*np.pi*a, "next well")])
ax[0, 0].set_title("1. Double instanton: on to the next well", color=INK, fontsize=12)
ax[1, 0].set_title(r"two kinks, separation $\theta=\theta^*$ real", color=MUT, fontsize=10.5)
A, B = -kap*np.tanh(om*(t + th/2)), kap*np.tanh(om*(t - th/2))
ax[1, 0].plot(t, A, color=RE, lw=1.4, ls="--", zorder=3, label=r"$-\kappa\tanh\omega(t+\theta/2)$"); ax[1, 0].plot(t, B, color=IM, lw=1.4, ls="--", zorder=3, label=r"$+\kappa\tanh\omega(t-\theta/2)$")
ax[1, 0].plot(t, 1 + A + B, color=INK, lw=3.2, zorder=1, label=r"$\cos(x/2a)$")

# 2. instanton-anti-instanton: the complex bounce (theta -> theta + i pi/omega)
q = kap/(delta*np.cosh(om*t)); inside = q > 1
re = np.where(inside, 2*np.pi*a, 0.0); im = -4*a*np.arctanh(np.minimum(q, 1/q).clip(max=1 - 1e-12))
ax[0, 1].plot(t, re, color=RE, lw=2.2, label="Re $x$"); ax[0, 1].plot(t, im, color=IM, lw=1.6, label="Im $x$")
levels(ax[0, 1], [(0, "well"), (2*np.pi*a, "barrier")]); ax[0, 1].legend(loc="lower center", frameon=False, fontsize=9, ncol=2)
ax[0, 1].set_title("2. Instanton, anti-instanton: the complex bounce", color=INK, fontsize=12)
with np.errstate(divide="ignore", invalid="ignore"):
    A, B = -kap/np.tanh(om*(t + th/2)), kap/np.tanh(om*(t - th/2)); C = 1 + A + B
for arr in (A, B, C): arr[np.abs(arr) > 6] = np.nan
ax[1, 1].plot(t, A, color=RE, lw=1.4, ls="--", zorder=3, label=r"$-\kappa\coth\omega(t+\theta^*/2)$"); ax[1, 1].plot(t, B, color=IM, lw=1.4, ls="--", zorder=3, label=r"$+\kappa\coth\omega(t-\theta^*/2)$")
ax[1, 1].plot(t, C, color=INK, lw=3.2, zorder=1, label=r"$\cos(x/2a)$")
ax[1, 1].set_title(r"the same pair with $\theta=\theta^*\pm i\pi/\omega$: each tanh becomes a coth", color=MUT, fontsize=10.5)

# 3. real bounce from the barrier
x = 2*np.pi*a - 4*a*(np.arctan(np.exp(omp*(t + thp/2))) - np.arctan(np.exp(omp*(t - thp/2))))
ax[0, 2].plot(t, x, color=RE, lw=2.2); levels(ax[0, 2], [(0, "well"), (2*np.pi*a, "barrier")])
ax[0, 2].set_title("3. Real bounce: starts and ends on the barrier", color=INK, fontsize=12)
A, B = kp*np.tanh(omp*(t + thp/2)), -kp*np.tanh(omp*(t - thp/2))
ax[1, 2].plot(t, A, color=RE, lw=1.4, ls="--", zorder=3, label=r"$+\kappa'\tanh\omega'(t+\theta'/2)$"); ax[1, 2].plot(t, B, color=IM, lw=1.4, ls="--", zorder=3, label=r"$-\kappa'\tanh\omega'(t-\theta'/2)$")
ax[1, 2].plot(t, -1 + A + B, color=INK, lw=3.2, zorder=1, label=r"$\cos(x/2a)$")
ax[1, 2].set_title(r"anti-kink then kink, separation $\theta'$ real", color=MUT, fontsize=10.5)

for j in range(3):
    ax[0, j].set_ylim(-9.5 if j == 1 else -1.5, 14.2); ax[1, j].set_xlabel("$t$")
    ax[1, j].set_ylim(-2.2, 3.4 if j == 1 else 2.6); ax[1, j].legend(loc="center" if j == 1 else "upper center", frameon=False, fontsize=8.5, ncol=1)
    ax[1, j].axhline(1, color=MUT, lw=0.5, ls=":"); ax[1, j].axhline(-1, color=MUT, lw=0.5, ls=":")
ax[0, 0].set_ylabel("$x(t)$"); ax[1, 0].set_ylabel(r"$\cos(x/2a)$")
fig.tight_layout(); fig.savefig("../img/sg-three-saddles.png", dpi=150)
