# Formula sheet: Flight Test Engineering

Built from the course reference sheets (PerfEqsF3, FQEqsF3, Pitot Statics Summary Cluebag). $\gamma = 1.4$, $R = 1716$ ft²/(s²·°R), $P_{SL} = 2116.2$ lb/ft², $\rho_{SL} = 0.0023769$ slug/ft³, $T_{SL} = 288.15$ K, $a_{SL} = 1116.4$ ft/s $= 661.48$ kt, 1 kt = 1.689 ft/s, 1 nm = 6076.1 ft.

## Atmosphere

| | Troposphere ($H \le 36{,}089$ ft) | Stratosphere ($36{,}089$–$65{,}617$ ft) |
|---|---|---|
| $\theta = T/T_{SL}$ | $1 - 6.87559\times10^{-6}H$ | $0.751865$ |
| $\delta = P/P_{SL}$ | $\theta^{5.2559}$ | $0.223360\,e^{-4.80637\times10^{-5}(H - 36089.24)}$ |
| $\sigma = \rho/\rho_{SL}$ | $\theta^{4.2559}$ | $0.297075\,e^{-4.80637\times10^{-5}(H - 36089.24)}$ |
| $H_c$ from $\delta$ | $\dfrac{1 - \delta^{1/5.2559}}{6.87559\times10^{-6}}$ | $\dfrac{\ln(\delta/0.223360)}{-4.80637\times10^{-5}} + 36089.24$ |

$P = \rho RT$, $\;\sigma = \delta/\theta$, $\;a = \sqrt{\gamma RT} = a_{SL}\sqrt\theta$, $\;\Delta H_{tapeline} = \Delta H_c\,T_{test}/T_{std}$

## Air data

| Quantity | Formula |
|---|---|
| Impact pressure | $q_c = P_T - P_a$; measured $q_{c_{ic}} = P_T - P_s$ |
| Static position error | $\Delta P_p = P_s - P_a$; $\;\Delta H_{pc} \approx \Delta P_p/(\rho g)$ |
| Corrections | $H_c = H_i + \Delta H_{ic} + \Delta H_{pc}$; $\;V_c = V_i + \Delta V_{ic} + \Delta V_{pc}$; $\;M_c = M_{ic} + \Delta M_{pc}$ |
| Subsonic $q_c$ | $\dfrac{q_c}{P_a} = (1 + 0.2M^2)^{3.5} - 1$ |
| Supersonic $q_c$ | $\dfrac{q_c}{P_a} = \dfrac{166.921M^7}{(7M^2 - 1)^{2.5}} - 1$ |
| Mach (subsonic) | $M = \sqrt{5\left[\left(\tfrac{q_c}{P_a} + 1\right)^{2/7} - 1\right]}$ |
| True airspeed | $V_t = \sqrt{\tfrac{7P_a}{\rho_a}\left[\left(\tfrac{q_c}{P_a} + 1\right)^{2/7} - 1\right]} = Ma$ |
| Equivalent airspeed | $V_e = V_t\sqrt\sigma = Ma_{SL}\sqrt\delta$ |
| Calibrated airspeed | $V_c = a_{SL}\sqrt{5\left[\left(\tfrac{q_c}{P_{SL}} + 1\right)^{2/7} - 1\right]}$ $(V_c < a_{SL})$ |
| Compressibility | $V_e = f\,V_c$ |
| Dynamic pressure | $\bar q = \tfrac12\rho V_t^2 = \tfrac12\rho_{SL}V_e^2 = \tfrac{\gamma}{2}P_aM^2 = 0.7P_aM^2$ |
| Total temperature | $\dfrac{T_T}{T_a} = 1 + 0.2M^2$; with recovery $\dfrac{T_{ic}}{T_a} = 1 + 0.2K_tM^2$ |
| Tower fly-by | $H_c = H_{c,tower} + d\,\dfrac{T_{std}}{T_{test}}$ (Edwards grid 31.4 ft/div) |

## Aerodynamics

$$
L = \bar qSC_L,\quad D = \bar qSC_D,\quad C_D = C_{D_0} + kC_L^2,\quad k = \frac{1}{\pi AR\,e},\quad C_L = \frac{nW}{\bar qS} = \frac{nW}{1481\,\delta M^2S}
$$

## Standardization

