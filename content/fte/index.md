# AE 4803 Intro to Flight Test Engineering

Spring 2026 · Georgia Tech · Mr. Chris Maston (MTSI) and Dr. Jonathan Rogers · prerequisite AE 3330, co-requisite AE 4531

Course objectives, condensed from the syllabus: explain why flight test matters across the aircraft life cycle; plan a test (safety, data, instrumentation, airworthiness); plan a test point, collect and analyze data, report and recommend; use performance FTTs (pitot-static, TOLD, climb, cruise, turn, stall, energy); understand FQ and HQ testing; apply teamwork, reporting and presentation skills; discuss ethics and safety.

```mermaid
flowchart LR
  subgraph Foundations
    A["What FT is for"] --> B["Instrumentation, DAQ"]
    B --> C["Planning and safety"]
    C --> D["Test conduct"]
  end
  subgraph Performance
    E["Atmosphere, airspeeds"] --> F["Pitot-static"]
    F --> G["Cruise"]
    F --> H["Energy methods"]
    F --> I["Stall and turns"]
    F --> J["Takeoff, landing"]
  end
  subgraph Analysis
    K["Standardization,<br/>uncertainty"]
  end
  subgraph FQHQ["Flying and handling qualities"]
    L["FQ overview,<br/>parameter estimation"] --> M["Longitudinal"]
    L --> N["Lat-dir, HQ"]
  end
  D --> E
  G --> K
  H --> K
  K --> L
```

## Topics

1. [What flight test is for](notes/01-overview.md)
2. [Instrumentation and data acquisition](notes/02-instrumentation-daq.md)
3. [Test planning and safety](notes/03-test-planning-safety.md)
4. [Test conduct: cards, comms, control](notes/04-test-conduct.md)
5. [Standard atmosphere and airspeeds](notes/05-atmosphere-airspeed.md)
6. [Pitot-static calibration](notes/06-pitot-static.md)
7. [Cruise performance](notes/07-cruise.md)
8. [Energy methods and climb](notes/08-energy-methods.md)
9. [Stall and turning flight](notes/09-stall-turn.md)
10. [Takeoff and landing](notes/10-takeoff-landing.md) (stub)
11. [Data standardization and analysis](notes/11-standardization-analysis.md)
12. [Flying qualities overview and parameter estimation](notes/12-fq-overview.md)
13. [Longitudinal stability testing](notes/13-longitudinal-stability.md)
14. [Lateral-directional and handling qualities](notes/14-latdir-hq.md) (stub)

## Review

- [Formula sheet](formulas.md) · [Key concepts](concepts.md) · [Flashcards](flashcards.md)
- Practice: [Set 1](problems/ps1-air-data.md) · [Set 2](problems/ps2-performance.md)
- [Sources and textbook map](sources.md)

## Graded work (syllabus)

Attendance/quiz 150 · seven project sets 1050 · midterm 300 · final 500 · total 2000. Projects: intro research paper, test aircraft paper, test card assignment, data analysis I and II, flight reports, FQ report (sim lab), HQ report (sim lab).
