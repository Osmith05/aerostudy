---
status: draft
sources: Hill & Peterson 2e, 2.4 (Eqs. 2.27–2.46)
---

# Combustion thermochemistry and equilibrium

Combustion is where the energy of an airbreathing engine or chemical rocket comes from. Two questions: how much heat does a reaction release, and what is the product composition and temperature?

## Heat of reaction and heating value

General reaction (2.27):

$$
\alpha A + \beta B + \cdots \rightarrow \mu M + \nu N + \cdots
$$

At constant pressure and temperature, the heat interaction is the enthalpy change:

$$
Q_r = H_{products} - H_{reactants} \qquad (2.28)
$$

Using standard heats of formation $Q_f$ (enthalpy to form 1 mol of a compound from elements in their standard states at the reference temperature):

$$
\Delta H_{RP_r} = \sum(n_jQ_{fj})_{products} - \sum(n_iQ_{fi})_{reactants} \qquad (2.32)
$$

Assumes :: Reactants and products at the same reference temperature $T_r$ (usually 298.15 K) and pressure.
Means :: Exothermic reactions have $\Delta H_{RP} < 0$: products hold less chemical enthalpy than reactants.
Apply :: **Heating value** $Q_R$ = energy released per unit mass of fuel when products are cooled back to the reference temperature. Jet fuel and gasoline: $Q_R \approx 43$–45 MJ/kg (the book's cycle calculations use 45 MJ/kg). Lower heating value (water as vapor) is used for engines because exhaust water does not condense.

## Adiabatic flame temperature

If the combustion is adiabatic and steady, the products' enthalpy equals the reactants' enthalpy:

$$
\sum(n_i\,h_i)_{reactants}(T_{in}) = \sum(n_j\,h_j)_{products}(T_{ad})
$$

Assumes :: No heat loss, no work, complete reaction or a specified (equilibrium) composition.
Means :: All released chemical energy goes into heating the products. Highest at roughly stoichiometric mixture.
Apply :: Iterate: guess $T_{ad}$, compute product enthalpy from tables, adjust. With dissociation, the composition also depends on $T$, so composition and temperature are solved together.

Fuel-air ratio and stoichiometry: $f = \dot m_f/\dot m_a$. For hydrocarbons, stoichiometric $f \approx 0.067$; gas turbines run far leaner overall ($f \approx 0.02$–0.03) because turbine inlet temperature is limited by materials.

## Dissociation and chemical equilibrium

At high temperature, products such as CO₂ and H₂O partly dissociate into CO, H₂, O, H, OH (2.34). Dissociation absorbs energy, so the flame temperature is lower than for complete combustion.

For $\alpha A + \beta B \rightleftharpoons \mu M + \nu N$ in equilibrium (ideal gases):

$$
K_p(T) = \frac{p_M^\mu\,p_N^\nu}{p_A^\alpha\,p_B^\beta} \qquad (2.37)
$$

$$
K_n = \frac{X_M^\mu X_N^\nu}{X_A^\alpha X_B^\beta} = p_m^{\alpha + \beta - \mu - \nu}K_p \qquad (2.38),\ (2.39)
$$

Assumes :: Chemical equilibrium (reaction fast compared with flow time); ideal-gas mixture.
Means :: $K_p$ depends only on temperature and is tabulated. Composition depends on both $T$ and mixture pressure through $K_n$.
Apply :: If moles of products exceed moles of reactants ($\mu + \nu > \alpha + \beta$), **raising pressure suppresses dissociation**. That is one reason high chamber pressure improves rocket performance.

### Solving for equilibrium composition

Example in the book (2.40): H₂–O₂ with six products (H₂O, O₂, H₂, O, H, OH). Unknowns: six mole numbers. Equations:

| Equation type | Count |
|---|---|
| Atom balance (H, O) | 2 (2.41), (2.42) |
| Equilibrium constants for independent reactions | 4 (2.43)–(2.46) |

Solve the nonlinear system at a given $T$ and $p$; then iterate on $T$ with the energy balance for the adiabatic flame temperature. Done in practice with codes such as NASA CEA.

## Frozen vs equilibrium nozzle flow

In a rocket nozzle the gas cools quickly:

| Model | Assumption | Effect |
|---|---|---|
| Shifting equilibrium | composition re-equilibrates instantly as $T$ drops; recombination releases energy | upper bound on $u_e$ |
| Frozen | composition fixed at chamber values | lower bound on $u_e$ |

Real nozzles fall between. [TODO: Hill & Peterson ch. 12 (not in folder) treats this in detail; confirm terminology]
