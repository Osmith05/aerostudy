# Glossary and symbols: Aircraft Flight Dynamics

Built from the **Key terms** and **Where** lists on each topic page (`python3 scripts/build_glossary.py`). Do not edit by hand; edit the topic page and rebuild.

## Terms

3-2-1 sequence :: rotate about axis 3 ($z$) by $\psi$, then the new axis 2 ($y$) by $\theta$, then the new axis 1 ($x$) by $\phi$. <span class="gloss-src">[Reference frames and Euler angles](notes/01-frames-euler-angles.md)</span>
Adverse yaw :: yaw away from the intended turn caused by the extra induced drag of the down-going aileron. <span class="gloss-src">[Stability augmentation](notes/10-stability-augmentation.md)</span>
Aerodynamic center :: the chordwise point about which pitching moment does not change with angle of attack. <span class="gloss-src">[Aerodynamics and performance review](notes/03-aero-performance-review.md)</span>
AFCS :: automatic flight control system (autopilot and related functions). <span class="gloss-src">[Autopilot (AFCS) design](notes/11-afcs-design.md)</span>
Airfoil section :: a 2D slice of a wing; section coefficients use lowercase $c_l$, or $C_l$ in the handout. <span class="gloss-src">[Aerodynamics and performance review](notes/03-aero-performance-review.md)</span>
Angular velocity :: $\vec\omega$, the rate and axis of rotation of one frame relative to another. <span class="gloss-src">[Reference frames and Euler angles](notes/01-frames-euler-angles.md)</span>
Back side of the power curve :: speeds below minimum-drag speed, where flying slower needs more thrust; speed is unstable there. <span class="gloss-src">[Aerodynamics and performance review](notes/03-aero-performance-review.md)</span>
Body frame :: axes fixed to the airplane: $x$ out the nose, $y$ out the right wing, $z$ down through the belly. <span class="gloss-src">[Reference frames and Euler angles](notes/01-frames-euler-angles.md)</span>
Body rates :: $p$, $q$, $r$, the components of the airplane's angular velocity along the body $x$, $y$, $z$ axes (roll, pitch, yaw rate). <span class="gloss-src">[Reference frames and Euler angles](notes/01-frames-euler-angles.md)</span>
Camber :: curvature of the airfoil's mean line; positive camber gives lift at zero angle of attack. <span class="gloss-src">[Aerodynamics and performance review](notes/03-aero-performance-review.md)</span>
Cascaded (inner/outer) loops :: nested feedback loops where the outer loop's output is the inner loop's command. <span class="gloss-src">[Autopilot (AFCS) design](notes/11-afcs-design.md)</span>
Characteristic equation :: $\det(sI - A) = 0$; its roots are the eigenvalues. <span class="gloss-src">[Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md)</span>
Command (reference) :: the desired value $r$ of a controlled variable, e.g. a target altitude. <span class="gloss-src">[Autopilot (AFCS) design](notes/11-afcs-design.md)</span>
Control derivative :: derivative of a force or moment with respect to a control deflection, e.g. $M_{\delta_e}$. <span class="gloss-src">[Linearization and stability derivatives](notes/05-linearization.md)</span>
Control power :: how much moment a control surface produces per unit deflection, e.g. $C_{m_{\delta_e}}$. <span class="gloss-src">[Static stability, trim and control power](notes/04-static-stability-trim.md)</span>
Control surfaces :: aileron (roll), elevator (pitch), rudder (yaw); throttle sets thrust. <span class="gloss-src">[Rigid-body 6-DOF equations of motion](notes/02-six-dof-eom.md)</span>
Convolution :: the time-domain operation that gives the output from the input and the impulse response. <span class="gloss-src">[Transfer functions and time response](notes/09-transfer-functions.md)</span>
Coordinated turn :: a turn with no sideslip. <span class="gloss-src">[Aerodynamics and performance review](notes/03-aero-performance-review.md)</span>
Critical Mach number :: freestream Mach number at which the local flow somewhere on the body first reaches $M = 1$. <span class="gloss-src">[Aerodynamics and performance review](notes/03-aero-performance-review.md)</span>
Damped frequency :: $\omega_d$, the frequency actually seen in the oscillation. <span class="gloss-src">[Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md)</span>
Damping derivative :: a derivative with respect to an angular rate (e.g. $C_{m_q}$) that opposes the motion. <span class="gloss-src">[Static stability, trim and control power](notes/04-static-stability-trim.md)</span>
Damping ratio :: $\zeta$, measure of how fast oscillation dies out; 0 = no damping, 1 = critically damped. <span class="gloss-src">[Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md)</span>
Decoupling :: splitting the model into two independent sets (longitudinal and lateral) because they do not affect each other at small perturbations from wings-level flight. <span class="gloss-src">[Linearization and stability derivatives](notes/05-linearization.md)</span>
Degree of freedom (DOF) :: an independent way the body can move. A rigid airplane has six: three translations and three rotations. <span class="gloss-src">[Rigid-body 6-DOF equations of motion](notes/02-six-dof-eom.md)</span>
Dihedral effect :: tendency to roll away from a sideslip; set by wing dihedral (upward tilt of the wings), sweep and wing position. <span class="gloss-src">[Static stability, trim and control power](notes/04-static-stability-trim.md)</span>
Dimensional derivative :: a derivative of a force or moment itself (e.g. $M_q = \partial M/\partial q$, in N·m/(rad/s)), as opposed to a nondimensional coefficient derivative. <span class="gloss-src">[Linearization and stability derivatives](notes/05-linearization.md)</span>
Divergence :: a motion that grows without oscillating (real positive eigenvalue). <span class="gloss-src">[Lateral-directional modes](notes/08-lateral-modes.md)</span>
Drag polar :: relation between drag and lift coefficients. <span class="gloss-src">[Aerodynamics and performance review](notes/03-aero-performance-review.md)</span>
Dutch roll :: oscillation combining yaw, sideslip and roll, with roll lagging yaw. <span class="gloss-src">[Lateral-directional modes](notes/08-lateral-modes.md)</span>
Dynamics :: relations between forces/moments and accelerations (Newton's and Euler's laws). <span class="gloss-src">[Rigid-body 6-DOF equations of motion](notes/02-six-dof-eom.md)</span>
Eigenvalue :: a number $s$ for which $A\vec X = s\vec X$ has a nonzero solution; each one gives the time behavior of one mode. <span class="gloss-src">[Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md)</span>
Eigenvector :: the vector $\vec X$ belonging to an eigenvalue; gives the relative size and phase of each state in that mode. <span class="gloss-src">[Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md)</span>
Euler angles :: three angles applied as successive rotations that describe the airplane's orientation: heading $\psi$, pitch attitude $\theta$, bank $\phi$. <span class="gloss-src">[Reference frames and Euler angles](notes/01-frames-euler-angles.md)</span>
FADEC :: full authority digital engine control. <span class="gloss-src">[Autopilot (AFCS) design](notes/11-afcs-design.md)</span>
Feedback :: using a measured output to change the input, closing a loop. <span class="gloss-src">[Stability augmentation](notes/10-stability-augmentation.md)</span>
Feedforward (crossfeed) :: sending one input to another control directly, without measuring the response. <span class="gloss-src">[Stability augmentation](notes/10-stability-augmentation.md)</span>
Final value theorem :: the long-term value of a stable response, found from $G(s)$ at $s \to 0$. <span class="gloss-src">[Transfer functions and time response](notes/09-transfer-functions.md)</span>
Flight path angle :: $\gamma$, angle of the velocity vector above the horizon; $\theta \approx \gamma$ when $\alpha$ is small and constant. <span class="gloss-src">[Autopilot (AFCS) design](notes/11-afcs-design.md)</span>
Frequency response :: the steady-state gain and phase of the output for a sine input, plotted against frequency (Bode plot). <span class="gloss-src">[Transfer functions and time response](notes/09-transfer-functions.md)</span>
Gain :: the multiplier $K$ applied to a fed-back signal. <span class="gloss-src">[Stability augmentation](notes/10-stability-augmentation.md)</span>
Gimbal lock :: the singularity of Euler angles at $\theta = \pm90°$, where heading and bank can no longer be told apart. <span class="gloss-src">[Reference frames and Euler angles](notes/01-frames-euler-angles.md)</span>
High-pass filter :: passes frequencies above a cutoff, blocks those below. <span class="gloss-src">[Stability augmentation](notes/10-stability-augmentation.md)</span>
Impulse response :: the output after an instantaneous unit "kick" input. <span class="gloss-src">[Transfer functions and time response](notes/09-transfer-functions.md)</span>
Incidence :: the fixed angle at which a surface (e.g. the horizontal tail) is mounted relative to the fuselage. <span class="gloss-src">[Static stability, trim and control power](notes/04-static-stability-trim.md)</span>
Induced drag :: drag that comes with producing lift on a finite wing. <span class="gloss-src">[Aerodynamics and performance review](notes/03-aero-performance-review.md)</span>
Inertial coupling :: motion about one axis producing acceleration about another because of products of inertia or rotation. <span class="gloss-src">[Rigid-body 6-DOF equations of motion](notes/02-six-dof-eom.md)</span>
Inertial frame :: a frame that does not accelerate or rotate, where Newton's laws hold as written. Here: axes fixed to a flat, non-rotating earth. <span class="gloss-src">[Reference frames and Euler angles](notes/01-frames-euler-angles.md)</span>
Input (control) matrix ($B$) :: matrix that gives how each state's rate depends on the control inputs. <span class="gloss-src">[Linearization and stability derivatives](notes/05-linearization.md)</span>
Kinematics :: relations between positions, angles and their rates, with no forces involved. <span class="gloss-src">[Rigid-body 6-DOF equations of motion](notes/02-six-dof-eom.md)</span>
Laplace transform :: an operation that converts a function of time $f(t)$ into a function of the complex variable $s$, turning differential equations into algebra. <span class="gloss-src">[Transfer functions and time response](notes/09-transfer-functions.md)</span>
Lateral(-directional) :: motion out of the plane of symmetry: sideslip, roll, yaw. <span class="gloss-src">[Linearization and stability derivatives](notes/05-linearization.md)</span>
Lift-curve slope :: rate of change of lift coefficient with angle of attack. <span class="gloss-src">[Aerodynamics and performance review](notes/03-aero-performance-review.md)</span>
Limit load / ultimate load :: the highest load expected in service / the load the structure must carry without failing (1.5 × limit). <span class="gloss-src">[Aerodynamics and performance review](notes/03-aero-performance-review.md)</span>
Linearization :: replacing a nonlinear equation by its straight-line (first-order Taylor) approximation near a reference point. <span class="gloss-src">[Linearization and stability derivatives](notes/05-linearization.md)</span>
Load factor :: $n$, lift divided by weight; the "g" felt by the occupants. <span class="gloss-src">[Aerodynamics and performance review](notes/03-aero-performance-review.md)</span>
Longitudinal :: motion in the airplane's plane of symmetry: forward speed, angle of attack, pitch. <span class="gloss-src">[Linearization and stability derivatives](notes/05-linearization.md)</span>
Mass center :: the point where the airplane's mass can be treated as concentrated (center of gravity in uniform gravity). <span class="gloss-src">[Reference frames and Euler angles](notes/01-frames-euler-angles.md)</span>
Mean aerodynamic chord (MAC) :: $\bar c$, an average chord used as the reference length for pitching moments and c.g. locations. <span class="gloss-src">[Static stability, trim and control power](notes/04-static-stability-trim.md)</span>
Mode :: one of the independent patterns of free motion of a linear system. <span class="gloss-src">[Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md)</span>
Mode approximation :: a reduced model (2 states instead of 4) that keeps only the states that matter for one mode, to get simple formulas. <span class="gloss-src">[Longitudinal modes](notes/07-longitudinal-modes.md)</span>
Mode shape :: the eigenvector, read as phasors: which states move, how much and with what phase. <span class="gloss-src">[Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md)</span>
Moment of inertia :: resistance to angular acceleration about an axis; $I_{xx}$, $I_{yy}$, $I_{zz}$. <span class="gloss-src">[Rigid-body 6-DOF equations of motion](notes/02-six-dof-eom.md)</span>
Natural frequency :: $\omega_n$, the distance of a complex pole from the origin; the oscillation frequency with no damping. <span class="gloss-src">[Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md)</span>
NED :: north-east-down, the usual orientation of the inertial axes. <span class="gloss-src">[Reference frames and Euler angles](notes/01-frames-euler-angles.md)</span>
Neutral point :: the c.g. location at which $C_{m_\alpha} = 0$ (neutral static stability). <span class="gloss-src">[Static stability, trim and control power](notes/04-static-stability-trim.md)</span>
Open loop / closed loop :: the airplane alone / the airplane with the feedback loop connected. <span class="gloss-src">[Stability augmentation](notes/10-stability-augmentation.md)</span>
Orthonormal matrix :: a matrix whose columns are perpendicular unit vectors; its inverse equals its transpose. <span class="gloss-src">[Reference frames and Euler angles](notes/01-frames-euler-angles.md)</span>
Output matrix ($C$) :: the matrix that picks which combination of states is the output, $y = Cx$. <span class="gloss-src">[Transfer functions and time response](notes/09-transfer-functions.md)</span>
Overshoot :: how far the step response passes its final value, as a fraction of that value. <span class="gloss-src">[Transfer functions and time response](notes/09-transfer-functions.md)</span>
Parasite drag :: drag not caused by lift (skin friction and form drag). <span class="gloss-src">[Aerodynamics and performance review](notes/03-aero-performance-review.md)</span>
Period :: $T$, time for one full cycle. <span class="gloss-src">[Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md)</span>
Perturbation :: a small change of a variable from its trim value, written with $\delta$ (e.g. $\delta u = u - u_0$). <span class="gloss-src">[Linearization and stability derivatives](notes/05-linearization.md)</span>
Phasor :: a complex number whose magnitude is an amplitude and whose angle is a phase. <span class="gloss-src">[Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md)</span>
Phugoid :: a slow, lightly damped oscillation in airspeed and altitude at nearly constant angle of attack; the airplane trades speed for height and back. <span class="gloss-src">[Longitudinal modes](notes/07-longitudinal-modes.md)</span>
PID controller :: a controller whose output is a weighted sum of the error (P, proportional), its integral (I) and its derivative (D). <span class="gloss-src">[Autopilot (AFCS) design](notes/11-afcs-design.md)</span>
Pitch damping :: $M_q$ (and $M_{\dot\alpha}$); the moment opposing pitch rate. <span class="gloss-src">[Longitudinal modes](notes/07-longitudinal-modes.md)</span>
Pitch stiffness :: $C_{m_\alpha}$; how strongly the airplane resists a change in angle of attack. <span class="gloss-src">[Static stability, trim and control power](notes/04-static-stability-trim.md), [Longitudinal modes](notes/07-longitudinal-modes.md)</span>
Plant :: the system being controlled (here, the airplane dynamics). <span class="gloss-src">[Autopilot (AFCS) design](notes/11-afcs-design.md)</span>
Pole :: another name for an eigenvalue of $A$ (a root of the transfer-function denominator). <span class="gloss-src">[Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md), [Transfer functions and time response](notes/09-transfer-functions.md)</span>
Product of inertia :: $I_{xz}$ etc.; nonzero when mass is distributed unevenly with respect to two axes, which couples rotations. <span class="gloss-src">[Rigid-body 6-DOF equations of motion](notes/02-six-dof-eom.md)</span>
Quaternion :: a four-parameter description of orientation with no singularity. <span class="gloss-src">[Reference frames and Euler angles](notes/01-frames-euler-angles.md)</span>
Reference frame :: a set of three perpendicular axes (unit vectors) attached to something, used to describe positions and directions. <span class="gloss-src">[Reference frames and Euler angles](notes/01-frames-euler-angles.md)</span>
Rigid body :: a body that does not bend or flex; distances between its points never change. <span class="gloss-src">[Rigid-body 6-DOF equations of motion](notes/02-six-dof-eom.md)</span>
Roll damping :: $L_p$ (or $C_{l_p}$), the rolling moment opposing roll rate. <span class="gloss-src">[Lateral-directional modes](notes/08-lateral-modes.md)</span>
Roll mode (roll subsidence) :: fast, non-oscillating decay of roll rate after a disturbance. <span class="gloss-src">[Lateral-directional modes](notes/08-lateral-modes.md)</span>
Root locus :: plot of how the closed-loop poles move as a gain is varied. <span class="gloss-src">[Stability augmentation](notes/10-stability-augmentation.md)</span>
Servo (actuator) :: the device that physically moves a control surface on command. <span class="gloss-src">[Stability augmentation](notes/10-stability-augmentation.md)</span>
Settling time :: time for the response to stay within a band (here 2%) of its final value. <span class="gloss-src">[Transfer functions and time response](notes/09-transfer-functions.md)</span>
Short period :: a fast, usually well-damped oscillation in angle of attack and pitch rate at nearly constant speed. <span class="gloss-src">[Longitudinal modes](notes/07-longitudinal-modes.md)</span>
Sideslip :: $\beta$, angle between the airplane's nose and the relative wind in the horizontal plane; positive with wind from the right. <span class="gloss-src">[Static stability, trim and control power](notes/04-static-stability-trim.md)</span>
SISO / MIMO :: single-input single-output / multiple-input multiple-output. <span class="gloss-src">[Transfer functions and time response](notes/09-transfer-functions.md)</span>
Spiral mode :: very slow, non-oscillating change in bank and heading; may be slightly unstable. <span class="gloss-src">[Lateral-directional modes](notes/08-lateral-modes.md)</span>
Stability augmentation system (SAS) :: a feedback system that moves control surfaces automatically to improve damping or stability. <span class="gloss-src">[Stability augmentation](notes/10-stability-augmentation.md)</span>
Stability derivative :: the rate of change of a force or moment coefficient with a motion variable, e.g. $C_{m_\alpha} = \partial C_m/\partial\alpha$. <span class="gloss-src">[Static stability, trim and control power](notes/04-static-stability-trim.md)</span>
State matrix ($A$) :: matrix that gives how each state's rate depends on all the states. <span class="gloss-src">[Linearization and stability derivatives](notes/05-linearization.md)</span>
State vector :: the list of variables that, with the inputs, fully determines the future motion. <span class="gloss-src">[Rigid-body 6-DOF equations of motion](notes/02-six-dof-eom.md)</span>
State-space model :: $\dot{\vec x} = A\vec x + B\vec u$: a set of first-order linear ODEs in matrix form. <span class="gloss-src">[Linearization and stability derivatives](notes/05-linearization.md)</span>
Static margin :: distance from the c.g. forward to the neutral point, as a fraction of the mean aerodynamic chord. <span class="gloss-src">[Static stability, trim and control power](notes/04-static-stability-trim.md)</span>
Static stability :: the initial tendency of the airplane to return toward its trim condition after a disturbance. <span class="gloss-src">[Static stability, trim and control power](notes/04-static-stability-trim.md)</span>
Step response :: the output after the input jumps from 0 to 1 and stays there. <span class="gloss-src">[Transfer functions and time response](notes/09-transfer-functions.md)</span>
Subsidence :: a motion that dies out without oscillating (real negative eigenvalue). <span class="gloss-src">[Lateral-directional modes](notes/08-lateral-modes.md)</span>
Time constant :: $\tau$, for a real pole $s = -1/\tau$, the time to decay to 37% ($e^{-1}$) of the initial value. <span class="gloss-src">[Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md)</span>
Time to half (double) :: time for the amplitude of a stable (unstable) mode to fall to half (grow to double). <span class="gloss-src">[Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md)</span>
Tracking error :: command minus measured value. <span class="gloss-src">[Autopilot (AFCS) design](notes/11-afcs-design.md)</span>
Transfer function :: $G(s) = Y(s)/U(s)$, output over input in the Laplace domain with zero initial conditions. <span class="gloss-src">[Transfer functions and time response](notes/09-transfer-functions.md)</span>
Transformation matrix :: a 3×3 matrix that converts a vector's components from one frame to another. <span class="gloss-src">[Reference frames and Euler angles](notes/01-frames-euler-angles.md)</span>
Trim :: a steady flight condition with zero net force and moment; the controls are set so no pilot force is needed. <span class="gloss-src">[Static stability, trim and control power](notes/04-static-stability-trim.md)</span>
Trim (reference) point :: the steady flight condition about which the equations are linearized; marked with subscript 0 or an overbar. <span class="gloss-src">[Linearization and stability derivatives](notes/05-linearization.md)</span>
Washout filter :: a high-pass filter that passes changing signals and blocks steady ones. <span class="gloss-src">[Stability augmentation](notes/10-stability-augmentation.md)</span>
Weathercock (directional) stability :: tendency of the nose to yaw into the relative wind. <span class="gloss-src">[Static stability, trim and control power](notes/04-static-stability-trim.md)</span>
Wing leveler :: the simplest autopilot; holds the wings level using a roll gyro and aileron servo. <span class="gloss-src">[Autopilot (AFCS) design](notes/11-afcs-design.md)</span>
Yaw damper :: a stability augmentation system that moves the rudder to damp the Dutch roll. <span class="gloss-src">[Lateral-directional modes](notes/08-lateral-modes.md)</span>
Yaw damping :: $N_r$ (or $C_{n_r}$), the yawing moment opposing yaw rate. <span class="gloss-src">[Lateral-directional modes](notes/08-lateral-modes.md)</span>
Zero :: a root of the numerator; shapes how strongly each mode appears in a given output. <span class="gloss-src">[Transfer functions and time response](notes/09-transfer-functions.md)</span>
Zero-lift angle :: the angle of attack at which the section makes no lift. <span class="gloss-src">[Aerodynamics and performance review](notes/03-aero-performance-review.md)</span>

