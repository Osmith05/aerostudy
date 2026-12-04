---
status: draft
sources: Anderson 6e ch. 5 (5.1–5.6, 5.9 summary, Design Box on lift slope); ch. 6.7 (airplane lift and drag)
---

# Finite wings: lifting-line theory


## Key terms

Finite wing :: a real 3D wing with tips, as opposed to a 2D airfoil of infinite span.
Span :: tip-to-tip length $b$.
Aspect ratio :: $AR = b^2/S$, span squared over planform area. Long, thin wings have high $AR$.
Planform :: the shape of the wing seen from above. Planform area $S$ is the reference area.
Wingtip vortices :: the swirling flow that rolls up behind each wingtip as air leaks from the high-pressure lower surface to the low-pressure upper surface.
Downwash :: the downward velocity $w$ that the trailing vortices induce at the wing.
Induced angle of attack :: $\alpha_i$, the angle by which downwash tilts the local relative wind.
Induced drag :: drag caused by the lift vector tilting back by $\alpha_i$; the cost of making lift with a finite span.
Bound vortex :: the vortex placed along the wing span that represents the lift (it is "bound" to the wing).
Trailing vortices :: vortices shed downstream from the wing wherever the spanwise lift distribution changes.
Twist :: variation of the airfoil angle along the span. Washout means the tips are at lower angle than the root.
Taper ratio :: tip chord divided by root chord, $\lambda = c_t/c_r$.
Sweep :: the angle $\Lambda$ by which the wing is angled back (or forward) from perpendicular to the fuselage.
Parasite drag :: all drag not due to lift: skin friction and form drag of every component.

## Why a finite wing differs from an airfoil

High pressure under the wing leaks around the tips to the low pressure on top, forming **wingtip vortices**. They induce a downward velocity (**downwash** $w$) over the wing. Each section then sees a relative wind tilted down by the induced angle $\alpha_i$:

$$
\alpha_{eff} = \alpha - \alpha_i \qquad (5.1)
$$

Where:
+ $\alpha_{eff}$: effective angle of attack the airfoil section actually sees
+ $\alpha$: geometric angle of attack, chord line to freestream
+ $\alpha_i$: induced angle of attack, $\approx w/V_\infty$ for small angles

Two consequences: the section produces less lift than an airfoil at the same geometric $\alpha$, and its local lift vector tilts back by $\alpha_i$, giving a drag component, **induced drag** $D_i$. Induced drag exists even in inviscid flow; it is the energy left behind in the trailing vortex system.

## Biot-Savart law

$$
d\mathbf V = \frac{\Gamma}{4\pi}\frac{d\mathbf l\times\mathbf r}{|\mathbf r|^3} \qquad (5.5)
$$

Where:
+ $d\mathbf V$: velocity induced at point P by the filament segment (m/s)
+ $\Gamma$: strength (circulation) of the vortex filament (m²/s)
+ $d\mathbf l$: vector length of the filament segment, pointing along the filament (m)
+ $\mathbf r$: vector from the segment to point P (m)

Assumes :: Inviscid, incompressible; vortex filament of constant strength $\Gamma$.
Means :: Velocity induced at a point by a short segment of vortex filament; the 3D counterpart of the point vortex.
Apply :: Straight infinite filament: $V = \Gamma/(2\pi h)$, where $h$ is the perpendicular distance from the filament. Semi-infinite filament, at a point opposite its end: $V = \Gamma/(4\pi h)$. Helmholtz's theorems: a vortex filament has constant strength along its length and cannot end in the fluid (it extends to infinity, closes on itself, or ends on a boundary).

## Prandtl's lifting-line theory

Model: a **bound vortex** along the span with circulation $\Gamma(y)$, shedding a sheet of trailing vortices of strength $(d\Gamma/dy)\,dy$ that induce downwash at the lifting line.

$$
\alpha(y_0) = \frac{\Gamma(y_0)}{\pi V_\infty c(y_0)} + \alpha_{L=0}(y_0) + \frac{1}{4\pi V_\infty}\int_{-b/2}^{b/2}\frac{(d\Gamma/dy)\,dy}{y_0 - y} \qquad (5.23)
$$

Where:
+ $y$: spanwise coordinate, $-b/2$ to $b/2$ (m); $y_0$ = the station being evaluated
+ $\Gamma(y)$: circulation at span station $y$ (m²/s)
+ $c(y_0)$: local chord (m)
+ $\alpha_{L=0}(y_0)$: local airfoil zero-lift angle (rad)
+ $b$: wingspan (m)
+ $d\Gamma/dy$: rate of change of circulation along the span; sets the trailing vortex strength

Assumes :: Inviscid, incompressible; high aspect ratio ($AR > 4$ or so); unswept wing; attached flow; each section behaves like a 2D airfoil ($a_0 = 2\pi$) at its effective angle.
Means :: Geometric angle = angle needed by the airfoil to make its share of lift + zero-lift angle + induced angle from all the trailing vortices.
Apply :: Given chord, twist and airfoil data along the span, solve for $\Gamma(y)$ (Fourier series: $\Gamma = 2bV_\infty\sum A_n\sin n\theta$, with $y = -\tfrac b2\cos\theta$ and $A_n$ the unknown coefficients). Then $L = \rho_\infty V_\infty\int\Gamma\,dy$ and $D_i = \rho_\infty\int w\Gamma\,dy$ (magnitude of $w$), integrated over the span.

### Elliptic lift distribution

$$
\Gamma(y) = \Gamma_0\sqrt{1 - \left(\frac{2y}{b}\right)^2}
$$

