# Glossary and symbols: Intro to Flight Test Engineering

Built from the **Key terms** and **Where** lists on each topic page (`python3 scripts/build_glossary.py`). Do not edit by hand; edit the topic page and rebuild.

## Terms

$V_{MO}$, $M_{MO}$ :: maximum operating airspeed and Mach number. <span class="gloss-src">[Longitudinal stability testing](notes/13-longitudinal-stability.md)</span>
A/D conversion :: analog-to-digital conversion: sampling a continuous voltage at discrete times and storing each sample as a number ("counts"). <span class="gloss-src">[Instrumentation and data acquisition](notes/02-instrumentation-daq.md)</span>
Accelerated stall :: a stall at load factor above 1, e.g. in a turn or pull-up; happens at a higher speed than the 1-g stall. <span class="gloss-src">[Stall and turning flight](notes/09-stall-turn.md)</span>
Aero-servo-elasticity (ASE) :: interaction between aerodynamics, the flexible structure and the flight control system. <span class="gloss-src">[Flying qualities overview and parameter estimation](notes/12-fq-overview.md)</span>
Aerodynamic center (AC) :: the point about which the pitching moment does not change with angle of attack. <span class="gloss-src">[Longitudinal stability testing](notes/13-longitudinal-stability.md)</span>
Air data computer (ADC) :: the box that converts pitot and static pressures (and temperature) into altitude, airspeed and Mach. <span class="gloss-src">[Pitot-static calibration](notes/06-pitot-static.md)</span>
Air distance :: horizontal distance from liftoff to clearing a 50 ft obstacle. <span class="gloss-src">[Takeoff and landing](notes/10-takeoff-landing.md)</span>
Aliasing :: high-frequency content showing up as a false low frequency because it was sampled too slowly. <span class="gloss-src">[Instrumentation and data acquisition](notes/02-instrumentation-daq.md)</span>
Anti-aliasing filter :: an analog low-pass filter placed before the A/D converter to remove content above the Nyquist frequency. <span class="gloss-src">[Instrumentation and data acquisition](notes/02-instrumentation-daq.md)</span>
ASE :: altimetry system error, the total altitude error of the system. <span class="gloss-src">[Pitot-static calibration](notes/06-pitot-static.md)</span>
Back side of the power curve :: the slow-speed region where flying slower needs more thrust; speed is unstable there. <span class="gloss-src">[Cruise performance](notes/07-cruise.md)</span>
Bank angle :: $\phi$, the roll angle of the wings from level. <span class="gloss-src">[Stall and turning flight](notes/09-stall-turn.md)</span>
Bias (systematic error) :: an error that is the same on every repeat; averaging does not remove it. <span class="gloss-src">[Data standardization and analysis](notes/11-standardization-analysis.md)</span>
Breakout force :: the force needed to start the stick moving from center. <span class="gloss-src">[Longitudinal stability testing](notes/13-longitudinal-stability.md)</span>
BSFC :: brake specific fuel consumption: fuel weight flow per unit shaft power (lb/hr per hp). <span class="gloss-src">[Cruise performance](notes/07-cruise.md)</span>
Buffet :: shaking of the airframe from separated, turbulent flow hitting the structure. <span class="gloss-src">[Stall and turning flight](notes/09-stall-turn.md)</span>
Build-up :: ordering test points from low risk to high risk so each step is predicted from the one before. <span class="gloss-src">[What flight test is for](notes/01-overview.md)</span>
Calibration :: comparing instrument output to a known standard over its range to find and correct its errors. <span class="gloss-src">[Instrumentation and data acquisition](notes/02-instrumentation-daq.md)</span>
CAP :: control anticipation parameter, initial pitch acceleration per unit steady-state load factor. <span class="gloss-src">[Flying qualities overview and parameter estimation](notes/12-fq-overview.md)</span>
Configuration :: the aircraft's physical setup: flaps, gear, stores, software load, c.g. <span class="gloss-src">[Test planning and safety](notes/03-test-planning-safety.md)</span>
Conformity :: confirmation that the test article is built and configured as the documents say. <span class="gloss-src">[Test planning and safety](notes/03-test-planning-safety.md)</span>
Control derivative :: the rate of change of a force or moment coefficient with a control deflection, e.g. $C_{m_{\delta_e}}$. <span class="gloss-src">[Flying qualities overview and parameter estimation](notes/12-fq-overview.md)</span>
Control room :: the ground station where engineers watch real-time telemetry and talk to the aircrew. <span class="gloss-src">[Test conduct: cards, comms, control](notes/04-test-conduct.md)</span>
Cooper-Harper rating :: a 1–10 pilot rating of handling qualities for a defined task (1 best). <span class="gloss-src">[Flying qualities overview and parameter estimation](notes/12-fq-overview.md)</span>
Coordinated flight :: no sideslip; the airplane points along its flight path ($\beta = 0$). <span class="gloss-src">[Cruise performance](notes/07-cruise.md)</span>
Corner speed :: the lowest speed at which the airplane can reach its maximum structural load factor; gives the best instantaneous turn. <span class="gloss-src">[Stall and turning flight](notes/09-stall-turn.md)</span>
Correction ($\Delta$) :: the amount added to a reading to get the better value. <span class="gloss-src">[Pitot-static calibration](notes/06-pitot-static.md)</span>
Critical angle of attack :: the angle of attack at $C_{L,max}$, beyond which lift falls. <span class="gloss-src">[Stall and turning flight](notes/09-stall-turn.md)</span>
Damping ratio :: $\zeta$, how quickly oscillations die out; $\zeta < 1$ oscillates, $\zeta \ge 1$ does not. <span class="gloss-src">[Instrumentation and data acquisition](notes/02-instrumentation-daq.md)</span>
Data band :: the tolerance on test conditions (e.g. ±5 kt) within which the data point counts. <span class="gloss-src">[Test conduct: cards, comms, control](notes/04-test-conduct.md)</span>
Data channel :: one measured parameter from sensor to recorded value. <span class="gloss-src">[Instrumentation and data acquisition](notes/02-instrumentation-daq.md)</span>
Deficiency :: a shortcoming of the system found during test that should be fixed or accepted by the program. <span class="gloss-src">[Test conduct: cards, comms, control](notes/04-test-conduct.md)</span>
Density altitude :: the standard-atmosphere altitude whose density matches the actual density. <span class="gloss-src">[Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md)</span>
Departure :: an uncommanded, large motion in pitch, roll or yaw at or beyond the stall. <span class="gloss-src">[Stall and turning flight](notes/09-stall-turn.md)</span>
Developmental test (DT) :: testing by the developer to find out whether the design works and to reduce technical risk. <span class="gloss-src">[What flight test is for](notes/01-overview.md)</span>
Dihedral effect :: tendency of the airplane to roll away from a sideslip (raise the wing that the wind hits first). <span class="gloss-src">[Lateral-directional and handling qualities](notes/14-latdir-hq.md)</span>
Directional stability :: tendency of the nose to swing back into the relative wind after a sideslip (weathervane effect). <span class="gloss-src">[Lateral-directional and handling qualities](notes/14-latdir-hq.md)</span>
Doublet :: a control input up then down (or left then right) of equal size, used to excite a mode. <span class="gloss-src">[Flying qualities overview and parameter estimation](notes/12-fq-overview.md)</span>
Downwash :: downward deflection of the air behind the wing, which changes the angle the tail sees. <span class="gloss-src">[Stall and turning flight](notes/09-stall-turn.md)</span>
Drag polar :: the relation between $C_D$ and $C_L$ for a configuration, usually $C_D = C_{D_0} + kC_L^2$. <span class="gloss-src">[Cruise performance](notes/07-cruise.md)</span>
Dutch roll :: a coupled, oscillating yaw-and-roll mode. <span class="gloss-src">[Lateral-directional and handling qualities](notes/14-latdir-hq.md)</span>
Dynamic pressure :: $\bar q = \frac12\rho V_t^2$, the kinetic energy per unit volume of the airflow. <span class="gloss-src">[Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md)</span>
Dynamic stability :: whether the motion after a disturbance dies out over time. <span class="gloss-src">[Flying qualities overview and parameter estimation](notes/12-fq-overview.md)</span>
Effectiveness / suitability :: whether the system does the job (effective) and whether it can be operated, maintained and supported in service (suitable). <span class="gloss-src">[What flight test is for](notes/01-overview.md)</span>
Endurance :: how long the airplane can stay airborne on a given fuel load. <span class="gloss-src">[Cruise performance](notes/07-cruise.md)</span>
Energy-maneuverability (E-M) :: comparing aircraft by their $P_s$ and turn performance maps. <span class="gloss-src">[Energy methods and climb](notes/08-energy-methods.md)</span>
Engineering units :: the physical units of a measurement (psi, g, °C) as opposed to raw counts or volts. <span class="gloss-src">[Instrumentation and data acquisition](notes/02-instrumentation-daq.md)</span>
EPs :: emergency procedures. <span class="gloss-src">[Test conduct: cards, comms, control](notes/04-test-conduct.md)</span>
Equilibrium (trim) :: a steady flight condition where all forces and moments balance; trimmed means no pilot force is needed to hold it. <span class="gloss-src">[Longitudinal stability testing](notes/13-longitudinal-stability.md)</span>
Excess power :: power available minus power required, $(F_n - D)V$. <span class="gloss-src">[Energy methods and climb](notes/08-energy-methods.md)</span>
Exit criteria :: conditions that must be met to call a test phase complete. <span class="gloss-src">[Test planning and safety](notes/03-test-planning-safety.md)</span>
Extrapolation :: using a model outside the range of data it was built or checked on. <span class="gloss-src">[Data standardization and analysis](notes/11-standardization-analysis.md)</span>
FL (flight level) :: pressure altitude in hundreds of feet (FL290 = 29,000 ft). <span class="gloss-src">[Pitot-static calibration](notes/06-pitot-static.md)</span>
Flight envelope :: the range of speeds, altitudes, load factors and configurations the aircraft is cleared to fly in. Envelope expansion is testing to extend it. <span class="gloss-src">[What flight test is for](notes/01-overview.md)</span>
Flight test technique (FTT) :: a standard maneuver or procedure used to collect a particular kind of data (e.g. level acceleration, steady heading sideslip). <span class="gloss-src">[Test planning and safety](notes/03-test-planning-safety.md)</span>
Flying qualities (FQ) :: the airplane's own (open-loop) stability and control characteristics. <span class="gloss-src">[Flying qualities overview and parameter estimation](notes/12-fq-overview.md)</span>
Free-return speed band :: range of speeds around trim to which the airplane returns by itself when the stick is released. <span class="gloss-src">[Longitudinal stability testing](notes/13-longitudinal-stability.md)</span>
Frequency sweep :: a sinusoidal input whose frequency rises steadily, used to measure frequency response. <span class="gloss-src">[Flying qualities overview and parameter estimation](notes/12-fq-overview.md)</span>
Geopotential altitude :: altitude adjusted so that gravity can be treated as constant in the atmosphere model. <span class="gloss-src">[Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md)</span>
Go/no-go :: the decision whether to continue to the next test point, based on criteria set before the flight. <span class="gloss-src">[Test planning and safety](notes/03-test-planning-safety.md)</span>
Ground effect :: the change in aerodynamics close to the ground (less downwash) that would corrupt the calibration. <span class="gloss-src">[Pitot-static calibration](notes/06-pitot-static.md)</span>
Ground roll :: distance from brake release to liftoff. <span class="gloss-src">[Takeoff and landing](notes/10-takeoff-landing.md)</span>
Handling qualities (HQ) :: how easily and precisely a pilot can do a task with the airplane (closed loop), including workload. <span class="gloss-src">[Flying qualities overview and parameter estimation](notes/12-fq-overview.md)</span>
Handling qualities level :: MIL-STD-1797 grouping of ratings: Level 1 satisfactory, Level 2 acceptable with more workload, Level 3 controllable but degraded. <span class="gloss-src">[Lateral-directional and handling qualities](notes/14-latdir-hq.md)</span>
Impact pressure :: $q_c = P_T - P_a$, total minus static pressure. Equal to dynamic pressure only at low Mach. <span class="gloss-src">[Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md)</span>
Induced drag :: drag that comes with making lift on a finite wing. <span class="gloss-src">[Cruise performance](notes/07-cruise.md)</span>
Initial conditions :: the airspeed, altitude and configuration the aircraft must be stabilized at before a maneuver starts. <span class="gloss-src">[Test conduct: cards, comms, control](notes/04-test-conduct.md)</span>
Instrument error :: error in the gauge or transducer itself, found by bench calibration. <span class="gloss-src">[Pitot-static calibration](notes/06-pitot-static.md)</span>
Lag :: delay in the indicated value because pressure takes time to travel through the tubing. <span class="gloss-src">[Pitot-static calibration](notes/06-pitot-static.md)</span>
Lapse rate :: the rate at which temperature falls with altitude. <span class="gloss-src">[Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md)</span>
Lat-dir :: lateral-directional: roll and yaw motion together. <span class="gloss-src">[Flying qualities overview and parameter estimation](notes/12-fq-overview.md)</span>
Load factor :: $n = L/W$; 1 in level flight, higher in turns and pull-ups. <span class="gloss-src">[Energy methods and climb](notes/08-energy-methods.md)</span>
Maneuver point :: the c.g. position at which stick force (or elevator) per g goes to zero. <span class="gloss-src">[Longitudinal stability testing](notes/13-longitudinal-stability.md)</span>
Maneuvering stability (ManStab) :: the requirement that more pull is needed for more load factor at a constant speed. <span class="gloss-src">[Longitudinal stability testing](notes/13-longitudinal-stability.md)</span>
Maximum lift coefficient :: $C_{L,max}$, the highest lift coefficient the wing can reach in a given configuration. <span class="gloss-src">[Stall and turning flight](notes/09-stall-turn.md)</span>
Mean aerodynamic chord (MAC) :: $\bar c$, an average chord length used as the reference length for pitching moments and c.g. position. <span class="gloss-src">[Longitudinal stability testing](notes/13-longitudinal-stability.md)</span>
MIL power :: military power, maximum thrust without afterburner. <span class="gloss-src">[Energy methods and climb](notes/08-energy-methods.md)</span>
Mishap :: an unplanned event causing injury, death or damage. <span class="gloss-src">[Test planning and safety](notes/03-test-planning-safety.md)</span>
MOA :: military operations area, a block of special-use airspace. <span class="gloss-src">[Test conduct: cards, comms, control](notes/04-test-conduct.md)</span>
Model fidelity :: how closely a model or simulation matches real behavior. <span class="gloss-src">[What flight test is for](notes/01-overview.md)</span>
Monte Carlo :: estimating output uncertainty by running many random samples of the inputs through the calculation. <span class="gloss-src">[Data standardization and analysis](notes/11-standardization-analysis.md)</span>
Natural frequency :: $\omega_n$, the frequency at which an undamped second-order system would oscillate. <span class="gloss-src">[Instrumentation and data acquisition](notes/02-instrumentation-daq.md)</span>
Neutral point :: the c.g. position at which the airplane is neutrally stable in pitch. <span class="gloss-src">[Longitudinal stability testing](notes/13-longitudinal-stability.md)</span>
NOTAM :: notice to air missions: published temporary changes or hazards (closed runways, airspace restrictions). <span class="gloss-src">[Test conduct: cards, comms, control](notes/04-test-conduct.md)</span>
Nyquist frequency :: half the sample rate; the highest frequency that can be recorded without aliasing. <span class="gloss-src">[Instrumentation and data acquisition](notes/02-instrumentation-daq.md)</span>
Open loop / closed loop :: open loop: a fixed input is applied and the response observed. Closed loop: the pilot (or autopilot) continuously corrects based on the response. <span class="gloss-src">[Flying qualities overview and parameter estimation](notes/12-fq-overview.md)</span>
Operational test (OT) :: testing by (or for) the user, in realistic conditions, to find out whether the system does the mission it was bought for. <span class="gloss-src">[What flight test is for](notes/01-overview.md)</span>
Outlier :: a data point far from the rest, possibly a bad measurement. <span class="gloss-src">[Data standardization and analysis](notes/11-standardization-analysis.md)</span>
PA configuration :: power approach: gear and flaps down for landing. <span class="gloss-src">[Energy methods and climb](notes/08-energy-methods.md)</span>
Pacer aircraft :: a calibrated aircraft flown in formation to provide reference air data. <span class="gloss-src">[Pitot-static calibration](notes/06-pitot-static.md)</span>
Parameter estimation :: finding the stability and control derivatives that make a model match measured flight data. <span class="gloss-src">[Flying qualities overview and parameter estimation](notes/12-fq-overview.md)</span>
Parasite drag :: drag not due to lift (skin friction and form drag); its coefficient is $C_{D_0}$. <span class="gloss-src">[Cruise performance](notes/07-cruise.md)</span>
Phase lag :: a time shift between a signal and its filtered or measured version, in degrees at a given frequency. <span class="gloss-src">[Data standardization and analysis](notes/11-standardization-analysis.md)</span>
PIC :: pilot in command, the pilot legally responsible for the aircraft. <span class="gloss-src">[Test conduct: cards, comms, control](notes/04-test-conduct.md)</span>
PIO :: pilot-induced oscillation: an oscillation caused by the pilot's own corrections being out of phase with the aircraft response. <span class="gloss-src">[Flying qualities overview and parameter estimation](notes/12-fq-overview.md)</span>
Pitot-static system :: the pitot tube (total pressure), static ports (static pressure) and tubing that feed the airspeed indicator, altimeter and air data computer. <span class="gloss-src">[Pitot-static calibration](notes/06-pitot-static.md)</span>
Position error :: the difference between the pressure at the static port and true ambient pressure, caused by the airplane's own flow field around the port. <span class="gloss-src">[Pitot-static calibration](notes/06-pitot-static.md)</span>
Pressure altitude :: the standard-atmosphere altitude whose pressure matches the measured static pressure. <span class="gloss-src">[Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md)</span>
Procuring activity :: the organization buying the aircraft, which sets the specifications and standard conditions. <span class="gloss-src">[Data standardization and analysis](notes/11-standardization-analysis.md)</span>
Propeller efficiency :: $\eta_p$, the fraction of shaft power the propeller converts into thrust power. <span class="gloss-src">[Cruise performance](notes/07-cruise.md)</span>
Random (precision) error :: scatter that changes from one repeat to the next; averaging reduces it. <span class="gloss-src">[Data standardization and analysis](notes/11-standardization-analysis.md)</span>
Range :: how far the airplane can fly on a given fuel load. <span class="gloss-src">[Cruise performance](notes/07-cruise.md)</span>
Rate of climb (ROC) :: $dH/dt$, vertical speed. <span class="gloss-src">[Energy methods and climb](notes/08-energy-methods.md)</span>
Recovery factor :: $K_t$, the fraction of the full temperature rise a real temperature probe actually measures. <span class="gloss-src">[Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md)</span>
Requirement / specification :: a documented statement of what the system must do or how well it must do it. Tests are judged against these. <span class="gloss-src">[What flight test is for](notes/01-overview.md)</span>
Roll mode :: the fast, non-oscillating response of roll rate to aileron. <span class="gloss-src">[Lateral-directional and handling qualities](notes/14-latdir-hq.md)</span>
Rolling friction coefficient :: $\mu$, ratio of wheel rolling resistance to the load on the wheels. <span class="gloss-src">[Takeoff and landing](notes/10-takeoff-landing.md)</span>
Rotation :: raising the nose to takeoff attitude. <span class="gloss-src">[Takeoff and landing](notes/10-takeoff-landing.md)</span>
RVSM :: reduced vertical separation minimum: 1000 ft vertical spacing between FL290 and FL410, allowed only for aircraft with small altimetry errors. <span class="gloss-src">[Pitot-static calibration](notes/06-pitot-static.md)</span>
Safety of flight :: the engineering clearance that the aircraft is safe to fly in the test configuration. <span class="gloss-src">[Test planning and safety](notes/03-test-planning-safety.md)</span>
Sample rate :: $f_s$, how many samples per second are recorded (Hz). <span class="gloss-src">[Instrumentation and data acquisition](notes/02-instrumentation-daq.md)</span>
SAS :: stability augmentation system: a flight-control function that adds damping or stability through the control surfaces. <span class="gloss-src">[Longitudinal stability testing](notes/13-longitudinal-stability.md)</span>
Short period, phugoid, Dutch roll, roll, spiral :: the classic aircraft dynamic modes; see [AFD longitudinal](#/c/afd/longitudinal-modes) and [lateral](#/c/afd/lateral-modes) modes. <span class="gloss-src">[Flying qualities overview and parameter estimation](notes/12-fq-overview.md)</span>
Side force :: the aerodynamic force perpendicular to the plane of symmetry. <span class="gloss-src">[Lateral-directional and handling qualities](notes/14-latdir-hq.md)</span>
Sideslip :: $\beta$, the angle between the airplane's nose and the relative wind in the horizontal plane; nonzero when the airplane flies slightly sideways. <span class="gloss-src">[Lateral-directional and handling qualities](notes/14-latdir-hq.md)</span>
Sign convention :: the agreed definition of which direction of each angle, rate and control deflection is positive. <span class="gloss-src">[Longitudinal stability testing](notes/13-longitudinal-stability.md)</span>
Signal conditioning :: electronics between the transducer and the recorder that amplify, filter and offset the signal. <span class="gloss-src">[Instrumentation and data acquisition](notes/02-instrumentation-daq.md)</span>
SIL / HITL :: system integration lab and hardware-in-the-loop testing: ground rigs where real hardware or software runs against a simulation. <span class="gloss-src">[What flight test is for](notes/01-overview.md)</span>
Specific energy (energy height) :: $E_s$, total mechanical energy per unit weight; the altitude the airplane could reach by trading all its speed for height. <span class="gloss-src">[Energy methods and climb](notes/08-energy-methods.md)</span>
Specific excess power :: $P_s$, the rate at which specific energy can be gained; excess power divided by weight. <span class="gloss-src">[Energy methods and climb](notes/08-energy-methods.md)</span>
Specific range :: distance flown per unit weight of fuel (nm/lb). <span class="gloss-src">[Cruise performance](notes/07-cruise.md)</span>
Speed stability (LongStat) :: the requirement that a pull is needed to fly slower than trim and a push to fly faster. <span class="gloss-src">[Longitudinal stability testing](notes/13-longitudinal-stability.md)</span>
Spiral mode :: a slow, non-oscillating mode where bank angle slowly grows or decays. <span class="gloss-src">[Lateral-directional and handling qualities](notes/14-latdir-hq.md)</span>
Stability derivative :: the rate of change of a force or moment coefficient with a motion variable, e.g. $C_{m_\alpha} = \partial C_m/\partial\alpha$. <span class="gloss-src">[Flying qualities overview and parameter estimation](notes/12-fq-overview.md)</span>
Stabilized point :: a test point where speed and altitude are held constant long enough for good data. <span class="gloss-src">[Cruise performance](notes/07-cruise.md)</span>
Stall :: loss of lift and change in handling when angle of attack exceeds the critical value and flow separates from the wing. <span class="gloss-src">[Stall and turning flight](notes/09-stall-turn.md)</span>
Stall warning :: a natural (buffet) or artificial (horn, stick shaker) cue that the stall is near. <span class="gloss-src">[Stall and turning flight](notes/09-stall-turn.md)</span>
Standard atmosphere :: a reference model of how pressure, temperature and density vary with altitude, used to compare data from different days. <span class="gloss-src">[Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md)</span>
Standard conditions :: the reference weight, c.g., atmosphere, configuration and schedules chosen by the customer for reporting results. <span class="gloss-src">[Data standardization and analysis](notes/11-standardization-analysis.md)</span>
Standard day :: conditions of the standard atmosphere; test results are corrected to it. <span class="gloss-src">[Energy methods and climb](notes/08-energy-methods.md)</span>
Standardization :: correcting test-day data to agreed standard conditions (weight, atmosphere, configuration) so results can be compared. <span class="gloss-src">[Data standardization and analysis](notes/11-standardization-analysis.md)</span>
Static margin :: distance from the c.g. to the neutral point, as a fraction (%) of the mean aerodynamic chord; positive = stable. <span class="gloss-src">[Longitudinal stability testing](notes/13-longitudinal-stability.md)</span>
Static pressure :: the ambient air pressure, measured at a static port. <span class="gloss-src">[Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md)</span>
Static stability :: the initial tendency to return toward equilibrium after a disturbance. <span class="gloss-src">[Flying qualities overview and parameter estimation](notes/12-fq-overview.md)</span>
Stick force per g :: $dF_s/dn$, how much stick force is needed for each extra g of load factor. <span class="gloss-src">[Longitudinal stability testing](notes/13-longitudinal-stability.md)</span>
Stick pusher :: a device that pushes the control column forward to prevent or break a stall. <span class="gloss-src">[Stall and turning flight](notes/09-stall-turn.md)</span>
Stick-fixed / stick-free :: controls held in place versus released to float with the airflow. <span class="gloss-src">[Flying qualities overview and parameter estimation](notes/12-fq-overview.md)</span>
Stratosphere :: the layer above the troposphere; isothermal (constant temperature) in its lower part. <span class="gloss-src">[Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md)</span>
Sustained :: a condition that can be held indefinitely ($P_s \ge 0$). <span class="gloss-src">[Energy methods and climb](notes/08-energy-methods.md)</span>
Tapeline altitude :: true geometric height, as opposed to pressure altitude. <span class="gloss-src">[Energy methods and climb](notes/08-energy-methods.md)</span>
TC :: test conductor (see the roles table). <span class="gloss-src">[Test conduct: cards, comms, control](notes/04-test-conduct.md)</span>
Telemetry :: transmitting data from the aircraft to a ground station in real time. <span class="gloss-src">[Instrumentation and data acquisition](notes/02-instrumentation-daq.md)</span>
Terminate criteria :: pre-set limits (airspeed, g, angle of attack) at which the maneuver is stopped. <span class="gloss-src">[Test conduct: cards, comms, control](notes/04-test-conduct.md)</span>
Test card :: a one-page, step-by-step procedure for a block of test points, used in the cockpit and control room during the flight. <span class="gloss-src">[Test planning and safety](notes/03-test-planning-safety.md)</span>
Test point :: one specific set of conditions (altitude, speed, configuration, maneuver) at which data are taken. <span class="gloss-src">[Test planning and safety](notes/03-test-planning-safety.md)</span>
Thrust available / power available :: what the engine can deliver at that condition. <span class="gloss-src">[Cruise performance](notes/07-cruise.md)</span>
Thrust required / power required :: the thrust (or power) needed to hold level, unaccelerated flight at a given speed; equal to drag (or drag × speed). <span class="gloss-src">[Cruise performance](notes/07-cruise.md)</span>
Time constant :: $\tau$, for a first-order sensor the time to reach 63% of a step change. <span class="gloss-src">[Instrumentation and data acquisition](notes/02-instrumentation-daq.md)</span>
Time to double :: time for the amplitude of an unstable motion to double. <span class="gloss-src">[Lateral-directional and handling qualities](notes/14-latdir-hq.md)</span>
TOLD :: takeoff and landing data (speeds and distances for the day's weight and weather). <span class="gloss-src">[Test conduct: cards, comms, control](notes/04-test-conduct.md), [Takeoff and landing](notes/10-takeoff-landing.md)</span>
Total (stagnation) temperature :: the temperature the air reaches when brought to rest; read by a total-temperature probe. <span class="gloss-src">[Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md)</span>
Total pressure :: the pressure measured at the pitot tube, where the air is brought to rest. <span class="gloss-src">[Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md)</span>
Transducer (sensor) :: a device that converts a physical quantity (pressure, acceleration, temperature) into an electrical signal. <span class="gloss-src">[Instrumentation and data acquisition](notes/02-instrumentation-daq.md)</span>
Trim tab :: a small adjustable surface that sets the elevator hinge moment to zero at the trim speed. <span class="gloss-src">[Longitudinal stability testing](notes/13-longitudinal-stability.md)</span>
Troposphere :: the lowest layer of the atmosphere (to 36,089 ft standard) where temperature falls linearly with altitude. <span class="gloss-src">[Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md)</span>
TSFC :: thrust specific fuel consumption: fuel weight flow per unit thrust (lb/hr per lb, i.e. 1/hr). <span class="gloss-src">[Cruise performance](notes/07-cruise.md)</span>
Turn radius :: $R$, the radius of the circle flown. <span class="gloss-src">[Energy methods and climb](notes/08-energy-methods.md)</span>
Turn rate :: $\omega$, how fast the heading changes (rad/s or deg/s). <span class="gloss-src">[Energy methods and climb](notes/08-energy-methods.md)</span>
Uncertainty :: the range within which the true value of a measured or computed quantity is expected to lie. <span class="gloss-src">[What flight test is for](notes/01-overview.md)</span>
Uncertainty propagation :: estimating the uncertainty of a computed result from the uncertainties of its inputs. <span class="gloss-src">[Data standardization and analysis](notes/11-standardization-analysis.md)</span>
Verification / validation (V&V) :: verification checks that the system meets its written specifications; validation checks that it meets the user's real need. <span class="gloss-src">[What flight test is for](notes/01-overview.md)</span>
VMC :: visual meteorological conditions: weather good enough to fly by visual reference. <span class="gloss-src">[Test conduct: cards, comms, control](notes/04-test-conduct.md)</span>
Zoom climb :: trading airspeed for altitude by pulling up, above the sustained ceiling. <span class="gloss-src">[Energy methods and climb](notes/08-energy-methods.md)</span>

## Symbols

Some symbols mean different things in different topics; each meaning is listed with the page that uses it.

| Symbol | Meaning | Defined on |
|---|---|---|
| $a$ | local speed of sound; $a_{SL}$ at sea level | [Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md) |
| $a$, $a_{SL}$ | local and sea-level speed of sound | [Cruise performance](notes/07-cruise.md) |
| $AR$ | wing aspect ratio, span²/area | [Cruise performance](notes/07-cruise.md) |
| $AR$, $e$, $S$ | aspect ratio, Oswald factor, wing area; $\rho$: air density | [Energy methods and climb](notes/08-energy-methods.md) |
| $C_{D_0}$ | parasite (zero-lift) drag coefficient | [Cruise performance](notes/07-cruise.md) |
| $C_L$, $C_D$ | lift and drag coefficients | [Cruise performance](notes/07-cruise.md) |
| $C_l$, $C_m$, $C_n$ | rolling, pitching and yawing moment coefficients; subscripted versions are their derivatives (e.g. $C_{l_p} = \partial C_l/\partial(Pb/2V_t)$) | [Flying qualities overview and parameter estimation](notes/12-fq-overview.md) |
| $C_{L,max}$ | maximum lift coefficient | [Stall and turning flight](notes/09-stall-turn.md) |
| $C_{m_\alpha}$ | pitching moment slope with angle of attack (per rad) | [Longitudinal stability testing](notes/13-longitudinal-stability.md) |
| $C_{m_{\delta_e}}$ | elevator control power (per rad); $\delta_e$: elevator deflection | [Longitudinal stability testing](notes/13-longitudinal-stability.md) |
| $C_{m_q}$ | pitch damping derivative | [Longitudinal stability testing](notes/13-longitudinal-stability.md) |
| $C_N$ | normal force coefficient required, $W/(\bar qS)$ in level flight | [Flying qualities overview and parameter estimation](notes/12-fq-overview.md) |
| $D$ | drag (lb) | [Cruise performance](notes/07-cruise.md) |
| $d$ | geometric height of the aircraft above that point, read from the grid (ft) | [Pitot-static calibration](notes/06-pitot-static.md) |
| $\ddot\theta$ | pitch angular acceleration (rad/s²) | [Longitudinal stability testing](notes/13-longitudinal-stability.md) |
| $dh/dt$ | rate of climb (ft/s) | [Cruise performance](notes/07-cruise.md) |
| $dV/dt$ | measured acceleration along the flight path (ft/s²) | [Energy methods and climb](notes/08-energy-methods.md) |
| $dV_w/dH$ | wind gradient, change of wind speed along the flight path with altitude | [Energy methods and climb](notes/08-energy-methods.md) |
| $E$ | total mechanical energy (ft·lb) | [Energy methods and climb](notes/08-energy-methods.md) |
| $e$ | Oswald efficiency factor | [Cruise performance](notes/07-cruise.md) |
| $E_s$ | specific energy, energy height (ft) | [Energy methods and climb](notes/08-energy-methods.md) |
| $f$ | compressibility correction factor ($\le 1$) | [Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md) |
| $F_{ex}$ | excess thrust, $F_n - D$ (lb) | [Data standardization and analysis](notes/11-standardization-analysis.md) |
| $F_n$ | net thrust (lb) | [Cruise performance](notes/07-cruise.md) |
| $F_n$ | net thrust (lb); $D$: drag (lb) | [Energy methods and climb](notes/08-energy-methods.md), [Data standardization and analysis](notes/11-standardization-analysis.md) |
| $F_n/\delta$ | corrected net thrust | [Cruise performance](notes/07-cruise.md) |
| $f_{Nyq}$, $\omega_{Nyq}$ | Nyquist frequency in Hz and rad/s | [Instrumentation and data acquisition](notes/02-instrumentation-daq.md) |
| $f_{res}$, $\omega_{res}$ | frequency resolution, the spacing between frequencies a spectrum can separate (Hz, rad/s) | [Instrumentation and data acquisition](notes/02-instrumentation-daq.md) |
| $f_s$ | sample rate (samples/s = Hz) | [Instrumentation and data acquisition](notes/02-instrumentation-daq.md) |
| $g$ | gravitational acceleration | [Pitot-static calibration](notes/06-pitot-static.md), [Energy methods and climb](notes/08-energy-methods.md), [Stall and turning flight](notes/09-stall-turn.md), [Takeoff and landing](notes/10-takeoff-landing.md) |
| $g$ | gravitational acceleration, 32.174 ft/s² | [Cruise performance](notes/07-cruise.md) |
| $H$ | altitude (ft) | [Energy methods and climb](notes/08-energy-methods.md) |
| $H_c$ | pressure altitude (ft) | [Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md) |
| $H_{c,tower}$ | pressure altitude of the tower's reference point (ft) | [Pitot-static calibration](notes/06-pitot-static.md) |
| $H_i$, $H_{ic}$, $H_c$ | indicated, instrument-corrected and calibrated (pressure) altitude | [Pitot-static calibration](notes/06-pitot-static.md) |
| $I_{xx}$, $I_{yy}$, $I_{zz}$ | moments of inertia about the body axes (slug·ft²) | [Flying qualities overview and parameter estimation](notes/12-fq-overview.md) |
| $I_{xz}$ | product of inertia (slug·ft²) | [Flying qualities overview and parameter estimation](notes/12-fq-overview.md) |
| $I_{yy}$ | pitch moment of inertia (slug·ft²) | [Longitudinal stability testing](notes/13-longitudinal-stability.md) |
| $k$ | induced drag factor | [Cruise performance](notes/07-cruise.md) |
| $L$ | lift (lb) | [Cruise performance](notes/07-cruise.md) |
| $L/D$ | lift-to-drag ratio | [Cruise performance](notes/07-cruise.md) |
| $M$ | Mach number | [Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md), [Cruise performance](notes/07-cruise.md) |
| $\mathrm{Re}$, $\mathrm{Im}$ | real and imaginary parts of the mode's eigenvalue (pole) | [Flying qualities overview and parameter estimation](notes/12-fq-overview.md) |
| $M_{ic}$, $M_c$ | instrument-corrected and calibrated Mach number | [Pitot-static calibration](notes/06-pitot-static.md) |
| $n$ | load factor | [Energy methods and climb](notes/08-energy-methods.md) |
| $n$ | load factor, lift/weight | [Stall and turning flight](notes/09-stall-turn.md) |
| $n_{zw}$ | load factor normal to the flight path at that moment | [Stall and turning flight](notes/09-stall-turn.md) |
| $P$ | power required at the test point | [Cruise performance](notes/07-cruise.md) |
| $P_a$ | ambient static pressure | [Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md) |
| $P_A$, $P_R$ | power available and power required (ft·lb/s) | [Energy methods and climb](notes/08-energy-methods.md) |
| $P_a$, $\rho_a$ | ambient static pressure and density | [Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md) |
| $\partial f/\partial x_i$ | sensitivity of $y$ to input $x_i$ | [Data standardization and analysis](notes/11-standardization-analysis.md) |
| $P$, $Q$, $R$ | roll, pitch and yaw rates in body axes (rad/s); dots are time derivatives | [Flying qualities overview and parameter estimation](notes/12-fq-overview.md) |
| $P_s$ | specific excess power (ft/s) | [Cruise performance](notes/07-cruise.md), [Energy methods and climb](notes/08-energy-methods.md) |
| $P_{SL}$, $\rho_{SL}$, $a_{SL}$ | sea-level standard pressure, density, speed of sound | [Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md) |
| $\bar q$ | dynamic pressure (lb/ft²) | [Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md), [Cruise performance](notes/07-cruise.md) |
| $\bar q$ | dynamic pressure; $S$: wing area; $b$: wingspan; $\bar c$: mean aerodynamic chord | [Flying qualities overview and parameter estimation](notes/12-fq-overview.md), [Longitudinal stability testing](notes/13-longitudinal-stability.md) |
| $q$ | pitch rate (rad/s); $V$: true airspeed (ft/s) | [Longitudinal stability testing](notes/13-longitudinal-stability.md) |
| $q_c$ | impact pressure, $P_T - P_a$ | [Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md) |
| $q_c$ | impact pressure | [Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md) |
| $R$ | turn radius (ft) | [Energy methods and climb](notes/08-energy-methods.md), [Stall and turning flight](notes/09-stall-turn.md) |
| $RF$ | range factor (nm) | [Cruise performance](notes/07-cruise.md) |
| $S$ | wing reference area (ft²) | [Cruise performance](notes/07-cruise.md) |
| $S$ | wing area (ft²) | [Stall and turning flight](notes/09-stall-turn.md) |
| $S_a$ | air distance from liftoff to 50 ft (ft) | [Takeoff and landing](notes/10-takeoff-landing.md) |
| $S_g$ | ground roll distance (ft) | [Takeoff and landing](notes/10-takeoff-landing.md) |
| $SR$ | specific range (nm/lb) | [Cruise performance](notes/07-cruise.md) |
| $S_t$ | takeoff distance corrected to zero wind (ft) | [Takeoff and landing](notes/10-takeoff-landing.md) |
| $S_{tw}$ | takeoff distance measured with wind (ft) | [Takeoff and landing](notes/10-takeoff-landing.md) |
| $T$ | total length of the data record (s) | [Instrumentation and data acquisition](notes/02-instrumentation-daq.md) |
| $T_a$ | ambient (static) temperature | [Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md) |
| $T$, $D$, $L$ | thrust, drag and lift (lb), averaged over the roll | [Takeoff and landing](notes/10-takeoff-landing.md) |
| $T$, $P$, $\rho$ | ambient temperature (K or °R), pressure, density at altitude | [Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md) |
| $T_{SL}$, $P_{SL}$, $\rho_{SL}$ | sea-level standard values (listed below) | [Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md) |
| $T_{std}$ | standard-day temperature at that pressure altitude (absolute) | [Pitot-static calibration](notes/06-pitot-static.md) |
| $T_T$ | total temperature (K or °R) | [Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md) |
| $T_{test}$ | measured ambient temperature (absolute) | [Pitot-static calibration](notes/06-pitot-static.md) |
| $T_t$, $T_s$ | test and standard ambient temperature (absolute) | [Energy methods and climb](notes/08-energy-methods.md) |
| $u_y$, $u_{x_i}$ | uncertainties of $y$ and $x_i$ (same units as each) | [Data standardization and analysis](notes/11-standardization-analysis.md) |
| $V$ | true airspeed (ft/s) | [Cruise performance](notes/07-cruise.md), [Energy methods and climb](notes/08-energy-methods.md), [Stall and turning flight](notes/09-stall-turn.md) |
| $V_{50}$ | speed at the 50 ft point (ft/s) | [Takeoff and landing](notes/10-takeoff-landing.md) |
| $V_c$ | calibrated airspeed | [Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md) |
| $V_{CL_{max}}$ | calibrated airspeed at the moment $C_L$ is maximum during the stall run | [Stall and turning flight](notes/09-stall-turn.md) |
| $V_e$ | equivalent airspeed | [Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md), [Cruise performance](notes/07-cruise.md) |
| $V_i$, $V_{ic}$, $V_c$ | indicated, instrument-corrected and calibrated airspeed | [Pitot-static calibration](notes/06-pitot-static.md) |
| $V_{IW}$, $P_{IW}$ | velocity and power corrected to a standard weight and sea-level density ("IW" = independent of weight) | [Cruise performance](notes/07-cruise.md) |
| $V_S$ | stall speed (true airspeed, ft/s) | [Stall and turning flight](notes/09-stall-turn.md) |
| $V_{S,n}$, $V_{S,1g}$ | stall speed at load factor $n$ and at 1 g | [Stall and turning flight](notes/09-stall-turn.md) |
| $V_{SR}$ | 1-g reference stall speed (KCAS) | [Stall and turning flight](notes/09-stall-turn.md) |
| $V_T$ | true airspeed (ft/s) | [Energy methods and climb](notes/08-energy-methods.md) |
| $V_t$ | true airspeed (ft/s or kt) | [Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md) |
| $V_t$ | true airspeed; $U$: trim forward speed; $u$: change in forward speed from trim | [Flying qualities overview and parameter estimation](notes/12-fq-overview.md) |
| $V_{TO}$ | liftoff speed (ft/s) | [Takeoff and landing](notes/10-takeoff-landing.md) |
| $V_w$ | wind speed along the runway; sign depends on headwind or tailwind | [Takeoff and landing](notes/10-takeoff-landing.md) |
| $W$ | weight (lb) | [Cruise performance](notes/07-cruise.md), [Energy methods and climb](notes/08-energy-methods.md), [Stall and turning flight](notes/09-stall-turn.md), [Takeoff and landing](notes/10-takeoff-landing.md) |
| $W$ | test weight; $W_{std}$: chosen standard weight | [Cruise performance](notes/07-cruise.md) |
| $W/\delta$ | weight divided by pressure ratio (lb); fixes $C_L$ at a given Mach | [Cruise performance](notes/07-cruise.md) |
| $\dot W_f/(\delta\sqrt\theta)$ | corrected fuel flow | [Cruise performance](notes/07-cruise.md) |
| $W_t$, $W_s$ | test and standard weight (lb) | [Energy methods and climb](notes/08-energy-methods.md) |
| $x_i$ | the $i$-th measured input | [Data standardization and analysis](notes/11-standardization-analysis.md) |
| $x(t)$ | sensor output (e.g. indicated acceleration); dots are time derivatives | [Instrumentation and data acquisition](notes/02-instrumentation-daq.md) |
| $y$ | computed result | [Data standardization and analysis](notes/11-standardization-analysis.md) |
| $y(t)$ | true input the sensor is trying to follow | [Instrumentation and data acquisition](notes/02-instrumentation-daq.md) |
| $\alpha_{trim}$ | angle of attack for trimmed (zero pitching moment) flight | [Flying qualities overview and parameter estimation](notes/12-fq-overview.md) |
| $\beta$ | sideslip angle; $\alpha$: angle of attack | [Flying qualities overview and parameter estimation](notes/12-fq-overview.md) |
| $\delta$ | pressure ratio | [Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md) |
| $\delta$ | measured static pressure divided by $P_{SL}$ | [Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md) |
| $\delta$ | pressure ratio $P/P_{SL}$ | [Cruise performance](notes/07-cruise.md) |
| $\delta_a$, $\delta_e$, $\delta_r$ | aileron, elevator and rudder deflections | [Flying qualities overview and parameter estimation](notes/12-fq-overview.md) |
| $\Delta BHP$ | power difference, standard minus test (hp); 550 converts hp to ft·lb/s | [Energy methods and climb](notes/08-energy-methods.md) |
| $\delta_{e,trim}$ | elevator deflection for trim | [Flying qualities overview and parameter estimation](notes/12-fq-overview.md) |
| $\Delta H_{ic}$ | instrument correction from lab calibration | [Pitot-static calibration](notes/06-pitot-static.md) |
| $\Delta H_{pc}$ | position correction from flight test | [Pitot-static calibration](notes/06-pitot-static.md) |
| $\Delta M_{pc}$ | position correction to Mach | [Pitot-static calibration](notes/06-pitot-static.md) |
| $\Delta P_p$ | static position error, $P_s - P_a$ | [Pitot-static calibration](notes/06-pitot-static.md) |
| $\Delta t$ | time between samples, $1/f_s$ (s) | [Instrumentation and data acquisition](notes/02-instrumentation-daq.md) |
| $\Delta V_{ic}$, $\Delta V_{pc}$ | instrument and position corrections to airspeed | [Pitot-static calibration](notes/06-pitot-static.md) |
| $\Delta V_T/\Delta t$ | change in true airspeed over the timed band | [Energy methods and climb](notes/08-energy-methods.md) |
| $\eta$ | propeller efficiency | [Energy methods and climb](notes/08-energy-methods.md) |
| $\gamma$ | flight path angle, climb positive (here not the ratio of specific heats) | [Cruise performance](notes/07-cruise.md) |
| $\mu$ | rolling friction coefficient | [Takeoff and landing](notes/10-takeoff-landing.md) |
| $\omega$ | turn rate (rad/s) | [Energy methods and climb](notes/08-energy-methods.md), [Stall and turning flight](notes/09-stall-turn.md) |
| $\omega_d$ | damped natural frequency, the frequency of the observed oscillation (rad/s) | [Flying qualities overview and parameter estimation](notes/12-fq-overview.md) |
| $\omega_n$ | natural frequency (rad/s) | [Instrumentation and data acquisition](notes/02-instrumentation-daq.md) |
| $\omega_n$ | undamped natural frequency (rad/s) | [Flying qualities overview and parameter estimation](notes/12-fq-overview.md) |
| $\phi$ | bank angle | [Stall and turning flight](notes/09-stall-turn.md) |
| $\rho$ | ambient density | [Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md), [Pitot-static calibration](notes/06-pitot-static.md) |
| $\rho$ | air density (slug/ft³) | [Stall and turning flight](notes/09-stall-turn.md) |
| $\sigma$ | density ratio | [Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md) |
| $\sigma$ | density ratio $\rho/\rho_{SL}$ | [Cruise performance](notes/07-cruise.md) |
| $\theta$ | temperature ratio (dimensionless) | [Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md) |
| $\theta$ | temperature ratio $T/T_{SL}$ | [Cruise performance](notes/07-cruise.md) |
| $\zeta$ | damping ratio (dimensionless) | [Instrumentation and data acquisition](notes/02-instrumentation-daq.md), [Flying qualities overview and parameter estimation](notes/12-fq-overview.md) |
