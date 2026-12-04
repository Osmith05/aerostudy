"""Plots for the Propulsion course (content/prop/img).
Run from the repo root:  python scripts/make_prop_plots.py   (numpy, scipy, matplotlib)"""
import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from propulsion import *  # noqa

BG, FG, MUTED, GRID = "#121416", "#dadfe4", "#8d959f", "#2a2f35"
CORAL, AMBER, TEAL, SKY, LIME, ROSE = "#ec7a5c", "#e9a23b", "#3fc1b0", "#63a8e8", "#a4c95a", "#e07aa0"
plt.rcParams.update({
    "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG,
    "axes.edgecolor": GRID, "axes.labelcolor": FG, "text.color": FG,
    "xtick.color": MUTED, "ytick.color": MUTED, "grid.color": GRID,
    "axes.grid": True, "grid.linewidth": 0.6, "font.size": 10.5,
    "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False,
})

def save(fig, name):
    out = ROOT / "content" / "prop" / "img" / name
    fig.tight_layout(); fig.savefig(out, dpi=150); plt.close(fig)
    print("wrote", out.relative_to(ROOT))

# 1. propulsive efficiency ---------------------------------------------------
r = np.linspace(0.01, 1, 300)          # u / ue
fig, ax = plt.subplots(figsize=(7.2, 3.8))
ax.plot(r, 2 * r / (1 + r), color=TEAL, lw=2)
for lab, x in [("turbojet\ncruise", 0.45), ("high-bypass\nturbofan", 0.75), ("propeller", 0.9)]:
    ax.annotate(lab, (x, 2 * x / (1 + x)), (x - 0.12, 2 * x / (1 + x) - 0.32), color=MUTED, fontsize=9,
                arrowprops=dict(arrowstyle="-", color=MUTED))
ax.set_xlabel(r"flight speed / exhaust speed, $u/u_e$"); ax.set_ylabel(r"$\eta_p$")
ax.set_xlim(0, 1); ax.set_ylim(0, 1.02)
ax.set_title(r"Propulsive efficiency $\eta_p = 2u/(u + u_e)$, Eq. (5.9)", color=FG, fontsize=11)
save(fig, "propulsive-efficiency.png")

# 2. turbojet cycle (Table 5.1 assumptions) ---------------------------------
prc = np.logspace(np.log10(2), np.log10(100), 120)
fig, axs = plt.subplots(1, 2, figsize=(9.0, 3.9))
cases = [(0.0, 101300, 288.2, "M 0, sea level"), (0.85, 18750, 216.7, "M 0.85, 12.2 km")]
for (M, pa, Ta, lab), ls in zip(cases, ["-", "--"]):
    for T04, c in zip([1200, 1500, 1800], [SKY, AMBER, CORAL]):
        F, S = [], []
        for pr in prc:
            t = turbojet(M, pa, Ta, pr, T04)
            F.append(t["F"] / 1000 if t["F"] > 0 else np.nan)
            S.append(t["TSFC"] * 1e3 if t["F"] > 150 else np.nan)   # hide the spike as thrust -> 0
        axs[0].semilogx(prc, F, color=c, ls=ls, label=f"{T04} K, {lab}" if True else None)
        axs[1].semilogx(prc, S, color=c, ls=ls)
axs[0].set_xlabel(r"compressor pressure ratio $p_{03}/p_{02}$"); axs[0].set_ylabel(r"$\mathcal{F}/\dot m_a$ (kN·s/kg)")
axs[1].set_xlabel(r"compressor pressure ratio $p_{03}/p_{02}$"); axs[1].set_ylabel("TSFC (kg/(kN·s))")
axs[0].legend(fontsize=7.5, loc="lower center")
axs[1].set_ylim(0, 0.06)
fig.suptitle("Turbojet: specific thrust and TSFC (Hill & Peterson Table 5.1 assumptions, $p_{04}=p_{03}$)", color=FG, fontsize=10.5)
save(fig, "turbojet-cycle.png")

