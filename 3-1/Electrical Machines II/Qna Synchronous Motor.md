# EEE 3107 — Synchronous Motor (QnA)

**Syllabus:** Operation, Starting methods, Effect of load changes and the respective phasor diagrams, Effect of field current changes and the respective phasor diagrams, V-curves, Torque-speed characteristics curves, and study of name plate ratings.

> **Questions:** [[Q Synchronous Motor]]

---

### **Operation, Starting Methods, Load & Field Changes, V-Curves & Power Factor Correction (2017–2023)**

> [!abstract]- Core Concepts: Synchronous Motor Operation, Starting, Excitation & PF Correction
> - **Synchronous Speed:** $n_s = \frac{120 f}{P}\text{ rpm}$, $\omega_s = \frac{2\pi n_s}{60}\text{ rad/s}$. Speed is strictly constant from no-load to pull-out load.
> - **Not Self-Starting:** At $t=0$, the stator rotating magnetic field (RMF) sweeps past the stationary rotor poles at $n_s$, producing alternating positive and negative torque pulses with **zero average starting torque**.
> - **Starting Methods:** (1) Damper (squirrel-cage) winding as induction motor, (2) Reduced frequency (VFD) starting (maintaining constant $V/f$ to avoid core saturation), (3) Auxiliary/pony motor.
> - **Equivalent Circuit & Phasor Equation (Motor Convention):**
>   $$\mathbf{V}_\varphi = \mathbf{E}_A + \mathbf{I}_A (R_a + j X_s)$$
>   Neglecting $R_a$: $\mathbf{V}_\varphi = \mathbf{E}_A + j X_s \mathbf{I}_A$, where $\mathbf{E}_A = E_A\angle -\delta$ ($\delta > 0$ means $\mathbf{E}_A$ lags $\mathbf{V}_\varphi$).
> - **Power & Torque (Neglecting $R_a$):**
>   $$P_m = P_{\text{in}} = 3\frac{V_\varphi E_A}{X_s}\sin\delta, \qquad T_{\text{ind}} = \frac{P_m}{\omega_s} = \frac{3 V_\varphi E_A}{\omega_s X_s}\sin\delta$$
>   Pull-out (maximum) torque occurs at $\delta = 90^\circ$.
> - **Excitation & Reactive Power:**
>   - **Under-excited** ($E_A\cos\delta < V_\varphi$): Motor **consumes** lagging $Q$ (lagging pf).
>   - **Normal excitation** ($E_A\cos\delta = V_\varphi$): Unity pf ($I_A$ minimum).
>   - **Over-excited** ($E_A\cos\delta > V_\varphi$): Motor **supplies** lagging $Q$ / consumes leading $Q$ (leading pf).
> - **V-Curves & Inverted V-Curves:** Plot of $I_A$ vs. $I_f$ (V-curve) and $\cos\theta$ vs. $I_f$ (inverted V-curve) at constant shaft load.
> - **Synchronous Condenser:** Over-excited synchronous motor running at no-load ($P \approx 0$) used purely to supply leading kVAR for power factor correction.

#### 1. (p. 11, Q.8 (a) — Topic-Wise PYQ, Series 21) Briefly explain the synchronous motor starting by reducing the electrical frequency. Also mention the significance of increasing the voltage linearly with the frequency.

- **Principle of Reduced-Frequency Starting:**
  - A synchronous motor cannot start at full line frequency ($50\text{ Hz}$ or $60\text{ Hz}$) because the stator RMF rotates too fast for the rotor's inertia to lock onto.
  - Using a **variable-frequency drive (VFD)** or cycloconverter, the stator supply frequency $f$ is initially reduced to a very low value (e.g., $1\text{–}5\text{ Hz}$).
  - At this low frequency, the stator RMF rotates slowly enough ($n_s = \frac{120f}{P}$) that the rotor poles can accelerate and **lock into synchronism** within one half-cycle.
  - Once locked, the frequency is gradually ramped up to rated frequency, bringing the rotor smoothly up to rated synchronous speed.
- **Significance of Increasing Voltage Linearly with Frequency ($V/f = \text{constant}$):**
  - From the induced EMF equation, $E \propto f \Phi_{\max} \implies \Phi_{\max} \propto \frac{V}{f}$.
  - If $V$ were kept at rated value while $f$ is low, the magnetic flux $\Phi_{\max}$ would become dangerously large, causing **severe magnetic core saturation**, excessive **magnetizing current**, and **overheating**.
  - Increasing $V$ linearly with $f$ (constant $V/f$ ratio) keeps the **air-gap flux $\Phi_{\max}$ constant** at its rated value throughout the starting ramp, ensuring full rated torque capability without saturation.

#### 2. (p. 11, (b) [Q.8] — Topic-Wise PYQ, Series 21) Suppose a synchronous machine has the following value, $E_A = 300\angle -35^\circ$ and $V_\varphi = 250\angle 0^\circ$. Comment if the machine is suppling or consuming reactive power.

- **Operating Mode:** Since $\mathbf{E}_A = 300\angle -35^\circ$ lags $\mathbf{V}_\varphi = 250\angle 0^\circ$ ($\delta = -35^\circ < 0$ in generator convention, or $\delta = 35^\circ$ in motor convention), the machine is operating as a **synchronous motor**.
- **Reactive Power Check:**
  - Compare $E_A \cos\delta$ with $V_\varphi$:
    $$E_A \cos\delta = 300 \cos(-35^\circ) = 245.75\text{ V} < V_\varphi = 250\text{ V}$$
  - Alternatively, reactive power consumed by the motor per phase (neglecting $R_a$):
    $$Q_\varphi = \frac{V_\varphi(V_\varphi - E_A\cos\delta)}{X_s} = \frac{250(250 - 245.75)}{X_s} > 0$$
- **Conclusion:** Because $E_A\cos\delta < V_\varphi$, the motor is **consuming reactive power** ($Q > 0$) from the supply (operating at a **lagging power factor**).

#### 3. (p. 11, (c) [Q.8] — Topic-Wise PYQ, Series 21) Define synchronous condenser. Explain the operation and application of it.

- **Definition:** A **synchronous condenser** (or synchronous capacitor) is an **over-excited synchronous motor running at no-load** ($P_{\text{mech}} = 0$), designed solely to generate or absorb reactive power (kVAR).
- **Operation:**
  - Connected in parallel with the load across the AC bus.
  - Because it has no mechanical shaft load, its torque angle $\delta \approx 0^\circ$ (just enough to supply internal friction, windage, and core losses).
  - By increasing the DC field current $I_f$ beyond normal excitation (**over-excitation**), $E_A > V_\varphi$, so the armature current $\mathbf{I}_A = \frac{\mathbf{V}_\varphi - \mathbf{E}_A}{j X_s}$ leads $\mathbf{V}_\varphi$ by nearly $90^\circ$.
  - Thus, it draws leading current (supplies **leading kVAR**) to cancel the lagging kVAR of inductive loads (like induction motors).
  - Decreasing $I_f$ (**under-excitation**) makes it draw lagging kVAR, useful during light-load conditions to prevent overvoltage.
- **Applications:**
  1. **Power factor correction** in industrial plants and substations.
  2. **Voltage regulation** at the receiving end of long transmission lines.
  3. **Improving power system stability** and increasing transmission line loadability.

#### 4. (p. 11, (d) [Q.8] — Topic-Wise PYQ, Series 21) A $208\text{-V}$, $45\text{ kVA}$, $0.8\text{ pf}$ leading, $\Delta$-connected, $60\text{ Hz}$ synchronous machine has a synchronous reactance of $2.5\ \Omega$ and negligible armature resistance. It's friction and windage losses are $1.5\text{ kW}$ and core losses are $1\text{ kW}$. Initially, the shaft is supplying a $15\text{ hp}$ load and motor's power factor is $0.8$ leading. (i) Sketch the phasor diagram of this motor and find the values of line current and armature current.

- **Given:** $V_L = V_\varphi = 208\text{ V}$ ($\Delta$-connected), $X_s = 2.5\ \Omega$, $R_a \approx 0$, $P_{F\&W} = 1.5\text{ kW}$, $P_{\text{core}} = 1\text{ kW}$, $P_{\text{out}} = 15\text{ hp} = 15 \times 746 = 11,190\text{ W}$, $\text{pf} = 0.8$ leading ($\theta = +36.87^\circ$).
- **Input Power:**
  $$P_{\text{in}} = P_{\text{out}} + P_{F\&W} + P_{\text{core}} = 11,190 + 1,500 + 1,000 = 13,690\text{ W}$$
- **Line Current ($I_L$):**
  $$I_L = \frac{P_{\text{in}}}{\sqrt{3}\, V_L \cos\theta} = \frac{13,690}{\sqrt{3} \times 208 \times 0.8} = \mathbf{47.50\text{ A}}$$
- **Armature (Phase) Current ($I_A$):**
  - For a $\Delta$-connected motor:
    $$I_A = \frac{I_L}{\sqrt{3}} = \frac{47.50}{\sqrt{3}} = \mathbf{27.42\text{ A}}$$
  - In phasor form: $\mathbf{I}_A = \mathbf{27.42\angle +36.87^\circ\text{ A}}$ (leading $\mathbf{V}_\varphi = 208\angle 0^\circ\text{ V}$).
- **Internal Generated Voltage ($\mathbf{E}_A$):**
  - Convert $\mathbf{I}_A$ to rectangular form:
    $$\mathbf{I}_A = 27.42(\cos 36.87^\circ + j\sin 36.87^\circ) = 21.94 + j 16.45\text{ A}$$
  - Compute the synchronous reactance drop:
    $$j X_s \mathbf{I}_A = j(2.5)(21.94 + j 16.45) = -41.13 + j 54.85\text{ V}$$
  - Subtract from $\mathbf{V}_\varphi = 208 + j 0\text{ V}$:
    $$\mathbf{E}_A = \mathbf{V}_\varphi - j X_s \mathbf{I}_A = (208 + j 0) - (-41.13 + j 54.85) = 249.13 - j 54.85\text{ V}$$
    $$|\mathbf{E}_A| = \sqrt{249.13^2 + (-54.85)^2} = \mathbf{255.10\text{ V}}, \qquad \angle\mathbf{E}_A = \tan^{-1}\!\left(\frac{-54.85}{249.13}\right) = \mathbf{-12.42^\circ}$$
    $$\mathbf{E}_A = \mathbf{255.10\angle -12.42^\circ\text{ V}}$$
- **Phasor Diagram:**
  - $\mathbf{V}_\varphi$ along the horizontal ($0^\circ$).
  - $\mathbf{I}_A$ leads $\mathbf{V}_\varphi$ by $\theta = 36.87^\circ$.
  - $j X_s \mathbf{I}_A$ is perpendicular ($90^\circ$ ahead of $\mathbf{I}_A$, i.e., at $126.87^\circ$).
  - $\mathbf{E}_A = \mathbf{V}_\varphi - j X_s \mathbf{I}_A$ lags $\mathbf{V}_\varphi$ by $\delta = 12.42^\circ$ with $|\mathbf{E}_A| > |\mathbf{V}_\varphi|$.

#### 5. (p. 15, Q.7 (a) — Odd Semester Exam 2023 (20 Series)) Synchronous motor is not self-starting? How it can be made self-starting?

- **Why Not Self-Starting:**
  - When 3-phase AC is applied to the stator, a **rotating magnetic field (RMF)** is produced immediately at synchronous speed $n_s$.
  - The rotor (excited by DC) is initially stationary due to **rotor inertia**.
  - During the first half-cycle, the stator pole attracts/repels the rotor pole in one direction; in the next half-cycle, the stator pole reverses polarity and pushes the rotor in the opposite direction.
  - Because the torque reverses rapidly at supply frequency ($50/60\text{ Hz}$), the **average starting torque is zero**, and the rotor merely vibrates.
- **How to Make It Self-Starting:**
  1. **Damper (Amortisseur) Winding Starting (Most Common):** Copper/aluminum bars short-circuited at the ends are embedded in the rotor pole faces. At start, the motor starts as a **squirrel-cage induction motor**; near synchronous speed, DC field is energized and the rotor pulls into synchronism.
  2. **Variable-Frequency Drive (VFD) Starting:** Supply frequency is ramped up from a very low value while keeping $V/f$ constant, allowing the rotor to lock at low speed and accelerate synchronously.
  3. **Auxiliary (Pony) Motor Starting:** A small external induction or DC motor brings the synchronous motor up to $n_s$, after which it is synchronized to the line and the pony motor is decoupled.

#### 6. (p. 15, Q.7 (b) — Odd Semester Exam 2023 (20 Series)) Prove that the mechanical power developed in a synchronous motor (neglecting armature resistance) is $P_m = \frac{V E_b \sin\delta}{X_s}$, where the symbols have their usual meanings.

- Let $\mathbf{V} = V\angle 0^\circ$ be the applied phase voltage, $\mathbf{E}_b = E_b\angle -\delta$ be the back EMF lagging $\mathbf{V}$ by torque angle $\delta$, and $R_a = 0$.
- The armature current per phase is:
  $$\mathbf{I}_a = \frac{\mathbf{V} - \mathbf{E}_b}{j X_s} = \frac{V\angle 0^\circ - E_b\angle -\delta}{X_s\angle 90^\circ} = \frac{V}{X_s}\angle -90^\circ - \frac{E_b}{X_s}\angle (-90^\circ - \delta)$$
- Resolving $\mathbf{I}_a$ into real (in-phase with $\mathbf{V}$) and reactive components using $\cos(-90^\circ) = 0$ and $\cos(-90^\circ - \delta) = -\sin\delta$:
  $$I_a \cos\theta = \text{Re}(\mathbf{I}_a) = \frac{V}{X_s}\cos(-90^\circ) - \frac{E_b}{X_s}\cos(-90^\circ - \delta) = 0 - \frac{E_b}{X_s}(-\sin\delta) = \frac{E_b}{X_s}\sin\delta$$
- Since $R_a = 0$, the electrical input power per phase equals the mechanical power developed per phase:
  $$P_{m,\varphi} = V I_a \cos\theta = \frac{V E_b}{X_s}\sin\delta$$
- (For a 3-phase motor, total mechanical power is $P_m = 3\frac{V E_b}{X_s}\sin\delta$, where $V$ and $E_b$ are phase values.)

#### 7. (p. 15, Q.7 (c) — Odd Semester Exam 2023 (20 Series)) A synchronous motor improves power factor of a load of $200\text{ KW}$ from $0.8$ lagging to $0.9$ lagging simultaneously. The motor carries a load of $80\text{ KW}$. Find (i) the leading KVAR supplied by the motor, (ii) the KVA ratings of motor, and (iii) the p.f. at which the motor operates.

- **Existing Load:** $P_1 = 200\text{ kW}$, $\text{pf}_1 = 0.8$ lagging ($\theta_1 = \cos^{-1}(0.8) = 36.87^\circ \implies \tan\theta_1 = 0.75$).
  $$Q_1 = P_1 \tan\theta_1 = 200 \times 0.75 = 150\text{ kVAR (lagging)}$$
- **Combined Load:** $P_t = P_1 + P_m = 200 + 80 = 280\text{ kW}$, $\text{pf}_t = 0.9$ lagging ($\theta_t = \cos^{-1}(0.9) = 25.84^\circ$).
  $$Q_t = P_t \tan\theta_t = 280 \times \tan(25.84^\circ) = 135.61\text{ kVAR (lagging)}$$
- **(i) Leading kVAR supplied by the motor ($Q_m$):**
  $$Q_m = Q_1 - Q_t = 150 - 135.61 = \mathbf{14.39\text{ kVAR (leading)}}$$
- **(ii) kVA rating of the motor ($S_m$):**
  $$S_m = \sqrt{P_m^2 + Q_m^2} = \sqrt{80^2 + 14.39^2} = \mathbf{81.28\text{ kVA}}$$
- **(iii) Power factor of the motor ($\text{pf}_m$):**
  $$\text{pf}_m = \frac{P_m}{S_m} = \frac{80}{81.28} = \mathbf{0.9842\text{ leading}}$$

#### 8. (p. 15, Q.8 (a) — Odd Semester Exam 2023 (20 Series)) With suitable diagram show the change in P and Q of a synchronous motor when its load is continuously increased.

- When shaft load increases at **constant field current** ($|\mathbf{E}_A| = \text{const.}$) and constant terminal voltage ($|\mathbf{V}_\varphi| = \text{const.}$):
  - **Real Power ($P$):** Increases to meet the higher shaft load ($P = 3\frac{V_\varphi E_A}{X_s}\sin\delta$), so the torque angle $\delta$ increases.
  - **Reactive Power ($Q$):**
    - From $Q = 3\frac{V_\varphi(V_\varphi - E_A\cos\delta)}{X_s}$, as $\delta$ increases, $\cos\delta$ decreases, so $E_A\cos\delta$ decreases and $Q$ **increases** (becomes more positive / less negative).
    - If the motor was initially **over-excited** (supplying leading kVAR, $Q < 0$), it supplies *less* leading kVAR, passes through unity pf ($Q = 0$), and eventually **absorbs lagging kVAR** ($Q > 0$).
- **Diagram (Power-Angle / Phasor Locus):**
  - The tip of $\mathbf{E}_A$ traces a **circular arc** of radius $|\mathbf{E}_A|$ centered at the origin, swinging downward (increasing $\delta$).
  - Consequently, $j X_s \mathbf{I}_A = \mathbf{V}_\varphi - \mathbf{E}_A$ grows and rotates, causing the active component $I_A\cos\theta$ to increase steadily while the reactive component $I_A\sin\theta$ shifts toward lagging.

#### 9. (p. 15, Q.8 (b) — Odd Semester Exam 2023 (20 Series)) Mention the effect of $E_A$ on the stability of the synchronous motor.

- The maximum (pull-out) power/torque of a synchronous motor is:
  $$P_{\max} = \frac{3 V_\varphi E_A}{X_s}, \qquad T_{\max} = \frac{3 V_\varphi E_A}{\omega_s X_s}$$
- **Effect of $E_A$:**
  - **Higher $E_A$ (Over-excitation):** Directly increases $P_{\max}$ and $T_{\max}$, giving a **larger stability margin** (the motor can withstand heavier sudden load surges without losing synchronism / pulling out of step) and requires a smaller $\delta$ for a given load.
  - **Lower $E_A$ (Under-excitation):** Reduces $P_{\max}$ and $T_{\max}$, forcing the motor to operate at a larger $\delta$ and making it **more prone to pulling out of synchronism** under load fluctuations.

#### 10. (p. 15, Q.8 (c) — Odd Semester Exam 2023 (20 Series)) Explain, with a proper diagram, how the rotor field current sets a limit to the rated leading p.f. of a synchronous motor.

- A synchronous motor's output is limited by two thermal ratings:
  1. **Armature heating limit** ($|\mathbf{I}_A| \le I_{A,\text{rated}}$).
  2. **Field winding heating limit** ($I_f \le I_{f,\text{rated}} \implies |\mathbf{E}_A| \le E_{A,\text{max}}$).
