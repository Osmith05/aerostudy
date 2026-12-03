Cards are grouped into decks by the `#` headings. Each `##` line is the front of a card; the text below it is the back. Most cards ask for an assumption or a meaning, not just a formula.

# Fundamentals

## What two surface quantities produce every aerodynamic force?

Pressure (normal to the surface) and shear stress (tangent to it).

## Which similarity parameters must match for equal force coefficients in a compressible viscous flow?

Mach number and Reynolds number (plus $\gamma$ and $Pr$ for heat transfer), on geometrically similar bodies.

## Center of pressure vs aerodynamic center?

Center of pressure: zero moment, moves with $\alpha$. Aerodynamic center: moment independent of $\alpha$, fixed (quarter chord for thin airfoils).

## Rule-of-thumb Mach boundaries for the flow regimes?

Incompressible < 0.3; subsonic < 0.8; transonic 0.8–1.2; supersonic 1.2–5; hypersonic > 5.

# Incompressible flow

## Assumptions of Bernoulli's equation?

Inviscid, incompressible, steady, no body forces. Along a streamline (rotational flow) or anywhere (irrotational flow).

## Why does a pitot tube read total pressure?

The flow stagnates at its opening, converting dynamic pressure to pressure.

## Maximum possible $C_p$ in incompressible flow, and where?

1, at a stagnation point.

## What equation does incompressible irrotational flow satisfy, and why does that matter?

Laplace's equation $\nabla^2\phi = 0$. It is linear, so elementary flows can be superposed.

## Surface $C_p$ on a nonlifting cylinder? Lift and drag?

