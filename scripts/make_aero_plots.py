"""Plots for the Aerodynamics course (content/aero/img).

Run from the repo root:  python scripts/make_aero_plots.py
Needs numpy, scipy, matplotlib. All curves come from the closed-form
relations in scripts/gasdyn.py (calorically perfect air, gamma = 1.4).
"""
import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from gasdyn import *  # noqa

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
    out = ROOT / "content" / "aero" / "img" / name
    fig.tight_layout()
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print("wrote", out.relative_to(ROOT))

# 1. isentropic ratios ---------------------------------------------------
M = np.linspace(0.01, 4, 400)
fig, ax = plt.subplots(figsize=(7.6, 4.2))
ax.semilogy(M, p0_p(M), color=SKY, label=r"$p_0/p$")
ax.semilogy(M, rho0_rho(M), color=LIME, label=r"$\rho_0/\rho$")
ax.semilogy(M, T0_T(M), color=CORAL, label=r"$T_0/T$")
Ms = np.linspace(0.12, 4, 400)
ax.semilogy(Ms, A_Astar(Ms), color=AMBER, ls="--", label=r"$A/A^*$")
ax.axvline(1, color=MUTED, lw=0.8)
ax.set_xlabel("Mach number M"); ax.set_ylabel("ratio (log scale)")
ax.set_xlim(0, 4); ax.set_ylim(0.9, 200)
ax.legend(loc="upper left", ncol=2)
ax.set_title(r"Isentropic flow, $\gamma = 1.4$", color=FG, fontsize=11)
save(fig, "isentropic-ratios.png")

# 2. normal shock -------------------------------------------------------
M1 = np.linspace(1, 5, 300)
fig, axs = plt.subplots(1, 2, figsize=(8.6, 3.8))
axs[0].plot(M1, ns_M2(M1), color=TEAL, label=r"$M_2$")
axs[0].plot(M1, ns_p02_p01(M1), color=CORAL, label=r"$p_{0,2}/p_{0,1}$")
axs[0].set_xlabel(r"$M_1$"); axs[0].set_ylim(0, 1.05); axs[0].legend(loc="upper right")
axs[0].set_title("decreases across the shock", color=FG, fontsize=10)
axs[1].plot(M1, ns_p2_p1(M1), color=SKY, label=r"$p_2/p_1$")
axs[1].plot(M1, ns_rho2_rho1(M1), color=LIME, label=r"$\rho_2/\rho_1$ (limit 6)")
axs[1].plot(M1, ns_T2_T1(M1), color=AMBER, label=r"$T_2/T_1$")
axs[1].set_yscale("log"); axs[1].set_xlabel(r"$M_1$"); axs[1].legend(loc="upper left")
axs[1].set_title("increases across the shock", color=FG, fontsize=10)
fig.suptitle(r"Normal shock relations, $\gamma = 1.4$", color=FG, fontsize=11)
save(fig, "normal-shock.png")

# 3. theta-beta-M -------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.8, 4.8))
cols = [ROSE, CORAL, AMBER, LIME, TEAL, SKY]
maxpts, sonic = [], []
for Mi, c in zip([1.2, 1.5, 2, 3, 5, 10], cols):
    mu = np.arcsin(1 / Mi)
    b = np.linspace(mu, np.pi / 2, 600)
    th = theta_from_beta(Mi, b)
    ax.plot(np.degrees(th), np.degrees(b), color=c, lw=1.4, label=f"M = {Mi:g}")
    i = np.argmax(th); maxpts.append((np.degrees(th[i]), np.degrees(b[i])))
    M2 = np.array([ns_M2(Mi * np.sin(bb)) / np.sin(bb - tt) if tt > 0 else 9 for bb, tt in zip(b, th)])
    j = np.argmin(np.abs(M2 - 1)); sonic.append((np.degrees(th[j]), np.degrees(b[j])))
mp = np.array(maxpts); sp = np.array(sonic)
ax.plot(mp[:, 0], mp[:, 1], color=FG, ls="--", lw=0.9, label=r"$\theta_{max}$")
ax.plot(sp[:, 0], sp[:, 1], color=MUTED, ls=":", lw=1.2, label=r"$M_2 = 1$")
ax.text(18, 30, "weak shocks\n(usual case)", color=MUTED, fontsize=9)
ax.text(5, 80, "strong shocks", color=MUTED, fontsize=9)
ax.set_xlabel(r"deflection angle $\theta$ (deg)"); ax.set_ylabel(r"wave angle $\beta$ (deg)")
ax.set_xlim(0, 46); ax.set_ylim(0, 90)
ax.legend(loc="lower right", ncol=2, fontsize=9)
ax.set_title(r"$\theta$-$\beta$-M relation, Eq. (9.23), $\gamma = 1.4$", color=FG, fontsize=11)
save(fig, "theta-beta-mach.png")