- **Why Field Current Limits Leading PF:**
  - For a given real power $P$ (fixed horizontal projection $E_A\sin\delta$), operating at a **more leading power factor** requires $\mathbf{I}_A$ to have a larger leading reactive component, which means $j X_s \mathbf{I}_A$ points further downward/leftward.
  - From $\mathbf{E}_A = \mathbf{V}_\varphi - j X_s \mathbf{I}_A$, this demands a **larger magnitude $|\mathbf{E}_A|$** and therefore a **higher field current $I_f$**.
  - On the synchronous motor capability/phasor diagram, the circle $|\mathbf{E}_A| = E_{A,\text{max}}$ (field current limit) intersects the rated kVA circle $|\mathbf{I}_A| = I_{A,\text{rated}}$ at the **rated leading power factor** (typically $0.8$ leading). Operating at a lower leading pf (e.g., $0.6$ leading) at rated kVA would exceed $I_{f,\text{max}}$ and overheat the rotor field winding.

#### 11. (p. 15, Q.8 (d) — Odd Semester Exam 2023 (20 Series)) A $440\text{-V}$, $60\text{ Hz}$, 3-$\varphi$, Y-connected synchronous motor has $X_s$ of $1.5\ \Omega$ per phase. The field current is adjusted so that the torque angle $\delta = 25^\circ$, when the power supplied by the generator is $90\text{ KW}$.

(i) What magnitude of $E_A$?
(ii) What is the magnitude and the angle of the armature current? Also, what is the motor's power factor?

- **Given:** $V_L = 440\text{ V} \implies V_\varphi = \frac{440}{\sqrt{3}} = 254.03\text{ V}$, $X_s = 1.5\ \Omega$, $\delta = 25^\circ$, $P = 90\text{ kW} = 90,000\text{ W}$.
- **(i) Magnitude of $E_A$:**
  $$P = 3\frac{V_\varphi E_A}{X_s}\sin\delta \implies E_A = \frac{P X_s}{3 V_\varphi \sin\delta} = \frac{90,000 \times 1.5}{3 \times 254.03 \times \sin 25^\circ} = \mathbf{419.15\text{ V/phase}}$$
- **(ii) Armature Current ($\mathbf{I}_A$) & Power Factor:**
  - With $\mathbf{V}_\varphi = 254.03\angle 0^\circ\text{ V}$ and $\mathbf{E}_A = 419.15\angle -25^\circ\text{ V}$:
    $$\mathbf{E}_A = 419.15(\cos(-25^\circ) + j\sin(-25^\circ)) = 379.88 - j 177.14\text{ V}$$
    $$\mathbf{V}_\varphi - \mathbf{E}_A = (254.03 + j 0) - (379.88 - j 177.14) = -125.85 + j 177.14\text{ V}$$
    $$|\mathbf{V}_\varphi - \mathbf{E}_A| = \sqrt{(-125.85)^2 + 177.14^2} = 217.29\text{ V}, \qquad \angle(\mathbf{V}_\varphi - \mathbf{E}_A) = 180^\circ + \tan^{-1}\!\left(\frac{177.14}{-125.85}\right) = 125.39^\circ$$
    $$\mathbf{I}_A = \frac{\mathbf{V}_\varphi - \mathbf{E}_A}{j X_s} = \frac{217.29\angle 125.39^\circ}{1.5\angle 90^\circ} = \mathbf{144.86\angle +35.39^\circ\text{ A}}$$
  - Magnitude: $I_A = \mathbf{144.86\text{ A}}$, Angle: $\mathbf{+35.39^\circ}$ (leading $\mathbf{V}_\varphi$).
  - Power factor: $\text{pf} = \cos(35.39^\circ) = \mathbf{0.8152\text{ leading}}$.

#### 12. (p. 17, Q.7 a) — Even Semester Exam 2021 (EEE 2205)) Draw the equivalent circuit of a synchronous motor. Explain why a synchronous motor is not self-starting.

- **Per-Phase Equivalent Circuit:**
  - Consists of the terminal phase voltage $\mathbf{V}_\varphi$ connected in series with the armature resistance $R_a$, synchronous reactance $j X_s$, and the internal generated (back) EMF $\mathbf{E}_A$ (opposing $\mathbf{V}_\varphi$).
  - KVL equation: $\mathbf{V}_\varphi = \mathbf{E}_A + \mathbf{I}_A(R_a + j X_s)$.
  - Rotor circuit: DC field source $V_f$ supplying field current $I_f$ through field resistance $R_f$ and adjustable field rheostat $R_{\text{adj}}$.
- **Why Not Self-Starting:**
  → *Very similar to Q.5 above — see the first part of Q.5.*

#### 13. (p. 17, Q.7 b) — Even Semester Exam 2021 (EEE 2205)) Describe the V-curves and inverted V-curves of synchronous motor.

- **V-Curves:**
  - Plots of **armature current $I_A$ (y-axis) vs. DC field current $I_f$ (x-axis)** for different constant mechanical loads (no-load, half-load, full-load).
  - Shaped like the letter **V**:
    - At **minimum $I_A$**, the motor operates at **unity power factor** (normal excitation).
    - To the **left** of the minimum (**under-excited**), $I_A$ increases and the motor operates at a **lagging pf**.
    - To the **right** of the minimum (**over-excited**), $I_A$ increases and the motor operates at a **leading pf**.
  - As shaft load increases, the V-curve shifts **upward and slightly to the right** (higher minimum $I_A$ and higher $I_f$ needed for unity pf).
- **Inverted V-Curves:**
  - Plots of **power factor $\cos\theta$ (y-axis) vs. DC field current $I_f$ (x-axis)** at constant loads.
  - Shaped like an **inverted V** ($\Lambda$): peaks at $\cos\theta = 1.0$ (normal excitation), falls off on the left (lagging pf, under-excited) and on the right (leading pf, over-excited).

#### 14. (p. 17, Q.7 c) — Even Semester Exam 2021 (EEE 2205)) A $75\text{ kW}$, 3-$\varphi$, Y-connected, $50\text{ Hz}$, $440\text{ V}$ cylindrical rotor synchronous motor operates at rated condition with $0.8\text{ p.f.}$ leading. The motor efficiency excluding field and stator losses is $95\%$ and $X_s = 2.5\ \Omega$. Calculate (i) mechanical power developed, (ii) armature current, (iii) back emf and (iv) pull-out torque of the motor.

- **Given:** $P_{\text{out}} = 75\text{ kW}$, Y-connected, $V_L = 440\text{ V} \implies V_\varphi = \frac{440}{\sqrt{3}} = 254.03\text{ V}$, $\text{pf} = 0.8$ leading ($\theta = +36.87^\circ$), $\eta_{\text{mech}} = 0.95$, $X_s = 2.5\ \Omega$, $R_a \approx 0$.
- **(i) Mechanical Power Developed ($P_m$):**
  - Since stator losses are excluded, $P_{\text{in}} = P_m = \frac{P_{\text{out}}}{\eta_{\text{mech}}} = \frac{75\text{ kW}}{0.95} = \mathbf{78.95\text{ kW}}$.
- **(ii) Armature Current ($I_a$):**
  $$I_a = \frac{P_{\text{in}}}{\sqrt{3}\, V_L \cos\theta} = \frac{78,947.37}{\sqrt{3} \times 440 \times 0.8} = \mathbf{129.49\text{ A}}$$
  In phasor form: $\mathbf{I}_a = 129.49\angle +36.87^\circ\text{ A}$.
- **(iii) Back EMF ($E_b$):**
  - Convert $\mathbf{I}_a$ to rectangular form:
    $$\mathbf{I}_a = 129.49(\cos 36.87^\circ + j\sin 36.87^\circ) = 103.59 + j 77.69\text{ A}$$
  - Compute the reactance drop:
    $$j X_s \mathbf{I}_a = j(2.5)(103.59 + j 77.69) = -194.23 + j 258.98\text{ V}$$
  - Subtract from $\mathbf{V}_\varphi = 254.03 + j 0\text{ V}$:
    $$\mathbf{E}_b = \mathbf{V}_\varphi - j X_s \mathbf{I}_a = (254.03 + j 0) - (-194.23 + j 258.98) = 448.26 - j 258.98\text{ V}$$
    $$|\mathbf{E}_b| = \sqrt{448.26^2 + (-258.98)^2} = \mathbf{517.70\text{ V/phase}}, \qquad \angle\mathbf{E}_b = \tan^{-1}\!\left(\frac{-258.98}{448.26}\right) = \mathbf{-30.02^\circ}$$
    $$\mathbf{E}_b = \mathbf{517.70\angle -30.02^\circ\text{ V/phase}}$$
  (Line-to-line back EMF $= \sqrt{3} \times 517.70 = 896.68\text{ V}$.)
- **(iv) Pull-Out Torque ($T_{\max}$):**
  - Maximum (pull-out) power developed ($\delta = 90^\circ$):
    $$P_{\max} = 3\frac{V_\varphi E_b}{X_s} = \frac{3 \times 254.03 \times 517.70}{2.5} = \mathbf{157.82\text{ kW}}$$
  - Since the number of poles $P$ is not specified, the pull-out torque is $T_{\max} = \mathbf{157.82\text{ kW}}$ (in synchronous watts), or $T_{\max} = \frac{157,817}{\omega_s}\text{ N}\cdot\text{m}$ where $\omega_s = \frac{4\pi f}{P}$.

#### 15. (p. 17, Q.8 a) — Even Semester Exam 2021 (EEE 2205)) What is hunting? How it can be reduced?

- **Hunting (Phase Swinging):** The oscillation of the rotor about its new equilibrium torque angle $\delta$ following a sudden change in shaft load, supply voltage, or frequency. Because of rotor inertia, the rotor overshoots and undershoots the synchronous position before settling.
- **How to Reduce Hunting:**
  1. **Damper (Amortisseur) Windings:** Short-circuited copper bars in the pole faces develop induction torque whenever $\omega_r \neq \omega_s$, damping out oscillations.
  2. **Flywheel:** Increases rotor moment of inertia $J$ (used when driving pulsating loads like compressors) to smooth out speed fluctuations.
  3. **Properly tuned excitation / governor systems** to avoid resonance with load pulsations.

#### 16. (p. 17, Q.8 b) — Even Semester Exam 2021 (EEE 2205)) What do you mean by synchronous condenser? How does it improve the power factor of a system?

→ *Very similar to Q.3 above — see answer to Q.3.*

#### 17. (p. 17, Q.8 c) — Even Semester Exam 2021 (EEE 2205)) Why does the synchronous motor operate at unity, lagging and leading power factor? Explain with neat diagram.

- Neglecting $R_a$, $\mathbf{V}_\varphi = \mathbf{E}_A + j X_s \mathbf{I}_A$. At constant real power ($P \propto I_A\cos\theta = \text{const.}$), the horizontal component of $\mathbf{I}_A$ is fixed:
  1. **Normal Excitation ($E_A\cos\delta = V_\varphi$):** $j X_s \mathbf{I}_A$ is purely vertical, so $\mathbf{I}_A$ is **in phase** with $\mathbf{V}_\varphi$ ($\theta = 0^\circ$, **unity pf**).
  2. **Under-Excitation ($E_A\cos\delta < V_\varphi$):** To satisfy $\mathbf{V}_\varphi = \mathbf{E}_A + j X_s \mathbf{I}_A$, $j X_s \mathbf{I}_A$ tilts forward (rightward), so $\mathbf{I}_A$ **lags** $\mathbf{V}_\varphi$ (**lagging pf**; motor draws magnetizing reactive power from the line).
  3. **Over-Excitation ($E_A\cos\delta > V_\varphi$):** $j X_s \mathbf{I}_A$ tilts backward (leftward), so $\mathbf{I}_A$ **leads** $\mathbf{V}_\varphi$ (**leading pf**; motor supplies magnetizing reactive power to the line).

#### 18. (p. 18, Q.5 a) — Even Semester Exam 2020 (EEE 2205)) A synchronous motor is operating at a fixed real load, and its filed current is increased. If the armature current falls, was the motor initially operating at a lagging or a leading power factor? Explain.

- **Answer:** The motor was initially operating at a **lagging power factor** (under-excited).
- **Explanation:**
  - From the **V-curve** ($I_A$ vs. $I_f$ at constant real load), $I_A$ decreases as $I_f$ increases only on the **left side** of the V-curve minimum.
  - The left side corresponds to the **under-excited** region, where the motor draws lagging reactive current from the supply. Increasing $I_f$ reduces the lagging reactive current needed from the line, causing total $I_A$ to fall toward its unity-pf minimum.

#### 19. (p. 18, Q.5 b) — Even Semester Exam 2020 (EEE 2205)) What is phase swinging? What could be the reasons if a synchronous motor fails to start? Mention some specific applications of synchronous motor.

- **Phase Swinging:** Another name for **hunting** — periodic oscillation of the rotor torque angle $\delta$ around its steady-state value due to sudden load or supply disturbances.
- **Reasons a Synchronous Motor Fails to Start:**
  1. Supply voltage is too low (insufficient starting torque).
  2. Open circuit in one phase (single-phasing) or blown fuse.
  3. Excessive mechanical shaft load at start (exceeds pull-in torque).
  4. Rotor field winding accidentally left short-circuited or energized at the wrong instant during start.
  5. Broken/open damper bars or excessive bearing friction.
- **Specific Applications:**
  1. **Power factor correction** (synchronous condensers in substations/factories).
  2. **Constant-speed drives** (centrifugal pumps, fans, air compressors, paper/steel rolling mills, stone crushers).
  3. **Motor-generator (M-G) sets** and frequency changers.

#### 20. (p. 18, Q.5 c) — Even Semester Exam 2020 (EEE 2205)) A $460\text{ V}$, $200\text{ kVA}$, $0.85\text{ pf}$ leading, $400\text{ Hz}$, four pole, Y-connected synchronous motor has negligible armature resistance and a synchronous reactance of $0.90$ per unit. Ignore all losses.

(i) What is the speed of rotation of this motor? (ii) What is the output torque of this motor at the rated conditions?

- **Given:** $S = 200\text{ kVA}$, $\text{pf} = 0.85$ leading, $f = 400\text{ Hz}$, $P = 4$, losses $= 0$.
- **(i) Speed of Rotation ($n_s$):**
  $$n_s = \frac{120 f}{P} = \frac{120 \times 400}{4} = \mathbf{12,000\text{ rpm}}$$
- **(ii) Output Torque ($T_{\text{out}}$):**
  - Since losses are ignored, $P_{\text{out}} = P_{\text{in}} = S \times \text{pf} = 200\text{ kVA} \times 0.85 = 170\text{ kW} = 170,000\text{ W}$.
  - Angular speed: $\omega_s = \frac{2\pi n_s}{60} = \frac{2\pi \times 12,000}{60} = 1256.64\text{ rad/s}$.
  $$T_{\text{out}} = \frac{P_{\text{out}}}{\omega_s} = \frac{170,000}{1256.64} = \mathbf{135.28\text{ N}\cdot\text{m}}$$

#### 21. (p. 18, Q.7 a) — Even Semester Exam 2020 (EEE 2205)) What is the difference between a synchronous motor and a synchronous generator?

| Feature | Synchronous Generator (Alternator) | Synchronous Motor |
|---|---|---|
| **Energy Conversion** | Mechanical $\to$ Electrical | Electrical $\to$ Mechanical |
| **Power Flow** | Prime mover drives rotor; supplies $P$ to grid | Grid drives rotor; absorbs $P$ from grid |
| **Torque Angle ($\delta$)** | $\mathbf{E}_A$ **leads** $\mathbf{V}_\varphi$ ($\delta > 0$) | $\mathbf{E}_A$ **lags** $\mathbf{V}_\varphi$ ($\delta < 0$) |
| **Voltage Equation** | $\mathbf{E}_A = \mathbf{V}_\varphi + \mathbf{I}_A(R_a + jX_s)$ | $\mathbf{V}_\varphi = \mathbf{E}_A + \mathbf{I}_A(R_a + jX_s)$ |
| **Over-Excitation** | Supplies lagging reactive power (lags pf) | Draws leading current / supplies lagging $Q$ (leading pf) |
| **Damper Winding** | Mainly to damp hunting & suppress negative-sequence fields | Essential for **self-starting** as well as damping hunting |

#### 22. (p. 18, Q.7 b) — Even Semester Exam 2020 (EEE 2205)) Why can not a synchronous motor start by itself?

→ *Very similar to Q.5 above — see the first part of Q.5.*

#### 23. (p. 19, Q.7 c) — Even Semester Exam 2020 (EEE 2205)) Explain using phasor diagrams, what happens to a synchronous motor as its field current is varied. Derive a synchronous motor V curve from the phasor diagram.

- **Effect of Varying Field Current ($I_f$) at Constant Load ($P = \text{const.}$):**
  - Neglecting $R_a$, constant real power means $I_A\cos\theta = \text{const.}$ (tip of $\mathbf{I}_A$ moves along a vertical line) and $E_A\sin\delta = \text{const.}$ (tip of $\mathbf{E}_A$ moves along a horizontal line).
  - **Under-excited** (small $I_f$, small $E_A$): $\mathbf{I}_A$ lags $\mathbf{V}_\varphi$ by a large angle $\theta$; $|\mathbf{I}_A|$ is large.
  - **Normal excitation** ($E_A\cos\delta = V_\varphi$): $\mathbf{I}_A$ is in phase with $\mathbf{V}_\varphi$ ($\theta = 0^\circ$); $|\mathbf{I}_A|$ is at its **minimum**.
  - **Over-excited** (large $I_f$, large $E_A$): $\mathbf{I}_A$ leads $\mathbf{V}_\varphi$ by $\theta$; $|\mathbf{I}_A|$ increases again.
- **Deriving the V-Curve from the Phasor Diagram:**
  1. Draw $\mathbf{V}_\varphi$ horizontally and mark the constant-power locus for $\mathbf{I}_A$ (a vertical line at distance $I_A\cos\theta$).
  2. For several values of $I_f$ (proportional to $E_A$), locate the tip of $\mathbf{E}_A$ on its constant-power locus ($E_A\sin\delta = \text{const.}$), find $j X_s \mathbf{I}_A = \mathbf{V}_\varphi - \mathbf{E}_A$, and determine $|\mathbf{I}_A|$.
  3. Plotting these $|\mathbf{I}_A|$ values against $I_f$ produces the characteristic **V-shaped curve** with its minimum at unity power factor.

#### 24. (p. 19, Q.7 d) — Even Semester Exam 2020 (EEE 2205)) A $2300\text{ V}$, 3 phase, star connected synchronous motor has a resistance of $0.2\ \Omega$ per phase and a synchronous reactance of $2.2\ \Omega$ per phase. The motor is operating at $0.5$ power factor leading with a line current of $200\text{ A}$. Determine the value of the generated emf per phase.

