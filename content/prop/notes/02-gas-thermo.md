---
status: draft
sources: Hill & Peterson 2e, 2.3 (Eqs. 2.12–2.26)
---

# Thermodynamics of gases and mixtures

## Perfect gas

$$
pv = RT \;\;(2.13),\qquad R = \frac{\mathcal R}{\mathcal M} \;\;(2.14),\qquad \mathcal R = 8314\ \text{J/(kmol·K)}
$$

$$
c_v = \frac{de}{dT},\quad c_p = \frac{dh}{dT} \;\;(2.15),\qquad c_p = c_v + R \;\;(2.16),\qquad \gamma = \frac{c_p}{c_v}
$$

Assumes :: Molecules far apart (negligible intermolecular forces); $e$ and $h$ depend on $T$ only.
Means :: Gas constant depends only on molecular weight. Low molecular weight → large $R$ → large exhaust velocity for the same temperature (central to rocket performance).
Apply :: Air: $\mathcal M = 28.97$, $R = 287$ J/(kg·K). Rocket exhaust: $\mathcal M$ of 10–30; LOX/LH₂ products ~13.

Typical $\gamma$: cold air 1.40; compressor gas ~1.37; turbine/nozzle gas 1.33–1.35; rocket combustion products 1.15–1.25 (more complex molecules, vibrational modes active at high temperature).

## Entropy and isentropic relations

$$
ds = c_p\frac{dT}{T} - R\frac{dp}{p} \qquad (2.17)
$$

Constant specific heats, isentropic ($ds = 0$):

$$
\frac{p_2}{p_1} = \left(\frac{T_2}{T_1}\right)^{\gamma/(\gamma-1)} \;\;(2.19),\qquad
\frac{\rho_2}{\rho_1} = \left(\frac{T_2}{T_1}\right)^{1/(\gamma-1)} \;\;(2.20),\qquad
\frac{p_2}{p_1} = \left(\frac{\rho_2}{\rho_1}\right)^\gamma \;\;(2.21)
$$

Assumes :: Perfect gas, constant $c_p$, reversible adiabatic.
Means :: In an ideal compressor or nozzle, one ratio fixes the others.
Apply :: Ideal compressor exit temperature: $T_{03s} = T_{02}\pi_c^{(\gamma-1)/\gamma}$; real compressors use an efficiency to get the actual $T_{03}$.

Variable specific heats (hot gas): use the tabulated function $\phi(T) = \int c_p\,dT/T$ so that $s - s_1 = \phi - \phi_1 - R\ln(p/p_1)$ (2.22).

## Stagnation (total) properties

For a perfect gas with constant $c_p$:

$$
h_0 = h + \frac{u^2}{2}\;\Rightarrow\;
\frac{T_0}{T} = 1 + \frac{\gamma - 1}{2}M^2,\qquad
\frac{p_0}{p} = \left(1 + \frac{\gamma - 1}{2}M^2\right)^{\gamma/(\gamma-1)}
$$

The book carries these from chapter 3; same relations as [Aero compressible basics](#/c/aero/compressible-basics). Engine cycle analysis tracks stagnation states (station numbers $0x$) because they include kinetic energy and are what probes measure.

## Mixtures of perfect gases (Gibbs-Dalton)

| Property | Mixture rule |
|---|---|
| Temperature | $T_m = T_1 = T_2 = \dots$ (2.23a) |
| Pressure | $p_m = \sum p_i$ (2.23b) (Dalton: partial pressures add) |
| Volume | each constituent fills the whole volume (2.23c) |
| Energy, enthalpy, entropy | mass-weighted sums (2.23d–f) |

$$
\frac{p_i}{p_m} = \frac{n_i}{n_m} = X_i \qquad (2.25),\ (2.26)
$$

$$
\mathcal M_m = \sum X_i\mathcal M_i,\qquad c_{p,m} = \sum \frac{m_i}{m}c_{p,i}
$$

Assumes :: Each constituent behaves as a perfect gas, unaware of the others.
Means :: Mole fraction = pressure fraction. Mixture molecular weight is mole-averaged.
Apply :: Combustion products: compute $X_i$ from the reaction, then $\mathcal M_m$ and $R_m = \mathcal R/\mathcal M_m$ for nozzle calculations.

> [!WARN]
> Partial-pressure entropy: each constituent's entropy is evaluated at its **partial** pressure $p_i$, not the mixture pressure. Mixing different gases at the same $T$ and $p$ generates entropy.
