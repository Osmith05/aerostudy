# Formula sheet: Propulsion

Equation numbers are Hill & Peterson, *Mechanics and Thermodynamics of Propulsion*, 2nd ed. $g_0 = 9.80665$ m/s², $\mathcal R = 8314$ J/(kmol·K), air $R = 287$ J/(kg·K). See [Which equation applies?](equation-map.md) for assumptions. Every symbol is defined under its section and in [Glossary and symbols](glossary.md). A leading 0 in a subscript means stagnation value at that station.

## Thermodynamics

Symbols: $p$ pressure; $v$ specific volume; $R$ gas constant; $\mathcal R$ universal gas constant; $\mathcal M$ molecular weight; $c_p$, $c_v$ specific heats; $\gamma$ ratio of specific heats; $s$ entropy; $T$ temperature; $T_0$, $p_0$ stagnation temperature and pressure; $M$ Mach number; $X_i$ mole fraction; $p_i$ partial pressure; subscript $m$ mixture; $\Delta H_{RP}$ heat of reaction; $n$ moles; $Q_f$ heat of formation; $K_p$, $K_n$ equilibrium constants; $\alpha$, $\beta$, $\mu$, $\nu$ moles of reactants $A$, $B$ and products $M$, $N$.

| Quantity | Formula |
|---|---|
| Perfect gas | $pv = RT$, $\;R = \mathcal R/\mathcal M$, $\;c_p - c_v = R$, $\;c_p = \dfrac{\gamma R}{\gamma - 1}$ |
| Entropy | $ds = c_p\dfrac{dT}{T} - R\dfrac{dp}{p}$ |
| Isentropic | $\dfrac{p_2}{p_1} = \left(\dfrac{T_2}{T_1}\right)^{\gamma/(\gamma-1)}$ |
| Stagnation | $\dfrac{T_0}{T} = 1 + \dfrac{\gamma - 1}{2}M^2$, $\;\dfrac{p_0}{p} = \left(1 + \dfrac{\gamma - 1}{2}M^2\right)^{\gamma/(\gamma-1)}$ |
| Loss and entropy | $s_2 - s_1 = -R\ln(p_{02}/p_{01})$ (adiabatic) |
| Mixtures | $p_i/p_m = X_i$, $\;\mathcal M_m = \sum X_i\mathcal M_i$ |
| Heat of reaction | $\Delta H_{RP} = \sum(nQ_f)_{prod} - \sum(nQ_f)_{react}$ |
| Equilibrium | $K_p = \dfrac{p_M^\mu p_N^\nu}{p_A^\alpha p_B^\beta}$, $\;K_n = p_m^{\alpha+\beta-\mu-\nu}K_p$ |

## Airbreathing performance

Symbols: $\mathcal F$ thrust; $\dot m_a$ air mass flow; $f$ fuel-air ratio; $u$ flight speed; $u_e$ exhaust speed; $p_e$, $p_a$ exit and ambient pressure; $A_e$ exit area; subscripts $H$, $C$ hot core and cold bypass; $\eta_p$, $\eta_{th}$, $\eta_o$ propulsive, thermal and overall efficiency; $\dot m_f$ fuel mass flow; $Q_R$ heating value; TSFC thrust specific fuel consumption; $s$ range; $g$ gravity; $L/D$ lift-to-drag ratio; $m_1$, $m_2$ start and end mass.

| Quantity | Formula |
|---|---|
| Thrust | $\mathcal F = \dot m_a[(1 + f)u_e - u] + (p_e - p_a)A_e$ |
| Two streams | $\mathcal F = \dot m_{aH}[(1 + f)u_{eH} - u] + \dot m_{aC}(u_{eC} - u)$ |
| Propulsive efficiency | $\eta_p = \dfrac{\mathcal Fu}{\dot m_a[(1+f)u_e^2/2 - u^2/2]} \approx \dfrac{2u}{u + u_e}$ |
| Thermal efficiency | $\eta_{th} = \dfrac{(1+f)u_e^2/2 - u^2/2}{fQ_R}$ |
| Overall efficiency | $\eta_o = \eta_p\eta_{th} = \dfrac{\mathcal Fu}{\dot m_fQ_R}$ |
| TSFC | $\dfrac{\dot m_f}{\mathcal F} = \dfrac{u}{\eta_oQ_R}$ |
| Breguet range | $s = \dfrac{\eta_oQ_R}{g}\dfrac{L}{D}\ln\dfrac{m_1}{m_2}$ |
| Unit conversion | 1 lb/(lbf·h) = 28.3 mg/(N·s) |

