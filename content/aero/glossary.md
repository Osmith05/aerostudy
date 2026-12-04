# Glossary and symbols: Aerodynamics

Built from the **Key terms** and **Where** lists on each topic page (`python3 scripts/build_glossary.py`). Do not edit by hand; edit the topic page and rebuild.

## Terms

Adiabatic :: no heat added to or removed from the gas. <span class="gloss-src">[Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md)</span>
Adiabatic wall :: an insulated wall with no heat flow into or out of it. <span class="gloss-src">[Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md)</span>
Aerodynamic center :: the point on the chord about which the pitching moment does not change with angle of attack. <span class="gloss-src">[Airfoils: thin airfoil theory](notes/05-thin-airfoil.md)</span>
Airfoil :: the 2D cross-section shape of a wing. Airfoil results are "per unit span", marked with a prime ($L'$, $D'$, $M'$). <span class="gloss-src">[Forces, coefficients and similarity](notes/01-fundamentals.md)</span>
Angle of attack :: the angle $\alpha$ between the chord line and the relative wind. <span class="gloss-src">[Forces, coefficients and similarity](notes/01-fundamentals.md)</span>
Area rule :: shaping an aircraft so its total cross-sectional area changes smoothly from nose to tail, to cut transonic wave drag. <span class="gloss-src">[Subsonic compressible flow and transonic drag](notes/11-subsonic-compressible.md)</span>
Aspect ratio :: $AR = b^2/S$, span squared over planform area. Long, thin wings have high $AR$. <span class="gloss-src">[Finite wings: lifting-line theory](notes/06-finite-wings.md)</span>
Back pressure :: $p_B$, the pressure in the region the nozzle exhausts into. <span class="gloss-src">[Nozzles, diffusers and wind tunnels](notes/10-nozzles.md)</span>
Body force :: a force acting on the whole mass of an element at a distance, such as gravity. Compare surface forces (pressure, shear) that act on its boundary. <span class="gloss-src">[Governing equations of fluid motion](notes/02-governing-equations.md)</span>
Bound vortex :: the vortex placed along the wing span that represents the lift (it is "bound" to the wing). <span class="gloss-src">[Finite wings: lifting-line theory](notes/06-finite-wings.md)</span>
Boundary layer :: the thin layer of air next to a surface where viscosity slows the flow from freestream speed down to zero at the wall. <span class="gloss-src">[Forces, coefficients and similarity](notes/01-fundamentals.md), [Boundary layers and skin friction](notes/14-boundary-layers.md)</span>
Boundary-layer edge :: the outer limit of the boundary layer; quantities there carry subscript $e$. <span class="gloss-src">[Boundary layers and skin friction](notes/14-boundary-layers.md)</span>
Calorically perfect gas :: a perfect gas with constant specific heats $c_p$ and $c_v$. <span class="gloss-src">[Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md)</span>
Camber :: the maximum distance between the mean camber line and the chord line; a measure of how curved the airfoil is. <span class="gloss-src">[Airfoils: thin airfoil theory](notes/05-thin-airfoil.md)</span>
Center of pressure :: the point on the chord where the resultant aerodynamic force acts with zero moment. <span class="gloss-src">[Airfoils: thin airfoil theory](notes/05-thin-airfoil.md)</span>
CFD :: computational fluid dynamics; solving the flow equations numerically on a grid. <span class="gloss-src">[Subsonic compressible flow and transonic drag](notes/11-subsonic-compressible.md)</span>
Characteristic :: a line in the flow along which the governing PDEs reduce to simpler ODEs; in supersonic flow, the Mach lines. <span class="gloss-src">[Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md)</span>
Choked :: the state where the throat is at $M = 1$; mass flow cannot increase further by lowering back pressure. <span class="gloss-src">[Nozzles, diffusers and wind tunnels](notes/10-nozzles.md)</span>
Chord line :: the straight line from the leading edge (front) to the trailing edge (back) of an airfoil. Its length is the chord $c$. <span class="gloss-src">[Forces, coefficients and similarity](notes/01-fundamentals.md), [Airfoils: thin airfoil theory](notes/05-thin-airfoil.md)</span>
Circulation :: $\Gamma$, the line integral of velocity around a closed loop; a measure of the net "swirl" around a body. <span class="gloss-src">[Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md)</span>
Compatibility relation :: the ODE that holds along a characteristic. <span class="gloss-src">[Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md)</span>
Compressibility correction :: a rule (Prandtl-Glauert, Karman-Tsien, Laitone) that converts low-speed $C_p$ or $c_l$ data to a higher subsonic Mach number. <span class="gloss-src">[Subsonic compressible flow and transonic drag](notes/11-subsonic-compressible.md)</span>
Compressible flow :: flow in which density changes enough to matter, roughly $M > 0.3$. <span class="gloss-src">[Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md)</span>
Compression corner :: a wall that turns into the flow, producing an oblique shock. <span class="gloss-src">[Oblique shocks and expansion waves](notes/09-oblique-waves.md)</span>
Control volume :: a fixed region of space you draw around part of a flow and track what crosses its boundary (the control surface). Used for the integral equations. <span class="gloss-src">[Governing equations of fluid motion](notes/02-governing-equations.md)</span>
Couette flow :: flow between two parallel plates, one moving, the other fixed. <span class="gloss-src">[Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md)</span>
Critical Mach number :: $M_{cr}$, the freestream Mach number at which the local flow first reaches $M = 1$ somewhere on the body. <span class="gloss-src">[Subsonic compressible flow and transonic drag](notes/11-subsonic-compressible.md)</span>
Deflection angle :: $\theta$, the angle through which the flow is turned (for a wedge, the wedge half-angle). <span class="gloss-src">[Oblique shocks and expansion waves](notes/09-oblique-waves.md)</span>
Detached (bow) shock :: a curved shock standing off the nose of a blunt body or a wedge steeper than $\theta_{max}$. <span class="gloss-src">[Oblique shocks and expansion waves](notes/09-oblique-waves.md)</span>
Diffuser :: a duct that slows the flow and raises its static pressure. <span class="gloss-src">[Nozzles, diffusers and wind tunnels](notes/10-nozzles.md)</span>
Displacement thickness :: $\delta^*$, how far the boundary layer pushes the outer flow away from the wall. <span class="gloss-src">[Boundary layers and skin friction](notes/14-boundary-layers.md)</span>
Dissociation / ionization :: breaking of molecules into atoms / stripping of electrons at very high temperature. <span class="gloss-src">[Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md)</span>
Doublet :: a source and sink of equal strength brought together at zero spacing. <span class="gloss-src">[Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md)</span>
Downwash :: the downward velocity $w$ that the trailing vortices induce at the wing. <span class="gloss-src">[Finite wings: lifting-line theory](notes/06-finite-wings.md)</span>
Drag-divergence Mach number :: $M_{dd}$, the freestream Mach number at which drag starts to rise steeply. <span class="gloss-src">[Subsonic compressible flow and transonic drag](notes/11-subsonic-compressible.md)</span>
Dynamic pressure :: $q_\infty = \frac12\rho_\infty V_\infty^2$, the kinetic energy per unit volume of the freestream. Used to make forces dimensionless. <span class="gloss-src">[Forces, coefficients and similarity](notes/01-fundamentals.md), [Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md)</span>
Eddy viscosity :: $\mu_T$, an added "turbulent viscosity" that models the extra mixing of turbulence. <span class="gloss-src">[Boundary layers and skin friction](notes/14-boundary-layers.md)</span>
Enthalpy :: $h = e + p/\rho$, internal energy plus flow work, per unit mass. For a calorically perfect gas $h = c_pT$. <span class="gloss-src">[Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md)</span>
Entropy :: $s$, a state property that never decreases in an adiabatic process; it rises when friction, heat conduction or shocks are present. <span class="gloss-src">[Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md)</span>
Entropy layer :: a layer of high-entropy, rotational flow near the surface downstream of a blunt nose. <span class="gloss-src">[Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md)</span>
Equation of state :: a relation between $p$, $\rho$ and $T$. For air at normal conditions, the perfect gas law $p = \rho RT$. <span class="gloss-src">[Governing equations of fluid motion](notes/02-governing-equations.md)</span>
Euler equations :: the momentum equations with viscous terms removed. <span class="gloss-src">[Governing equations of fluid motion](notes/02-governing-equations.md)</span>
Expansion corner :: a wall that turns away from the flow, producing an expansion fan. <span class="gloss-src">[Oblique shocks and expansion waves](notes/09-oblique-waves.md)</span>
Expansion fan :: a fan-shaped region of Mach waves through which supersonic flow turns and speeds up smoothly. <span class="gloss-src">[Oblique shocks and expansion waves](notes/09-oblique-waves.md)</span>
Expansion wave :: a region where supersonic flow turns away from itself and speeds up smoothly and isentropically. <span class="gloss-src">[Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md)</span>
Finite wing :: a real 3D wing with tips, as opposed to a 2D airfoil of infinite span. <span class="gloss-src">[Finite wings: lifting-line theory](notes/06-finite-wings.md)</span>
Flow separation :: the boundary layer lifting off the surface when the pressure rises too fast in the flow direction; the flow near the wall reverses. <span class="gloss-src">[Airfoils: thin airfoil theory](notes/05-thin-airfoil.md)</span>
Flow tangency :: the boundary condition that flow cannot pass through a solid surface, so velocity normal to the surface is zero. <span class="gloss-src">[Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md)</span>
Fluid element :: an infinitesimally small parcel of fluid. Following one gives the differential equations. <span class="gloss-src">[Governing equations of fluid motion](notes/02-governing-equations.md)</span>
Freestream :: the undisturbed flow far upstream of the body, before the body has any effect on it. Freestream quantities carry the subscript $\infty$ ($V_\infty$, $p_\infty$, $\rho_\infty$). <span class="gloss-src">[Forces, coefficients and similarity](notes/01-fundamentals.md)</span>
Hypersonic :: roughly $M > 5$, where thin shock layers, high temperatures and viscous interaction appear. <span class="gloss-src">[Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md)</span>
Incompressible :: density treated as constant. Good for air below about Mach 0.3. <span class="gloss-src">[Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md)</span>
Induced angle of attack :: $\alpha_i$, the angle by which downwash tilts the local relative wind. <span class="gloss-src">[Finite wings: lifting-line theory](notes/06-finite-wings.md)</span>
Induced drag :: drag caused by the lift vector tilting back by $\alpha_i$; the cost of making lift with a finite span. <span class="gloss-src">[Finite wings: lifting-line theory](notes/06-finite-wings.md)</span>
Internal energy :: $e$, energy stored in the random motion of molecules, per unit mass. <span class="gloss-src">[Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md)</span>
Inviscid :: viscosity neglected, so no shear stress and no heat conduction. <span class="gloss-src">[Governing equations of fluid motion](notes/02-governing-equations.md)</span>
Irrotational :: flow with zero vorticity everywhere; fluid elements translate and deform but do not spin. <span class="gloss-src">[Governing equations of fluid motion](notes/02-governing-equations.md)</span>
Isentropic :: adiabatic and reversible; entropy stays constant. <span class="gloss-src">[Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md)</span>
Kutta condition :: the physical requirement that flow leaves a sharp trailing edge smoothly; it fixes the circulation of an airfoil. <span class="gloss-src">[Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md)</span>
Laminar / turbulent :: smooth, layered flow versus chaotic, mixing flow in the boundary layer. Transition is the change from one to the other. <span class="gloss-src">[Airfoils: thin airfoil theory](notes/05-thin-airfoil.md), [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md)</span>
Leading edge / trailing edge :: the front-most and rear-most points of an airfoil. <span class="gloss-src">[Airfoils: thin airfoil theory](notes/05-thin-airfoil.md)</span>
Lift curve :: plot of $c_l$ against $\alpha$. Its slope in the straight-line region is the lift slope $a_0$. <span class="gloss-src">[Airfoils: thin airfoil theory](notes/05-thin-airfoil.md)</span>
Linearized theory :: dropping products of small perturbation terms so the governing equation becomes linear and solvable. <span class="gloss-src">[Subsonic compressible flow and transonic drag](notes/11-subsonic-compressible.md)</span>
Mach line :: line inclined at the Mach angle $\mu = \sin^{-1}(1/M)$ along which small disturbances travel. <span class="gloss-src">[Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md)</span>
Mach number :: $M = V/a$, flow speed divided by the local speed of sound. <span class="gloss-src">[Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md)</span>
Mach wave :: an infinitely weak wave in supersonic flow, inclined at the Mach angle $\mu$. <span class="gloss-src">[Oblique shocks and expansion waves](notes/09-oblique-waves.md)</span>
Manometer :: a U-tube of liquid whose height difference $\Delta h$ measures a pressure difference. <span class="gloss-src">[Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md)</span>
Mean camber line :: the curve halfway between the upper and lower surfaces. <span class="gloss-src">[Airfoils: thin airfoil theory](notes/05-thin-airfoil.md)</span>
Momentum thickness :: $\theta$, a measure of the momentum lost in the boundary layer; directly tied to friction drag. <span class="gloss-src">[Boundary layers and skin friction](notes/14-boundary-layers.md)</span>
Navier-Stokes equations :: the full momentum equations including viscous stresses. <span class="gloss-src">[Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md)</span>
Newtonian fluid :: a fluid whose shear stress is proportional to the rate of strain (velocity gradient). Air and water are Newtonian. <span class="gloss-src">[Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md)</span>
Newtonian theory :: a model that treats the flow as particles striking the surface and losing their normal momentum. <span class="gloss-src">[Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md)</span>
No-slip condition :: the real (viscous) condition that fluid at a wall has zero velocity relative to the wall. Potential flow does not satisfy it. <span class="gloss-src">[Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md), [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md)</span>
Normal shock :: a shock wave perpendicular to the flow direction. Flow is supersonic ahead of it and subsonic behind it. <span class="gloss-src">[Speed of sound and normal shocks](notes/08-normal-shocks.md)</span>
Nozzle :: a duct that accelerates flow. A convergent-divergent (C-D) nozzle narrows to a throat then widens. <span class="gloss-src">[Nozzles, diffusers and wind tunnels](notes/10-nozzles.md)</span>
Oblique shock :: a shock inclined at an angle $\beta$ to the oncoming flow, formed when supersonic flow is turned into itself (e.g. by a wedge). <span class="gloss-src">[Oblique shocks and expansion waves](notes/09-oblique-waves.md)</span>
Overexpanded / underexpanded :: exit pressure below / above the back pressure; the flow adjusts outside the nozzle through shocks / expansion waves. <span class="gloss-src">[Nozzles, diffusers and wind tunnels](notes/10-nozzles.md)</span>
Parasite drag :: all drag not due to lift: skin friction and form drag of every component. <span class="gloss-src">[Finite wings: lifting-line theory](notes/06-finite-wings.md)</span>
Perfect gas :: a gas whose molecules exert no forces on each other except in collisions; obeys $p = \rho RT$. <span class="gloss-src">[Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md)</span>
Perturbation velocity :: the small change $\hat u$, $\hat v$ that a thin body adds to the uniform freestream. <span class="gloss-src">[Subsonic compressible flow and transonic drag](notes/11-subsonic-compressible.md)</span>
Pitot tube :: a forward-facing open tube that brings the flow to rest and reads total pressure. <span class="gloss-src">[Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md)</span>
Planform :: the shape of the wing seen from above. Planform area $S$ is the reference area. <span class="gloss-src">[Finite wings: lifting-line theory](notes/06-finite-wings.md)</span>
Point vortex :: an elementary flow where fluid circles a point with speed inversely proportional to radius. <span class="gloss-src">[Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md)</span>
Potential flow :: inviscid, irrotational flow, where velocity is the gradient of a scalar velocity potential $\phi$. <span class="gloss-src">[Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md)</span>
Prandtl relation :: $a^{*2} = u_1u_2$, linking the speeds on the two sides of a normal shock. <span class="gloss-src">[Speed of sound and normal shocks](notes/08-normal-shocks.md)</span>
Pressure gradient :: $dp/dx$. Favorable: pressure falling downstream. Adverse: pressure rising downstream (promotes separation). <span class="gloss-src">[Boundary layers and skin friction](notes/14-boundary-layers.md)</span>
Quasi-one-dimensional flow :: a duct-flow model where area varies with $x$ but properties are taken as uniform across each cross-section. <span class="gloss-src">[Nozzles, diffusers and wind tunnels](notes/10-nozzles.md)</span>
RANS :: Reynolds-averaged Navier-Stokes; the time-averaged equations used for turbulent CFD. <span class="gloss-src">[Boundary layers and skin friction](notes/14-boundary-layers.md)</span>
Ratio of specific heats :: $\gamma = c_p/c_v$; 1.4 for air at moderate temperatures. <span class="gloss-src">[Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md)</span>
Rayleigh pitot formula :: the equation for reading Mach number from a pitot probe in supersonic flow, where a shock sits in front of the probe. <span class="gloss-src">[Speed of sound and normal shocks](notes/08-normal-shocks.md)</span>
Recovery factor :: $r$, the fraction of the kinetic temperature rise $u_e^2/(2c_p)$ that an insulated wall actually reaches. <span class="gloss-src">[Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md)</span>
Relative wind :: the freestream velocity as seen from the body. It points opposite to the body's flight direction. <span class="gloss-src">[Forces, coefficients and similarity](notes/01-fundamentals.md)</span>
Reservoir :: the large chamber upstream of a nozzle where the gas is essentially at rest, so its conditions are total conditions $p_0$, $T_0$. <span class="gloss-src">[Nozzles, diffusers and wind tunnels](notes/10-nozzles.md)</span>
Reversible :: no dissipation (no friction, conduction or shocks). <span class="gloss-src">[Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md)</span>
Reynolds analogy :: the link between skin friction and heat transfer coefficients. <span class="gloss-src">[Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md)</span>
Shape factor :: $H = \delta^*/\theta$; larger $H$ means a less full profile, closer to separation. <span class="gloss-src">[Boundary layers and skin friction](notes/14-boundary-layers.md)</span>
Shear stress :: $\tau$, tangential force per unit area between layers of fluid moving at different speeds. <span class="gloss-src">[Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md)</span>
Shock layer :: the region between a shock and the body surface. <span class="gloss-src">[Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md)</span>
Shock wave :: a very thin region where supersonic flow abruptly slows, with jumps in pressure, temperature and density. <span class="gloss-src">[Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md)</span>
Similarity parameter :: a dimensionless group (like Mach or Reynolds number) that must match between two flows for their force coefficients to match. <span class="gloss-src">[Forces, coefficients and similarity](notes/01-fundamentals.md)</span>
Similarity solution :: a solution where velocity profiles at all $x$ collapse onto one curve when plotted against a scaled coordinate. <span class="gloss-src">[Boundary layers and skin friction](notes/14-boundary-layers.md)</span>
Skin friction coefficient :: local $c_f = \tau_w/q_e$; total $C_f$ = friction drag over a plate divided by $q_e$ times area. <span class="gloss-src">[Boundary layers and skin friction](notes/14-boundary-layers.md)</span>
Slip line :: a line across which velocity magnitude and temperature differ but pressure and flow direction match. <span class="gloss-src">[Oblique shocks and expansion waves](notes/09-oblique-waves.md)</span>
Sonic :: $M = 1$. Supersonic: $M > 1$. Subsonic: $M < 1$. <span class="gloss-src">[Speed of sound and normal shocks](notes/08-normal-shocks.md)</span>
Source / sink :: an elementary flow where fluid moves radially out of (source) or into (sink) a point. <span class="gloss-src">[Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md)</span>
Span :: the tip-to-tip length of a wing, $b$. <span class="gloss-src">[Forces, coefficients and similarity](notes/01-fundamentals.md), [Finite wings: lifting-line theory](notes/06-finite-wings.md)</span>
Specific heat :: energy needed to raise the temperature of 1 kg of gas by 1 K, at constant pressure ($c_p$) or constant volume ($c_v$). <span class="gloss-src">[Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md)</span>
Speed of sound :: $a$, the speed at which a small pressure disturbance travels through a gas. <span class="gloss-src">[Speed of sound and normal shocks](notes/08-normal-shocks.md)</span>
Stagnation point :: a point on a body where the local velocity is zero, such as the nose of a pitot probe. <span class="gloss-src">[Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md)</span>
Stagnation-point heating :: heat transfer rate to the surface at the nose, where the flow comes to rest. <span class="gloss-src">[Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md)</span>
Stall :: the loss of lift at high angle of attack when the flow separates from the upper surface. <span class="gloss-src">[Airfoils: thin airfoil theory](notes/05-thin-airfoil.md)</span>
Starting (a tunnel) :: getting the start-up normal shock to pass through the test section so the test section runs supersonic. <span class="gloss-src">[Nozzles, diffusers and wind tunnels](notes/10-nozzles.md)</span>
Static port :: a flush hole in a surface parallel to the flow that reads static pressure. <span class="gloss-src">[Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md)</span>
Static pressure :: the pressure $p$ felt by something moving along with the flow; the "ordinary" pressure of the air. <span class="gloss-src">[Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md)</span>
Steady flow :: flow properties at any fixed point do not change with time ($\partial/\partial t = 0$). <span class="gloss-src">[Governing equations of fluid motion](notes/02-governing-equations.md)</span>
Stream function :: $\psi$, a scalar function that is constant along each streamline in 2D flow. <span class="gloss-src">[Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md)</span>
Streamline :: a line that is everywhere tangent to the local flow velocity. In steady flow, fluid particles travel along streamlines. <span class="gloss-src">[Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md)</span>
Supercritical airfoil :: an airfoil with a flat upper surface and aft camber designed to keep that shock weak. <span class="gloss-src">[Subsonic compressible flow and transonic drag](notes/11-subsonic-compressible.md)</span>
Superposition :: adding solutions of a linear equation to get a new solution. <span class="gloss-src">[Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md)</span>
Supersonic pocket :: the region of locally supersonic flow over the upper surface of an airfoil above $M_{cr}$, usually ended by a shock. <span class="gloss-src">[Subsonic compressible flow and transonic drag](notes/11-subsonic-compressible.md)</span>
Sweep :: the angle $\Lambda$ by which the wing is angled back (or forward) from perpendicular to the fuselage. <span class="gloss-src">[Finite wings: lifting-line theory](notes/06-finite-wings.md)</span>
Taper ratio :: tip chord divided by root chord, $\lambda = c_t/c_r$. <span class="gloss-src">[Finite wings: lifting-line theory](notes/06-finite-wings.md)</span>
Thermal conductivity :: $k$, the property that sets how fast heat diffuses through the gas. <span class="gloss-src">[Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md)</span>
Thickness :: the distance between upper and lower surfaces, usually quoted as a maximum in % of chord. <span class="gloss-src">[Airfoils: thin airfoil theory](notes/05-thin-airfoil.md)</span>
Throat :: the minimum-area section of a duct. <span class="gloss-src">[Nozzles, diffusers and wind tunnels](notes/10-nozzles.md)</span>
Total (stagnation) pressure :: $p_0$, the pressure the air would reach if brought to rest without losses. In incompressible flow $p_0 = p + q$. <span class="gloss-src">[Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md)</span>
Total-pressure loss :: the drop in $p_0$ across a shock; a measure of the energy made unavailable by the shock. <span class="gloss-src">[Speed of sound and normal shocks](notes/08-normal-shocks.md)</span>
Trailing vortices :: vortices shed downstream from the wing wherever the spanwise lift distribution changes. <span class="gloss-src">[Finite wings: lifting-line theory](notes/06-finite-wings.md)</span>
Transition :: the change from laminar to turbulent flow. <span class="gloss-src">[Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md)</span>
Transition Reynolds number :: $Re_{x,cr}$, the Reynolds number at which the layer turns turbulent. <span class="gloss-src">[Boundary layers and skin friction](notes/14-boundary-layers.md)</span>
Transonic :: the speed range (roughly $0.8 < M_\infty < 1.2$) where subsonic and supersonic regions exist together around the body. <span class="gloss-src">[Subsonic compressible flow and transonic drag](notes/11-subsonic-compressible.md)</span>
Twist :: variation of the airfoil angle along the span. Washout means the tips are at lower angle than the root. <span class="gloss-src">[Finite wings: lifting-line theory](notes/06-finite-wings.md)</span>
Unstart :: the shock moves back upstream into the test section (or inlet) and the supersonic flow is lost. <span class="gloss-src">[Nozzles, diffusers and wind tunnels](notes/10-nozzles.md)</span>
Upstream / downstream :: before / after the shock in the flow direction; marked with subscripts 1 and 2. <span class="gloss-src">[Speed of sound and normal shocks](notes/08-normal-shocks.md)</span>
Velocity potential :: $\phi$, a scalar function whose derivatives give the velocity components ($u = \partial\phi/\partial x$, $v = \partial\phi/\partial y$). <span class="gloss-src">[Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md)</span>
Venturi :: a duct that narrows to a throat and widens again; the pressure drop at the throat measures the flow speed. <span class="gloss-src">[Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md)</span>
Viscosity :: a fluid's resistance to shearing; it produces shear stress where the velocity changes across the flow. Symbol $\mu$. <span class="gloss-src">[Forces, coefficients and similarity](notes/01-fundamentals.md), [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md)</span>
Viscous dissipation :: conversion of kinetic energy into heat by friction inside the fluid. <span class="gloss-src">[Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md)</span>
Vortex sheet :: a continuous row of infinitely many small vortices, with strength $\gamma$ per unit length; used to model a lifting surface. <span class="gloss-src">[Airfoils: thin airfoil theory](notes/05-thin-airfoil.md)</span>
Wave angle :: $\beta$, the angle between the oncoming flow direction and the shock. <span class="gloss-src">[Oblique shocks and expansion waves](notes/09-oblique-waves.md)</span>
Wave drag :: drag caused by the pressure distribution of shocks and expansions on a body in supersonic flow. <span class="gloss-src">[Oblique shocks and expansion waves](notes/09-oblique-waves.md), [Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md)</span>
Wave equation :: a hyperbolic PDE whose solutions are disturbances travelling along fixed directions; in supersonic flow those directions are the Mach lines. <span class="gloss-src">[Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md)</span>
Waverider :: a hypersonic shape whose leading edge rides on its own attached shock, trapping high pressure underneath. <span class="gloss-src">[Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md)</span>
Weak / strong shock :: the two possible shock angles for a given $M_1$ and $\theta$; the weak one is smaller and leaves the flow usually supersonic. <span class="gloss-src">[Oblique shocks and expansion waves](notes/09-oblique-waves.md)</span>
Wingtip vortices :: the swirling flow that rolls up behind each wingtip as air leaks from the high-pressure lower surface to the low-pressure upper surface. <span class="gloss-src">[Finite wings: lifting-line theory](notes/06-finite-wings.md)</span>
Zero-lift angle :: $\alpha_{L=0}$, the angle of attack at which the airfoil makes no lift. Negative for positively cambered airfoils. <span class="gloss-src">[Airfoils: thin airfoil theory](notes/05-thin-airfoil.md)</span>

## Symbols

Some symbols mean different things in different topics; each meaning is listed with the page that uses it.

| Symbol | Meaning | Defined on |
|---|---|---|
| $A$ | axial force, parallel to the chord line (N) | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $A$ | cross-sectional area (m²) | [Nozzles, diffusers and wind tunnels](notes/10-nozzles.md) |
| $A$ | local area (m²) | [Nozzles, diffusers and wind tunnels](notes/10-nozzles.md) |
| $A^*$ | sonic throat area (m²) | [Nozzles, diffusers and wind tunnels](notes/10-nozzles.md) |
| $a$ | lift slope of the finite wing, $dC_L/d\alpha$ (per rad) | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $a$ | speed of sound (m/s) | [Speed of sound and normal shocks](notes/08-normal-shocks.md) |
| $a$ | local speed of sound (m/s) | [Subsonic compressible flow and transonic drag](notes/11-subsonic-compressible.md) |
| $a^*$ | speed of sound at sonic conditions (m/s) | [Speed of sound and normal shocks](notes/08-normal-shocks.md) |
| $a_0$ | lift slope of the 2D airfoil section, $dc_l/d\alpha$ (per rad) | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $a_0$ | speed of sound at total (stagnation) conditions (m/s) | [Speed of sound and normal shocks](notes/08-normal-shocks.md) |
| $A_1$, $A_2$ | duct cross-sectional area at stations 1 and 2 (m²) | [Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md) |
| $A_2/A_1$ | area ratio, throat over inlet | [Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md) |
| $A_0$, $A_n$ | Fourier coefficients of the vortex sheet strength (dimensionless) | [Airfoils: thin airfoil theory](notes/05-thin-airfoil.md) |
| $a$, $b$ | lower and upper limits of the survey across the wake (m) | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $a_\infty$ | freestream speed of sound (m/s) | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $AR$ | aspect ratio, $b^2/S$ | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $A_{t,1}$ | first (nozzle) throat area (m²) | [Nozzles, diffusers and wind tunnels](notes/10-nozzles.md) |
| $A_{t,2}$ | second (diffuser) throat area (m²) | [Nozzles, diffusers and wind tunnels](notes/10-nozzles.md) |
| $b$ | wingspan (m) | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $C$ | a closed curve in the flow; $\oint_C$ integrates once around it | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $c$ | chord length (m) | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $c$ | reference length; chord for an airfoil (m) | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $c$ | chord (m) | [Airfoils: thin airfoil theory](notes/05-thin-airfoil.md) |
| $c_a$ | axial force coefficient, $A'/(q_\infty c)$ | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $C_D$ | total drag coefficient at the same $C_L$ | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $C_D$ | total airplane drag coefficient | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $C_{D,0}$ | parasite (zero-lift) drag coefficient | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $C_{D,i}$ | induced drag coefficient | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $C_f$ | total skin friction coefficient, one side of a plate of length $c$ | [Boundary layers and skin friction](notes/14-boundary-layers.md) |
| $c_f$ | skin friction coefficient (dimensionless) | [Forces, coefficients and similarity](notes/01-fundamentals.md), [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $C_{f,turb}(Re)$, $C_{f,lam}(Re)$ | turbulent and laminar total skin friction formulas evaluated at that Reynolds number | [Boundary layers and skin friction](notes/14-boundary-layers.md) |
| $c_{f,u}$, $c_{f,l}$ | skin friction coefficient on the upper and lower surface | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $C_H$ | Stanton number (heat transfer coefficient) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $C_H^*$ | Stanton number (heat transfer coefficient) based on reference properties | [Boundary layers and skin friction](notes/14-boundary-layers.md) |
| $C_L$ | wing lift coefficient | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $c_l$ | section lift coefficient | [Airfoils: thin airfoil theory](notes/05-thin-airfoil.md) |
| $c_l$, $c_d$ | section (2D) lift and drag coefficients | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $c_l$, $c_d$ | lift and wave-drag coefficients of the flat plate | [Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md) |
| $C_L$, $C_D$, $C_M$ | lift, drag and moment coefficients (dimensionless) | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $c_{m,ac}$ | moment coefficient about the aerodynamic center | [Airfoils: thin airfoil theory](notes/05-thin-airfoil.md) |
| $c_{m,c/4}$ | section moment coefficient about the quarter chord | [Airfoils: thin airfoil theory](notes/05-thin-airfoil.md) |
| $c_n$ | normal force coefficient, $N'/(q_\infty c)$ (dimensionless) | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $c_n$ | normal force coefficient | [Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md) |
| $C_p$ | pressure coefficient (dimensionless) | [Forces, coefficients and similarity](notes/01-fundamentals.md), [Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md), [Subsonic compressible flow and transonic drag](notes/11-subsonic-compressible.md) |
| $C_p$ | surface pressure coefficient | [Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md), [Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md) |
| $C_{p,0}$ | incompressible pressure coefficient at the same point | [Subsonic compressible flow and transonic drag](notes/11-subsonic-compressible.md) |
| $c_p$ | specific heat at constant pressure (J/(kg·K)) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $C_p$, $c_l$, $c_m$ | compressible pressure, lift and moment coefficients at $M_\infty$ | [Subsonic compressible flow and transonic drag](notes/11-subsonic-compressible.md) |
| $C_{p,0}$, $c_{l,0}$, $c_{m,0}$ | incompressible values for the same airfoil and $\alpha$ | [Subsonic compressible flow and transonic drag](notes/11-subsonic-compressible.md) |
| $C_{p,cr}$ | critical pressure coefficient, the $C_p$ at a point where local $M = 1$ | [Subsonic compressible flow and transonic drag](notes/11-subsonic-compressible.md) |
| $c_p$, $c_v$ | specific heats at constant pressure and constant volume (J/(kg·K)) | [Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md) |
| $C_{p,max}$ | pressure coefficient at the stagnation point behind a normal shock | [Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md) |
| $C_{p,u}$, $C_{p,l}$ | pressure coefficient on the upper and lower surface | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $c(y_0)$ | local chord (m) | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $D$ | drag, force component parallel to $V_\infty$ (N) | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $D$ | gap between plates (m) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $D'$ | drag per unit span (N/m) | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $dA/A$ | fractional change in area | [Nozzles, diffusers and wind tunnels](notes/10-nozzles.md) |
| $dc_l/d\alpha$ | lift slope (per rad) | [Airfoils: thin airfoil theory](notes/05-thin-airfoil.md) |
| $D/Dt$ | substantial (material) derivative, rate of change following a fluid element | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $d\Gamma/dy$ | rate of change of circulation along the span; sets the trailing vortex strength | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $d\mathbf l$ | vector length of the filament segment, pointing along the filament (m) | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $dp$ | change in pressure over a height change $dy$ (Pa) | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $d\mathbf S$ | surface element vector, magnitude = area, direction = outward normal (m²) | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $d\mathbf s$ | element of length along $C$ (m) | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $Du/Dt$ | acceleration of a fluid element in $x$, following the element (m/s²) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $du/u$ | fractional change in speed | [Nozzles, diffusers and wind tunnels](notes/10-nozzles.md) |
| $d\mathbf V$ | velocity induced at point P by the filament segment (m/s) | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $e$ | internal energy per unit mass (J/kg) | [Governing equations of fluid motion](notes/02-governing-equations.md), [Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md) |
| $e$ | span efficiency factor, $\le 1$ | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $e$ | Oswald efficiency factor, less than the span efficiency factor because it also includes lift-dependent parasite drag | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $\mathbf f$ | body force per unit mass, e.g. gravity (N/kg) | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $f'$ | velocity profile $u/u_e$ | [Boundary layers and skin friction](notes/14-boundary-layers.md) |
| $f(\eta)$ | nondimensional stream function; primes are derivatives with respect to $\eta$ | [Boundary layers and skin friction](notes/14-boundary-layers.md) |
| $\mathbf F_{viscous}$ | total viscous (shear) force on the control surface (N) | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $f_x$ | $x$-component of body force per unit mass | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $(\mathcal F_x)_{viscous}$ | $x$-component of viscous force per unit volume (N/m³) | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $g$ | gravitational acceleration, 9.81 m/s² | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $g_c$, $g_t$ | camber and thickness drag factors (rad), defined below | [Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md) |
| $h$ | depth below a reference level (m) | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $h$ | enthalpy per unit mass (J/kg) | [Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md), [Nozzles, diffusers and wind tunnels](notes/10-nozzles.md) |
| $h_0$ | total enthalpy (J/kg) | [Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md) |
| $h_{aw}$, $h_w$ | enthalpy at the adiabatic wall temperature and at the actual wall temperature (J/kg) | [Boundary layers and skin friction](notes/14-boundary-layers.md) |
| $h_{aw}$, $T_{aw}$ | enthalpy (J/kg) and temperature (K) of an adiabatic wall | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $h_e$ | enthalpy at the outer edge (J/kg) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $h_w$ | enthalpy at the wall temperature (J/kg) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $k$ | thermal conductivity (W/(m·K)) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $L$ | lift, force component perpendicular to $V_\infty$ (N) | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $l$ | reference length, usually mean aerodynamic chord (m) | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $L'$, $D'$ | lift and drag per unit span (N/m) | [Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md) |
| $L/D$ | lift-to-drag ratio | [Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md) |
| $M$ | pitching moment (N·m) | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $M$ | local Mach number | [Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md), [Oblique shocks and expansion waves](notes/09-oblique-waves.md), [Nozzles, diffusers and wind tunnels](notes/10-nozzles.md) |
| $M_1$ | freestream Mach number | [Speed of sound and normal shocks](notes/08-normal-shocks.md) |
| $M_1$ | upstream Mach number | [Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md) |
| $\dot m$ | mass flow rate (kg/s) | [Nozzles, diffusers and wind tunnels](notes/10-nozzles.md) |
| $M'_{c/4}$ | pitching moment per unit span about the quarter-chord point (N·m/m) | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $M_e$ | Mach number at the edge | [Boundary layers and skin friction](notes/14-boundary-layers.md) |
| $M_\infty$ | freestream Mach number, flow speed divided by the speed of sound | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $M_\infty$ | freestream Mach number | [Subsonic compressible flow and transonic drag](notes/11-subsonic-compressible.md), [Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md), [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $M'_{LE}$ | pitching moment per unit span about the leading edge, nose-up positive (N·m/m) | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $M_1$, $M_2$ | Mach number upstream and downstream of the shock | [Speed of sound and normal shocks](notes/08-normal-shocks.md) |
| $M_1$, $M_2$ | Mach numbers ahead of and behind the shock | [Oblique shocks and expansion waves](notes/09-oblique-waves.md) |
| $M_1$, $M_2$ | Mach numbers before and after the fan | [Oblique shocks and expansion waves](notes/09-oblique-waves.md) |
| $M_{n,1}$, $M_{n,2}$ | components of $M_1$, $M_2$ normal to the shock | [Oblique shocks and expansion waves](notes/09-oblique-waves.md) |
| $N$ | normal force, perpendicular to the chord line (N) | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $n$ | coefficient index, 1, 2, 3, … | [Airfoils: thin airfoil theory](notes/05-thin-airfoil.md) |
| $\nabla$ | gradient operator $(\partial/\partial x, \partial/\partial y, \partial/\partial z)$ | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $\nabla^2$ | Laplacian, $\partial^2/\partial x^2 + \partial^2/\partial y^2\ (+\ \partial^2/\partial z^2)$ | [Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md) |
| $\nabla\cdot(p\mathbf V)$ | net rate of work done by pressure, per unit volume | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $\nabla\cdot(\rho\mathbf V)$ | divergence, net outflow of mass per unit volume | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $\nabla\cdot\mathbf V$ | divergence of velocity (rate of volume change per unit volume, 1/s) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $\nabla\times\mathbf V$ | curl of the velocity field | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $N'$, $L'$ | normal force and lift per unit span (N/m) | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $\boldsymbol\omega$ | angular velocity of a fluid element (rad/s) | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $p$ | local static pressure on the surface (Pa) | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $p$ | static pressure (Pa); $-p\,d\mathbf S$ is the pressure force on the surface element (acts inward) | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $p$ | static pressure (Pa) | [Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md), [Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md) |
| $p$ | local static pressure at the point of interest (Pa) | [Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md) |
| $p$ | static pressure (Pa); $\int p\,dA$ is the axial pressure force from the duct walls between the stations | [Nozzles, diffusers and wind tunnels](notes/10-nozzles.md) |
| $p_0$ | total pressure read by the pitot tube (Pa) | [Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md) |
| $p_1$ | freestream static pressure read by the static port (Pa) | [Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md) |
| $p_1$ | freestream static pressure (Pa) | [Speed of sound and normal shocks](notes/08-normal-shocks.md) |
| $p_1$ | freestream static pressure ahead of the shock (Pa) | [Speed of sound and normal shocks](notes/08-normal-shocks.md) |
| $p_{0,1}$ | total pressure read by the pitot probe (Pa) | [Speed of sound and normal shocks](notes/08-normal-shocks.md) |
| $p_{0,2}$ | total pressure behind the normal shock, read by the pitot probe (Pa) | [Speed of sound and normal shocks](notes/08-normal-shocks.md) |
| $\partial/\partial t$ | rate of change at a fixed point | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $(\partial p/\partial\rho)_s$ | change of pressure with density at constant entropy | [Speed of sound and normal shocks](notes/08-normal-shocks.md) |
| $\partial T/\partial y$ | temperature gradient (K/m) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $\partial u/\partial y$ | velocity gradient across the flow (1/s) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $p_{0,\text{diffuser exit}}$ | total pressure leaving the diffuser (Pa) | [Nozzles, diffusers and wind tunnels](notes/10-nozzles.md) |
| $p_e(x)$ | pressure at the boundary-layer edge, set by the outer inviscid flow (Pa) | [Boundary layers and skin friction](notes/14-boundary-layers.md) |
| $\hat\phi$ | perturbation velocity potential, with $\hat u = \partial\hat\phi/\partial x$, $\hat v = \partial\hat\phi/\partial y$ | [Subsonic compressible flow and transonic drag](notes/11-subsonic-compressible.md) |
| $p_\infty$ | freestream static pressure (Pa) | [Forces, coefficients and similarity](notes/01-fundamentals.md), [Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md) |
| $(p_{0,2}/p_{0,1})$ | total-pressure ratio across a normal shock at the test-section Mach number $M_{test}$ | [Nozzles, diffusers and wind tunnels](notes/10-nozzles.md) |
| $p_1$, $p_2$ | static pressure at the inlet (settling chamber) and at the throat (Pa) | [Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md) |
| $p_1$, $p_2$ | static pressure ahead of and behind the shock (Pa) | [Oblique shocks and expansion waves](notes/09-oblique-waves.md) |
| $p_{0,1}$, $p_{0,2}$ | total pressure upstream and downstream (Pa) | [Speed of sound and normal shocks](notes/08-normal-shocks.md) |
| $p_{0,1}/p_{0,2}$ | inverse of the normal-shock total-pressure ratio at the test-section Mach number | [Nozzles, diffusers and wind tunnels](notes/10-nozzles.md) |
| $Pr$ | Prandtl number | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $Pr^*$ | Prandtl number at $T^*$ | [Boundary layers and skin friction](notes/14-boundary-layers.md) |
| $p_{0,\text{reservoir}}$ | total pressure in the reservoir (Pa) | [Nozzles, diffusers and wind tunnels](notes/10-nozzles.md) |
| $Pr_\infty$ | Prandtl number; $k_\infty$ = thermal conductivity | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $p_0$, $T_0$ | reservoir (total) pressure (Pa) and temperature (K) | [Nozzles, diffusers and wind tunnels](notes/10-nozzles.md) |
| $\dot q$ | heat added per unit mass per unit time, e.g. radiation or combustion (W/kg) | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $q_\infty$ | freestream dynamic pressure (Pa) | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $q_\infty$ | freestream dynamic pressure, $\frac12\rho_\infty V_\infty^2$ (Pa) | [Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md) |
| $\dot Q'_{viscous}$, $\dot W'_{viscous}$ | heat conduction and viscous work terms (W/m³) | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $\dot q_w$ | heat transfer rate per unit area into the wall at the stagnation point (W/m²) | [Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md) |
| $\dot q_w$ | heat flux into the lower wall (W/m²) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $\dot q_w$ | wall heat flux (W/m²) | [Boundary layers and skin friction](notes/14-boundary-layers.md) |
| $\dot q_y$ | heat flux in the $y$ direction (W/m²) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $R$ | cylinder radius (m) | [Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md) |
| $R$ | specific gas constant (J/(kg·K)) | [Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md) |
| $R$ | gas constant, 287 J/(kg·K) for air | [Speed of sound and normal shocks](notes/08-normal-shocks.md) |
| $R$ | gas constant (J/(kg·K)) | [Nozzles, diffusers and wind tunnels](notes/10-nozzles.md) |
| $R$ | nose radius (m) | [Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md) |
| $\mathbf r$ | vector from the segment to point P (m) | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $r$ | recovery factor | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $Re_\infty$ | freestream Reynolds number, ratio of inertial to viscous forces | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $Re_\infty$ | freestream Reynolds number based on reference length $c$ | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $S$ | reference area, usually wing planform area (m²) | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $S$ | any surface bounded by $C$; $d\mathbf S$ its area element (m²) | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $s$ | entropy per unit mass (J/(kg·K)) | [Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md) |
| $s_2 - s_1$ | entropy rise across the shock (J/(kg·K)) | [Speed of sound and normal shocks](notes/08-normal-shocks.md) |
| $S$ (under $\oiint$) | the closed control surface around it | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $T$ | absolute temperature (K) | [Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md) |
| $T$ | local static temperature (K) | [Speed of sound and normal shocks](notes/08-normal-shocks.md) |
| $T$ | temperature at which $\mu$ is wanted (K) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $T^*$ | reference temperature at which to evaluate properties (K) | [Boundary layers and skin friction](notes/14-boundary-layers.md) |
| $T_0$ | total (stagnation) temperature (K) | [Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md) |
| $T_0$ | total temperature of the outer flow, $T_e + u_e^2/(2c_p)$ (K) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $T_e$ | upper plate temperature (K) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $T_e$ | temperature at the boundary-layer edge (K) | [Boundary layers and skin friction](notes/14-boundary-layers.md) |
| $T$, $p$, $\rho$ | static temperature, pressure and density at the point | [Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md) |
| $T_0$, $p_0$, $\rho_0$ | total temperature, pressure and density at the point | [Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md) |
| $T_1$, $T_2$ | static temperature upstream and downstream (K) | [Speed of sound and normal shocks](notes/08-normal-shocks.md) |
| $T_{0,1}$, $T_{0,2}$ | total temperature upstream and downstream (K) | [Speed of sound and normal shocks](notes/08-normal-shocks.md) |
| $T_w$ | lower wall temperature (K) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $T_w$ | wall temperature (K) | [Boundary layers and skin friction](notes/14-boundary-layers.md) |
| $u$ | $x$-component of velocity (m/s) | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $u$ | flow speed along the streamline (m/s) | [Speed of sound and normal shocks](notes/08-normal-shocks.md), [Nozzles, diffusers and wind tunnels](notes/10-nozzles.md) |
| $u$ | flow speed normal to the shock (m/s) | [Speed of sound and normal shocks](notes/08-normal-shocks.md) |
| $u_1$ | velocity at the inflow plane, upstream of the body (m/s) | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $u_e$ | upper plate speed (m/s) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $\hat u$, $\hat v$ | perturbation velocities in $x$ (freestream direction) and $y$ (m/s) | [Subsonic compressible flow and transonic drag](notes/11-subsonic-compressible.md) |
| $u$, $v$ | velocity components in $x$ and $y$ (m/s) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $u$, $v$ | velocity components along and normal to the surface (m/s) | [Boundary layers and skin friction](notes/14-boundary-layers.md) |
| $u(y)$ | velocity at height $y$ (m/s) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $u_2(y)$ | velocity profile at the outflow plane, through the wake (m/s) | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $V$ | local flow speed (m/s) | [Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md) |
| $V$ | local flow speed at the point (m/s) | [Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md) |
| $V$ | flow speed (m/s) | [Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md) |
| $V^2/2$ | kinetic energy per unit mass (J/kg) | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $V_1$ | freestream speed (m/s) | [Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md) |
| $V_2$ | speed at the throat or test section (m/s) | [Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md) |
| $\mathbf V$ | velocity vector, components $(u, v, w)$ in $(x, y, z)$ (m/s) | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $\mathbf V$ | velocity vector (m/s) | [Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md) |
| $v$ | specific volume, $1/\rho$ (m³/kg) | [Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md) |
| $v$ | specific volume (m³/kg) | [Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md) |
| $V_\infty$ | freestream speed (m/s) | [Forces, coefficients and similarity](notes/01-fundamentals.md), [Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md), [Airfoils: thin airfoil theory](notes/05-thin-airfoil.md), [Subsonic compressible flow and transonic drag](notes/11-subsonic-compressible.md) |
| $V_\theta\vert_{r=R}$ | tangential velocity on the cylinder surface (m/s) | [Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md) |
| $V$ (under $\iiint$) | the control volume; $dV$ a volume element (m³) | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $V_1$, $V_2$ | average flow speed at stations 1 and 2 (m/s) | [Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md) |
| $w$ | downwash velocity, negative = downward (m/s) | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $x$ | distance along the chord from the leading edge (m) | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $x$ | chord position where the flow-tangency condition is applied (m) | [Airfoils: thin airfoil theory](notes/05-thin-airfoil.md) |
| $\bar x_{ac}$ | aerodynamic center location as a fraction of chord, $x_{ac}/c$ | [Airfoils: thin airfoil theory](notes/05-thin-airfoil.md) |
| $x_{cp}$ | center of pressure, distance from the leading edge (m) | [Forces, coefficients and similarity](notes/01-fundamentals.md), [Airfoils: thin airfoil theory](notes/05-thin-airfoil.md) |
| $x_{cr}$ | transition location (m) | [Boundary layers and skin friction](notes/14-boundary-layers.md) |
| $\boldsymbol\xi$ | vorticity vector (1/s) | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $y$ | height, positive up (m) | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $y$ | spanwise coordinate, $-b/2$ to $b/2$ (m); $y_0$ = the station being evaluated | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $y_u(x)$, $y_l(x)$ | upper and lower surface shape (height above the chord line, m); $dy/dx$ is the local surface slope | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $z(x)$ | height of the mean camber line above the chord line (m); $dz/dx$ its slope | [Airfoils: thin airfoil theory](notes/05-thin-airfoil.md) |
| $\alpha$ | angle of attack (rad or deg) | [Forces, coefficients and similarity](notes/01-fundamentals.md), [Airfoils: thin airfoil theory](notes/05-thin-airfoil.md), [Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md) |
| $\alpha$ | geometric angle of attack, chord line to freestream | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $\alpha_1$, $\alpha_2$ | angle of attack needed for that $C_L$ | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $\alpha_{eff}$ | effective angle of attack the airfoil section actually sees | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $\alpha_i$ | induced angle of attack, $\approx w/V_\infty$ for small angles | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $\alpha_{L=0}$ | zero-lift angle of attack (rad) | [Airfoils: thin airfoil theory](notes/05-thin-airfoil.md) |
| $\alpha_{L=0}(y_0)$ | local airfoil zero-lift angle (rad) | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $\beta$ | wave (shock) angle measured from the upstream flow direction | [Oblique shocks and expansion waves](notes/09-oblique-waves.md) |
| $\beta$ | shock wave angle | [Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md) |
| $\beta = \sqrt{1 - M_\infty^2}$ | Prandtl-Glauert factor (not the shock angle) | [Subsonic compressible flow and transonic drag](notes/11-subsonic-compressible.md) |
| $\delta$ | induced drag factor, $\ge 0$; zero for elliptic loading | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $\delta$ | turbulent boundary-layer thickness at $x$ (m) | [Boundary layers and skin friction](notes/14-boundary-layers.md) |
| $\delta q$ | heat added per unit mass in a small step (J/kg) | [Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md) |
| $\delta w$ | work done on the gas per unit mass (J/kg) | [Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md) |
| $\eta_D$ | diffuser efficiency | [Nozzles, diffusers and wind tunnels](notes/10-nozzles.md) |
| $\Gamma$ | circulation (m²/s) | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $\Gamma$ | circulation around the cylinder, clockwise positive (m²/s) | [Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md) |
| $\Gamma$ | strength (circulation) of the vortex filament (m²/s) | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $\Gamma_0$ | circulation at the wing root, $y = 0$ (m²/s) | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $\gamma$ | ratio of specific heats, $c_p/c_v$ | [Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md), [Speed of sound and normal shocks](notes/08-normal-shocks.md), [Oblique shocks and expansion waves](notes/09-oblique-waves.md), [Nozzles, diffusers and wind tunnels](notes/10-nozzles.md), [Subsonic compressible flow and transonic drag](notes/11-subsonic-compressible.md), [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $\gamma(\xi)$ | vortex sheet strength at chord position $\xi$ (m/s) | [Airfoils: thin airfoil theory](notes/05-thin-airfoil.md) |
| $\Gamma(y)$ | circulation at span station $y$ (m²/s) | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $\lambda$ | bulk viscosity coefficient (kg/(m·s)); not the same $\lambda$ used elsewhere | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $\mu$ | Mach angle, between the flow direction and the Mach wave | [Oblique shocks and expansion waves](notes/09-oblique-waves.md) |
| $\mu$ | dynamic viscosity (kg/(m·s)) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $\mu$ | viscosity (kg/(m·s)) | [Boundary layers and skin friction](notes/14-boundary-layers.md) |
| $\mu_0$ | reference viscosity at reference temperature $T_0$ (here $T_0$ is a reference value, not total temperature) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $\mu_\infty$ | freestream dynamic viscosity (kg/(m·s)) | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $\nu$ | Prandtl-Meyer function, the angle needed to expand isentropically from $M = 1$ to $M$ | [Oblique shocks and expansion waves](notes/09-oblique-waves.md) |
| $\nu(M)$ | Prandtl-Meyer function, defined in (9.42) | [Oblique shocks and expansion waves](notes/09-oblique-waves.md) |
| $\phi$ | velocity potential (m²/s) | [Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md) |
| $\phi$ | velocity potential, with $u = \partial\phi/\partial x$, $v = \partial\phi/\partial y$ (m²/s) | [Subsonic compressible flow and transonic drag](notes/11-subsonic-compressible.md) |
| $\psi$ | stream function (m²/s) | [Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md) |
| $\rho$ | air density, constant here (kg/m³) | [Bernoulli, pitot and pressure coefficient](notes/03-bernoulli.md) |
| $\rho$ | density (kg/m³) | [Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md), [Nozzles, diffusers and wind tunnels](notes/10-nozzles.md), [Boundary layers and skin friction](notes/14-boundary-layers.md) |
| $\rho_2$ | density at the outflow plane (kg/m³) | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $\rho_e$ | density at the outer edge (kg/m³) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $\rho_\infty$ | freestream density (kg/m³) | [Forces, coefficients and similarity](notes/01-fundamentals.md), [Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md) |
| $\rho_\infty$, $V_\infty$ | freestream density (kg/m³) and speed (m/s) | [Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md) |
| $\rho^*$, $\mu^*$ | density and viscosity evaluated at $T^*$ | [Boundary layers and skin friction](notes/14-boundary-layers.md) |
| $\rho$, $p$, $h$ | density (kg/m³), static pressure (Pa), enthalpy per unit mass (J/kg) | [Speed of sound and normal shocks](notes/08-normal-shocks.md) |
| $\rho^*$, $u^*$ | density and speed at the sonic throat | [Nozzles, diffusers and wind tunnels](notes/10-nozzles.md) |
| $\rho\mathbf V\cdot d\mathbf S$ | mass flow out through $d\mathbf S$ (kg/s) | [Governing equations of fluid motion](notes/02-governing-equations.md) |
| $\tau$ | local wall shear stress (Pa) | [Forces, coefficients and similarity](notes/01-fundamentals.md) |
| $\tau$ | lift slope correction factor for non-elliptic loading (read from Anderson Fig. 5.20 for the wing's taper ratio and $AR$) | [Finite wings: lifting-line theory](notes/06-finite-wings.md) |
| $\tau$ | compressibility, fractional volume change per unit pressure change (1/Pa) | [Compressible flow: thermodynamics and total conditions](notes/07-compressible-basics.md) |
| $\tau$ | shear stress, same at every $y$ (Pa) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $\tau_w$ | wall shear stress (Pa) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md), [Boundary layers and skin friction](notes/14-boundary-layers.md) |
| $\tau_{xx}$ | normal viscous stress in $x$ (Pa) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $\tau_{yx}$ | shear stress acting in the $x$ direction on a surface normal to $y$ (Pa) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $\tau_{yx}$, $\tau_{zx}$ | shear stresses in the $x$ direction on faces normal to $y$ and $z$ (Pa) | [Viscous flow: Navier-Stokes and Couette flow](notes/13-viscous-basics.md) |
| $\theta$ | angle around the cylinder, measured from the rear (downstream) point | [Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md) |
| $\theta$ | angle on the sphere surface measured from the downstream axis | [Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md) |
| $\theta$ | transformed chord coordinate, $x = \tfrac c2(1 - \cos\theta)$ | [Airfoils: thin airfoil theory](notes/05-thin-airfoil.md) |
| $\theta$ | flow deflection angle (wedge half-angle) | [Oblique shocks and expansion waves](notes/09-oblique-waves.md) |
| $\theta$ | angle the flow turns through the fan (rad or deg) | [Oblique shocks and expansion waves](notes/09-oblique-waves.md) |
| $\theta$ | local surface inclination to the freestream (rad), positive into the flow | [Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md) |
| $\theta$ | angle between the local surface and the freestream direction | [Linearized supersonic, MOC and hypersonic flow](notes/12-supersonic-hypersonic.md) |
| $\theta_0$ | integration variable in the transformed coordinate, $x = \tfrac c2(1 - \cos\theta_0)$ | [Airfoils: thin airfoil theory](notes/05-thin-airfoil.md) |
| $\theta_{max}$ | largest deflection angle that allows an attached straight shock at a given $M_1$ | [Oblique shocks and expansion waves](notes/09-oblique-waves.md) |
| $\theta_{stag}$ | angular location of the stagnation points on the surface | [Potential flow and the Kutta-Joukowski theorem](notes/04-potential-flow.md) |
| $\xi$ | dummy integration variable along the chord (m) | [Airfoils: thin airfoil theory](notes/05-thin-airfoil.md) |
