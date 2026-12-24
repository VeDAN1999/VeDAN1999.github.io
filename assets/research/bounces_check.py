"""Numerical check of the closed-form saddles on
https://vedan1999.github.io/research/bounces/

For each closed form x(t) we substitute into the equation of motion
    x'' = -Phi'(x)/2,   Phi = -V'^2 + 2 D V''
and the first integral x'^2 + Phi(x) = E, by finite differences on a
fine real-t grid (away from any singularities), and report the maximum
residual. For the sine-Gordon complex bounce we also compute the Laurent
coefficients of the action density at the pole by a contour integral.

Run:  python bounces_check.py
"""
import numpy as np
from scipy.optimize import brentq


def residuals(x, t, rhs, Phi, E, mask=None):
    dt = t[1] - t[0]
    xd = np.gradient(x, dt)
    xdd = np.gradient(xd, dt)
    r = np.abs(xdd - rhs(x))
    e = np.abs(xd**2 + Phi(x) - E)
    if mask is None:
        mask = np.ones_like(t, dtype=bool)
    mask = mask.copy(); mask[:200] = False; mask[-200:] = False
    return r[mask].max(), e[mask].max()


# ---------------------------------------------------------------- cubic
def cubic(a=1.0, D=0.05):
    print(f"\n== cubic  V = -x^3/3 + a^2 x   (a={a}, D={D})")
    Phi = lambda x: -(a*a - x*x)**2 - 4*D*x
    rhs = lambda x: -2*x*(a*a - x*x) + 2*D
    xh = brentq(lambda x: x*(a*a - x*x) - D, -1.5*a, -0.5*a)   # hilltop near the well
    om = np.sqrt(6*xh**2 - 2*a*a)
    E = Phi(xh)
    xt = -xh + 1j*np.sqrt(2*(xh*xh - a*a))                      # turning point
    beta, gamma = 4*xh, om*om
    w0 = beta + 2*gamma/(xt - xh)
    x_of_t = lambda t: xh + 4*gamma*(w0*np.exp(-om*t))/((w0*np.exp(-om*t) - beta)**2 - 4*gamma)

    print(f"  x_h = {xh:.6f}   omega = {om:.6f}   E = {E:.6f}   x_t = {xt:.6f}")
    print(f"  check: Phi(x_t) - E = {abs(Phi(xt) - E):.1e}   x(0) - x_t = {abs(x_of_t(0.0) - xt):.1e}")
    t = np.linspace(-6, 6, 40001)
    r, e = residuals(x_of_t(t), t, rhs, Phi, E)
    print(f"  complex bounce: max |x'' - rhs| = {r:.1e}, max |energy - E| = {e:.1e}")
    return r < 1e-4 and e < 1e-5


