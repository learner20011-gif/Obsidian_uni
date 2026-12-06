# EEE 3111 — Reactive Compensation of Transmission Lines (QnA)

**Syllabus:** Methods of voltage control, Active and reactive power flow control in transmission lines. *(Also includes power system stability, swing equation, and SSR questions from the bundled EEE 4141 semester papers at the end so no question in the PDF is skipped.)*

> **Questions:** [[Q Reactive Compensation of Transmission Lines]]

---

### **Methods of Voltage Control, Active & Reactive Power Flow Control**

> [!abstract]- Core Concepts: Methods of Voltage Control, Active & Reactive Power Flow Control
> - **Decoupled Power Flow (Lossless Line $X \gg R$):**
>   - **Active Power:** $P_{12} = \frac{|V_1||V_2|}{X}\sin(\delta_1 - \delta_2) \implies$ controlled by **phase angle $\delta$** (governor/LFC, phase-shifting transformer, TCSC).
>   - **Reactive Power:** $Q_{12} = \frac{|V_1|(|V_1| - |V_2|\cos\delta)}{X} \approx \frac{|V_1|(|V_1| - |V_2|)}{X} \implies$ controlled by **voltage magnitude $|V|$** (AVR/excitation, tap-changer, shunt capacitor/reactor, SVC, synchronous condenser).
> - **Midpoint Var Compensation:** Placing a shunt compensator (SVC/STATCOM) at the midpoint of a line doubles the steady-state power limit: $P_{\max} = \frac{2 V^2}{X}\sin(\delta/2)$.
> - **FACTS Devices:** Power-electronic controllers for fast, flexible control of $V$, $X$, and $\delta$ (e.g., **SVC, TSC, TCSC, TCPST, UPFC, IPFC**).

#### 1. **(p. 10, Q.2 a) — Topic-Wise PYQ, Series 18)** How do we control active power flow and reactive power flow by tap changer of a transformer in a power system network?

- **Reactive Power ($Q$) Control (In-Phase Tap Changer / OLTC):**
  - Changing the turns ratio $n$ alters the secondary bus voltage magnitude $|V_2| = n |V_1|$.
  - Since $Q \propto |V_1| - |V_2|$, adjusting the tap ratio directly controls **voltage magnitude and reactive power flow** between buses.
- **Active Power ($P$) Control (Phase-Shifting / Regulating Transformer):**
  - A **quadrature/phase-shifting tap changer** injects a small voltage $\Delta V$ in quadrature ($90^\circ$) with the line-to-neutral voltage, shifting the bus phase angle $\delta$.
  - Since $P \propto \sin(\delta_1 - \delta_2)$, shifting $\delta$ controls **active power flow** across parallel lines or tie-lines.

#### 2. **(p. 10, Q.5 a) — Topic-Wise PYQ, Series 18)** How do you control active and reactive power injection into the power system network using a synchronous generator (SG)?

- **Active Power ($P$) Control:** Controlled by adjusting the **prime mover mechanical torque/power ($P_m$)** via the **steam/hydro governor (LFC loop)**, which changes the rotor torque angle $\delta$ ($P = \frac{E_f V_t}{X_s}\sin\delta$).
- **Reactive Power ($Q$) Control:** Controlled by adjusting the **DC field excitation current ($I_f$)** via the **Automatic Voltage Regulator (AVR)**, which changes the internal EMF $|E_f|$ ($Q = \frac{V_t(E_f\cos\delta - V_t)}{X_s}$). Over-excitation supplies $+Q$ (lagging); under-excitation absorbs $-Q$ (leading).

#### 3. **(p. 10, Q.7 (a) — Topic-Wise PYQ, Series 17)** Explain LFC and AVR control loops of a synchronous generator.

- **LFC (Load Frequency Control) Loop:**
  - Senses **frequency/speed deviation ($\Delta f$)** and tie-line power.
  - Acts slowly (seconds) on the **prime mover governor valve** to adjust mechanical power $P_m$, maintaining **system frequency** and **active power ($P$) balance**.
- **AVR (Automatic Voltage Regulator) Loop:**
  - Senses **generator terminal voltage ($|V_t|$)**.
  - Acts fast (milliseconds) on the **exciter field voltage ($V_f$)** to adjust internal EMF $E_f$, maintaining **terminal voltage** and **reactive power ($Q$) balance**.
- Because generator inertia is large and electrical time constants are small, **LFC and AVR are nearly decoupled**.

#### 4. **(p. 10, Q.7 (b) — Topic-Wise PYQ, Series 17)** For a reactive transmission line, prove the followings: (i) Real power flow between bus-1 and bus-2 is $P_{12} \propto \sin(\delta_1 - \delta_2)$ (ii) Reactive power flow between bus-1 and bus-2 is $Q_{12} \propto |V_1| - |V_2|$

- Let $\vec{V}_1 = |V_1|\angle\delta_1$, $\vec{V}_2 = |V_2|\angle\delta_2$, and line impedance $\vec{Z} = jX$ (lossless, $R = 0$).
- Line current: $\vec{I}_{12} = \frac{|V_1|\angle\delta_1 - |V_2|\angle\delta_2}{jX}$.
- Complex power leaving bus 1:
  $$S_{12} = \vec{V}_1 \vec{I}_{12}^* = |V_1|\angle\delta_1 \left(\frac{|V_1|\angle{-\delta_1} - |V_2|\angle{-\delta_2}}{-jX}\right) = \frac{|V_1|^2 - |V_1||V_2|\angle(\delta_1 - \delta_2)}{-jX}$$
  Expanding $\angle(\delta_1 - \delta_2) = \cos(\delta_1 - \delta_2) + j\sin(\delta_1 - \delta_2)$ and multiplying numerator and denominator by $j$ ($\frac{1}{-j} = j$):
  $$S_{12} = \frac{j\left[|V_1|^2 - |V_1||V_2|\cos(\delta_1 - \delta_2) - j|V_1||V_2|\sin(\delta_1 - \delta_2)\right]}{X}$$
  $$S_{12} = \frac{|V_1||V_2|\sin(\delta_1 - \delta_2)}{X} + j\frac{|V_1|^2 - |V_1||V_2|\cos(\delta_1 - \delta_2)}{X}$$
- **(i) Real Power:** $P_{12} = \frac{|V_1||V_2|}{X}\sin(\delta_1 - \delta_2) \implies \mathbf{P_{12} \propto \sin(\delta_1 - \delta_2)}$.
- **(ii) Reactive Power:** For small $\delta_1 - \delta_2$, $\cos(\delta_1 - \delta_2) \approx 1$:
  $$Q_{12} \approx \frac{|V_1|(|V_1| - |V_2|)}{X} \implies \mathbf{Q_{12} \propto |V_1| - |V_2|} \quad \text{(Proved)}$$

#### 5. **(p. 10, Q.3 (a) — Topic-Wise PYQ, Series 16)** Prove that the active power and reactive power flow into the power system network can be controlled by controlling the torque angle and excitation voltage of the synchronous generator.

→ *Same derivation as Q.4 above, replacing $V_1 \angle \delta_1$ with $E_f \angle \delta$ (excitation voltage & torque angle), $V_2 \angle \delta_2$ with $V_t \angle 0^\circ$ (terminal/bus voltage), and $X$ with $X_s$ (synchronous reactance):*
$$P = \frac{|E_f||V_t|}{X_s}\sin\delta \propto \sin\delta, \qquad Q = \frac{|V_t|(|E_f|\cos\delta - |V_t|)}{X_s} \approx \frac{|V_t|(|E_f| - |V_t|)}{X_s}$$
Hence, **$P$ is controlled by torque angle $\delta$** and **$Q$ is controlled by excitation voltage $|E_f|$**.

#### 6. **(p. 10, (b) — Topic-Wise PYQ, Series 16)** Explain the function of a tap changing transformer and regulating transformer in a power system.

- **Tap-Changing Transformer (OLTC):** Adjusts the turns ratio under load to vary **voltage magnitude** ($|V|$) and control **reactive power ($Q$) flow** and bus voltage profile.
- **Regulating Transformer:**
  - *In-phase regulating transformer:* Adds/subtracts a small in-phase voltage $\Delta V$ to regulate voltage magnitude.
  - *Phase-angle regulating transformer (PST):* Injects a quadrature voltage $\pm j\Delta V$ to shift phase angle $\delta$ and control **active power ($P$) flow** across parallel/loop paths.

#### 7. **(p. 11, (b) — Topic-Wise PYQ, Series 15)** Prove that the flow of reactive power on a transmission line is determined by the magnitude difference of terminal voltages.

→ *See Q.4 (part ii) above.*

#### 8. **(p. 18, Q.4 (c) — Odd Semester Exam 2023 (20 Series))** Explain the importance of voltage can be controlled in a power system. How can voltage be controlled using a synchronous condenser? *(Exact duplicate also on: p. 10, (c) (Topic-Wise PYQ, Series 20))*

- **Importance of Voltage Control:**
  1. **Consumer Equipment:** Motors lose torque/overheat at low voltage; lamps flicker or burn out at high voltage.
  2. **System Stability & Losses:** Low voltage increases current for the same $P$, raising $I^2 R$ losses and risking **voltage collapse**.
  3. **Insulation Safety:** Overvoltages stress transformer and line insulation.