# 4. compressibility corrections and critical Mach -----------------------
cp0 = -0.43   # minimum Cp of NACA 0012 at zero lift, low speed (Anderson Example 11.3)
Mi = np.linspace(0.05, 0.9, 400)
fig, ax = plt.subplots(figsize=(7.6, 4.4))
ax.plot(Mi, cp_pg(cp0, Mi), color=SKY, label="Prandtl-Glauert")
ax.plot(Mi, cp_kt(cp0, Mi), color=AMBER, label="Karman-Tsien")
ml = Mi[Mi <= 0.84]
ax.plot(ml, cp_laitone(cp0, ml), color=LIME, label="Laitone")
ax.plot(Mi, cp_crit(Mi), color=CORAL, lw=2, label=r"$C_{p,cr}$, Eq. (11.59)")
from scipy.optimize import brentq
mcr = brentq(lambda m: cp_pg(cp0, m) - cp_crit(m), 0.3, 0.95)
ax.plot([mcr], [cp_crit(mcr)], "o", color=FG)
ax.annotate(rf"$M_{{cr}} \approx {mcr:.2f}$ (P-G)", (mcr, cp_crit(mcr)), (0.45, -1.6), color=FG,
            arrowprops=dict(arrowstyle="-", color=MUTED))
ax.set_ylim(-2.2, 0); ax.invert_yaxis(); ax.set_xlim(0, 0.9)
ax.set_xlabel(r"freestream Mach $M_\infty$"); ax.set_ylabel(r"$C_p$ (negative up)")
ax.legend(loc="lower left")
ax.set_title(r"Minimum $C_p$ for $C_{p,0} = -0.43$ and the sonic line", color=FG, fontsize=11)
save(fig, "critical-mach.png")
print("Mcr PG", mcr, "KT", brentq(lambda m: cp_kt(cp0, m) - cp_crit(m), 0.3, 0.95))

# 5. flat-plate skin friction ---------------------------------------------
Re = np.logspace(4, 8, 300)
fig, ax = plt.subplots(figsize=(7.4, 4.0))
ax.loglog(Re, 1.328 / np.sqrt(Re), color=SKY, label=r"laminar (Blasius) $1.328/\sqrt{Re_c}$")
ax.loglog(Re, 0.074 / Re**0.2, color=CORAL, label=r"turbulent $0.074/Re_c^{1/5}$")
ax.axvline(5e5, color=MUTED, ls=":", lw=1)
ax.text(5.6e5, 7e-4, r"typical $Re_{x,cr} \approx 5\times10^5$", color=MUTED, fontsize=9)
ax.set_xlabel(r"$Re_c$"); ax.set_ylabel(r"$C_f$ (one side)")
ax.legend(loc="upper right")
ax.set_title("Incompressible flat-plate skin friction", color=FG, fontsize=11)
save(fig, "skin-friction.png")

# 6. finite-wing lift slope -----------------------------------------------
AR = np.linspace(0.5, 12, 300)
a0 = 2 * np.pi
ll = a0 / (1 + a0 / (np.pi * AR))
k = a0 / (np.pi * AR)
hb = a0 / (np.sqrt(1 + k**2) + k)
fig, ax = plt.subplots(figsize=(7.4, 4.0))
ax.plot(AR, ll / a0, color=TEAL, label="lifting line, Eq. (5.69)")
ax.plot(AR, hb / a0, color=AMBER, label="Helmbold, Eq. (5.81)")
ars = AR[AR <= 3]
ax.plot(ars, np.pi * ars / 2 / a0, color=MUTED, ls=":", label=r"slender wing $\pi AR/2$")
ax.axvline(4, color=MUTED, lw=0.8, ls="--")
ax.text(4.2, 0.15, "lifting line valid\nfor AR > ~4", color=MUTED, fontsize=9)
ax.set_xlabel("aspect ratio AR"); ax.set_ylabel(r"$a / a_0$")
ax.set_ylim(0, 1); ax.set_xlim(0.5, 12)
ax.legend(loc="lower right")
ax.set_title(r"Finite-wing lift slope, $a_0 = 2\pi$, elliptic loading", color=FG, fontsize=11)
save(fig, "lift-slope-ar.png")