# ----------------------------------------------------------- sine-Gordon
def sine_gordon(a=1.0, D=0.05):
    print(f"\n== sine-Gordon  V = -4a^3 cos(x/2a)   (a={a}, D={D})")
    delta = np.sqrt(D/(4*a**3)); kappa = np.sqrt(1 + delta**2); om = kappa*a
    Phi = lambda x: -4*a**4*np.sin(x/(2*a))**2 + 2*D*a*np.cos(x/(2*a))
    rhs = lambda x: a**3*np.sin(x/a) + 0.5*D*np.sin(x/(2*a))
    E_well, E_bar = Phi(0.0), Phi(2*np.pi*a)
    print(f"  delta = {delta:.5f}  omega = {om:.6f}  E_well = {E_well:.4f}  E_barrier = {E_bar:.4f}")
    ok = True

    # kink pair
    t = np.linspace(-8, 8, 80001)
    c = delta*np.sinh(om*t)/np.sqrt(1 + delta**2*np.cosh(om*t)**2)
    x = 4*a*np.arccos(c.astype(complex))
    r, e = residuals(x, t, rhs, Phi, E_well)
    print(f"  kink pair:      x(-8)={x[0].real:.3f} -> x(8)={x[-1].real:.3f};  residual {r:.1e}, energy {e:.1e}")
    ok &= r < 1e-4 and e < 1e-5

    # real bounce from the barrier
    kp = np.sqrt(1 - delta**2); omp = kp*a
    s = delta/np.sqrt(1 - kp**2*np.tanh(omp*t)**2)
    x = 4*a*np.arcsin(s)
    r, e = residuals(x, t, rhs, Phi, E_bar)
    print(f"  real bounce:    turns at x(0)={x[len(t)//2]:.4f} (4a arcsin delta = {4*a*np.arcsin(delta):.4f}); residual {r:.1e}, energy {e:.1e}")
    ok &= r < 1e-4 and e < 1e-5

    # complex bounce, with poles at +-s1
    s1 = np.arcsinh(1/delta)/om
    c = delta*np.cosh(om*t)/np.sqrt(delta**2*np.sinh(om*t)**2 - 1 + 0j)
    x = 4*a*np.arccos(c)
    mask = np.abs(np.abs(t) - s1) > 0.35
    r, e = residuals(x, t, rhs, Phi, E_well, mask)
    i0 = len(t)//2
    print(f"  complex bounce: poles at t = +-{s1:.4f}; x(0) = {x[i0]:.4f} (barrier 2 pi a = {2*np.pi*a:.4f}, Im 2 sqrt(D/a) = {2*np.sqrt(D/a):.4f})")
    print(f"                  Re x between poles = {x[np.abs(t) < s1 - 0.1].real.mean():.4f}, outside = {x[np.abs(t) > s1 + 0.1].real.mean():.4f}")
    print(f"                  residual {r:.1e}, energy {e:.1e}  (grid excludes +-0.35 around each pole)")
    ok &= r < 1e-3 and e < 1e-4

    # Laurent coefficients of the action density L = (2 x'^2 - E)/4D at the pole t = s1
    Phi_c2 = lambda c2: -16*a**4*(1 - c2)*c2 + 2*D*a*(2*c2 - 1)       # Phi as a function of cos^2(x/4a)
    xdot2 = lambda z: E_well - Phi_c2(delta**2*np.cosh(om*z)**2/(delta**2*np.sinh(om*z)**2 - 1))
    rad = 1e-3; th = np.linspace(0, 2*np.pi, 40001); z = s1 + rad*np.exp(1j*th); dz = 1j*rad*np.exp(1j*th)
    L = (2*xdot2(z) - E_well)/(4*D)
    res = np.trapezoid(L*dz, th)/(2j*np.pi)
    c2 = np.trapezoid(L*(z - s1)*dz, th)/(2j*np.pi)
    print(f"  action density at the pole: coefficient of 1/(t-s1)^2 = {c2.real:.4f} (predicted {-2*a*a/D:.4f}), residue = {res.real:.4f} (predicted -0.5)")
    ok &= abs(res.real + 0.5) < 1e-6 and abs(c2.real + 2*a*a/D) < 1e-6
    return ok


# ------------------------------------------- sine-Gordon: the three saddles as kink pairs
def sine_gordon_pairs(a=1.0, D=0.05):
    """The kink is K(u) = 4a arctan(e^u), for which cos(K/2a) = -tanh(u).
    II:  x = K(w(t+th/2)) + K(w(t-th/2)),            th real,  sinh(w th/2) = 1/delta
    IA:  z = K(w(t+th/2)) - K(w(t-th/2)),            th -> th + i pi/w   (the complex bounce)
    RB:  x = 2 pi a - [K(w'(t+th'/2)) - K(w'(t-th'/2))],  th' real, sinh(w' th'/2) = kappa'/delta
    and in the variable C = cos(x/2a) each is a pair of tanh profiles."""
    print(f"\n== sine-Gordon as kink pairs   (a={a}, D={D})")
    delta = np.sqrt(D/(4*a**3)); kap = np.sqrt(1 + delta**2); om = kap*a; kp = np.sqrt(1 - delta**2); omp = kp*a
    K = lambda u: 4*a*np.arctan(np.exp(u))
    t = np.linspace(-9, 9, 36001); ok = True
    th = 2*np.arcsinh(1/delta)/om; thp = 2*np.arcsinh(kp/delta)/omp
    # II against the closed form of the page (which runs the other way in t)
    x = K(om*(t + th/2)) + K(om*(t - th/2))
    c = -delta*np.sinh(om*t)/np.sqrt(1 + delta**2*np.cosh(om*t)**2)
    e1 = np.abs(np.cos(x/(4*a)) - c).max()
    C = 1 - kap*(np.tanh(om*(t + th/2)) - np.tanh(om*(t - th/2)))
    e2 = np.abs(np.cos(x/(2*a)) - C).max()
    print(f"  II : theta* = {th:.5f} (log(16a^3/D)/omega = {np.log(16*a**3/D)/om:.5f});  kink-sum vs closed form {e1:.1e};  tanh pair {e2:.1e}")
    ok &= e1 < 1e-12 and e2 < 1e-12
    # IA: the same pair with theta -> theta + i pi/omega, against the closed form cos(x/4a) = delta cosh/sqrt(delta^2 sinh^2 - 1)
    thc = th + 1j*np.pi/om
    z = 4*a*(np.arctan(np.exp(om*(t + thc/2))) - np.arctan(np.exp(om*(t - thc/2))))
    Cz = np.cos(z/(2*a)); Ccl = 2*(delta**2*np.cosh(om*t)**2/(delta**2*np.sinh(om*t)**2 - 1)) - 1
    m = np.abs(np.abs(t) - th/2) > 0.05
    e1 = (np.abs(Cz - Ccl)/np.abs(Ccl))[m].max()
    C = 1 - kap*(np.tanh(om*(t + thc/2)) - np.tanh(om*(t - thc/2)))
    Cc = 1 - kap*(1/np.tanh(om*(t + th/2)) - 1/np.tanh(om*(t - th/2)))
    e2 = (np.abs(C - Ccl)/np.abs(Ccl))[m].max(); e3 = (np.abs(Cc - Ccl)/np.abs(Ccl))[m].max()
    print(f"  IA : theta = theta* + i pi/omega;  kink-difference vs closed form {e1:.1e};  tanh pair {e2:.1e};  coth pair {e3:.1e};  Re z(0) = {z[len(t)//2].real:.4f}")
    ok &= e1 < 1e-9 and e2 < 1e-9 and e3 < 1e-9
    # RB
    x = 2*np.pi*a - (K(omp*(t + thp/2)) - K(omp*(t - thp/2)))
    s = delta/np.sqrt(1 - kp**2*np.tanh(omp*t)**2)
    e1 = np.abs(np.sin(x/(4*a)) - s).max()
    C = -1 + kp*(np.tanh(omp*(t + thp/2)) - np.tanh(omp*(t - thp/2)))
    e2 = np.abs(np.cos(x/(2*a)) - C).max()
    print(f"  RB : theta' = {thp:.5f};  kink pair vs closed form {e1:.1e};  tanh pair {e2:.1e}")
    ok &= e1 < 1e-12 and e2 < 1e-12
    return ok


