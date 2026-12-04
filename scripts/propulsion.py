"""Propulsion relations used for plots and worked numbers in content/prop.
Equation numbers refer to Hill & Peterson, Mechanics and Thermodynamics of
Propulsion, 2nd ed. (1992). Perfect gas, constant specific heats per component."""
import numpy as np
from scipy.optimize import brentq

R_AIR = 287.0
G0 = 9.80665

def cp(g, R=R_AIR):
    return g * R / (g - 1)

# ---------------------------------------------------------------- efficiencies
def eta_propulsive(u, ue):                 # (5.9), single stream, f << 1, pe = pa
    return 2 * u / (u + ue)

# ---------------------------------------------------------------- ideal ramjet
def ideal_ramjet(M, Ta, T04, QR=45e6, g=1.4, R=R_AIR):
    """Ideal ramjet (isentropic diffuser and nozzle, Me = M, pe = pa).
    Returns specific thrust (N per kg/s), f, TSFC (kg/(N s)), eta_th, eta_p."""
    a = np.sqrt(g * R * Ta); u = M * a
    T0a = Ta * (1 + (g - 1) / 2 * M**2)
    c = cp(g, R)
    f = (T04 / T0a - 1) / (QR / (c * T0a) - T04 / T0a)          # (5.26)
    ue = np.sqrt(T04 / T0a) * u                                    # (5.24)
    F = (1 + f) * ue - u                                           # (5.23)
    eta_th = 1 - Ta / T0a
    return dict(u=u, ue=ue, f=f, F=F, TSFC=f / F, eta_th=eta_th, eta_p=eta_propulsive(u, ue))

# ---------------------------------------------------------------- turbojet
TABLE_5_1 = dict(eta_d=0.97, g_d=1.40, eta_c=0.85, g_c=1.37, eta_b=1.00, g_b=1.35,
                 eta_t=0.90, g_t=1.33, eta_n=0.98, g_n=1.36, QR=45e6)

def turbojet(M, pa, Ta, prc, T04, p = TABLE_5_1, pb=1.0, R=R_AIR):
    """Nonideal turbojet, Hill & Peterson section 5.4 procedure, steps 1-7.
    pb = burner stagnation pressure ratio p04/p03 (Table 5.1 does not list one; 1.0 assumed).
    Returns dict with f, ue, specific thrust F/ma (N s/kg) and TSFC (kg/(N s))."""
    g = p["g_d"]; u = M * np.sqrt(g * R * Ta)
    T02 = Ta * (1 + (g - 1) / 2 * M**2)                                         # (5.37)
    p02 = pa * (1 + p["eta_d"] * (T02 / Ta - 1)) ** (g / (g - 1))               # (5.38)
    gc = p["g_c"]
    p03 = prc * p02                                                             # (5.39)
    T03 = T02 * (1 + (prc ** ((gc - 1) / gc) - 1) / p["eta_c"])                 # (5.40)
    cpb = cp(p["g_b"], R)
    f = (T04 / T03 - 1) / (p["QR"] / (cpb * T03) - T04 / T03)                   # (5.41)
    p04 = pb * p03                                                              # (5.42)
    T05 = T04 - (T03 - T02)                                                     # (5.44)
    gt = p["g_t"]
    p05 = p04 * (1 - (1 - T05 / T04) / p["eta_t"]) ** (gt / (gt - 1))
    gn = p["g_n"]
    ue = np.sqrt(2 * p["eta_n"] * cp(gn, R) * T05 * (1 - (pa / p05) ** ((gn - 1) / gn)))  # (5.45)
    F = (1 + f) * ue - u                                                        # (5.35)
    return dict(u=u, T02=T02, p02=p02, T03=T03, p03=p03, f=f, T05=T05, p05=p05, ue=ue, F=F, TSFC=f / F)

# ---------------------------------------------------------------- rockets
def ueq(mdot, ue, pe, pa, Ae):            # (10.5)
    return ue + (pe - pa) * Ae / mdot

def delta_u(ueq, MR, g=0.0, tb=0.0, theta=0.0):   # (10.11), (10.13)
    return ueq * np.log(MR) - g * np.cos(theta) * tb

def mass_ratio(lam, eps):                 # (10.24)  R = (1 + lam) / (eps + lam)
    return (1 + lam) / (eps + lam)

def multistage_payload_fraction(du_total, ue, eps, n):
    """Identical stages (same ue, eps, lam): find lam so n*ue*ln((1+lam)/(eps+lam)) = du;
    payload fraction ML/M01 = (lam/(1+lam))**n  (10.33)-(10.36)."""
    target = du_total / (n * ue)
    if np.log(1 / eps) <= target:
        return np.nan
    lam = brentq(lambda L: np.log((1 + L) / (eps + L)) - target, 1e-12, 1e6)
    return (lam / (1 + lam)) ** n

def ue_ideal(T0, Mw, g, pe_p0):            # (11.3)
    Ru = 8314.46
    return np.sqrt(2 * g / (g - 1) * Ru * T0 / Mw * (1 - pe_p0 ** ((g - 1) / g)))

def cstar(T0, Mw, g):                       # (11.9)
    Ru = 8314.46
    Gam = np.sqrt(g) * (2 / (g + 1)) ** ((g + 1) / (2 * (g - 1)))
    return np.sqrt(Ru * T0 / Mw) / Gam

def area_ratio(M, g):
    return np.sqrt((1 / M**2) * ((2 / (g + 1)) * (1 + (g - 1) / 2 * M**2)) ** ((g + 1) / (g - 1)))

def pe_p0_from_area(eps_area, g):
    if eps_area <= 1.0:
        Me = 1.0
    else:
        Me = brentq(lambda M: area_ratio(M, g) - eps_area, 1.0 + 1e-9, 60)
    return (1 + (g - 1) / 2 * Me**2) ** (-g / (g - 1)), Me

def CF(eps_area, g, pa_p0):                # (11.11)
    pe_p0, _ = pe_p0_from_area(eps_area, g)
    mom = np.sqrt(2 * g**2 / (g - 1) * (2 / (g + 1)) ** ((g + 1) / (g - 1)) * (1 - pe_p0 ** ((g - 1) / g)))
    return mom + (pe_p0 - pa_p0) * eps_area

def lambda_conical(alpha):                 # (11.14) divergence factor
    return (1 + np.cos(alpha)) / 2

# ---------------------------------------------------------------- orbits
MU_EARTH = 3.986004418e14
R_EARTH = 6.371e6

def v_circ(r, mu=MU_EARTH):               # (10.61)
    return np.sqrt(mu / r)

def v_esc(r, mu=MU_EARTH):                # (10.60)
    return np.sqrt(2 * mu / r)
