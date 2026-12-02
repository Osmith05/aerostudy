"""Regenerate the locally stored plots used in the notes.

Run from the repo root:  python scripts/make_plots.py
Needs numpy + matplotlib. Output goes to content/<course>/img/.
Every number plotted here comes from data written in the notes (747 handout
matrix, cluebag atmosphere model), so the figures can be checked against the text.
"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BG, FG, MUTED, GRID = "#121416", "#dadfe4", "#8d959f", "#2a2f35"
TEAL, AMBER, CORAL, SKY, LIME = "#3fc1b0", "#e9a23b", "#ec7a5c", "#63a8e8", "#a4c95a"

plt.rcParams.update({
    "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG,
    "axes.edgecolor": GRID, "axes.labelcolor": FG, "text.color": FG,
    "xtick.color": MUTED, "ytick.color": MUTED, "grid.color": GRID,
    "axes.grid": True, "grid.linewidth": 0.6, "font.size": 10.5,
    "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False,
})

def save(fig, course, name):
    out = ROOT / "content" / course / "img" / name
    fig.tight_layout()
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print("wrote", out.relative_to(ROOT))

# ---------------------------------------------------------------- AFD
# Boeing 747-100, M 0.8, 40,000 ft (course handout "Longitudinal Modes Boeing 747")
A_long = np.array([
    [-0.006868, 0.01395, 0, -32.2],
    [-0.09055, -0.3151, 773.98, 0],
    [0.0001187, -0.001026, -0.4285, 0],
    [0, 0, 1, 0]])
# NOTE: the handout labels the states [du, dalpha, dq, dtheta], but the 773.98 (= u0) entry
# shows row 2 is the dimensional w-equation, so the 2nd state behaves like dw in ft/s.
# Matrix kept exactly as printed; alpha is recovered below as dw/u0.
lam_long = np.linalg.eigvals(A_long)
print("747 longitudinal eigenvalues:", np.round(lam_long, 6))

# lateral values copied from class notes (Lateral Modes lecture)
lam_lat = np.array([-0.5628, -0.00730, -0.033 + 0.946j, -0.033 - 0.946j])

fig, axs = plt.subplots(1, 2, figsize=(8.4, 3.6))
ax = axs[0]
sp = lam_long[np.abs(lam_long.imag) > 0.5]
ph = lam_long[np.abs(lam_long.imag) < 0.5]
ax.plot(sp.real, sp.imag, "x", ms=10, mew=2, color=TEAL, label="short period")
ax.plot(ph.real, ph.imag, "x", ms=10, mew=2, color=AMBER, label="phugoid")
ax.axvline(0, color=MUTED, lw=0.8); ax.axhline(0, color=MUTED, lw=0.8)
ax.set_xlim(-0.6, 0.1); ax.set_ylim(-1.1, 1.1)
ax.set_title("Longitudinal", color=FG); ax.set_xlabel("Re (1/s)"); ax.set_ylabel("Im (rad/s)")
ax.legend(loc="center left")
ax = axs[1]
ax.plot(lam_lat[0].real, 0, "x", ms=10, mew=2, color=CORAL, label="roll")
ax.plot(lam_lat[1].real, 0, "x", ms=10, mew=2, color=LIME, label="spiral")
ax.plot(lam_lat[2:].real, lam_lat[2:].imag, "x", ms=10, mew=2, color=SKY, label="Dutch roll")
ax.axvline(0, color=MUTED, lw=0.8); ax.axhline(0, color=MUTED, lw=0.8)
ax.set_xlim(-0.65, 0.1); ax.set_ylim(-1.1, 1.1)
ax.set_title("Lateral-directional", color=FG); ax.set_xlabel("Re (1/s)")
ax.legend(loc="center left", bbox_to_anchor=(0, 0.3))
fig.suptitle("Boeing 747-100 open-loop poles, M 0.8 / 40,000 ft", color=FG, fontsize=11)
save(fig, "afd", "b747-poles.png")

# free response to an initial pitch-attitude perturbation, phugoid dominant
from scipy.linalg import expm
t = np.linspace(0, 400, 2001)
x0 = np.array([0, 0, 0, np.radians(2)])
X = np.array([expm(A_long * ti) @ x0 for ti in t])
fig, axs = plt.subplots(2, 1, figsize=(8.4, 4.6), sharex=True)
axs[0].plot(t, X[:, 0], color=AMBER); axs[0].set_ylabel(r"$\delta u$ (ft/s)")
axs[1].plot(t, np.degrees(X[:, 3]), color=TEAL, label=r"$\delta\theta$")
axs[1].plot(t, np.degrees(X[:, 1] / 774.0), color=CORAL, lw=1, label=r"$\delta\alpha \approx \delta w/u_0$")
axs[1].set_ylabel("deg"); axs[1].set_xlabel("time (s)"); axs[1].legend(loc="upper right")
fig.suptitle(r"747 free response, $\delta\theta(0)=2^\circ$: phugoid trades speed for attitude", color=FG, fontsize=11)
save(fig, "afd", "b747-phugoid-response.png")

# drag vs airspeed, normalized: D/Dmin = 0.5 (v^2 + 1/v^2), v = V/V_md
v = np.linspace(0.45, 2.2, 400)
Dp, Di = 0.5 * v**2, 0.5 / v**2
fig, ax = plt.subplots(figsize=(7.6, 3.8))
ax.plot(v, Dp + Di, color=FG, lw=2, label="total drag")
ax.plot(v, Dp, color=SKY, lw=1.2, ls="--", label="parasite  $\\propto V^2$")
ax.plot(v, Di, color=AMBER, lw=1.2, ls="--", label="induced  $\\propto 1/V^2$")
ax.axvspan(0.45, 1.0, color=CORAL, alpha=0.08)
ax.axvline(1.0, color=MUTED, lw=0.8)
ax.text(0.72, 2.6, "back side\nspeed unstable", color=CORAL, ha="center")
ax.text(1.6, 2.6, "front side\nspeed stable", color=LIME, ha="center")
ax.set_ylim(0, 3.2); ax.set_xlim(0.45, 2.2)
ax.set_xlabel(r"$V / V_{md}$"); ax.set_ylabel(r"$D / D_{min}$")
ax.legend(loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.13))
save(fig, "afd", "drag-curve.png")

# ---------------------------------------------------------------- FTE
# specific energy contours in altitude-airspeed space
V = np.linspace(0, 1500, 300)  # ft/s
fig, ax = plt.subplots(figsize=(7.6, 4.2))
for Es in range(10000, 70001, 10000):
    H = Es - V**2 / (2 * 32.174)
    m = H >= 0
    ax.plot(V[m], H[m] / 1000, color=AMBER, lw=1)
    vx = np.sqrt(2 * 32.174 * Es) * 0.55
    ax.text(vx, (Es - vx**2 / 64.348) / 1000 + 1, f"{Es//1000}k ft", color=MUTED, fontsize=8.5)
ax.set_xlabel("true airspeed V (ft/s)"); ax.set_ylabel("altitude H (kft)")
ax.set_xlim(0, 1500); ax.set_ylim(0, 72)
ax.set_title(r"Lines of constant specific energy $E_s = H + V^2/2g$", color=FG, fontsize=11)
save(fig, "fte", "energy-height.png")

# standard atmosphere ratios from the pitot-statics cluebag model
Hft = np.linspace(0, 65000, 500)
tropo = Hft <= 36089.24
theta = np.where(tropo, 1 - 6.87559e-6 * Hft, 0.751865)
delta = np.where(tropo, (1 - 6.87559e-6 * Hft) ** 5.2559, 0.223360 * np.exp(-4.80637e-5 * (Hft - 36089.24)))
sigma = delta / theta
fig, ax = plt.subplots(figsize=(7.2, 4.2))
ax.plot(theta, Hft / 1000, color=CORAL, label=r"$\theta = T/T_{SL}$")
ax.plot(delta, Hft / 1000, color=SKY, label=r"$\delta = P/P_{SL}$")
ax.plot(sigma, Hft / 1000, color=LIME, label=r"$\sigma = \rho/\rho_{SL}$")
ax.axhline(36.089, color=MUTED, lw=0.8, ls=":")
ax.text(0.30, 37.5, "tropopause 36,089 ft", color=MUTED, fontsize=9)
ax.set_xlabel("ratio to sea-level standard"); ax.set_ylabel("pressure altitude (kft)")
ax.set_xlim(0, 1.05); ax.legend(loc="upper right")
save(fig, "fte", "std-atmosphere-ratios.png")
