# Formula sheet: Aerodynamics

Equation numbers are Anderson, *Fundamentals of Aerodynamics*, 6th ed. Air: $\gamma = 1.4$, $R = 287$ J/(kg·K) $= 1716$ ft·lb/(slug·°R), $c_p = 1005$ J/(kg·K), $Pr = 0.71$. Sea level: $\rho = 1.225$ kg/m³, $p = 101{,}325$ Pa, $T = 288.15$ K, $\mu = 1.789\times10^{-5}$ kg/(m·s), $a = 340.3$ m/s. Angles in **radians** in every theory formula.

See [Which equation applies?](equation-map.md) for the assumptions behind each. Every symbol is defined under its section below and in [Glossary and symbols](glossary.md). Subscript $\infty$ = freestream (far upstream), subscript $0$ = total (stagnation) value, superscript $*$ = value where $M = 1$.

## Fundamentals

Symbols: $L$, $D$ lift and drag (N); $N$, $A$ normal and axial force (N); $\alpha$ angle of attack; $C_L$, $C_p$, $c_f$ lift, pressure and skin-friction coefficients; $q_\infty$ dynamic pressure (Pa); $\rho$ density (kg/m³); $V$ speed (m/s); $S$ reference area (m²); $p$ static pressure (Pa); $\tau_w$ wall shear stress (Pa); $x_{cp}$ center of pressure; $M'_{LE}$ moment per span about the leading edge; $L'$ lift per span; $M$ Mach number; $a$ speed of sound; $Re$ Reynolds number; $c$ chord; $\mu$ viscosity; $g$ gravity; $h$ height of liquid column.

| Quantity | Formula |
|---|---|
| Lift, drag from body axes | $L = N\cos\alpha - A\sin\alpha$, $\;D = N\sin\alpha + A\cos\alpha$ |
| Coefficients | $C_L = \dfrac{L}{q_\infty S}$, $\;C_p = \dfrac{p - p_\infty}{q_\infty}$, $\;c_f = \dfrac{\tau_w}{q_\infty}$, $\;q_\infty = \tfrac12\rho_\infty V_\infty^2$ |
| Center of pressure | $x_{cp} = -M'_{LE}/L'$ |
| Similarity | $M = V/a$, $\;Re = \rho Vc/\mu$ |
| Hydrostatics | $dp = -\rho g\,dy$; manometer $\Delta p = \rho_{liq}g\Delta h$ |

## Governing equations

Symbols: $t$ time (s); $\mathbf V$ velocity vector, components $u$, $v$ (m/s); $\nabla$ gradient operator; $\mathbf f$ body force per unit mass; $h$ enthalpy (J/kg), $h_0$ total enthalpy; $\boldsymbol\xi$ vorticity (1/s); $\Gamma$ circulation (m²/s); $d\mathbf s$ element of a closed curve; $\psi$ stream function; $\phi$ velocity potential.

| Law | Differential form |
|---|---|
| Continuity | $\dfrac{\partial\rho}{\partial t} + \nabla\cdot(\rho\mathbf V) = 0$; incompressible $\nabla\cdot\mathbf V = 0$ |
| Momentum (inviscid) | $\rho\dfrac{D\mathbf V}{Dt} = -\nabla p + \rho\mathbf f$ |
| Euler (along streamline) | $dp = -\rho V\,dV$ |
| Energy (steady, adiabatic) | $h + V^2/2 = h_0$ |
| Substantial derivative | $\dfrac{D}{Dt} = \dfrac{\partial}{\partial t} + \mathbf V\cdot\nabla$ |
| Vorticity, circulation | $\boldsymbol\xi = \nabla\times\mathbf V$, $\;\Gamma = -\oint\mathbf V\cdot d\mathbf s$ |
| Stream function | $u = \partial\psi/\partial y$, $\;v = -\partial\psi/\partial x$ |
| Velocity potential | $\mathbf V = \nabla\phi$ |

## Incompressible inviscid

Symbols: $p_0$ total pressure (Pa); subscripts 1, 2 = two stations; $A$ duct area (m²); $\Lambda$ source strength (m²/s); $r$, $\theta$ polar coordinates; $V_r$, $V_\theta$ radial and tangential velocity; $L'$ lift per unit span (N/m).

| Quantity | Formula |
|---|---|
| Bernoulli | $p + \tfrac12\rho V^2 = p_0$ |
| Pitot (low speed) | $V = \sqrt{2(p_0 - p)/\rho}$ |
| Venturi | $V_2 = \sqrt{\dfrac{2(p_1 - p_2)}{\rho[1 - (A_2/A_1)^2]}}$ |
| Pressure coefficient | $C_p = 1 - (V/V_\infty)^2$ |
| Laplace | $\nabla^2\phi = 0$, $\;\nabla^2\psi = 0$ |
| Source | $V_r = \Lambda/(2\pi r)$ |
| Vortex | $V_\theta = -\Gamma/(2\pi r)$ |
| Cylinder (nonlifting) | $V_\theta = -2V_\infty\sin\theta$, $\;C_p = 1 - 4\sin^2\theta$ |
| Sphere | $C_p = 1 - \tfrac94\sin^2\theta$ |
| Kutta-Joukowski | $L' = \rho_\infty V_\infty\Gamma$ |

