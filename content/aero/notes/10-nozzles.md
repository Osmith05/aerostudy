---
status: draft
sources: Anderson 6e ch. 10 (10.2–10.6, 10.7 summary)
---

# Nozzles, diffusers and wind tunnels

## Quasi-one-dimensional flow

Assume properties vary only with $x$ even though area $A(x)$ varies: $p = p(x)$, $u = u(x)$. Results are cross-section averages.

$$
\rho_1u_1A_1 = \rho_2u_2A_2 \;\;(10.1),\qquad
p_1A_1 + \rho_1u_1^2A_1 + \int_{A_1}^{A_2}p\,dA = p_2A_2 + \rho_2u_2^2A_2 \;\;(10.5),\qquad
h_1 + \frac{u_1^2}{2} = h_2 + \frac{u_2^2}{2} \;\;(10.9)
$$

Assumes :: Steady, inviscid, adiabatic; area changes slowly so flow is nearly 1D.
Apply :: Workhorse for rocket nozzles, wind tunnels, inlets and diffusers. Good to within a few percent for mean properties.

## Area-velocity relation

$$
\frac{dA}{A} = (M^2 - 1)\frac{du}{u} \qquad (10.25)
$$

Means :: Subsonic and supersonic flow respond oppositely to area change.

| | Area decreases | Area increases |
|---|---|---|
| Subsonic ($M < 1$) | accelerates | decelerates |
| Supersonic ($M > 1$) | decelerates | accelerates |

Apply :: To accelerate from rest to supersonic you need a **convergent-divergent** duct, and $M = 1$ can occur **only at the throat** ($dA = 0$). A diffuser for supersonic flow must converge first, then diverge.

## Area-Mach relation

$$
\left(\frac{A}{A^*}\right)^2 = \frac{1}{M^2}\left[\frac{2}{\gamma+1}\left(1 + \frac{\gamma-1}{2}M^2\right)\right]^{(\gamma+1)/(\gamma-1)} \qquad (10.32)
$$

Assumes :: Isentropic flow of a calorically perfect gas. $A^*$ = area where the flow would be sonic (the throat, if the nozzle is choked).
Means :: Local Mach number is set purely by the local area ratio. Each $A/A^* > 1$ has **two** solutions, one subsonic and one supersonic.
Apply :: Design a supersonic tunnel or rocket nozzle: exit Mach number fixes $A_e/A^*$. Example: $A/A^* = 2$ → $M = 0.306$ or $M = 2.197$. With $M_e$ known, $p_e = p_0/(p_0/p)_{M_e}$, etc.

| $M$ | $A/A^*$ |
|---|---|
| 0.5 | 1.340 |
| 1.0 | 1.000 |
| 1.5 | 1.176 |
| 2.0 | 1.688 |
| 3.0 | 4.235 |

## Nozzle operating regimes

For fixed geometry and reservoir $p_0$, lower the back pressure $p_B$:

```mermaid
flowchart TB
  A["p_B slightly below p_0<br/>subsonic everywhere, venturi flow"] --> B["p_B lower: M = 1 at throat<br/>nozzle CHOKED, mass flow fixed"]
  B --> C["p_B lower: normal shock in divergent section<br/>subsonic after shock"]
  C --> D["shock reaches the exit"]
  D --> E["p_B lower: overexpanded<br/>oblique shocks outside, p_e < p_B"]
  E --> F["p_B = p_e design: shock-free, ideally expanded"]
  F --> G["p_B below p_e: underexpanded<br/>expansion waves outside"]
```

Only one back-pressure gives the fully isentropic supersonic solution; infinitely many give subsonic isentropic flow.

### Choked mass flow

$$
\dot m = \rho^*u^*A^* = \frac{p_0A^*}{\sqrt{T_0}}\sqrt{\frac{\gamma}{R}\left(\frac{2}{\gamma+1}\right)^{(\gamma+1)/(\gamma-1)}}
$$

Means :: Once the throat is sonic, mass flow depends only on reservoir conditions and throat area. Lowering back pressure further does not increase it.
Apply :: For air ($\gamma = 1.4$, SI): $\dot m = 0.0404\,p_0A^*/\sqrt{T_0}$.

## Diffusers

Purpose: slow the flow and recover static pressure with as little total-pressure loss as possible. An ideal isentropic supersonic diffuser (convergent then divergent, shock-free) cannot be built in practice: it cannot be started, and viscous effects with shock/boundary-layer interaction cause losses. Real supersonic diffusers use a series of oblique shocks followed by a weak normal shock.

Diffuser efficiency (Anderson Problem 10.14) compares the diffuser to a single normal shock at the test-section Mach number:

$$
\eta_D = \frac{p_{0,\text{diffuser exit}}/p_{0,\text{reservoir}}}{(p_{0,2}/p_{0,1})_{\text{normal shock at } M_{test}}}
$$

$\eta_D > 1$ means the diffuser recovers more total pressure than one normal shock would.

## Supersonic wind tunnel

Reservoir → C-D nozzle (sets test-section $M$) → test section → second throat (diffuser) → exhaust.

$$
\frac{A_{t,2}}{A_{t,1}} \approx \frac{p_{0,1}}{p_{0,2}} \qquad (10.39)
$$

Assumes :: Starting condition: during start-up a normal shock passes through the test section, so the second throat must pass the same mass flow at the lower total pressure behind that shock.
Means :: Second throat must be larger than the first by the normal-shock total-pressure ratio at the test-section Mach number.
Apply :: $M = 2$ tunnel: $p_{0,2}/p_{0,1} = 0.721$ → $A_{t,2}/A_{t,1} \ge 1.39$. Too small and the diffuser chokes and the tunnel **unstarts** (shock moves upstream into the test section).

Running pressure ratio: with an efficient diffuser, the required $p_0/p_B$ can be far less than the isentropic $p_0/p_e$, because the diffuser recovers pressure.
