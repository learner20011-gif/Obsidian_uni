# EEE 3107 — Single Phase Induction Motor (QnA)

**Syllabus:** Theory of operation, Equivalent circuit, and starting techniques, No load test and blocked rotor tests.

> **Questions:** [[Q Single Phase Induction Motor]]

---

### **Theory of Operation, Double-Revolving Field Theory & Equivalent Circuit**

> [!abstract]- Core Concepts: Theory of Operation, Double-Revolving Field Theory & Equivalent Circuit
> - **Not Self-Starting:** A single-phase pulsating magnetic field produces no net starting torque ($T_{\text{net}} = T_f - T_b = 0$ at $s = 1$).
> - **Double-Revolving Field Theory:** A pulsating flux $\Phi = \Phi_m \cos\omega t$ decomposes into two equal, opposite rotating fields of magnitude $\frac{\Phi_m}{2}$ rotating at $\pm N_s$:
>   - **Forward slip:** $s_f = s = \frac{N_s - N_r}{N_s}$
>   - **Backward slip:** $s_b = 2 - s = \frac{N_s + N_r}{N_s}$
> - **Equivalent Circuit (1-$\phi$ IM):** Stator impedance $Z_1 = R_1 + jX_1$ in series with $\frac{1}{2}Z_f$ and $\frac{1}{2}Z_b$, where:
>   $$Z_f = \frac{jX_m \left(\frac{R_2}{s} + jX_2\right)}{\frac{R_2}{s} + j(X_m + X_2)}, \qquad Z_b = \frac{jX_m \left(\frac{R_2}{2-s} + jX_2\right)}{\frac{R_2}{2-s} + j(X_m + X_2)}$$
> - **Power & Torque:**
>   $$P_{\text{ag}} = P_{\text{ag},f} - P_{\text{ag},b} = I_1^2 \left(\frac{1}{2}R_f - \frac{1}{2}R_b\right), \quad P_{\text{conv}} = (1 - s)P_{\text{ag}}, \quad P_{\text{out}} = P_{\text{conv}} - P_{\text{rot}}$$
>   $$T_{\text{ind}} = \frac{P_{\text{ag}}}{\omega_s}, \quad T_{\text{load}} = \frac{P_{\text{out}}}{\omega_m}, \quad \omega_s = \frac{2\pi N_s}{60}, \quad \omega_m = (1 - s)\omega_s$$
> - **Cross-Field Theory:** Stator flux induces rotor transformer EMF; when the rotor is given a push, rotational EMF creates a quadrature cross-field flux $\Phi_r$ ($90^\circ$ out of phase in space and time), producing a rotating field in the direction of the initial push.

#### 1. **(p. 6–7, Q.4 (a) — Topic-Wise PYQ, Series 21)** Explain why is a single phase induction motor not self starting? Then with the help of the cross field magnetic theory, explain the direction of the rotation of a single phase motor.

- **Why Not Self-Starting:**
  - A single-phase stator winding excited by AC produces only a **pulsating (alternating) magnetic field** along a fixed axis, not a rotating magnetic field.
  - At standstill ($N_r = 0$), the induced rotor currents interact with the stator flux to produce two equal and opposite torques (or by double-revolving field theory, $T_f = T_b$ at $s = 1$), so the **net starting torque is zero** ($T_{\text{net}} = 0$).
- **Direction of Rotation via Cross-Field Theory:**
  1. **At standstill:** The stator flux $\Phi_s$ induces a transformer EMF in the rotor bars. Because the rotor is mostly inductive, rotor current lags by nearly $90^\circ$ and its MMF aligns with $\Phi_s$, producing zero net torque.
  2. **When given a mechanical push (in either direction):** Rotor conductors cut $\Phi_s$ and generate a **speed (rotational) EMF** $E_r$ in phase with $\Phi_s$.
  3. **Cross-field creation:** $E_r$ drives a rotor current $I_r$ that lags $E_r$ by nearly $90^\circ$ (due to rotor inductance), creating a **cross-field flux $\Phi_r$** oriented **$90^\circ$ in space** and **$90^\circ$ lagging in time** relative to $\Phi_s$.
  4. **Sustained rotation:** $\Phi_s$ and $\Phi_r$ combine to form a **rotating magnetic field** in the **same direction as the initial push**, so the motor continues accelerating and running in whichever direction it was started.

#### 2. **(p. 7, (c) — Topic-Wise PYQ, Series 21)** A $120\text{-V}$, $\frac{1}{4}\text{-hp}$, $60\text{ Hz}$, 4-pole split-phase induction motor has the following impedances: $R_1 = 2.00\ \Omega$, $R_2 = 2.80\ \Omega$, $X_1 = 2.56\ \Omega$, $X_2 = 2.56\ \Omega$, $X_m = 60.5\ \Omega$. At a slip of $0.05$, the motors rotational losses are $51\text{ W}$. For the slip $0.05$, find (i) $P_{conv}$, (ii) $P_{out}$, (iii) $T_{ind}$, (iv) $T_{load}$.

