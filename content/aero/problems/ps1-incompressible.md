# Set 1: incompressible flow

Practice problems in the style of Anderson ch. 1–5. Numbers were checked with `scripts/gasdyn.py`-style calculations; solutions are hidden. Sea level: $\rho = 1.225$ kg/m³, $\mu = 1.789\times10^{-5}$ kg/(m·s). Symbols follow the topic notes; any symbol not named in a problem is defined in [Glossary and symbols](../glossary.md).

## 1. Low-speed pitot tube

A pitot-static probe in a sea-level low-speed tunnel reads $p_0 - p = 980$ Pa. Find the velocity. Why is Bernoulli acceptable here?

<details>
<summary>Solution</summary>

$$
V = \sqrt{\frac{2(p_0 - p)}{\rho}} = \sqrt{\frac{2(980)}{1.225}} = 40.0\ \text{m/s}
$$

$M = 40/340 = 0.12$, well under 0.3, so density changes are under 1% and the incompressible pitot relation holds.

</details>

## 2. Venturi

A venturi with inlet-to-throat area ratio 4 carries sea-level air entering at 30 m/s. Find the throat velocity and the pressure difference between inlet and throat.

<details>
<summary>Solution</summary>

Continuity: $V_2 = V_1(A_1/A_2) = 30(4) = 120$ m/s.

Bernoulli:

$$
p_1 - p_2 = \tfrac12\rho(V_2^2 - V_1^2) = \tfrac12(1.225)(14{,}400 - 900) = 8269\ \text{Pa}
$$

Check: $M_2 = 120/340 = 0.35$. Slightly above the 0.3 guideline, so expect a few percent error from the incompressible assumption.

</details>

## 3. Lifting cylinder

A cylinder of radius $R = 0.5$ m in a 30 m/s sea-level flow has its stagnation points at $\theta = 210^\circ$ and $330^\circ$ (30° below the horizontal on each side). Find $\Gamma$, the lift per unit span, and $c_l$ based on diameter.

<details>
<summary>Solution</summary>

Stagnation points: $\sin\theta = -\Gamma/(4\pi V_\infty R)$, so with $\sin\theta = -0.5$:

$$
\Gamma = 4\pi V_\infty R(0.5) = 4\pi(30)(0.5)(0.5) = 94.2\ \text{m}^2/\text{s}
$$

$$
L' = \rho V_\infty\Gamma = 1.225(30)(94.2) = 3464\ \text{N/m}
$$

$$
c_l = \frac{L'}{q_\infty(2R)} = \frac{\Gamma}{V_\infty R} = 2\pi = 6.28
$$

In general $c_l = \Gamma/(V_\infty R)$ for a cylinder; very large compared with an airfoil, but a real spinning cylinder only approaches it.

</details>

## 4. Thin airfoil theory: NACA 2412

Camber line: $z/c = \frac{m}{p^2}\left(2p\frac xc - \frac{x^2}{c^2}\right)$ for $x/c \le p$ and $\frac{m}{(1-p)^2}\left[(1 - 2p) + 2p\frac xc - \frac{x^2}{c^2}\right]$ for $x/c > p$, with $m = 0.02$, $p = 0.4$. Find $\alpha_{L=0}$, $c_l$ at $\alpha = 4^\circ$, $c_{m,c/4}$ and $x_{cp}/c$ at that angle.

<details>
<summary>Solution</summary>

$dz/dx = \frac{2m}{p^2}(p - x/c)$ forward, $\frac{2m}{(1-p)^2}(p - x/c)$ aft. Change variable $x/c = \tfrac12(1 - \cos\theta_0)$; the break at $x/c = 0.4$ is $\theta_p = \cos^{-1}(1 - 2p) = 78.46^\circ$. Integrate each piece (numerically or by hand):

$$
\alpha_{L=0} = -\frac1\pi\int_0^\pi\frac{dz}{dx}(\cos\theta_0 - 1)\,d\theta_0 = -0.03626\ \text{rad} = -2.08^\circ
$$

$$
c_l = 2\pi(\alpha - \alpha_{L=0}) = 2\pi(0.0698 + 0.0363) = 0.666
$$

$A_1 = 0.0815$, $A_2 = 0.0139$:

$$
c_{m,c/4} = \frac\pi4(A_2 - A_1) = -0.053
$$

$$
\frac{x_{cp}}{c} = \frac14\left[1 + \frac{\pi}{c_l}(A_1 - A_2)\right] = 0.330
$$

Measured NACA 2412 data: $\alpha_{L=0} \approx -2.0^\circ$, $c_{m,ac} \approx -0.047$, lift slope ~0.105/deg vs theory 0.110/deg.

[TODO: $A_1$, $A_2$ values are from numerical integration; compare with Anderson's worked NACA 2412 example in ch. 4.8]

</details>

## 5. Finite wing

A wing of aspect ratio 8 uses the NACA 2412 section ($a_0 = 0.108$/deg, $\alpha_{L=0} = -2.1^\circ$). Assume elliptic loading. At $\alpha = 5^\circ$ find the lift slope, $C_L$, induced angle and $C_{D,i}$. Repeat $C_{D,i}$ for $e = 0.9$.

<details>
<summary>Solution</summary>

$a_0 = 0.108 \times 57.3 = 6.19$ per rad.

$$
a = \frac{a_0}{1 + a_0/(\pi AR)} = \frac{6.19}{1 + 6.19/(8\pi)} = 4.97\ \text{/rad} = 0.0867\ \text{/deg}
$$

$$
C_L = 0.0867(5 + 2.1) = 0.615,\qquad
\alpha_i = \frac{C_L}{\pi AR} = 0.0245\ \text{rad} = 1.40^\circ
$$

$$
C_{D,i} = \frac{C_L^2}{\pi AR} = 0.0151;\qquad e = 0.9:\ C_{D,i} = 0.0167
$$

Induced drag here is several times the section profile drag (~0.006): at this $C_L$ it dominates.

</details>

## 6. Skin friction on a flat plate

A 1 m chord flat plate in a 10 m/s sea-level flow. Find $Re_c$ and the laminar skin-friction drag coefficient (one side). Is laminar flow plausible over the whole plate?

<details>
<summary>Solution</summary>

$$
Re_c = \frac{1.225(10)(1)}{1.789\times10^{-5}} = 6.85\times10^5,\qquad
C_f = \frac{1.328}{\sqrt{Re_c}} = 0.00160
$$

$Re_c$ is just above the typical $Re_{x,cr} = 5\times10^5$, so the last ~27% of the plate is probably turbulent in a normal tunnel; all-laminar flow needs a very quiet stream and a smooth surface.

</details>

## 7. Concept check

For each statement say true or false and why: (a) inviscid theory predicts the drag of a subsonic airfoil; (b) the aerodynamic center of a cambered thin airfoil is at the quarter chord; (c) halving aspect ratio doubles induced drag at the same $C_L$; (d) $C_p$ can exceed 1 in incompressible flow.

<details>
<summary>Solution</summary>

(a) False: zero drag by d'Alembert; drag comes from friction and separation. (b) True: camber shifts $c_m$ but not the ac location. (c) True for fixed $e$, since $C_{D,i} \propto 1/AR$. (d) False: $C_p = 1 - (V/V_\infty)^2 \le 1$.

</details>
