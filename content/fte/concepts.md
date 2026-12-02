# Key concepts: Flight Test Engineering

## Program and planning

Developmental test (DT) :: Testing to show the system works and meets specification; performance, FQ, envelope expansion, systems.
Operational test (OT) :: Testing to show the system is effective and suitable for its users in operational conditions.
Verification :: Checking the system against its specifications ("does it work?").
Validation :: Checking the system against user needs and concept of employment ("does it do what we need?").
Build-up approach :: Progressing from low-risk to high-risk test points in small steps so each step informs the next.
GTO / STO / MOP :: General test objective, specific test objective, measure of performance; the chain from requirement to test point.
Request for test :: Low-burden document that starts cross-functional test preparation.
Test plan :: Defines objectives, procedures, configuration, parameters, pass/fail criteria and risk; records concurrence.
TRB :: Technical/test review board; judges engineering and logistical readiness.
SRB :: Safety review board; reviews hazards, mitigations and risk level before approval.

## Safety

Hazard :: Real or potential condition that can cause a mishap.
Test-unique hazard :: Hazard created or made more likely or severe by the test itself.
THA :: Test hazard analysis: cause, effect, minimizing procedures, corrective actions, severity, probability, risk.
Minimizing procedure :: Action that breaks the link between a cause and the hazard ("will/shall").
Corrective action :: Action that breaks the link between a hazard and the mishap once the hazard occurs.
Knock it off :: Call by anyone to stop all test activity for a safety reason.
Terminate :: Call to stop the current maneuver, typically when approaching a limit.

## Instrumentation

Resolution :: Smallest change a channel can detect.
Accuracy vs precision :: Closeness to truth vs repeatability; calibration fixes bias, a better transducer fixes scatter.
Hysteresis :: Output depends on input direction.
Deadband :: Input range with no output change.
Nyquist frequency :: Half the sample rate; highest frequency a sampled signal can represent.
Aliasing :: High-frequency content folding into a false low frequency when sampled too slowly.
End-to-end calibration :: Calibrating the full chain from engineering units to recorded counts at once.

## Air data

Position error :: Static (or total) pressure error caused by the local flow field at the port.
$\Delta P_p$ :: Static position error, $P_s - P_a$.
KCAS :: Airspeed from impact pressure using sea-level constants; the standard test-card speed.
KEAS :: Airspeed with sea-level density giving the actual dynamic pressure; fixed for stall and structural limits.
KTAS :: Speed relative to the air mass; for analysis and navigation.
Pressure altitude :: Standard-atmosphere altitude matching the measured static pressure.
Tapeline altitude :: Actual geometric height.
Trailing cone :: Static source trailed out of the aircraft's pressure field to measure free-stream pressure.
RVSM :: Reduced vertical separation minimum; 1000 ft between FL290 and FL410, demanding small altimetry error.

## Performance

Specific energy :: $E_s = H + V^2/2g$; total mechanical energy per unit weight, in feet.
Specific excess power :: $P_s = (T - D)V/W$; rate of change of specific energy.
Sawtooth climb :: Constant-airspeed climbs through an altitude band at several speeds to find best rate of climb.
Level acceleration :: Constant-altitude acceleration at fixed power; gives $P_s$ across the speed range in one run.
Specific range :: Distance per unit fuel, $V/\dot W_f$.
Long-range cruise :: Speed giving 99% of maximum specific range.
$W/\delta$ method :: Jet cruise standardization: at fixed Mach and $W/\delta$, nondimensional performance is the same.
$V_{SR}$ :: Part 25 1-g stall reference speed, corrected for load factor at $C_{L,max}$.
Corner speed :: Speed where the lift limit and structural limit meet; max instantaneous turn rate.

## Data analysis

Standardization :: Adjusting test-day data to standard conditions using a model.
Increment method :: Assumes the model is off by a constant amount.
Ratio method :: Assumes the model is off by a constant percentage.
Systematic error :: Repeatable bias; removed by calibration.
Random error :: Scatter; reduced by averaging.

## Flying and handling qualities

Flying qualities :: Open-loop stability and control characteristics of the airplane.
Handling qualities :: How well a pilot can do a task with the airplane, closed loop, including workload.
LongStat :: Longitudinal static (speed) stability; stick force and position vs speed at fixed trim.
ManStab :: Maneuvering stability; stick force and position per g at constant speed.
Neutral point :: c.g. location of neutral static stability.
Maneuver point :: c.g. location where stick force per g goes to zero; aft of the neutral point.
SHSS :: Steady heading sideslip; FTT for directional stability and dihedral effect.
Parameter estimation :: Adjusting model derivatives until simulated time histories match measured ones.
Doublet :: Equal and opposite control pulses; excites a mode while returning near trim.
Cooper-Harper rating :: 1–10 pilot rating of handling qualities for a defined task.
PIO :: Pilot-induced oscillation; unwanted oscillation from pilot-aircraft coupling.