- **Given:** $V = 120\text{ V}$, $f = 60\text{ Hz}$, $P = 4$, $s = 0.05$, $P_{\text{rot}} = 51\text{ W}$.
- **Synchronous & Rotor Speeds:**
  $$N_s = \frac{120f}{P} = \frac{120 \times 60}{4} = 1800\text{ rpm}, \quad \omega_s = \frac{2\pi(1800)}{60} = 188.50\text{ rad/s}$$
  $$\omega_m = (1 - s)\omega_s = 0.95 \times 188.50 = 179.07\text{ rad/s}$$
- **Forward & Backward Impedances:**
  - Forward slip $s_f = s = 0.05 \implies \frac{R_2}{s} = \frac{2.80}{0.05} = 56\ \Omega$:
    $$Z_f = \frac{j60.5(56 + j2.56)}{56 + j(60.5 + 2.56)} = \frac{-154.88 + j3388.00}{56 + j63.06} = \frac{3391.54\angle 92.62^\circ}{84.34\angle 48.39^\circ} = 40.21\angle 44.22^\circ = 28.819 + j28.048\ \Omega$$
  - Backward slip $s_b = 2 - s = 1.95 \implies \frac{R_2}{2-s} = \frac{2.80}{1.95} = 1.436\ \Omega$:
    $$Z_b = \frac{j60.5(1.436 + j2.56)}{1.436 + j63.06} = \frac{-154.88 + j86.87}{1.436 + j63.06} = \frac{177.58\angle 150.71^\circ}{63.08\angle 88.70^\circ} = 2.815\angle 62.02^\circ = 1.321 + j2.486\ \Omega$$
- **Total Impedance & Stator Current:**
  - $\frac{1}{2}Z_f = 14.410 + j14.024\ \Omega$, $\quad \frac{1}{2}Z_b = 0.661 + j1.243\ \Omega$
  $$Z_{\text{eq}} = (2.00 + j2.56) + (14.410 + j14.024) + (0.661 + j1.243) = 17.070 + j17.827\ \Omega$$
  $$|Z_{\text{eq}}| = \sqrt{17.070^2 + 17.827^2} = 24.682\ \Omega \implies |I_1| = \frac{120}{24.682} = 4.862\text{ A}$$
- **Air-Gap Power:**
  $$P_{\text{ag}} = I_1^2 \cdot \frac{1}{2}(R_f - R_b) = (4.862)^2 \times \frac{1}{2}(28.819 - 1.321) = 23.639 \times 13.749 = 325.00\text{ W}$$
- **Results:**
  1. **(i) $P_{\text{conv}}$:** $P_{\text{conv}} = (1 - s)P_{\text{ag}} = 0.95 \times 325.00 = \mathbf{308.75\text{ W}}$
  2. **(ii) $P_{\text{out}}$:** $P_{\text{out}} = P_{\text{conv}} - P_{\text{rot}} = 308.75 - 51 = \mathbf{257.75\text{ W}}$
  3. **(iii) $T_{\text{ind}}$:** $T_{\text{ind}} = \frac{P_{\text{ag}}}{\omega_s} = \frac{325.00}{188.50} = \mathbf{1.724\text{ N}\cdot\text{m}}$
  4. **(iv) $T_{\text{load}}$:** $T_{\text{load}} = \frac{P_{\text{out}}}{\omega_m} = \frac{257.75}{179.07} = \mathbf{1.439\text{ N}\cdot\text{m}}$

#### 3. **(p. 7, c) — Topic-Wise PYQ, Series 19)** "A single-phase induction motor is not self started, however it starts when switched ON" – why?

- **Why it is inherently not self-starting:** A single-phase winding alone produces a **pulsating magnetic field** (two equal and opposite rotating fields at standstill), giving zero net starting torque ($T_f - T_b = 0$).
- **Why it starts when switched ON in practice:** Practical 1-$\phi$ induction motors include an **auxiliary (starting) winding** displaced by $90^\circ$ electrical from the main winding, with a **phase-splitting element** (high resistance, capacitor, or shaded pole).
- This creates a **phase difference** between the main and auxiliary currents ($I_m$ and $I_a$), producing an **elliptical rotating magnetic field** at $t = 0$ that generates a non-zero starting torque as soon as the motor is switched ON.

#### 4. **(p. 7, Q.8 (b) — Topic-Wise PYQ, Series 17)** By using double-revolving field theory explain how a single phase induction motor develops its torque after starting. Explain why the forward field becomes higher than the backward field at $0 < S < 1$.

- **Torque Development After Starting ($0 < s < 1$):**
  - The pulsating stator flux splits into a **forward field** ($\Phi_f$ at $+N_s$) and a **backward field** ($\Phi_b$ at $-N_s$).
  - At standstill ($s = 1$), both fields have equal slip ($s_f = s_b = 1$), so $T_f = T_b$ and $T_{\text{net}} = 0$.
  - Once started in the forward direction ($0 < s < 1$):
    - **Forward slip** $s_f = s$ decreases toward $0$, so the forward torque $T_f$ increases sharply.
    - **Backward slip** $s_b = 2 - s$ increases toward $2$, so the backward torque $T_b$ remains small.
  - Thus, **net torque $T_{\text{net}} = T_f - T_b > 0$**, accelerating the motor up to its rated speed.
