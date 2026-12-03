"""Small calorically-perfect-gas toolkit used to generate plots and check
worked numbers in content/aero. Equation numbers refer to Anderson,
Fundamentals of Aerodynamics, 6th ed."""
import numpy as np
from scipy.optimize import brentq

G = 1.4

def T0_T(M, g=G):            # (8.40)
    return 1 + (g - 1) / 2 * M**2

def p0_p(M, g=G):            # (8.42)
    return T0_T(M, g) ** (g / (g - 1))

def rho0_rho(M, g=G):        # (8.43)
    return T0_T(M, g) ** (1 / (g - 1))

def A_Astar(M, g=G):         # (10.32)
    return np.sqrt((1 / M**2) * ((2 / (g + 1)) * T0_T(M, g)) ** ((g + 1) / (g - 1)))

def M_from_A(ratio, supersonic, g=G):
    lo, hi = (1.0, 50.0) if supersonic else (1e-6, 1.0)
    return brentq(lambda M: A_Astar(M, g) - ratio, lo, hi)

def ns_M2(M1, g=G):          # (8.59)
    return np.sqrt((1 + (g - 1) / 2 * M1**2) / (g * M1**2 - (g - 1) / 2))

def ns_p2_p1(M1, g=G):       # (8.65)
    return 1 + 2 * g / (g + 1) * (M1**2 - 1)

def ns_rho2_rho1(M1, g=G):   # (8.61)
    return (g + 1) * M1**2 / (2 + (g - 1) * M1**2)

def ns_T2_T1(M1, g=G):       # (8.67)
    return ns_p2_p1(M1, g) / ns_rho2_rho1(M1, g)

def ns_p02_p01(M1, g=G):     # from (8.68), (8.73)
    M2 = ns_M2(M1, g)
    return ns_p2_p1(M1, g) * p0_p(M2, g) / p0_p(M1, g)

def rayleigh_pitot(M1, g=G): # (8.80): p0,2 / p1
    return (((g + 1)**2 * M1**2) / (4 * g * M1**2 - 2 * (g - 1))) ** (g / (g - 1)) * (1 - g + 2 * g * M1**2) / (g + 1)

def theta_from_beta(M1, beta, g=G):   # (9.23), radians
    return np.arctan(2 / np.tan(beta) * (M1**2 * np.sin(beta)**2 - 1) / (M1**2 * (g + np.cos(2 * beta)) + 2))

def beta_weak(M1, theta, g=G):
    mu = np.arcsin(1 / M1)
    bs = np.linspace(mu + 1e-6, np.pi / 2, 4000)
    th = theta_from_beta(M1, bs, g)
    i = np.argmax(th)
    if theta > th[i]:
        return np.nan                       # detached
    return brentq(lambda b: theta_from_beta(M1, b, g) - theta, mu + 1e-9, bs[i])

def theta_max(M1, g=G):
    mu = np.arcsin(1 / M1)
    bs = np.linspace(mu + 1e-6, np.pi / 2, 4000)
    return np.max(theta_from_beta(M1, bs, g))

def nu(M, g=G):              # (9.42), radians
    k = np.sqrt((g + 1) / (g - 1))
    return k * np.arctan(np.sqrt((M**2 - 1) / k**2)) - np.arctan(np.sqrt(M**2 - 1))

def M_from_nu(nu_val, g=G):
    return brentq(lambda M: nu(M, g) - nu_val, 1.0, 50.0)

def cp_crit(Minf, g=G):      # (11.59)
    return 2 / (g * Minf**2) * ((2 + (g - 1) * Minf**2) / (g + 1)) ** (g / (g - 1)) - 2 / (g * Minf**2)

def cp_pg(cp0, M):           # (11.51)
    return cp0 / np.sqrt(1 - M**2)

def cp_kt(cp0, M):           # (11.54)
    b = np.sqrt(1 - M**2)
    return cp0 / (b + M**2 / (1 + b) * cp0 / 2)

def cp_laitone(cp0, M, g=G): # (11.55)
    b = np.sqrt(1 - M**2)
    return cp0 / (b + M**2 * (1 + (g - 1) / 2 * M**2) / (2 * b) * cp0)