def sine_gordon_rate(a=1.0):
    """Assemble the rate from the action, the determinant and the quasi-zero mode, and compare the
    resulting hopping with the exact diffusion constant of a particle in a periodic potential,
    D_eff = D / (<e^{V/D}> <e^{-V/D}>) = D / I0(4a^3/D)^2   (Lifson and Jackson)."""
    from scipy.special import ive
    from scipy.integrate import quad
    print(f"\n== sine-Gordon: the assembled rate   (a={a})")
    ok = True
    for D in (0.5, 0.3, 0.2, 0.1):
        sp = np.sqrt(1 + D/(4*a**3)); S = 32*a**3*sp + 4*D*np.log((sp + 1)/(sp - 1))          # action without -HT
        det = D/(16*np.sqrt(a)*(4*a**3 + D)**2.5)                                              # (1/<x'|x'>) det'/det0
        om = a*sp; qzm_exact = D/(16*a**3*om)                                                  # int exp(-V_+/4D) dtheta
        thst = np.log(16*a**3/D)/om; Vst = 4*D + 4*D*np.log(16*a**3/D)
        qzm_gauss = np.exp(-Vst/(4*D))*np.sqrt(2*np.pi*4*D/(4*D*om**2))
        gam = (1/np.sqrt(4*np.pi*D))*det**-0.5*np.exp(-S/(4*D))*(qzm_exact/qzm_gauss)
        kram = a/(2*np.pi)*np.exp(-8*a**3/D)
        z = 4*a**3/D; L = 4*np.pi*a
        Deff_exact = D/(ive(0, z)**2*np.exp(2*z))
        # the same thing from the mean first-passage time out of (-L, L): tau = L^2 / (2 D_eff)
        inner = lambda x: quad(lambda y: np.exp(-(-4*a**3*np.cos(y/(2*a)) + 4*a**3)/D), 0, x)[0]
        tau = quad(lambda x: np.exp((-4*a**3*np.cos(x/(2*a)) - 4*a**3)/D)*inner(x), 0, L, limit=200)[0]/D*np.exp(8*a**3/D)
        print(f"  D={D}:  assembled/Kramers = {gam/kram:.5f};  I_QZM/I_Gauss = {qzm_exact/qzm_gauss:.5f} (e/sqrt(2 pi) = {np.e/np.sqrt(2*np.pi):.5f});"
              f"  exact D_eff / (Gamma_K L^2) = {Deff_exact/(kram*L*L):.5f} (1 - D/16a^3 = {1 - D/(16*a**3):.5f});  MFPT check {L*L/(2*tau)/Deff_exact:.6f}")
        ok &= abs(qzm_exact/qzm_gauss - np.e/np.sqrt(2*np.pi)) < 1e-12 and abs(L*L/(2*tau)/Deff_exact - 1) < 1e-6
    return ok


if __name__ == "__main__":
    ok = cubic() & sine_gordon() & sine_gordon_pairs() & sine_gordon_rate()
    print("\nOK" if ok else "\nMISMATCH")