- **Why Forward Field Becomes Higher Than Backward Field ($0 < s < 1$):**
  - In the equivalent circuit, the forward rotor branch impedance is $\frac{R_2}{s} + jX_2$ (large resistive component since $s$ is small), while the backward branch impedance is $\frac{R_2}{2-s} + jX_2$ (very small resistive component since $2-s \approx 2$).
  - Therefore, **$|Z_f| \gg |Z_b|$**. Because $Z_f$ and $Z_b$ are in series with the same stator current $I_1$, the voltage drop across the forward branch ($E_f = I_1 \cdot \frac{1}{2}Z_f$) is much larger than across the backward branch ($E_b = I_1 \cdot \frac{1}{2}Z_b$).
  - Since flux $\Phi \propto E$, the **forward air-gap flux $\Phi_f$ becomes much larger than the backward flux $\Phi_b$** (demagnetizing effect of the large backward rotor current weakens $\Phi_b$).

#### 5. **(p. 7, Q.8 (a) — Topic-Wise PYQ, Series 16)** Explain double field revolving theory. Also explain, why a sing-phase transformer is not self starting.

*(Note: "sing-phase transformer" is a typo in the exam paper for "single-phase induction motor".)*

- **Double-Revolving Field Theory:**
  - Any alternating (pulsating) magnetic flux $\Phi = \Phi_m \cos\omega t$ along a fixed axis can be resolved into **two rotating magnetic fluxes** of equal constant magnitude $\frac{\Phi_m}{2}$ rotating in **opposite directions** at synchronous speed $N_s = \frac{120f}{P}$:
    $$\Phi_f = \frac{\Phi_m}{2} \angle +\omega t, \qquad \Phi_b = \frac{\Phi_m}{2} \angle -\omega t$$
  - Each field induces its own slip-dependent rotor current and torque:
    - Forward slip: $s_f = s$; Backward slip: $s_b = 2 - s$.
    - Net torque: $T_{\text{net}} = T_f - T_b$.
- **Why a Single-Phase Induction Motor is Not Self-Starting:**
  - At standstill ($N_r = 0$), $s_f = s = 1$ and $s_b = 2 - 1 = 1$.
  - Since both fields have identical magnitude $\frac{\Phi_m}{2}$ and identical slip ($1$), they produce **equal and opposite torques** ($T_f = T_b$), resulting in **zero net starting torque** ($T_{\text{net}} = 0$).

#### 6. **(p. 7, Q.8 (a) — Topic-Wise PYQ, Series 15)** "A single phase induction motor is not self starting"- Explain.

→ *Very similar to Q.5 above — see the second part of Q.5.*

#### 7. **(p. 7, Q.8 (b) — Topic-Wise PYQ, Series 15)** State the concept of double field revolving theory for a 1-$\phi$ induction motor and derive the equations of forward and backward torques.

- **Concept:** A pulsating stator flux $\Phi_m \cos\omega t$ is equivalent to two equal rotating fluxes of magnitude $\frac{\Phi_m}{2}$ rotating in opposite directions at synchronous speed $\omega_s = \frac{2\pi N_s}{60}$.
- **Derivation of Forward & Backward Torques:**
  - Let $I_1$ be the stator current flowing through the series combination of $\frac{1}{2}Z_f$ and $\frac{1}{2}Z_b$, where:
    $$Z_f = R_f + jX_f = \frac{jX_m \left(\frac{R_2}{s} + jX_2\right)}{\frac{R_2}{s} + j(X_m + X_2)}, \qquad Z_b = R_b + jX_b = \frac{jX_m \left(\frac{R_2}{2-s} + jX_2\right)}{\frac{R_2}{2-s} + j(X_m + X_2)}$$
  - **Air-gap power** delivered to the forward and backward fields (since $j\frac{1}{2}X_m$ is purely reactive and consumes zero real power, all real power in $\frac{1}{2}Z_f$ and $\frac{1}{2}Z_b$ is dissipated in the rotor resistances):
    $$P_{\text{ag},f} = I_1^2 \left(\frac{1}{2}R_f\right) = \frac{1}{2} I_{2f}^2 \frac{R_2}{s}, \qquad P_{\text{ag},b} = I_1^2 \left(\frac{1}{2}R_b\right) = \frac{1}{2} I_{2b}^2 \frac{R_2}{2 - s}$$
  - **Mechanical power & torque:** With rotor speed $\omega_m = (1 - s)\omega_s$ and $P_{\text{conv},f} = (1 - s)P_{\text{ag},f}$, the forward torque is:
    $$T_f = \frac{P_{\text{conv},f}}{\omega_m} = \frac{(1 - s)P_{\text{ag},f}}{(1 - s)\omega_s} = \frac{P_{\text{ag},f}}{\omega_s} = \frac{I_1^2 R_f}{2\omega_s}$$
    Similarly, for the backward field (rotating at $-\omega_s$, with $s_b = 2 - s$ so $1 - s_b = -(1 - s)$), $P_{\text{conv},b} = -(1 - s)P_{\text{ag},b}$, giving an opposing torque of magnitude:
    $$T_b = \frac{P_{\text{ag},b}}{\omega_s} = \frac{I_1^2 R_b}{2\omega_s}$$
  - **Net developed torque:**
    $$T_{\text{net}} = T_f - T_b = \frac{I_1^2 (R_f - R_b)}{2\omega_s}\ \text{N}\cdot\text{m}$$

