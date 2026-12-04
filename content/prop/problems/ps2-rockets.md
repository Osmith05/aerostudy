# Set 2: rockets

Practice problems in the style of Hill & Peterson ch. 10, 11 and 13. Numbers were computed with `scripts/propulsion.py`. $g_0 = 9.807$ m/s². Symbols follow the topic notes; any symbol not named in a problem is defined in [Glossary and symbols](../glossary.md).

## 1. Thrust, equivalent velocity and $I_{sp}$

A rocket has $\dot m = 100$ kg/s, $u_e = 3000$ m/s, $p_e = 50$ kPa, $A_e = 1$ m². Find thrust, $u_{eq}$ and $I_{sp}$ at sea level (101.325 kPa) and in vacuum. Is the nozzle over- or underexpanded at sea level?

<details>
<summary>Solution</summary>

| | Sea level | Vacuum |
|---|---|---|
| Pressure thrust | $(50 - 101.3)(1) = -51.3$ kN | $+50$ kN |
| $\mathcal F$ | $300 - 51.3 = 248.7$ kN | 350 kN |
| $u_{eq}$ | 2487 m/s | 3500 m/s |
| $I_{sp}$ | 254 s | 357 s |

$p_e < p_a$ at sea level: overexpanded.

</details>

## 2. Rocket equation and gravity loss

$I_{sp} = 300$ s, mass ratio 8. Find the ideal $\Delta u$, then the value for a 150 s vertical burn with constant $g = 9.81$ m/s² and no drag.

<details>
<summary>Solution</summary>

$u_{eq} = 300(9.807) = 2942$ m/s.

$$
\Delta u_{ideal} = 2942\ln8 = 6118\ \text{m/s},\qquad \Delta u = 6118 - 9.81(150) = 4646\ \text{m/s}
$$

Gravity costs 24% here. Shorter burns (higher thrust-to-weight) cut this loss, at the cost of heavier engines and higher acceleration loads.

</details>

## 3. Staging

A mission needs $\Delta u = 9$ km/s (losses included). Every stage has $u_e = 3.5$ km/s and $\varepsilon = 0.1$. Compare payload fractions for 1, 2 and 3 identical stages.

<details>
<summary>Solution</summary>

Single-stage limit: $3.5\ln(1/0.1) = 8.06$ km/s < 9 km/s. **One stage cannot do it** at any payload.

$n$ identical stages: solve $n(3.5)\ln\frac{1 + \lambda}{0.1 + \lambda} = 9$ for $\lambda$, then $M_L/M_{01} = [\lambda/(1 + \lambda)]^n$.

| Stages | $M_L/M_{01}$ |
|---|---|
| 1 | impossible |
| 2 | 0.038 |
| 3 | 0.047 |

Going from 2 to 3 stages adds about 22% more payload; going further gives diminishing returns against added complexity.

</details>

## 4. $c^*$, $C_F$ and thrust

A thrust chamber has $p_0 = 7$ MPa, $A^* = 0.05$ m², measured $c^* = 1800$ m/s, area ratio 40, $\gamma = 1.2$. Find $\dot m$, vacuum $C_F$, vacuum thrust and $I_{sp}$, and sea-level $C_F$ and thrust.

<details>
<summary>Solution</summary>

$$
\dot m = \frac{p_0A^*}{c^*} = \frac{7\times10^6(0.05)}{1800} = 194.4\ \text{kg/s}
$$

$A_e/A^* = 40$, $\gamma = 1.2$ → $M_e = 4.24$, $p_e/p_0 = 0.00209$.

Vacuum: $C_F = 1.884$, $\mathcal F = p_0A^*C_F = 659.5$ kN, $I_{sp} = c^*C_F/g_0 = 346$ s.

Sea level: $p_a/p_0 = 0.0145$; $C_F = 1.884 - 0.0145(40) = 1.305$, $\mathcal F = 456.8$ kN. Heavily overexpanded ($p_e = 14.6$ kPa vs 101 kPa ambient); in practice the flow would separate from the wall, so actual sea-level thrust would be somewhat higher than this attached-flow value.

</details>

## 5. Ideal exhaust velocity

Combustion products at $T_0 = 3500$ K, $\mathcal M = 22$ kg/kmol, $\gamma = 1.2$. Find $u_e$ for $p_e/p_0 = 0.001$, the infinite-expansion limit, and the ideal $c^*$.

<details>
<summary>Solution</summary>

$$
u_e = \sqrt{\frac{2(1.2)}{0.2}\frac{8314(3500)}{22}\left[1 - 0.001^{0.1667}\right]} = 3294\ \text{m/s}
$$

Limit ($p_e \to 0$): 3984 m/s. Ideal $c^* = 1773$ m/s.

Expanding by 1000:1 recovers 83% of the limiting velocity; the rest needs impractically large nozzles.

</details>

## 6. Conical nozzle loss

A conical nozzle has a 15° half-angle. What fraction of ideal thrust is delivered? What would a 25° cone give?

<details>
<summary>Solution</summary>

$\lambda = (1 + \cos15^\circ)/2 = 0.983$; $\lambda(25^\circ) = 0.953$. A 25° cone loses about 3 percentage points more, which is why bell nozzles are used: short like a steep cone, but nearly axial exit flow.

</details>

## 7. Orbits

Find circular speed and period at 300 km altitude, and the Hohmann $\Delta u$ from there to geostationary radius (42,164 km).

<details>
<summary>Solution</summary>

$r_1 = 6671$ km: $u_{circ} = \sqrt{3.986\times10^{14}/6.671\times10^6} = 7.73$ km/s, period 90.4 min.

$a_t = (6671 + 42{,}164)/2 = 24{,}418$ km. Perigee speed of transfer orbit 10.16 km/s → $\Delta u_1 = 2.43$ km/s. Apogee speed 1.61 km/s vs GEO circular 3.07 km/s → $\Delta u_2 = 1.47$ km/s. Total **3.90 km/s** (plane change not included).

</details>

## 8. Turbopump specific speed

A liquid-hydrogen pump ($\rho = 71$ kg/m³) delivers 70 kg/s with a 30 MPa stagnation pressure rise at 35,000 rpm. Find the dimensionless specific speed and comment on pump type.

<details>
<summary>Solution</summary>

$\Omega = 3667$ rad/s, $Q = 0.986$ m³/s, $\Delta p_0/\rho = 4.23\times10^5$ J/kg.

$$
n_s = \frac{3667(0.986)^{1/2}}{(4.23\times10^5)^{3/4}} = 0.22
$$

Low specific speed → centrifugal design. The huge head per unit density (low-density LH₂) is why such pumps need very high tip speeds and multiple stages (the SSME high-pressure fuel pump has three).

</details>
