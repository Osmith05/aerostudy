# Key concepts: Aircraft Flight Dynamics

## Frames and models

Euler angles :: Three successive rotations $(\psi, \theta, \phi)$ about $z$, then new $y$, then new $x$ (3-2-1) that take the inertial frame to the body frame.
Gimbal lock :: Singularity of the Euler-rate equations at $\theta = \pm90^\circ$ where $\tan\theta$ and $1/\cos\theta$ blow up.
Body axes :: Frame fixed to the airframe at the mass center: $x$ out the nose, $y$ out the right wing, $z$ down.
Stability axes :: Body-fixed frame with $x$ aligned with the trim velocity, so $\alpha_0 = 0$ and $w_0 = 0$.
Trim :: Equilibrium flight condition where all state derivatives (other than position and heading) are zero.
Linearization :: First-order Taylor expansion of the nonlinear EOM about trim, giving $\delta\dot x = A\,\delta x + B\,\delta u$.
Stability derivative :: Partial derivative of a force or moment with respect to a state at trim, e.g. $M_\alpha$, $N_r$; valid only near that trim point.
Control derivative :: Partial derivative of a force or moment with respect to a control, e.g. $L_{\delta_a}$, $M_{\delta_e}$.
Decoupling :: With $\phi_0 = \beta_0 = 0$, the longitudinal and lateral linear models are independent.

## Static stability

Static stability :: Initial tendency to return toward equilibrium after a disturbance; set by derivative signs.
Dynamic stability :: Whether the motion actually converges back to equilibrium; set by eigenvalue real parts.
Neutral point :: Mass-center location where $C_{m_\alpha} = 0$; the airplane's stick-fixed aerodynamic center.
Static margin :: Distance from mass center to neutral point in fractions of MAC, positive when the mass center is ahead.
Speed stability :: Drag rises with speed so speed returns to trim ($C_{X_u} < 0$); lost on the back side of the power curve.
Weathercock stability :: Positive sideslip produces a nose-right (into the wind) yaw moment: $C_{n_\beta} > 0$.
Dihedral effect :: Positive sideslip produces a left (away from the wind) rolling moment: $C_{l_\beta} < 0$.
Elevator control power :: Ability of the elevator to trim; runs out at forward c.g. and low speed, setting the forward c.g. limit.

## Modes

Phugoid :: Long-period, lightly damped exchange of airspeed and altitude at nearly constant $\alpha$.
Short period :: Fast, well-damped pitch oscillation in $\alpha$ and $\theta$ at nearly constant speed.
Roll mode :: Fast first-order subsidence of roll rate, governed by roll damping $C_{l_p}$.
Spiral mode :: Very slow first-order mode of heading and bank at near-zero sideslip; can be unstable.
Dutch roll :: Lightly damped oscillation of coupled yaw, sideslip and roll about the flight path.
Eigenvalue :: Root of $\det(sI - A) = 0$; gives a mode's decay rate and frequency.
Eigenvector :: Relative amplitude and phase of each state in a mode; only relative values are defined.
Time to half amplitude :: $t_{1/2} = 0.693/|n|$ for an eigenvalue with real part $n < 0$.

## Control

Transfer function :: Laplace-domain ratio of output to input with zero initial conditions, $G(s) = C(sI-A)^{-1}B$.
Pole :: Root of the TF denominator; equal to an eigenvalue of $A$.
Zero :: Root of the TF numerator; depends on the chosen input and output.
Convolution :: Time-domain response $y = u * g$; becomes multiplication $Y = GU$ in the Laplace domain.
Stability augmentation :: Feedback that moves open-loop poles (usually adds damping) while the pilot still flies the airplane.
Yaw damper :: Yaw-rate-to-rudder feedback that raises Dutch roll damping by increasing effective $\mathcal N_r$.
Washout filter :: High-pass filter on a feedback signal so steady values (e.g. turn yaw rate) are not opposed.
Aileron-rudder interconnect :: Feedforward crossfeed from aileron to rudder that cancels adverse yaw without moving the poles.
Cascaded control :: Outer loop commands an inner-loop variable that the actuator can drive directly; inner loop must be faster.
AFCS :: Automatic flight control system: wing leveler, altitude hold, autopilot, auto-land.