## Ramjet

Symbols: stations $a$ freestream, 2 burner inlet, 4 burner exit, $e$ exit; $T_{04}$ burner exit stagnation temperature; $T_{0a}$ freestream stagnation temperature; $r_d$, $r_c$, $r_n$ diffuser, combustor and nozzle stagnation-pressure ratios.

| Quantity | Formula |
|---|---|
| Ideal exhaust speed | $u_e = u\sqrt{T_{04}/T_{0a}}$ |
| Fuel-air ratio | $f = \dfrac{T_{04}/T_{0a} - 1}{Q_R/(c_pT_{0a}) - T_{04}/T_{0a}}$ |
| Ideal thermal efficiency | $\eta_{th} = 1 - T_a/T_{0a}$ |
| Component losses | $r_d = p_{02}/p_{0a}$, $\;r_c = p_{04}/p_{02}$, $\;r_n = p_{0e}/p_{04}$ |

## Turbojet and turbofan cycle

Symbols: stations 2 compressor (or fan) inlet, 3 compressor exit, 4 turbine inlet, 5 turbine exit, 6 nozzle inlet, 8 fan exit; $\eta_d$, $\eta_c$, $\eta_t$, $\eta_n$, $\eta_f$ diffuser, compressor, turbine, nozzle and fan efficiencies; $\pi_c$, $\pi_f$ compressor and fan pressure ratios; $B$ bypass ratio; $u_{ef}$ fan exhaust speed; $\alpha_{opt}$ best turboprop energy split; $\Delta h$ available enthalpy drop; $\eta_{pr}$, $\eta_g$, $\eta_{pt}$ propeller, gearbox and power-turbine efficiencies; $\delta$, $\theta$ pressure and temperature ratios to sea level; $N$ shaft speed.

| Step | Formula |
|---|---|
| Diffuser | $T_{02} = T_a(1 + \frac{\gamma-1}{2}M^2)$, $\;p_{02} = p_a[1 + \eta_d(T_{02}/T_a - 1)]^{\gamma/(\gamma-1)}$ |
| Compressor | $T_{03} = T_{02}\left[1 + \dfrac{\pi_c^{(\gamma_c-1)/\gamma_c} - 1}{\eta_c}\right]$ |
| Burner | $f = \dfrac{T_{04}/T_{03} - 1}{Q_R/(c_pT_{03}) - T_{04}/T_{03}}$ |
| Turbine work | $T_{05} = T_{04} - (T_{03} - T_{02})$ $\;[- B(T_{08} - T_{02})$ with fan$]$ |
| Turbine pressure | $p_{05} = p_{04}\left[1 - \dfrac{1 - T_{05}/T_{04}}{\eta_t}\right]^{\gamma_t/(\gamma_t-1)}$ |
| Nozzle | $u_e = \sqrt{2\eta_nc_pT_{06}\left[1 - (p_a/p_{06})^{(\gamma-1)/\gamma}\right]}$ |
| Fan | $T_{08} = T_{02}\left[1 + \dfrac{\pi_f^{(\gamma_f-1)/\gamma_f} - 1}{\eta_f}\right]$ |
| Turbofan TSFC | $\dfrac{f}{(1+f)u_e - u + B(u_{ef} - u)}$ |
| Turboprop split | $\alpha_{opt} = 1 - \dfrac{u^2}{2\Delta h}\dfrac{\eta_n}{(\eta_{pr}\eta_g\eta_{pt})^2}$ |
| Corrected parameters | $\mathcal F/\delta$, $\;\dot m_f/(\delta\sqrt\theta)$, $\;N/\sqrt\theta$, $\;\dot m_a\sqrt\theta/\delta$ |