#### 8. **(p. 70, Q.No.1 (Top Slip) — CT(1) on EEE-3107)** Single phase induction motor is not self starting, however it start running when switched ON. Why?

*(Exact duplicate also on: p. 71, Q.No.1 (Block 3, CT(2) on EEE-3107))*

→ *Very similar to Q.3 above — see answer to Q.3.*

---

### **Starting Techniques, Capacitor-Start/Run Motors & Reversal of Rotation**

> [!abstract]- Core Concepts: Starting Techniques, Capacitor-Start/Run Motors & Reversal of Rotation
> - **Starting Principle:** Split a single-phase supply into two currents ($I_m, I_a$) displaced in time (ideally $\alpha = 90^\circ$) feeding two stator windings displaced by $90^\circ$ electrical in space. Starting torque: $T_{\text{st}} \propto I_m I_a \sin\alpha$.
> - **Types:**
>   1. **Split-Phase (Resistance-Start):** High-$R$ auxiliary winding + centrifugal switch; low-to-moderate $T_{\text{st}}$.
>   2. **Capacitor-Start:** Large electrolytic $C_s$ in series with auxiliary winding + centrifugal switch; high $T_{\text{st}}$.
>   3. **Permanent-Split Capacitor (PSC / Capacitor-Run):** Small oil-filled $C_r$ permanently connected; smooth torque, high $\text{pf}$, low $T_{\text{st}}$.
>   4. **Capacitor-Start Capacitor-Run (Two-Value Capacitor):** $C_s \parallel C_r$ at start ($C_{\text{total}} = C_s + C_r$), centrifugal switch disconnects $C_s$ at $\sim 75\%$ speed leaving $C_r$.
>   5. **Shaded-Pole / Reluctance-Start:** No switch/capacitor; very low $T_{\text{st}}$, low efficiency, fractional-hp fans/toys.
> - **Quadrature Condition ($\theta_m - \theta_a = 90^\circ$):**
>   $$\tan\theta_a = -\cot\theta_m = -\frac{R_m}{X_m} \implies \frac{X_a - X_C}{R_a} = -\frac{R_m}{X_m} \implies X_C = X_a + R_a\frac{R_m}{X_m}, \quad C = \frac{1}{2\pi f X_C}$$
> - **Reversing Direction:** Reverse the connections of **either** the main winding **or** the auxiliary winding (never both).

#### 9. **(p. 7, (b) — Topic-Wise PYQ, Series 21)** Mention the limitations of capacitor start motor and capacitor run motor. How these limitations can be overcome? Then comment on the value of the capacitors to be used to solve these problem.

- **Limitations:**
  - **Capacitor-Start Motor:** Auxiliary winding and capacitor are disconnected after starting, so during normal running it operates as a pure 1-$\phi$ motor with **lower power factor**, **lower efficiency**, and **pulsating torque** (noise/vibration).
  - **Capacitor-Run (PSC) Motor:** Uses a single small capacitor optimized for running, resulting in **poor starting torque** and **low starting power factor**.
- **How to Overcome:**
  - Combine both designs into a **Capacitor-Start Capacitor-Run (Two-Value Capacitor) Motor**, using **two capacitors in parallel** ($C_s$ and $C_r$) in the auxiliary circuit:
    - At start: Both $C_s$ and $C_r$ are in circuit ($C_{\text{start}} = C_s + C_r$) for high starting torque.
    - At $\sim 75\text{–}80\%$ of $N_s$: A centrifugal switch opens $C_s$, leaving $C_r$ permanently connected for quiet, high-$\text{pf}$, efficient running.
- **Values of Capacitors Used:**
  - **Starting capacitor ($C_s$):** **Large value** ($\sim 50\text{–}300\ \mu\text{F}$), short-duty **electrolytic** capacitor to achieve near-$90^\circ$ phase shift and high starting torque.
  - **Running capacitor ($C_r$):** **Small value** ($\sim 2\text{–}20\ \mu\text{F}$), continuous-duty **oil-filled / paper / polypropylene** capacitor to maintain balanced 2-$\phi$ operation at rated load.

#### 10. **(p. 14, Q.4 (c) — Odd Semester Exam 2023 (20 Series))** A 1-$\varphi$ induction motor is not self-started; how can it be made self-started? How the directional rotation of a 1-$\varphi$ capacitor start and run motor can be reversed?

*(Exact duplicate also on: p. 7, (c) (Topic-Wise PYQ, Series 20))*

- **How to Make It Self-Starting:**
  - Add a second stator winding (**auxiliary/starting winding**) placed **$90^\circ$ electrical apart** from the main winding.
  - Introduce a **phase difference** between $I_m$ and $I_a$ (using a resistor, capacitor, or shading coil) so the two fields combine to produce a **rotating magnetic field** at standstill.
- **How to Reverse Direction of Rotation:**
  - Interchange the terminal connections of **either** the **main winding** **or** the **auxiliary winding** (but **not both**).
  - This reverses the phase sequence between the two windings, reversing the rotating magnetic field and motor rotation.
  - *(Note: For a capacitor-start motor, reversal must be done at standstill or below centrifugal-switch cut-in speed.)*

#### 11. **(p. 7, d) — Topic-Wise PYQ, Series 19)** With neat diagram, explain the working principle of capacitor start and run motor.

