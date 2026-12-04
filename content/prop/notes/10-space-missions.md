---
status: draft
sources: Hill & Peterson 2e, 10.5–10.6 (Eqs. 10.39–10.66)
---

# Electric propulsion and space missions


## Key terms

Electric propulsion :: thrusters that accelerate propellant with electric or magnetic fields, powered by solar arrays or a reactor.
Ion / Hall thruster :: electric thrusters that ionize propellant (often xenon) and accelerate the ions electrostatically.
Specific mass :: $\alpha$, power-plant mass per unit electric power (kg/W).
Thruster efficiency :: fraction of electric power that ends up as jet kinetic power.
Two-body problem :: motion of a small body around one large mass under gravity alone.
Conic section :: circle, ellipse, parabola or hyperbola; the possible orbit shapes.
Semi-major axis :: $a$, half the longest diameter of an elliptical orbit.
Eccentricity :: $e$, how elongated an orbit is (0 = circle, between 0 and 1 = ellipse).
Circular speed :: speed needed for a circular orbit at radius $r$.
Escape speed :: speed needed to leave the gravity well with zero speed left at infinity.
Hohmann transfer :: two-burn transfer between circular orbits along an ellipse tangent to both.
LEO / GEO :: low Earth orbit (a few hundred km up) / geostationary orbit (period of one day).
Hyperbolic excess speed :: speed left over far from the planet after escaping.
Oberth effect :: a burn made at high speed (deep in a gravity well) adds more energy than the same burn at low speed.

## Electric rocket vehicles

Electric thrusters (ion, Hall, arcjet, MPD) separate the energy source (solar or nuclear electric power) from the propellant. Exhaust speed is no longer limited by chemical energy, but thrust is limited by available power.

$$
\eta_t = \frac{\dot mu_e^2/2}{\mathcal P} \qquad (10.40)
$$

Where:
+ $\eta_t$: thruster efficiency (here not turbine efficiency)
+ $\dot m$: propellant mass flow (kg/s)
+ $u_e$: exhaust speed (m/s)
+ $\mathcal P$: electric power supplied (W)

Power-plant mass: $M_{pp} = \alpha\mathcal P$ (10.39), with $\alpha$ the specific mass (kg/W) of power supply, conditioning and radiators. $M_p$ = propellant mass.

Using $\mathcal P = \dot mu_e^2/(2\eta_t)$ and $\dot m = M_p/t_b$, the payload fraction for a burn of duration $t_b$ (structure lumped with the power plant):

$$
\frac{M_L}{M_0} = e^{-\Delta u/u_e} - \frac{\alpha u_e^2}{2\eta_tt_b}\left(1 - e^{-\Delta u/u_e}\right)
$$

Where:
+ $M_L$: payload mass; $M_0$: initial mass (kg)
+ $\Delta u$: mission velocity change (m/s)
+ $t_b$: total thrusting time (s)

(equivalent to (10.43); written out here from the definitions)

Assumes :: Constant $u_e$, $\eta_t$ and power during a burn of length $t_b$; gravity losses ignored (low-thrust spiral missions treated separately).
Means :: Raising $u_e$ saves propellant (first term) but needs more power, hence heavier power plant (second term). There is an **optimum exhaust speed** for each mission, of order the characteristic speed $\sqrt{2\eta_tt_b/\alpha}$.
Apply :: Long missions (large $t_b$) and light power plants (small $\alpha$) favor high $I_{sp}$. Thruster efficiency itself varies with $I_{sp}$: the book quotes a correlation (10.44) giving 45–85% for xenon ion thrusters over $I_{sp}$ 2000–6000 s.

[TODO: copy the form of the efficiency correlation (10.44) and the modified payload equation (10.45)]

## Orbital mechanics essentials