## Rockets: vehicle

Symbols: $\dot m$ propellant mass flow; $u_{eq}$ equivalent exhaust velocity; $I_{sp}$ specific impulse; $g_0$ standard gravity; $\Delta u$ velocity change; $M_0$, $M_b$ initial and burnout mass; $\theta$ flight path angle from vertical; $t_b$ burn time; $\mathcal D$ drag; $C_D$ drag coefficient; $\rho$ air density; $A_f$ frontal area; $\mathcal R$ mass ratio; $\lambda$ payload ratio; $\varepsilon$ structural coefficient; $M_L$, $M_s$ payload and structural mass; $n$ number of stages; $M_{01}$ total initial mass; $\eta_t$ thruster efficiency; $\mathcal P$ electric power; $\alpha$ power-plant specific mass (kg/W).

| Quantity | Formula |
|---|---|
| Thrust | $\mathcal F = \dot mu_e + (p_e - p_a)A_e = \dot mu_{eq}$ |
| Specific impulse | $I_{sp} = \dfrac{\mathcal F}{\dot mg_0} = \dfrac{u_{eq}}{g_0}$ |
| Rocket equation | $\Delta u = u_{eq}\ln\dfrac{M_0}{M_b} - g\cos\theta\,t_b$ |
| Drag | $\mathcal D = C_D\tfrac12\rho u^2A_f$ |
| Mass ratio | $\mathcal R = \dfrac{1 + \lambda}{\varepsilon + \lambda}$, $\;\lambda = \dfrac{M_L}{M_0 - M_L}$, $\;\varepsilon = \dfrac{M_s}{M_s + M_p}$ |
| Multistage | $u_n = \sum u_{ei}\ln\mathcal R_i$; identical: $\dfrac{M_{01}}{M_L} = \left(\dfrac{1 + \lambda}{\lambda}\right)^n$ |
| Single-stage limit | $\Delta u_{max} = u_e\ln(1/\varepsilon)$ |
| Electric | $\eta_t = \dfrac{\dot mu_e^2}{2\mathcal P}$, $\;\dfrac{M_L}{M_0} = e^{-\Delta u/u_e} - \dfrac{\alpha u_e^2}{2\eta_tt_b}(1 - e^{-\Delta u/u_e})$ |

## Orbits

Symbols: $\mu$ gravitational parameter; $r$ orbit radius; $a$ semi-major axis; $\tau$ period; $r_1$, $r_2$ initial and final orbit radii; $a_t$ transfer-orbit semi-major axis; $\Delta u_T$ hyperbolic excess speed; $R_E$ Earth radius.

| Quantity | Formula |
|---|---|
| Circular, escape | $u_{circ} = \sqrt{\mu/r}$, $\;u_{esc} = \sqrt{2\mu/r}$ |
| Energy, vis-viva | $\dfrac{u^2}{2} - \dfrac\mu r = -\dfrac{\mu}{2a}$ |
| Period | $\tau = 2\pi\sqrt{a^3/\mu}$ |
| Hohmann | $a_t = \dfrac{r_1 + r_2}{2}$; burns from vis-viva at $r_1$ and $r_2$ |
| Oberth | $u = \sqrt{u_{esc}^2 + \Delta u_T^2}$ |
| Earth | $\mu = 3.986\times10^{14}$ m³/s², $R_E = 6371$ km |

## Rockets: thrust chamber

Symbols: subscript 0 chamber, $^*$ throat, $e$ exit, $a$ ambient; $A^*$ throat area; $c^*$ characteristic velocity; $C_F$ thrust coefficient; $\lambda$ divergence factor; $\alpha$ nozzle cone half-angle; $L^*$ characteristic length; $V_c$ chamber volume.

