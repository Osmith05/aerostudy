---
status: draft
sources: Stability Augmentation II (class notes, lateral); Etkin & Reid ch. 8; Schmidt ch. 11
---

# Stability augmentation

A stability augmentation system (SAS) uses feedback to move the open-loop poles to better places, usually more damping on a poorly damped mode. The pilot still flies the airplane; the SAS changes how it responds.

## Lateral SAS loops

| Loop | Feedback | Purpose |
|---|---|---|
| Yaw damper | $r \to \delta_r$ | increase Dutch roll damping |
| Aileron-rudder interconnect (ARI) | $\delta_a \to \delta_r$ (feedforward) | cancel adverse yaw from aileron inputs |
| Roll damper | $p \to \delta_a$ | shorten roll-mode time constant |

## Why Dutch roll needs a yaw damper

Dutch roll is more yaw than roll. Pilots sense roll quickly but not yaw, so they struggle to damp it by hand, and roll-angle feedback by the pilot does not help. From the [flat Dutch roll approximation](08-lateral-modes.md):

$$
2\zeta_{DR}\,\omega_{n,DR} \approx -(\mathcal Y_\beta + \mathcal N_r)
$$

> [!NOTE]
> Pilot aileron or rudder inputs based on roll angle do not change Dutch roll damping. Increasing $\mathcal N_r$ does.

## Yaw damper

Add a rudder command proportional to yaw rate, opposite in sign:

$$
\delta_r = \delta_r^{pilot} - K_r\,r
$$

```mermaid
flowchart LR
  P["δr pilot"] --> S(("Σ"))
  S -- "δr" --> AC["aircraft<br/>r(s)/δr(s)"]
  AC -- "r" --> OUT["r"]
  AC --> K["K_r"]
  K -- "−" --> S
```

Closed-loop equivalent derivatives (handout notation):

$$
\mathcal L_r^{CL} = \mathcal L_r + K_r\,\mathcal L_{\delta_r}, \qquad
\mathcal N_r^{CL} = \mathcal N_r + K_r\,\mathcal N_{\delta_r}
$$

[TODO: with $\delta_r = -K_r r$ the closed-loop term should be $\mathcal N_r - K_r\mathcal N_{\delta_r}$; the notes write "+", so check whether $K_r$ absorbs the sign (with $\mathcal N_{\delta_r} < 0$ a negative $K_r$ adds damping)]

The new $A_{lat}$ depends on $K_r$; $B_{lat}$ is unchanged. A root locus in $K_r$ shows the Dutch roll pair moving left; with enough gain the mode can be made non-oscillatory.

Yaw dampers are standard on twin-engine and larger aircraft.

### Washout filter

A pure yaw-rate damper opposes **every** yaw rate, including the steady $r$ the pilot needs to turn. Fix: pass the feedback through a high-pass (washout) filter so only changing yaw rates are fed back.

$$
w_o(s) = \frac{\tau_w s}{\tau_w s + 1}
$$

- Passes high-frequency yaw rate (Dutch roll, turbulence).
- Blocks low-frequency yaw rate (steady turns, slow pilot inputs). Typical washouts block below about 0.25 Hz.
- Yaw dampers are still turned off for some fast maneuvering.

```mermaid
flowchart LR
  P["δr pilot"] --> S(("Σ"))
  S --> AC["aircraft"]
  AC -- "r" --> W["washout<br/>τw s/(τw s+1)"]
  W --> K["K_r"]
  K -- "−" --> S
```

## Aileron-rudder interconnect (ARI)

An aileron step or impulse excites Dutch roll because of **adverse yaw** (the down-going aileron's induced drag yaws the nose away from the turn). The ARI crossfeeds a small rudder command with every aileron input:

$$
\delta_r = \delta_r^{pilot} + K_{ARI}\,\delta_a, \qquad K_{ARI} < 0 \text{ with the usual sign conventions}
$$

- Feedforward, not feedback. It modifies $B_{lat}$ but not $A_{lat}$, so the **poles do not move**:

$$
B_{lat}^{ARI} = \begin{bmatrix}
\mathcal Y_{\delta_a} + K_{ARI}\mathcal Y_{\delta_r} & \mathcal Y_{\delta_r}\\
\mathcal L_{\delta_a} + K_{ARI}\mathcal L_{\delta_r} & \mathcal L_{\delta_r}\\
0 & 0\\
\mathcal N_{\delta_a} + K_{ARI}\mathcal N_{\delta_r} & \mathcal N_{\delta_r}
\end{bmatrix}
$$

- The aileron response still changes because the zeros of $\beta/\delta_a$ move, which reduces how much the Dutch roll mode is excited (smaller sideslip after an aileron impulse).
- Implemented with mechanical linkages in older aircraft, analog or digital computers and servos in newer ones.

## Longitudinal SAS

[TODO: Stability Augmentation I (pitch damper, $q \to \delta_e$) lecture is not in the Class Notes folder. Add: pitch damper effect on $M_q$, short-period root locus, and the HW6 pitch damper gain sweep]

Your HW6 figures in the course folder (`fig5_pitch_damper.png`, `fig5a_gain_sweep.png`) cover the pitch damper case.
