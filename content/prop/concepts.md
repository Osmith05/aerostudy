# Key concepts: Propulsion

## Foundations

Control volume :: Fixed region in space that fluid crosses; the basis of every thrust derivation.
Stagnation enthalpy :: $h + u^2/2$; conserved in adiabatic, work-free flow (diffusers, nozzles).
Adiabatic efficiency :: Ratio of ideal (isentropic) to actual enthalpy change for compressors, or actual to ideal for turbines and nozzles.
Stagnation pressure ratio :: Loss measure for diffusers, burners and nozzles; tied to entropy rise.
Heating value :: Energy released per unit mass of fuel when products return to the reference temperature.
Adiabatic flame temperature :: Product temperature when combustion releases all its energy into the products with no heat loss.
Dissociation :: Breakup of combustion products at high temperature; lowers flame temperature; suppressed by high pressure.
Equilibrium constant :: Temperature-dependent ratio of partial pressures fixing equilibrium composition.
Frozen vs shifting equilibrium :: Nozzle-flow models with fixed composition vs instantly re-equilibrating composition.

## Airbreathing

Ram drag :: Momentum flux of captured air at flight speed, $\dot m_au$; subtracts from gross thrust.
Pressure thrust :: $(p_e - p_a)A_e$; zero for a perfectly expanded nozzle.
Propulsive efficiency :: Thrust power divided by the rate of kinetic-energy production; high when exhaust speed is close to flight speed.
Thermal efficiency :: Kinetic-energy (or shaft) power produced per unit fuel energy.
Overall efficiency :: Product of propulsive and thermal efficiency; thrust power per unit fuel power.
TSFC :: Fuel mass flow per unit thrust; equals $u/(\eta_oQ_R)$.
Specific thrust :: Thrust per unit air mass flow; sets engine size for a required thrust.
Ram compression :: Pressure rise from decelerating the incoming air; the only compression in a ramjet.
Turbine inlet temperature :: Maximum cycle temperature $T_{04}$, limited by turbine materials and cooling.
Bypass ratio :: Fan-only airflow divided by core airflow.
Afterburner :: Extra combustion after the turbine to raise jet velocity at high fuel cost.
Free turbine :: Power turbine on a separate shaft driving a propeller, rotor or generator.
Equivalent shaft power :: Shaft power plus jet thrust expressed as equivalent shaft power.
Corrected parameters :: Thrust, fuel flow, speed and airflow scaled by $\delta$ and $\theta$ so data from any altitude fall on one map.

## Rockets

Equivalent exhaust velocity :: $u_e + (p_e - p_a)A_e/\dot m$; thrust per unit propellant flow.
Specific impulse :: Thrust per unit weight flow of propellant, $u_{eq}/g_0$, in seconds.
Mass ratio :: Initial mass divided by burnout mass.
Payload ratio :: Payload mass divided by the rest of the stage's initial mass.
Structural coefficient :: Structure mass divided by structure plus propellant mass.
Gravity loss :: Velocity lost to gravity during the burn, $\approx g\cos\theta\,t_b$.
Staging :: Discarding empty structure in steps so later stages accelerate less dead mass.
Characteristic velocity :: $p_0A^*/\dot m$; figure of merit for propellant and combustion chamber.
Thrust coefficient :: $\mathcal F/(p_0A^*)$; figure of merit for the nozzle.
Optimum expansion :: Nozzle exit pressure equal to ambient; maximum thrust for that ambient pressure.
Overexpanded / underexpanded :: Exit pressure below / above ambient.
Divergence loss :: Thrust lost because conical-nozzle exit flow is not axial.
Altitude compensation :: Plug or expansion-deflection nozzles whose jet boundary adjusts to ambient pressure.
Characteristic length :: Chamber volume divided by throat area; residence-time measure.
Regenerative cooling :: Propellant flowing through wall channels to absorb heat before injection.
Recovery temperature :: Temperature an adiabatic wall reaches in the hot-gas flow.
Specific mass :: Power-plant mass per unit electric power for electric propulsion.
Oberth effect :: A given burn adds more energy when done at high speed deep in a gravity well.
Hohmann transfer :: Minimum two-impulse transfer between coplanar circular orbits along a tangent ellipse.

## Turbomachinery

Euler turbomachinery equation :: Shaft power equals mass flow times the change in $Uc_\theta$.
Head coefficient :: $\Delta p_0/(\rho U_2^2)$.
Flow coefficient :: Throughflow velocity divided by blade speed.
Specific speed :: $\Omega Q^{1/2}/(\Delta p_0/\rho)^{3/4}$; indicates the best pump type for a duty.
Cavitation :: Vapor formation where local pressure falls below vapor pressure; causes head breakdown.
NPSH :: Net positive suction head, $(p_{01} - p_v)/(\rho g)$.
Inducer :: Low-angle helical stage ahead of the main pump that tolerates low inlet pressure.
Gas-generator cycle :: Turbine driven by a separate combustor whose exhaust is dumped.
Staged-combustion cycle :: Turbine exhaust goes into the main chamber; allows high chamber pressure.
Expander cycle :: Fuel heated in the cooling jacket drives the turbine.