- **Given:** Y-connected, $V_L = 2300\text{ V} \implies V_\varphi = \frac{2300}{\sqrt{3}} = 1327.91\text{ V}$, $R_a = 0.2\ \Omega$, $X_s = 2.2\ \Omega$, $\text{pf} = 0.5$ leading ($\theta = +60^\circ$), $\mathbf{I}_a = 200\angle +60^\circ\text{ A}$.
- **Impedance:** $\mathbf{Z}_s = 0.2 + j 2.2\ \Omega$, $|\mathbf{Z}_s| = \sqrt{0.2^2 + 2.2^2} = 2.209\ \Omega$, $\theta_s = \tan^{-1}(2.2 / 0.2) = 84.81^\circ \implies \mathbf{Z}_s = 2.209\angle 84.81^\circ\ \Omega$.
- **Generated EMF per phase ($\mathbf{E}_b$):**
  - Compute the impedance drop $\mathbf{I}_a \mathbf{Z}_s$:
    $$\mathbf{I}_a \mathbf{Z}_s = (200\angle 60^\circ)(2.209\angle 84.81^\circ) = 441.81\angle 144.81^\circ\text{ V}$$
  - Convert $\mathbf{I}_a \mathbf{Z}_s$ to rectangular form:
    $$\mathbf{I}_a \mathbf{Z}_s = 441.81(\cos 144.81^\circ + j\sin 144.81^\circ) = -361.07 + j 254.60\text{ V}$$
  - Subtract from $\mathbf{V}_\varphi = 1327.91 + j 0\text{ V}$:
    $$\mathbf{E}_b = \mathbf{V}_\varphi - \mathbf{I}_a \mathbf{Z}_s = (1327.91 + j 0) - (-361.07 + j 254.60) = 1688.98 - j 254.60\text{ V}$$
    $$|\mathbf{E}_b| = \sqrt{1688.98^2 + (-254.60)^2} = \mathbf{1708.04\text{ V/phase}}, \qquad \angle\mathbf{E}_b = \tan^{-1}\!\left(\frac{-254.60}{1688.98}\right) = \mathbf{-8.57^\circ}$$
    $$\mathbf{E}_b = \mathbf{1708.04\angle -8.57^\circ\text{ V/phase}}$$
- **Magnitude:** $E_b = \mathbf{1708.04\text{ V/phase}}$.

#### 25. (p. 19, Q.8 a) — Even Semester Exam 2020 (EEE 2205)) Prove that the internal power developed per phase by a synchronous motor is, $P_D = E_g I_a \cos(\alpha - \theta)$; where symbols have their usual meaning.

- Let $\mathbf{V}_\varphi = V_\varphi\angle 0^\circ$ be the applied phase voltage, $\mathbf{E}_g = E_g\angle -\alpha$ be the generated (back) EMF lagging $\mathbf{V}_\varphi$ by torque angle $\alpha$, and $\mathbf{I}_a = I_a\angle -\theta$ be the armature current lagging $\mathbf{V}_\varphi$ by power factor angle $\theta$.
- The angle between $\mathbf{E}_g$ and $\mathbf{I}_a$ is $(-\theta) - (-\alpha) = \alpha - \theta$.
- **Power Balance per Phase:**
  - Electrical input power: $P_{\text{in}} = V_\varphi I_a \cos\theta$.
  - From $\mathbf{V}_\varphi = \mathbf{E}_g + \mathbf{I}_a(R_a + j X_s)$, multiply by $\mathbf{I}_a^*$:
    $$\mathbf{V}_\varphi \mathbf{I}_a^* = \mathbf{E}_g \mathbf{I}_a^* + I_a^2 R_a + j I_a^2 X_s$$
  - Taking the real part (dropping reactive power $j I_a^2 X_s$):
    $$P_{\text{in}} = \text{Re}(\mathbf{V}_\varphi \mathbf{I}_a^*) = \text{Re}(\mathbf{E}_g \mathbf{I}_a^*) + I_a^2 R_a$$
  - Subtracting the armature copper loss $I_a^2 R_a$ leaves the **internal mechanical power developed per phase ($P_D$)**:
    $$P_D = \text{Re}(\mathbf{E}_g \mathbf{I}_a^*) = \text{Re}\!\left(E_g I_a \angle(-\alpha + \theta)\right) = E_g I_a \cos(\alpha - \theta)$$
  *(Note: For leading pf, $\theta$ is negative, so the angle becomes $\alpha + |\theta|$.)*

#### 26. (p. 19, Q.8 b) — Even Semester Exam 2020 (EEE 2205)) Draw and explain the V-curves and the inverted V-curves of synchronous machine.

→ *Very similar to Q.13 above — see answer to Q.13.*

#### 27. (p. 19, Q.8 c) — Even Semester Exam 2020 (EEE 2205)) The total power taken by an industrial plant connected to a three-phase $220\text{ V}$ supply is $200\text{ kW}$ at a lagging pf of $0.80$. A $50\text{ kVA}$ synchronous condenser is connected in parallel with the load.

(i) What is new total kVA on the system?
(ii) What is the new pf?
(iii) What kVA synchronous condenser is required to give a system power factor of $1.0$?

- **Original Load:** $P = 200\text{ kW}$, $\text{pf}_1 = 0.80$ lagging ($\theta_1 = \cos^{-1}(0.80) = 36.87^\circ \implies \tan\theta_1 = 0.75$).
  $$Q_1 = 200 \times 0.75 = 150\text{ kVAR (lagging)}$$
- **With $50\text{ kVA}$ Synchronous Condenser** ($P_c \approx 0$, $Q_c = 50\text{ kVAR}$ leading):
  $$Q_{\text{new}} = Q_1 - Q_c = 150 - 50 = 100\text{ kVAR (lagging)}$$
- **(i) New Total kVA ($S_{\text{new}}$):**
  $$S_{\text{new}} = \sqrt{P^2 + Q_{\text{new}}^2} = \sqrt{200^2 + 100^2} = \mathbf{223.61\text{ kVA}}$$
- **(ii) New Power Factor ($\text{pf}_{\text{new}}$):**
  $$\text{pf}_{\text{new}} = \frac{P}{S_{\text{new}}} = \frac{200}{223.61} = \mathbf{0.8944\text{ lagging}}$$
- **(iii) Condenser kVA for Unity PF:**
  - To cancel all lagging kVAR ($Q_{\text{new}} = 0$), the condenser must supply $Q_c = Q_1 = \mathbf{150\text{ kVA}}$.

#### 28. (p. 21, Q.7 (a) — Even Semester Exam 2019 (EEE 2205)) Derive the equation of torque in a single coil synchronous machine.

- Consider a single-coil rotor carrying current producing magnetic flux/MMF $\mathbf{F}_R$ inside a stator producing rotating magnetic field $\mathbf{B}_S$ (or $\mathbf{F}_S$), separated by torque angle $\delta$.
- Using the Lorentz force / magnetic field interaction:
  - Force on each axial coil side of length $l$ with $N$ turns carrying current $i$ in uniform stator flux density $B_S$: $F = N i l B_S$.
  - With coil radius $r$ and angle $\delta$ between the rotor magnetic axis ($\mathbf{B}_R \propto i$) and $\mathbf{B}_S$, the perpendicular lever arm is $r\sin\delta$.
  - Total induced torque from both sides of the coil (area $A = 2rl$):
    $$\tau_{\text{ind}} = 2 F (r \sin\delta) = 2 N r l i B_S \sin\delta = (N i A) B_S \sin\delta = k B_R B_S \sin\delta$$
  - Alternatively, in terms of stator MMF $F_S$, rotor MMF $F_R$, and net flux $\Phi_{\text{net}}$:
    $$\tau_{\text{ind}} = k \mathbf{B}_R \times \mathbf{B}_S = k B_R B_S \sin\delta$$
  - Since $\mathbf{E}_A \propto B_R$ and $\mathbf{V}_\varphi \propto B_{\text{net}}$, in electrical quantities (neglecting $R_a$):
    $$T_{\text{ind}} = \frac{P_m}{\omega_s} = \frac{3 V_\varphi E_A}{\omega_s X_s}\sin\delta$$

#### 29. (p. 21, Q.7 (b) — Even Semester Exam 2019 (EEE 2205)) Explain, with the aid of phasor diagram, the effect of change in shaft load on the synchronous motor operation in brief.

- At constant supply voltage $V_\varphi$ and constant field current $I_f$ ($|\mathbf{E}_A| = \text{const.}$):
  1. When shaft load increases, the rotor momentarily slows down, causing the **torque angle $\delta$ to increase** so that $P_m = \frac{3 V_\varphi E_A}{X_s}\sin\delta$ matches the new load.
  2. Speed returns to exact synchronous speed $n_s$ at the larger $\delta$.
  3. On the phasor diagram, $\mathbf{E}_A$ swings downward along a circle of radius $|\mathbf{E}_A|$.
  4. The resultant voltage $\mathbf{E}_r = \mathbf{V}_\varphi - \mathbf{E}_A = j X_s \mathbf{I}_A$ **increases**, so **armature current $I_A$ increases**.
  5. The power factor angle $\theta$ shifts toward **lagging** (if initially leading, pf improves toward unity and then becomes lagging; if initially lagging, it becomes more lagging).

#### 30. (p. 21, Q.7 (c) — Even Semester Exam 2019 (EEE 2205)) A $208\text{ V}$, $50\text{ Hz}$, $45\text{ hp}$, 8-pole, delta-connected synchronous motor has a per phase synchronous reactance of $2.5\ \Omega$ and negligible armature resistance. Assume the efficiency of the motor is $82\%$. If the motor is supplying a $15\text{ hp}$ load at a pf. of $0.80$ leading, find the intake current and the induced voltage in per phase values and the torque angle.

- **Given:** $\Delta$-connected ($V_\varphi = V_L = 208\text{ V}$), $X_s = 2.5\ \Omega$, $R_a = 0$, $\eta = 0.82$, $P_{\text{out}} = 15\text{ hp} = 15 \times 746 = 11,190\text{ W}$, $\text{pf} = 0.80$ leading ($\theta = +36.87^\circ$).
- **Input Power:**
  $$P_{\text{in}} = \frac{P_{\text{out}}}{\eta} = \frac{11,190}{0.82} = 13,646.34\text{ W}$$
- **Line & Phase Intake Current:**
  $$I_L = \frac{P_{\text{in}}}{\sqrt{3}\, V_L \cos\theta} = \frac{13,646.34}{\sqrt{3} \times 208 \times 0.80} = \mathbf{47.35\text{ A}}$$
  $$I_A = \frac{I_L}{\sqrt{3}} = \frac{47.35}{\sqrt{3}} = \mathbf{27.34\text{ A/phase}} \quad (\mathbf{I}_A = 27.34\angle +36.87^\circ\text{ A})$$
- **Induced Voltage per Phase ($\mathbf{E}_A$) & Torque Angle ($\delta$):**
  - Convert $\mathbf{I}_A$ to rectangular form:
    $$\mathbf{I}_A = 27.34(\cos 36.87^\circ + j\sin 36.87^\circ) = 21.87 + j 16.40\text{ A}$$
  - Compute the reactance drop:
    $$j X_s \mathbf{I}_A = j(2.5)(21.87 + j 16.40) = -41.00 + j 54.68\text{ V}$$
  - Subtract from $\mathbf{V}_\varphi = 208 + j 0\text{ V}$:
    $$\mathbf{E}_A = \mathbf{V}_\varphi - j X_s \mathbf{I}_A = (208 + j 0) - (-41.00 + j 54.68) = 249.00 - j 54.68\text{ V}$$
    $$|\mathbf{E}_A| = \sqrt{249.00^2 + (-54.68)^2} = \mathbf{254.94\text{ V/phase}}, \qquad \angle\mathbf{E}_A = \tan^{-1}\!\left(\frac{-54.68}{249.00}\right) = \mathbf{-12.38^\circ}$$
    $$\mathbf{E}_A = \mathbf{254.94\angle -12.38^\circ\text{ V/phase}}$$
  - Induced voltage: $E_A = \mathbf{254.94\text{ V/phase}}$.
  - Torque angle: $\delta = \mathbf{12.38^\circ}$.

#### 31. (p. 21, Q.8 (a) — Even Semester Exam 2019 (EEE 2205)) "A synchronous motor has no self-starting torque"- justify this statement.

→ *Very similar to Q.5 above — see the first part of Q.5.*

#### 32. (p. 21, Q.8 (b) — Even Semester Exam 2019 (EEE 2205)) Briefly describe the phenomenon of hunting in a synchronous machine. How is it remedied?

→ *Very similar to Q.15 above — see answer to Q.15.*

#### 33. (p. 21, Q.8 (c) — Even Semester Exam 2019 (EEE 2205)) Explain effects of carrying excitation on the armature current and pf. in a synchronous motor. Also, draw V-curves.

*(Note: "carrying" is a scan typo for "varying".)*
→ *Very similar to Q.13 and Q.23 above — see answers to Q.13 and Q.23.*

#### 34. (p. 22, Q.7 (a) — Even Semester Exam 2018 (EEE 2205)) With necessary phasor diagram explain the effects of load changes on synchronous motor. With the increase of load how the power factor of the motor changes?

→ *Very similar to Q.8 and Q.29 above — see answers to Q.8 and Q.29.*

#### 35. (p. 22, Q.7 (b) — Even Semester Exam 2018 (EEE 2205)) Explain how synchronous motor can be used for power factor correction of the supply system.

- Most industrial loads (induction motors, transformers) draw **lagging reactive power** ($Q_L > 0$).
- An **over-excited synchronous motor** connected in parallel with the plant load operates at a **leading power factor**, drawing leading current (i.e., supplying lagging kVAR $Q_m$ to the load).
- By adjusting the motor's DC field current $I_f$, $Q_m$ cancels part or all of $Q_L$, reducing the net reactive power $Q_{\text{net}} = Q_L - Q_m$ drawn from the utility.
- This raises the overall system power factor ($\text{pf}_{\text{new}} = \frac{P_{\text{total}}}{\sqrt{P_{\text{total}}^2 + Q_{\text{net}}^2}}$), lowers line current, reduces $I^2R$ losses, and improves voltage regulation—while optionally also driving a mechanical load.

#### 36. (p. 22, Q.7 (c) — Even Semester Exam 2018 (EEE 2205)) Describe the V-curves. Explain the terms under, over and normal excitations of synchronous motor.

- **V-Curves:** → *See Q.13 above.*
- **Excitation States (at constant load):**
  - **Normal Excitation:** Field current $I_f$ adjusted so $E_A\cos\delta = V_\varphi$. Armature current $I_A$ is at its **minimum** and in phase with $V_\varphi$ (**unity pf**).
  - **Under-Excitation:** $I_f$ is below normal ($E_A\cos\delta < V_\varphi$). The motor draws magnetizing reactive power from the AC line and operates at a **lagging pf**.
  - **Over-Excitation:** $I_f$ is above normal ($E_A\cos\delta > V_\varphi$). The motor supplies magnetizing reactive power to the AC line and operates at a **leading pf**.

#### 37. (p. 24, Q.7 (a) — Even Semester Exam 2017 (EEE 2205)) "Synchronous motor is not inherently self-starting"- Explain.

→ *Very similar to Q.5 above — see the first part of Q.5.*

#### 38. (p. 24, Q.7 (b) — Even Semester Exam 2017 (EEE 2205)) Define coupling/torque angle, $\alpha$. Show that mechanical power developed by a synchronous motor is as follows:

$$P_m = 3 \frac{E_b V}{X_s} \sin\alpha\text{ , where the symbols have their usual meanings.}$$

- **Coupling / Torque Angle ($\alpha$ or $\delta$):** The electrical angular displacement between the stator rotating magnetic field (applied voltage $\mathbf{V}$) and the rotor magnetic field (back EMF $\mathbf{E}_b$), i.e., the angle by which $\mathbf{E}_b$ lags $\mathbf{V}$.
- **Derivation:** → *See Q.6 above (multiplying per-phase power $P_{m,\varphi} = \frac{V E_b}{X_s}\sin\alpha$ by $3$ for a 3-phase motor).*

#### 39. (p. 24, Q.8 (a) — Even Semester Exam 2017 (EEE 2205)) Explain how the power factor and the armature current of synchronous motor changes if the field current is varied above and below normal excitation.

→ *Very similar to Q.23 and Q.36 above — see answers to Q.23 and Q.36.*

#### 40. (p. 24, Q.8 (b) — Even Semester Exam 2017 (EEE 2205)) What is V-curve? Describe the effect of changing excitation on constant load with necessary diagrams.

→ *Very similar to Q.13 and Q.23 above — see answers to Q.13 and Q.23.*

#### 41. (p. 24, Q.8 (c) — Even Semester Exam 2017 (EEE 2205)) A $25000\text{ KVA}$ alternator supplies a transmission line. Full KVA at $0.707$ lagging power factor is taken by the load. A synchronous condenser is used to bring the system power factor to $0.85$ lagging. (i) What is the KVA rating of the synchronous condenser? (ii) What is the new total KVA?

- **Original Load:** $S_1 = 25,000\text{ kVA}$, $\text{pf}_1 = 0.707$ lagging ($\theta_1 = 45.01^\circ$).
  $$P = S_1 \cos\theta_1 = 25,000 \times 0.707 = 17,675\text{ kW}$$
  $$Q_1 = S_1 \sin\theta_1 = 25,000 \times \sin(45.01^\circ) = 17,680.34\text{ kVAR (lagging)}$$
- **After Condenser ($\text{pf}_2 = 0.85$ lagging, $\theta_2 = 31.79^\circ$):**
  $$Q_2 = P \tan\theta_2 = 17,675 \times \tan(31.79^\circ) = 10,953.98\text{ kVAR (lagging)}$$
- **(i) kVA Rating of Synchronous Condenser ($Q_c$):**
  $$S_c = Q_c = Q_1 - Q_2 = 17,680.34 - 10,953.98 = \mathbf{6,726.36\text{ kVA}}$$
- **(ii) New Total kVA ($S_2$):**
  $$S_2 = \frac{P}{\text{pf}_2} = \frac{17,675}{0.85} = \mathbf{20,794.12\text{ kVA}}$$

---

### **Additional Synchronous Motor Questions from 2016–2002 Papers & Class Tests**

> [!abstract]- Core Concepts: Synchronous Impedance, Torques, Damper Winding & Power Triangles
> - **Resultant Voltage & Armature Current (with $R_a$):**
>   $$\mathbf{E}_r = \mathbf{V}_\varphi - \mathbf{E}_g = \mathbf{I}_a \mathbf{Z}_s, \qquad \mathbf{Z}_s = R_a + j X_s = Z_s\angle\theta_s$$
>   where $X_s = X_l + X_{ar}$ and $\theta_s = \tan^{-1}(X_s / R_a)$ is the **synchronous impedance angle**.
> - **Internal Power Developed ($P_D$):**
>   $$P_{D,\varphi} = E_g I_a \cos(\alpha - \theta) \quad (\text{lagging } \theta > 0), \qquad P_{D,3\varphi} = 3 P_{D,\varphi}$$
> - **Key Torque Definitions:**
>   - **Starting torque:** Torque developed at standstill ($n = 0$).
>   - **Running torque:** Torque available to drive the load at synchronous speed.
>   - **Pull-in torque:** Maximum load torque against which the motor can pull into synchronism when DC excitation is applied.
>   - **Pull-out torque:** Maximum torque the motor can develop at synchronous speed before losing synchronism ($\delta = 90^\circ$ or $\delta = \theta_s$ with $R_a$).
> - **Slipping a Pole:** When load torque exceeds pull-out torque ($\delta > 90^\circ$), the rotor falls out of synchronism and slips past stator poles.
> - **Power Triangle for PF Correction:** $Q_1 = P_1\tan\theta_1$, $Q_{\text{new}} = (P_1 + P_m)\tan\theta_{\text{new}}$, $Q_m = Q_1 - Q_{\text{new}}$.

