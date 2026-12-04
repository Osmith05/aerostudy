---
status: draft
sources: Anderson 6e ch. 3.7–3.17, 3.21 summary; ch. 6 (3D source, doublet, sphere)
---

# Potential flow and the Kutta-Joukowski theorem


## Key terms

Potential flow :: inviscid, irrotational flow, where velocity is the gradient of a scalar velocity potential $\phi$.
Velocity potential :: $\phi$, a scalar function whose derivatives give the velocity components ($u = \partial\phi/\partial x$, $v = \partial\phi/\partial y$).
Stream function :: $\psi$, a scalar function that is constant along each streamline in 2D flow.
Superposition :: adding solutions of a linear equation to get a new solution.
Source / sink :: an elementary flow where fluid moves radially out of (source) or into (sink) a point.
Doublet :: a source and sink of equal strength brought together at zero spacing.
Point vortex :: an elementary flow where fluid circles a point with speed inversely proportional to radius.
Circulation :: $\Gamma$, the line integral of velocity around a closed loop; a measure of the net "swirl" around a body.
Flow tangency :: the boundary condition that flow cannot pass through a solid surface, so velocity normal to the surface is zero.
No-slip condition :: the real (viscous) condition that fluid at a wall has zero velocity relative to the wall. Potential flow does not satisfy it.
Kutta condition :: the physical requirement that flow leaves a sharp trailing edge smoothly; it fixes the circulation of an airfoil.

## Laplace's equation

$$
\nabla\cdot\mathbf V = 0 \;\;(3.39),\qquad \mathbf V = \nabla\phi \quad\Rightarrow\quad \nabla^2\phi = 0 \;\;(3.40), \qquad \nabla^2\psi = 0 \;\;(3.46)
$$

Where:
+ $\mathbf V$: velocity vector (m/s)
+ $\phi$: velocity potential (m²/s)
+ $\psi$: stream function (m²/s)
+ $\nabla^2$: Laplacian, $\partial^2/\partial x^2 + \partial^2/\partial y^2\ (+\ \partial^2/\partial z^2)$

Assumes :: Inviscid, incompressible, **irrotational** flow. ($\nabla^2\psi = 0$ needs 2D.)
Means :: The whole velocity field follows from one scalar function that satisfies a linear equation. Pressure then comes from Bernoulli.
Apply :: Because the equation is linear, **any sum of solutions is a solution**. Build complicated flows by superposing elementary ones, then pick strengths so the boundary conditions hold.

Boundary conditions:

| Where | Condition |
|---|---|
| Far field | $u = \partial\phi/\partial x = V_\infty$, $v = 0$ |
| Body surface | flow tangency: $\mathbf V\cdot\mathbf n = 0$ ($\mathbf n$ = unit vector normal to the surface), i.e. $\partial\phi/\partial n = 0$; the body surface is a streamline |

Viscous no-slip is **not** imposed; potential flow slips along the wall. That is why it gives pressure (and lift) well but no skin friction.

## Elementary flows

Polar coordinates: $r$ = distance from the origin, $\theta$ = angle measured counterclockwise from the $+x$ axis; $V_r$ = radial velocity (outward positive), $V_\theta$ = tangential velocity (counterclockwise positive).

| Flow | $\phi$ | $\psi$ | Velocity |
|---|---|---|---|
| Uniform | $V_\infty r\cos\theta$ (3.53) | $V_\infty r\sin\theta$ (3.55) | $V_\infty$ in $+x$ |
| Source (strength $\Lambda$) | $\frac{\Lambda}{2\pi}\ln r$ (3.67) | $\frac{\Lambda}{2\pi}\theta$ (3.72) | $V_r = \frac{\Lambda}{2\pi r}$, $V_\theta = 0$ (3.62) |
| Doublet ($\kappa$) | $\frac{\kappa}{2\pi}\frac{\cos\theta}{r}$ (3.88) | $-\frac{\kappa}{2\pi}\frac{\sin\theta}{r}$ (3.87) | source + sink in the limit of zero spacing |
| Vortex ($\Gamma$, clockwise +) | $-\frac{\Gamma}{2\pi}\theta$ (3.112) | $\frac{\Gamma}{2\pi}\ln r$ (3.114) | $V_\theta = -\frac{\Gamma}{2\pi r}$, $V_r = 0$ (3.105) |

- Source: strength $\Lambda$ (m²/s) = volume flow per unit depth out of the origin; negative $\Lambda$ = sink. Irrotational everywhere except the origin.
- Vortex: irrotational everywhere except the origin (point vortex), but circulation around any loop enclosing it is $\Gamma$.

