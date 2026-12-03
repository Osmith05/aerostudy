# Key concepts: Aerodynamics

## Basics

Center of pressure :: Point where the resultant aerodynamic force acts with zero moment; moves with angle of attack.
Aerodynamic center :: Point about which the pitching moment does not change with angle of attack; quarter chord for thin airfoils.
Dynamic similarity :: Geometrically similar bodies with equal similarity parameters ($M$, $Re$, ...) have equal force coefficients.
Continuum flow :: Mean free path much smaller than body size, so the fluid can be treated as continuous.
Inviscid flow :: Flow treated as having no friction, conduction or diffusion; a good model outside boundary layers at high $Re$.
Incompressible flow :: Density treated as constant; acceptable below about $M = 0.3$.
Profile drag :: Skin friction drag plus pressure drag due to separation for a 2D section.
Skin friction drag :: Integrated wall shear stress.
Form drag :: Pressure drag caused by flow separation.

## Kinematics and potential flow

Substantial derivative :: Rate of change following a fluid element: local plus convective change.
Streamline :: Curve everywhere tangent to the velocity; identical to pathlines and streaklines in steady flow.
Vorticity :: Curl of velocity; twice the local angular velocity of a fluid element.
Circulation :: Negative line integral of velocity around a closed curve (Anderson's sign convention: clockwise positive); equals the vorticity flux through the enclosed surface.
Irrotational flow :: Zero vorticity everywhere; velocity can be written as the gradient of a potential.
Stream function :: 2D function constant along streamlines; its difference between two streamlines is the volume flow between them.
Velocity potential :: Scalar $\phi$ with $\mathbf V = \nabla\phi$; exists only for irrotational flow.
Superposition :: Adding solutions of Laplace's equation to build new flows; possible because the equation is linear.
d'Alembert's paradox :: Inviscid steady subsonic flow predicts zero drag on any closed body.
Kutta condition :: The flow leaves a sharp trailing edge smoothly; fixes the circulation of a lifting airfoil.
Kelvin's circulation theorem :: In inviscid flow the circulation around a closed curve moving with the fluid is constant; explains the starting vortex.
Starting vortex :: Vortex shed at the trailing edge when lift builds up, equal and opposite to the bound circulation.
Panel method :: Numerical potential-flow method that covers the body with source or vortex panels and enforces flow tangency at control points.

## Wings

Downwash :: Downward velocity induced at the wing by the trailing vortex system.
Induced angle of attack :: Angle by which downwash tilts the local relative wind; $\alpha_i = C_L/(\pi AR)$ for elliptic loading.
Induced drag :: Drag due to the backward tilt of the local lift vector caused by downwash; present even in inviscid flow.
Bound vortex :: Vortex fixed to the wing representing its lift (lifting line).
Helmholtz vortex theorems :: A vortex filament has constant strength and cannot end in the fluid.
Span efficiency factor :: $e = 1/(1 + \delta)$; equals 1 for elliptic loading, which minimizes induced drag.
Vortex lattice method :: Lifting-surface method using a grid of horseshoe vortices over the planform.
Vortex lift :: Extra lift from leading-edge vortices on a highly swept delta wing at high angle of attack.

## Compressible flow

Calorically perfect gas :: Perfect gas with constant specific heats.
Total temperature :: Temperature reached by bringing the flow to rest adiabatically.
Total pressure :: Pressure reached by bringing the flow to rest isentropically; lost across shocks.
Critical (sonic) conditions :: Properties where $M = 1$, marked with an asterisk.
Mach wave :: Infinitesimal disturbance line in supersonic flow at angle $\mu = \sin^{-1}(1/M)$.
Normal shock :: Shock perpendicular to the flow; always turns supersonic flow subsonic.
Oblique shock :: Shock inclined to the flow; only the normal velocity component changes.
Weak and strong shock solutions :: The two wave angles satisfying the $\theta$-$\beta$-$M$ relation; the weak one usually occurs.
Detached shock :: Curved bow shock standing off a body when the turning angle exceeds $\theta_{max}$ or the body is blunt.
Prandtl-Meyer expansion :: Isentropic fan of Mach waves turning supersonic flow away from itself.
Shock-expansion theory :: Exact supersonic surface pressures from oblique shocks and expansion fans at each corner.
Wave drag :: Pressure drag caused by shock and expansion waves in supersonic flow.
Choked flow :: Nozzle condition with sonic throat; mass flow fixed by reservoir conditions and throat area.
Overexpanded / underexpanded :: Nozzle exit pressure below / above ambient back pressure.
Unstart :: Supersonic tunnel or inlet condition when the diffuser chokes and the shock moves upstream.
Critical Mach number :: Freestream Mach number at which local sonic flow first appears on the body.
Drag-divergence Mach number :: Freestream Mach number where drag begins to rise sharply.
Area rule :: Transonic wave drag is reduced by a smooth axial distribution of total cross-sectional area.
Supercritical airfoil :: Flat-topped airfoil that keeps the shock weak above $M_{cr}$, raising $M_{dd}$.
Method of characteristics :: Exact numerical method for supersonic flow using Mach lines along which the equations become ODEs.
Newtonian theory :: Hypersonic model where flow loses its normal momentum on impact: $C_p = 2\sin^2\theta$.
Mach number independence :: At high hypersonic Mach number, force coefficients stop changing with Mach number.

## Viscous flow

No-slip condition :: Fluid velocity at a wall equals the wall velocity.
Prandtl number :: Ratio of momentum diffusivity to thermal diffusivity, $\mu c_p/k$; 0.71 for air.
Adiabatic wall temperature :: Temperature an insulated wall reaches in a flow; below total temperature by the recovery factor.
Recovery factor :: Fraction of the kinetic temperature rise recovered at an adiabatic wall.
Reynolds analogy :: Proportionality between heat transfer (Stanton number) and skin friction coefficient.
Boundary layer :: Thin viscous layer next to a surface at high Reynolds number.
Displacement thickness :: Distance the outer flow is displaced by the boundary layer's mass-flow deficit.
Momentum thickness :: Measure of the boundary layer's momentum-flow deficit; related to friction drag.
Separation :: Reversal of near-wall flow under an adverse pressure gradient.
Transition :: Change from laminar to turbulent boundary layer; depends on Reynolds number, roughness, freestream turbulence and pressure gradient.
Reference temperature method :: Compressible skin friction and heat transfer from incompressible formulas with properties at $T^*$.
Eddy viscosity :: Turbulence model concept that adds a turbulent viscosity to the molecular one.