Where:
+ $\Gamma_0$: circulation at the wing root, $y = 0$ (m²/s)

$$
w = -\frac{\Gamma_0}{2b}\ \text{(constant)} \;\;(5.35),\qquad
\alpha_i = \frac{C_L}{\pi AR} \;\;(5.42),\qquad
C_{D,i} = \frac{C_L^2}{\pi AR} \;\;(5.43)
$$

Where:
+ $w$: downwash velocity, negative = downward (m/s)
+ $C_L$: wing lift coefficient
+ $AR$: aspect ratio, $b^2/S$
+ $C_{D,i}$: induced drag coefficient

Means :: Elliptic loading gives uniform downwash, and the minimum induced drag for given lift and span. An untwisted wing with elliptic planform (Spitfire) has it.
Apply :: Lift scales with $C_L$, induced drag with $C_L^2$: induced drag dominates at low speed / high $C_L$ (takeoff, climb, loiter) and is small in high-speed cruise.

### General wing

$$
C_{D,i} = \frac{C_L^2}{\pi AR}(1 + \delta) = \frac{C_L^2}{\pi e AR} \qquad (5.61),\ (5.62),\qquad e = \frac{1}{1 + \delta} \le 1
$$

Where:
+ $\delta$: induced drag factor, $\ge 0$; zero for elliptic loading
+ $e$: span efficiency factor, $\le 1$

$\delta$ (from the Fourier coefficients, $\delta = \sum_{n\ge2} n(A_n/A_1)^2$) is small: a tapered wing with taper ratio about 0.3 comes within a few percent of elliptic. $e$ here is the **span efficiency factor**; the Oswald factor in a whole-airplane drag polar also lumps in lift-dependent parasite drag.

## Lift slope of a finite wing

$$
a = \frac{a_0}{1 + a_0/(\pi AR)}\quad\text{elliptic, (5.69)},\qquad
a = \frac{a_0}{1 + \dfrac{a_0}{\pi AR}(1 + \tau)}\quad\text{general, (5.70)}
$$

Where:
+ $a$: lift slope of the finite wing, $dC_L/d\alpha$ (per rad)
+ $a_0$: lift slope of the 2D airfoil section, $dc_l/d\alpha$ (per rad)
+ $\tau$: lift slope correction factor for non-elliptic loading (read from Anderson Fig. 5.20 for the wing's taper ratio and $AR$)

$a_0$ and $a$ per radian. With $a_0$ per degree, write $1 + 57.3a_0/(\pi AR)$.

Means :: Downwash reduces the effective angle, so a finite wing needs more $\alpha$ for the same $C_L$. Lower AR → lower slope. $\alpha_{L=0}$ is unchanged (no lift, no downwash).
Apply :: Start from 2D section data ($a_0$, $\alpha_{L=0}$), compute $a$, then $C_L = a(\alpha - \alpha_{L=0})$.

![Lift slope vs aspect ratio](../img/lift-slope-ar.png "a/a0 vs AR from lifting line and Helmbold's equation. Generated by scripts/make_aero_plots.py.")

Low-AR straight wings ($AR < 4$), Helmbold:

$$
a = \frac{a_0}{\sqrt{1 + \left(\dfrac{a_0}{\pi AR}\right)^2} + \dfrac{a_0}{\pi AR}} \qquad (5.81)
$$

Where:
+ symbols as in (5.69); $a_0$ per radian

Swept wings (Kuchemann; $\Lambda$ = half-chord sweep): replace $a_0$ by $a_0\cos\Lambda$ in (5.81). (5.82)

## Scaling between aspect ratios

From wing data at $AR_2$, predict $AR_1$ (same airfoil, elliptic-ish loading):

$$
C_{D,1} = C_{D,2} + \frac{C_L^2}{\pi}\left(\frac{1}{AR_1} - \frac{1}{AR_2}\right),\qquad
\alpha_1 = \alpha_2 + \frac{C_L}{\pi}\left(\frac{1}{AR_1} - \frac{1}{AR_2}\right)
$$

Where:
+ subscripts 1, 2: wings 1 and 2 (same airfoil, different aspect ratio)
+ $C_D$: total drag coefficient at the same $C_L$
+ $\alpha_1$, $\alpha_2$: angle of attack needed for that $C_L$

(5.65), (5.66) in the elliptic form. Prandtl's 1915 tests collapsed data for AR 1–7 onto a single curve this way.

## Beyond lifting line

| Case | Method |
|---|---|
| Low AR, swept, delta wings | lifting-surface theory: vortex lattice method (horseshoe vortices over the planform) |
| Delta wings at high $\alpha$ | leading-edge vortices add **vortex lift**; nonlinear $C_L$ vs $\alpha$, high stall angle (~35°+) |
| Whole airplane | panel methods or CFD; wing-body interference |

## Whole-airplane drag polar (6.7)

$$
C_D = C_{D,0} + \frac{C_L^2}{\pi e AR}
$$

Where:
+ $C_D$: total airplane drag coefficient
+ $C_{D,0}$: parasite (zero-lift) drag coefficient
+ $e$: Oswald efficiency factor, less than the span efficiency factor because it also includes lift-dependent parasite drag

$C_{D,0}$ = parasite (zero-lift) drag: skin friction + form drag of all components. Second term = drag due to lift (induced plus the lift-dependent part of profile drag). Max $L/D$ when the two are equal. This is the polar used in performance and flight test ([FTE cruise](#/c/fte/cruise)).