- **Circuit Diagram:**
  ```text
       L1 ──┬──────────────────────┬───────────────────┐
            │                      │                   │
       ┌────┴────┐            ┌────┴────┐         ┌────┴────┐
       │  Main   │            │   Aux.  │         │  Aux.   │
       │ Winding │            │ Winding │         │(shared) │
       └────┬────┘            └────┬────┘         └─────────┘
            │                  ┌───┴───┐
            │                  │       │
            │                [ C_r ] [ C_s ]
            │                (Run)   (Start)
            │                  │       │
            │                  │     / (Centrifugal Switch)
            │                  └───┬───┘
       L2 ──┴──────────────────────┴───────────────────
  ```
  *(Main winding in parallel with the Auxiliary winding branch; Auxiliary branch has $C_r$ in parallel with the series combination of $C_s$ and Centrifugal Switch $S$.)*
- **Working Principle:**
  1. **At Starting:** The centrifugal switch $S$ is closed, so $C_{\text{total}} = C_s + C_r$ is in series with the auxiliary winding. $I_a$ leads $I_m$ by nearly $90^\circ$, creating a strong rotating magnetic field and **high starting torque**.
  2. **At Running ($\sim 75\%$ $N_s$):** Centrifugal switch $S$ opens, disconnecting $C_s$. Only the continuous-duty capacitor $C_r$ remains in series with the auxiliary winding.
  3. **Steady-State Operation:** The motor runs almost like a balanced **two-phase motor**, giving **high power factor**, **high efficiency**, **higher overload capacity**, and **quiet, vibration-free operation**.

#### 12. **(p. 7, Q.8 (a) — Topic-Wise PYQ, Series 17)** How a single phase induction motor is made self-starting? Describe any two methods of making a single phase induction motor self-starting.

- **Principle:** A rotating magnetic field is created at standstill by splitting the single-phase supply into two out-of-phase currents in two windings spaced $90^\circ$ electrically apart.
- **Two Methods:**
  1. **Split-Phase (Resistance-Start) Method:**
     - Main winding has low $R$ and high $X$; auxiliary winding has **high $R$** and low $X$.
     - $I_a$ leads $I_m$ by $\sim 25^\circ\text{–}30^\circ$, producing moderate starting torque. A centrifugal switch disconnects the auxiliary winding at $\sim 75\%$ speed.
  2. **Capacitor-Start Method:**
     - A large electrolytic capacitor $C_s$ is connected in series with the auxiliary winding so $I_a$ leads $I_m$ by nearly **$90^\circ$**.
     - Produces **very high starting torque** ($T_{\text{st}} \propto \sin 90^\circ = 1$) with lower starting current. A centrifugal switch disconnects the auxiliary branch after starting.

#### 13. **(p. 7, Q.8 (b) — Topic-Wise PYQ, Series 16)** How the directional rotation of a capacitor start and run 1-$\varphi$ motor can be reversed? Explain with necessary sketch.

- **Principle:** Reversing the polarity of **either** the main winding **or** the auxiliary winding reverses the phase order of $I_m$ and $I_a$, reversing the rotating magnetic field.
- **Connection Diagram (Reversing Auxiliary Winding):**
  ```text
       Forward:                          Reverse (Aux. leads swapped):
       L1 ──┬──────────┬── Aux ── C ┐    L1 ──┬──────────┬── C ── Aux ┐
            │          │            │         │          │            │
          Main         │            │       Main         │            │
            │          └────────────┘         │          └────────────┘
       L2 ──┴───────────────────────┘    L2 ──┴───────────────────────┘
       (Swap A1-A2 terminals of Aux. winding while keeping M1-M2 fixed)
  ```
  *(In a capacitor-start capacitor-run motor, the two terminals of the auxiliary winding branch—or the two terminals of the main winding—are interchanged across the supply lines $L_1, L_2$.)*

#### 14. **(p. 7, Q.8 (c) — Topic-Wise PYQ, Series 15)** How can the direction of rotation of a capacitor start induction motor be reversed?

→ *Very similar to Q.10 & Q.13 above — interchange the connections of either the main winding or the auxiliary winding (not both), while the motor is at standstill (so the centrifugal switch is closed).*

#### 15. **(p. 70, Q.No.3 (Top Slip) — CT(1) on EEE-3107)** A $250\text{ W}$, $230\text{ V}$, $50\text{ Hz}$ capacitor start motor has the following constant for main and auxiliary windings: main winding $Z_m = (4.5+j3.7)\text{ ohm}$, auxiliary winding $Z_a = (9.5+j3.5)\text{ ohm}$. Determine the value of the starting capacitor that will place the main and auxiliary winding currents in quadrature at starting.

- **Given:** $f = 50\text{ Hz}$, $Z_m = 4.5 + j3.7\ \Omega$, $Z_a = 9.5 + j3.5\ \Omega$.
- **Quadrature Condition ($\theta_m - \theta_a = 90^\circ$):**
  - Main winding current lags $V$ by $\theta_m$, where $\tan\theta_m = \frac{X_m}{R_m}$.
  - With starting capacitor $C$ in series, $Z_{a,\text{tot}} = R_a + j(X_a - X_C)$, so $I_a$ has phase angle $\theta_a$ with $\tan\theta_a = \frac{X_a - X_C}{R_a}$.
  - For $I_a$ to lead $I_m$ by $90^\circ$ ($\theta_a = \theta_m - 90^\circ$):
    $$\tan\theta_a = \tan(\theta_m - 90^\circ) = -\cot\theta_m = -\frac{R_m}{X_m}$$
  - Equating the two expressions for $\tan\theta_a$:
    $$\frac{X_a - X_C}{R_a} = -\frac{R_m}{X_m} \implies X_C - X_a = R_a \frac{R_m}{X_m} \implies X_C = X_a + R_a \frac{R_m}{X_m}$$