| Quantity | Formula |
|---|---|
| Exhaust velocity | $u_e = \sqrt{\dfrac{2\gamma}{\gamma - 1}\dfrac{\mathcal RT_0}{\mathcal M}\left[1 - \left(\dfrac{p_e}{p_0}\right)^{(\gamma-1)/\gamma}\right]}$ |
| Choked mass flow | $\dot m = \dfrac{A^*p_0}{\sqrt{RT_0}}\sqrt{\gamma\left(\dfrac{2}{\gamma + 1}\right)^{(\gamma+1)/(\gamma-1)}}$ |
| Characteristic velocity | $c^* = \dfrac{p_0A^*}{\dot m}$; ideal $\dfrac{1}{\gamma}\left(\dfrac{\gamma+1}{2}\right)^{\frac{\gamma+1}{2(\gamma-1)}}\sqrt{\dfrac{\gamma\mathcal RT_0}{\mathcal M}}$ |
| Thrust coefficient | $C_F = \sqrt{\dfrac{2\gamma^2}{\gamma - 1}\left(\dfrac{2}{\gamma+1}\right)^{\frac{\gamma+1}{\gamma-1}}\left[1 - \left(\dfrac{p_e}{p_0}\right)^{\frac{\gamma-1}{\gamma}}\right]} + \dfrac{p_e - p_a}{p_0}\dfrac{A_e}{A^*}$ |
| Thrust | $\mathcal F = p_0A^*C_F = \dot mc^*C_F$, $\;I_{sp} = c^*C_F/g_0$ |
| Converging nozzle | $C_F = (\gamma + 1)\left(\dfrac{2}{\gamma+1}\right)^{\gamma/(\gamma-1)} - \dfrac{p_a}{p_0}$ |
| Divergence factor | $\lambda = \dfrac{1 + \cos\alpha}{2}$ |
| Characteristic length | $L^* = V_c/A^*$ |

## Heat transfer and turbomachinery

Symbols: $\dot q$ heat flux; $\dot Q$ heat rate; $h_g$, $h_L$ gas-side and coolant-side film coefficients; $T_{wa}$ adiabatic wall temperature; $T_{wh}$, $T_{wc}$ hot-side and coolant-side wall temperature; $T_L$ coolant temperature; $r$ recovery factor; $T_g$, $T_{0g}$ static and stagnation gas temperature; $A$ areas; $L$ wall thickness; $k_w$ wall conductivity; pump and turbine symbols as on the [turbopumps page](notes/13-turbopumps.md).

| Quantity | Formula |
|---|---|
| Gas-side convection | $\dot q = h_g(T_{wa} - T_{wh})$, $\;r = \dfrac{T_{wa} - T_g}{T_{0g} - T_g}$ |
| Series resistance | $\dot Q = \dfrac{T_{wa} - T_L}{1/(h_gA_g) + L/(k_wA_w) + 1/(h_LA_L)}$ |
| Bartz scaling | $h_g \propto p_0^{0.8}(A^*/A)^{0.9}$ |
| Euler pump work | $\mathcal P = \dot mU_2c_{\theta2}$ |
| Ideal pump | $\psi = \dfrac{\Delta p_0}{\rho U_2^2} = 1 - \phi\tan\beta_2$, $\;\phi = \dfrac{\dot m}{2\pi r_2b\rho U_2}$ |
| Specific speed, diameter | $n_s = \dfrac{\Omega Q^{1/2}}{(\Delta p_0/\rho)^{3/4}}$, $\;d_s = \dfrac{D(\Delta p_0/\rho)^{1/4}}{Q^{1/2}}$ |
| Cavitation | $\tau = \dfrac{p_{01} - p_v}{\frac12\rho U_t^2}$, $\;NPSH = \dfrac{p_{01} - p_v}{\rho g}$ |
| Turbine power | $\mathcal P_T = \dot m_T\eta_{ts}c_pT_{01}\left[1 - (p_2/p_{01})^{(\gamma-1)/\gamma}\right]$ |
| Pump power | $\dot m\Delta p_0/(\rho\eta_p)$ |
