# Set 1: atmosphere and air data

Practice problems using the pitot-statics cluebag equations. Numbers are made up for review; solutions are hidden. Symbols follow the topic notes; any symbol not named in a problem is defined in [Glossary and symbols](../glossary.md).

Constants: $P_{SL} = 2116.2$ lb/ft², $\rho_{SL} = 0.0023769$ slug/ft³, $T_{SL} = 288.15$ K, $a_{SL} = 1116.4$ ft/s, 1 kt = 1.689 ft/s.

## 1. Standard atmosphere at 10,000 ft

Find $\theta$, $\delta$, $\sigma$, and the standard temperature, pressure, density and speed of sound at $H = 10{,}000$ ft.

<details>
<summary>Solution</summary>

$$
\theta = 1 - 6.87559\times10^{-6}(10{,}000) = 0.93124
$$

$$
\delta = \theta^{5.2559} = 0.68770,\qquad \sigma = \delta/\theta = 0.73848
$$

| | Value |
|---|---|
| $T$ | 268.34 K (−4.8 °C) |
| $P$ | 1455.3 lb/ft² |
| $\rho$ | 0.0017553 slug/ft³ |
| $a = a_{SL}\sqrt\theta$ | 1077.3 ft/s |

</details>

## 2. Airspeeds from impact pressure

At $H_c = 10{,}000$ ft on a standard day, the (position-corrected) impact pressure is $q_c = 60$ lb/ft². Find $M$, $V_t$, $V_e$ and $V_c$ in knots, and the dynamic pressure $\bar q$.

<details>
<summary>Solution</summary>

$P_a = 1455.3$ lb/ft² from Problem 1.

$$
M = \sqrt{5\left[\left(\frac{q_c}{P_a} + 1\right)^{2/7} - 1\right]} = \sqrt{5\left[(1.04123)^{0.2857} - 1\right]} = 0.2409
$$

$$
V_t = Ma = 0.2409(1077.3) = 259.6\text{ ft/s} = 153.7\text{ KTAS}
$$

$$
V_e = V_t\sqrt\sigma = 259.6\sqrt{0.73848} = 223.1\text{ ft/s} = 132.1\text{ KEAS}
$$

$$
V_c = a_{SL}\sqrt{5\left[\left(\frac{q_c}{P_{SL}} + 1\right)^{2/7} - 1\right]} = 223.6\text{ ft/s} = 132.4\text{ KCAS}
$$

$$
\bar q = 0.7P_aM^2 = 59.1\text{ lb/ft}^2
$$

$V_c - V_e = 0.3$ kt: compressibility correction is tiny at this low Mach. $\bar q$ is 1.4% below $q_c$, consistent with $q_c \approx \bar q(1 + M^2/4)$.

</details>

## 3. Tower fly-by reduction

Tower pressure altitude 2,300 ft. The aircraft passes at grid reading 4.5 div (31.4 ft/div). Tower ambient temperature 30 °C. Cockpit altimeter reads $H_i = 2{,}400$ ft and the lab instrument correction at that reading is $\Delta H_{ic} = +10$ ft. Find $\Delta H_{pc}$.

<details>
<summary>Solution</summary>

Standard temperature at the tower altitude:

$$
T_{std} = 288.15(1 - 6.87559\times10^{-6}\cdot2300) = 283.59\text{ K}
$$

Geometric height above the tower, converted to a pressure-altitude increment:

$$
H_c = 2300 + (4.5)(31.4)\frac{283.59}{303.15} = 2300 + 132.2 = 2432\text{ ft}
$$

$$
H_{ic} = 2400 + 10 = 2410\text{ ft},\qquad \Delta H_{pc} = H_c - H_{ic} = +22\text{ ft}
$$

The altimeter reads low, so the static port senses pressure higher than ambient ($\Delta P_p > 0$). The hot day shrinks the pressure-altitude equivalent of the 141 ft geometric height to 132 ft.

</details>

## 4. Ambient temperature from total temperature

The instrument-corrected total temperature probe reads 20 °C at $M = 0.5$. Recovery factor $K_t = 0.95$. Find the ambient temperature.

<details>
<summary>Solution</summary>

$$
T_a = \frac{T_{ic}}{1 + 0.2K_tM^2} = \frac{293.15}{1 + 0.2(0.95)(0.25)} = \frac{293.15}{1.0475} = 279.86\text{ K} = 6.7\text{ °C}
$$

Ignoring the recovery factor ($K_t = 1$) gives 6.0 °C, a 0.7 °C error.

</details>

## 5. Pressure altitude from static pressure

A trailing cone measures $P_a = 1600$ lb/ft². What is the pressure altitude?

<details>
<summary>Solution</summary>

$\delta = 1600/2116.2 = 0.75607$ (troposphere, since $\delta > 0.2234$).

$$
H_c = \frac{1 - \delta^{1/5.2559}}{6.87559\times10^{-6}} = 7{,}535\text{ ft}
$$

</details>

## 6. Concept check: which airspeed?

For each use, name the airspeed: (a) structural V-n limits, (b) navigation fuel planning, (c) planned test-card speed for a pitot-static point, (d) stall speed in the flight manual, (e) range performance analysis.

<details>
<summary>Solution</summary>

(a) KEAS (dynamic pressure); (b) KTAS and then ground speed; (c) KCAS (or KIAS on the card with the correction applied); (d) KCAS/KEAS, since stall occurs at a fixed equivalent airspeed for a given weight; (e) KTAS.

</details>
