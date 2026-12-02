# Sources and textbook map

## Textbooks

- **Gregory, J. W. and Liu, T.**, *Introduction to Flight Testing* (Aerospace Series), Wiley, 2021. Highly recommended text for the course.
- **Mondt, M.**, *The Tao of Flight Test: Principles to Live By* (required; not in the course folder).
- **Tyson, P.**, *Flight Test: The Discipline* (required; not in the course folder).

> [!WARN]
> Textbook and reference-library PDFs stay in the local course folder. They are copyrighted (or distribution-limited) and must not be committed to this repository.

### Where each topic lives

| Topic page | Lecture(s) | Gregory & Liu |
|---|---|---|
| [What FT is for](notes/01-overview.md) | 0.0, 1.0, 1.1 | ch. 1 Introduction (XS-1 case study, types of flight testing) |
| [Instrumentation and DAQ](notes/02-instrumentation-daq.md) | 1.4, 1.5 | ch. 3 Instrumentation; ch. 4 Data acquisition and analysis |
| [Planning and safety](notes/03-test-planning-safety.md) | 2.0, 2.5 | ch. 6 Flight test planning (process, risk management) |
| [Test conduct](notes/04-test-conduct.md) | 2.1–2.4, 2.4.0, 3.01 | ch. 6 (weather, weight and balance, preflight) |
| [Atmosphere and airspeeds](notes/05-atmosphere-airspeed.md) | 4.0 | ch. 2 Standard atmosphere; ch. 8.1 airspeed theory |
| [Pitot-static](notes/06-pitot-static.md) | 4.0, 4.11, 4.12 | ch. 8 Airspeed calibration |
| [Cruise](notes/07-cruise.md) | 4.3 Cruise, 4.31 Propulsion | ch. 7 Drag polar in level flight (PIW–VIW, engine and propeller performance) |
| [Energy methods](notes/08-energy-methods.md) | 4.4, 4.5 | ch. 9 Climb performance and level acceleration |
| [Stall and turns](notes/09-stall-turn.md) | 4.X | ch. 12 Stall speed; ch. 13 Turning flight |
| [Takeoff and landing](notes/10-takeoff-landing.md) | — | ch. 11 Takeoff and landing |
| [Standardization and analysis](notes/11-standardization-analysis.md) | 5.1, 5.2, 5.3 | ch. 4; ch. 5 Uncertainty analysis |
| [FQ overview](notes/12-fq-overview.md) | 7.0, 7.1 | ch. 14–15 intros |
| [Longitudinal stability](notes/13-longitudinal-stability.md) | 7.2 | ch. 14 Longitudinal stability |
| [Lat-dir and HQ](notes/14-latdir-hq.md) | (not in folder) | ch. 15 Lateral-directional stability |

Gregory & Liu ch. 10 (glide speed and distance) and ch. 16 (UAV flight testing) have no matching course page yet.

[TODO: lecture 4.3 Mass Properties and 4.31 Propulsion are not yet summarized]

## Reference library (course folder)

Most useful for this archive:

| File | Use |
|---|---|
| PerfEqsF3.pdf, FQEqsF3.pdf | course formula sheets (basis of the formula sheet here) |
| Pitot Statics Summary Cluebag | atmosphere and air data equations with equation numbers |
| Aircraft Sign Conventions.pdf | flight-test sign conventions (scanned) |
| Aircraft Perf Cheater.pdf, Aircraft Dynamics Cheater.pptx | quick-reference sheets |
| Cruise Performance Theory, Thrust and Power Curves | cruise background |
| Energy_Maneuverability_Boyd | original E-M theory |
| FQ 606P Supplemental Material for Unaug Trim and Stab | longitudinal stability background |
| USNTPS FTM 103 (fixed-wing performance), FTM 108 (fixed-wing stability and control) | Navy TPS flight test manuals |
| 412th TW Test Plan Author's Guide; AFFTC-TIH-09-01 Author's Guide | writing test plans and reports |
| PF 705B Data Reduction Handbook; TM 604B Prob and Stats | data reduction and statistics |
| MIL-STD-3013, MIL-HDBK-516C, MIL-HDBK-1763 | performance, airworthiness, stores certification criteria |
| f factor Chart | compressibility correction |

## Course assignments and data

FTE Assignments 1–5 (research paper, test card design, performance data analysis), S26 Test Plan Final, flight data (`AE4803 Violent Hammer Flight Data.csv`), FQ and HQ simulator lab guides, Assignment 6 FQ report (`AE4803_A6_FQ_Report.tex`, `AE4803_A6_FQ_Analysis.m`, figures), Assignment 7 HQ report.

[TODO: fold the Assignment 6 FQ simulator results and the test plan's C-172X objectives into the FQ pages]
