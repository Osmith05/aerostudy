# Which equation applies?

Start from what you are analyzing and what you need, then check the assumptions table. Symbols are defined on each topic page and collected in [Glossary and symbols](glossary.md).

## Decision chart

```mermaid
flowchart TB
  S(["What are you analyzing?"]) --> Q1{"Carries its own<br/>oxidizer?"}
  Q1 -- "no: airbreathing" --> Q2{"Need force or<br/>efficiency?"}
  Q2 -- "force" --> TH["thrust eq. (5.6)<br/>ṁa[(1+f)ue − u] + (pe − pa)Ae"]
  Q2 -- "efficiency / fuel" --> EFF["η_p = 2u/(u+ue), η_th, η_o,<br/>TSFC = u/(η_o Q_R)"]
  Q2 -- "range" --> BR["Breguet (5.19)"]
  Q1 -- "no" --> Q3{"Engine type?"}
  Q3 -- "ramjet" --> RJ["ue/u = √(T04/T0a),<br/>f from (5.26)"]
  Q3 -- "turbojet" --> TJ["cycle steps (5.37)–(5.45):<br/>diffuser, compressor, burner,<br/>turbine = compressor, nozzle"]
  Q3 -- "turbofan" --> TF["add fan (5.48)–(5.51),<br/>thrust (5.7)"]
  Q3 -- "off-design" --> CP["corrected parameters<br/>𝓕/δ, ṁf/(δ√θ), N/√θ"]
  Q1 -- "yes: rocket" --> Q4{"Vehicle or<br/>thrust chamber?"}
  Q4 -- "vehicle Δu" --> RE["Δu = ueq ln(M0/Mb)<br/>− g t_b (10.13)"]
  Q4 -- "staging" --> ST["R = (1+λ)/(ε+λ),<br/>Σ ue ln R_i"]
  Q4 -- "orbit / mission Δu" --> ORB["vis-viva, Hohmann,<br/>u_esc, u_circ"]
  Q4 -- "chamber + nozzle" --> Q5{"Which part?"}
  Q5 -- "propellant / chamber" --> CS["c* = p0 A*/ṁ"]
  Q5 -- "nozzle" --> CF["C_F (11.11),<br/>𝓕 = p0 A* C_F"]
  Q5 -- "exhaust speed" --> UE["ue = √(2γ/(γ−1) RT0[1 − (pe/p0)^((γ−1)/γ)])"]
  Q5 -- "wall temperature" --> HT["series resistances (11.33),<br/>Bartz h_g"]
  Q4 -- "feed system" --> TP["ψ = 1 − φ tan β2,<br/>n_s, cavitation τ"]
```

## Assumption checklist

| Equation | Steady | Perfect gas, constant $\gamma$ | Isentropic | Other |
|---|---|---|---|---|
| Thrust equation (5.6), (10.4) | ✓ | — | — | uniform exit; ambient pressure elsewhere on CV |
| $\eta_p = 2u/(u + u_e)$ | ✓ | — | — | $f \ll 1$, $p_e = p_a$, single stream |
| Breguet range | — | — | — | constant $\eta_o$, $L/D$, $Q_R$; level cruise |
| Ideal ramjet $u_e/u = \sqrt{T_{04}/T_{0a}}$ | ✓ | ✓ | diffuser and nozzle | constant-$p_0$ burner, $p_e = p_a$ |
| Turbojet cycle steps | ✓ | ✓ per component | via component efficiencies | adiabatic components; $\dot m_tc_{pt} \approx \dot m_cc_{pc}$ |
| Corrected parameters | ✓ | ✓ | — | same engine; Re effects small |
| Rocket equation | — | — | — | constant $u_{eq}$; no gravity or drag (unless added) |
| $c^*$ ideal, $C_F$ (11.11), $u_e$ (11.3) | ✓ | ✓ | ✓ | 1D; frozen composition; negligible chamber velocity |
| Divergence factor $\lambda$ | ✓ | — | — | conical nozzle; radial exit flow |
| Pump $\psi = 1 - \phi\tan\beta_2$ | ✓ | — (liquid) | ✓ | ideal impeller, flow follows blades |
| Orbit relations | — | — | — | two bodies, no drag; impulsive burns for Hohmann |

## Common traps

| Trap | Correct approach |
|---|---|
| Forgetting ram drag $\dot m_au$ | Airbreathing thrust is $(1+f)u_e - u$ per unit airflow, not $u_e$ |
| Using vacuum $I_{sp}$ at sea level | Pressure thrust $(p_e - p_a)A_e$ changes with altitude |
| $I_{sp}$ in seconds in the rocket equation | Multiply by $g_0$: $u_{eq} = g_0I_{sp}$ |
| Assuming max $C_F$ at max area ratio | Max at $p_e = p_a$ for a given ambient pressure |
| Same $\gamma$ through the whole engine | Book uses 1.40 diffuser, 1.37 compressor, 1.35 burner, 1.33 turbine, 1.36 nozzle |
| Ideal compressor temperature as actual | $T_{03} = T_{02}[1 + (\pi_c^{(\gamma-1)/\gamma} - 1)/\eta_c]$ |
| Adding $u_{esc}$ and transfer $\Delta u$ directly | Oberth: $\sqrt{u_{esc}^2 + \Delta u_T^2}$ for a single burn |
| Single-stage $\Delta u$ beyond $u_e\ln(1/\varepsilon)$ | Impossible even with zero payload: stage it |