Two-body problem, central gravity $F_r = -GM'\mathcal M/r^2$ (10.46), with $F_r$ = radial force, $G$ = gravitational constant, $M'$ = planet mass, $\mathcal M$ = spacecraft mass, $r$ = distance from the planet center. Angular momentum per unit mass $h = r^2\dot\theta$ is constant (10.48); $\theta$ = angle around the orbit. Orbits are conics (10.50)–(10.51), with eccentricity $e$ set by energy and angular momentum.

Symbols: $E$ orbital energy; $u$ orbital speed; $\mu = GM'$ gravitational parameter (m³/s²); $a$ semi-major axis; $\tau$ orbital period.

| Quantity | Formula | Note |
|---|---|---|
| Specific orbital energy | $\dfrac{E}{\mathcal M} = \dfrac{u^2}{2} - \dfrac{\mu}{r} = -\dfrac{\mu}{2a}$ | (10.55), (10.57)–(10.58); $\mu = GM'$ |
| Circular speed | $u_{circ} = \sqrt{\mu/r}$ | (10.61) |
| Escape speed | $u_{esc} = \sqrt{2\mu/r}$ | (10.60) |
| Period | $\tau = 2\pi\sqrt{a^3/\mu}$ | (10.62) |
| Vis-viva | $u^2 = \mu\left(\dfrac2r - \dfrac1a\right)$ | from the energy equation |

Earth: $\mu = 3.986\times10^{14}$ m³/s², radius $R_E = 6371$ km. At 300 km: $u_{circ} = 7.73$ km/s, period 90.4 min; escape from the surface 11.2 km/s.

Assumes :: Point masses (or spheres), no drag, no third bodies, impulsive burns for the transfer results below.
Means :: Energy depends only on semi-major axis. Negative energy = bound (ellipse), zero = parabola (escape), positive = hyperbola.

### Hohmann transfer

Most energy-efficient two-impulse transfer between coplanar circular orbits: an ellipse tangent to both.

$$
a_t = \frac{r_1 + r_2}{2},\qquad
\Delta u_1 = \sqrt{\mu\left(\frac{2}{r_1} - \frac{1}{a_t}\right)} - \sqrt{\frac{\mu}{r_1}},\qquad
\Delta u_2 = \sqrt{\frac{\mu}{r_2}} - \sqrt{\mu\left(\frac{2}{r_2} - \frac{1}{a_t}\right)}
$$

Where:
+ $r_1$, $r_2$: radii of the initial and final circular orbits (m)
+ $a_t$: semi-major axis of the transfer ellipse (m)
+ $\Delta u_1$, $\Delta u_2$: speed changes at departure and arrival (m/s)

Apply :: LEO (300 km) to GEO (42,164 km radius): $\Delta u_1 = 2.43$ km/s, $\Delta u_2 = 1.47$ km/s, total 3.90 km/s (plus plane change in practice). The book's Earth–Mars Hohmann example adds escape and arrival burns (10.63).

### Oberth effect

Burning deep in a gravity well, at high speed, gives more energy per unit $\Delta u$ because kinetic energy goes as $u^2$. Escape plus a hyperbolic excess $\Delta u_T$ in one burn from low orbit needs

$$
u_{Oberth} = \sqrt{u_{esc}^2 + (\Delta u_T)^2} \qquad (10.64)
$$

Where:
+ $u_{Oberth}$: single-burn speed change needed from low orbit (m/s)
+ $u_{esc}$: escape speed at the burn point (m/s)
+ $\Delta u_T$: desired hyperbolic excess speed (m/s)

which is less than the separate sum $u_{esc} + \Delta u_T$.

### Low-thrust spirals

With small continuous tangential thrust (electric propulsion), the vehicle spirals out slowly (10.66). For a slow spiral between circular orbits the total $\Delta u$ is approximately the difference in circular speeds, $|u_{circ,1} - u_{circ,2}|$, larger than the Hohmann total but achievable at very high $I_{sp}$. [TODO: confirm this approximation against the book's spiral analysis]