## Symbols

Some symbols mean different things in different topics; each meaning is listed with the page that uses it.

| Symbol | Meaning | Defined on |
|---|---|---|
| $*$ | convolution | [Transfer functions and time response](notes/09-transfer-functions.md) |
| $A$, $B$ | state and input matrices | [Transfer functions and time response](notes/09-transfer-functions.md) |
| $a_i$ | scalar weights set by the initial condition | [Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md) |
| $A_{lat}$ | lateral state matrix | [Linearization and stability derivatives](notes/05-linearization.md) |
| $A_{long}$ | longitudinal state matrix | [Linearization and stability derivatives](notes/05-linearization.md) |
| $AR$ | aspect ratio, span²/wing area | [Aerodynamics and performance review](notes/03-aero-performance-review.md) |
| $C$ | output matrix, $y = Cx$ | [Transfer functions and time response](notes/09-transfer-functions.md) |
| $C_{D_0}$ | parasite (zero-lift) drag coefficient | [Aerodynamics and performance review](notes/03-aero-performance-review.md) |
| $C_D$, $C_L$ | airplane drag and lift coefficients | [Aerodynamics and performance review](notes/03-aero-performance-review.md) |
| $C_D$, $C_L$ | trim drag and lift coefficients (so $C_D/C_L$ = 1/(L/D)) | [Longitudinal modes](notes/07-longitudinal-modes.md) |
| $C$, $D$, $E$ | coefficients defined below (not the drag coefficient) | [Lateral-directional modes](notes/08-lateral-modes.md) |
| $C_{L_\alpha}$ | airplane lift-curve slope (per rad) | [Static stability, trim and control power](notes/04-static-stability-trim.md) |
| $C_{L,trim}$ | lift coefficient needed, $W/(\bar qS)$ | [Static stability, trim and control power](notes/04-static-stability-trim.md) |
| $C_m$ | pitching moment coefficient about the c.g., $M/(\bar qS\bar c)$ | [Static stability, trim and control power](notes/04-static-stability-trim.md) |
| $C_{m_0}$, $C_{L_0}$ | moment and lift coefficient at $\alpha = 0$, $\delta_e = 0$ | [Static stability, trim and control power](notes/04-static-stability-trim.md) |
| $C_{m_{\delta_e}}$, $C_{L_{\delta_e}}$ | change of $C_m$ and $C_L$ per unit elevator deflection | [Static stability, trim and control power](notes/04-static-stability-trim.md) |
| $c_{\theta_0}$, $s_{\theta_0}$ | $\cos\theta_0$, $\sin\theta_0$ | [Linearization and stability derivatives](notes/05-linearization.md) |
| $D$ | drag (N or lb) | [Aerodynamics and performance review](notes/03-aero-performance-review.md) |
| $D_{par}$, $D_{ind}$ | parasite and induced drag | [Aerodynamics and performance review](notes/03-aero-performance-review.md) |
| $e$ | Oswald efficiency factor ($\le 1$) | [Aerodynamics and performance review](notes/03-aero-performance-review.md) |
| $g$ | gravitational acceleration | [Rigid-body 6-DOF equations of motion](notes/02-six-dof-eom.md), [Aerodynamics and performance review](notes/03-aero-performance-review.md), [Linearization and stability derivatives](notes/05-linearization.md) |
| $G(s)$ | transfer function | [Transfer functions and time response](notes/09-transfer-functions.md) |
| $g(t)$ | impulse response, inverse Laplace transform of $G(s)$ | [Transfer functions and time response](notes/09-transfer-functions.md) |
| $h$ | c.g. location, fraction of $\bar c$ aft of the MAC leading edge | [Static stability, trim and control power](notes/04-static-stability-trim.md) |
| $h_n$ | neutral-point location, same measure | [Static stability, trim and control power](notes/04-static-stability-trim.md) |
| $I$ | identity matrix | [Transfer functions and time response](notes/09-transfer-functions.md) |
| $[I_B]$ | inertia matrix about the mass center in body axes (kg·m² or slug·ft²) | [Rigid-body 6-DOF equations of motion](notes/02-six-dof-eom.md) |
| $I_c$ | shorthand determinant term | [Rigid-body 6-DOF equations of motion](notes/02-six-dof-eom.md) |
| $I_N$, $J_A$, $K_I$ | the axes each rotation is about | [Reference frames and Euler angles](notes/01-frames-euler-angles.md) |
| $I_{xx}$, $I_{yy}$, $I_{zz}$ | moments of inertia about body $x$, $y$, $z$ | [Rigid-body 6-DOF equations of motion](notes/02-six-dof-eom.md) |
| $I_{xx}$, $I_{zz}$, $I_{xz}$ | roll and yaw moments of inertia and product of inertia; $I_c = I_{xx}I_{zz} - I_{xz}^2$ | [Linearization and stability derivatives](notes/05-linearization.md) |
| $I_{xx}$, $I_{zz}$, $I_{xz}$ | roll and yaw inertias and product of inertia | [Lateral-directional modes](notes/08-lateral-modes.md) |
| $I_{xz}$ | product of inertia, $\int xz\,dm$ | [Rigid-body 6-DOF equations of motion](notes/02-six-dof-eom.md) |
| $I_{yy}$ | pitch moment of inertia | [Linearization and stability derivatives](notes/05-linearization.md), [Longitudinal modes](notes/07-longitudinal-modes.md) |
| $K$ | steady-state (DC) gain | [Transfer functions and time response](notes/09-transfer-functions.md) |
| $k$ | induced drag factor | [Aerodynamics and performance review](notes/03-aero-performance-review.md) |
| $K_{ARI}$ | interconnect gain (rad rudder per rad aileron) | [Stability augmentation](notes/10-stability-augmentation.md) |
| $K_r$ | yaw damper gain (rad of rudder per rad/s of yaw rate) | [Stability augmentation](notes/10-stability-augmentation.md) |
| $L$ | lift | [Aerodynamics and performance review](notes/03-aero-performance-review.md) |
| $\mathcal L_{\delta_r}$, $\mathcal N_{\delta_r}$ | rolling and yawing moment per unit rudder (inertia-weighted) | [Stability augmentation](notes/10-stability-augmentation.md) |
| $L$, $M$, $N$ | rolling, pitching and yawing moments about the mass center (N·m or ft·lb) | [Rigid-body 6-DOF equations of motion](notes/02-six-dof-eom.md) |
| $\mathcal L_p$ | roll damping divided by inertia, defined just below (1/s) | [Lateral-directional modes](notes/08-lateral-modes.md) |
| $\mathcal L_\square$, $\mathcal N_\square$ | inertia-weighted rolling and yawing moment derivatives; $\square$ is $\beta$, $p$ or $r$ | [Lateral-directional modes](notes/08-lateral-modes.md) |
| $m$ | airplane mass (kg or slug) | [Rigid-body 6-DOF equations of motion](notes/02-six-dof-eom.md) |
| $m$ | mass | [Linearization and stability derivatives](notes/05-linearization.md) |
| $m$ | mass; $g$: gravity; $u_0$: trim speed | [Longitudinal modes](notes/07-longitudinal-modes.md) |
| $M_\alpha$, $M_q$, $M_{\dot\alpha}$ | pitching-moment derivatives with $\alpha$, $q$ and $\dot\alpha$ | [Longitudinal modes](notes/07-longitudinal-modes.md) |
| $m$, $g$, $u_0$ | mass, gravity, trim speed | [Transfer functions and time response](notes/09-transfer-functions.md) |
| $M_u$, $M_\alpha$, $M_q$, $M_{\dot\alpha}$, $M_{\delta_e}$ | pitching-moment derivatives with respect to $u$, $\alpha$, $q$, $\dot\alpha$ and elevator | [Linearization and stability derivatives](notes/05-linearization.md) |
| $N$ | number of states (and modes) | [Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md) |
| $N_{1/2}$ | number of cycles to half amplitude | [Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md) |
| $\mathcal N_r$ | inertia-weighted yaw damping derivative | [Stability augmentation](notes/10-stability-augmentation.md) |
| $n_z$ | normal load factor | [Aerodynamics and performance review](notes/03-aero-performance-review.md) |
| $\vec\omega_{B/I}$ | angular velocity of the body frame relative to the inertial frame (rad/s) | [Reference frames and Euler angles](notes/01-frames-euler-angles.md) |
| $\vec\omega_{C/A}$ | angular velocity of frame C relative to frame A | [Reference frames and Euler angles](notes/01-frames-euler-angles.md) |
| $\partial X/\partial\vec x\vert_0$ | row of partial derivatives of $X$ with respect to each state, at trim | [Linearization and stability derivatives](notes/05-linearization.md) |
| $\dot\phi$, $\dot\theta$, $\dot\psi$ | Euler angle rates (rad/s) | [Reference frames and Euler angles](notes/01-frames-euler-angles.md) |
| $p$, $q$, $r$ | roll, pitch and yaw rates (components along body $x$, $y$, $z$) | [Reference frames and Euler angles](notes/01-frames-euler-angles.md) |
| $p$, $q$, $r$ | body-axis angular rates | [Rigid-body 6-DOF equations of motion](notes/02-six-dof-eom.md) |
| $\bar q$ | dynamic pressure, $\frac12\rho V^2$ | [Aerodynamics and performance review](notes/03-aero-performance-review.md) |
| $R$ | turn radius | [Aerodynamics and performance review](notes/03-aero-performance-review.md) |
| $r$ | yaw rate | [Stability augmentation](notes/10-stability-augmentation.md) |
| $rv - qw$, etc. | terms from writing Newton's law in a rotating frame | [Rigid-body 6-DOF equations of motion](notes/02-six-dof-eom.md) |
| $S$ | wing area | [Aerodynamics and performance review](notes/03-aero-performance-review.md) |
| $s$ | Laplace variable (complex frequency, 1/s) | [Transfer functions and time response](notes/09-transfer-functions.md) |
| $s_i$ | $i$-th eigenvalue of $A$ (1/s) | [Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md) |
| $(sI - A)^{-1}$ | matrix inverse; its common denominator is $\det(sI - A)$ | [Transfer functions and time response](notes/09-transfer-functions.md) |
| $SM$ | static margin | [Static stability, trim and control power](notes/04-static-stability-trim.md) |
| $T$ | period of the oscillation (s) | [Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md) |
| $t_{1/2}$ | time to half amplitude (s) | [Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md) |
| $T_{I\to B}$ | matrix that converts inertial components of a vector into body components | [Reference frames and Euler angles](notes/01-frames-euler-angles.md) |
| $T_3$, $T_2$, $T_1$ | transformation matrices for a rotation about axis 3 ($z$), 2 ($y$) and 1 ($x$) | [Reference frames and Euler angles](notes/01-frames-euler-angles.md) |
| $\bar u$ | trim controls | [Linearization and stability derivatives](notes/05-linearization.md) |
| $u_0$ | trim forward speed | [Linearization and stability derivatives](notes/05-linearization.md) |
| $U(s)$ | Laplace transform of the input $u(t)$ | [Transfer functions and time response](notes/09-transfer-functions.md) |
| $u$, $v$, $w$ | its components along body $x$ (forward), $y$ (right), $z$ (down) | [Reference frames and Euler angles](notes/01-frames-euler-angles.md) |
| $u$, $v$, $w$ | body-axis velocity components | [Rigid-body 6-DOF equations of motion](notes/02-six-dof-eom.md) |
| $V$ | true airspeed | [Aerodynamics and performance review](notes/03-aero-performance-review.md) |
| $\vec v_{B/I}$ | velocity of the airplane's mass center relative to the inertial frame (m/s or ft/s) | [Reference frames and Euler angles](notes/01-frames-euler-angles.md) |
| $W$ | weight | [Aerodynamics and performance review](notes/03-aero-performance-review.md) |
| $W$ | weight; $\bar q$: dynamic pressure; $S$: wing area | [Static stability, trim and control power](notes/04-static-stability-trim.md) |
| $w_0$ | trim vertical body velocity (zero in stability axes) | [Linearization and stability derivatives](notes/05-linearization.md) |
| $w_o(s)$ | washout filter transfer function | [Stability augmentation](notes/10-stability-augmentation.md) |
| $X$ | total aero + propulsive force along body $x$ | [Linearization and stability derivatives](notes/05-linearization.md) |
| $\bar x$ | trim state; subscript 0 = trim value | [Linearization and stability derivatives](notes/05-linearization.md) |
| $X_{\delta_e}$, $Z_{\delta_e}$ | change of $X$ and $Z$ force with elevator deflection | [Longitudinal modes](notes/07-longitudinal-modes.md) |
| $\vec X_i$ | $i$-th eigenvector | [Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md) |
| $X(s)$ | Laplace transform of the state vector | [Transfer functions and time response](notes/09-transfer-functions.md) |
| $\vec x(t)$ | state vector at time $t$ | [Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md) |
| $X_u$, $X_v$, … | dimensional stability derivatives, e.g. $X_u$ = change in $X$ force per unit change in $u$ (N/(m/s) or lb/(ft/s)) | [Linearization and stability derivatives](notes/05-linearization.md) |
| $X_u$, $Z_u$ | change of $X$ (forward) and $Z$ (downward) force with forward speed | [Longitudinal modes](notes/07-longitudinal-modes.md) |
| $X_u$, $Z_u$, $X_{\delta_e}$, $Z_{\delta_e}$ | force derivatives (see [linearization](05-linearization.md)) | [Transfer functions and time response](notes/09-transfer-functions.md) |
| $X$, $Y$, $Z$ | aerodynamic plus propulsive force components in body axes (N or lb) | [Rigid-body 6-DOF equations of motion](notes/02-six-dof-eom.md) |
| $x$, $y$, $z$ | position of the mass center in the inertial (north, east, down) frame | [Rigid-body 6-DOF equations of motion](notes/02-six-dof-eom.md) |
| $Y_\beta$ | side force per radian of sideslip | [Lateral-directional modes](notes/08-lateral-modes.md) |
| $\mathcal Y_\beta$ | side-force derivative divided by $m u_0$ (1/s) | [Lateral-directional modes](notes/08-lateral-modes.md) |
| $\mathcal Y_\beta$ | side-force derivative over $m u_0$ | [Stability augmentation](notes/10-stability-augmentation.md) |
| $\mathcal Y_{\delta}$, $\mathcal L_{\delta}$, $\mathcal N_{\delta}$ | control derivatives of side force, roll and yaw moment for aileron ($\delta_a$) and rudder ($\delta_r$) | [Stability augmentation](notes/10-stability-augmentation.md) |
| $Y(s)$ | Laplace transform of the output $y(t)$ | [Transfer functions and time response](notes/09-transfer-functions.md) |
| $Y_\square$, $L_\square$, $N_\square$ | side-force, rolling-moment and yawing-moment derivatives | [Linearization and stability derivatives](notes/05-linearization.md) |
| $Z_{aero+prop}$ | aerodynamic plus propulsive force along body $z$ (down positive), so lift is negative $Z$ | [Aerodynamics and performance review](notes/03-aero-performance-review.md) |
| $Z_\alpha$, $Z_q$ | $Z$-force derivatives with angle of attack and pitch rate | [Longitudinal modes](notes/07-longitudinal-modes.md) |
| $Z_u$, $Z_\alpha$, $Z_q$, $Z_{\delta_e}$ | $Z$-force derivatives | [Linearization and stability derivatives](notes/05-linearization.md) |
| $\alpha$ | angle of attack (rad) | [Static stability, trim and control power](notes/04-static-stability-trim.md) |
| $\alpha_{trim}$, $\delta_{e,trim}$ | angle of attack and elevator deflection at trim | [Static stability, trim and control power](notes/04-static-stability-trim.md) |
| $\delta_a$ | aileron deflection | [Stability augmentation](notes/10-stability-augmentation.md) |
| $\delta\alpha$ | angle-of-attack perturbation, $\approx \delta w/u_0$ (rad) | [Linearization and stability derivatives](notes/05-linearization.md) |
| $\Delta\delta_e(s)$ | elevator deflection input (Laplace) | [Transfer functions and time response](notes/09-transfer-functions.md) |
| $\delta_e$ | elevator deflection (rad) | [Static stability, trim and control power](notes/04-static-stability-trim.md) |
| $\delta_e$ | elevator deflection perturbation | [Longitudinal modes](notes/07-longitudinal-modes.md) |
| $\delta_e$, $\delta_a$, $\delta_r$, $\delta_T$ | elevator, aileron, rudder and throttle settings | [Linearization and stability derivatives](notes/05-linearization.md) |
| $\delta_r$ | total rudder deflection | [Stability augmentation](notes/10-stability-augmentation.md) |
| $\delta_r^{pilot}$ | rudder commanded by the pilot | [Stability augmentation](notes/10-stability-augmentation.md) |
| $\delta\theta(s)$ | pitch-attitude perturbation (Laplace) | [Transfer functions and time response](notes/09-transfer-functions.md) |
| $\delta u(s)$ | forward-speed perturbation (Laplace) | [Transfer functions and time response](notes/09-transfer-functions.md) |
| $\lambda$ | eigenvalue (roll or spiral) | [Lateral-directional modes](notes/08-lateral-modes.md) |
| $\lambda_R$, $\lambda_S$, $\lambda_{DR}$ | roll, spiral and Dutch roll eigenvalues (1/s) | [Lateral-directional modes](notes/08-lateral-modes.md) |
| $\omega$ | turn rate (rad/s) | [Aerodynamics and performance review](notes/03-aero-performance-review.md) |
| $\omega_d$ | damped natural frequency (rad/s) | [Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md) |
| $\omega_d = \omega_n\sqrt{1-\zeta^2}$ | damped frequency (rad/s) | [Transfer functions and time response](notes/09-transfer-functions.md) |
| $\omega_{DR}$ | Dutch roll damped frequency (rad/s) | [Lateral-directional modes](notes/08-lateral-modes.md) |
| $\omega_n$ | undamped natural frequency (rad/s) | [Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md) |
| $\omega_n$ | natural frequency (rad/s) | [Transfer functions and time response](notes/09-transfer-functions.md) |
| $\omega_{n,ph}$ | phugoid natural frequency (rad/s) | [Longitudinal modes](notes/07-longitudinal-modes.md) |
| $\omega_{n,sp}$, $\zeta_{sp}$ | short-period natural frequency and damping ratio | [Longitudinal modes](notes/07-longitudinal-modes.md) |
| $\phi$ | bank angle | [Aerodynamics and performance review](notes/03-aero-performance-review.md) |
| $\phi$, $\theta$ | bank and pitch attitude; $u$, $v$, $w$: body velocities; $p$, $q$, $r$: body rates | [Linearization and stability derivatives](notes/05-linearization.md) |
| $\phi$, $\theta$, $\psi$ | Euler angles (bank, pitch attitude, heading) | [Rigid-body 6-DOF equations of motion](notes/02-six-dof-eom.md) |
| $\psi$, $\theta$, $\phi$ | the rotation angles | [Reference frames and Euler angles](notes/01-frames-euler-angles.md) |
| $\sigma$ | decay rate of each mode (positive = stable) (1/s) | [Lateral-directional modes](notes/08-lateral-modes.md) |
| $\tau$ | dummy integration variable (time) | [Transfer functions and time response](notes/09-transfer-functions.md) |
| $\tau_R$ | roll-mode time constant (s) | [Lateral-directional modes](notes/08-lateral-modes.md) |
| $\tau_w$ | washout time constant (s); the filter blocks frequencies below about $1/\tau_w$ rad/s | [Stability augmentation](notes/10-stability-augmentation.md) |
| $\zeta$ | damping ratio | [Linear systems: eigenvalues and eigenvectors](notes/06-linear-systems-eigen.md), [Transfer functions and time response](notes/09-transfer-functions.md) |
| $\zeta_{DR}$, $\omega_{n,DR}$ | Dutch roll damping ratio and natural frequency | [Lateral-directional modes](notes/08-lateral-modes.md), [Stability augmentation](notes/10-stability-augmentation.md) |
| $\zeta_{ph}$ | phugoid damping ratio | [Longitudinal modes](notes/07-longitudinal-modes.md) |
