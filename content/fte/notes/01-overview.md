# What flight test is for

Flight test is the last step of a development effort: it puts the system in real operating conditions to show whether it was built right and does what it is supposed to, before anyone depends on it in a life-or-death situation.


## Key terms

Requirement / specification :: a documented statement of what the system must do or how well it must do it. Tests are judged against these.
Developmental test (DT) :: testing by the developer to find out whether the design works and to reduce technical risk.
Operational test (OT) :: testing by (or for) the user, in realistic conditions, to find out whether the system does the mission it was bought for.
Effectiveness / suitability :: whether the system does the job (effective) and whether it can be operated, maintained and supported in service (suitable).
Flight envelope :: the range of speeds, altitudes, load factors and configurations the aircraft is cleared to fly in. Envelope expansion is testing to extend it.
Verification / validation (V&V) :: verification checks that the system meets its written specifications; validation checks that it meets the user's real need.
SIL / HITL :: system integration lab and hardware-in-the-loop testing: ground rigs where real hardware or software runs against a simulation.
Build-up :: ordering test points from low risk to high risk so each step is predicted from the one before.
Uncertainty :: the range within which the true value of a measured or computed quantity is expected to lie.
Model fidelity :: how closely a model or simulation matches real behavior.

## Questions a flight test answers:

- Does it meet requirements and specifications?
- Is it **effective** (does the job) and **suitable** (can be operated, maintained, supported)?
- Is it safe?
- Data to inform a decision, reduce development risk, or validate a model.
- Can it be done at all (demonstration)?

Flight test is expensive, slow and inherently risky. It is justified because someone has to own and accept the risk, and acceptance needs a "graduation event". In many programs it is required (DoD operational test; developmental test for risk reduction per AFI 99-103).

> [!KEY]
> Recurring question in the course: **do you know your uncertainty?** Every result is only as good as its measurement uncertainty and the fidelity of the model it validates.

## The flight test engineer (FTE)

A multi-disciplinary engineer who acts as test/project manager, scheduler, system expert, logistics coordinator, aircrew member and liaison, flight planner and briefer.

Useful background: mechanical/aero/fluids/GNC/structures/avionics, data analysis, design of experiments and statistics, flight experience (planning, communication, situational awareness), aircraft and systems knowledge.

### Team roles

| Role | Responsibility |
|---|---|
| Test pilot | Executes the mission; pilot in command; helps FTEs plan for safety and effectiveness |
| Test director | All engineering and support aspects; final authority in the control room |
| Test conductor | Primary communicator with the pilot; paces the cards; makes go/no-go calls |
| Instrumentation / data engineer | Sensors, recording, telemetry, data quality |
| Project and discipline engineers | Technical adequacy of each test area |
| Crew chief, maintenance | Aircraft readiness and configuration |

Formal training: USAF and USN Test Pilot Schools, EPNER (France), ETPS (UK), NTPS and ITPS (civil), plus SFTE and SETP professional courses.

## Types of flight test

```mermaid
flowchart TB
  FT["Flight test"] --> DT["Developmental test (DT)<br/>does it work?"]
  FT --> OT["Operational test (OT)<br/>does it do what we need?"]
  FT --> O["Other<br/>tech demos, data collection, R&D"]
  DT --> P["Performance"]
  DT --> FQ["Flying and handling qualities"]
  DT --> EE["Envelope expansion,<br/>failure modes"]
  DT --> SY["Systems: avionics, EW,<br/>weapons, human factors, cyber"]
  OT --> EF["Effectiveness and suitability"]
  OT --> LF["Live fire, survivability"]
```

## Verification and validation

Flight test closes the right side of the systems engineering "V".

| | Verification | Validation |
|---|---|---|
| Question | Does it work? | Does it do what *we* need? |
| Checks against | specifications, plans | concept of employment, user requirements |

V&V methods, roughly cheapest to most expensive: analysis, simulation, inspection, bench/component/lab testing (SIL, HITL), demonstration, integrated system testing, ground test, flight test.

The required level of V&V depends on who owns the technical and operational risk and what evidence they need to accept it. This ties back to uncertainty and model fidelity.

## Test approach and the build-up principle

- **Build-up**: start with basic functionality and low risk, step toward the threat-representative or envelope-edge conditions. Reduces risk and cost.
- Balance of **technical performance, schedule and cost**.
- Get the test team into early design: data needs, range needs and test design all drive the airframe and schedule.
- Plan time, money and resources for testing early; identify long-lead and government-furnished items; start spectrum, range and security coordination early.
- Have a data plan early, and keep **time synchronization** across all data sources.
