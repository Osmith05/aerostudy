# Propulsion

Self-study review built on Hill & Peterson, *Mechanics and Thermodynamics of Propulsion*, 2nd ed. (Addison-Wesley, 1992), chapters 2, 5, 10, 11 and 13.

As in the Aerodynamics course, each core equation is written up as:

Equation :: the result, with Hill & Peterson's equation number where it was checked against the chapter.
Assumes :: the conditions it needs.
Means :: what it says physically.
Apply :: how to use it, with typical numbers and common mistakes.

## How the subject fits together

Every propulsion device does the same two things: it adds energy to a fluid stream (combustion, electric heating, electromagnetic acceleration) and turns it into backward momentum. The thrust equation turns momentum into force; efficiencies say how well each step is done.

```mermaid
flowchart LR
  subgraph Foundations["Ch. 2 foundations"]
    CV["control-volume<br/>mass, momentum,<br/>energy, entropy"] --> GAS["perfect gas,<br/>isentropic relations,<br/>mixtures"]
    GAS --> COMB["combustion:<br/>heating value,<br/>flame temperature,<br/>equilibrium"]
  end
  subgraph Air["Ch. 5 airbreathing"]
    TH["thrust equation,<br/>η_p, η_th, η_o, TSFC"] --> RJ["ramjet"]
    TH --> TJ["turbojet"]
    TJ --> TF["turbofan,<br/>turboprop"]
    TF --> PERF["engine maps,<br/>corrected parameters"]
  end
  subgraph Rock["Ch. 10, 11, 13 rockets"]
    RV["rocket equation,<br/>I_sp, staging"] --> MIS["orbits,<br/>electric propulsion"]
    TC["thrust chamber:<br/>c*, C_F, nozzles"] --> HT["heat transfer,<br/>cooling"]
    TC --> TP["turbopumps"]
  end
  CV --> TH
  CV --> RV
  COMB --> TC
  COMB --> TJ
```

## Topics

1. [Control-volume laws for fluid streams](notes/01-control-volume.md) (2.2)
2. [Thermodynamics of gases and mixtures](notes/02-gas-thermo.md) (2.3)
3. [Combustion thermochemistry and equilibrium](notes/03-combustion.md) (2.4)
4. [Thrust, efficiencies and range](notes/04-thrust-efficiency.md) (5.1–5.2)
5. [The ramjet](notes/05-ramjet.md) (5.3)
6. [Turbojet cycle analysis](notes/06-turbojet.md) (5.4)
7. [Turbofan, turboprop and turboshaft](notes/07-turbofan-turboprop.md) (5.5–5.6)
8. [Engine performance and corrected parameters](notes/08-engine-performance.md) (5.7)
9. [Rocket vehicle performance and staging](notes/09-rocket-vehicles.md) (10.1–10.4)
10. [Electric propulsion and space missions](notes/10-space-missions.md) (10.5–10.6)
11. [Rocket thrust chambers and nozzles](notes/11-thrust-chambers.md) (11.1–11.3)
12. [Rocket heat transfer and cooling](notes/12-rocket-heat-transfer.md) (11.4–11.5)
13. [Turbomachinery for liquid rockets](notes/13-turbopumps.md) (13.1–13.4)

## Review

- [Which equation applies?](equation-map.md)
- [Formula sheet](formulas.md) · [Key concepts](concepts.md) · [Flashcards](flashcards.md)
- Practice: [Set 1: airbreathing engines](problems/ps1-airbreathing.md) · [Set 2: rockets](problems/ps2-rockets.md)
- [Sources and chapter map](sources.md)

## Chapters not in the folder

Chapters 1, 3–4, 6–9 and 12 (introduction, 1D gas dynamics and heat transfer, inlets and nozzles, combustors, compressors and turbines, chemical rocket propellants) are not in the folder. Where a page needs material from them (for example isentropic nozzle flow, which the book covers in ch. 3), it points to the [Aerodynamics course](#/c/aero/nozzles) instead.

## Links to the other courses

- Nozzle flow, A/A*, shocks: [Aero: nozzles](#/c/aero/nozzles), [Aero: normal shocks](#/c/aero/normal-shocks).
- Cruise performance, TSFC and Breguet range in flight test: [FTE: cruise](#/c/fte/cruise).
