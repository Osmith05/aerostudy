---
status: draft
sources: Aerodynamic Stability Derivatives handout; Elevator Control Power and Static Margin handout; Etkin & Reid ch. 2–3
---

# Static stability, trim and control power

**Static stability** asks only about the *initial* tendency after a disturbance: does the restoring force or moment point back toward trim? It depends on the signs of a few derivatives. Whether the motion actually converges is a [dynamic stability](07-longitudinal-modes.md) question answered by eigenvalues.


## Key terms

Static stability :: the initial tendency of the airplane to return toward its trim condition after a disturbance.
Trim :: a steady flight condition with zero net force and moment; the controls are set so no pilot force is needed.
Stability derivative :: the rate of change of a force or moment coefficient with a motion variable, e.g. $C_{m_\alpha} = \partial C_m/\partial\alpha$.
Pitch stiffness :: $C_{m_\alpha}$; how strongly the airplane resists a change in angle of attack.
Neutral point :: the c.g. location at which $C_{m_\alpha} = 0$ (neutral static stability).
Static margin :: distance from the c.g. forward to the neutral point, as a fraction of the mean aerodynamic chord.
Mean aerodynamic chord (MAC) :: $\bar c$, an average chord used as the reference length for pitching moments and c.g. locations.
Control power :: how much moment a control surface produces per unit deflection, e.g. $C_{m_{\delta_e}}$.
Incidence :: the fixed angle at which a surface (e.g. the horizontal tail) is mounted relative to the fuselage.
Sideslip :: $\beta$, angle between the airplane's nose and the relative wind in the horizontal plane; positive with wind from the right.
Weathercock (directional) stability :: tendency of the nose to yaw into the relative wind.
Dihedral effect :: tendency to roll away from a sideslip; set by wing dihedral (upward tilt of the wings), sweep and wing position.
Damping derivative :: a derivative with respect to an angular rate (e.g. $C_{m_q}$) that opposes the motion.

## Pitch stiffness and the neutral point

For a trimmed airplane, an increase in angle of attack must produce a nose-down moment:

$$
C_{m_\alpha} = \frac{\partial C_m}{\partial \alpha} < 0
$$

Where:
+ $C_m$: pitching moment coefficient about the c.g., $M/(\bar qS\bar c)$
+ $\alpha$: angle of attack (rad)

With a linear lift curve, the moment slope is set by the distance between the mass center and the **neutral point** (the stick-fixed aerodynamic center of the whole airplane):

$$
C_{m_\alpha} = C_{L_\alpha}\,(h - h_n), \qquad SM = h_n - h
$$

Where:
+ $C_{L_\alpha}$: airplane lift-curve slope (per rad)
+ $h$: c.g. location, fraction of $\bar c$ aft of the MAC leading edge
+ $h_n$: neutral-point location, same measure
+ $SM$: static margin

