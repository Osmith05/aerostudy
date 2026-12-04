# Test planning and safety


## Key terms

Test card :: a one-page, step-by-step procedure for a block of test points, used in the cockpit and control room during the flight.
Test point :: one specific set of conditions (altitude, speed, configuration, maneuver) at which data are taken.
Flight test technique (FTT) :: a standard maneuver or procedure used to collect a particular kind of data (e.g. level acceleration, steady heading sideslip).
Configuration :: the aircraft's physical setup: flaps, gear, stores, software load, c.g.
Conformity :: confirmation that the test article is built and configured as the documents say.
Safety of flight :: the engineering clearance that the aircraft is safe to fly in the test configuration.
Exit criteria :: conditions that must be met to call a test phase complete.
Mishap :: an unplanned event causing injury, death or damage.
Go/no-go :: the decision whether to continue to the next test point, based on criteria set before the flight.

## Test implementation process

```mermaid
flowchart LR
  RFT["Request for test<br/>(customer)"] --> TC["Test concept"]
  TC --> TP["Test plan"]
  TP --> TRB["Technical / test<br/>review board"]
  TP --> SRB["Safety<br/>review board"]
  TRB --> CARDS["Test cards"]
  SRB --> CARDS
  CARDS --> FLY["Execute"]
  FLY --> RPT["Report"]
  RPT -. "lessons, new requirements" .-> RFT
```

Inputs to a test definition come from systems engineering (requirements), integration engineering, regulatory and program management, configuration and conformity, operations, pre-conditions and build-up, hazard identification and mitigation, and instrumentation.

## Requirements drive the test

Start from the user requirement or concept of employment and flow down: platform mission requirement → mission-system requirement → subsystem requirement → mode requirement. That chain sets the mission scenarios, the data requirements, the number of runs, and the statistical significance needed.

| Level | Example (radar mode) |
|---|---|
| General test objective (GTO) | Can the mode perform mission set XYZ in an operational environment? |
| Specific test objective (STO) | Does the mode operate in its three primary states and hand off the data the mission needs? |
| Measure of performance (MOP) | Detection in environments I, II, III; track duration vs velocity and range |

> [!KEY]
> Every test objective should trace to a requirement, and every test point should trace to an objective.

## Documents and boards

**Request for test (RFT)**: low-burden way to start cross-functional work early. Contains references, reason for test, purpose/objective and description of the system under test, article configuration, special equipment, test conditions and prerequisites, regulatory requirements, known hazards and limitations, measurement and data deliverables.

**Test plan**: defines a test or block of tests with objectives and justification, communicates it to everyone involved, records their concurrence, and serves as the engineering record. Minimum content:

- type (ground/flight), status (draft/released), approvals, aircraft or rig
- test procedure definition and FTT comments
- regulations and requirements (verification method), pass/fail criteria
- configuration table, parameter list (data and FTI)
- test objectives and references, special equipment and facilities
- risk assessment level, risk reduction methods, revision history

**Technical / test review board (TRB)**: assesses readiness and declares when testing can start. Covers engineering, logistics and support (task definition, safety-of-flight status, conformity, restrictions, work orders, parts, instrumentation, personnel and facilities, security, exit criteria, deliverables). Scope: technical adequacy and approach.

**Safety review board (SRB)**: formal review for all integrated aircraft testing. Covers test plan and rationale, system description, limitations, predicted results ("how have you reduced flight risk?"), risk assessment, action items. Scope: safety.

## System safety vocabulary

Hazard :: Any real or potential condition that can cause a mishap; a precursor state to a mishap.
Mishap probability :: Chance of the mishap occurring, assessed with mitigations applied.
Mishap severity :: Most reasonable credible consequence, with mitigations applied.
Risk :: Possibility of a mishap expressed as a combination of severity and probability.
Test-unique hazard :: Hazard not associated with normal operation, or one whose probability or severity is raised by the test itself.

Example: a bird strike is a normal-ops hazard; a bird strike during extended low-altitude terrain-following test is test-unique. Loss of control on a proven system is normal; loss of control with new flight-control software is test-unique.

Identify the hazard at the **earliest recognizable condition** that requires deviating from normal operations to prevent the mishap. If nothing can be done between recognition and the mishap (dropped object, mid-air), hazard and mishap are the same event.

## Eliminating or controlling hazards

Order of precedence:

1. Redesign the test to eliminate the hazard or reduce its probability or severity.
2. Add safety devices (spin chute, cutoff switch).
3. Add caution and warning devices.
4. Develop safety procedures and training.

Documentation:

- **General minimizing considerations (GMCs)**: "will/shall" procedures that apply across the test (who does what, when, how often), plus informational remarks.
- **Test hazard analysis (THA)** per test-unique hazard:

| THA field | Content |
|---|---|
| Hazard | the condition |
| Cause(s) | anything that leads to the hazard; numbered |
| Effect | most severe credible mishap, one category only |
| Minimizing procedures | break the chain cause → hazard; "will/shall"; reference a cause by number |
| Corrective actions | break the chain hazard → mishap; reduce severity once the hazard occurs |
| Severity / probability / risk | assessed after mitigation |

## Risk assessment

| Severity | Cat | Consequence (examples) |
|---|---|---|
| Catastrophic | I | death, system loss, damage > \$1M (Class A) |
| Critical | II | severe injury, major damage \$200k–\$1M (Class B) |
| Marginal | III | minor injury with lost work days, damage \$10k–\$200k (Class C) |
| Negligible | IV | no lost work days, damage < \$10k |

Probability levels: very likely, likely, less likely, unlikely, very unlikely (with mitigations, using engineering judgment and experience).

| Overall risk | Meaning |
|---|---|
| High | significant risk even after all precautions |
| Medium | more risk than normal ops; more than routine supervision |
| Low | no greater risk than normal operations; routine supervision |
| Negligible (sub-category of low) | normal, routine, operationally representative |

Risk is inherent in flight test. The goal is not zero risk but risk that is identified, managed, independently assessed, communicated to leadership, and approved at the matching level.