## Airfoils and wings

Symbols: $c_l$, $c_{m,c/4}$ section lift and quarter-chord moment coefficients; $\alpha_{L=0}$ zero-lift angle; $z(x)$ camber line height; $\theta_0$ transformed chord coordinate; $A_n$ Fourier coefficients; $x_{ac}$, $\bar x_{ac}$ aerodynamic center (distance, fraction of chord); $m_0$, $a_0$ slopes of $c_{m,c/4}$ and $c_l$ vs $\alpha$; $\alpha_i$ induced angle; $AR$ aspect ratio; $C_{D,i}$ induced drag coefficient; $e$ span (or Oswald) efficiency; $\delta$, $\tau$ planform correction factors; $a$ finite-wing lift slope; $C_{D,0}$ parasite drag coefficient; $\mathbf r$ vector from filament to point; $d\mathbf l$ filament element; $h$ distance from the filament.

| Quantity | Formula |
|---|---|
| Thin airfoil, symmetric | $c_l = 2\pi\alpha$, $\;c_{m,c/4} = 0$, $\;x_{ac} = x_{cp} = c/4$ |
| Thin airfoil, cambered | $c_l = 2\pi(\alpha - \alpha_{L=0})$, $\;\alpha_{L=0} = -\dfrac1\pi\displaystyle\int_0^\pi\dfrac{dz}{dx}(\cos\theta_0 - 1)\,d\theta_0$ |
| Fourier coefficients | $A_n = \dfrac2\pi\displaystyle\int_0^\pi\dfrac{dz}{dx}\cos n\theta_0\,d\theta_0$, $\;x = \tfrac c2(1 - \cos\theta_0)$ |
| Moment, center of pressure | $c_{m,c/4} = \tfrac\pi4(A_2 - A_1)$, $\;x_{cp} = \tfrac c4\left[1 + \tfrac{\pi}{c_l}(A_1 - A_2)\right]$ |
| Aerodynamic center from data | $\bar x_{ac} = 0.25 - m_0/a_0$ |
| Induced angle (elliptic) | $\alpha_i = C_L/(\pi AR)$ |
| Induced drag | $C_{D,i} = \dfrac{C_L^2}{\pi eAR}$, $\;e = 1/(1 + \delta)$ |
| Finite-wing lift slope | $a = \dfrac{a_0}{1 + a_0/(\pi AR)}$ (elliptic); $\;\dfrac{a_0}{1 + \frac{a_0}{\pi AR}(1 + \tau)}$ (general) |
| Helmbold (AR < 4) | $a = \dfrac{a_0}{\sqrt{1 + (a_0/\pi AR)^2} + a_0/(\pi AR)}$ |
| Airplane drag polar | $C_D = C_{D,0} + \dfrac{C_L^2}{\pi eAR}$ |
| Biot-Savart | $d\mathbf V = \dfrac{\Gamma}{4\pi}\dfrac{d\mathbf l\times\mathbf r}{\lvert\mathbf r\rvert^3}$; infinite filament $V = \Gamma/(2\pi h)$ |

## Thermodynamics and isentropic flow

Symbols: $R$ gas constant; $T$ temperature (K); $c_p$, $c_v$ specific heats; $\gamma$ ratio of specific heats; $s$ entropy (J/(kg·K)); $T_0$, $p_0$, $\rho_0$ total temperature, pressure, density; $M$ local Mach number.

| Quantity | Formula |
|---|---|
| State, energies | $p = \rho RT$, $\;h = c_pT$, $\;c_p = \dfrac{\gamma R}{\gamma - 1}$, $\;c_v = \dfrac{R}{\gamma - 1}$ |
| Entropy change | $s_2 - s_1 = c_p\ln\dfrac{T_2}{T_1} - R\ln\dfrac{p_2}{p_1}$ |
| Isentropic | $\dfrac{p_2}{p_1} = \left(\dfrac{\rho_2}{\rho_1}\right)^\gamma = \left(\dfrac{T_2}{T_1}\right)^{\gamma/(\gamma-1)}$ |
| Speed of sound | $a = \sqrt{\gamma RT} = \sqrt{\gamma p/\rho}$ |
| Total temperature | $\dfrac{T_0}{T} = 1 + \dfrac{\gamma-1}{2}M^2$ |
| Total pressure | $\dfrac{p_0}{p} = \left(1 + \dfrac{\gamma-1}{2}M^2\right)^{\gamma/(\gamma-1)}$ |
| Total density | $\dfrac{\rho_0}{\rho} = \left(1 + \dfrac{\gamma-1}{2}M^2\right)^{1/(\gamma-1)}$ |
| Sonic ratios ($\gamma = 1.4$) | $T^*/T_0 = 0.833$, $\;p^*/p_0 = 0.528$, $\;\rho^*/\rho_0 = 0.634$ |
| Subsonic pitot | $M^2 = \dfrac{2}{\gamma - 1}\left[\left(\dfrac{p_0}{p}\right)^{(\gamma-1)/\gamma} - 1\right]$ |