#### 42. (p. 26, Q.7 (a) — Even Semester Exam 2016 (EEE 2205)) Define (i) Load angle, (ii) Hunting, (iii) Slipping a pole, (iv) Synchronous impedance angle

- **(i) Load Angle ($\delta$ or $\alpha$):** The electrical angle by which the rotor field axis ($\mathbf{E}_g$) lags behind the stator rotating magnetic field ($\mathbf{V}_\varphi$) under load.
- **(ii) Hunting:** Periodic oscillation of the rotor about its new equilibrium load angle $\delta$ after a sudden disturbance in load or supply.
- **(iii) Slipping a Pole:** When shaft load exceeds the pull-out torque, the rotor loses synchronism and slips past one or more stator pole pairs, causing severe current surges and noise.
- **(iv) Synchronous Impedance Angle ($\theta_s$):** The phase angle of the synchronous impedance $\mathbf{Z}_s = R_a + j X_s$, given by $\theta_s = \tan^{-1}\!\left(\frac{X_s}{R_a}\right)$ (typically $80^\circ\text{–}90^\circ$).

#### 43. (p. 26, Q.7 (b) — Even Semester Exam 2016 (EEE 2205)) Draw and explain the phasor diagram of a synchronous motor operating at lagging and leading power factor.

- **Reference:** $\mathbf{V}_\varphi = V_\varphi\angle 0^\circ$, $\mathbf{E}_r = \mathbf{V}_\varphi - \mathbf{E}_g = \mathbf{I}_a \mathbf{Z}_s$, where $\mathbf{I}_a$ lags $\mathbf{E}_r$ by $\theta_s = \tan^{-1}(X_s/R_a) \approx 90^\circ$.
- **Lagging Power Factor (Under-excited):**
  - $\mathbf{I}_a$ lags $\mathbf{V}_\varphi$ by $\theta$.
  - $\mathbf{I}_a \mathbf{Z}_s$ leads $\mathbf{I}_a$ by $\theta_s$, so $\mathbf{E}_g = \mathbf{V}_\varphi - \mathbf{I}_a \mathbf{Z}_s$ has a smaller magnitude ($E_g\cos\delta < V_\varphi$) and lags $\mathbf{V}_\varphi$ by $\delta$.
- **Leading Power Factor (Over-excited):**
  - $\mathbf{I}_a$ leads $\mathbf{V}_\varphi$ by $\theta$.
  - $\mathbf{I}_a \mathbf{Z}_s$ points upward/leftward, so $\mathbf{E}_g = \mathbf{V}_\varphi - \mathbf{I}_a \mathbf{Z}_s$ has a larger magnitude ($E_g\cos\delta > V_\varphi$) and lags $\mathbf{V}_\varphi$ by $\delta$.

#### 44. (p. 26, Q.7 (c) — Even Semester Exam 2016 (EEE 2205)) A $200\text{-hp}$, $2300\text{-V}$, 6-pole, $50\text{ Hz}$ polyphase synchronous motor has a star connected stator. The dc armature resistance per phase is $0.72\ \Omega$, and the leakage reactance and resistance due to armature reaction per phase are $5\ \Omega$ and $15\ \Omega$ respectively. If the motor is operating at a torque angle of $15^\circ$ and the generated voltage is $1500\text{ V}$ per phase. Calculate (i) armature current, (ii) power factor, (iii) power delivered in hp.

*(Note: "resistance due to armature reaction" is the standard scan/exam wording for armature reaction reactance $X_{ar} = 15\ \Omega$, giving $X_s = X_l + X_{ar} = 5 + 15 = 20\ \Omega$.)*
- **Given:** Y-connected, $V_\varphi = \frac{2300}{\sqrt{3}} = 1327.91\text{ V}$, $R_a = 0.72\ \Omega$, $X_s = 5 + 15 = 20\ \Omega$, $\mathbf{Z}_s = 0.72 + j 20\ \Omega$ ($|\mathbf{Z}_s| = \sqrt{0.72^2 + 20^2} = 20.01\ \Omega$, $\theta_s = \tan^{-1}(20/0.72) = 87.94^\circ$), $\delta = 15^\circ$, $\mathbf{E}_g = 1500\angle -15^\circ\text{ V}$.
- **(i) Armature Current ($I_a$):**
  - Convert $\mathbf{E}_g$ to rectangular form:
    $$\mathbf{E}_g = 1500(\cos(-15^\circ) + j\sin(-15^\circ)) = 1448.89 - j 388.23\text{ V}$$
  - Subtract from $\mathbf{V}_\varphi = 1327.91 + j 0\text{ V}$ to find resultant voltage $\mathbf{E}_r$:
    $$\mathbf{E}_r = \mathbf{V}_\varphi - \mathbf{E}_g = (1327.91 + j 0) - (1448.89 - j 388.23) = -120.98 + j 388.23\text{ V}$$
    $$|\mathbf{E}_r| = \sqrt{(-120.98)^2 + 388.23^2} = 406.64\text{ V}, \qquad \angle\mathbf{E}_r = 180^\circ + \tan^{-1}\!\left(\frac{388.23}{-120.98}\right) = 107.31^\circ$$
  - Divide by $\mathbf{Z}_s$:
    $$\mathbf{I}_a = \frac{\mathbf{E}_r}{\mathbf{Z}_s} = \frac{406.64\angle 107.31^\circ}{20.01\angle 87.94^\circ} = \mathbf{20.32\angle +19.37^\circ\text{ A}}$$
- **(ii) Power Factor:**
  $$\text{pf} = \cos(19.37^\circ) = \mathbf{0.9434\text{ leading}}$$
- **(iii) Power Delivered (Developed) in hp:**
  $$P_D = 3 E_g I_a \cos(\text{angle between }\mathbf{E}_g\text{ and }\mathbf{I}_a) = 3(1500)(20.32)\cos(15^\circ + 19.37^\circ) = 75,473\text{ W}$$
  $$P_D\text{ (in hp)} = \frac{75,473}{746} = \mathbf{101.17\text{ hp}}$$

#### 45. (p. 26, Q.8 (a) — Even Semester Exam 2016 (EEE 2205)) What is a synchronous condenser? Why is it used? Explain working of synchronous condensers with is phasor diagram.

- **Synchronous Condenser & Uses:** → *See Q.3 above.*
- **Why Rated in kVA Instead of hp:** Because it runs at **no-load** (delivers zero mechanical horsepower to a shaft); its purpose is to supply reactive power (kVAR), which together with small internal losses determines its **apparent power rating in kVA** ($S = \sqrt{3}V_L I_L$).
- **Phasor Diagram:** At no-load, $\delta \approx 0^\circ$, $\mathbf{E}_A > \mathbf{V}_\varphi$ (over-excited) and $\mathbf{E}_A$ is nearly in phase with $\mathbf{V}_\varphi$. Thus $j X_s \mathbf{I}_A = \mathbf{V}_\varphi - \mathbf{E}_A$ points along $-180^\circ$, placing $\mathbf{I}_A$ at nearly $+90^\circ$ (leading $\mathbf{V}_\varphi$).

#### 46. (p. 27, Q.5 (a) — Even Semester Exam 2015 (EEE 2205)) Explain how a three phase synchronous motor can be operated as a variable p.f. load.

- Unlike an induction motor (which always draws lagging reactive current), a synchronous motor's rotor flux is supplied independently by a **DC field winding**.
- By varying the **DC field current $I_f$** via a field rheostat:
  - **Under-excited ($I_f < I_{f,\text{normal}}$):** Draws lagging current (acts as an inductive load).
  - **Normal excitation:** Draws unity-pf current (acts as a purely resistive load).
  - **Over-excited ($I_f > I_{f,\text{normal}}$):** Draws leading current (acts as a capacitive load).
- Thus, at any shaft load, its power factor can be continuously varied from lagging through unity to leading.

#### 47. (p. 27, Q.5 (b) — Even Semester Exam 2015 (EEE 2205)) For polyphase synchronous motor, define (i) starting torque, (ii) running torque, (iii) pull-in torque, and (iv) pull-out torque.

- **(i) Starting Torque:** The torque developed by the motor at standstill ($n = 0$) when rated voltage and frequency are applied (e.g., via damper windings).
- **(ii) Running Torque:** The torque developed by the motor at synchronous speed to drive the connected mechanical load.
- **(iii) Pull-in Torque:** The maximum constant load torque under which the motor can pull its connected inertia into synchronism when DC field excitation is applied.
- **(iv) Pull-out Torque:** The maximum sustained torque the motor can develop at synchronous speed without losing synchronism ($\delta = 90^\circ$ if $R_a = 0$).

#### 48. (p. 27, Q.5 (c) — Even Semester Exam 2015 (EEE 2205)) The total load on a $2300\text{ V}$ polyphase system is $2500\text{ kVA}$ at a lagging power factor of $0.75$. A synchronous condenser is connected in parallel with the load to bring the system power factor to $0.9$ lagging. (i) What is the kVA rating of the condenser? (ii) What is the new system kVA?

- **Original Load:** $S_1 = 2500\text{ kVA}$, $\text{pf}_1 = 0.75$ lagging ($\theta_1 = 41.41^\circ$).
  $$P = 2500 \times 0.75 = 1875\text{ kW}, \qquad Q_1 = 2500 \sin(41.41^\circ) = 1653.59\text{ kVAR (lagging)}$$
- **New System ($\text{pf}_2 = 0.90$ lagging, $\theta_2 = 25.84^\circ$):**
  $$Q_2 = P \tan(25.84^\circ) = 1875 \times 0.4843 = 908.10\text{ kVAR (lagging)}$$
- **(i) Condenser kVA Rating ($Q_c$):**
  $$S_c = Q_c = Q_1 - Q_2 = 1653.59 - 908.10 = \mathbf{745.49\text{ kVA}}$$
- **(ii) New System kVA ($S_2$):**
  $$S_2 = \frac{P}{\text{pf}_2} = \frac{1875}{0.90} = \mathbf{2083.33\text{ kVA}}$$

#### 49. (p. 27, Q.6 (b) — Even Semester Exam 2015 (EEE 2205)) What is damper winding? Write the functions of damper winding.