where $h$ and $h_n$ are the mass-center and neutral-point locations in fractions of $\bar c$ measured aft from the leading edge of the MAC. [TODO: confirm the course uses Etkin's $h, h_n$ notation and the $C_{m_\alpha} = -C_{L_\alpha}\,SM$ form]

> [!KEY]
> Static margin $SM > 0$ (mass center ahead of the neutral point) $\Leftrightarrow$ $C_{m_\alpha} < 0$ $\Leftrightarrow$ statically stable in pitch.

The **aft c.g. limit** comes from stability: the mass center cannot go aft of the neutral point (in practice, a margin ahead of it).

## Trim

Trim requires zero net pitching moment with lift equal to weight:

$$
C_m = C_{m_0} + C_{m_\alpha}\alpha + C_{m_{\delta_e}}\delta_e = 0, \qquad
C_L = C_{L_0} + C_{L_\alpha}\alpha + C_{L_{\delta_e}}\delta_e = \frac{W}{\bar q S}
$$

Where:
+ $C_{m_0}$, $C_{L_0}$: moment and lift coefficient at $\alpha = 0$, $\delta_e = 0$
+ $\delta_e$: elevator deflection (rad)
+ $C_{m_{\delta_e}}$, $C_{L_{\delta_e}}$: change of $C_m$ and $C_L$ per unit elevator deflection
+ $W$: weight; $\bar q$: dynamic pressure; $S$: wing area

Solving the 2×2 system gives $\alpha_{trim}$ and $\delta_{e,trim}$. Neglecting $C_{L_{\delta_e}}$:

$$
\alpha_{trim} \approx \frac{C_{L,trim} - C_{L_0}}{C_{L_\alpha}}, \qquad
\delta_{e,trim} \approx -\frac{C_{m_0} + C_{m_\alpha}\alpha_{trim}}{C_{m_{\delta_e}}}
$$

Where:
+ $\alpha_{trim}$, $\delta_{e,trim}$: angle of attack and elevator deflection at trim
+ $C_{L,trim}$: lift coefficient needed, $W/(\bar qS)$

For a stable airplane to trim at positive $\alpha$, it needs $C_{m_0} > 0$ (the tail provides this with negative incidence or a download).

## Elevator control power and the forward c.g. limit

From the course handout (elevator trailing-edge up is **negative** $\delta_e$):

- Slower flight → higher $C_L$ needed → higher $\alpha$ → more nose-down moment from the stable airplane, and less tail download at fixed $\delta_e$. More trailing-edge-up elevator is needed to trim.
- A more forward mass center needs even more negative $\delta_e$ at every speed.
- Elevator authority is sized to trim at stall speed plus a maneuvering margin. Beyond roughly 20–25° the tail stalls and cannot add download. That sets the **forward c.g. limit**.

```mermaid
flowchart LR
  F["forward c.g. limit<br/>elevator can still trim at stall"] --- R["usable c.g. range"] --- A["aft c.g. limit<br/>static margin > 0"]
```

## Sign table for static stability

Nondimensional derivatives, forces normalized by $\bar q S$ and moments by $\bar q S \bar c$ (pitch) or $\bar q S b$ (roll, yaw; $b$ = wingspan). Coefficients: $C_X$, $C_Y$, $C_Z$ = force along body $x$, $y$, $z$; $C_l$, $C_m$, $C_n$ = rolling, pitching, yawing moment. Subscripts are the variable differentiated: $u$ forward speed, $w$ vertical speed, $\alpha$ angle of attack, $\beta$ sideslip, $p$ roll rate, $q$ pitch rate, $r$ yaw rate.

| Derivative | Required sign | Name | Dominated by |
|---|---|---|---|
| $C_{X_u}$ | − | speed stability | drag rise with $\bar q$; can flip on the back side of the power curve |
| $C_{m_u}$ | + | secondary speed stability | small except transonic |
| $C_{Z_w}$ (or $C_{Z_\alpha}$) | − | plunge stability | $C_{L_\alpha} > 0$, always satisfied |
| $C_{m_\alpha}$ | − | pitch stiffness | static margin |
| $C_{m_q}$ | − | pitch damping | horizontal tail area and arm |
| $C_{Y_\beta}$ | − | side-force stability | vertical fin |
| $C_{n_\beta}$ | + | directional (weathercock) stability | fin area and arm aft of c.g. |
| $C_{l_\beta}$ | − | dihedral effect | wing dihedral, sweep, high wing, tall fin |
| $C_{l_p}$ | − | roll damping | wing span |
| $C_{n_r}$ | − | yaw damping | fin area and arm |

> [!NOTE]
> The handout writes rolling and yawing moment derivatives as $C_{L_\beta}, C_{N_\beta}$; Etkin uses $C_{l_\beta}, C_{n_\beta}$. Same quantities.

## Lateral-directional static stability in words

- **Weathercock**: positive sideslip (wind from the right) should yaw the nose right, into the wind: $C_{n_\beta} > 0$.
- **Dihedral effect**: positive sideslip should roll the airplane left, away from the oncoming flow: $C_{l_\beta} < 0$. Too much dihedral effect relative to $C_{n_\beta}$ makes Dutch roll worse; too little makes the spiral mode unstable. See [lateral modes](08-lateral-modes.md).