- **Calculation:**
  $$X_C = 3.5 + 9.5 \times \frac{4.5}{3.7} = 3.5 + 11.554 = 15.054\ \Omega$$
  $$C = \frac{1}{2\pi f X_C} = \frac{1}{2\pi (50)(15.054)} = \frac{1}{4729.37} = 2.1144 \times 10^{-4}\text{ F} = \mathbf{211.44\ \mu\text{F}}$$

#### 16. **(p. 71, Q.No.2 (Block 3) — CT(2) on EEE-3107)** How the directional rotation of a capacitor start and run motor can be reversed? Show the corresponding connection diagram.

→ *Very similar to Q.13 above — see answer and sketch in Q.13.*

---

### **Additional 1-Phase Induction Motor Questions from Bundled EEE 321 / 321C Papers**

> [!abstract]- Core Concepts: Fractional-HP Motors, Comparison & Special Types
> - **Fractional Horsepower (FHP) Motor:** A motor built in a frame smaller than that of a continuous open-type 1 hp, 1700–1800 rpm motor (typically rated $< 1\text{ hp}$).
> - **1-$\phi$ vs. 3-$\phi$ IM:** For the same frame size and speed, a 1-$\phi$ IM has lower power rating, lower efficiency, lower power factor, pulsating torque, and requires external starting means.
> - **Shaded-Pole Motor:** Salient-pole stator with a short-circuited copper shading ring on part of each pole; flux shifts from unshaded to shaded portion, giving very low starting torque.
> - **Reluctance-Start Motor:** Stepped air-gap under each pole (wider gap on one half); flux in the wider-gap half leads flux in the narrower-gap half, shifting the field toward the narrower gap.

#### 17. **(p. 53, Q.7 (b) — 5th Semester Exam 2008 (EEE 321))** What is meant by fractional horse power motor?

- A **fractional horsepower (FHP) motor** is an electric motor with a continuous output power rating of **less than 1 horsepower ($< 746\text{ W}$)** (formally, built in a frame smaller than a standard 1 hp, 4-pole, 1800 rpm open-frame motor).
- Most FHP motors are **single-phase induction motors** (split-phase, capacitor-start, PSC, shaded-pole) or universal motors designed for domestic and light commercial appliances.

#### 18. **(p. 53, Q.7 (c) — 5th Semester Exam 2008 (EEE 321))** A $230\text{ V}$, $50\text{ Hz}$, 4-pole capacitor start single phase induction motor has the following constants and losses:

$r_1 = 2.10\ \Omega$, $x_1 = 3.00\ \Omega$, $r_2 = 4.00\ \Omega$, $x_2 = 3.00\ \Omega$, $x_m = 70\ \Omega$; core loss = $48\text{ watts}$; friction and windage loss = $20\text{ watts}$. For a slip of $0.05$, compute the stator current, p.f. and power output, torque and efficiency when this motor running with rated voltage and frequency with its auxiliary winding open.

*(Nearly identical variant also on: p. 57, Q.8 (c) (5th Semester Exam 2006))*

- **Given:** $V = 230\text{ V}$, $f = 50\text{ Hz}$, $P = 4$, $s = 0.05$, $P_{\text{core}} = 48\text{ W}$, $P_{\text{fw}} = 20\text{ W}$.
- **Synchronous & Rotor Speeds:**
  $$N_s = \frac{120 \times 50}{4} = 1500\text{ rpm}, \quad \omega_s = \frac{2\pi(1500)}{60} = 157.08\text{ rad/s}, \quad \omega_m = 0.95 \times 157.08 = 149.23\text{ rad/s}$$
- **Forward & Backward Impedances:**
  - $\frac{r_2}{s} = \frac{4.00}{0.05} = 80\ \Omega$, $\quad \frac{r_2}{2-s} = \frac{4.00}{1.95} = 2.051\ \Omega$:
    $$Z_f = \frac{j70(80 + j3.00)}{80 + j(70 + 3.00)} = \frac{-210 + j5600}{80 + j73} = \frac{5603.94\angle 92.15^\circ}{108.30\angle 42.38^\circ} = 51.74\angle 49.77^\circ = 33.421 + j39.503\ \Omega$$
    $$Z_b = \frac{j70(2.051 + j3.00)}{2.051 + j73} = \frac{-210 + j143.59}{2.051 + j73} = \frac{254.40\angle 145.64^\circ}{73.03\angle 88.39^\circ} = 3.484\angle 57.25^\circ = 1.885 + j2.930\ \Omega$$
