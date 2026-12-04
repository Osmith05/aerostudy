Cards are grouped into decks by the `#` headings. Each `##` line is the front of a card; the text below it is the back.

# Foundations

## Why use a control volume rather than a system for engines?

Fluid crosses the boundary continuously; a fixed region lets the momentum equation give the force carried by the mounts directly.

## What property is conserved through an adiabatic nozzle or diffuser?

Stagnation enthalpy $h_0 = h + u^2/2$.

## How is entropy rise related to stagnation pressure in adiabatic perfect-gas flow?

$s_2 - s_1 = -R\ln(p_{02}/p_{01})$.

## Why does high chamber pressure reduce dissociation?

Dissociation increases the number of moles; by the equilibrium relation, higher pressure shifts composition toward fewer moles.

## Lower or higher heating value for engines, and why?

Lower: exhaust water stays vapor.

# Airbreathing

## Thrust equation for a single-stream engine?

$\mathcal F = \dot m_a[(1+f)u_e - u] + (p_e - p_a)A_e$.

## What is ram drag?

$\dot m_au$: momentum of the captured air at flight speed, subtracted from gross thrust.

## Propulsive efficiency (simplified) and its design lesson?

$\eta_p = 2u/(u + u_e)$. Move more air at lower jet velocity.

## Overall efficiency and its link to TSFC?

$\eta_o = \eta_p\eta_{th} = \mathcal Fu/(\dot m_fQ_R)$, so TSFC $= u/(\eta_oQ_R)$.

## Breguet range in propulsion form?

$s = \frac{\eta_oQ_R}{g}\frac LD\ln\frac{m_1}{m_2}$.

## Why does a ramjet produce no static thrust?

No ram compression at zero speed; the cycle pressure ratio is 1, so no net work.

## Ideal ramjet exhaust-to-flight speed ratio?

$\sqrt{T_{04}/T_{0a}}$, because $M_e = M$ for an ideal ramjet.

## Ideal ramjet thermal efficiency at Mach 2?

$1 - T_a/T_{0a} = 0.8/1.8 = 0.44$.

## Turbojet turbine outlet temperature (simple form)?

$T_{05} = T_{04} - (T_{03} - T_{02})$: turbine work equals compressor work.

## Actual compressor exit temperature with efficiency $\eta_c$?

$T_{03} = T_{02}[1 + (\pi_c^{(\gamma-1)/\gamma} - 1)/\eta_c]$.

## Effect of raising turbine inlet temperature on a turbojet?

Specific thrust rises strongly; optimum compressor pressure ratio moves higher.

## Why do turbofans have lower TSFC than turbojets at subsonic cruise?

Higher propulsive efficiency: lower average jet velocity over a larger mass flow.

## What extra term appears in the turbofan turbine energy balance?

$-B(T_{08} - T_{02})$, the fan work.

## What does an afterburner trade?

Large thrust increase for a large TSFC increase (heat added at low pressure).

## Corrected thrust and corrected fuel flow?

$\mathcal F/\delta$ and $\dot m_f/(\delta\sqrt\theta)$.

# Rockets

## Rocket thrust and equivalent velocity?

$\mathcal F = \dot mu_e + (p_e - p_a)A_e = \dot mu_{eq}$.

## Specific impulse in seconds from $u_{eq}$?

$I_{sp} = u_{eq}/g_0$.

## Rocket equation with gravity loss?

$\Delta u = u_{eq}\ln(M_0/M_b) - g\cos\theta\,t_b$.

## Why can't a single stage exceed $u_e\ln(1/\varepsilon)$?

Even with zero payload, the mass ratio is at most $1/\varepsilon$.

## Mass ratio in terms of payload ratio and structural coefficient?

$\mathcal R = (1 + \lambda)/(\varepsilon + \lambda)$.

## What do $c^*$ and $C_F$ each measure?

$c^*$: propellant and chamber. $C_F$: nozzle. $\mathcal F = \dot mc^*C_F$.

## Which area ratio maximizes $C_F$ at a given ambient pressure?

The one giving $p_e = p_a$ (optimum expansion).

## Why does LOX/LH₂ beat LOX/RP-1 in $I_{sp}$ despite a lower flame temperature?

Much lower molecular weight of the products; $u_e \propto \sqrt{T_0/\mathcal M}$.

## Divergence factor of a 15° conical nozzle?

$(1 + \cos15^\circ)/2 = 0.983$.

## Where is rocket heat flux highest, and why?

At the throat: highest mass flux and thinnest boundary layer.

## How does gas-side heat transfer scale with chamber pressure?

$h_g \propto p_0^{0.8}$ (Bartz).

## What is $L^*$?

Characteristic length $V_c/A^*$: chamber residence-time measure.

## Electric propulsion trade-off in one sentence?

Higher exhaust speed saves propellant but needs more power and a heavier power plant, so each mission has an optimum $I_{sp}$.

## Circular and escape speed at radius $r$?

$\sqrt{\mu/r}$ and $\sqrt{2\mu/r}$.

## Total Hohmann $\Delta u$ from 300 km LEO to GEO?

About 3.9 km/s (2.43 + 1.47).

## What is the Oberth effect?

Burning at high speed deep in a gravity well gives more energy per unit $\Delta u$: $\sqrt{u_{esc}^2 + \Delta u_T^2} < u_{esc} + \Delta u_T$.

# Turbomachinery

## Why use turbopumps instead of pressurized tanks for large engines?

High feed pressure would need thick, heavy tanks; pumps let tanks stay at low pressure.

## Ideal centrifugal pump head coefficient?

$\psi = 1 - \phi\tan\beta_2$.

## What does specific speed tell you?

The best pump type for a duty: low $n_s$ centrifugal, high $n_s$ axial.

## Cavitation parameter and what lowers the risk?

$\tau = (p_{01} - p_v)/(\frac12\rho U_t^2)$; inducers with small blade angles let pumps run at low NPSH.

## Gas-generator vs staged-combustion cycle?

Gas generator dumps turbine exhaust (small $I_{sp}$ loss, simple); staged combustion feeds it to the chamber (high $p_0$, complex).