- **Voltage Control Using a Synchronous Condenser:**
  - A **synchronous condenser** is an unloaded synchronous motor running at the receiving end.
  - **Over-excited:** Supplies leading reactive power ($+Q$) to **boost bus voltage** during heavy/lagging load.
  - **Under-excited:** Absorbs reactive power ($-Q$) to **lower bus voltage** during light load (Ferranti effect).

#### 9. **(p. 19, Q.3 a) — Odd Semester Exam 2021 (EEE 4141))** Illustrate the use of a thyristor-controlled series capacitor in a meshed system to regulate the power flow towards the deficit generation area. *(Exact duplicate also on: p. 10, Q.3 a) (Topic-Wise PYQ, Series 17))*

- In a meshed grid with two parallel paths (Line 1 and Line 2) feeding a deficit area, natural power divides inversely with line reactance ($P_1/P_2 = X_2/X_1$).
- Installing a **TCSC** in series with one line (say Line 1) inserts a controllable capacitive reactance $-jX_C$, reducing its net reactance to $X_{\text{eff}} = X_1 - X_C$.
- Because $P_1 = \frac{V_1 V_2}{X_1 - X_C}\sin\delta$, decreasing $X_{\text{eff}}$ **increases power flow** through Line 1 toward the deficit area without overloading the parallel path.

#### 10. **(p. 19, Q.3 b) — Odd Semester Exam 2021 (EEE 4141))** Illustrate the role of shunt compensation for improving the transient stability margin. *(Exact duplicate also on: p. 10, Q.3 b) (Topic-Wise PYQ, Series 17))*

- Connecting a controllable **shunt compensator (SVC/STATCOM)** at the **midpoint** of a transmission line supports the midpoint voltage ($V_m \approx V$).
- This effectively splits the line into two halves ($X/2$ each), doubling the maximum transmissible power from $P_{\max} = \frac{V^2}{X}$ to **$P_{\max}' = \frac{2V^2}{X}\sin(\delta/2)$**.
- On the $P\text{–}\delta$ curve, the higher post-fault power-angle curve **greatly increases the decelerating area ($A_2$)** in the Equal Area Criterion, improving the **transient stability margin** and critical clearing angle.

#### 11. **(p. 19, Q.3 c) — Odd Semester Exam 2021 (EEE 4141))** Demonstrate how series compensation can be used to damp out the power oscillation of an underdamped system with necessary diagrams. *(Exact duplicate also on: p. 10, Q.3 c) (Topic-Wise PYQ, Series 17))*

- During a disturbance, the generator rotor angle $\delta$ oscillates ($\frac{d\delta}{dt} = \Delta\omega \ne 0$).
- **Bang-Bang / Modulated TCSC Control:**
  - When $\Delta\omega > 0$ ($\delta$ increasing, accelerating): TCSC **decreases $X_{\text{eff}}$** (inserts maximum $X_C$) $\implies P_e$ **increases** $\implies$ decelerates the rotor ($P_m - P_e < 0$).
  - When $\Delta\omega < 0$ ($\delta$ decreasing, decelerating): TCSC **increases $X_{\text{eff}}$** (reduces $X_C$) $\implies P_e$ **decreases** $\implies$ reduces overshooting.
  - This provides **positive damping torque** in phase with $\Delta\omega$, rapidly damping out power oscillations.

#### 12. **(p. 19, Q.4 a) — Odd Semester Exam 2021 (EEE 4141))** Show how injecting voltage perpendicular to line current can control the real power flow. *(Exact duplicate also on: p. 10, Q.4 a) (Topic-Wise PYQ, Series 17))*

- Let a series FACTS device (like SSSC) inject a voltage $\vec{V}_q$ **perpendicular ($90^\circ$) to the line current $\vec{I}$**: $\vec{V}_q = \pm j X_q \vec{I}$.
- Since $\vec{V}_q \perp \vec{I}$, the device exchanges **zero real power** ($P_q = \text{Re}(\vec{V}_q \vec{I}^*) = 0$) and emulates a pure reactance $\pm jX_q$ in series with the line reactance $X$.
- The net line reactance becomes $X_{\text{eff}} = X \pm X_q$, so real power flow $P = \frac{V_1 V_2}{X \pm X_q}\sin\delta$ is directly controlled.

#### 13. **(p. 19, Q.4 b) — Odd Semester Exam 2021 (EEE 4141))** Find the limiting condition on real power transmission through a radial system for maintaining voltage stability. *(Exact duplicate also on: p. 10, Q.4 b) (Topic-Wise PYQ, Series 17))*

- Consider a lossless radial line of reactance $X$ feeding a load $P + jQ$ ($Q = P\tan\phi$) at receiving-end voltage $V$ from a constant source $E$:
  $$P = \frac{E V}{X}\sin\delta \implies \sin\delta = \frac{PX}{EV}, \qquad Q = \frac{V(E\cos\delta - V)}{X} \implies \cos\delta = \frac{QX + V^2}{EV}$$
- Eliminating $\delta$ using $\sin^2\delta + \cos^2\delta = 1$:
  $$\left(\frac{PX}{EV}\right)^2 + \left(\frac{QX + V^2}{EV}\right)^2 = 1 \implies P^2 X^2 + Q^2 X^2 + 2QXV^2 + V^4 = E^2 V^2$$
  $$V^4 + (2QX - E^2)V^2 + (P^2 + Q^2)X^2 = 0$$
- For real positive $V^2$ (voltage stability), the discriminant of this quadratic in $V^2$ must be $\ge 0$:
  $$(2QX - E^2)^2 - 4(P^2 + Q^2)X^2 \ge 0 \implies E^4 - 4E^2 QX - 4P^2 X^2 \ge 0$$
- At unity power factor ($Q = 0$): $E^4 - 4 P^2 X^2 \ge 0 \implies \mathbf{P_{\max} = \frac{E^2}{2X}}$ (occurring at critical voltage $V_{\text{cr}} = \sqrt{\frac{E^2}{2}} = \frac{E}{\sqrt{2}}$ and load impedance $Z_L = X$).
- In general (substituting $Q = P\tan\phi$):
  $$4P^2 X^2 + 4E^2 X \tan\phi \cdot P - E^4 \le 0$$
  Solving the quadratic for the positive root:
  $$P_{\max} = \frac{-4E^2 X \tan\phi + \sqrt{16E^4 X^2 \tan^2\phi + 16 E^4 X^2}}{8X^2} = \frac{E^2}{2X}\left(\sqrt{1 + \tan^2\phi} - \tan\phi\right) = \mathbf{\frac{E^2}{2X}\frac{\cos\phi}{1 + \sin\phi}}$$

#### 14. **(p. 19, Q.4 c) — Odd Semester Exam 2021 (EEE 4141))** Illustrate the basic implementation of phase angle regulator can make it theoretically possible to keep the power at its maximum value at any angle. *(Exact duplicate also on: p. 10, Q.4 c) (Topic-Wise PYQ, Series 17))*

- A Phase Angle Regulator (PAR / TCPST) injects a controllable phase shift $\alpha$ in series with the line, changing the effective transmission angle from $\delta$ to $(\delta + \alpha)$:
  $$P = \frac{V_1 V_2}{X}\sin(\delta + \alpha)$$
- By dynamically adjusting $\alpha = 90^\circ - \delta$ (so $\delta + \alpha = 90^\circ$), $\sin(\delta + \alpha) = 1$ for any $\delta$, theoretically keeping $P$ at its maximum $P_{\max} = \frac{V_1 V_2}{X}$ across all angles.

#### 15. **(p. 21, Q.3 (a) — Odd Semester Exam 2020 (EEE-4141))** How control of active power flow between the buses can be achieved using a phase shifting transformer (PST)? Describe with mathematical expressions and necessary waveforms. *(Exact duplicate also on: p. 11, Q.3 (a) (Topic-Wise PYQ, Series 16))*