# 3. ideal ramjet ------------------------------------------------------------
M = np.linspace(0.5, 6, 200)
fig, axs = plt.subplots(1, 2, figsize=(9.0, 3.8))
for T04, c in zip([1500, 2000, 2500], [SKY, AMBER, CORAL]):
    F = np.array([ideal_ramjet(m, 216.7, T04)["F"] for m in M])
    S = np.array([ideal_ramjet(m, 216.7, T04)["TSFC"] for m in M])
    ok = F > 0
    axs[0].plot(M[ok], F[ok] / 1000, color=c, label=f"$T_{{04}}$ = {T04} K")
    axs[1].plot(M[ok], S[ok] * 1e3, color=c)
axs[0].set_xlabel("flight Mach number"); axs[0].set_ylabel(r"$\mathcal{F}/\dot m_a$ (kN·s/kg)"); axs[0].legend()
axs[1].set_xlabel("flight Mach number"); axs[1].set_ylabel("TSFC (kg/(kN·s))"); axs[1].set_ylim(0, 0.12)
fig.suptitle(r"Ideal ramjet, $T_a$ = 216.7 K, $Q_R$ = 45 MJ/kg, $\gamma$ = 1.4", color=FG, fontsize=11)
save(fig, "ideal-ramjet.png")

# 4. rocket equation and staging ---------------------------------------------
fig, axs = plt.subplots(1, 2, figsize=(9.0, 3.8))
MR = np.linspace(1, 20, 300)
axs[0].plot(MR, np.log(MR), color=TEAL, lw=2)
axs[0].set_xlabel(r"mass ratio $\mathcal{R} = M_0/M_b$"); axs[0].set_ylabel(r"$\Delta u / u_{eq}$")
axs[0].set_title("Rocket equation, Eq. (10.11)", color=FG, fontsize=10)
x = np.linspace(0.2, 3.0, 200)
for n, c in zip([1, 2, 3], [CORAL, AMBER, LIME]):
    pf = [multistage_payload_fraction(xx * 1.0, 1.0, 0.1, n) for xx in x]
    axs[1].semilogy(x, pf, color=c, label=f"{n} stage" + ("s" if n > 1 else ""))
axs[1].set_xlabel(r"$\Delta u / u_e$"); axs[1].set_ylabel(r"payload fraction $M_L/M_{01}$")
axs[1].set_ylim(1e-3, 1); axs[1].legend()
axs[1].set_title(r"Identical stages, structural coefficient $\varepsilon$ = 0.1", color=FG, fontsize=10)
save(fig, "rocket-staging.png")

# 5. nozzle thrust coefficient ----------------------------------------------
g = 1.2
eps = np.logspace(np.log10(1.01), np.log10(200), 300)
fig, ax = plt.subplots(figsize=(7.6, 4.2))
for pa, c in zip([0, 0.002, 0.01, 0.02, 0.05], [LIME, TEAL, SKY, AMBER, CORAL]):
    cf = np.array([CF(e, g, pa) for e in eps])
    ax.semilogx(eps, cf, color=c, label=rf"$p_a/p_0$ = {pa}")
# optimum (pe = pa) locus
opt_e, opt_cf = [], []
for pa in np.logspace(-3.3, np.log10(0.3), 60):
    from scipy.optimize import brentq
    e = brentq(lambda E: pe_p0_from_area(E, g)[0] - pa, 1.0001, 5000)
    if e < 200:
        opt_e.append(e); opt_cf.append(CF(e, g, pa))
ax.plot(opt_e, opt_cf, color=FG, ls=":", lw=1.2, label=r"optimum, $p_e = p_a$")
ax.set_xlabel(r"area ratio $A_e/A^*$"); ax.set_ylabel(r"thrust coefficient $C_F$")
ax.set_ylim(1.0, 2.0); ax.legend(loc="lower right", fontsize=9)
ax.set_title(r"Ideal thrust coefficient, Eq. (11.11), $\gamma$ = 1.2", color=FG, fontsize=11)
save(fig, "thrust-coefficient.png")