- **Total Impedance, Stator Current & Power Factor:**
  - $\frac{1}{2}Z_f = 16.711 + j19.751\ \Omega$, $\quad \frac{1}{2}Z_b = 0.942 + j1.465\ \Omega$
  $$Z_{\text{eq}} = (2.10 + j3.00) + (16.711 + j19.751) + (0.942 + j1.465) = 19.753 + j24.216\ \Omega$$
  $$|Z_{\text{eq}}| = \sqrt{19.753^2 + 24.216^2} = 31.251\ \Omega, \quad \phi = \tan^{-1}\!\left(\frac{24.216}{19.753}\right) = 50.80^\circ \implies Z_{\text{eq}} = 31.251\angle 50.80^\circ\ \Omega$$
  - **Stator Current:** $I_1 = \frac{230}{31.251} = \mathbf{7.36\text{ A}}$
  - **Power Factor:** $\cos(50.80^\circ) = \mathbf{0.632\text{ (lagging)}}$
- **Power, Torque & Efficiency:**
  - **Input Power:** $P_{\text{in}} = V I_1 \cos\phi = 230 \times 7.360 \times 0.6321 = 1070.0\text{ W}$
  - **Air-Gap Power:** $P_{\text{ag}} = (7.360)^2 \times \frac{1}{2}(33.421 - 1.885) = 54.166 \times 15.768 = 854.1\text{ W}$
  - **Converted Power:** $P_{\text{conv}} = (1 - 0.05) \times 854.1 = 811.4\text{ W}$
  - **Output Power:** $P_{\text{out}} = P_{\text{conv}} - P_{\text{core}} - P_{\text{fw}} = 811.4 - 48 - 20 = \mathbf{743.4\text{ W}}$
  - **Shaft Torque:** $T_{\text{sh}} = \frac{P_{\text{out}}}{\omega_m} = \frac{743.4}{149.23} = \mathbf{4.98\text{ N}\cdot\text{m}}$
  - **Efficiency:** $\eta = \frac{P_{\text{out}}}{P_{\text{in}}} \times 100\% = \frac{743.4}{1070.0} \times 100\% = \mathbf{69.48\%}$

#### 19. **(p. 55, Q.6 (b) — 5th Semester Exam (EEE 321))** What do you mean by fractional horse power motor? Discuss some of its applications and advantages.

*(Exact duplicate also on: p. 59, Q.8 (b) (5th Semester Exam 2004))*

- **Definition:** → *See Q.17 above.*
- **Applications:**
  - Domestic appliances: ceiling/table fans, refrigerators, washing machines, mixers, vacuum cleaners, hair dryers.
  - Office & light industrial: printers, small pumps, blowers, compressors, sewing machines, power tools.
- **Advantages:**
  - Operates directly on standard **single-phase domestic supply** ($220\text{–}240\text{ V}$).
  - **Compact, lightweight, and low cost** with simple construction and minimal maintenance.
  - Reliable and quiet operation for low-power drives.

#### 20. **(p. 56, Q.5 (b) — 5th Semester Exam 2006 (EEE 321C, 03 Series))** A $250\text{ watt}$, $150\text{ V}$, $50\text{ Hz}$ capacitor start motor has main and auxiliary winding impedances are $4.5+j2.0\ \Omega$ and $6.5+j3.1\ \Omega$ respectively. Find the value of the starting capacitance that will place the main and auxiliary winding currents in quadrature at starting.

- **Given:** $f = 50\text{ Hz}$, $Z_m = 4.5 + j2.0\ \Omega$, $Z_a = 6.5 + j3.1\ \Omega$.
- **Quadrature Condition** *(derived in Q.15)*: $\frac{X_a - X_C}{R_a} = -\frac{R_m}{X_m} \implies X_C = X_a + R_a \frac{R_m}{X_m}$
  $$X_C = 3.1 + 6.5 \times \frac{4.5}{2.0} = 3.1 + 14.625 = 17.725\ \Omega$$
  $$C = \frac{1}{2\pi f X_C} = \frac{1}{2\pi (50)(17.725)} = \frac{1}{5568.47} = 1.7958 \times 10^{-4}\text{ F} = \mathbf{179.58\ \mu\text{F}}$$

#### 21. **(p. 56, Q.5 (c) — 5th Semester Exam 2006 (EEE 321C, 03 Series))** Compare single phase induction motor with a polyphase induction motor having the same size and speed.

| Feature | Single-Phase Induction Motor | Polyphase (3-$\phi$) Induction Motor |
| :--- | :--- | :--- |
| **Self-Starting** | **Not** self-starting; needs auxiliary winding/device | **Self-starting** (inherent rotating field) |
| **Output Rating** | Lower ($\sim 50\%$ of 3-$\phi$ rating for same frame) | Higher power output |
| **Efficiency & PF** | Lower efficiency and lower power factor | Higher efficiency and higher power factor |
| **Torque** | Pulsating (due to backward field) | Smooth and constant |
| **Overload Capacity** | Lower | Higher |
| **Cost & Maintenance** | Higher cost per hp; centrifugal switch needs maintenance | Lower cost per hp; rugged, minimal maintenance |

#### 22. **(p. 56, Q.6 (c) — 5th Semester Exam 2006 (EEE 321C, 03 Series))** How is a rotating field set up in the reluctance-start motor? Compare this field with that set up in a shaded-pole motor.