- **Construction:** A PST combines an **exciting transformer** (star/delta) and a **series booster transformer** to inject a quadrature voltage $\Delta \vec{V} = j k \vec{V}_1$ perpendicular to $\vec{V}_1$, producing $\vec{V}_1' = \vec{V}_1 + \Delta \vec{V}$ shifted by angle $\alpha = \tan^{-1}(k)$.
- **Mathematical Expression:**
  $$P = \frac{|V_1'||V_2|}{X}\sin(\delta_1 - \delta_2 + \alpha)$$
- **Effect on $P\text{–}\delta$ Curve:** Shifts the sinusoidal $P\text{–}\delta$ curve horizontally by $-\alpha$, allowing independent control of active power flow between buses even when $\delta_1 = \delta_2$.

#### 16. **(p. 22, Q.5 (a) — Odd Semester Exam 2020 (EEE-4141))** Draw a block/ circuit diagram and explain the essential parts of a Flexible AC Transmission System. Justify the word "flexible" in the title of such a system. *(Exact duplicate also on: p. 11, Q.5 (a) (Topic-Wise PYQ, Series 16))*

- **Block Diagram:**
  ```
  AC Line ---> [Measurement (PT/CT)] ---> [FACTS Controller / DSP]
                                                 |
                                        [Gate Firing / PWM]
                                                 v
  AC Line <--- [Coupling Transformer] <--- [Power Electronic Converter (Thyristor/VSC)]
  ```
- **Essential Parts:**
  1. **Power Electronic Converter / Switching Stage** (Thyristors for SVC/TCSC; IGBTs/GTOs for STATCOM/UPFC).
  2. **Energy Storage / Passive Elements** (DC-link capacitor, reactor, or capacitor bank).
  3. **Coupling Transformer** (series, shunt, or both).
  4. **Measurement & Control System** (sensors, PLL, DSP controller).
- **Why "Flexible":** Unlike slow mechanical switches/tap-changers, FACTS controllers use fast solid-state electronics to **rapidly and continuously adapt** line impedance ($X$), voltage ($V$), and phase angle ($\delta$) in real time to accommodate changing loads, faults, and renewable intermittency.

#### 17. **(p. 22, Q.5 (b) — Odd Semester Exam 2020 (EEE-4141))** "Var compensation technique is more effective when it is connected at the midpoint of the HVAC transmission line"- Justify this statement with mathematical expression and associated power angle curve. *(Exact duplicate also on: p. 11, Q.5 (b) (Topic-Wise PYQ, Series 16))*

- For an uncompensated line of reactance $X$ with $|V_1| = |V_2| = V$:
  $$P_{\text{uncomp}} = \frac{V^2}{X}\sin\delta \implies P_{\max} = \frac{V^2}{X}\text{ (at }\delta = 90^\circ\text{)}$$
- With an ideal **midpoint Var compensator** holding midpoint voltage $|V_m| = V$ (splitting the line into two halves of $X/2$ each, with angle $\delta/2$ across each half):
  $$P_{\text{comp}} = \frac{V \cdot V}{X/2}\sin\left(\frac{\delta}{2}\right) = \mathbf{\frac{2V^2}{X}\sin\left(\frac{\delta}{2}\right)}$$
- **Result:** Peak power doubles to $\mathbf{P_{\max}' = \frac{2V^2}{X}}$ (occurring at $\delta = 180^\circ$), and the $P\text{–}\delta$ curve is much higher and broader, maximizing both transfer capacity and stability.

#### 18. **(p. 22, Q.5 (c) — Odd Semester Exam 2020 (EEE-4141))** What are the causes of power oscillation? How can power oscillation damping be achieved using the controllable series compensation technique? Explain showing necessary waveforms.

- **Causes of Power Oscillation:** Sudden load changes, line switching/tripping, short-circuit faults, and generator outages that disturb the $P_m = P_e$ equilibrium, causing the rotor angle $\delta$ to swing at electromechanical frequencies ($0.2\text{–}2\text{ Hz}$).
- **Damping via Controllable Series Compensation (TCSC):** → *See Q.11 above (modulating $X_{\text{eff}}$ in phase with rotor speed deviation $\Delta\omega$ so $P_e$ opposes the swing, causing the $\delta(t)$ and $P(t)$ waveforms to decay exponentially).*

#### 19. **(p. 24, Q.5 (a) — Odd Semester Exam 2019 (EEE 4141))** Briefly describe the importance of voltage control. Voltage control equipment is generally located at more than one point- why? *(Exact duplicate also on: p. 11, Q.5. (a) (Topic-Wise PYQ, Series 15))*

- **Importance of Voltage Control:** → *See Q.8 (first part) above.*
- **Why Located at Multiple Points:**
  - A power network has **diverse feeders, varying load densities, and distributed reactive power losses ($I^2 X$)**.
  - Controlling voltage at the generating station alone cannot keep all remote buses within $\pm 5\text{–}6\%$ (raising generator voltage enough for the farthest bus would overvolt nearby buses). Therefore, OLTCs, shunt capacitors, and SVCs are placed at **generating stations, transmission substations, and distribution feeders**.

#### 20. **(p. 24, Q.5 (b) — Odd Semester Exam 2019 (EEE 4141))** Explain the voltage stability phenomenon of a simple radial system network with necessary equations and graphs. *(Exact duplicate also on: p. 11, Q.5. (b) (Topic-Wise PYQ, Series 15))*

- For a radial line ($X$) feeding load $P$ at voltage $V$ from source $E$:
  - $P = \frac{E V}{X}\sin\delta$ and $Q = \frac{V(E\cos\delta - V)}{X}$.
  - Plotting $V$ vs. $P$ gives the **nose curve (P–V curve)**: as $P$ increases, $V$ drops slowly along the upper (stable) branch until reaching the **nose point ($P_{\max} = \frac{E^2}{2X}\frac{\cos\phi}{1+\sin\phi}$)** at $V_{\text{cr}}$.
  - Beyond $P_{\max}$, no equilibrium exists and the system suffers **voltage collapse**.

#### 21. **(p. 26, Q.8 (b) — Odd Semester Exam 2018 (EEE 4141))** Define FACTS. Why FACTS is used in AC transmission system?

- **FACTS (Flexible AC Transmission System):** An AC transmission system incorporating power-electronic-based controllers to enhance controllability and increase power transfer capability.
- **Why Used:**
  1. Increase power transfer up to thermal limits without building new lines.
  2. Control active and reactive power flow independently.
  3. Improve transient & dynamic stability and damp power oscillations.
  4. Support bus voltage and prevent voltage collapse.

#### 22. **(p. 26, Q.8 (c) — Odd Semester Exam 2018 (EEE 4141))** what are the functions of the followings (i) IPFC, (ii) TCSC, (iii) TCPST and (iv) UPFC.

- **(i) IPFC (Interline Power Flow Controller):** Multiple series VSCs sharing a common DC link; transfers **real power between parallel lines** and independently controls $P$ and $Q$ on multiple lines.
- **(ii) TCSC (Thyristor-Controlled Series Capacitor):** Varies **effective series line reactance $X_{\text{eff}}$** to control $P$ flow, damp oscillations, and mitigate SSR.
- **(iii) TCPST (Thyristor-Controlled Phase-Shifting Transformer):** Controls **phase angle $\delta$** rapidly to regulate active power flow and damp swings.
- **(iv) UPFC (Unified Power Flow Controller):** Combines shunt (STATCOM) and series (SSSC) VSCs via a common DC link; **simultaneously and independently controls $V$, $X$, and $\delta$** (all power flow parameters).

#### 23. **(p. 28, Q.8 (a) — Odd Semester Exam 2017 (EEE 4141))** Explain how reactive power can be compensated in FACTS using SVC.

- A **Static Var Compensator (SVC)** consists of a **Thyristor-Controlled Reactor (TCR)** in parallel with a **Thyristor-Switched Capacitor (TSC)** or fixed capacitor bank.
- By varying the thyristor firing angle $\alpha$ ($90^\circ \le \alpha \le 180^\circ$) of the TCR, the inductive current drawn by the reactor is continuously adjusted.
- **Net Reactive Power:** $Q_{\text{SVC}} = Q_C - Q_L(\alpha)$.
  - At **low voltage (heavy load):** TCR is off ($\alpha = 180^\circ$) and TSCs are switched on $\implies$ SVC **injects $+Q$** to boost voltage.
  - At **high voltage (light load):** TCR conducts ($\alpha \to 90^\circ$) $\implies$ SVC **absorbs $-Q$** to lower voltage.

#### 24. **(p. 28, Q.8 (b) — Odd Semester Exam 2017 (EEE 4141))** Define (i) TSC and (ii) UPFC.

- **(i) TSC (Thyristor-Switched Capacitor):** A shunt capacitor bank switched in/out in discrete steps using anti-parallel thyristors (at zero-voltage crossing) to provide **stepped reactive power ($+Q$) injection** without generating harmonics.
- **(ii) UPFC:** → *See Q.22 (iv) above.*

#### 25. **(p. 30, Q.8 (b) — 7th Semester Exam 2016 (EEE 4141))** What is AVR? Explain how AVR works to control reactive power in power system.

- **AVR (Automatic Voltage Regulator):** A closed-loop feedback controller that maintains a synchronous generator's terminal voltage constant by regulating its DC field excitation.
- **How it Controls $Q$:** When reactive load increases and $V_t$ drops, the AVR compares $V_t$ with $V_{\text{ref}}$, amplifies the error, and **increases exciter field current $I_f$**. This raises internal EMF $E_f$, causing the generator to **supply more reactive power ($+Q$)** until $V_t$ is restored.

#### 26. **(p. 30, Q.8 (c) — 7th Semester Exam 2016 (EEE 4141))** What is SMES? How SMES can control both active and reactive power to improve stability?

- **SMES (Superconducting Magnetic Energy Storage):** A system that stores electrical energy in the magnetic field of a **cryogenically cooled superconducting coil** ($E = \frac{1}{2} L I^2$) connected to the AC grid via a **Power Conditioning System (VSC/PCS)**.
- **4-Quadrant $P$ & $Q$ Control:**
  - The bidirectional converter independently controls active power **$P$** (charging/discharging the coil) and reactive power **$Q$** (via converter modulation) within milliseconds.
  - During a disturbance, SMES **absorbs excess $P$** when the generator accelerates ($\Delta\omega > 0$) and **injects $P$** when it decelerates ($\Delta\omega < 0$), while simultaneously supplying $Q$ to support bus voltage—rapidly damping oscillations and improving transient stability.

---

### **Additional Questions from Bundled EEE 4141 Papers (Power System Stability, Swing Equation & SSR)**

> [!abstract]- Core Concepts: Power System Stability, Swing Equation & SSR
> - **Swing Equation (SMIB):** $\frac{H}{\pi f}\frac{d^2\delta}{dt^2} = P_m - P_e$ (rad) or $\mathbf{\frac{H}{180 f}\frac{d^2\delta}{dt^2} = P_m - P_e}$ (elec. deg), where $M = \frac{GH}{180f}$ (or $\frac{H}{180f}$ in pu).
> - **Power Angle Equation:** $P_e = P_{\max}\sin\delta$, where $P_{\max} = \frac{|E'||V|}{X_{\text{eq}}}$.
> - **Equal Area Criterion:** System is transiently stable if **decelerating area $A_2 \ge$ accelerating area $A_1$**.
>   - Critical clearing angle: $\cos\delta_{cr} = \frac{P_m(\delta_{\max} - \delta_0) + P_{\max,\text{post}}\cos\delta_{\max} - P_{\max,f}\cos\delta_0}{P_{\max,\text{post}} - P_{\max,f}}$ (where $\delta_{\max} = \pi - \sin^{-1}(P_m/P_{\max,\text{post}})$; when $P_{\max,f} = 0$ and $P_{\max,\text{post}} = P_{\max}$, $\delta_{cr} = \cos^{-1}\left[(\pi - 2\delta_0)\sin\delta_0 - \cos\delta_0\right]$).
>   - Critical clearing time (for $P_e = 0$ during fault): $t_{cr} = \sqrt{\frac{4H(\delta_{cr} - \delta_0)}{\omega_s P_m}}$.
> - **Natural Frequency of Oscillation:** $\omega_n = \sqrt{\frac{\omega_s S_p}{2H}}\text{ rad/s}$, where $S_p = \frac{dP_e}{d\delta} = P_{\max}\cos\delta_0$ is the synchronizing power coefficient.

#### 27. **(p. 19, Q.1 a) — Odd Semester Exam 2021 (EEE 4141))** Conclude if the increases in the number of coherent machines improve the synchronous stability. Comment based on the swing equation of $n$-number of coherent machines

- For $n$ **coherent machines** (swinging together at the same $\delta$), their swing equations add to form a single equivalent machine:
  $$M_{\text{eq}}\frac{d^2\delta}{dt^2} = P_{m,\text{eq}} - P_{e,\text{eq}}, \qquad M_{\text{eq}} = \sum_{i=1}^n M_i = \frac{\sum G_i H_i}{180 f}$$
- **Conclusion:** Increasing the number of coherent machines **increases the total inertia constant ($M_{\text{eq}}$)** of the equivalent machine. Higher inertia reduces angular acceleration $\frac{d^2\delta}{dt^2}$ for a given power mismatch, thereby **improving synchronous (transient) stability**.

#### 28. **(p. 19, Q.1 b) — Odd Semester Exam 2021 (EEE 4141))** Analyze how synchronizing power coefficient can define the nature of damping of the rotor angle.

- Linearizing the swing equation around $\delta_0$ with damping $D$:
  $$\frac{2H}{\omega_s}\frac{d^2\Delta\delta}{dt^2} + D\frac{d\Delta\delta}{dt} + S_p \Delta\delta = 0, \qquad S_p = \left.\frac{dP_e}{d\delta}\right|_{\delta_0} = P_{\max}\cos\delta_0$$
- **Role of $S_p$:**
  - **$S_p > 0$ ($\delta_0 < 90^\circ$):** Roots have negative real parts (for $D > 0$); oscillations are **damped and stable**, with natural frequency $\omega_n = \sqrt{\frac{\omega_s S_p}{2H}}$ and damping ratio $\zeta = \frac{D}{2}\sqrt{\frac{\omega_s}{2 H S_p}}$.
  - **$S_p < 0$ ($\delta_0 > 90^\circ$):** One root is positive real; the rotor **loses synchronism monotonically (unstable)**.

#### 29. **(p. 19, Q.1 c) — Odd Semester Exam 2021 (EEE 4141))** Outline the algorithm to find out the swing equation of a multi-machine power system during fault and after clearing the fault, where, the line and transformer data, bus data, prefault load flow data and required generator data are given.

1. **Pre-Fault Load Flow:** Use given bus/load-flow data to find bus voltages $V_i\angle\theta_i$, generator currents $I_i = \frac{P_i - jQ_i}{V_i^*}$, and internal EMFs $E_i' = V_i + jX_{di}' I_i$.
2. **Convert Loads to Constant Admittances:** $y_{Li} = \frac{P_{Li} - jQ_{Li}}{|V_i|^2}$ and augment $Y_{\text{bus}}$ with $y_{Li}$ and $1/(jX_{di}')$.
3. **During-Fault $Y_{\text{bus}}$:** Short the faulted bus to reference (delete its row/column) and perform **Kron reduction** to get $Y_{\text{red}}^{\text{fault}}$ among internal generator nodes.
4. **During-Fault Swing Equation:** For each machine $i$, compute $P_{ei}^{\text{fault}} = \text{Re}\left(E_i'^* \sum_j Y_{ij}^{\text{fault}} E_j'\right)$ and solve $\frac{H_i}{\pi f}\ddot{\delta}_i = P_{mi} - P_{ei}^{\text{fault}}$.
5. **Post-Fault $Y_{\text{bus}}$:** Remove the faulted line from $Y_{\text{bus}}$, apply Kron reduction to get $Y_{\text{red}}^{\text{post}}$, compute $P_{ei}^{\text{post}}$, and continue solving the swing equations.

#### 30. **(p. 19, Q.2 a) — Odd Semester Exam 2021 (EEE 4141))** State some measures to improve the synchronous stability of a power system.

1. **High-speed circuit breakers & fast-acting relays** (reduce fault clearing time).
2. **Fast excitation systems (AVR)** and Power System Stabilizers (PSS).
3. **Series capacitors** (reduce net reactance $X$) and **shunt FACTS (SVC/STATCOM)**.
4. **Single-pole auto-reclosing** and **dynamic braking resistors**.
5. **Parallel transmission lines** and **steam-valve fast valving**.

#### 31. **(p. 19, Q.2 b) — Odd Semester Exam 2021 (EEE 4141))** Demonstrate the equal area criteria of synchronous stability and use the criteria to solve for the critical clearing angle.

- From the swing equation $M\frac{d^2\delta}{dt^2} = P_m - P_e$, multiplying by $2\frac{d\delta}{dt}$ and integrating from $\delta_0$ to $\delta$:
  $$\left(\frac{d\delta}{dt}\right)^2 = \frac{2}{M}\int_{\delta_0}^{\delta} (P_m - P_e)\,d\delta$$
- For stability, the rotor must come to rest ($\frac{d\delta}{dt} = 0$) at some $\delta_m \le \delta_{\max}$:
  $$\int_{\delta_0}^{\delta_{cr}} (P_m - P_{e,\text{fault}})\,d\delta = \int_{\delta_{cr}}^{\delta_{\max}} (P_{e,\text{post}} - P_m)\,d\delta \implies \mathbf{A_1 = A_2}$$
- **Critical Clearing Angle (for $P_{e,\text{fault}} = 0$, $P_{e,\text{post}} = P_{\max}\sin\delta$, $\delta_{\max} = \pi - \delta_0$):**
  $$P_m(\delta_{cr} - \delta_0) = \int_{\delta_{cr}}^{\pi - \delta_0} (P_{\max}\sin\delta - P_m)\,d\delta = P_{\max}\left[-\cos\delta\right]_{\delta_{cr}}^{\pi - \delta_0} - P_m(\pi - \delta_0 - \delta_{cr})$$
  Using $\cos(\pi - \delta_0) = -\cos\delta_0$ and $P_m\delta_{cr}$ canceling on both sides:
  $$P_m(\pi - 2\delta_0) = P_{\max}(\cos\delta_{cr} + \cos\delta_0) \implies \cos\delta_{cr} = \frac{P_m}{P_{\max}}(\pi - 2\delta_0) - \cos\delta_0$$
  Since $P_m = P_{\max}\sin\delta_0$:
  $$\cos\delta_{cr} = (\pi - 2\delta_0)\sin\delta_0 - \cos\delta_0 \implies \mathbf{\delta_{cr} = \cos^{-1}\left[(\pi - 2\delta_0)\sin\delta_0 - \cos\delta_0\right]}$$

#### 32. **(p. 19, Q.2 c) — Odd Semester Exam 2021 (EEE 4141))** **[figure Involved]** A power system is shown below having both terminal voltage and infinite bus voltage of 1 per unit. The delivered power is 0.8 per unit. If a three phase fault occurs on the power system at the transmission line as indicated in the following figure. Determine (i) the power angle equation and (ii) the swing equation during fault. Let $H = 5.00\text{ MJ/MVA}$.

![[attachments/fig_p19_q2_c.png]]

- **From Figure (Admittances marked):** $y_{13} = -j3.333$, $y_{23} = -j2.0$, $y_{30} = -j6.67$ (fault branch at bus 3), $y_{20} = -j2.857$.
- **Kron Reduction (eliminating bus 3):**
  $$y_{12,\text{fault}} = \frac{y_{13} \cdot y_{23}}{y_{13} + y_{23} + y_{30}} = \frac{(-j3.333)(-j2.0)}{-j(3.333 + 2.0 + 6.667)} = \frac{-6.666}{-j12.000} = -j0.5555\text{ pu}$$
  $$X_{12} = \frac{1}{0.5555} = 1.80\text{ pu}$$
- **(i) Power Angle Equation during fault** (with $|V_1| = |V_2| = 1.0\text{ pu}$):
  $$P_e = \frac{|V_1||V_2|}{X_{12}}\sin\delta = \frac{1.0 \times 1.0}{1.80}\sin\delta = \mathbf{0.556\sin\delta\text{ pu}}$$
- **(ii) Swing Equation during fault** ($H = 5.0$, $f = 50\text{ Hz}$, $P_m = 0.8\text{ pu}$):
  $$\frac{H}{180 f}\frac{d^2\delta}{dt^2} = P_m - P_e \implies \frac{5}{9000}\frac{d^2\delta}{dt^2} = 0.8 - 0.556\sin\delta \implies \mathbf{\frac{d^2\delta}{dt^2} = 1800(0.8 - 0.556\sin\delta)\text{ elec. deg/s}^2}$$

#### 33. **(p. 21, Q.1 (a) — Odd Semester Exam 2020 (EEE-4141))** Explain the different steps of a "step by step approach" of solving swing equation.

1. Divide time into small equal intervals $\Delta t$ (e.g., $0.05\text{ s}$).
2. At interval $n$, compute accelerating power $P_{a(n)} = P_m - P_{e(n)} = P_m - P_{\max}\sin\delta_n$.
3. Compute angular acceleration $\alpha_n = \frac{P_{a(n)}}{M}$ (for $n=0$ at discontinuity, use average $P_{a(0)} = \frac{1}{2}(P_{a(0^-)} + P_{a(0^+)})$).
4. Update angular speed change: $\Delta\omega_{n+1/2} = \Delta\omega_{n-1/2} + \alpha_n \Delta t$.
5. Update rotor angle: $\Delta\delta_{n+1} = \Delta\omega_{n+1/2} \Delta t$, and $\delta_{n+1} = \delta_n + \Delta\delta_{n+1}$.
6. Repeat steps 2–5 to plot the swing curve $\delta(t)$.

#### 34. **(p. 21, Q.1 (b) — Odd Semester Exam 2020 (EEE-4141))** **[figure Involved]** The single-line diagram of a power system is shown in the following figure. All the values are in per unit on a common base. The machine is delivering 1.0 pu power and both the terminal voltage and the infinite bus are 1.0 pu. Compute the power angle equation and the swing equation for the system under (i) pre-fault condition, (ii) during fault condition, and (iii) post-fault condition. Also plot the power angle curves under these operating conditions. Take $H = 5\text{ MJ/MVA}$ and $f = 50\text{ Hz}$.

![[attachments/fig_p21_q1_b.png]]

- **Find $E'$:**
  - External reactance: $X_{\text{ext}} = 0.1 + (0.4 \parallel 0.4) = 0.1 + 0.2 = 0.3\text{ pu}$.
  - From $P = \frac{|V_t||V_\infty|}{X_{\text{ext}}}\sin\theta_t = 1.0 \implies \frac{1\cdot 1}{0.3}\sin\theta_t = 1.0 \implies \sin\theta_t = 0.3 \implies \theta_t = 17.46^\circ$, so $\vec{V}_t = 1.0\angle 17.46^\circ = 0.9539 + j0.3000\text{ pu}$.
  - Line current:
    $$\vec{I} = \frac{\vec{V}_t - \vec{V}_\infty}{jX_{\text{ext}}} = \frac{(0.9539 + j0.3000) - 1.0}{j0.3} = \frac{-0.0461 + j0.3000}{j0.3} = 1.0 + j0.1535\text{ pu}$$
  - Internal EMF:
    $$\vec{E}' = \vec{V}_t + jX_d'\vec{I} = (0.9539 + j0.3000) + j0.2(1.0 + j0.1535) = 0.9232 + j0.5000 = \mathbf{1.050\angle 28.44^\circ\text{ pu}}$$
- **(i) Pre-fault:** $X_{\text{pre}} = 0.2 + 0.1 + 0.2 = 0.5\text{ pu} \implies P_{\max,\text{pre}} = \frac{1.050}{0.5} = 2.10\text{ pu}$.
  - Power angle eq.: $\mathbf{P_e = 2.10\sin\delta}$; Swing eq.: $\frac{5}{180 \times 50}\ddot{\delta} = 1.0 - 2.10\sin\delta \implies \mathbf{\ddot{\delta} = 1800(1.0 - 2.10\sin\delta)}$.
- **(ii) During fault (3-$\phi$ fault at midpoint F):** Eliminating bus 1 ($Y_{1E}=1/0.3, Y_{12}=1/0.4, Y_{10}=1/0.2$):
  $$X_{\text{fault}} = \frac{Y_{1E} + Y_{12} + Y_{10}}{Y_{1E} Y_{12}} = \frac{3.333 + 2.5 + 5.0}{3.333 \times 2.5} = \frac{10.833}{8.333} = 1.30\text{ pu} \implies P_{\max,\text{fault}} = \frac{1.050}{1.30} = 0.808\text{ pu}$$
  - Power angle eq.: $\mathbf{P_e = 0.808\sin\delta}$; Swing eq.: $\mathbf{\ddot{\delta} = 1800(1.0 - 0.808\sin\delta)}$.
- **(iii) Post-fault (faulted line cleared):** $X_{\text{post}} = 0.2 + 0.1 + 0.4 = 0.7\text{ pu} \implies P_{\max,\text{post}} = \frac{1.050}{0.7} = 1.50\text{ pu}$.
  - Power angle eq.: $\mathbf{P_e = 1.50\sin\delta}$; Swing eq.: $\mathbf{\ddot{\delta} = 1800(1.0 - 1.50\sin\delta)}$.
- **Plot:** Three sine curves with peaks $2.10$ (pre-fault), $1.50$ (post-fault), and $0.808$ (during fault) intersected by horizontal line $P_m = 1.0\text{ pu}$.

#### 35. **(p. 21, Q.1 (c) — Odd Semester Exam 2020 (EEE-4141))** A $50\text{ Hz}$, 4 pole turbogenerator rated $100\text{ MVA}$, $13.8\text{ KV}$ has an inertia constant of $10\text{ MJ/MVA}$. (i) Find the stored energy in the rotor at synchronous speed. (ii) If the input to the generator is suddenly raised to $60\text{ MW}$ for an electrical load of $50\text{ MW}$, find the rotor acceleration.

- **(i) Stored Energy:** $KE = G H = 100 \times 10 = \mathbf{1000\text{ MJ}}$.
- **(ii) Rotor Acceleration:**
  $$M = \frac{GH}{180 f} = \frac{100 \times 10}{180 \times 50} = \frac{1}{9}\text{ MJ}\cdot\text{s/elec. deg}$$
  $$\alpha = \frac{P_m - P_e}{M} = \frac{60 - 50}{1/9} = \mathbf{90\text{ elec. deg/s}^2}$$

#### 36. **(p. 21, Q.2 (a) — Odd Semester Exam 2020 (EEE-4141))** **[figure Involved]** Derive an expression of the critical clearing angle for the power system as shown in the following figure, when the system is subjected to a solid 3-$\phi$ fault at middle of the transmission line. What is meant by critical clearing time? Why it is important?

![[attachments/fig_p21_q2_a.png]]

- Let $P_{e,\text{fault}} = P_{\max,2}\sin\delta$ and $P_{e,\text{post}} = P_{\max,3}\sin\delta$, with $\delta_{\max} = \pi - \sin^{-1}(P_m / P_{\max,3})$.
- Applying Equal Area Criterion ($A_1 = A_2$):
  $$\int_{\delta_0}^{\delta_{cr}} (P_m - P_{\max,2}\sin\delta)\,d\delta = \int_{\delta_{cr}}^{\delta_{\max}} (P_{\max,3}\sin\delta - P_m)\,d\delta$$
  $$P_m(\delta_{cr} - \delta_0) + P_{\max,2}(\cos\delta_{cr} - \cos\delta_0) = P_{\max,3}(\cos\delta_{cr} - \cos\delta_{\max}) - P_m(\delta_{\max} - \delta_{cr})$$
  $$\mathbf{\delta_{cr} = \cos^{-1}\left[\frac{P_m(\delta_{\max} - \delta_0) + P_{\max,3}\cos\delta_{\max} - P_{\max,2}\cos\delta_0}{P_{\max,3} - P_{\max,2}}\right]}$$
- **Critical Clearing Time ($t_{cr}$):** The maximum time allowed to clear a fault without the generator losing synchronism. It is crucial for **setting protective relays and selecting circuit breaker operating speeds**.

#### 37. **(p. 21, Q.2 (b) — Odd Semester Exam 2020 (EEE-4141))** What assumptions need to be made during transient stability studies? What are the drawbacks of an equal-area criterion method for stability studies in power system?

- **Assumptions:** (1) Constant mechanical power $P_m$, (2) Constant internal EMF $E'$ behind $X_d'$, (3) Neglect damping and stator resistance, (4) Classical machine model (uniform rotor angle), (5) Loads represented as constant impedances.
- **Drawbacks of Equal Area Criterion:** Only applicable to **single-machine infinite bus (SMIB)** or two-machine systems; does **not directly give time** (only angles); cannot easily handle damping or detailed AVR/governor dynamics.

#### 38. **(p. 21, Q.2 (c) — Odd Semester Exam 2020 (EEE-4141))** A loss-free generator supplies $50\text{ MW}$ to an infinite bus, the steady-state limit of the system being $100\text{ MW}$. Determine whether the generator will remain in synchronism if the prime mover input is abruptly increased by $30\text{ MW}$.

- **Given:** $P_0 = 50\text{ MW}$ ($0.5\text{ pu}$), $P_{\max} = 100\text{ MW}$ ($1.0\text{ pu}$), $P_m' = 50 + 30 = 80\text{ MW}$ ($0.8\text{ pu}$ on $100\text{ MVA}$ base).
- $\delta_0 = \sin^{-1}(0.5) = 30^\circ$ ($0.5236\text{ rad}$); $\delta_1 = \sin^{-1}(0.8) = 53.13^\circ$ ($0.9273\text{ rad}$); $\delta_{\max} = 180^\circ - 53.13^\circ = 126.87^\circ$ ($2.2143\text{ rad}$).
- **Accelerating Area:**
  $$A_1 = \int_{\delta_0}^{\delta_1} (0.8 - \sin\delta)\,d\delta = 0.8(\delta_1 - \delta_0) + (\cos\delta_1 - \cos\delta_0) = 0.8(0.9273 - 0.5236) + (0.6 - 0.866) = 0.3230 - 0.2660 = \mathbf{0.0569\text{ pu}}$$
- **Available Decelerating Area:**
  $$A_2 = \int_{\delta_1}^{\delta_{\max}} (\sin\delta - 0.8)\,d\delta = (\cos\delta_1 - \cos\delta_{\max}) - 0.8(\delta_{\max} - \delta_1) = (0.6 - (-0.6)) - 0.8(2.2143 - 0.9273) = 1.2 - 1.0296 = \mathbf{0.1704\text{ pu}}$$
- Since **$A_2 > A_1$**, the generator **will remain in synchronism**.

#### 39. **(p. 21, Q.3 (b) — Odd Semester Exam 2020 (EEE-4141))** What are the causes of sub-synchronous resonance (SSR) in power system? What are the major impacts of SSR on power system operation? Briefly explain SSR phenomenon.

- **Cause:** Series capacitor compensation creates an electrical resonant frequency $f_{er} = f_0\sqrt{X_C/X_{\text{sys}}} < f_0$ (sub-synchronous). When $f_0 - f_{er}$ matches a **torsional natural frequency** of the turbine-generator shaft, **SSR** occurs.
- **Impacts:** Severe torsional shaft vibrations, **fatigue damage or shaft fracture** in steam turbogenerators, and generator tripping.
- **Phenomenon:** Electrical sub-synchronous currents induce oscillating electromagnetic torques at $f_0 - f_{er}$ that exchange energy with the mechanical shaft modes, creating self-excited or transient torque amplification.

#### 40. **(p. 21, Q.3 (c) — Odd Semester Exam 2020 (EEE-4141))** A generator with constant excitation supplies $30\text{ MW}$ trough a step-up transformer and a high voltage line to an infinite busbar. If the steady-state stability limit of the system is $60\text{ MW}$, estimate the maximum permissible sudden increase of generator output if the stability is to be maintained. Neglect resistances of the generator, transformer and transmission line.

- **Given:** $P_0 = 30\text{ MW}$, $P_{\max} = 60\text{ MW} \implies \delta_0 = \sin^{-1}(30/60) = 30^\circ$ ($0.5236\text{ rad}$).
- At the stability limit ($A_1 = A_2$), $\int_{\delta_0}^{\delta_1}(P_m' - P_{\max}\sin\delta)\,d\delta = \int_{\delta_1}^{\delta_{\max}}(P_{\max}\sin\delta - P_m')\,d\delta$, which simplifies to $P_m'(\delta_{\max} - \delta_0) = P_{\max}(\cos\delta_0 - \cos\delta_{\max})$.
- Substituting $P_m' = P_{\max}\sin\delta_1$ and $\delta_{\max} = \pi - \delta_1$ (so $\cos\delta_{\max} = -\cos\delta_1$):
  $$\sin\delta_1 (\pi - \delta_1 - 0.5236) = \cos(0.5236) + \cos\delta_1$$
- Solving numerically: $\delta_1 = 60.41^\circ \implies P_m' = 60\sin(60.41^\circ) = 52.18\text{ MW}$.
- **Maximum Permissible Sudden Increase:** $\Delta P = 52.18 - 30 = \mathbf{22.18\text{ MW}}$.

#### 41. **(p. 24, Q.6 (a) — Odd Semester Exam 2019 (EEE 4141))** Define (i) transient stability, (ii) dynamic stability, and (iii) steady-state stability with examples.

- **(i) Steady-State Stability:** Ability to maintain synchronism under **small, gradual load changes** (e.g., slow daily load ramp).
- **(ii) Transient Stability:** Ability to maintain synchronism after **large, sudden disturbances** (e.g., 3-$\phi$ short circuit, line/generator tripping).
- **(iii) Dynamic Stability:** Ability to maintain synchronism under small disturbances over a **longer period with automatic controllers (AVR/PSS/governor)** active (e.g., damping of low-frequency tie-line oscillations).

#### 42. **(p. 24, Q.6 (b) — Odd Semester Exam 2019 (EEE 4141))** For a single machine infinite bus system, prove that $\frac{H}{180 f}\frac{d^2\delta}{dt^2} = P_m - P_e$, where the symbols have their usual meanings.

- Rotor accelerating torque: $T_a = J\alpha_m = T_m - T_e$. Multiplying by mechanical angular speed $\omega_{sm}$:
  $$J\omega_{sm} \frac{d^2\theta_m}{dt^2} = P_m - P_e$$
- Stored kinetic energy is $KE = \frac{1}{2}J\omega_{sm}^2 = G H$, so the mechanical angular momentum is $M_m = J\omega_{sm} = \frac{2 G H}{\omega_{sm}}$.
- Converting mechanical angle $\theta_m$ to electrical angle $\theta_e = \frac{P}{2}\theta_m = \omega_s t + \delta$ (where $\frac{d^2\theta_e}{dt^2} = \frac{d^2\delta}{dt^2}$ and $\omega_s = \frac{P}{2}\omega_{sm} = 360 f\text{ elec. deg/s}$):
  $$M = \frac{2 G H}{\omega_s} = \frac{2 G H}{360 f} = \frac{G H}{180 f}\text{ MJ}\cdot\text{s/elec. deg}$$
- Dividing by base MVA $G$ to express $P_m, P_e$ in per unit:
  $$\mathbf{\frac{H}{180 f}\frac{d^2\delta}{dt^2} = P_m - P_e} \quad \text{(Proved)}$$

#### 43. **(p. 24, Q.6 (c) — Odd Semester Exam 2019 (EEE 4141))** Show that the maximum power that can be transmitted in the steady state with given reactance $X$ and the given internal voltages $E_G$ and $E_M$ is $P_{\max} = \frac{|E_G||E_M|}{X_{12}}$.

- From $P = \frac{|E_G||E_M|}{X_{12}}\sin\delta$ (derived in Q.4), the maximum value occurs when $\sin\delta = 1$ ($\delta = 90^\circ$), giving $\mathbf{P_{\max} = \frac{|E_G||E_M|}{X_{12}}}$.

#### 44. **(p. 24, Q.7 (a) — Odd Semester Exam 2019 (EEE 4141))** What are the assumptions are commonly made in transient stability studies for multi machine system.

→ *See Q.37 (first part) above.*

#### 45. **(p. 24, Q.7 (b) — Odd Semester Exam 2019 (EEE 4141))** Prove that $\delta_{cr} = \cos^{-1}((\pi - 2\delta_0)\sin\delta_0 - \cos\delta_0)$; where the symbols have their usual meaning.

→ *See Q.31 (second part) above.*

#### 46. **(p. 24, Q.7 (c) — Odd Semester Exam 2019 (EEE 4141))** **[figure Involved]** Single line diagram of the following figure shows a generator connected to an infinite bus. The machine delivering $1.0\text{ pu}$ power and both the terminal voltage and the infinite bus voltage are $1.0\text{ pu}$. A three phase fault occurs at point P. Determine the power angle equation for the system with the fault and the corresponding swing equation. Assume $H = 5\text{ MJ/MVA}$.

![[attachments/fig_p24_q7_c.png]]

- **From Figure:** $X_d' = 0.2$, $X_t = 0.2$, two parallel lines each $0.4$, fault at midpoint P.
- **Find $E'$:**
  - $X_{\text{ext}} = 0.2 + (0.4 \parallel 0.4) = 0.2 + 0.2 = 0.4\text{ pu}$.
  - $P = \frac{1\cdot 1}{0.4}\sin\theta_t = 1.0 \implies \sin\theta_t = 0.4 \implies \theta_t = 23.58^\circ$, so $\vec{V}_t = 1.0\angle 23.58^\circ = 0.9165 + j0.4000\text{ pu}$.
  $$\vec{I} = \frac{(0.9165 + j0.4000) - 1.0}{j0.4} = 1.0 + j0.2087\text{ pu}$$
  $$\vec{E}' = \vec{V}_t + j0.2\vec{I} = (0.9165 + j0.4000) + j0.2(1.0 + j0.2087) = 0.8748 + j0.6000 = \mathbf{1.061\angle 34.45^\circ\text{ pu}}$$
- **During-Fault Reactance:** Eliminating bus 1 ($Y_{1E} = 1/0.4 = 2.5, Y_{12} = 1/0.4 = 2.5, Y_{10} = 1/0.2 = 5.0$):
  $$X_{\text{fault}} = \frac{2.5 + 2.5 + 5.0}{2.5 \times 2.5} = \frac{10.0}{6.25} = 1.60\text{ pu} \implies P_{\max,\text{fault}} = \frac{1.061}{1.60} = 0.663\text{ pu}$$
- **Power Angle Eq.:** $\mathbf{P_e = 0.663\sin\delta}$; **Swing Eq. ($f=50\text{ Hz}$):** $\mathbf{\frac{d^2\delta}{dt^2} = 1800(1.0 - 0.663\sin\delta)}$.

#### 47. **(p. 26, Q.5 (d) — Odd Semester Exam 2018 (EEE 4141))** What are the significances of the swing curve of the machine?

- The swing curve ($\delta$ vs. $t$) directly shows whether the rotor angle **reaches a peak and oscillates back (stable)** or **increases continuously (unstable)**, and determines the **critical clearing time ($t_{cr}$)** for relay/breaker coordination.

#### 48. **(p. 26, Q.6 (a) — Odd Semester Exam 2018 (EEE 4141))** What do you mean by coherent machines? For any pair of non-coherent machine in a power system derive the swing equation.

- **Coherent Machines:** Machines that swing together ($\delta_1 - \delta_2 = \text{const}$) during a disturbance.
- **Non-Coherent Pair (1 & 2):** Subtracting $\frac{d^2\delta_2}{dt^2} = \frac{P_{m2} - P_{e2}}{M_2}$ from $\frac{d^2\delta_1}{dt^2} = \frac{P_{m1} - P_{e1}}{M_1}$ with $\delta_{12} = \delta_1 - \delta_2$:
  $$\frac{d^2\delta_{12}}{dt^2} = \frac{P_{m1} - P_{e1}}{M_1} - \frac{P_{m2} - P_{e2}}{M_2} = \frac{M_2 P_{m1} - M_1 P_{m2}}{M_1 M_2} - \frac{M_2 P_{e1} - M_1 P_{e2}}{M_1 M_2}$$
  Multiplying both sides by $M_{\text{eq}} = \frac{M_1 M_2}{M_1 + M_2}$:
  $$M_{\text{eq}}\frac{d^2\delta_{12}}{dt^2} = P_{m,\text{eq}} - P_{e,\text{eq}}$$
  where $P_{m,\text{eq}} = \frac{M_2 P_{m1} - M_1 P_{m2}}{M_1 + M_2}$, and $P_{e,\text{eq}} = \frac{M_2 P_{e1} - M_1 P_{e2}}{M_1 + M_2}$.

#### 49. **(p. 26, Q.6 (b) — Odd Semester Exam 2018 (EEE 4141))** Show that the angular frequency of the undamped oscillation in synchronous machine is given by $\omega_n = \sqrt{\frac{\omega_s S_p}{2H}}\text{ elec rad/s}$, where the symbols have their usual meaning.

- Linearizing the swing equation $\frac{2H}{\omega_s}\frac{d^2\Delta\delta}{dt^2} = -\Delta P_e = -S_p \Delta\delta$ around $\delta_0$:
  $$\frac{d^2\Delta\delta}{dt^2} + \left(\frac{\omega_s S_p}{2H}\right)\Delta\delta = 0$$
- Comparing with SHM $\ddot{x} + \omega_n^2 x = 0$ gives $\mathbf{\omega_n = \sqrt{\frac{\omega_s S_p}{2H}}\text{ elec. rad/s}}$. *(Proved)*

#### 50. **(p. 26, Q.6 (c) — Odd Semester Exam 2018 (EEE 4141))** Develop a formula to calculate the H constant from $WR^2$ and evaluate H for a nuclear generating unit rated at $1333\text{ MVA}$, $1800\text{ r/min}$ with $WR^2 = 5,820,000\text{ lb-ft}^2$.

- **Formula:** Converting $WR^2$ ($\text{lb-ft}^2$) to $\text{kg}\cdot\text{m}^2$ ($1\text{ lb-ft}^2 = 0.453592\text{ kg} \times (0.3048\text{ m})^2 = 0.04214\text{ kg}\cdot\text{m}^2$) and $\omega = \frac{2\pi N}{60}\text{ rad/s}$:
  $$KE = \frac{1}{2} J \omega^2 = \frac{1}{2}(0.04214\,WR^2)\left(\frac{2\pi N}{60}\right)^2 \times 10^{-6}\text{ MJ} = 2.31 \times 10^{-10}\,WR^2 N^2\text{ MJ}$$
  $$\mathbf{H = \frac{KE}{\text{MVA}} = \frac{2.31 \times 10^{-10}\,WR^2 N^2}{\text{MVA}}}$$
- **Evaluation:** $H = \frac{2.31 \times 10^{-10} \times 5,820,000 \times 1800^2}{1333} = \mathbf{3.27\text{ MJ/MVA}}$.

#### 51. **(p. 26, Q.7 (a) — Odd Semester Exam 2018 (EEE 4141))** What is dynamic stability? How does it differ from that of steady state stability and transient stability?

→ *See Q.41 above.*

#### 52. **(p. 26, Q.7 (b) — Odd Semester Exam 2018 (EEE 4141))** Describe equal area criteria for power system stability and hence derive the equation of critical clearing angle.

→ *See Q.31 above.*

#### 53. **(p. 26, Q.7 (c) — Odd Semester Exam 2018 (EEE 4141))** **[figure Involved]** A $50\text{ Hz}$ synchronous generator having inertia constant $H = 5\text{ MJ/MVA}$ and a direct axis transient reactance $X_d' = 0.3\text{ pu}$ is connected to an infinite bus through a purely reactive circuit as shown in the following figure. Reactances are marked on the diagram on a common system base. The generator is delivering real power $Pe = 0.8\text{ p.u.}$ and $Q = 0.074\text{ p.u.}$ to the infinite bus at a voltage of $v = 1\text{ p.u.}$ A temporary three-phase fault occurs at the sending end of the line at point F. When the fault is cleared, both lines are intact. Determine the critical clearing angle and the critical fault clearing time.

![[attachments/fig_p26_q7_c.png]]

- **Pre-fault Reactance:** $X = 0.3 + 0.2 + (0.3 \parallel 0.3) = 0.5 + 0.15 = 0.65\text{ pu}$.
- **Find $E'$:**
  $$\vec{I} = \left(\frac{P + jQ}{\vec{V}}\right)^* = \frac{0.8 - j0.074}{1.0\angle 0^\circ} = 0.8 - j0.074\text{ pu}$$
  $$\vec{E}' = \vec{V} + jX\vec{I} = 1.0 + j0.65(0.8 - j0.074) = 1.0 + 0.0481 + j0.520 = 1.0481 + j0.520 = 1.170\angle 26.39^\circ\text{ pu}$$
- **Power Limit & Angles:** $P_{\max} = \frac{1.170 \times 1.0}{0.65} = 1.80\text{ pu}$; $\delta_0 = 26.39^\circ$ ($0.4606\text{ rad}$); $\delta_{\max} = 180^\circ - 26.39^\circ = 153.61^\circ$ ($2.6810\text{ rad}$).
- **Critical Clearing Angle** ($P_e = 0$ during fault, both lines intact post-fault):
  $$\delta_{cr} = \cos^{-1}\left[\frac{0.8(2.6810 - 0.4606) + 1.80\cos(153.61^\circ)}{1.80}\right] = \cos^{-1}\left[\frac{1.7763 - 1.6124}{1.80}\right] = \cos^{-1}(0.0911) = \mathbf{84.77^\circ}\text{ (}1.4796\text{ rad)}$$
- **Critical Clearing Time:**
  $$t_{cr} = \sqrt{\frac{4H(\delta_{cr} - \delta_0)}{\omega_s P_m}} = \sqrt{\frac{4 \times 5 \times (1.4796 - 0.4606)}{2\pi(50) \times 0.8}} = \mathbf{0.285\text{ s}}$$

#### 54. **(p. 28, Q.7 (a) — Odd Semester Exam 2017 (EEE 4141))** What is meant by power system stability? Discuss different types of power system stability. *(Exact duplicate also on: p. 29, Q.5 (a) (7th Semester Exam 2016 (EEE 4141)))*

- **Power System Stability:** The ability of an electric power system to regain a state of operating equilibrium after being subjected to a physical disturbance.
- **Types:** Steady-state stability, Transient stability, and Dynamic stability (*see Q.41*).

#### 55. **(p. 28, Q.7 (b) — Odd Semester Exam 2017 (EEE 4141))** Show that $t_{cr} = \sqrt{\frac{4H(\delta_{cr} - \delta_0)}{\omega_s P_m}}$, where the symbols have their usual meanings.

- During a solid 3-$\phi$ fault at the generator bus, $P_e = 0$, so the swing equation becomes:
  $$\frac{2H}{\omega_s}\frac{d^2\delta}{dt^2} = P_m \implies \frac{d^2\delta}{dt^2} = \frac{\omega_s P_m}{2H}$$
- Integrating twice with $\delta(0) = \delta_0$ and $\dot{\delta}(0) = 0$:
  $$\delta(t) = \delta_0 + \frac{\omega_s P_m}{4H}t^2$$
- At $t = t_{cr}$, $\delta = \delta_{cr} \implies \delta_{cr} - \delta_0 = \frac{\omega_s P_m}{4H}t_{cr}^2 \implies \mathbf{t_{cr} = \sqrt{\frac{4H(\delta_{cr} - \delta_0)}{\omega_s P_m}}}$. *(Proved)*

#### 56. **(p. 28, Q.7 (c) — Odd Semester Exam 2017 (EEE 4141))** **[figure Involved]** The single line diagram of the following figure shows a generator connected to a large metropolitan system considered as an infinite bus. The machine delivering $1.0\text{ pu}$ power and both in terminal voltage and the infinite bus voltage are $1.0\text{ pu}$. Determine the power angle equation and the swing equation for the system applicable to the operating conditions.

![[attachments/fig_p28_q7_c.png]]

- **From Figure:** $X_d' = 0.2$, $X_t = 0.1$, two parallel lines each $0.4$ (same pre-fault circuit as Q.34).
- $E' = 1.050\text{ pu}$, $X = 0.2 + 0.1 + 0.2 = 0.5\text{ pu} \implies P_{\max} = \frac{1.050}{0.5} = 2.10\text{ pu}$.
- **Power Angle Equation:** $\mathbf{P_e = 2.10\sin\delta\text{ pu}}$.
- **Swing Equation (in terms of $H$ and $f$):** $\mathbf{\frac{H}{180 f}\frac{d^2\delta}{dt^2} = 1.0 - 2.10\sin\delta}$ (for $H = 5, f = 50$: $\ddot{\delta} = 1800(1.0 - 2.10\sin\delta)$).

#### 57. **(p. 28, Q.8 (c) — Odd Semester Exam 2017 (EEE 4141))** For multimachine systems what assumptions are made to ease the complexity of system modeling?

→ *See Q.37 (first part) above.*

#### 58. **(p. 29, Q.5 (b) — 7th Semester Exam 2016 (EEE 4141))** State the causes of voltage instability.

1. Heavy reactive power ($Q$) demand exceeding local Var supply.
2. Tripping of transmission lines or generators (increasing $X$ and reducing $P_{\max}$).
3. Slow or saturated AVR/OLTC action under heavy load.
4. High share of induction motor loads drawing high $Q$ during voltage dips.

#### 59. **(p. 29, Q.5 (c) — 7th Semester Exam 2016 (EEE 4141))** Obtain the power angle equation of a generator feeding with inductive load. Also, draw the power angle diagram.

- For a lossless cylindrical-rotor generator ($E\angle\delta$, $X_s$) connected to bus $V\angle 0^\circ$:
  $$P_e = \frac{|E||V|}{X_s}\sin\delta = P_{\max}\sin\delta$$
- **Power Angle Diagram:** A half-sine wave peaking at $P_{\max}$ when $\delta = 90^\circ$ ($0^\circ \le \delta \le 90^\circ$ is the steady-state stable region).

#### 60. **(p. 29, Q.6 (a) — 7th Semester Exam 2016 (EEE 4141))** Starting from differential equation governing the rotor dynamics deduce the expression of swing equation of a single machine infinite bus system.

→ *See Q.42 above.*

#### 61. **(p. 30, Q.6 (b) — 7th Semester Exam 2016 (EEE 4141))** A $50\text{ Hz}$, 4-pole turbogenerator rated $100\text{ MVA}$, $11\text{ kV}$ has an inertia constant of $8.0\text{ MJ/MVA}$. (i) Find the stored energy in the rotor at synchronous speed. (ii) If the mechanical input is suddenly raised to $80\text{ MW}$ for an electrical load of $50\text{ MW}$, find rotor acceleration, neglecting mechanical and electrical losses. (iii) If the acceleration calculated in part (ii) is maintained for 10 cycles, find the change in torque angle and rotor speed in revolutions per minute at the end of this period.

- **(i) Stored Energy:** $KE = G H = 100 \times 8.0 = \mathbf{800\text{ MJ}}$.
- **(ii) Rotor Acceleration:** $M = \frac{800}{180 \times 50} = \frac{4}{45}\text{ MJ}\cdot\text{s/elec. deg}$.
  $$\alpha = \frac{80 - 50}{4/45} = \mathbf{337.5\text{ elec. deg/s}^2}$$
- **(iii) After 10 cycles ($t = 10/50 = 0.2\text{ s}$):**
  - Change in torque angle: $\Delta\delta = \frac{1}{2}\alpha t^2 = \frac{1}{2}(337.5)(0.2)^2 = \mathbf{6.75^\circ}$.
  - Synchronous speed: $N_s = \frac{120 f}{P} = \frac{120 \times 50}{4} = 1500\text{ rpm}$.
  - Speed increase (4-pole machine has $P/2 = 2$ pole pairs, i.e., $2$ elec. cycles per mech. rev):
    $$\Delta\omega_e = \alpha t = 337.5 \times 0.2 = 67.5\text{ elec. deg/s} \implies \Delta N = \frac{\Delta\omega_e \times 60}{360 \times (P/2)} = \frac{67.5 \times 60}{360 \times 2} = 5.625\text{ rpm}$$
  - Final rotor speed: $N = 1500 + 5.625 = \mathbf{1505.625\text{ rpm}}$.

#### 62. **(p. 30, Q.7 (b) — 7th Semester Exam 2016 (EEE 4141))** Prove that a system is transiently stable when $A_1 = A_2$, where the symbols have their usual meaning.

→ *See Q.31 (first part) above.*

#### 63. **(p. 30, Q.8 (a) — 7th Semester Exam 2016 (EEE 4141))** **[figure Involved]** What is critical clearing angle? Calculate the critical clearing angle and the critical clearing time for the system in the figure below when it is subjected to a three-phase fault at point P on the short transmission line. Given that $P_e = 2.10\sin\delta$; $\delta_0 = 28.44^\circ$; $P_m = 1.0\text{ pu}$.

![[attachments/fig_p30_q8_a.png]]

- **Critical Clearing Angle:** The maximum rotor angle $\delta_{cr}$ at which a fault may be cleared while still allowing the system to remain in synchronism ($A_1 = A_2$).
- **Calculation** (fault at P makes $P_{e,\text{fault}} = 0$; after breaker B opens, both lines remain intact so $P_{e,\text{post}} = 2.10\sin\delta$):
  - $\delta_0 = 28.44^\circ = 0.4964\text{ rad}$, $\delta_{\max} = 180^\circ - 28.44^\circ = 151.56^\circ = 2.6452\text{ rad}$.
  $$\delta_{cr} = \cos^{-1}\left[\frac{1.0(2.6452 - 0.4964) + 2.10\cos(151.56^\circ)}{2.10}\right] = \cos^{-1}\left[\frac{2.1488 - 1.8466}{2.10}\right] = \cos^{-1}(0.1439) = \mathbf{81.72^\circ}\text{ (}1.4263\text{ rad)}$$
- **Critical Clearing Time:**
  $$t_{cr} = \sqrt{\frac{4H(\delta_{cr} - \delta_0)}{\omega_s P_m}} = \sqrt{\frac{4H(1.4263 - 0.4964)}{\omega_s(1.0)}} = \mathbf{\sqrt{\frac{3.7196 H}{\omega_s}}\text{ s}}$$
  *(For standard $H = 5\text{ MJ/MVA}$ and $f = 50\text{ Hz}$: $t_{cr} = \mathbf{0.243\text{ s}}$.)*
