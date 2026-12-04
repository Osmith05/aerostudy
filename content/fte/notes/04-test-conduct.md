---
status: draft
sources: Lectures 2.1 Day in the Life, 2.2 Test Conduct 1 Communications, 2.3 Test Conduct 2 Test Control, 2.4 Test Conduct 3 Flying, 2.4.0 Test Reporting, 3.01 Prep for Flight; flight_test_card_example.png; C172X Example Demo Msn Card
---

# Test conduct: cards, comms, control

Clear duties, standard terminology and defined lines of control are what make a test mission safe and efficient. Terms here follow Air Force and Navy test practice; other organizations vary in detail, but the point is a disciplined method.


## Key terms

Control room :: the ground station where engineers watch real-time telemetry and talk to the aircrew.
PIC :: pilot in command, the pilot legally responsible for the aircraft.
TC :: test conductor (see the roles table).
Initial conditions :: the airspeed, altitude and configuration the aircraft must be stabilized at before a maneuver starts.
Data band :: the tolerance on test conditions (e.g. ±5 kt) within which the data point counts.
Terminate criteria :: pre-set limits (airspeed, g, angle of attack) at which the maneuver is stopped.
EPs :: emergency procedures.
VMC :: visual meteorological conditions: weather good enough to fly by visual reference.
MOA :: military operations area, a block of special-use airspace.
TOLD :: takeoff and landing data (speeds and distances for the day's weight and weather).
NOTAM :: notice to air missions: published temporary changes or hazards (closed runways, airspace restrictions).
Deficiency :: a shortcoming of the system found during test that should be fixed or accepted by the program.

## Test control modes

| Mode | Used for |
|---|---|
| Control (control room directs the test) | higher-risk missions |
| Monitoring (control room watches, aircrew run the cards) | lower-risk missions |

## Who does what

| Role | Key authority / duties |
|---|---|
| Test pilot (PIC) | safe operation; reviews points for safety and practicality; can terminate for any safety reason; leads brief and debrief; writes post-mission report |
| Test director | engineering and support aspects; can terminate a point or mission for technical or safety reasons; clears repeats and pre-defined card branches; final authority in the control room |
| Test conductor | primary voice to the pilot; paces cards and minimizes dead time; go/no-go and terminate calls from real-time data; briefs the mission |
| Test (discipline) engineer | technical adequacy; chooses control-room parameters; sets up cards; monitors data and recommends to the TC |

On small teams one person may hold several roles.

## Standard calls

```mermaid
sequenceDiagram
  participant TC as Test conductor
  participant PF as Pilot flying
  TC->>PF: Brief the card, "Questions?", cleared to initial conditions
  PF->>TC: On conditions (airspeed, altitude, configuration)
  TC->>PF: Data on, cleared to maneuver
  PF->>TC: (flies the FTT)
  TC->>PF: Recover, data off, maneuver complete
  TC->>PF: Card/point complete, brief setup for next point
```

| Call | Meaning | Who |
|---|---|---|
| "Maneuver complete" / "Test point complete" | normal end of a point | TC |
| "Terminate" + reason | stop the maneuver now; approaching a limit (airspeed, g, etc.) | anyone |
| "Knock it off" + reason | stop all test activity; safety | anyone |
| "Abort, abort, abort" | highest urgency; stop and recover | anyone |
| "Standby" | hold; clarification needed | anyone |

[TODO: check the exact hierarchy the course uses for terminate vs knock-it-off vs abort]

A fixed procedure means everyone knows what comes next; an unexpected call (or a missing one) is itself a warning.

## Test cards

Purpose: mission direction (normal procedures and EPs), data-quality checks, backup hand-held data, and flight reconstruction (record times).

> [!WARN]
> If it is not on the card, do not do it in flight. In-flight good ideas are rarely good or safe; branches must be pre-approved.

Each card has:

- event description (check climb, trim shot, level accel …)
- test-point conditions (airspeed/Mach, altitude, configuration)
- FTT and data tolerances (data band)
- labeled data-recording blocks
- management: planned and actual event time, elapsed time and fuel timelines, priorities
- header info: date, crew, tail number, configuration, comm frequencies, aircraft limits

Sequence cards for **safety** (build-up) first, then **efficiency** (energy, airspace and fuel management). A mission summary card works like a table of contents.

Card size fits the cockpit: kneeboard for small aircraft, notebook for large.

Inflight card brief order: event description → test conditions → configuration (challenge and response) → FTT → data → limits and terminate criteria.

## Mission preparation

- **Sources**: academics (theory), FTT classroom (how to fly the point, entry and tolerances), flight manual (limits, normal and emergency procedures), test plan (matrix, data reduction), historical reports.
- **Flight planning**: airspace and test conditions (day VMC), special-use airspace and MOAs, range user guides and briefings.
- **Aircraft**: TOLD, weight and balance, precomputations (takeoff, stall, cruise weights), limits, EPs and recovery procedures.
- **Weather and NOTAMs**: forecast and winds aloft (fly cruise and level-accel legs crosswind or reciprocal headings), turbulence and temperature effects on data quality; update predictions.

Readiness gates: TRR (test readiness review), T-1 brief, step brief.

## Reporting

Purpose: support program decisions (deficiencies, utility, safety of flight), independent evaluation, documentation, data for flight manuals and technical orders, regulatory compliance, model validation.

Process: **plan** → **collect** (FTTs) → **analyze** → **evaluate** (mission suitability, opinion backed by data or experience) → **communicate**.

| Report | Length | Use |
|---|---|---|
| Quick look (QLR) | short | after each flight: what was flown, initial evaluation, draft conclusions |
| Interim | medium | a test segment (e.g. all climb data) |
| Deficiency report (DR) | short | one deficiency |
| Comprehensive / final | long | the program |

QLR content: flight facts and summary ("executed 3/7 points"), configuration or profile changes, limitations, then results in order of flight with tables and plots, referenced to the test plan. Saying the data is insufficient, or "does not suggest" the aircraft meets predictions, is acceptable and expected.

[TODO: deficiency report categories and format from lecture 2.4.0]