## Shocks and expansions

Symbols: subscripts 1, 2 = upstream and downstream of the wave; $u$ velocity normal to a normal shock; $\mu$ Mach angle; $\beta$ shock wave angle; $\theta$ flow deflection angle; $M_n$ Mach number component normal to the shock; $\nu$ Prandtl-Meyer function.

| Quantity | Formula |
|---|---|
| Normal shock $M_2$ | $M_2^2 = \dfrac{1 + \frac{\gamma-1}2M_1^2}{\gamma M_1^2 - \frac{\gamma-1}2}$ |
| Density, velocity | $\dfrac{\rho_2}{\rho_1} = \dfrac{u_1}{u_2} = \dfrac{(\gamma+1)M_1^2}{2 + (\gamma-1)M_1^2}$ |
| Pressure | $\dfrac{p_2}{p_1} = 1 + \dfrac{2\gamma}{\gamma+1}(M_1^2 - 1)$ |
| Temperature | $\dfrac{T_2}{T_1} = \dfrac{p_2}{p_1}\dfrac{\rho_1}{\rho_2}$; $\;T_{0,2} = T_{0,1}$ |
| Total pressure loss | $\dfrac{p_{0,2}}{p_{0,1}} = e^{-(s_2 - s_1)/R}$ |
| Rayleigh pitot | $\dfrac{p_{0,2}}{p_1} = \left[\dfrac{(\gamma+1)^2M_1^2}{4\gamma M_1^2 - 2(\gamma-1)}\right]^{\gamma/(\gamma-1)}\dfrac{1 - \gamma + 2\gamma M_1^2}{\gamma + 1}$ |
| Mach angle | $\mu = \sin^{-1}(1/M)$ |
| Oblique shock | $M_{n,1} = M_1\sin\beta$, $\;M_2 = M_{n,2}/\sin(\beta - \theta)$ |
| $\theta$-$\beta$-$M$ | $\tan\theta = 2\cot\beta\,\dfrac{M_1^2\sin^2\beta - 1}{M_1^2(\gamma + \cos2\beta) + 2}$ |
| Prandtl-Meyer | $\theta = \nu(M_2) - \nu(M_1)$ |
| $\nu(M)$ | $\sqrt{\dfrac{\gamma+1}{\gamma-1}}\tan^{-1}\sqrt{\dfrac{\gamma-1}{\gamma+1}(M^2 - 1)} - \tan^{-1}\sqrt{M^2 - 1}$ |

## Ducts and nozzles

Symbols: $A$ local area; $A^*$ sonic throat area; $u$ axial speed; $\dot m$ mass flow (kg/s); $A_{t,1}$, $A_{t,2}$ first and second throat areas.

| Quantity | Formula |
|---|---|
| Area-velocity | $\dfrac{dA}{A} = (M^2 - 1)\dfrac{du}{u}$ |
| Area-Mach | $\left(\dfrac{A}{A^*}\right)^2 = \dfrac{1}{M^2}\left[\dfrac{2}{\gamma+1}\left(1 + \dfrac{\gamma-1}2M^2\right)\right]^{(\gamma+1)/(\gamma-1)}$ |
| Choked mass flow | $\dot m = \dfrac{p_0A^*}{\sqrt{T_0}}\sqrt{\dfrac{\gamma}{R}\left(\dfrac{2}{\gamma+1}\right)^{(\gamma+1)/(\gamma-1)}}$ $(= 0.0404\,p_0A^*/\sqrt{T_0}$ air, SI$)$ |
| Second throat | $A_{t,2}/A_{t,1} \approx p_{0,1}/p_{0,2}$ |

## Compressible airfoils

Symbols: $\hat\phi$ perturbation potential (subscripts $x$, $y$ = partial derivatives); $\hat u$ perturbation velocity in $x$; $C_{p,0}$ incompressible $C_p$; $C_{p,cr}$ critical pressure coefficient; $\theta$ local surface angle to the flow; $g_c$, $g_t$ camber and thickness drag factors; $K_\pm$ characteristic invariants; $C_\pm$ characteristic lines; $C_{p,max}$ stagnation pressure coefficient behind a normal shock.

