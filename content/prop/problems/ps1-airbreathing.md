# Set 1: airbreathing engines

Practice problems in the style of Hill & Peterson ch. 5. Numbers were computed with `scripts/propulsion.py`. $Q_R = 45$ MJ/kg unless stated. Symbols follow the topic notes; any symbol not named in a problem is defined in [Glossary and symbols](../glossary.md).

## 1. Thrust and the three efficiencies

A turbojet in flight at $u = 250$ m/s has $\dot m_a = 100$ kg/s, $f = 0.02$, $u_e = 600$ m/s, $p_e = p_a$. Find thrust, $\eta_p$ (exact and simplified), $\eta_{th}$, $\eta_o$ and TSFC.

<details>
<summary>Solution</summary>

$$
\mathcal F = 100[(1.02)(600) - 250] = 36.2\ \text{kN}
$$

Kinetic-energy production rate: $100[\tfrac12(1.02)(600^2) - \tfrac12(250^2)] = 15.24$ MW.

| Quantity | Value |
|---|---|
| $\eta_p$ (5.8) | $\mathcal Fu/\dot{KE} = 9.05/15.24 = 0.594$ |
| $\eta_p$ simplified (5.9) | $2(250)/(850) = 0.588$ |
| $\eta_{th}$ | $15.24/(2 \times 45) = 0.169$ |
| $\eta_o$ | $0.594 \times 0.169 = 0.101$ |
| TSFC | $2/36{,}200 = 0.0552$ kg/(kN·s) |

Check: $\eta_o = \mathcal Fu/(\dot m_fQ_R) = 9.05/90 = 0.101$. Low $\eta_{th}$ for these made-up numbers; a real cruise turbojet is nearer 0.3–0.4.

</details>

## 2. Breguet range

A transport cruises with $\eta_o = 0.30$, $L/D = 17$, fuel $Q_R = 43$ MJ/kg, and burns fuel so that $m_1/m_2 = 1.3$. Estimate range.

<details>
<summary>Solution</summary>

$$
s = \frac{0.30(43\times10^6)}{9.807}(17)\ln1.3 = 5.87\times10^6\ \text{m} = 5870\ \text{km}
$$

Each factor enters linearly except mass ratio: a 10% gain in $\eta_o$ or $L/D$ gives 10% more range.

</details>

## 3. Ideal ramjet

Ideal ramjet at $M = 2$, $T_a = 216.7$ K, $T_{04} = 2000$ K, $\gamma = 1.4$, $c_p = 1004.5$ J/(kg·K). Find $T_{0a}$, $u$, $u_e$, $f$, specific thrust, TSFC, $\eta_{th}$, $\eta_p$.

<details>
<summary>Solution</summary>

$T_{0a} = 216.7(1.8) = 390.1$ K, $a = 295.1$ m/s, $u = 590.2$ m/s.

$$
u_e = 590.2\sqrt{2000/390.1} = 1336\ \text{m/s}
$$

$$
f = \frac{5.127 - 1}{45\times10^6/(1004.5 \times 390.1) - 5.127} = \frac{4.127}{109.7} = 0.0376
$$

$$
\frac{\mathcal F}{\dot m_a} = 1.0376(1336) - 590 = 796\ \text{N·s/kg},\qquad
\text{TSFC} = \frac{0.0376}{796} = 0.047\ \text{kg/(kN·s)}
$$

$\eta_{th} = 1 - 216.7/390.1 = 0.444$; $\eta_p = 2/(1 + 2.264) = 0.613$; $\eta_o \approx 0.27$.

</details>

## 4. Turbojet cycle (Table 5.1 assumptions)

Sea-level static ($p_a = 101.3$ kPa, $T_a = 288.2$ K), $\pi_c = 10$, $T_{04} = 1500$ K, Table 5.1 efficiencies and $\gamma$ values, burner $p_{04} = p_{03}$. Work through the stations to get $f$, $u_e$, specific thrust and TSFC.

<details>
<summary>Solution</summary>

| Step | Result |
|---|---|
| Diffuser ($M = 0$) | $T_{02} = 288.2$ K, $p_{02} = 101.3$ kPa |
| Compressor ($\gamma = 1.37$, $\eta_c = 0.85$) | $p_{03} = 1013$ kPa; $T_{03} = 288.2[1 + (10^{0.270} - 1)/0.85] = 580.6$ K |
| Burner ($\gamma = 1.35$, $c_p = 1107$) | $f = \dfrac{1500/580.6 - 1}{45\times10^6/(1107 \times 580.6) - 1500/580.6} = 0.0235$ |
| Turbine | $T_{05} = 1500 - (580.6 - 288.2) = 1207.6$ K |
| Turbine pressure ($\gamma = 1.33$, $\eta_t = 0.90$) | $p_{05} = 1013[1 - (1 - 0.8051)/0.90]^{4.03} = 378.7$ kPa |
| Nozzle ($\gamma = 1.36$, $c_p = 1084$, $\eta_n = 0.98$) | $u_e = \sqrt{2(0.98)(1084)(1207.6)[1 - (101.3/378.7)^{0.265}]} = 870$ m/s |

$$
\frac{\mathcal F}{\dot m_a} = 1.0235(870) = 890\ \text{N·s/kg},\qquad \text{TSFC} = 0.0235/890 = 0.0264\ \text{kg/(kN·s)}
$$

Consistent with the book's Fig. 5.19 magnitudes (about 0.9 kN·s/kg and 0.02–0.03 kg/(kN·s) static).

</details>

## 5. Turbofan thrust split

Core airflow 100 kg/s, $f = 0.025$, core $u_e = 500$ m/s; bypass ratio 5 with fan exhaust 300 m/s; flight speed 250 m/s; both nozzles perfectly expanded. Find total thrust, the fraction from the fan, and TSFC. Compare $\eta_p$ of each stream.

<details>
<summary>Solution</summary>

Core: $100[1.025(500) - 250] = 26.25$ kN. Fan: $500(300 - 250) = 25.0$ kN. Total 51.25 kN; fan share 49%.

TSFC $= 2.5/51{,}250 = 0.0488$ kg/(kN·s).

$\eta_p$: core $2(250)/(750) = 0.67$; fan $2(250)/(550) = 0.91$. The fan stream is the efficient one.

</details>

## 6. Turboprop energy split

A turboprop flies at 150 m/s with $\Delta h = 300$ kJ/kg available after the gas-generator turbine. $\eta_{pr} = 0.85$, $\eta_g = 0.98$, $\eta_{pt} = 0.90$, $\eta_n = 0.95$. Find the optimum fraction $\alpha$ to the power turbine.

<details>
<summary>Solution</summary>

$$
\alpha_{opt} = 1 - \frac{150^2}{2(300{,}000)}\frac{0.95}{(0.85 \times 0.98 \times 0.90)^2} = 1 - 0.0375 \times 1.69 = 0.937
$$

About 94% of the available energy should go to the propeller at this speed.

</details>

## 7. Concept check

(a) Why does specific thrust of a turbojet fall with flight Mach number at fixed $T_{04}$? (b) Why is ramjet TSFC very high at $M = 0.5$? (c) What happens to a turbofan's optimum bypass ratio as cruise Mach number rises?

<details>
<summary>Solution</summary>

(a) Ram drag $\dot m_au$ grows, and higher $T_{02}$ leaves less room for heat addition below $T_{04}$. (b) Ram pressure ratio is tiny, so ideal thermal efficiency $1 - T_a/T_{0a}$ is about 5%. (c) It falls: at higher $u$ a higher jet velocity is needed for useful thrust per unit airflow, and nacelle drag of a large fan grows.

</details>