| Method | Formula |
|---|---|
| Increment | $X_s = X_t + (\hat X_s - \hat X_t)$ |
| Ratio | $X_s = X_t\,\hat X_s/\hat X_t$ |
| Weight on stall speed | $V_{S,std} = V_S\sqrt{W_{std}/W_t}$ |
| PIW–VIW | $V_{IW} = V_e\sqrt{W_s/W}$, $\;P_{IW} = P\sqrt\sigma\,(W_s/W)^{3/2}$ |
| Jet | parameters are functions of $M$ and $W/\delta$; corrected fuel flow $\dot W_f/(\delta\sqrt\theta)$ |

## Takeoff

$$
S_g = \frac{W\,V_{TO}^2}{2g\left[T - D - \mu(W - L)\right]_{avg}},\qquad
S_a = \frac{W}{(T - D)_{avg}}\left[\frac{V_{50}^2 - V_{TO}^2}{2g} + 50\right]
$$

## Energy

$$
E_s = h + \frac{V^2}{2g},\qquad
P_s = \frac{dE_s}{dt} = \frac{P_a - P_r}{W} = \frac{(F_n - D)V}{W} = \frac{dh}{dt} + \frac{V}{g}\frac{dV}{dt}
$$

Tapeline rate of climb: $\left(\tfrac{dH}{dt}\right)_{tape} = \tfrac{T_t}{T_s}\left(\tfrac{dH}{dt}\right)_i$

## Turns

$$
R = \frac{V^2}{g\sqrt{n^2 - 1}},\qquad \omega = \frac{g\sqrt{n^2 - 1}}{V},\qquad n = \sqrt{\left(\frac{\omega V}{g}\right)^2 + 1},\qquad \text{level: } n = \frac{1}{\cos\phi}
$$

## Cruise

| Quantity | Formula |
|---|---|
| Specific range | $SR = \dfrac{V}{\dot W_f} = \dfrac{a\,M\,(L/D)}{TSFC\cdot W}$ |
| Range factor | $RF = SR\cdot W$ |
| Jet range | $R = \dfrac{2}{c_t}\sqrt{\dfrac{2}{\rho S}}\dfrac{C_L^{1/2}}{C_D}\left(W_0^{1/2} - W_1^{1/2}\right)$ |
| Jet endurance | $E = \dfrac{1}{c_t}\dfrac{C_L}{C_D}\ln\dfrac{W_0}{W_1}$ |
| Prop range | $R = \dfrac{\eta_p}{c}\dfrac{C_L}{C_D}\ln\dfrac{W_0}{W_1}$ |
| Prop endurance | $E = \dfrac{\eta_p}{c}\dfrac{C_L^{3/2}}{C_D}\sqrt{2\rho S}\left(W_1^{-1/2} - W_0^{-1/2}\right)$ |
| Optima | jet: max $E$ at $(L/D)_{max}$, max $R$ at $(C_L^{1/2}/C_D)_{max}$; prop: max $R$ at $(L/D)_{max}$, max $E$ at $(C_L^{3/2}/C_D)_{max}$ |

## Stall

$$
V_S = \sqrt{\frac{2nW}{\rho SC_{L,max}}},\qquad V_{SR} = \frac{V_{CL_{max}}}{\sqrt{n_{zw}}}\;\text{(Part 25)}
$$

## Flying qualities

| Quantity | Formula |
|---|---|
| Damped frequency | $\omega_d = \omega_n\sqrt{1 - \zeta^2}$ |
| Pole angle | $\theta = \tan^{-1}(\mathrm{Im}/\mathrm{Re})$, $\;\zeta = \cos\theta$ (from negative real axis) |
| Log decrement | $\delta = \ln(x_n/x_{n+1})$, $\;\zeta = \delta/\sqrt{4\pi^2 + \delta^2}$ |
| Nyquist | $f_{Nyq} = \dfrac{1}{2\Delta t}$ Hz, $\;\omega_{Nyq} = \dfrac{\pi}{\Delta t}$ rad/s |
| Resolution | $f_{res} = \dfrac{1}{T}$ Hz, $\;\omega_{res} = \dfrac{2\pi}{T}$ rad/s |
| Static margin | $SM = (x_n - x_{cg})/\bar c$ |
| Nondimensional rates | $\hat p = \dfrac{pb}{2V}$, $\;\hat q = \dfrac{q\bar c}{2V}$, $\;\hat r = \dfrac{rb}{2V}$ |

Rotational EOM with aero coefficients: see [FQ overview](notes/12-fq-overview.md).