$C_p = 1 - 4\sin^2\theta$, minimum −3 at the top. $L = D = 0$ (d'Alembert).

## Kutta-Joukowski theorem and its assumptions?

$L' = \rho_\infty V_\infty\Gamma$. Steady, inviscid, incompressible, 2D closed body.

## What fixes the circulation around an airfoil in potential theory?

The Kutta condition: smooth flow off the trailing edge, $\gamma(\text{TE}) = 0$.

## Why is surface speed lower on a sphere than on a cylinder?

3D relieving effect: flow can pass around the sides. Max $1.5V_\infty$ vs $2V_\infty$.

# Airfoils and wings

## Thin airfoil theory lift slope? Where is the aerodynamic center?

$2\pi$ per radian (0.11 per degree), at the quarter chord, for any thin airfoil.

## What does camber change in thin airfoil theory?

Makes $\alpha_{L=0}$ negative and adds a constant nose-down $c_{m,c/4}$. Lift slope unchanged.

## Assumptions of thin airfoil theory?

Inviscid, incompressible, thin (thickness ignored), small $\alpha$ and camber slope, attached flow.

## Why does a finite wing make less lift than its airfoil at the same $\alpha$?

Tip vortices induce downwash, reducing the effective angle: $\alpha_{eff} = \alpha - \alpha_i$.

## Induced drag coefficient and which planform minimizes it?

$C_{D,i} = C_L^2/(\pi eAR)$. Elliptic loading ($e = 1$), uniform downwash.

## Finite-wing lift slope (lifting line)?

$a = a_0/(1 + a_0/\pi AR)$, valid for $AR \gtrsim 4$, unswept.

## When is lifting-line theory not appropriate?

Low aspect ratio, swept or delta wings: use lifting-surface (vortex lattice) or Helmbold for low AR.

## Laminar vs turbulent flat-plate $C_f$?

$1.328/\sqrt{Re}$ vs $0.074/Re^{1/5}$. Turbulent is several times larger at the same $Re$.

# Compressible flow

## Which total property survives a shock, and which does not?

Total temperature (and $h_0$) is unchanged; total pressure drops.

## $T_0/T$ needs which assumption? $p_0/p$?

$T_0/T$: adiabatic only. $p_0/p$: isentropic.

## Speed of sound in a perfect gas depends on what?

Temperature only: $a = \sqrt{\gamma RT}$.

## $T_0/T$, $p_0/p$ at $M = 2$?

1.8 and 7.82.

## Across a normal shock at $M_1 = 2$: $M_2$, $p_2/p_1$, $p_{0,2}/p_{0,1}$?

0.577, 4.5, 0.721.

## Upper limit of density ratio across a normal shock ($\gamma = 1.4$)?

6.

## How do you get properties across an oblique shock?

Find $\beta$ from $\theta$-$\beta$-$M$, use normal-shock relations with $M_{n,1} = M_1\sin\beta$, then $M_2 = M_{n,2}/\sin(\beta - \theta)$.

## What happens if the wedge angle exceeds $\theta_{max}$?

The shock detaches and becomes a curved bow shock.

## Is a Prandtl-Meyer expansion isentropic?

Yes. $p_0$ and $T_0$ are constant through the fan.

## Area-velocity relation and its consequence?

$dA/A = (M^2 - 1)du/u$. Sonic flow only at a throat; supersonic flow accelerates in a diverging duct.

## Why two Mach numbers for one $A/A^*$?

The area-Mach relation has a subsonic and a supersonic branch; back pressure decides which occurs.

## Choked nozzle: what sets mass flow?

$p_0$, $T_0$ and throat area only.

## Why must a supersonic tunnel's second throat be larger than the first?

At start-up a normal shock sits in the test section; the diffuser must pass the same mass flow at lower total pressure: $A_{t,2}/A_{t,1} \approx p_{0,1}/p_{0,2}$.

## Why can't you use $p_0/p$ isentropic with a pitot reading at $M = 2$?

The probe sits behind a normal shock; use the Rayleigh pitot formula.

# High-speed airfoils

## Prandtl-Glauert rule and its range?

$C_p = C_{p,0}/\sqrt{1 - M_\infty^2}$; thin bodies, small $\alpha$, roughly $M_\infty < 0.7$.

## Critical Mach number?

Freestream Mach at which local flow first reaches $M = 1$ on the body; where the corrected $C_{p,min}$ meets $C_{p,cr}(M_\infty)$.

## What does a supercritical airfoil actually improve?

It raises drag-divergence Mach number by keeping the upper-surface shock weak; it does not raise $M_{cr}$ much.

## Linearized supersonic $C_p$ on a surface at angle $\theta$?

$2\theta/\sqrt{M_\infty^2 - 1}$; positive if inclined into the flow.

## Supersonic flat-plate $c_l$ and $c_d$?

$4\alpha/\sqrt{M^2 - 1}$ and $4\alpha^2/\sqrt{M^2 - 1}$. Inviscid drag exists (wave drag).

## Does supersonic lift slope rise or fall with Mach?

Falls, as $1/\sqrt{M^2 - 1}$ (opposite to subsonic).

## Newtonian $C_p$ and modified Newtonian?

$2\sin^2\theta$; modified uses $C_{p,max}$ (stagnation behind a normal shock) in place of 2.

## Why are entry vehicles blunt?

Stagnation heating scales as $1/\sqrt{R}$: larger nose radius, less heating.

# Viscous flow

## Two main drag effects of viscosity?

Skin friction (shear) and pressure drag from separation.

## Shear stress in Couette flow?

Constant across the gap: $\tau = \mu u_e/D$.

## Recovery factor for Couette flow vs laminar flat plate?

$r = Pr$ vs $r = \sqrt{Pr} \approx 0.84$.

## Which temperature difference drives heat transfer in high-speed flow?

$T_{aw} - T_w$, not $T_e - T_w$.

## Key simplification of the boundary-layer equations?

$\partial p/\partial y = 0$: pressure is impressed by the outer inviscid flow.

## Order of $\delta$, $\delta^*$, $\theta$?

$\theta < \delta^* < \delta$; for Blasius $5.0 : 1.72 : 0.664$ times $x/\sqrt{Re_x}$.

## How do laminar and turbulent boundary-layer thicknesses grow with $x$?

Laminar $\propto x^{1/2}$, turbulent $\propto x^{4/5}$.

## Why do turbulent boundary layers resist separation?

Mixing brings high-momentum fluid near the wall, so the layer can climb a stronger adverse pressure gradient.

## What does the reference temperature method do?

Uses incompressible skin-friction and heat-transfer formulas with properties at $T^*$ to account for compressibility and wall temperature.
