# Sources and chapter map

## Textbook

**Hill, P. G. and Peterson, C. R.**, *Mechanics and Thermodynamics of Propulsion*, 2nd ed., Addison-Wesley, 1992. Chapters 2, 5, 10, 11 and 13, from the local folder `Career/Textbooks/Propulsion Chapters`.

> [!WARN]
> The chapter PDFs stay local. They are copyrighted and must not be committed to this repository (`.gitignore` blocks PDFs).

The PDFs are scans with OCR text, so some equations extracted poorly. Pages carry a `[TODO: ...]` wherever an equation could not be read cleanly and was re-derived or reconstructed; equation numbers are given only where the number itself was readable.

## Chapter map

| Ch. | Hill & Peterson title | Pages here | Key equations |
|---|---|---|---|
| 2 | Mechanics and Thermodynamics of Fluid Flow | [01](notes/01-control-volume.md), [02](notes/02-gas-thermo.md), [03](notes/03-combustion.md) | (2.2), (2.4), (2.5)–(2.12), (2.13)–(2.26), (2.27)–(2.46) |
| 5 | Thermodynamics of Aircraft Jet Engines | [04](notes/04-thrust-efficiency.md)–[08](notes/08-engine-performance.md) | (5.6)–(5.22), (5.23)–(5.34), (5.35)–(5.45), (5.46)–(5.54), (5.55)–(5.65); Table 5.1 |
| 10 | Performance of Rocket Vehicles | [09](notes/09-rocket-vehicles.md), [10](notes/10-space-missions.md) | (10.4)–(10.13), (10.19)–(10.38), (10.39)–(10.45), (10.46)–(10.66) |
| 11 | Chemical Rocket Thrust Chambers | [11](notes/11-thrust-chambers.md), [12](notes/12-rocket-heat-transfer.md) | (11.2)–(11.14), (11.27)–(11.43); Tables 11.1, 11.4 |
| 13 | Turbomachinery for Liquid-Propellant Rockets | [13](notes/13-turbopumps.md) | (13.1)–(13.17) |

Not in the folder: ch. 1 (introduction), 3 (one-dimensional gas dynamics), 4 (boundary layers and heat transfer), 6 (inlets and nozzles), 7 (combustors), 8–9 (axial and centrifugal compressors), 12 (chemical rocket propellants). Gas-dynamics background is linked to the [Aerodynamics course](#/c/aero) instead.

## Generated content

- Plots in `content/prop/img/` come from `scripts/make_prop_plots.py`.
- Worked numbers use `scripts/propulsion.py`: ideal ramjet, the book's section 5.4 turbojet procedure with Table 5.1 assumptions, rocket equation and staging, ideal $u_e$, $c^*$, $C_F$, orbit relations.
- The turbojet curves assume a burner stagnation-pressure ratio of 1 because Table 5.1 does not list one; magnitudes agree with the book's Fig. 5.19 (about 0.9 kN·s/kg and 0.02–0.03 kg/(kN·s) for sea-level static).