| Quantity | Formula |
|---|---|
| Linearized potential | $(1 - M_\infty^2)\hat\phi_{xx} + \hat\phi_{yy} = 0$ |
| Linearized $C_p$ | $C_p = -2\hat u/V_\infty$ |
| Prandtl-Glauert | $C_p = \dfrac{C_{p,0}}{\sqrt{1 - M_\infty^2}}$ (same for $c_l$, $c_m$) |
| Karman-Tsien | $C_p = \dfrac{C_{p,0}}{\sqrt{1 - M_\infty^2} + \frac{M_\infty^2}{1 + \sqrt{1 - M_\infty^2}}\frac{C_{p,0}}{2}}$ |
| Critical $C_p$ | $C_{p,cr} = \dfrac{2}{\gamma M_\infty^2}\left[\left(\dfrac{2 + (\gamma-1)M_\infty^2}{\gamma+1}\right)^{\gamma/(\gamma-1)} - 1\right]$ |
| Linearized supersonic | $C_p = \dfrac{2\theta}{\sqrt{M_\infty^2 - 1}}$ |
| Supersonic flat plate | $c_l = \dfrac{4\alpha}{\sqrt{M_\infty^2 - 1}}$, $\;c_d = \dfrac{4\alpha^2}{\sqrt{M_\infty^2 - 1}}$ |
| Supersonic thin airfoil drag | $c_d = \dfrac{4}{\sqrt{M_\infty^2 - 1}}(\alpha^2 + g_c^2 + g_t^2)$ |
| MOC | $\theta + \nu = K_-$ on $C_-$, $\;\theta - \nu = K_+$ on $C_+$ |
| Newtonian | $C_p = 2\sin^2\theta$; modified $C_p = C_{p,max}\sin^2\theta$ |
| Newtonian flat plate | $c_l = 2\sin^2\alpha\cos\alpha$, $\;c_d = 2\sin^3\alpha$ |

## Viscous flow

Symbols: $\tau$ shear stress; $\dot q$ heat flux (W/m²); $k$ thermal conductivity; $\mu_0$, $T_0$ Sutherland reference values; $Pr$ Prandtl number; $u_e$ edge (or moving plate) speed; $D$ plate gap; $y$ distance from wall; $r$ recovery factor; $T_{aw}$ adiabatic wall temperature; $T_e$ edge temperature; $C_H$ Stanton number; $\delta$, $\delta^*$, $\theta$ boundary-layer, displacement and momentum thickness; $Re_x$, $Re_c$ Reynolds numbers based on $x$ and on plate length $c$; $C_f$ total skin friction coefficient; $T^*$ reference temperature; $M_e$ edge Mach number; $T_w$ wall temperature; $Re_{x,cr}$ transition Reynolds number.

| Quantity | Formula |
|---|---|
| Shear, conduction | $\tau = \mu\,\partial u/\partial y$, $\;\dot q = -k\,\partial T/\partial y$ |
| Sutherland | $\dfrac{\mu}{\mu_0} = \left(\dfrac{T}{T_0}\right)^{3/2}\dfrac{T_0 + 110}{T + 110}$ |
| Prandtl number | $Pr = \mu c_p/k$ |
| Couette | $u = u_e y/D$, $\;\tau = \mu u_e/D$ |
| Recovery factor | $r = \dfrac{T_{aw} - T_e}{T_0 - T_e}$; Couette $Pr$, laminar plate $\sqrt{Pr}$, turbulent $\approx Pr^{1/3}$ |
| Reynolds analogy | $C_H/c_f = \tfrac12Pr^{-1}$ (Couette), $\tfrac12Pr^{-2/3}$ (laminar plate) |
| Displacement thickness | $\delta^* = \int_0^\infty\left(1 - \dfrac{\rho u}{\rho_eu_e}\right)dy$ |
| Momentum thickness | $\theta = \int_0^\infty\dfrac{\rho u}{\rho_eu_e}\left(1 - \dfrac{u}{u_e}\right)dy$ |
| Laminar plate | $c_f = \dfrac{0.664}{\sqrt{Re_x}}$, $C_f = \dfrac{1.328}{\sqrt{Re_c}}$, $\delta = \dfrac{5.0x}{\sqrt{Re_x}}$, $\delta^* = \dfrac{1.72x}{\sqrt{Re_x}}$, $\theta = \dfrac{0.664x}{\sqrt{Re_x}}$ |
| Turbulent plate | $\delta = \dfrac{0.37x}{Re_x^{1/5}}$, $\;C_f = \dfrac{0.074}{Re_c^{1/5}}$ |
| Reference temperature | $\dfrac{T^*}{T_e} = 1 + 0.032M_e^2 + 0.58\left(\dfrac{T_w}{T_e} - 1\right)$ |
| Transition (typical) | $Re_{x,cr} \approx 5\times10^5$ |
