---
status: draft
sources: Hill & Peterson 2e, ch. 13 (Eqs. 13.1–13.17, Fig. 13.10)
---

# Turbomachinery for liquid rockets

High chamber pressure needs high propellant feed pressure. Pressurized tanks would have to be thick and heavy, so large engines pump propellant from low-pressure tanks with **turbopumps**: pumps driven by a turbine running on hot gas (gas generator, staged combustion, or expander cycle).

```mermaid
flowchart LR
  TK["tank<br/>low pressure"] --> IND["inducer<br/>avoid cavitation"] --> P["main pump<br/>centrifugal or axial"] --> CH["thrust chamber<br/>(via cooling jacket)"]
  GG["turbine drive gas<br/>(gas generator, preburner,<br/>or heated fuel)"] --> T["turbine"] -. "shaft" .-> P
```

## Centrifugal pump: ideal work and pressure rise

Euler turbomachinery equation with no inlet swirl:

$$
\mathcal P = \dot m\,U_2c_{\theta2} \qquad (13.1)
$$

With radial exit blades at angle $\beta_2$ and exit area $2\pi r_2b$:

$$
\Delta h_0 = U_2^2\left(1 - \frac{\dot m}{2\pi r_2b\rho U_2}\tan\beta_2\right) \qquad (13.2)
$$

Ideal (isentropic, incompressible) pressure rise, in dimensionless form:

$$
\psi = \frac{\Delta p_0}{\rho U_2^2},\qquad \phi = \frac{\dot m}{2\pi r_2b\rho U_2},\qquad \psi = 1 - \phi\tan\beta_2 \qquad (13.3),\ (13.4)
$$

Assumes :: Ideal pump: no losses, flow leaves exactly at blade angle, uniform flow, incompressible liquid.
Means :: Pressure rise scales with tip speed squared. Backward-curved blades ($\beta_2 > 0$) give head falling with flow, which is stable.
Apply :: Head is limited by tip speed, which is limited by impeller stress ($\sim\rho_bU_t^2$): low-density LH₂ needs very high tip speed or several stages for the same $\Delta p$ (SSME high-pressure fuel pump: 3 stages, ~35,000 rpm).

## Dimensional analysis and specific speed

$$
\psi = f(\phi,\ Re,\ \text{design}),\qquad \eta_p = g(\phi,\ Re,\ \text{design}) \qquad (13.7),\ (13.8)
$$

Each design has a best-efficiency point $(\phi^*, \psi^*, \eta_p^*)$ (13.9). Combining to eliminate size $D$ and speed $\Omega$:

$$
n_s = \frac{\Omega Q^{1/2}}{(\Delta p_0/\rho)^{3/4}},\qquad d_s = \frac{D(\Delta p_0/\rho)^{1/4}}{Q^{1/2}} \qquad (13.10)
$$

Assumes :: Dimensionless, consistent units (Ω in rad/s, $Q$ in m³/s, $\Delta p_0/\rho$ in J/kg); pumps of geometrically similar design.
Means :: Specific speed depends only on the duty (flow, head) and the chosen speed, and indicates which **type** of pump is best: low $n_s$ → centrifugal; high $n_s$ → mixed or axial flow.
Apply :: Choose $\Omega$ (limited by cavitation and bearings), compute $n_s$, read best design type and $d_s$ from a Cordier-type chart, then size $D$. Example: $\Omega = 3667$ rad/s, LH₂ at $\rho = 71$ kg/m³, $\dot m = 70$ kg/s ($Q = 0.99$ m³/s), $\Delta p_0 = 30$ MPa: $n_s = 0.22$ — low, so centrifugal stages.

[TODO: check the book's specific-speed convention (dimensionless vs US customary rpm·gpm^0.5/ft^0.75) and its optimum-$n_s$ chart]

## Cavitation

If local static pressure falls below the liquid's vapor pressure $p_v$, vapor bubbles form, block passages and collapse violently (erosion). Pump head then breaks down.

$$
\tau = \frac{p_{01} - p_v}{\frac12\rho U_t^2},\qquad \tau_{min} = f(\phi,\ \text{blade geometry}) \qquad (13.11)
$$

Net positive suction head: $NPSH = (p_{01} - p_v)/(\rho g)$. Suction specific speed $S = \Omega Q^{1/2}/(g\,NPSH)^{3/4}$ is an alternative cavitation parameter.

Assumes :: Breakdown begins when minimum blade-surface pressure reaches $p_v$.
Means :: To pump from a low-pressure (light) tank at high speed, the inlet must keep local pressure drop small.
Apply :: **Inducers**: helical, few blades (2–3), tip blade angle only 5–6° from tangential, placed before the main impeller. They raise pressure gently and tolerate some cavitation. Correlation (13.12):

$$
\frac{p_{01} - p_v}{\frac12\rho U_t^2} = f\!\left(\frac{\sin\theta}{1 + \cos\theta}\,\phi\right)
$$

Small blade angle $\theta$ allows low NPSH.

## Axial pumps

Several stages of axial blading (e.g. J-2 engine LH₂ pump: 6–7 stages). Suited to high flow and moderate head per stage (high $n_s$).

## Turbines

Turbine power with isentropic efficiency $\eta_{ts}$ (total-to-static):

$$
\mathcal P_T = \dot m_T\eta_{ts}c_pT_{01}\left[1 - \left(\frac{p_2}{p_{01}}\right)^{(\gamma-1)/\gamma}\right] \qquad (13.13)
$$

Power balance with the pumps through a mechanical efficiency $\eta_m$:

$$
\mathcal P_T = \frac{1}{\eta_m}\left[\frac{\dot m_o\Delta p_{0,o}}{\rho_o\eta_{p,o}} + \frac{\dot m_f\Delta p_{0,f}}{\rho_f\eta_{p,f}}\right] \qquad (13.14)
$$

Assumes :: Turbine gas expands from $p_{01}$, $T_{01}$ to $p_2$; pump work $=\dot m\Delta p_0/(\rho\eta_p)$ for an incompressible liquid.
Means :: Turbine drive gas flow is a direct penalty in gas-generator cycles (it is dumped at low $I_{sp}$). Staged-combustion cycles (SSME) send the turbine exhaust to the main chamber instead, which allows high chamber pressure without the loss.
Apply :: Blade stress limits turbine tip speed and annulus area together: $\Omega^2(D_t^2 - D_h^2)$ is bounded by allowable stress/blade density (13.15), which with the mass-flow equation (13.16) constrains turbine size and speed (13.17).

| Feed cycle | Turbine drive | Notes |
|---|---|---|
| Gas generator | small separate combustor, exhaust dumped | simple; small $I_{sp}$ loss |
| Staged combustion | preburner gas goes through turbine into main chamber | highest $p_0$; complex (SSME) |
| Expander | fuel heated in cooling jacket drives turbine | no extra combustor; limited by heat pickup (RL-10) |