- **Damper (Amortisseur) Winding:** Heavy copper or aluminum bars embedded in slots in the pole faces of the synchronous rotor and short-circuited at both ends by end-rings (forming a squirrel-cage winding).
- **Functions:**
  1. **Self-Starting:** Produces induction-motor starting torque at standstill so the synchronous motor can accelerate near synchronous speed.
  2. **Damping Hunting:** Whenever rotor speed deviates from $n_s$ during load transients, currents are induced in the damper bars that oppose the oscillation (Lenz's law), restoring steady synchronous operation.

#### 50. (p. 27, Q.7 (d) — Even Semester Exam 2015 (EEE 2205)) How does the damper winding of a synchronous motor minimize hunting?

- During steady-state synchronous operation ($n = n_s$), the damper bars move at the same speed as the stator RMF, so **zero EMF and zero current** are induced in them.
- During hunting, the rotor oscillates slightly faster and slower than $n_s$.
- Whenever $n \neq n_s$, the damper bars cut the stator RMF, inducing currents that produce an **induction torque opposing the relative motion** (acting as an electromagnetic brake when $n > n_s$ and as a motor when $n < n_s$), rapidly damping out the oscillations.

#### 51. (p. 27, Q.8 (a) — Even Semester Exam 2015 (EEE 2205)) Why cannot a synchronous motor start by itself?

→ *Very similar to Q.5 above — see the first part of Q.5.*

#### 52. (p. 27, Q.8 (b) — Even Semester Exam 2015 (EEE 2205)) How can synchronous motor be started by reducing the speed of the stator magnetic field?

→ *Very similar to Q.1 above — see answer to Q.1.*

#### 53. (p. 27, Q.8 (c) — Even Semester Exam 2015 (EEE 2205)) A $100\text{ hp}$, $440\text{ V}$, $1200\text{ rpm}$, $60\text{ Hz}$ polyphase synchronous motor has a Y-connected stator and is designed to operate at unity power factor at full load. The rated line current is $100\text{ A}$. The armature resistance is $0.08\ \Omega$ per phase and the synchronous reactance is $2.5\ \Omega$ per phase. Determine (i) the generated voltage per phase and (ii) the torque angle & the horse power developed at rated conditions.

- **Given:** Y-connected, $V_\varphi = \frac{440}{\sqrt{3}} = 254.03\text{ V}$, $\text{pf} = 1.0$ ($\mathbf{I}_a = 100\angle 0^\circ\text{ A}$), $\mathbf{Z}_s = 0.08 + j 2.5\ \Omega$.
- **(i) Generated Voltage per Phase ($\mathbf{E}_b$):**
  - Compute the impedance drop $\mathbf{I}_a \mathbf{Z}_s$:
    $$\mathbf{I}_a \mathbf{Z}_s = (100 + j 0)(0.08 + j 2.5) = 8.00 + j 250.00\text{ V}$$
  - Subtract from $\mathbf{V}_\varphi = 254.03 + j 0\text{ V}$:
    $$\mathbf{E}_b = \mathbf{V}_\varphi - \mathbf{I}_a \mathbf{Z}_s = (254.03 + j 0) - (8.00 + j 250.00) = 246.03 - j 250.00\text{ V}$$
    $$|\mathbf{E}_b| = \sqrt{246.03^2 + (-250.00)^2} = \mathbf{350.76\text{ V/phase}}, \qquad \angle\mathbf{E}_b = \tan^{-1}\!\left(\frac{-250.00}{246.03}\right) = \mathbf{-45.46^\circ}$$
    $$\mathbf{E}_b = \mathbf{350.76\angle -45.46^\circ\text{ V/phase}}$$
  - Magnitude: $E_b = \mathbf{350.76\text{ V/phase}}$.
- **(ii) Torque Angle ($\delta$) & Horsepower Developed ($P_D$):**
  - Torque angle: $\delta = \mathbf{45.46^\circ}$.
  - Power developed:
    $$P_D = 3 E_b I_a \cos\delta = 3(350.76)(100)\cos(45.46^\circ) = 73,809\text{ W} = \mathbf{98.94\text{ hp}}$$
    *(Check: $P_{\text{in}} - 3 I_a^2 R_a = 3(254.03)(100) - 3(100^2)(0.08) = 76,209 - 2,400 = 73,809\text{ W}$.)*

#### 54. (p. 28, Q.7 (a) — 4th Semester Exam 2014 (EEE 2205)) Prove that the internal power developed per phase in a synchronous motor $P_D = E_g I_a \cos(\alpha - \theta)$ for lagging p.f. where symbols have their usual meaning.

→ *Very similar to Q.25 above — see answer to Q.25.*

#### 55. (p. 28, Q.8 (a) — 4th Semester Exam 2014 (EEE 2205)) What is synchronous condenser? Why is it used? When synchronous condenser is used to improve the power factor, why is it preferred to raise the total power factor to approximately $90\%$ rather than to unity?

- **Synchronous Condenser & Uses:** → *See Q.3 above.*
- **Why $90\%$ (0.90) is Preferred Over Unity (1.0):**
  - From $Q_c = P(\tan\theta_1 - \tan\theta_2)$, improving pf from $0.90$ ($\tan\theta = 0.484$) to $1.0$ ($\tan\theta = 0$) requires a **disproportionately large kVAR capacity** ($0.484 P$) for only a $10\%$ reduction in line current.
  - The capital cost, physical size, and internal losses ($P_c$) of the larger synchronous condenser needed to go from $0.90$ to $1.0$ **outweigh the small additional savings** in line losses and utility billing.

#### 56. (p. 28, Q.8 (b) — 4th Semester Exam 2014 (EEE 2205)) Briefly discuss the armature reaction of synchronous motor.

- **Armature Reaction:** The effect of the stator armature MMF ($\mathbf{F}_a$) on the main air-gap magnetic flux produced by the rotor field ($\mathbf{F}_f$).
- **Effect Depends on Power Factor:**
  - **Unity pf ($\theta = 0^\circ$):** $\mathbf{F}_a$ is **cross-magnetizing** (perpendicular to $\mathbf{F}_f$), distorting the air-gap flux.
  - **Lagging pf (under-excited):** $\mathbf{F}_a$ has a **magnetizing** component that *aids* the weak rotor field $\mathbf{F}_f$ (opposite to a generator at lagging pf).
  - **Leading pf (over-excited):** $\mathbf{F}_a$ has a **demagnetizing** component that *opposes* the strong rotor field $\mathbf{F}_f$ to keep the net air-gap flux constant at the value required by $V_\varphi$.

#### 57. (p. 28, Q.8 (c) — 4th Semester Exam 2014 (EEE 2205)) The total average induction-motor load on a three phase supply system is $500\text{ kVA}$ and operate at an average power factor of $0.60$. (i) What is the capacity of a synchronous condenser connected in parallel with the load that will give an overall power factor of $0.85$ lagging? (ii) Find the new total kVA?

- **Original Load:** $S_1 = 500\text{ kVA}$, $\text{pf}_1 = 0.60$ lagging ($\sin\theta_1 = 0.80$).
  $$P = 500 \times 0.60 = 300\text{ kW}, \qquad Q_1 = 500 \times 0.80 = 400\text{ kVAR (lagging)}$$
- **New System ($\text{pf}_2 = 0.85$ lagging, $\theta_2 = 31.79^\circ$):**
  $$Q_2 = P \tan(31.79^\circ) = 300 \times 0.6197 = 185.92\text{ kVAR (lagging)}$$
- **(i) Synchronous Condenser Capacity ($Q_c$):**
  $$S_c = Q_c = Q_1 - Q_2 = 400 - 185.92 = \mathbf{214.08\text{ kVA}}$$
- **(ii) New Total kVA ($S_2$):**
  $$S_2 = \frac{P}{\text{pf}_2} = \frac{300}{0.85} = \mathbf{352.94\text{ kVA}}$$

#### 58. (p. 43, Q.5 (a) — 5th Semester Exam 2014 (EEE 321, 11 Series)) Show that 3 phase synchronous motor can be operated as a varying power factor load.

→ *Very similar to Q.46 above — see answer to Q.46.*

#### 59. (p. 43, Q.5 (b) — 5th Semester Exam 2014 (EEE 321, 11 Series)) Explain the V-curves of a synchronous motor.

→ *Very similar to Q.13 above — see answer to Q.13.*

#### 60. (p. 43, Q.5 (c) — 5th Semester Exam 2014 (EEE 321, 11 Series)) A synchronous motor absorbing $60\text{ kW}$ is connected in parallel with a factory load of $220\text{ kW}$ having a lagging p.f of $0.8$. If the combined load has $0.95\text{ p.f}$ lagging, what is the value of the leading KVAR supplied by the motor and the working p.f?

- **Factory Load:** $P_1 = 220\text{ kW}$, $\text{pf}_1 = 0.8$ lagging ($\theta_1 = \cos^{-1}(0.8) = 36.87^\circ \implies \tan\theta_1 = 0.75$).
  $$Q_1 = 220 \times 0.75 = 165\text{ kVAR (lagging)}$$
- **Combined Load:** $P_t = 220 + 60 = 280\text{ kW}$, $\text{pf}_t = 0.95$ lagging ($\theta_t = 18.19^\circ$).
  $$Q_t = 280 \tan(18.19^\circ) = 92.03\text{ kVAR (lagging)}$$
- **Leading kVAR Supplied by Motor:**
  $$Q_m = Q_1 - Q_t = 165 - 92.03 = \mathbf{72.97\text{ kVAR (leading)}}$$
- **Motor Working Power Factor:**
  $$S_m = \sqrt{60^2 + 72.97^2} = 94.47\text{ kVA} \implies \text{pf}_m = \frac{60}{94.47} = \mathbf{0.6351\text{ leading}}$$

#### 61. (p. 43, Q.6 (a) — 5th Semester Exam 2014 (EEE 321, 11 Series)) Show that the gross mechanical power developed by a synchronous motor $P_m = \frac{V E_b}{X_s}\sin\delta$, where symbols have their usual meaning.

→ *Very similar to Q.6 above — see answer to Q.6.*

#### 62. (p. 43, Q.6 (c) — 5th Semester Exam 2014 (EEE 321, 11 Series)) Write short note on phase swinging.

→ *Very similar to Q.15 and Q.19 above — see answer to Q.15.*

#### 63. (p. 43, Q.7 (a) — 5th Semester Exam 2014 (EEE 321, 11 Series)) Briefly explain the effect of changing load with constant excitation for a synchronous motor.

→ *Very similar to Q.29 above — see answer to Q.29.*

#### 64. (p. 44, Q.2 (a) — 5th Semester Exam 2013 (EEE 321, 10 Series)) Define hunting and how hunting can be minimized.

→ *Very similar to Q.15 above — see answer to Q.15.*

#### 65. (p. 44, Q.4 (a) — 5th Semester Exam 2013 (EEE 321, 10 Series)) What are the functions of damper winding in a synchronous motor, which procedures are adopted when starting a modern synchronous motor provided with damper winding.

- **Functions of Damper Winding:** → *See Q.49 above.*
- **Starting Procedure with Damper Winding:**
  1. **Short-circuit the DC field winding** through a high-value **discharge resistor** (never leave it open, as high transformer-induced voltage during start would damage insulation; shorting through a resistor also adds starting torque).
  2. Apply **reduced 3-phase AC voltage** (via autotransformer or reactor) to the stator to limit starting inrush current.
  3. The motor accelerates as a **squirrel-cage induction motor** up to near synchronous speed (~95–98% of $n_s$).
  4. Apply **DC excitation** to the field winding (using a polarized field-frequency relay at the optimal slip angle); the rotor locks into synchronism.
  5. Switch stator to **full rated AC voltage**.

#### 66. (p. 44, Q.4 (b) — 5th Semester Exam 2013 (EEE 321, 10 Series)) In addition to correction of pf. give three additional application of the synchronous motor.

1. **Constant-speed industrial drives:** Centrifugal pumps, blowers, air/gas compressors.
2. **Heavy-duty continuous-running machinery:** Ball mills, cement crushers, paper/rubber/steel rolling mills.
3. **Motor-generator (M-G) sets** and frequency changers requiring exact speed stability.

#### 67. (p. 44, Q.5 (a) — 5th Semester Exam 2013 (EEE 321, 10 Series)) Under conditions of normal excitation, describe the effect of increased load on a synchronous motor's (i) torque angle, (ii) power factor angle, and (iii) armature current.

- Starting from **normal excitation** ($\text{pf} = 1.0$, $\theta = 0^\circ$) and increasing shaft load at constant $I_f$:
  - **(i) Torque Angle ($\delta$):** **Increases** to develop higher mechanical power ($P_m \propto \sin\delta$).
  - **(ii) Power Factor Angle ($\theta$):** **Increases in the lagging direction** (since $E_A\cos\delta$ drops below $V_\varphi$, the motor shifts from unity pf to lagging pf).
  - **(iii) Armature Current ($I_A$):** **Increases** significantly because both the active component ($I_A\cos\theta$) and lagging reactive component ($I_A\sin\theta$) increase.

#### 68. (p. 45, Q.6 (a) — 5th Semester Exam 2013 (EEE 321, 10 Series)) Draw and explain the V-curves and inverted V-curves of synchronous machine.

→ *Very similar to Q.13 above — see answer to Q.13.*

#### 69. (p. 45, Q.6 (b) — 5th Semester Exam 2013 (EEE 321, 10 Series)) What is a synchronous condenser? Why is it used? How is it connected in a system?

→ *Very similar to Q.3 above — see answer to Q.3. (It is connected **in parallel** with the inductive load across the AC supply bus.)*

#### 70. (p. 45, Q.6 (c) — 5th Semester Exam 2013 (EEE 321, 10 Series)) A factory draws a lagging load of $2000\text{ kW}$ at a pf of $0.6$ from $6000\text{ V}$ mains. A synchronous capacitor is purchased to raise the overall pf to unity. Assuming that the synchronous capacitor losses are $275\text{ kW}$. Calculate (i) original kVAR of lagging load, (ii) The kVAR needed to bring the pf to unity, (iii) the kVA rating of synchronous capacitor and its pf. (iv) draw the original, added and final power triangles.

- **Given:** $P_1 = 2000\text{ kW}$, $\text{pf}_1 = 0.6$ lagging ($\tan\theta_1 = 1.3333$), $P_c = 275\text{ kW}$.
- **(i) Original Lagging kVAR ($Q_1$):**
  $$Q_1 = P_1 \tan\theta_1 = 2000 \times \frac{0.8}{0.6} = \mathbf{2666.67\text{ kVAR (lagging)}}$$
- **(ii) kVAR Needed for Unity PF ($Q_c$):**
  - To make $Q_{\text{total}} = 0$, the synchronous capacitor must supply:
    $$Q_c = Q_1 = \mathbf{2666.67\text{ kVAR (leading)}}$$
- **(iii) kVA Rating & Power Factor of Synchronous Capacitor:**
  $$S_c = \sqrt{P_c^2 + Q_c^2} = \sqrt{275^2 + 2666.67^2} = \mathbf{2680.81\text{ kVA}}$$
  $$\text{pf}_c = \frac{P_c}{S_c} = \frac{275}{2680.81} = \mathbf{0.1026\text{ leading}}$$
- **(iv) Power Triangles:**
  - **Original:** Horizontal $P_1 = 2000\text{ kW}$, downward $Q_1 = 2666.67\text{ kVAR}$, hypotenuse $S_1 = 3333.33\text{ kVA}$.
  - **Added (Synchronous Capacitor):** Horizontal $P_c = 275\text{ kW}$, upward $Q_c = 2666.67\text{ kVAR}$, hypotenuse $S_c = 2680.81\text{ kVA}$.
  - **Final:** Purely horizontal line $P_{\text{total}} = S_{\text{total}} = 2000 + 275 = 2275\text{ kW (kVA)}$, $Q_{\text{total}} = 0$.

#### 71. (p. 46, Q.5 (a) — 5th Semester Exam 2012 (EEE 321, 09 Series)) Explain how a synchronous motor can be used for power factor correction.

→ *Very similar to Q.35 above — see answer to Q.35.*

#### 72. (p. 46, Q.5 (b) — 5th Semester Exam 2012 (EEE 321, 09 Series)) Define for a synchronous motor: (i) Slipping a pole, (ii) Pull-in torque.

→ *Very similar to Q.42(iii) and Q.47(iii) above — see answers to Q.42 and Q.47.*

#### 73. (p. 46, Q.5 (c) — 5th Semester Exam 2012 (EEE 321, 09 Series)) A $75\text{ kW}$, 3-$\psi$, Y connected, $50\text{ Hz}$, $440\text{ V}$ cylindrical rotor synchronous motor operates at rated condition with $0.8\text{ pf}$ leading. The motor efficiency excluding field and stator losses, is $95\%$ and $x_s = 2.5\ \Omega$. Calculate (i) Mechanical power developed, (ii) Armature current, (iii) Back emf and (iv) Power angle.

→ *Identical to Q.14(i)–(iii) above:*
- **(i) Mechanical power developed:** $P_m = \mathbf{78.95\text{ kW}}$.
- **(ii) Armature current:** $I_a = \mathbf{129.49\text{ A}}$.
- **(iii) Back EMF:** $E_b = \mathbf{517.70\text{ V/phase}}$.
- **(iv) Power angle:** $\delta = \mathbf{30.02^\circ}$.

#### 74. (p. 46, Q.6 (a) — 5th Semester Exam 2012 (EEE 321, 09 Series)) Draw and explain the V-curves and the inverted V-curves of synchronous machine.

→ *Very similar to Q.13 above — see answer to Q.13.*

#### 75. (p. 46, Q.6 (b) — 5th Semester Exam 2012 (EEE 321, 09 Series)) What is the effect of variation in field excitation on synchronous motor? Explain with proper diagrams.

→ *Very similar to Q.23 above — see answer to Q.23.*

#### 76. (p. 46, Q.6 (c) — 5th Semester Exam 2012 (EEE 321, 09 Series)) What are the causes of faulty starting of a synchronous motor?

→ *Very similar to Q.19 above — see the "Reasons a Synchronous Motor Fails to Start" part of Q.19.*

#### 77. (p. 47, Q.7 (a) — 5th Semester Exam 2012 (EEE 321, 09 Series)) Write some applications of polyphase synchronous motor.

→ *Very similar to Q.19 and Q.66 above — see answers to Q.19 and Q.66.*

#### 78. (p. 47, Q.7 (b) — 5th Semester Exam 2012 (EEE 321, 09 Series)) Briefly describe three methods of starting polyphase synchronous motor.

→ *Very similar to Q.5 above — see the "How to Make It Self-Starting" part of Q.5.*

#### 79. (p. 47, Q.7 (c) — 5th Semester Exam 2012 (EEE 321, 09 Series)) A $25\text{-hp}$, $220\text{ V}$, $60\text{ Hz}$ four pole Y-connected synchronous motor is rotating with a light load. The angle between the rotor and stator field is $3^\circ$. The excitation is adjusted for a generated armature voltage per phase of $110\text{ V}$. If the armature resistance per phase is $0.12\ \Omega$ and a synchronous reactance per phase is $1.60\ \Omega$, determine (i) the armature current, (ii) the synchronous impedance angle, (iii) the power factor angle and (iv) the total power input to the motor.

- **Given:** Y-connected, $V_\varphi = \frac{220}{\sqrt{3}} = 127.02\text{ V}$, $\mathbf{E}_g = 110\angle -3^\circ\text{ V}$, $\mathbf{Z}_s = 0.12 + j 1.60\ \Omega$ ($|\mathbf{Z}_s| = \sqrt{0.12^2 + 1.60^2} = 1.6045\ \Omega$, $\theta_s = \tan^{-1}(1.60/0.12) = 85.71^\circ$).
- **Resultant Voltage:**
  - Convert $\mathbf{E}_g$ to rectangular form:
    $$\mathbf{E}_g = 110(\cos(-3^\circ) + j\sin(-3^\circ)) = 109.85 - j 5.76\text{ V}$$
  - Subtract from $\mathbf{V}_\varphi = 127.02 + j 0\text{ V}$:
    $$\mathbf{E}_r = \mathbf{V}_\varphi - \mathbf{E}_g = (127.02 + j 0) - (109.85 - j 5.76) = 17.17 + j 5.76\text{ V}$$
    $$|\mathbf{E}_r| = \sqrt{17.17^2 + 5.76^2} = 18.11\text{ V}, \qquad \angle\mathbf{E}_r = \tan^{-1}\!\left(\frac{5.76}{17.17}\right) = 18.54^\circ$$
- **(i) Armature Current ($I_a$):**
  $$\mathbf{I}_a = \frac{\mathbf{E}_r}{\mathbf{Z}_s} = \frac{18.11\angle 18.54^\circ}{1.6045\angle 85.71^\circ} = \mathbf{11.29\angle -67.17^\circ\text{ A}}$$
- **(ii) Synchronous Impedance Angle ($\theta_s$):**
  $$\theta_s = \tan^{-1}\!\left(\frac{1.60}{0.12}\right) = \mathbf{85.71^\circ}$$
- **(iii) Power Factor Angle ($\theta$):**
  $$\theta = \mathbf{67.17^\circ\text{ lagging}}$$
- **(iv) Total Power Input ($P_{\text{in}}$):**
  $$P_{\text{in}} = 3 V_\varphi I_a \cos\theta = 3(127.02)(11.29)\cos(67.17^\circ) = \mathbf{1668.32\text{ W}}$$

#### 80. (p. 44, Q.5 (b) — 5th Semester Exam 2013 (EEE 321, 10 Series)) A $30\text{ hp}$, $440\text{ V}$, Y connected, six poles, $60\text{ Hz}$, synchronous motor is operating at a load that causes the angle between the rotor and stator field is $10^\circ$. If the field excitation is adjusted to produce a generated phase voltage equal to the applied phase voltage. If the armature resistance per phase is $0.40\ \Omega$ and synchronous reactance per phase is $4.0\ \Omega$ *(scan faint)*, calculate (i) resultant voltage per phase in the armature (ii) the armature current (iii) the power factor angle (iv) the total power input to the synchronous motor.

- **Given:** Y-connected, $V_\varphi = E_g = \frac{440}{\sqrt{3}} = 254.03\text{ V}$, $\delta = 10^\circ$, $\mathbf{E}_g = 254.03\angle -10^\circ\text{ V}$, $\mathbf{Z}_s = 0.40 + j 4.0\ \Omega$ ($|\mathbf{Z}_s| = \sqrt{0.40^2 + 4.0^2} = 4.020\ \Omega$, $\theta_s = \tan^{-1}(4.0/0.40) = 84.29^\circ$).
- **(i) Resultant Voltage per Phase ($\mathbf{E}_r$):**
  - Convert $\mathbf{E}_g$ to rectangular form:
    $$\mathbf{E}_g = 254.03(\cos(-10^\circ) + j\sin(-10^\circ)) = 250.17 - j 44.11\text{ V}$$
  - Subtract from $\mathbf{V}_\varphi = 254.03 + j 0\text{ V}$:
    $$\mathbf{E}_r = \mathbf{V}_\varphi - \mathbf{E}_g = (254.03 + j 0) - (250.17 - j 44.11) = 3.86 + j 44.11\text{ V}$$
    $$|\mathbf{E}_r| = \sqrt{3.86^2 + 44.11^2} = \mathbf{44.28\text{ V}}, \qquad \angle\mathbf{E}_r = \tan^{-1}\!\left(\frac{44.11}{3.86}\right) = \mathbf{85.00^\circ}$$
    $$\mathbf{E}_r = \mathbf{44.28\angle 85.00^\circ\text{ V}}$$
  *(Check via isosceles geometry: $E_r = 2 V_\varphi \sin(\delta/2) = 2(254.03)\sin 5^\circ = 44.28\text{ V}$.)*
- **(ii) Armature Current ($I_a$):**
  $$\mathbf{I}_a = \frac{\mathbf{E}_r}{\mathbf{Z}_s} = \frac{44.28\angle 85.00^\circ}{4.020\angle 84.29^\circ} = \mathbf{11.02\angle +0.71^\circ\text{ A}}$$
- **(iii) Power Factor Angle ($\theta$):**
  $$\theta = \mathbf{0.71^\circ\text{ leading}} \quad (\text{pf} = \cos 0.71^\circ \approx 0.9999\text{ leading})$$
- **(iv) Total Power Input ($P_{\text{in}}$):**
  $$P_{\text{in}} = 3 V_\varphi I_a \cos\theta = 3(254.03)(11.02)\cos(0.71^\circ) = \mathbf{8394.16\text{ W}}$$

#### 81. (p. 48, Q.4 (a) — 5th Semester Exam 2011 (EEE 321, 08 Series)) "Why is a synchronous motor not inherently self starting?"- How can it be started?

→ *Very similar to Q.5 above — see answer to Q.5.*

#### 82. (p. 48, Q.4 (b) — 5th Semester Exam 2011 (EEE 321, 08 Series)) Graphically explain the inverted V curves of a synchronous motor.

→ *Very similar to Q.13 above — see the "Inverted V-Curves" part of Q.13.*

#### 83. (p. 48, Q.4 (c) — 5th Semester Exam 2011 (EEE 321, 08 Series)) Calculate the internal power developed per phase by the synchronous motor when generated voltage is $125\text{ V}$, torque angle is $15^\circ$, power factor angle is $0.7^\circ$ leading and armature current is $13.8\text{ A}$.

- **Given:** $E_g = 125\text{ V}$, $\alpha = 15^\circ$, $\theta = -0.7^\circ$ (leading), $I_a = 13.8\text{ A}$.
- **Formula:** $P_D = E_g I_a \cos(\alpha - \theta)$, where angle between $\mathbf{E}_g = 125\angle -15^\circ$ and $\mathbf{I}_a = 13.8\angle +0.7^\circ$ is $15^\circ + 0.7^\circ = 15.7^\circ$:
  $$P_D = 125 \times 13.8 \times \cos(15.7^\circ) = \mathbf{1660.64\text{ W/phase}}$$

#### 84. (p. 48, Q.5 (a) — 5th Semester Exam 2011 (EEE 321, 08 Series)) What are the functions of damper winding in a synchronous motor ? Which procedures are adopted when starting a modern synchronous motor provided with damper winding ?

→ *Identical to Q.65 above — see answer to Q.65.*

#### 85. (p. 48, Q.5 (b) — 5th Semester Exam 2011 (EEE 321, 08 Series)) What is a synchronous condenser ? Why is it used ?

→ *Very similar to Q.3 above — see answer to Q.3.*

#### 86. (p. 48, Q.5 (c) — 5th Semester Exam 2011 (EEE 321, 08 Series)) A $230\text{ V}$ $30\text{ hp}$ Y-connected synchronous motor has an armature resistance per phase of $0.15\ \Omega$ and a synchronous reactance per phase of $1.64\ \Omega$. Determine (a) armature current, power factor and power input to the motor, when generated voltage is $120\text{ V}$ and changed to $150\text{ V}$, (b) comments on your answer. Assume torque angle as $15^\circ$.

- **Given:** Y-connected, $V_\varphi = \frac{230}{\sqrt{3}} = 132.79\text{ V}$, $\mathbf{Z}_s = 0.15 + j 1.64\ \Omega$ ($|\mathbf{Z}_s| = \sqrt{0.15^2 + 1.64^2} = 1.647\ \Omega$, $\theta_s = \tan^{-1}(1.64/0.15) = 84.77^\circ$), $\delta = 15^\circ$.
- **(a) Case 1: $E_g = 120\text{ V}$ ($\mathbf{E}_g = 120\angle -15^\circ\text{ V}$):**
  - Convert $\mathbf{E}_g$ to rectangular form:
    $$\mathbf{E}_g = 120(\cos(-15^\circ) + j\sin(-15^\circ)) = 115.91 - j 31.06\text{ V}$$
  - Resultant voltage $\mathbf{E}_r$:
    $$\mathbf{E}_r = \mathbf{V}_\varphi - \mathbf{E}_g = (132.79 + j 0) - (115.91 - j 31.06) = 16.88 + j 31.06\text{ V}$$
    $$|\mathbf{E}_r| = \sqrt{16.88^2 + 31.06^2} = 35.35\text{ V}, \qquad \angle\mathbf{E}_r = \tan^{-1}\!\left(\frac{31.06}{16.88}\right) = 61.48^\circ$$
  - Armature current:
    $$\mathbf{I}_a = \frac{\mathbf{E}_r}{\mathbf{Z}_s} = \frac{35.35\angle 61.48^\circ}{1.647\angle 84.77^\circ} = \mathbf{21.46\angle -23.30^\circ\text{ A}}$$
  - $\text{pf} = \cos(23.30^\circ) = \mathbf{0.9185\text{ lagging}}$.
  - $P_{\text{in}} = 3(132.79)(21.46)(0.9185) = \mathbf{7853.67\text{ W}}$.
- **(a) Case 2: $E_g = 150\text{ V}$ ($\mathbf{E}_g = 150\angle -15^\circ\text{ V}$):**
  - Convert $\mathbf{E}_g$ to rectangular form:
    $$\mathbf{E}_g = 150(\cos(-15^\circ) + j\sin(-15^\circ)) = 144.89 - j 38.82\text{ V}$$
  - Resultant voltage $\mathbf{E}_r$:
    $$\mathbf{E}_r = \mathbf{V}_\varphi - \mathbf{E}_g = (132.79 + j 0) - (144.89 - j 38.82) = -12.10 + j 38.82\text{ V}$$
    $$|\mathbf{E}_r| = \sqrt{(-12.10)^2 + 38.82^2} = 40.66\text{ V}, \qquad \angle\mathbf{E}_r = 180^\circ + \tan^{-1}\!\left(\frac{38.82}{-12.10}\right) = 107.31^\circ$$
  - Armature current:
    $$\mathbf{I}_a = \frac{\mathbf{E}_r}{\mathbf{Z}_s} = \frac{40.66\angle 107.31^\circ}{1.647\angle 84.77^\circ} = \mathbf{24.69\angle +22.53^\circ\text{ A}}$$
  - $\text{pf} = \cos(22.53^\circ) = \mathbf{0.9236\text{ leading}}$.
  - $P_{\text{in}} = 3(132.79)(24.69)(0.9236) = \mathbf{9085.64\text{ W}}$.
- **(b) Comments:** Increasing $E_g$ from $120\text{ V}$ (under-excited) to $150\text{ V}$ (over-excited) shifts the power factor from **lagging to leading** and increases both $I_a$ and $P_{\text{in}}$ (at fixed $\delta$).

#### 87. (p. 48, Q.6 (b) — 5th Semester Exam 2011 (EEE 321, 08 Series)) The total power taken by an industrial plant connected to a three phase alternator is $250\text{ kW}$ at a $0.6$ lagging power factor. (a) What is the kVA rating of three phase alternator supplying this load ?. (b) What is the new power factor and kVA rating of three phase alternator if $150\text{ kVA}$ synchronous condenser is connected in parallel with the load ? (c) Comment on your answer.

- **Given:** $P = 250\text{ kW}$, $\text{pf}_1 = 0.6$ lagging ($\tan\theta_1 = 1.3333$).
- **(a) Initial Alternator kVA Rating:**
  $$S_1 = \frac{P}{\text{pf}_1} = \frac{250}{0.6} = \mathbf{416.67\text{ kVA}}$$
  $$Q_1 = P \tan\theta_1 = 250 \times 1.3333 = 333.33\text{ kVAR (lagging)}$$
- **(b) With $150\text{ kVA}$ Synchronous Condenser ($Q_c = 150\text{ kVAR}$ leading):**
  $$Q_2 = Q_1 - Q_c = 333.33 - 150 = 183.33\text{ kVAR (lagging)}$$
  $$S_2 = \sqrt{P^2 + Q_2^2} = \sqrt{250^2 + 183.33^2} = \mathbf{310.02\text{ kVA}}$$
  $$\text{pf}_2 = \frac{P}{S_2} = \frac{250}{310.02} = \mathbf{0.8064\text{ lagging}}$$
- **(c) Comment:** Adding the synchronous condenser improves the system power factor from $0.60$ to $0.8064$ lagging and **frees up $416.67 - 310.02 = 106.65\text{ kVA}$** of alternator capacity to supply additional load.

#### 88. (p. 48, Q.6 (c) — 5th Semester Exam 2011 (EEE 321, 08 Series)) Under the condition of normal excitation describe the effect of increased load on a synchronous motor, torque angle, power factor, and armature current.

→ *Identical to Q.67 above — see answer to Q.67.*

#### 89. (p. 50, Q.5 (a) — 5th Semester Exam 2010 (EEE 321, 07 Series)) Prove that internal power developed per phase in a synchronous motor is equal to the product of the generated voltage and armature current, multiplied by the cosine of the angle between them.

→ *Very similar to Q.25 above — see answer to Q.25.*

#### 90. (p. 50, Q.5 (b) — 5th Semester Exam 2010 (EEE 321, 07 Series)) Graphically explain V-curves and inverted V-curves of a synchronous motor.

→ *Very similar to Q.13 above — see answer to Q.13.*

#### 91. (p. 51, Q.6 (b) — 5th Semester Exam 2010 (EEE 321, 07 Series)) What is rotor angle? "Synchronous motor must have a rotor angle when it is run at load condition" Elucidate with vector diagram.

- **Rotor (Torque) Angle ($\delta$):** The electrical angle between the stator RMF ($\mathbf{V}_\varphi$) and the rotor field ($\mathbf{E}_A$).
- **Why $\delta > 0$ is Required Under Load:**
  - Neglecting $R_a$, the mechanical power developed is $P_m = 3\frac{V_\varphi E_A}{X_s}\sin\delta$.
  - If $\delta = 0^\circ$, $\sin\delta = 0 \implies P_m = 0$ (no torque can be developed).
  - To supply a mechanical shaft load (plus rotational losses), the rotor must lag behind the stator RMF by a finite angle $\delta > 0$ so that $\mathbf{E}_r = \mathbf{V}_\varphi - \mathbf{E}_A$ drives an in-phase component of $\mathbf{I}_A$ into the motor.

#### 92. (p. 51, Q.6 (c) — 5th Semester Exam 2010 (EEE 321, 07 Series)) What is meant by under excited, normally excited and overexcited? How may each of these conditions be brought about in a given synchronous motor?

→ *Very similar to Q.36 above — see answer to Q.36. Each condition is brought about by adjusting the **DC field current $I_f$** via the field rheostat (decreasing $I_f$ for under-excitation, setting $I_f$ for minimum $I_A$ at unity pf for normal excitation, and increasing $I_f$ for over-excitation).*

#### 93. (p. 51, Q.7 (a) — 5th Semester Exam 2010 (EEE 321, 07 Series)) What is a synchronous condenser? Why is it used? How is it connected in a system?

→ *Very similar to Q.3 and Q.69 above — see answer to Q.3.*

#### 94. (p. 51, Q.7 (c) — 5th Semester Exam 2010 (EEE 321, 07 Series)) What is meant by slipping a pole? When does it occur?

- **Slipping a Pole:** Loss of synchronism where the rotor momentarily slows down and slips backward past one or more stator pole pairs.
- **When It Occurs:** When the applied shaft load torque exceeds the motor's **pull-out (maximum) torque** ($\delta > 90^\circ$), or during a severe supply voltage dip or sudden mechanical shock.

#### 95. (p. 52, Q.4 (a) — 5th Semester Exam 2009 (EEE 321)) Explain why a synchronous motor is not inherently self-starting.

→ *Very similar to Q.5 above — see the first part of Q.5.*

#### 96. (p. 52, Q.4 (b) — 5th Semester Exam 2009 (EEE 321)) What is meant by torque angle? What causes it to change? What effect does torque angle have on armature current?

- **Torque Angle ($\delta$):** → *See Q.38.*
- **What Causes It to Change:** Changes in **mechanical shaft load** (increasing load increases $\delta$) or changes in **field excitation $I_f$** at constant load (increasing $I_f$ reduces $\delta$).
- **Effect on Armature Current ($I_a$):** As $\delta$ increases (with constant $E_g$), the resultant voltage $\mathbf{E}_r = \mathbf{V}_\varphi - \mathbf{E}_g$ increases in magnitude, so **armature current $I_a = E_r / Z_s$ increases**.

#### 97. (p. 52, Q.4 (c) — 5th Semester Exam 2009 (EEE 321)) A $200\text{ hp}$ $2300\text{ V}$ six-pole $60\text{ Hz}$ poly-phase synchronous motor has a Y-connected stator. The armature resistance per phase is $1.0\ \Omega$ and the synchronous reactance per phase is $20.0\ \Omega$. If the motor is operating at a torque angle of $15^\circ$ and the generated voltage is $1200\text{ V}$ per phase, calculate

(i) the armature current
(ii) the power factor
(iii) power developed in kW and hp.

- **Given:** Y-connected, $V_\varphi = \frac{2300}{\sqrt{3}} = 1327.91\text{ V}$, $\mathbf{Z}_s = 1.0 + j 20.0\ \Omega$ ($|\mathbf{Z}_s| = \sqrt{1.0^2 + 20.0^2} = 20.025\ \Omega$, $\theta_s = \tan^{-1}(20.0/1.0) = 87.14^\circ$), $\delta = 15^\circ$, $\mathbf{E}_g = 1200\angle -15^\circ\text{ V}$.
- **(i) Armature Current ($\mathbf{I}_a$):**
  - Convert $\mathbf{E}_g$ to rectangular form:
    $$\mathbf{E}_g = 1200(\cos(-15^\circ) + j\sin(-15^\circ)) = 1159.11 - j 310.58\text{ V}$$
  - Subtract from $\mathbf{V}_\varphi = 1327.91 + j 0\text{ V}$:
    $$\mathbf{E}_r = \mathbf{V}_\varphi - \mathbf{E}_g = (1327.91 + j 0) - (1159.11 - j 310.58) = 168.80 + j 310.58\text{ V}$$
    $$|\mathbf{E}_r| = \sqrt{168.80^2 + 310.58^2} = 353.49\text{ V}, \qquad \angle\mathbf{E}_r = \tan^{-1}\!\left(\frac{310.58}{168.80}\right) = 61.48^\circ$$
  - Divide by $\mathbf{Z}_s$:
    $$\mathbf{I}_a = \frac{\mathbf{E}_r}{\mathbf{Z}_s} = \frac{353.49\angle 61.48^\circ}{20.025\angle 87.14^\circ} = \mathbf{17.65\angle -25.66^\circ\text{ A}}$$
- **(ii) Power Factor:**
  $$\text{pf} = \cos(25.66^\circ) = \mathbf{0.9014\text{ lagging}}$$
- **(iii) Power Developed ($P_D$):**
  $$P_D = 3 E_g I_a \cos(-15^\circ - (-25.66^\circ)) = 3(1200)(17.65)\cos(10.66^\circ) = \mathbf{62.45\text{ kW}} = \mathbf{83.72\text{ hp}}$$

#### 98. (p. 52, Q.5 (a) — 5th Semester Exam 2009 (EEE 321)) What is meant by slipping a pole? When does it occure?

→ *Identical to Q.94 above — see answer to Q.94.*

#### 99. (p. 52, Q.5 (b) — 5th Semester Exam 2009 (EEE 321)) What is synchronous condenser? Why is it used? How is it connected in a system?

→ *Identical to Q.69 above — see answer to Q.3 and Q.69.*

#### 100. (p. 52, Q.5 (c) — 5th Semester Exam 2009 (EEE 321)) A $550\text{ V}$ supply line carries a $500\text{ kVA}$ load at a $0.5$ lagging power factor. A synchronous motor operating at $0.80$ leading power factor is added in parallel and supplies a mechanical load of $100\text{ hp}$. The full load ac efficiency of the synchronous motor is 90 percent. For combined load, determine

(i) the power factor
(ii) the total power
(iii) the total kVA.

- **Existing Load:** $S_1 = 500\text{ kVA}$, $\text{pf}_1 = 0.5$ lagging ($\theta_1 = 60^\circ$).
  $$P_1 = 500 \times 0.5 = 250\text{ kW}, \qquad Q_1 = 500 \sin 60^\circ = 433.01\text{ kVAR (lagging)}$$
- **Synchronous Motor:** $P_{\text{out}} = 100\text{ hp} = 74.6\text{ kW}$, $\eta = 0.90$, $\text{pf}_m = 0.80$ leading ($\tan\theta_m = 0.75$).
  $$P_m = \frac{74.6}{0.90} = 82.89\text{ kW}, \qquad Q_m = P_m \tan\theta_m = 82.89 \times 0.75 = 62.17\text{ kVAR (leading)}$$
- **Combined Load:**
  - **(ii) Total Power ($P_t$):** $P_t = P_1 + P_m = 250 + 82.89 = \mathbf{332.89\text{ kW}}$.
  - Net reactive power: $Q_t = Q_1 - Q_m = 433.01 - 62.17 = 370.85\text{ kVAR (lagging)}$.
  - **(iii) Total kVA ($S_t$):** $S_t = \sqrt{P_t^2 + Q_t^2} = \sqrt{332.89^2 + 370.85^2} = \mathbf{498.34\text{ kVA}}$.
  - **(i) Combined Power Factor ($\text{pf}_t$):** $\text{pf}_t = \frac{P_t}{S_t} = \frac{332.89}{498.34} = \mathbf{0.6680\text{ lagging}}$.

#### 101. (p. 52, Q.6 (a) — 5th Semester Exam 2009 (EEE 321)) Draw V-curves and inverted V-curves of synchronous motor. What is meant by the term normally excited, under excited and over excited?

→ *Very similar to Q.13 and Q.36 above — see answers to Q.13 and Q.36.*

#### 102. (p. 52, Q.6 (b) — 5th Semester Exam 2009 (EEE 321)) List and describe briefly any one method of starting poly-phase synchronous motor.

→ *Very similar to Q.5 and Q.65 above — see the damper-winding starting method in Q.65.*

#### 103. (p. 53, Q.5 (a) — 5th Semester Exam 2008 (EEE 321)) Why is synchronous motor not self starting? How can it be started?

→ *Very similar to Q.5 above — see answer to Q.5.*

#### 104. (p. 53, Q.5 (b) — 5th Semester Exam 2008 (EEE 321)) What is a synchronous condenser? Why is it used?

→ *Very similar to Q.3 above — see answer to Q.3.*

#### 105. (p. 53, Q.5 (c) — 5th Semester Exam 2008 (EEE 321)) Explain the V-curves of a synchronous motor.

→ *Very similar to Q.13 above — see answer to Q.13.*

#### 106. (p. 53, Q.6 (a) — 5th Semester Exam 2008 (EEE 321)) When is maximum torque developed in a synchronous motor?

- Neglecting armature resistance ($R_a = 0$), $T_{\text{ind}} = \frac{3 V_\varphi E_A}{\omega_s X_s}\sin\delta$, so maximum (pull-out) torque occurs when $\sin\delta = 1$, i.e., at **torque angle $\delta = 90^\circ$** (electrical).
- Including armature resistance $R_a$, maximum mechanical power/torque developed occurs when $\delta = \theta_s = \tan^{-1}\!\left(\frac{X_s}{R_a}\right)$ (typically around $80^\circ\text{–}88^\circ$).

#### 107. (p. 53, Q.6 (b) — 5th Semester Exam 2008 (EEE 321)) Compare the effect of armature reaction in synchronous motor and synchronous generator.

| Power Factor | Synchronous Generator | Synchronous Motor |
|---|---|---|
| **Unity PF ($\theta = 0^\circ$)** | Cross-magnetizing (distorting) | Cross-magnetizing (distorting) |
| **Lagging PF** | **Demagnetizing** (weakens main field) | **Magnetizing** (aids main field) |
| **Leading PF** | **Magnetizing** (aids main field) | **Demagnetizing** (weakens main field) |

#### 108. (p. 53, Q.6 (c) — 5th Semester Exam 2008 (EEE 321)) What is slipping a pole? Why does it occur?

→ *Very similar to Q.94 above — see answer to Q.94.*

#### 109. (p. 55, Q.5 (a) — 5th Semester Exam (EEE 321)) Explain why a synchronous motor is not inherently self-starting.

→ *Very similar to Q.5 above — see the first part of Q.5.*

#### 110. (p. 55, Q.5 (c) — 5th Semester Exam (EEE 321)) A $30\text{-hp}$, $440\text{ V}$, Y connected synchronous motor is operating at a load that causes the rotor to lag the stator field by 10 electrical degrees. If the field excitation is adjusted to produce a generated phase voltage equal to the applied phase voltage, then what is the resultant voltage per phase in the armature?

- **Given:** Y-connected, $V_\varphi = E_g = \frac{440}{\sqrt{3}} = 254.03\text{ V}$, $\delta = 10^\circ$.
- **Resultant Voltage per Phase ($E_r$):**
  - Since $|\mathbf{V}_\varphi| = |\mathbf{E}_g|$, $\mathbf{V}_\varphi = 254.03\angle 0^\circ\text{ V}$ and $\mathbf{E}_g = 254.03\angle -10^\circ\text{ V}$ form two equal sides of an isosceles phasor triangle with apex angle $\delta = 10^\circ$:
    $$E_r = 2 V_\varphi \sin\!\left(\frac{\delta}{2}\right) = 2(254.03)\sin(5^\circ) = \mathbf{44.28\text{ V/phase}}$$
  *(Rectangular check: $\mathbf{E}_g = 250.17 - j 44.11\text{ V} \implies \mathbf{E}_r = 254.03 - (250.17 - j 44.11) = 3.86 + j 44.11 = 44.28\angle 85.00^\circ\text{ V}$.)*

#### 111. (p. 55, Q.6 (a) — 5th Semester Exam (EEE 321)) What is meant by slipping a pole? When does it occur?

→ *Identical to Q.94 above — see answer to Q.94.*

#### 112. (p. 55, Q.6 (c) — 5th Semester Exam (EEE 321)) The total average induction motor load on a three-phase supply system is $500\text{ kW}$ and operates at an average power factor of $0.60$. (i) What kVA transformer capacity is required to carry this load? (ii) What is the capacity of a synchronous condenser connected in parallel with the load that will give an overall power factor of unity? (iii) What is the new total kVA? (iv) What additional unity power factor load can be connected in parallel without overloading the transformers?

- **Given:** $P = 500\text{ kW}$, $\text{pf}_1 = 0.60$ lagging ($\tan\theta_1 = 1.3333$).
- **(i) Required Transformer Capacity ($S_1$):**
  $$S_1 = \frac{P}{\text{pf}_1} = \frac{500}{0.60} = \mathbf{833.33\text{ kVA}}$$
- **(ii) Synchronous Condenser Capacity for Unity PF ($Q_c$):**
  $$Q_c = Q_1 = P \tan\theta_1 = 500 \times \frac{0.8}{0.6} = \mathbf{666.67\text{ kVA}}$$
- **(iii) New Total kVA ($S_2$):**
  - At unity pf, $S_2 = P = \mathbf{500\text{ kVA}}$.
- **(iv) Additional Unity-PF Load ($P_{\text{add}}$):**
  $$P_{\text{add}} = S_1 - S_2 = 833.33 - 500 = \mathbf{333.33\text{ kW}}$$

#### 113. (p. 55, Q.8 (b) — 5th Semester Exam (EEE 321)) Explain how the speed of a synchronous motor remains unchanged even if (i) the supply voltage changes (ii) the load changes.

- The rotor of a synchronous motor is **magnetically locked** to the stator rotating magnetic field, whose speed $n_s = \frac{120 f}{P}$ depends **only on supply frequency $f$ and number of poles $P$**.
- **(i) If supply voltage $V$ changes:** $n_s$ is unaffected because $f$ and $P$ are constant. To keep $P_m = \frac{3 V E_A}{X_s}\sin\delta$ constant for a given load, the torque angle $\delta$ automatically adjusts (increases if $V$ drops, decreases if $V$ rises) while speed stays $n_s$.
- **(ii) If shaft load changes:** The rotor momentarily decelerates (or accelerates) for a fraction of a second to adjust $\delta$ until $P_m$ matches the new load, then immediately settles back to exact synchronous speed $n_s$ (up to the pull-out limit).

#### 114. (p. 56, Q.2 (c) — 5th Semester Exam 2006 (EEE 321C, 03 Series)) Why is the synchronous motor a special case of a doubly excited dynamo?

- A **doubly excited machine** has electrical excitation on **both** the stator and the rotor.
- In a synchronous motor, the **stator (armature)** is excited by a 3-phase **AC** supply, while the **rotor (field)** is excited by a separate **DC** supply.
- It is a *special case* because one side is AC and the other is DC (unlike AC/AC doubly fed induction machines), so continuous average torque is produced **only at a single speed** ($n = n_s$) where the rotor poles stay synchronized with the stator RMF.

#### 115. (p. 56, Q.3 (a) — 5th Semester Exam 2006 (EEE 321C, 03 Series)) What is synchronous condenser? Why is it used? How is it connected in a system?

→ *Identical to Q.69 above — see answer to Q.3 and Q.69.*

#### 116. (p. 56, Q.3 (b) — 5th Semester Exam 2006 (EEE 321C, 03 Series)) The total load on a $2300\text{ V}$ polyphase system is $2500\text{ kVA}$ at a lagging power factor of $0.75$. A synchronous condenser is connected in parallel with the load to bring the system power factor to $0.90$ lagging. (i) What is the kVA rating of the condenser? (ii) What is the kVA of new system?

→ *Identical to Q.48 above:*
- **(i) Condenser kVA rating:** $\mathbf{745.49\text{ kVA}}$.
- **(ii) New system kVA:** $\mathbf{2083.33\text{ kVA}}$.

#### 117. (p. 56, Q.4 (a) — 5th Semester Exam 2006 (EEE 321C, 03 Series)) Explain why a synchronous motor is not inherently self-starting. Write down the name of four methods used for starting synchronous motor. Explain which of the four methods is most commonly used and why.

- **Why Not Self-Starting:** → *See Q.5.*
- **Four Starting Methods:**
  1. Damper (amortisseur) winding induction starting.
  2. Reduced-frequency (VFD) starting.
  3. Auxiliary (pony) motor starting.
  4. Starting as a slip-ring induction motor (simplex/duplex rotor winding).
- **Most Commonly Used Method:** **Damper winding starting** is most common because it is simple, economical, requires no external prime mover or expensive power electronics, and the same damper bars also damp out hunting during normal operation.

#### 118. (p. 56, Q.4 (c) — 5th Semester Exam 2006 (EEE 321C, 03 Series)) A $500\text{ V}$ supply line carries a $500\text{ kVA}$ load at a $0.50$ lagging p.f. A synchronous motor of $0.8\text{ p.f.}$ leading is added in parallel and supplies a mechanical load of $100\text{ hp}$. The full load AC efficiency of motor is $85\%$. For the combined load determine the power factor, total power and the total kVA.

- **Existing Load:** $S_1 = 500\text{ kVA}$, $\text{pf}_1 = 0.50$ lagging ($\theta_1 = \cos^{-1}(0.50) = 60^\circ$).
  $$P_1 = 500 \times 0.50 = 250\text{ kW}, \qquad Q_1 = 500\sin 60^\circ = 433.01\text{ kVAR (lagging)}$$
- **Synchronous Motor:** $P_{\text{out}} = 100\text{ hp} = 100 \times 0.746 = 74.6\text{ kW}$, $\eta = 0.85$, $\text{pf}_m = 0.80$ leading ($\theta_m = \cos^{-1}(0.80) = 36.87^\circ \implies \tan\theta_m = 0.75$).
  $$P_m = \frac{74.6}{0.85} = 87.76\text{ kW}, \qquad Q_m = P_m \tan\theta_m = 87.76 \times 0.75 = 65.82\text{ kVAR (leading)}$$
- **Combined Load:**
  - **Total Power:** $P_t = 250 + 87.76 = \mathbf{337.76\text{ kW}}$.
  - **Net Reactive Power:** $Q_t = 433.01 - 65.82 = 367.19\text{ kVAR (lagging)}$.
  - **Total kVA:** $S_t = \sqrt{337.76^2 + 367.19^2} = \mathbf{498.91\text{ kVA}}$.
  - **Combined Power Factor:** $\text{pf}_t = \frac{337.76}{498.91} = \mathbf{0.6770\text{ lagging}}$.

#### 119. (p. 56, Q.5 (a) — 5th Semester Exam 2006 (EEE 321C, 03 Series)) Under the conditions of normal excitation describe the effect of increased load on a synchronous motor, torque angle, synchronous impedance angle, power factor and armature current.

→ *Very similar to Q.67 above — see Q.67 for torque angle, power factor, and armature current. Additionally, **synchronous impedance angle ($\theta_s = \tan^{-1}(X_s/R_a)$)** remains **constant** because $R_a$ and $X_s$ are fixed machine parameters.*

#### 120. (p. 57, Q.7 (c) — 5th Semester Exam 2006 (EEE 321C, 03 Series)) What is 'slipping pole' in a synchronous motor? When does it occur?

→ *Identical to Q.94 above — see answer to Q.94.*

#### 121. (p. 58, Q.5 (a) — 5th Semester Exam 2005 (EEE 321C)) List and briefly describe any three methods of starting polyphase synchronous motors.

→ *Very similar to Q.5 above — see the "How to Make It Self-Starting" part of Q.5.*

#### 122. (p. 58, Q.5 (b) — 5th Semester Exam 2005 (EEE 321C)) What is meant by the terms underexcited, normally excited and overexcited? How may each of these conditions be brought about in a given synchronous motor?

→ *Identical to Q.92 above — see answers to Q.36 and Q.92.*

#### 123. (p. 58, Q.5 (c) — 5th Semester Exam 2005 (EEE 321C)) A $30\text{ hp}$, $440\text{ V}$, Y-connected synchronous motor is operating at a load that causes the rotor to lag the stator field by 10 electrical degrees. If the field excitation is adjusted to produce a generated phase voltage equal to the applied phase voltage: (i) what is the resultant voltage per phase in the armature?

→ *Identical to Q.110 above — $E_r = \mathbf{44.28\text{ V/phase}}$.*

#### 124. (p. 58, Q.6 (a) — 5th Semester Exam 2005 (EEE 321C)) What are the two characteristics of a poly-phase synchronous machine that distinguish it from other rotating machines?

1. **Strictly Constant Speed:** It runs at exact synchronous speed $n_s = \frac{120f}{P}$ with **zero slip** from no-load to pull-out load.
2. **Controllable Power Factor:** Its power factor can be varied from lagging to unity to leading simply by adjusting its **DC field excitation** (allowing it to supply reactive power).

#### 125. (p. 58, Q.6 (b) — 5th Semester Exam 2005 (EEE 321C)) Why cannot a synchronous motor start itself?

→ *Very similar to Q.5 above — see the first part of Q.5.*

#### 126. (p. 58, Q.6 (c) — 5th Semester Exam 2005 (EEE 321C)) A $25\text{ hp}$, $220\text{ V}$, $60\text{ Hz}$, four-pole, Y-connected synchronous motor is rotating with a light load. The angle between the rotor and stator field is $3^\circ$. The excitation is adjusted for a generated armature voltage per phase of $110\text{ V}$.

(i) What is the resultant voltage per phase of armature? (ii) What is the angle between armature resultant voltage and terminal voltage?

- **Given:** Y-connected, $V_\varphi = \frac{220}{\sqrt{3}} = 127.02\text{ V}$, $\mathbf{E}_g = 110\angle -3^\circ\text{ V}$.
- **(i) Resultant Voltage per Phase ($\mathbf{E}_r$):**
  - Convert $\mathbf{E}_g$ to rectangular form:
    $$\mathbf{E}_g = 110(\cos(-3^\circ) + j\sin(-3^\circ)) = 109.85 - j 5.76\text{ V}$$
  - Subtract from $\mathbf{V}_\varphi = 127.02 + j 0\text{ V}$:
    $$\mathbf{E}_r = \mathbf{V}_\varphi - \mathbf{E}_g = (127.02 + j 0) - (109.85 - j 5.76) = 17.17 + j 5.76\text{ V}$$
    $$|\mathbf{E}_r| = \sqrt{17.17^2 + 5.76^2} = \mathbf{18.11\text{ V/phase}}, \qquad \angle\mathbf{E}_r = \tan^{-1}\!\left(\frac{5.76}{17.17}\right) = \mathbf{18.54^\circ}$$
    $$\mathbf{E}_r = \mathbf{18.11\angle 18.54^\circ\text{ V/phase}}$$
- **(ii) Angle between $\mathbf{E}_r$ and $\mathbf{V}_\varphi$:** $\mathbf{18.54^\circ}$ (with $\mathbf{E}_r$ leading $\mathbf{V}_\varphi$).

#### 127. (p. 59, Q.1 (b) — 5th Semester Exam 2004 (EEE 321C)) What is damper winding? What is the purpose of damper bars in synchronous machine?

→ *Identical to Q.49 above — see answer to Q.49.*

#### 128. (p. 59, Q.3 (b) — 5th Semester Exam 2004 (EEE 321C)) Explain with necessary vector diagram how a synchronous motor can be used as a load of leading power factor.

→ *Very similar to Q.17 and Q.23 above — see answers to Q.17 and Q.23 (over-excited case where $E_A\cos\delta > V_\varphi$).*

#### 129. (p. 59, Q.5 (a) — 5th Semester Exam 2004 (EEE 321C)) What is meant by torque angle? What effect does torque angle have on armature current?

→ *Very similar to Q.96 above — see answer to Q.96.*

#### 130. (p. 59, Q.5 (b) — 5th Semester Exam 2004 (EEE 321C)) What techniques are available to start a synchronous motor? Describe a commonly used method of starting a synchronous motor.

→ *Very similar to Q.5, Q.65, and Q.117 above — see answers to Q.65 and Q.117.*

#### 131. (p. 59, Q.5 (c) — 5th Semester Exam 2004 (EEE 321C)) A $30\text{-hp}$, $440\text{ V}$, Y-connected synchronous motor is operating at a load that causes the rotor to lag the stator fields by 10 electrical degrees. If the field excitation is adjusted to produce a generated phase voltage equal to the applied phase voltage, (i) what is the resultant voltage per phase in the armature? (ii) What angle $\delta$ does it make with the applied phase voltage?

- **(i) Resultant Voltage per Phase:** → *Same as Q.110:* $E_r = \mathbf{44.28\text{ V/phase}}$.
- **(ii) Angle with Applied Phase Voltage:**
  - From the isosceles triangle formed by $|\mathbf{V}_\varphi| = |\mathbf{E}_g|$ and apex angle $\delta = 10^\circ$, each base angle is:
    $$\theta_r = \frac{180^\circ - \delta}{2} = 90^\circ - \frac{\delta}{2} = 90^\circ - 5^\circ = \mathbf{85^\circ}$$
  ($\mathbf{E}_r$ leads $\mathbf{V}_\varphi$ by $85^\circ$.)

#### 132. (p. 59, Q.7 (a) — 5th Semester Exam 2004 (EEE 321C)) What is a synchronous capacitor? Why would one be used?

→ *Very similar to Q.3 above — see answer to Q.3.*

#### 133. (p. 59, Q.7 (b) — 5th Semester Exam 2004 (EEE 321C)) Explain how the speed of a synchronous motor remain unchanged even if (i) the supply voltages changes (ii) the load changes.

→ *Identical to Q.113 above — see answer to Q.113.*

#### 134. (p. 59, Q.7 (c) — 5th Semester Exam 2004 (EEE 321C)) An industrial motor takes $50\text{ KW}$ from a 3 phase, $440\text{ volt}$ source, at a power factor of $70\%$-lagging. A synchronous motor is used in parallel to increase the combined power factor to $90\%$ lagging. Find (i) the combined line current, (ii) the real and reactive power of the synchronous motor.

*(Assuming an unloaded/lossless synchronous condenser, $P_m = 0\text{ kW}$, so total real power remains $50\text{ kW}$.)*
- **Existing Load:** $P_1 = 50\text{ kW}$, $\text{pf}_1 = 0.70$ lagging ($\theta_1 = 45.57^\circ$).
  $$Q_1 = 50 \tan(45.57^\circ) = 51.01\text{ kVAR (lagging)}$$
- **Combined Load ($P_t = 50\text{ kW}$, $\text{pf}_t = 0.90$ lagging, $\theta_t = 25.84^\circ$):**
  $$S_t = \frac{50}{0.90} = 55.56\text{ kVA}, \qquad Q_t = 50 \tan(25.84^\circ) = 24.22\text{ kVAR (lagging)}$$
- **(i) Combined Line Current ($I_L$):**
  $$I_L = \frac{S_t \times 1000}{\sqrt{3}\, V_L} = \frac{55,555.56}{\sqrt{3} \times 440} = \mathbf{72.90\text{ A}}$$
- **(ii) Real and Reactive Power of Synchronous Motor:**
  - Real power: $P_m = \mathbf{0\text{ kW}}$ (no-load).
  - Reactive power: $Q_m = Q_1 - Q_t = 51.01 - 24.22 = \mathbf{26.79\text{ kVAR (leading)}}$.

#### 135. (p. 60, Q.5 (a) — 5th Semester Exam 2003 (EEE 321C)) Explain why a synchronous motor is not inherently self-starting.

→ *Very similar to Q.5 above — see the first part of Q.5.*

#### 136. (p. 60–61, Q.5 (c) — 5th Semester Exam 2003 (EEE 321C)) A $50\text{ hp}$, unity pf., $60\text{ Hz}$, Y-connected, non-salient $220\text{ V}$ synchronous motor has a rated armature current of $108\text{ amp}$ and runs at a speed of $450\text{ rpm}$. The field excitation of the motor is adjusted to produce a generated phase voltage equal to the applied phase voltage at no load, producing a torque angle of 1 mechanical degree. Calculate:

(i) the resultant phase voltage $E_r$ between applied phase and generated phase voltage
(ii) The angle between the resultant voltage $E_r$ and the applied phase voltage $V_p$

- **Given:** $V_\varphi = E_g = \frac{220}{\sqrt{3}} = 127.02\text{ V}$, $f = 60\text{ Hz}$, $n_s = 450\text{ rpm}$.
- **Number of Poles & Electrical Torque Angle:**
  $$P = \frac{120 f}{n_s} = \frac{120 \times 60}{450} = 16\text{ poles}$$
  $$\delta_e = \frac{P}{2}\delta_m = \frac{16}{2} \times 1^\circ = 8^\circ\text{ electrical}$$
- **(i) Resultant Phase Voltage ($E_r$):**
  $$E_r = 2 V_\varphi \sin\!\left(\frac{\delta_e}{2}\right) = 2(127.02)\sin(4^\circ) = \mathbf{17.72\text{ V/phase}}$$
- **(ii) Angle between $\mathbf{E}_r$ and $\mathbf{V}_p$:**
  $$\theta_r = 90^\circ - \frac{\delta_e}{2} = 90^\circ - 4^\circ = \mathbf{86^\circ\text{ (leading }\mathbf{V}_p\text{)}}$$

#### 137. (p. 61, Q.6 (a) — 5th Semester Exam 2003 (EEE 321C)) Explain the effect of changing field excitation on the p.f. of a synchronous motor.

→ *Very similar to Q.23 and Q.36 above — see answers to Q.23 and Q.36.*

#### 138. (p. 61, Q.6 (c) — 5th Semester Exam 2003 (EEE 321C)) A synchronous motor absorbing $60\text{ KW}$ is connected in parallel with a factory load of $240\text{ KW}$ having a lagging p.f. of $0.8$. If the combined load has a p.f. of $0.9$ lagging, what is the value of the leading KVAR supplied by the motor and at what p.f. it is working?

- **Factory Load:** $P_1 = 240\text{ kW}$, $\text{pf}_1 = 0.8$ lagging $\implies Q_1 = 240 \times 0.75 = 180\text{ kVAR (lagging)}$.
- **Combined Load:** $P_t = 240 + 60 = 300\text{ kW}$, $\text{pf}_t = 0.9$ lagging ($\theta_t = 25.84^\circ$) $\implies Q_t = 300 \tan(25.84^\circ) = 145.30\text{ kVAR (lagging)}$.
- **Leading kVAR Supplied by Motor:**
  $$Q_m = Q_1 - Q_t = 180 - 145.30 = \mathbf{34.70\text{ kVAR (leading)}}$$
- **Motor Power Factor:**
  $$S_m = \sqrt{60^2 + 34.70^2} = 69.31\text{ kVA} \implies \text{pf}_m = \frac{60}{69.31} = \mathbf{0.8656\text{ leading}}$$

#### 139. (p. 61, Q.7 (a) — 5th Semester Exam 2003 (EEE 321C)) Under conditions of normal excitation, describe the effect of increased load in a synchronous motors on

(i) Torque angle, $\beta/\alpha$
(ii) Power factor angle, $\theta$
(iii) Armature current, $I_a$

→ *Identical to Q.67 above — see answer to Q.67.*

#### 140. (p. 61, Q.7 (b) — 5th Semester Exam 2003 (EEE 321C)) A $50\text{ MVA}$, 3 phase alternator is loaded to rated capacity at $0.7\text{ p.f.}$ lagging. A synchronous capacitor of $0.1\text{ p.f.}$ leading corrects the system p.f. to unity. Calculate:

(i) the additional KW that may now be supplied by the alternator to the load at (unity p.f)
(ii) the KVA rating of the synchronous capacitor required to perform this correction.

- **Original Alternator Load:** $S_1 = 50\text{ MVA} = 50,000\text{ kVA}$, $\text{pf}_1 = 0.7$ lagging ($\theta_1 = 45.57^\circ$).
  $$P_1 = 50,000 \times 0.7 = 35,000\text{ kW}, \qquad Q_1 = 50,000 \sin(45.57^\circ) = 35,707.14\text{ kVAR (lagging)}$$
- **(ii) kVA Rating of Synchronous Capacitor ($S_c$):**
  - To correct system pf to unity, $Q_c = Q_1 = 35,707.14\text{ kVAR}$ leading.
  - With $\text{pf}_c = 0.1$ leading ($\theta_c = \cos^{-1}(0.1) = 84.26^\circ$):
    $$S_c = \frac{Q_c}{\sin\theta_c} = \frac{35,707.14}{\sin(84.26^\circ)} = \mathbf{35,887.03\text{ kVA}}\ (\approx 35.89\text{ MVA})$$
- **(i) Additional kW Supplied to the Load at Unity PF:**
  - Real power consumed by the synchronous capacitor: $P_c = S_c \times 0.1 = 3,588.70\text{ kW}$.
  - At unity pf, alternator capacity is $50,000\text{ kW}$:
    $$P_{\text{add, load}} = 50,000 - (P_1 + P_c) = 50,000 - (35,000 + 3,588.70) = \mathbf{11,411.30\text{ kW}}\ (\approx 11.41\text{ MW})$$

#### 141. (p. 62, Q.1 (b) — 5th Semester Regular Exam 2002 (EEE-321C)) What is damper winding ? Why is it used in synchronous machines.

→ *Identical to Q.49 above — see answer to Q.49.*

#### 142. (p. 62, Q.4 (a) — 5th Semester Regular Exam 2002 (EEE-321C)) What is a synchronous motor ? Why it is called a rotating condenser ?

- **Synchronous Motor:** An AC motor in which the rotor rotates at exact synchronous speed $n_s = \frac{120f}{P}$, locked to the stator rotating magnetic field.
- **Why Called a Rotating Condenser:** When run at no-load and over-excited, it draws leading current (nearly $90^\circ$ ahead of voltage) just like a static capacitor (condenser), while rotating at synchronous speed—hence the name **rotating (synchronous) condenser**.

#### 143. (p. 62, Q.4 (b) — 5th Semester Regular Exam 2002 (EEE-321C)) Discuss different starting methods of a synchronous motor.

→ *Very similar to Q.5 and Q.117 above — see answers to Q.5 and Q.117.*

#### 144. (p. 62, Q.4 (c) — 5th Semester Regular Exam 2002 (EEE-321C)) A $30\text{ HP}$ $440\text{ volt}$, Y-connected synchronous motor is operating at a load that causes the rotor to lag the stator field by 10 electrical degrees. If the field excitation is adjusted to produce a generated phase voltage equal to the applied phase voltage, (i) what is the resultant voltage per phase in the armature ? (ii) What angle does it make with the applied phase voltage ?

→ *Identical to Q.131 above:*
- **(i) Resultant voltage per phase:** $E_r = \mathbf{44.28\text{ V/phase}}$.
- **(ii) Angle with applied phase voltage:** $\theta_r = \mathbf{85^\circ}$ (leading $\mathbf{V}_\varphi$).

#### 145. (p. 62, Q.5 (a) — 5th Semester Regular Exam 2002 (EEE-321C)) Draw and explain typical V-curves of synchronous motors.

→ *Very similar to Q.13 above — see the "V-Curves" part of Q.13.*

#### 146. (p. 62, Q.5 (b) — 5th Semester Regular Exam 2002 (EEE-321C)) A $75\text{ HP}$ $440\text{ volt}$, 3-$\varphi$, $50\text{ Hz}$ Y connected synchronous motor operates at a torque angle of $30^\circ$. The armature synchronous impedance per phase is $2.0\ \Omega$ and the effective resistance per phase is $0.15\ \Omega$. For each generated phase voltage of $220$, $280$ and $340\text{ volt}$ and a constant torque angle of $30^\circ$, calculate (i) the resultant phase voltage, (ii) the armature current and (iii) the power factor.

- **Given:** Y-connected, $V_\varphi = \frac{440}{\sqrt{3}} = 254.03\text{ V}$, $Z_s = 2.0\ \Omega$, $R_a = 0.15\ \Omega \implies X_s = \sqrt{2.0^2 - 0.15^2} = 1.994\ \Omega$, $\theta_s = \cos^{-1}(0.15/2.0) = 85.70^\circ \implies \mathbf{Z}_s = 2.0\angle 85.70^\circ\ \Omega$, $\delta = 30^\circ$.
- **For $E_g = 220\text{ V}$ ($\mathbf{E}_g = 220\angle -30^\circ\text{ V}$):**
  - Rectangular conversion: $\mathbf{E}_g = 220(\cos(-30^\circ) + j\sin(-30^\circ)) = 190.53 - j 110.00\text{ V}$.
  - (i) $\mathbf{E}_r = (254.03 + j 0) - (190.53 - j 110.00) = 63.50 + j 110.00 = \mathbf{127.02\angle 60.00^\circ\text{ V}}$.
  - (ii) $\mathbf{I}_a = \frac{127.02\angle 60.00^\circ}{2.0\angle 85.70^\circ} = \mathbf{63.51\angle -25.70^\circ\text{ A}}$.
  - (iii) $\text{pf} = \cos(25.70^\circ) = \mathbf{0.9011\text{ lagging}}$.
- **For $E_g = 280\text{ V}$ ($\mathbf{E}_g = 280\angle -30^\circ\text{ V}$):**
  - Rectangular conversion: $\mathbf{E}_g = 280(\cos(-30^\circ) + j\sin(-30^\circ)) = 242.49 - j 140.00\text{ V}$.
  - (i) $\mathbf{E}_r = (254.03 + j 0) - (242.49 - j 140.00) = 11.54 + j 140.00 = \mathbf{140.48\angle 85.28^\circ\text{ V}}$.
  - (ii) $\mathbf{I}_a = \frac{140.48\angle 85.28^\circ}{2.0\angle 85.70^\circ} = \mathbf{70.24\angle -0.41^\circ\text{ A}}$.
  - (iii) $\text{pf} = \cos(0.41^\circ) \approx \mathbf{1.0000}$ (slightly lagging).
- **For $E_g = 340\text{ V}$ ($\mathbf{E}_g = 340\angle -30^\circ\text{ V}$):**
  - Rectangular conversion: $\mathbf{E}_g = 340(\cos(-30^\circ) + j\sin(-30^\circ)) = 294.45 - j 170.00\text{ V}$.
  - (i) $\mathbf{E}_r = (254.03 + j 0) - (294.45 - j 170.00) = -40.42 + j 170.00 = \mathbf{174.74\angle 103.37^\circ\text{ V}}$.
  - (ii) $\mathbf{I}_a = \frac{174.74\angle 103.37^\circ}{2.0\angle 85.70^\circ} = \mathbf{87.37\angle +17.67^\circ\text{ A}}$.
  - (iii) $\text{pf} = \cos(17.67^\circ) = \mathbf{0.9528\text{ leading}}$.

---

### **Class Test Questions (Synchronous Motor)**

> [!abstract]- Core Concepts: Class Test Focus (Load Changes, Field Changes, Power Flow & PF Correction)
> - **Load Change at Constant $I_f$:** $|\mathbf{E}_A|$ stays constant; $\delta$ increases, $P_{\text{in}}$ increases, $I_A$ increases, and $\mathbf{E}_A$ swings downward along a circle of radius $|\mathbf{E}_A|$.
> - **Field Change at Constant Load:** $E_A\sin\delta = \text{const.}$ and $I_A\cos\theta = \text{const.}$; increasing $I_f$ shifts pf from lagging $\to$ unity $\to$ leading.
> - **Power Flow Diagram:**
>   $$P_{\text{in}} \xrightarrow{-P_{\text{Cu}}} P_{\text{conv}} \ (= P_m) \xrightarrow{-P_{F\&W} - P_{\text{core}} - P_{\text{stray}}} P_{\text{out}}$$
> - **Efficiency (excluding field & stator losses):** $\eta_{\text{mech}} = \frac{P_{\text{out}}}{P_m}$, and with $R_a = 0$, $P_{\text{in}} = P_m = \frac{P_{\text{out}}}{\eta_{\text{mech}}}$.

#### 147. (p. 68, Q.1 — CT#3, EEE: 3107) How can you make a synchronous motor operating as an inductive load to a capacitive load? Show with appropriate phasor diagram

- An **under-excited** synchronous motor ($E_A\cos\delta < V_\varphi$) draws lagging current and behaves as an **inductive load**.
- To convert it into a **capacitive load** (leading pf), **increase the DC field current $I_f$** until the motor becomes **over-excited** ($E_A\cos\delta > V_\varphi$).
- **Phasor Diagram Transition (at constant load, $I_A\cos\theta = \text{const.}$):**
  - Initially, $\mathbf{I}_A$ lags $\mathbf{V}_\varphi$ and $\mathbf{E}_A$ is short.
  - As $I_f$ increases, the tip of $\mathbf{E}_A$ moves leftward along the constant-power line ($E_A\sin\delta = \text{const.}$), reducing $\delta$.
  - $j X_s \mathbf{I}_A = \mathbf{V}_\varphi - \mathbf{E}_A$ rotates counterclockwise, swinging $\mathbf{I}_A$ past $\mathbf{V}_\varphi$ (unity pf) into the **leading** quadrant (capacitive load).

#### 148. (p. 69, Q.2 — CT#3, EEE: 3107) A $208\text{-V}$ $45\text{-hp}$, $0.8\text{-PF-leading}$, $\Delta$-connected, $60\text{-Hz}$ synchronous machine has a synchronous reactance of $2.5\ \Omega$ and a negligible armature resistance. Its friction and windage losses are $1.5\text{ kW}$, and its core losses are $1.0\text{ kW}$. Initially, the shaft is supplying a $15\text{-hp}$ load, and the motor's power factor is $0.80$ leading.

(a) Sketch the phasor diagram of this motor, and find the values of $I_A$, $I_L$, and $E_A$.
(b) Assume that the shaft load is now increased to $30\text{ hp}$. Sketch the behavior of the phasor diagram in response to this change.
(c) Find $I_A$, $I_L$, and $E_A$ after the load change. What is the new motor power factor?

- **(a) Initial State ($P_{\text{out},1} = 15\text{ hp}$):**
  - → *Same as Q.4 above:* $P_{\text{in},1} = 15(746) + 1500 + 1000 = 13,690\text{ W}$.
  - $I_{L1} = \mathbf{47.50\text{ A}}$, $I_{A1} = \mathbf{27.42\text{ A}}$ ($\mathbf{I}_{A1} = 27.42\angle +36.87^\circ\text{ A}$).
  - $\mathbf{E}_{A1} = 208\angle 0^\circ - j(2.5)(27.42\angle 36.87^\circ) = \mathbf{255.10\angle -12.42^\circ\text{ V}}$.
- **(b) Phasor Diagram Behavior when Load Increases to $30\text{ hp}$:**
  - Since field current $I_f$ is unchanged, **$|\mathbf{E}_A| = 255.10\text{ V}$ remains constant**.
  - The tip of $\mathbf{E}_A$ swings downward along a circular arc of radius $255.10\text{ V}$, increasing $\delta$ from $12.42^\circ$ to $\delta_2$.
  - $j X_s \mathbf{I}_A = \mathbf{V}_\varphi - \mathbf{E}_A$ grows and rotates clockwise, so $I_A$ increases and its leading phase angle decreases.
- **(c) New Values ($P_{\text{out},2} = 30\text{ hp}$):**
  - $P_{\text{in},2} = 30(746) + 1500 + 1000 = 24,880\text{ W}$.
  - New torque angle $\delta_2$:
    $$P_{\text{in},2} = 3\frac{V_\varphi E_A}{X_s}\sin\delta_2 \implies \sin\delta_2 = \frac{24,880 \times 2.5}{3 \times 208 \times 255.10} = 0.3907 \implies \delta_2 = 23.00^\circ$$
  - $\mathbf{E}_{A2} = \mathbf{255.10\angle -23.00^\circ\text{ V}}$ (magnitude $E_A = \mathbf{255.10\text{ V}}$).
  - Convert $\mathbf{E}_{A2}$ to rectangular form:
    $$\mathbf{E}_{A2} = 255.10(\cos(-23.00^\circ) + j\sin(-23.00^\circ)) = 234.82 - j 99.68\text{ V}$$
  - Numerator $\mathbf{V}_\varphi - \mathbf{E}_{A2}$:
    $$\mathbf{V}_\varphi - \mathbf{E}_{A2} = (208 + j 0) - (234.82 - j 99.68) = -26.82 + j 99.68\text{ V}$$
    $$|\mathbf{V}_\varphi - \mathbf{E}_{A2}| = \sqrt{(-26.82)^2 + 99.68^2} = 103.22\text{ V}, \qquad \angle(\mathbf{V}_\varphi - \mathbf{E}_{A2}) = 180^\circ + \tan^{-1}\!\left(\frac{99.68}{-26.82}\right) = 105.06^\circ$$
  - $\mathbf{I}_{A2} = \frac{\mathbf{V}_\varphi - \mathbf{E}_{A2}}{j X_s} = \frac{103.22\angle 105.06^\circ}{2.5\angle 90^\circ} = \mathbf{41.29\angle +15.06^\circ\text{ A}}$.
  - $I_{A2} = \mathbf{41.29\text{ A}}$, $I_{L2} = \sqrt{3} \times 41.29 = \mathbf{71.52\text{ A}}$.
  - New power factor: $\text{pf}_2 = \cos(15.06^\circ) = \mathbf{0.9657\text{ leading}}$.

#### 149. (p. 71, Q.No.1 (Block 2) — CT(4) on EEE-3107) Explain with phasor diagram the effect of changing field excitation at constant load of synchronous motor.

→ *Very similar to Q.23 above — see answer to Q.23.*

#### 150. (p. 71, Q.No.3 (Block 2) — CT(4) on EEE-3107) A synchronous motor improves the p.f of a load $200\text{ kW}$ from $0.8\text{ p.f.}$ lagging to $0.95\text{ p.f.}$ lagging. Simultaneously the motor carries a load of $100\text{ kW}$. Find (i) leading kVAR supplied by the motor, and (ii) p.f. at which the motor operates.

- **Existing Load:** $P_1 = 200\text{ kW}$, $\text{pf}_1 = 0.8$ lagging $\implies Q_1 = 200 \times 0.75 = 150\text{ kVAR (lagging)}$.
- **Combined Load:** $P_t = 200 + 100 = 300\text{ kW}$, $\text{pf}_t = 0.95$ lagging ($\theta_t = 18.19^\circ$) $\implies Q_t = 300\tan(18.19^\circ) = 98.61\text{ kVAR (lagging)}$.
- **(i) Leading kVAR Supplied by Motor:**
  $$Q_m = Q_1 - Q_t = 150 - 98.61 = \mathbf{51.39\text{ kVAR (leading)}}$$
- **(ii) Motor Power Factor:**
  $$S_m = \sqrt{100^2 + 51.39^2} = 112.43\text{ kVA} \implies \text{pf}_m = \frac{100}{112.43} = \mathbf{0.8894\text{ leading}}$$

#### 151. (p. 73, Q1 (Slip 2) — CT-2, EEE-2205) Draw power flow diagram of a synchronous motor?

- **Power Flow Diagram:**
  $$P_{\text{in}} = \sqrt{3} V_L I_L \cos\theta \ \longrightarrow\ \boxed{\text{Stator Cu Loss }(3I_a^2 R_a)}\ \longrightarrow\ P_{\text{conv}} = P_m = 3 E_A I_A \cos(\alpha - \theta) \ \longrightarrow\ \boxed{\text{Core, }F\&W\text{, Stray Losses}}\ \longrightarrow\ P_{\text{out}} = T_{\text{load}}\omega_m$$
  *(Note: DC field loss $I_f^2 R_f$ is supplied separately by the DC exciter.)*

#### 152. (p. 73, Q2 (Slip 2) — CT-2, EEE-2205) A $95\text{-kW}$, 3-phase, Y-connected, $50\text{-Hz}$, $400\text{-V}$ synchronous motor operates at rated condition with $0.8\text{ p.f.}$ lagging. The motor efficiency excluding field and stator losses is $96\%$ and $X_s$ is $3\ \Omega$. Calculate (i) mechanical power developed (ii) armature current (iii) back e.m.f. (iv) power angle and (v) maximum or pull-out torque of the motor.

- **Given:** $P_{\text{out}} = 95\text{ kW}$, Y-connected, $V_\varphi = \frac{400}{\sqrt{3}} = 230.94\text{ V}$, $\text{pf} = 0.8$ lagging ($\theta = -36.87^\circ$), $\eta_{\text{mech}} = 0.96$, $X_s = 3\ \Omega$, $R_a \approx 0$.
- **(i) Mechanical Power Developed ($P_m$):**
  $$P_m = P_{\text{in}} = \frac{P_{\text{out}}}{\eta_{\text{mech}}} = \frac{95\text{ kW}}{0.96} = \mathbf{98.96\text{ kW}}$$
- **(ii) Armature Current ($I_a$):**
  $$I_a = \frac{P_{\text{in}}}{\sqrt{3}\, V_L \cos\theta} = \frac{98,958.33}{\sqrt{3} \times 400 \times 0.8} = \mathbf{178.54\text{ A}} \quad (\mathbf{I}_a = 178.54\angle -36.87^\circ\text{ A})$$
- **(iii) Back EMF ($E_b$):**
  - Convert $\mathbf{I}_a$ to rectangular form:
    $$\mathbf{I}_a = 178.54(\cos(-36.87^\circ) + j\sin(-36.87^\circ)) = 142.83 - j 107.12\text{ A}$$
  - Compute the reactance drop:
    $$j X_s \mathbf{I}_a = j(3)(142.83 - j 107.12) = 321.37 + j 428.50\text{ V}$$
  - Subtract from $\mathbf{V}_\varphi = 230.94 + j 0\text{ V}$:
    $$\mathbf{E}_b = \mathbf{V}_\varphi - j X_s \mathbf{I}_a = (230.94 + j 0) - (321.37 + j 428.50) = -90.43 - j 428.50\text{ V}$$
    $$|\mathbf{E}_b| = \sqrt{(-90.43)^2 + (-428.50)^2} = \mathbf{437.94\text{ V/phase}}, \qquad \angle\mathbf{E}_b = -180^\circ + \tan^{-1}\!\left(\frac{-428.50}{-90.43}\right) = \mathbf{-101.92^\circ}$$
    $$\mathbf{E}_b = \mathbf{437.94\angle -101.92^\circ\text{ V/phase}}$$
- **(iv) Power Angle ($\delta$):** $\delta = \mathbf{101.92^\circ}$ *(note: $\delta > 90^\circ$ reflects the unusually large $X_s = 3\ \Omega$ given in this exam problem).*
- **(v) Maximum (Pull-Out) Torque ($T_{\max}$):**
  $$P_{\max} = 3\frac{V_\varphi E_b}{X_s} = \frac{3 \times 230.94 \times 437.94}{3} = \mathbf{101.14\text{ kW}}$$
  Since pole count $P$ is not given, pull-out torque is $T_{\max} = \mathbf{101.14\text{ kW}}$ (in synchronous watts), or $T_{\max} = \frac{101,138}{\omega_s}\text{ N}\cdot\text{m}$.