## Superpositions

| Combination | Result |
|---|---|
| Uniform + source | semi-infinite body (Rankine half-body) |
| Uniform + source + sink | Rankine oval (closed body) |
| Uniform + doublet | nonlifting circular cylinder of radius $R$, $R^2 = \kappa/(2\pi V_\infty)$ ($\kappa$ = doublet strength, m³/s) |
| Uniform + doublet + vortex | lifting (spinning) circular cylinder |

### Nonlifting cylinder

$$
\psi = V_\infty r\sin\theta\left(1 - \frac{R^2}{r^2}\right) \;\;(3.92),\qquad V_\theta\big|_{r=R} = -2V_\infty\sin\theta \;\;(3.100),\qquad C_p = 1 - 4\sin^2\theta \;\;(3.101)
$$

Where:
+ $R$: cylinder radius (m)
+ $V_\theta\vert_{r=R}$: tangential velocity on the cylinder surface (m/s)
+ $\theta$: angle around the cylinder, measured from the rear (downstream) point
+ $C_p$: surface pressure coefficient

Means :: Surface speed doubles at the top and bottom ($C_p = -3$), stagnation front and back ($C_p = 1$). The pressure distribution is symmetric front-to-back and top-to-bottom, so $L = D = 0$.
Apply :: **d'Alembert's paradox**: inviscid theory predicts zero drag for any closed 2D body. Real drag comes from viscosity (skin friction and separation).

### Lifting cylinder

$$
V_\theta\big|_{r=R} = -2V_\infty\sin\theta - \frac{\Gamma}{2\pi R} \;\;(3.125), \qquad
\theta_{stag} = \sin^{-1}\!\left(-\frac{\Gamma}{4\pi V_\infty R}\right)
$$

Where:
+ $\Gamma$: circulation around the cylinder, clockwise positive (m²/s)
+ $\theta_{stag}$: angular location of the stagnation points on the surface

$$
L' = \rho_\infty V_\infty\Gamma \;\;(3.140),\qquad D' = 0
$$

Where:
+ $L'$, $D'$: lift and drag per unit span (N/m)
+ $\rho_\infty$: freestream density (kg/m³)

Means :: Adding circulation speeds up the flow on one side and slows it on the other; stagnation points move down. For $\Gamma > 4\pi V_\infty R$ the stagnation point leaves the surface.
Apply :: Real spinning cylinders and balls (Magnus effect) generate lift this way, with viscosity setting the circulation.

## Kutta-Joukowski theorem

$$
L' = \rho_\infty V_\infty\Gamma
$$

Assumes :: Steady, inviscid, incompressible flow past a closed 2D body of any shape.
Means :: Lift per unit span depends only on freestream density, speed and the circulation around the body. Circulation is the mathematical bookkeeping for the pressure difference between upper and lower surfaces.
Apply :: Any method that gives $\Gamma$ (thin airfoil theory, vortex panels, lifting line) gives lift directly. Potential theory alone does not fix $\Gamma$; the **Kutta condition** does ([thin airfoil theory](05-thin-airfoil.md)).

## Panel methods

Source panels (nonlifting bodies) and vortex panels (lifting bodies) cover the surface with $n$ flat panels of unknown strength, enforce flow tangency at each panel's **control point** (usually the panel midpoint), and solve the resulting $n\times n$ linear system. Vortex panels add the Kutta condition $\gamma_i = -\gamma_{i-1}$ at the trailing edge, where $\gamma_i$ is the vortex strength per unit length on panel $i$ and $i$, $i-1$ are the two panels meeting at the trailing edge. (3.152), (4.80)–(4.81).

Check on a source-panel solution: the sum of all source strengths must be zero for a closed body, $\sum \lambda_j S_j = 0$, where $\lambda_j$ is the source strength per unit length on panel $j$ and $S_j$ the panel length.

## Three-dimensional versions (ch. 6)

Sphere = 3D uniform flow + 3D doublet:

$$
C_p = 1 - \frac94\sin^2\theta \qquad (6.20)
$$

Where:
+ $\theta$: angle on the sphere surface measured from the downstream axis

Max surface speed is $1.5V_\infty$ (vs $2V_\infty$ for a cylinder): the **three-dimensional relieving effect**. Flow can go around the sides as well as over and under, so it does not have to speed up as much. The same effect is why 3D bodies have weaker pressure gradients than 2D sections of the same thickness.