- **Rotating Field in a Reluctance-Start Motor:**
  - Each salient pole is stepped so **one half has a wider air gap** (high reluctance, low inductance $L$) than the **other half** (narrow air gap, high inductance $L$).
  - Because the two halves are excited by the same winding, the flux in the **high-reluctance (wider gap)** portion has a smaller $L/R$ ratio and **leads** the flux in the **low-reluctance (narrower gap)** portion.
  - Thus, the magnetic field sweeps from the **wider-gap half toward the narrower-gap half**, creating a weak rotating field.
- **Comparison with Shaded-Pole Motor:**
  - **Shaded-pole motor:** Uses a short-circuited copper **shading ring** on part of a uniform-gap pole; induced ring current delays the flux in the shaded part, so the field sweeps from the **unshaded to the shaded** portion.
  - **Both motors:** Produce a weak, non-uniform (elliptical) rotating field with **very low starting torque**, **low efficiency**, and **fixed direction of rotation** (cannot be reversed electrically).

#### 23. **(p. 58, Q.8 (a) — 5th Semester Exam 2005 (EEE 321C))** Explain the double revolving field theory as applied to a single-phase induction motor.

→ *Very similar to Q.5 & Q.7 above — see answer to Q.5 and Q.7.*

#### 24. **(p. 58, Q.8 (b) — 5th Semester Exam 2005 (EEE 321C))** Classify single-phase induction motors in accordance with the method of starting. Discuss the capacitor-split phase type of motor with circuit diagram, phasor diagram at starting and a typical torque speed characteristic.

- **Classification by Starting Method:**
  1. Split-phase (resistance-start) motor
  2. Capacitor-start motor
  3. Permanent-split capacitor (capacitor-run) motor
  4. Capacitor-start capacitor-run (two-value capacitor) motor
  5. Shaded-pole motor & Reluctance-start motor
- **Capacitor-Start (Capacitor Split-Phase) Motor:**
  - **Circuit Diagram:** Main winding in parallel with (Auxiliary winding + Capacitor $C$ + Centrifugal switch $S$).
  - **Phasor Diagram at Starting:** Supply voltage $V$ is reference; $I_m$ lags $V$ by $\theta_m$ ($\sim 40^\circ$); $I_a$ leads $V$ by $\theta_a$ ($\sim 50^\circ$) so $\angle(I_a, I_m) \approx 90^\circ$; total starting current $I_{\text{st}} = I_m + I_a$.
  - **Torque–Speed Characteristic:**
    - Starts on the **"Main + Aux." curve** with **high starting torque** ($\sim 3\text{–}4\times$ full-load torque).
    - At $\sim 75\%$ $N_s$, the centrifugal switch opens, and torque drops onto the **"Main winding only" curve** to reach rated operating speed.

#### 25. **(p. 58, Q.8 (c) — 5th Semester Exam 2005 (EEE 321C))** A $400\text{ watt}$, $230\text{ V}$, $50\text{ Hz}$ capacitor start single-phase induction motor has the following standstill constants for the main and auxiliary windings.

Main winding: $Z_m = 8 + j6.8\ \text{ohm}$, Auxiliary winding: $Z_a = 17 + j6.0\ \text{ohm}$
Find the value of the starting capacitance that will place the main and auxiliary currents in quadrature at starting.

- **Given:** $f = 50\text{ Hz}$, $Z_m = 8 + j6.8\ \Omega$, $Z_a = 17 + j6.0\ \Omega$.
- **Quadrature Condition** *(derived in Q.15)*: $\frac{X_a - X_C}{R_a} = -\frac{R_m}{X_m} \implies X_C = X_a + R_a \frac{R_m}{X_m}$
  $$X_C = 6.0 + 17 \times \frac{8}{6.8} = 6.0 + 20.0 = 26.0\ \Omega$$
  $$C = \frac{1}{2\pi f X_C} = \frac{1}{2\pi (50)(26.0)} = \frac{1}{8168.14} = 1.2243 \times 10^{-4}\text{ F} = \mathbf{122.43\ \mu\text{F}}$$

#### 26. **(p. 59, Q.6 (a) — 5th Semester Exam 2004 (EEE 321C))** Explain why a single phase induction motor will not self start but will continue to run if started by an auxiliary means.

→ *Very similar to Q.1 & Q.4 above — see Q.1 (cross-field explanation) and Q.4 (double-revolving field explanation).*

#### 27. **(p. 61, Q.8 (a) (i) — 5th Semester Exam 2003 (EEE 321C))** Write short notes on the following: (i) Shaded pole induction motor.

- **Construction:** Salient-pole stator with a concentrated main coil; each pole face has a slot containing a short-circuited copper band called a **shading coil**. Rotor is a standard **squirrel cage**.
- **Working Principle:**
  - When AC excites the main coil, the rising flux induces a current in the shading coil that **opposes** the flux change (Lenz's law), delaying the flux in the shaded portion.
  - Thus, the magnetic flux axis sweeps across the pole face from the **unshaded portion to the shaded portion**, dragging the squirrel-cage rotor along with it.
- **Characteristics & Applications:**
  - **Very low starting torque**, low efficiency ($5\text{–}35\%$), simple/rugged, **non-reversible** rotation.
  - Used in small fans, hair dryers, clocks, record players, and toy motors ($< 50\text{ W}$).
