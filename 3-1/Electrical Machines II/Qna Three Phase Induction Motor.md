# EEE 3107 — Three Phase Induction Motor (QnA)

**Syllabus:** Operation, Types - Wound rotor, Squirrel case, Double case, Rotating magnetic field, Equivalent circuit, Phasor diagrams, Torque-speed characteristics, Effect of changing rotor resistance and reactance on torque-speed curves, Motor torque and developed rotor power, No-load test, Blocked rotor test, Starting, Braking, Cogging, variable frequency drives (VFD), Speed control, Derating, Different starter circuits, Linear induction motor, Induction generator, and Study of name plate ratings.

> **Questions:** [[Q Three Phase Induction Motor]]

---

### **Operation, Types, Rotating Magnetic Field & Equivalent Circuit**

> [!abstract]- Core Concepts: Operation, Types, Rotating Magnetic Field & Equivalent Circuit
> - **Synchronous Speed & Slip:**
>   $$N_s = \frac{120f}{P}\text{ rpm}, \qquad s = \frac{N_s - N_r}{N_s}, \qquad f_r = s f, \qquad N_r = (1 - s)N_s$$
> - **Rotating Magnetic Field (RMF):** Balanced 3-$\phi$ currents in windings spaced $120^\circ$ apart produce a constant-magnitude rotating flux $\Phi_R = \mathbf{1.5\,\Phi_m}$ at speed $N_s$.
> - **Torque & Power Relations:**
>   $$P_{\text{ag}} = P_2 = 3 I_2'^2 \frac{R_2'}{s}, \qquad P_{\text{cu},r} = s P_{\text{ag}}, \qquad P_m = P_{\text{conv}} = (1 - s)P_{\text{ag}}$$
>   $$P_{\text{ag}} : P_m : P_{\text{cu},r} = 1 : (1 - s) : s, \qquad T_{\text{ind}} = \frac{P_{\text{ag}}}{\omega_s} = \frac{3 V_{\text{th}}^2 (R_2'/s)}{\omega_s \left[\left(R_{\text{th}} + \frac{R_2'}{s}\right)^2 + (X_{\text{th}} + X_2')^2\right]}$$
> - **Maximum (Pullout) Torque & Slip:**
>   $$s_{\max} = \frac{R_2'}{\sqrt{R_{\text{th}}^2 + (X_{\text{th}} + X_2')^2}} \approx \frac{R_2}{X_2}, \qquad T_{\max} = \frac{3 V_{\text{th}}^2}{2\omega_s \left[R_{\text{th}} + \sqrt{R_{\text{th}}^2 + (X_{\text{th}} + X_2')^2}\right]} \approx \frac{3 E_2^2}{2\omega_s X_2}$$
>   - $T_{\max}$ is **independent of $R_2$**; increasing $R_2$ increases $s_{\max}$ (lowers pullout speed) and increases $T_{\text{st}}$.
>   - **Torque ratio:** $\frac{T}{T_{\max}} = \frac{2 s s_m}{s^2 + s_m^2}$ (when $R_{\text{th}} \approx 0$).
> - **Tests:** DC test gives $R_1 = \frac{V_{dc}}{2I_{dc}}$ (Y-connected); No-load test gives $P_{\text{rot}}$ & $X_m$; Blocked-rotor test (at reduced $f$) gives $R_{\text{lr}}, X_{\text{lr}}$.
> - **Starters & Braking:** $\text{Y-}\Delta$ starter reduces phase voltage to $\frac{V_L}{\sqrt{3}}$, reducing starting line current and starting torque to **$\frac{1}{3}$** of DOL values. **Plugging** reverses any two stator leads ($s > 1$). **Induction generator** runs at $N_r > N_s$ ($s < 0$).

#### 1. **(p. 2, Q.1 (a) — Topic-Wise PYQ, Series 21)** Why induction motors are called rotating transformers? Differentiate between squirrel cage induction motors and phase wound induction motor.

- **Why Called a Rotating Transformer:**
  - Energy transfers from stator (primary) to rotor (secondary) **purely by electromagnetic induction** across the air gap, with no direct electrical connection—just like a transformer.
  - Unlike a static transformer, the secondary (rotor) is **free to rotate**, converting electrical energy into mechanical energy and changing secondary frequency to $f_r = s f$.
- **Squirrel-Cage vs. Phase-Wound (Slip-Ring) Induction Motor:**

| Feature | Squirrel-Cage IM | Phase-Wound (Slip-Ring) IM |
| :--- | :--- | :--- |
| **Rotor Construction** | Uninsulated copper/aluminum bars short-circuited by end rings | Insulated 3-$\phi$ winding connected to 3 slip rings & brushes |
| **External Resistance** | **Cannot** add external rotor resistance | **Can** add external resistance via slip rings |
| **Starting Torque** | Low to moderate (fixed low $R_2$) | **High** (by adding external $R$ at start) |
| **Starting Current** | High ($5\text{–}7\times I_{\text{fl}}$) | Lower (limited by external $R$) |
| **Maintenance & Cost** | Rugged, low cost, minimal maintenance | Higher cost, brush/slip-ring wear |

#### 2. **(p. 2, Q.1 (b) — Topic-Wise PYQ, Series 21)** A 3-$\varphi$ induction motor is wound for 4 poles and is supplied from $50\text{-Hz}$ system. Calculate (i) the synchronous speed, (ii) the rotor speed, when slip is $4\%$ and (iii) rotor frequency when rotor runs at $700\text{ rpm}$.

- **Given:** $P = 4$, $f = 50\text{ Hz}$.
- **(i) Synchronous speed:**
  $$N_s = \frac{120f}{P} = \frac{120 \times 50}{4} = \mathbf{1500\text{ rpm}}$$
- **(ii) Rotor speed at $s = 0.04$:**
  $$N_r = (1 - s)N_s = (1 - 0.04) \times 1500 = \mathbf{1440\text{ rpm}}$$
- **(iii) Rotor frequency at $N_r = 700\text{ rpm}$:**
  $$s = \frac{1500 - 700}{1500} = \frac{800}{1500} = 0.5333 \implies f_r = s f = 0.5333 \times 50 = \mathbf{26.67\text{ Hz}}$$

#### 3. **(p. 2, Q.1 (c) — Topic-Wise PYQ, Series 21)** "The starting torque of a squirrel-cage 3-$\varphi$ induction motor is very poor"-Justify the statement and show that the expression for starting torque is,

$$T_{st} = \left(\frac{3}{2\pi N_s}\right) \frac{E_2^2 R_2}{R_2^2 + X_2^2}$$
where the symbols have their usual meaning.

- **Justification:**
  - A squirrel-cage rotor has permanently short-circuited heavy bars, giving **very low rotor resistance $R_2$** and **high standstill reactance $X_2$** ($X_2 \gg R_2$).
  - At starting ($s = 1$), rotor power factor $\cos\phi_2 = \frac{R_2}{\sqrt{R_2^2 + X_2^2}}$ is very low, so rotor current lags $E_2$ by nearly $90^\circ$, yielding **poor starting torque** despite large starting current.
- **Derivation of $T_{\text{st}}$:**
  - At standstill ($s = 1$), rotor current per phase: $I_2 = \frac{E_2}{\sqrt{R_2^2 + X_2^2}}$.
  - Rotor copper loss (which equals air-gap power $P_{\text{ag}}$ at $s = 1$) for 3 phases:
    $$P_{\text{ag,st}} = 3 I_2^2 R_2 = \frac{3 E_2^2 R_2}{R_2^2 + X_2^2}$$
  - Starting torque (with $N_s$ in rps, or $\omega_s = 2\pi N_s$ where $N_s$ is in rps; if $N_s$ is in rpm, $\frac{60}{2\pi N_s}$):
    $$T_{\text{st}} = \frac{P_{\text{ag,st}}}{\omega_s} = \left(\frac{3}{2\pi N_s}\right) \frac{E_2^2 R_2}{R_2^2 + X_2^2}$$

#### 4. **(p. 2, Q.2 (a) — Topic-Wise PYQ, Series 21)** Show that the higher the operating slip of the motor the higher the rotor losses in the machine.

- Air-gap power delivered to the rotor is $P_{\text{ag}} = 3 I_2^2 \frac{R_2}{s}$.
- Total rotor copper loss is $P_{\text{cu},r} = 3 I_2^2 R_2$.
- Taking their ratio:
  $$\frac{P_{\text{cu},r}}{P_{\text{ag}}} = \frac{3 I_2^2 R_2}{3 I_2^2 (R_2 / s)} = s \implies \mathbf{P_{\text{cu},r} = s P_{\text{ag}}}$$
- Since rotor copper loss is directly proportional to slip $s$, **higher operating slip directly causes higher rotor $I^2R$ losses** and lower rotor efficiency ($\eta_r = 1 - s$).

#### 5. **(p. 2, Q.2 (b) — Topic-Wise PYQ, Series 21)** Explain why the net flux of an induction machine is deemed constant. Then explain the reason for high no load current of an induction motor.

- **Why Net Flux is Constant:**
  - From the stator voltage equation, $V_1 \approx E_1 = 4.44 f N_1 \Phi_m k_w$.
  - Since stator impedance drop $I_1(R_1 + jX_1)$ is small, $E_1 \approx V_1$. For constant supply voltage $V_1$ and frequency $f$, the **air-gap flux $\Phi_m$ remains nearly constant** from no-load to full-load (any load current increase in the rotor is balanced by a corresponding stator load current).
- **Why No-Load Current is High ($25\text{–}40\%$ of $I_{\text{fl}}$):**
  - Unlike a transformer with a closed iron core, an induction motor has an **air gap** between stator and rotor.
  - Air has **very high reluctance** ($\mu_r = 1$), so a **large magnetizing current $I_m$** is required to establish the constant working flux $\Phi_m$, making $I_0$ much larger than in a transformer.

#### 6. **(p. 2, Q.2 (c) — Topic-Wise PYQ, Series 21)** Explain the advantages and disadvantages of having large rotor resistance and small rotor resistance. Explain with proper equation and torque speed graph.

- **Governing Equations:**
  $$T_{\text{st}} = \frac{3 E_2^2 R_2}{\omega_s (R_2^2 + X_2^2)}, \qquad s_{\max} = \frac{R_2}{X_2}, \qquad P_{\text{cu},r} = s P_{\text{ag}}, \qquad \eta_{\text{rotor}} = 1 - s$$
- **Large Rotor Resistance ($R_2$):**
  - *Advantages:* High starting torque ($T_{\text{st}}$), low starting current, improved starting power factor.
  - *Disadvantages:* High full-load slip, **high rotor copper losses** ($s P_{\text{ag}}$), **low efficiency**, and **poor speed regulation**.
- **Small Rotor Resistance ($R_2$):**
  - *Advantages:* Low full-load slip, **low rotor copper losses**, **high efficiency**, **good speed regulation**.
  - *Disadvantages:* **Poor starting torque** and **high starting current**.
- **Torque–Speed Graph:** As $R_2$ increases, $T_{\max}$ stays constant, $s_{\max}$ shifts toward $s = 1$ (lower speed), and $T_{\text{st}}$ increases.

#### 7. **(p. 2, Q.2 (d) — Topic-Wise PYQ, Series 21)** Draw the torque-speed curve of a 3-$\Phi$ induction motor and show that, "with the increase in rotor resistance, the pull out speed of motor decreases but the maximum torque remains constant".

- **Proof:**
  - Neglecting $R_1$ (or using $R_{\text{th}} \approx 0$):
    $$s_{\max} = \frac{R_2}{X_2}, \qquad N_{\text{pullout}} = N_s(1 - s_{\max}) = N_s\left(1 - \frac{R_2}{X_2}\right)$$
    - As $R_2$ **increases**, $s_{\max}$ increases, so **pullout speed $N_{\text{pullout}}$ decreases**.
  - Substituting $s = s_{\max} = \frac{R_2}{X_2}$ into the torque equation $T = \frac{3}{\omega_s} \frac{s E_2^2 R_2}{R_2^2 + (s X_2)^2}$:
    $$T_{\max} = \frac{3}{\omega_s} \frac{\left(\frac{R_2}{X_2}\right) E_2^2 R_2}{R_2^2 + \left(\frac{R_2}{X_2} X_2\right)^2} = \frac{3}{\omega_s} \frac{E_2^2 R_2^2 / X_2}{2 R_2^2} = \frac{3 E_2^2}{2\omega_s X_2}$$
    - $R_2$ cancels out completely, proving **$T_{\max}$ is independent of $R_2$** and remains **constant**.
- **Torque–Speed Curve:**
  ```text
   T ^        R2'' > R2' > R2
     |      .---.   .---.   .---.   <- T_max (constant height)
     |     /     \ /     \ /     \
     |    /       /       /       \
     |   |       /       /         \
     +---+------+-------+-----------+---> Speed (N)
     0  N_m''  N_m'    N_m         N_s
  ```

#### 8. **(p. 2, Q.3 (a) — Topic-Wise PYQ, Series 21)** Is it possible to run induction motors as induction generators?- Explain with necessary diagrams.

- **Yes.** An induction machine operates as an **induction (asynchronous) generator** when its rotor is driven **above synchronous speed ($N_r > N_s$)** by a prime mover while connected to a reactive power source (grid or capacitor bank).
- **Mechanism:**
  - For $N_r > N_s$, slip $s = \frac{N_s - N_r}{N_s} < 0$ (**negative slip**).
  - Rotor conductors cut the rotating field in the opposite direction, reversing rotor current and electromagnetic torque (**braking torque** opposing the prime mover).
  - Mechanical power from the prime mover is converted to electrical power and fed into the stator/grid, while the grid/capacitors supply the lagging **magnetizing reactive power ($Q$)**.
- **Torque–Speed Curve Region:** Generating region lies to the right of $N_s$ ($s < 0$, $T < 0$).

#### 9. **(p. 2, Q.3 (b) — Topic-Wise PYQ, Series 21)** "Three-phase induction motors are self starting, but still they need starters"- discuss it with necessary reasons.

- **Why Self-Starting:** A balanced 3-$\phi$ stator supply inherently produces a rotating magnetic field, inducing rotor currents and starting torque at $s = 1$.
- **Why Starters Are Needed:**
  1. **Excessive Starting Current:** At standstill ($s = 1$), back EMF is zero ($E_r = 0$) and rotor impedance is very low, so starting current is **$5\text{–}8\times I_{\text{fl}}$**.
  2. **Supply Voltage Dip:** High inrush current causes severe line voltage drops, disturbing other equipment on the same feeder.
  3. **Thermal & Mechanical Stress:** Excessive $I^2R$ heating can damage stator/rotor insulation, and high current transients stress windings and couplings.
  4. **Protection:** Starters provide **under-voltage** and **overload** protection.

#### 10. **(p. 2, Q.3 (c) — Topic-Wise PYQ, Series 21)** Draw the resulting motor equivalent circuit during no-load test and blocked rotor test of a three-phase induction motor.

- **No-Load Test Equivalent Circuit ($s \approx 0 \implies \frac{R_2'}{s} \to \infty$, rotor branch open):**
  ```text
       I_0 ──[ R1 ]──[ jX1 ]──┬──────┐
                              │      │
                            [ Rc ] [ jXm ]
                              │      │
       ───────────────────────┴──────┘
  ```
- **Blocked-Rotor Test Equivalent Circuit ($s = 1$, $I_m \ll I_2'$ so magnetizing branch neglected):**
  ```text
       I_lr ──[ R1 ]──[ jX1' ]──[ R2' ]──[ jX2' ]──┐
                                                   │
       ────────────────────────────────────────────┘
       (X1' and X2' measured at reduced test frequency f_test)
  ```

#### 11. **(p. 2, Q.3 (d) — Topic-Wise PYQ, Series 21)** Write down short notes on given terms. (i) cogging tendency (ii) linear induction motor (iii) solid-state induction motor drives.

- **(i) Cogging Tendency (Magnetic Locking):**
  - Occurs at standstill when the number of stator slots $S_1$ equals (or is an integral multiple of) rotor slots $S_2$.
  - Stator and rotor teeth align to form a minimum-reluctance path, locking the rotor magnetically so it **refuses to start**.
  - *Remedy:* **Skewing** rotor bars and choosing $S_1 \neq S_2$ (avoiding common factors).
- **(ii) Linear Induction Motor (LIM):**
  - Obtained by cutting and unrolling a rotary IM's stator and rotor flat.
  - Produces a **traveling magnetic field** at linear synchronous speed $v_s = 2\tau f$ ($\tau$ = pole pitch), generating linear thrust on a conducting reaction plate.
  - Used in Maglev trains, baggage conveyors, and sliding doors.
- **(iii) Solid-State Induction Motor Drives:**
  - Power-electronic converters (**VFD / Inverter**, cycloconverter, or AC voltage controller) using IGBTs/thyristors to control stator voltage and frequency.
  - Maintain **constant $V/f$ ratio** to keep air-gap flux constant, enabling smooth, wide-range speed control, soft starting, and regenerative braking.

#### 12. **(p. 14, Q.1 (a) — Odd Semester Exam 2023 (20 Series))** Why is an induction motor called a rotating transformer?

*(Exact duplicate also on: p. 2, Q.1 (a) (Topic-Wise PYQ, Series 20))*

→ *Very similar to Q.1 above — see first part of Q.1.*

#### 13. **(p. 14, Q.1 (b) — Odd Semester Exam 2023 (20 Series))** Why is the starting torque less in a squirrel-cage induction motor than a wound rotor motor?

*(Exact duplicate also on: p. 2, (b) [Q.1] (Topic-Wise PYQ, Series 20))*

- **Squirrel-cage motor** has fixed, **very low rotor resistance $R_2$**, so at starting ($s=1$), $X_2 \gg R_2$, giving a low rotor power factor and **low starting torque** ($T_{\text{st}} \propto \frac{R_2}{R_2^2 + X_2^2}$).
- **Wound-rotor (slip-ring) motor** allows **external resistance** to be added to the rotor circuit at start, increasing total $R_2$ toward $X_2$, raising rotor power factor and **maximizing starting torque** (up to $T_{\max}$ when $R_{2,\text{tot}} = X_2$).

#### 14. **(p. 14, Q.1 (c) — Odd Semester Exam 2023 (20 Series))** Prove that for a polyphase induction motor, the resultant revolving flux is 1.5 times the maximum value of the flux due to any phase.

*(Exact duplicate also on: p. 2, (c) [Q.1] (Topic-Wise PYQ, Series 20))*

- Let the three phase fluxes displaced by $120^\circ$ in space and time be:
  $$\Phi_A = \Phi_m \sin(\omega t), \quad \Phi_B = \Phi_m \sin(\omega t - 120^\circ), \quad \Phi_C = \Phi_m \sin(\omega t - 240^\circ)$$
- Resolving along the horizontal ($x$) and vertical ($y$) axes (with $\Phi_A$ along $0^\circ$, $\Phi_B$ along $120^\circ$, $\Phi_C$ along $240^\circ$):
  $$\Phi_x = \Phi_A \cos 0^\circ + \Phi_B \cos 120^\circ + \Phi_C \cos 240^\circ = \Phi_A - \frac{1}{2}(\Phi_B + \Phi_C)$$
  - Since $\Phi_A + \Phi_B + \Phi_C = 0 \implies \Phi_B + \Phi_C = -\Phi_A$, we get:
    $$\Phi_x = \Phi_A - \frac{1}{2}(-\Phi_A) = \frac{3}{2}\Phi_A = 1.5\,\Phi_m \sin(\omega t)$$
  $$\Phi_y = \Phi_A \sin 0^\circ + \Phi_B \sin 120^\circ + \Phi_C \sin 240^\circ = \frac{\sqrt{3}}{2}(\Phi_B - \Phi_C)$$
  - Using $\sin\alpha - \sin\beta = 2\cos\!\left(\frac{\alpha+\beta}{2}\right)\sin\!\left(\frac{\alpha-\beta}{2}\right)$:
    $$\Phi_B - \Phi_C = \Phi_m\left[\sin(\omega t - 120^\circ) - \sin(\omega t - 240^\circ)\right] = 2\Phi_m\cos(\omega t - 180^\circ)\sin 60^\circ = -\sqrt{3}\,\Phi_m\cos(\omega t)$$
    $$\implies \Phi_y = \frac{\sqrt{3}}{2}\left(-\sqrt{3}\,\Phi_m\cos\omega t\right) = -1.5\,\Phi_m \cos(\omega t)$$
- **Resultant Flux Magnitude:**
  $$\Phi_R = \sqrt{\Phi_x^2 + \Phi_y^2} = 1.5\,\Phi_m \sqrt{\sin^2\omega t + \cos^2\omega t} = \mathbf{1.5\,\Phi_m}$$
  - Constant magnitude $1.5\,\Phi_m$, rotating at synchronous speed $\omega$.

#### 15. **(p. 14, Q.2 (a) — Odd Semester Exam 2023 (20 Series))** Define rotational loss for induction motor. Explain, why is it considered constant with changing speed.

*(Exact duplicate also on: p. 2–3, Q.2 (a) (Topic-Wise PYQ, Series 20))*

- **Definition:** **Rotational loss ($P_{\text{rot}}$)** is the sum of **core (iron) loss** ($P_{\text{core}}$) and **mechanical losses** (friction and windage loss, $P_{f\&w}$).
- **Why Considered Constant:**
  - From no-load to full-load, rotor speed changes very little (slip $s$ is only $1\text{–}5\%$), so **friction and windage losses** remain nearly constant.
  - Meanwhile, stator core loss (at constant supply $V, f$) is constant, and rotor core loss is negligible at small slip ($f_r = s f$ is very low). Hence $P_{\text{rot}}$ is treated as constant.

#### 16. **(p. 14, Q.2 (b) — Odd Semester Exam 2023 (20 Series))** With the help of Torque-speed growth of 3-$\varphi$ induction motor, explain the advantages & disadvantages of having large and small rotor resistance. Then, explain the procedure to obtain the optimal torque-speed response.

*(Exact duplicate also on: p. 3, (b) [Q.2] (Topic-Wise PYQ, Series 20))*

- **Advantages & Disadvantages of Large/Small $R_2$:** → *See Q.6 above.*
- **Procedure for Optimal Torque–Speed Response:**
  1. **Wound-Rotor Motor:** Connect external resistance via slip rings at start ($R_{\text{tot}} \approx X_2$) to get high starting torque and low starting current, then **gradually cut out** the resistance as speed rises so the motor runs on the low-$R_2$ curve for high efficiency.
  2. **Double-Cage / Deep-Bar Squirrel-Cage Rotor:** Uses **skin effect** ($f_r = s f$): at start ($f_r = f$), current concentrates in the high-$R_2$ outer cage (high $T_{\text{st}}$); at running ($f_r \approx 0$), current flows in the low-$R_2$ inner cage (high efficiency).

#### 17. **(p. 14, Q.2 (c) — Odd Semester Exam 2023 (20 Series))** Explain the construction and operation of NEMA design Class C type induction motor. Then, mention the practical application of this type of motor.

*(Exact duplicate also on: p. 3, (c) [Q.2] (Topic-Wise PYQ, Series 20))*

- **Construction:** Uses a **double-cage rotor**:
  - **Outer cage:** Small cross-section, high-resistance bars (brass/bronze), low leakage reactance.
  - **Inner cage:** Deeply embedded, large cross-section copper bars, low resistance, high leakage reactance.
- **Operation:**
  - **At starting ($s=1, f_r=f$):** Inner cage has very high reactance ($X_{\text{in}} \gg X_{\text{out}}$), forcing current into the **high-resistance outer cage** $\implies$ **high starting torque** ($200\text{–}250\%$ of $T_{\text{fl}}$) with **low starting current**.
  - **At running ($s \approx 0.03, f_r \approx 1.5\text{ Hz}$):** Reactances are negligible, so current divides by resistance and flows mainly in the **low-resistance inner cage** $\implies$ **good running efficiency**.
- **Practical Applications:** Loaded conveyors, reciprocating pumps, compressors, crushers, and pulverizers requiring high breakaway torque.

#### 18. **(p. 14, Q.2 (d) — Odd Semester Exam 2023 (20 Series))** A $208\text{-V}$, 4-pole, $60\text{ Hz}$, Y-connected wound rotor induction motor is rated at $30\text{ hp}$. Its equivalent circuit parameters are $R_1 = 0.10\ \Omega$, $R_2 = 0.07\ \Omega$, $X_m = 10.0\ \Omega$, $X_1 = 0.21\ \Omega$, $X_2 = 0.21\ \Omega$, $P_{mech} = 500\text{ W}$, $P_{mise} = 0\text{ W}$, $P_{core} = 400\text{ W}$. Determine, i) the slip at pullout torque, ii) value of pullout torque.

*(Exact duplicate also on: p. 3, (d) [Q.2] (Topic-Wise PYQ, Series 20))*

- **Given:** $V_{\text{ph}} = \frac{208}{\sqrt{3}} = 120.09\text{ V}$, $P = 4$, $f = 60\text{ Hz} \implies N_s = 1800\text{ rpm}$, $\omega_s = 188.50\text{ rad/s}$.
- **Thevenin Equivalent:**
  - $|R_1 + j(X_1 + X_m)| = |0.10 + j10.21| = \sqrt{0.10^2 + 10.21^2} = 10.2105\ \Omega$:
    $$V_{\text{th}} = V_{\text{ph}} \left|\frac{jX_m}{R_1 + j(X_1 + X_m)}\right| = 120.09 \times \frac{10.0}{10.2105} = 117.61\text{ V}$$
    $$Z_{\text{th}} = \frac{j10.0(0.10 + j0.21)}{0.10 + j10.21} = \frac{-2.10 + j1.00}{0.10 + j10.21} = \frac{2.3259\angle 154.54^\circ}{10.2105\angle 89.44^\circ} = 0.2278\angle 65.10^\circ = 0.0959 + j0.2066\ \Omega$$
    $\implies R_{\text{th}} = 0.0959\ \Omega,\ X_{\text{th}} = 0.2066\ \Omega$.
- **(i) Slip at Pullout Torque:**
  - Denominator: $\sqrt{R_{\text{th}}^2 + (X_{\text{th}} + X_2)^2} = \sqrt{0.0959^2 + (0.2066 + 0.21)^2} = \sqrt{0.00920 + 0.17356} = 0.4275\ \Omega$
  $$s_{\max} = \frac{R_2}{\sqrt{R_{\text{th}}^2 + (X_{\text{th}} + X_2)^2}} = \frac{0.07}{0.4275} = \mathbf{0.1637\ (16.37\%)}$$
- **(ii) Value of Pullout Torque:**
  $$T_{\max} = \frac{3 V_{\text{th}}^2}{2\omega_s \left[R_{\text{th}} + \sqrt{R_{\text{th}}^2 + (X_{\text{th}} + X_2)^2}\right]} = \frac{3 (117.61)^2}{2(188.50)(0.0959 + 0.4275)} = \frac{41496.3}{197.32} = \mathbf{210.30\text{ N}\cdot\text{m}}$$

#### 19. **(p. 14, Q.3 (a) — Odd Semester Exam 2023 (20 Series))** Why is a starter needed to start a 3-induction motor? Explain with the help of neat sketch, the starting method of $\text{Y-}\Delta$ starter.

*(Exact duplicate also on: p. 3, Q.3 (a) (Topic-Wise PYQ, Series 20))*

- **Why Starter is Needed:** → *See Q.9 above.*
- **$\text{Y-}\Delta$ Starter Method:**
  - Designed for motors normally wired in **delta ($\Delta$)** during running.
  - **At Starting (Star/Y):** A 3-pole double-throw switch connects stator phases in **Y**, reducing phase voltage to $\frac{V_L}{\sqrt{3}}$ ($57.7\%$).
    - Phase current drops to $\frac{1}{\sqrt{3}}$, and **line current & starting torque drop to $\frac{1}{3}$** of their DOL values.
  - **At Running (Delta/$\Delta$):** Once accelerated ($\sim 80\%$ $N_s$), the switch throws to **$\Delta$**, applying full line voltage $V_L$ across each phase.
  ```text
       L1, L2, L3 ──► [ Stator Windings ] ──► [ Y-Δ Changeover Switch ]
                         (Start: Star point shorted)
                         (Run:   A2-B1, B2-C1, C2-A1 connected in Δ)
  ```

#### 20. **(p. 14, Q.3 (b) — Odd Semester Exam 2023 (20 Series))** If a 3-$\varphi$ induction motor is running at a slip, S then prove that the approximate efficiency of the motor is $(1-S)$

*(Exact duplicate also on: p. 3, (b) [Q.3] (Topic-Wise PYQ, Series 20))*

- Neglecting stator copper loss, core loss, and mechanical (friction/windage) losses:
  - **Input Power $\approx$ Air-gap Power:** $P_{\text{in}} \approx P_{\text{ag}} = 3 I_2^2 \frac{R_2}{s}$
  - **Output Power $\approx$ Gross Mechanical Power:** $P_{\text{out}} \approx P_m = P_{\text{ag}} - P_{\text{cu},r} = P_{\text{ag}}(1 - s)$
- **Approximate Efficiency:**
  $$\eta \approx \frac{P_{\text{out}}}{P_{\text{in}}} = \frac{(1 - s)P_{\text{ag}}}{P_{\text{ag}}} = \mathbf{1 - s}$$

#### 21. **(p. 14, Q.3 (c) — Odd Semester Exam 2023 (20 Series))** A 3-$\varphi$, $440\text{ V}$, $50\text{ Hz}$, 4-pole, Y-connected induction motor has rotor resistance of $0.1\ \Omega$ and reactance $0.9\ \Omega$ per phase. The ratio of stator to rotor turns is $3.5$. Calculate:

(i) gross output at a slip of $5\%$.
(ii) the maximum torque in synchronous watts and the corresponding slip.

*(Exact duplicate also on: p. 3, (c) [Q.3] (Topic-Wise PYQ, Series 20))*

- **Given:** $V_L = 440\text{ V} \implies V_1 = \frac{440}{\sqrt{3}} = 254.03\text{ V}$, $K = \frac{N_1}{N_2} = 3.5 \implies E_2 = \frac{254.03}{3.5} = 72.58\text{ V}$, $R_2 = 0.1\ \Omega$, $X_2 = 0.9\ \Omega$.
- **(i) Gross Output at $s = 0.05$:**
  $$P_{\text{ag}} = \frac{3 E_2^2 (R_2 / s)}{(R_2 / s)^2 + X_2^2} = \frac{3 (72.58)^2 (0.1/0.05)}{(2.0)^2 + (0.9)^2} = \frac{31608.16}{4.81} = 6571.34\text{ W}$$
  $$P_{\text{gross}} = (1 - s)P_{\text{ag}} = 0.95 \times 6571.34 = \mathbf{6242.78\text{ W}}$$
- **(ii) Maximum Torque (in synchronous watts) & Corresponding Slip:**
  $$s_m = \frac{R_2}{X_2} = \frac{0.1}{0.9} = \mathbf{0.1111\ (11.11\%)}$$
  $$T_{\max\text{ (syn. watts)}} = \frac{3 E_2^2}{2 X_2} = \frac{3 (72.58)^2}{2 \times 0.9} = \mathbf{8780.05\text{ syn. watts}}$$

#### 22. **(p. 14, Q.4 (a) — Odd Semester Exam 2023 (20 Series))** How can the starting torque of a squirrel-cage induction motor be improved with a low starting current? Explain with a neat sketch.

*(Exact duplicate also on: p. 3, Q.4 (a) (Topic-Wise PYQ, Series 20))*

- By using a **Double-Cage Rotor** (or **Deep-Bar Rotor**), which exploits the **skin effect** of rotor frequency $f_r = s f$.
- → *See Q.17 above for construction, operation, and starting/running behavior.*
- **Sketch (Double-Cage Slot Cross-Section):**
  ```text
       ┌───┐  ◄── Outer Cage (High R, Low X: carries current at start)
       │ o │
       └─┬─┘
        ( )   ◄── Narrow high-reluctance air-gap slit
       ┌─┴─┐
       │ O │  ◄── Inner Cage (Low R, High X: carries current at running)
       └───┘
  ```

#### 23. **(p. 14, Q.4 (b) — Odd Semester Exam 2023 (20 Series))** What is the significance of the negative phase sequence of 3-$\varphi$ induction motor?

*(Exact duplicate also on: p. 3, (b) [Q.4] (Topic-Wise PYQ, Series 20))*

- An **unbalanced 3-$\phi$ supply** (or single-phasing) introduces **negative-sequence currents**, which produce a **backward-rotating magnetic field** at $-N_s$ (slip $s_b = 2 - s$).
- **Significance / Effects:**
  1. Produces a **retarding (braking) torque** opposing the forward torque, reducing net output torque.
  2. Causes **double-frequency ($2f$) torque pulsations**, vibration, and acoustic noise.
  3. Induces **high-frequency ($\approx 2f$) rotor currents**, causing **severe rotor overheating** and reduced efficiency.

#### 24. **(p. 14, Q.4 (d) — Odd Semester Exam 2023 (20 Series))** How can an induction motor be used as asynchronous generator? Explain.

*(Exact duplicate also on: p. 3, (d) [Q.4] (Topic-Wise PYQ, Series 20))*

→ *Very similar to Q.8 above — see answer to Q.8.*

#### 25. **(p. 3, Q.5 a) — Topic-Wise PYQ, Series 19)** Why is 3-$\varphi$ induction motor called a "rotating transformer"?

→ *Very similar to Q.1 above — see first part of Q.1.*

#### 26. **(p. 3, Q.5 b) — Topic-Wise PYQ, Series 19)** What are the differences between slip-ring and squirrel-cage 3-$\varphi$ induction motor?

→ *Very similar to Q.1 above — see comparison table in Q.1.*

#### 27. **(p. 3, Q.5 c) — Topic-Wise PYQ, Series 19)** Prove that for 3-$\varphi$ induction motor the resultant flux is 1.5 times of maximum value of the induced flux in any phase.

→ *Exact duplicate of Q.14 above — see proof in Q.14.*

#### 28. **(p. 3, Q.5 d) — Topic-Wise PYQ, Series 19)** Why is starting torque less in squirrel-cage 3-$\varphi$ induction motor than slip-ring motor?

→ *Exact duplicate of Q.13 above — see answer to Q.13.*

#### 29. **(p. 3, Q.6 a) — Topic-Wise PYQ, Series 19)** What is slip? Why the rotor speed of a 3-$\varphi$ induction motor is always less than the stator field speed?

- **Slip ($s$):** The relative speed difference between the synchronous speed $N_s$ and rotor speed $N_r$, expressed as a fraction of $N_s$:
  $$s = \frac{N_s - N_r}{N_s}$$
- **Why $N_r < N_s$ Always:**
  - If $N_r = N_s$, there is **zero relative motion** between the stator RMF and rotor conductors.
  - Thus, no flux is cut, **induced rotor EMF ($E_r = 0$), rotor current ($I_r = 0$), and electromagnetic torque ($T = 0$)** all vanish.
  - Friction and load slow the rotor slightly below $N_s$, restoring relative motion and torque.

#### 30. **(p. 3, Q.6 b) — Topic-Wise PYQ, Series 19)** Why does the rotor of a 3-$\varphi$ induction motor rotate?

1. Balanced 3-$\phi$ stator currents create a **rotating magnetic field (RMF)** at synchronous speed $N_s$.
2. The RMF cuts stationary rotor conductors, inducing an **EMF** (Faraday's law) and **rotor currents** (since the rotor circuit is closed).
3. Interaction of rotor currents with the RMF produces a **Lorentz force / torque** ($F = BIl$).
4. By **Lenz's law**, the rotor rotates in the **same direction as the RMF** to reduce the relative speed between them.

#### 31. **(p. 3, Q.6 c) — Topic-Wise PYQ, Series 19)** Describe the relation between torque and slip of a 3-$\varphi$ induction motor with neat diagram.

- **Torque–Slip Equation:** $T = \frac{k s E_2^2 R_2}{R_2^2 + (s X_2)^2}$
- **Three Regions:**
  1. **Low-Slip / Linear Region ($s \approx 0$ to $s_m$):** $(s X_2)^2 \ll R_2^2 \implies T \propto s$ (straight line; normal motoring operation).
  2. **Maximum Torque ($s = s_m = R_2/X_2$):** Torque peaks at $T_{\max}$.
  3. **High-Slip Region ($s_m < s \le 1$):** $(s X_2)^2 \gg R_2^2 \implies T \propto \frac{1}{s}$ (rectangular hyperbola; unstable).
  ```text
   T ^        T_max
     |         .-.
     |        /   \   T ∝ 1/s
     |  T∝s  /     '--- T_st
     +------/-----------> s
     0     s_m          1
  ```

#### 32. **(p. 3, Q.6 d) — Topic-Wise PYQ, Series 19)** A $50\text{Hz}$, 8-pole induction motor has full load slip of $4\%$. The rotor resistance per phase is $0.01\Omega$ and standstill reactance per phase is $0.1\Omega$. Determine the ratio of maximum to full load torque. Also find the speed at which the maximum torque occurs.

- **Given:** $f = 50\text{ Hz}$, $P = 8$, $s_{\text{fl}} = 0.04$, $R_2 = 0.01\ \Omega$, $X_2 = 0.1\ \Omega$.
- **Synchronous Speed & Slip at $T_{\max}$:**
  $$N_s = \frac{120 \times 50}{8} = 750\text{ rpm}, \qquad s_m = \frac{R_2}{X_2} = \frac{0.01}{0.1} = 0.10$$
- **Ratio of Maximum to Full-Load Torque:**
  $$\frac{T_{\max}}{T_{\text{fl}}} = \frac{s_m^2 + s_{\text{fl}}^2}{2 s_m s_{\text{fl}}} = \frac{(0.10)^2 + (0.04)^2}{2(0.10)(0.04)} = \frac{0.0116}{0.0080} = \mathbf{1.45}$$
- **Speed at Maximum Torque:**
  $$N_{\max} = N_s(1 - s_m) = 750(1 - 0.10) = \mathbf{675\text{ rpm}}$$

#### 33. **(p. 3, Q.7 a) — Topic-Wise PYQ, Series 19)** Define speed regulation. Why is speed regulation of a 3-$\varphi$ induction motor low?

- **Speed Regulation:** The percentage change in speed from no-load to full-load relative to full-load speed:
  $$\%\text{ Speed Regulation} = \frac{N_{\text{nl}} - N_{\text{fl}}}{N_{\text{fl}}} \times 100\%$$
- **Why It Is Low ($2\text{–}5\%$):**
  - Normal operating slip is very small ($s_{\text{fl}} \approx 0.02\text{–}0.05$) due to low rotor resistance $R_2$.
  - Thus, $N_{\text{fl}} = (1 - s_{\text{fl}})N_s$ is very close to $N_{\text{nl}} \approx N_s$, giving nearly constant speed (shunt-motor-like characteristic).

#### 34. **(p. 3, Q.7 b) — Topic-Wise PYQ, Series 19)** With the help of neat diagram, determine the value of average torque of 3-$\varphi$ induction motor, when the motor is assumed to be fully inductive.

- **Case:** Rotor circuit is **purely inductive** ($R_2 = 0$, $Z_2 = jX_2$).
- **Phase Relationship:**
  - By $E_r = B l v$, induced rotor EMF $E_r$ is **in phase** with the air-gap flux density $B$. In a purely inductive rotor ($R_2 = 0$), rotor current $I_r$ **lags $E_r$ (and $B$) by $90^\circ$**.
  - Let $B(\theta) = B_m \sin\theta$ and $I_r(\theta) = I_m \sin(\theta - 90^\circ) = -I_m \cos\theta$.
- **Instantaneous & Average Torque:**
  - Using $\sin\theta\cos\theta = \frac{1}{2}\sin(2\theta)$:
    $$T(\theta) \propto B(\theta) I_r(\theta) = -B_m I_m \sin\theta \cos\theta = -\frac{1}{2} B_m I_m \sin(2\theta)$$
  - Over one full cycle ($0$ to $2\pi$), the positive and negative lobes of $\sin(2\theta)$ are equal and opposite:
    $$T_{\text{avg}} = \frac{1}{2\pi} \int_0^{2\pi} -\frac{1}{2} B_m I_m \sin(2\theta)\,d\theta = \left[\frac{1}{4\pi} B_m I_m \cos(2\theta)\right]_0^{2\pi} = \mathbf{0}$$
- **Diagram:** $B$ and $I_r$ are $90^\circ$ out of phase, so their product $T(\theta)$ is a double-frequency sine wave with **zero average value**.

#### 35. **(p. 3, Q.7 c) — Topic-Wise PYQ, Series 19)** Prove that $\frac{\text{rotor Cu loss}}{\text{rotor gross output}} = \frac{s}{1-s}$, where the symbols have their usual meanings.

- From rotor power relations:
  - Air-gap power: $P_{\text{ag}} = 3 I_2^2 \frac{R_2}{s}$
  - Rotor copper loss: $P_{\text{cu},r} = 3 I_2^2 R_2 = s P_{\text{ag}}$
  - Rotor gross mechanical output: $P_m = P_{\text{ag}} - P_{\text{cu},r} = (1 - s)P_{\text{ag}}$
- **Ratio:**
  $$\frac{\text{Rotor Cu loss}}{\text{Rotor gross output}} = \frac{s P_{\text{ag}}}{(1 - s)P_{\text{ag}}} = \mathbf{\frac{s}{1 - s}}$$

#### 36. **(p. 3, Q.7 d) — Topic-Wise PYQ, Series 19)** What are the functions of external resistance connected to rotor circuit through slip-rings of induction motor?

1. **Increase Starting Torque:** Increases $R_2$ toward $X_2$, improving rotor power factor and raising $T_{\text{st}}$ (up to $T_{\max}$).
2. **Limit Starting Current:** Increases total rotor impedance $\sqrt{R_{\text{tot}}^2 + X_2^2}$, reducing inrush current.
3. **Speed Control:** Allows speed variation below synchronous speed by increasing slip at a given load torque (though with higher $I^2R$ loss).

#### 37. **(p. 3, Q.8 a) — Topic-Wise PYQ, Series 19)** Why is direct switching not preferred for starting induction motor?

→ *Very similar to Q.9 above — see answer to Q.9 (excessive $5\text{–}8\times I_{\text{fl}}$ starting current, supply voltage dip, thermal/mechanical stress).*

#### 38. **(p. 3, Q.8 b) — Topic-Wise PYQ, Series 19)** Draw the connection diagram of $\text{Y-}\Delta$ starter to start 3-$\varphi$ induction motor.

→ *Very similar to Q.19 above — see diagram and explanation in Q.19.*

#### 39. **(p. 3, (c) — Topic-Wise PYQ, Series 18)** A 3-$\varphi$ induction motor has a synchronous speed of $250\text{ rpm}$ and $4\%$ slip at full load. The rotor has a resistance of $0.02\ \Omega/\text{phase}$ and a standstill leakage reactance of $0.15\ \Omega/\text{phase}$. Calculate (i) the ratio of maximum to full load torque, and (ii) the speed at which the maximum torque is developed. Neglect resistance and leakage of stator winding.

- **Given:** $N_s = 250\text{ rpm}$, $s_{\text{fl}} = 0.04$, $R_2 = 0.02\ \Omega$, $X_2 = 0.15\ \Omega$.
- **Slip at Maximum Torque:** $s_m = \frac{R_2}{X_2} = \frac{0.02}{0.15} = 0.1333$
- **(i) Ratio of Maximum to Full-Load Torque:**
  $$\frac{T_{\max}}{T_{\text{fl}}} = \frac{s_m^2 + s_{\text{fl}}^2}{2 s_m s_{\text{fl}}} = \frac{(0.1333)^2 + (0.04)^2}{2(0.1333)(0.04)} = \frac{0.01938}{0.01067} = \mathbf{1.817}$$
- **(ii) Speed at Maximum Torque:**
  $$N_{\max} = N_s(1 - s_m) = 250(1 - 0.1333) = \mathbf{216.67\text{ rpm}}$$

#### 40. **(p. 4, Q.6 (a) — Topic-Wise PYQ, Series 18)** Why is induction motor is called a rotating transformer?

→ *Exact duplicate of Q.12 above — see Q.1.*

#### 41. **(p. 4, Q.6 (b) — Topic-Wise PYQ, Series 18)** Explain the principle of operation of an induction motor.

→ *Very similar to Q.30 above — see answer to Q.30.*

#### 42. **(p. 4, Q.6 (c) — Topic-Wise PYQ, Series 18)** Prove that for 3-$\varphi$ induction motor the resultant flux is 1.5 times of maximum value of the induced flux in any phase.

→ *Exact duplicate of Q.14 above — see proof in Q.14.*

#### 43. **(p. 4, Q.6 (d) — Topic-Wise PYQ, Series 18)** Explain the effect of change in supply voltage on torque and speed of an induction motor.

- **Effect on Torque:** Since $E_2 \propto V_1$, torque varies as the **square of the supply voltage**:
  $$T \propto V_1^2 \quad \text{(for both } T_{\text{st}} \text{ and } T_{\max}\text{)}$$
  - A $10\%$ voltage drop reduces starting and maximum torque by $\sim 19\%$ ($0.9^2 = 0.81$).
- **Effect on Speed:**
  - $N_s = \frac{120f}{P}$ is **independent of voltage**.
  - For a constant load torque, reducing $V_1$ increases rotor current and **increases slip slightly** ($s \propto 1/V_1^2$ in the linear region), causing a **small drop in rotor speed**.

#### 44. **(p. 4, Q.7 (a) — Topic-Wise PYQ, Series 18)** why starting torque is less in squirrel cage induction motors than wound rotor motors?

→ *Exact duplicate of Q.13 above — see Q.13.*

#### 45. **(p. 4, Q.7 (b) — Topic-Wise PYQ, Series 18)** Derive the equation of rotor torque under running condition with net diagram. Also find maximum torque under this condition.

- **Derivation (Running Condition, Slip $s$):**
  - Rotor EMF per phase: $s E_2$; Rotor impedance per phase: $Z_{2r} = \sqrt{R_2^2 + (s X_2)^2}$.
  - Rotor current: $I_{2r} = \frac{s E_2}{\sqrt{R_2^2 + (s X_2)^2}}$; Rotor power factor: $\cos\phi_{2r} = \frac{R_2}{\sqrt{R_2^2 + (s X_2)^2}}$.
  - Air-gap power: $P_{\text{ag}} = 3 (s E_2) I_{2r} \cos\phi_{2r} / s = \frac{3 s E_2^2 R_2}{R_2^2 + (s X_2)^2}$.
  - **Running Torque:**
    $$T = \frac{P_{\text{ag}}}{\omega_s} = \frac{3}{\omega_s} \frac{s E_2^2 R_2}{R_2^2 + (s X_2)^2}$$
- **Maximum Torque:**
  - Differentiating $T$ with respect to $s$ using the quotient rule and setting $\frac{dT}{ds} = 0$:
    $$\frac{(R_2^2 + s^2 X_2^2)(1) - s(2 s X_2^2)}{(R_2^2 + s^2 X_2^2)^2} = 0 \implies R_2^2 - s^2 X_2^2 = 0 \implies \mathbf{s_m = \frac{R_2}{X_2}}$$
  - Substituting $s = s_m = \frac{R_2}{X_2}$ into the torque equation:
    $$T_{\max} = \frac{3}{\omega_s} \frac{\left(\frac{R_2}{X_2}\right) E_2^2 R_2}{R_2^2 + \left(\frac{R_2}{X_2} X_2\right)^2} = \frac{3}{\omega_s} \frac{E_2^2 R_2^2 / X_2}{2 R_2^2} = \frac{3 E_2^2}{2\omega_s X_2}$$

#### 46. **(p. 4, Q.7 (c) — Topic-Wise PYQ, Series 18)** A $50\text{ Hz}$, 8-pole induction motor has F.L. slip of $4\%$. The rotor resistance/phase = $0.01\ \Omega$, and standstill reactance/phase = $0.1\ \Omega$. Find the ratio of maximum to full load torque and the speed at which the maximum torque occurs.

→ *Exact duplicate of Q.32 above — $T_{\max}/T_{\text{fl}} = \mathbf{1.45}$, $N_{\max} = \mathbf{675\text{ rpm}}$.*

#### 47. **(p. 4, Q.7 (d) — Topic-Wise PYQ, Series 18)** Describe the relation between torque ans slip with net diagram.

→ *Exact duplicate of Q.31 above — see Q.31.*

#### 48. **(p. 4, (b) [Q.8] — Topic-Wise PYQ, Series 18)** Draw the complete torque-speed curve of 3-$\varphi$ induction machine.

- **Complete Torque–Speed Curve (All Three Modes):**
  ```text
   T ^
     |   Braking         Motoring
     |   (s > 1)        (0 < s < 1)
     |                     .-. T_max
     |         .---T_st   /   \
   --+--------+----------+-----+------------► N
    -N_s      0         N_m   N_s  \
     |                              '---.
     |                        Generating '---
     |                         (s < 0)
  ```
  - **Braking ($s > 1$, $N_r < 0$):** Rotor opposes RMF; absorbs mechanical + electrical power.
  - **Motoring ($0 < s < 1$, $0 < N_r < N_s$):** Normal forward drive; $T > 0$.
  - **Generating ($s < 0$, $N_r > N_s$):** Driven above $N_s$; $T < 0$, delivers real power to grid.

#### 49. **(p. 4, (c) [Q.8] — Topic-Wise PYQ, Series 18)** Prove that $T = T_b \left[\frac{2 S S_b}{S^2 + S_b^2}\right]$ where symbols have their usual meanings.

- Let $T_b$ (breakdown/maximum torque) occur at slip $s_b = \frac{R_2}{X_2}$ (neglecting $R_1$).
- From the torque equation:
  $$T = \frac{3}{\omega_s} \frac{s E_2^2 R_2}{R_2^2 + s^2 X_2^2}, \qquad T_b = \frac{3 E_2^2}{2\omega_s X_2}$$
- Dividing $T$ by $T_b$ and substituting $R_2 = s_b X_2$:
  $$\frac{T}{T_b} = \frac{2 s R_2 X_2}{R_2^2 + s^2 X_2^2} = \frac{2 s (s_b X_2) X_2}{(s_b X_2)^2 + s^2 X_2^2} = \frac{2 s s_b}{s^2 + s_b^2}$$
- Multiplying both sides by $T_b$:
  $$T = T_b \left[\frac{2 s s_b}{s^2 + s_b^2}\right]$$

#### 50. **(p. 4, Q.5 (b) — Topic-Wise PYQ, Series 17)** What is slip? What is meant by negative slip? Can the induction motor run at synchronous speed, why?

- **Slip:** → *See Q.29.*
- **Negative Slip ($s < 0$):** Occurs when rotor speed exceeds synchronous speed ($N_r > N_s$), so $s = \frac{N_s - N_r}{N_s} < 0$. The machine acts as an **induction generator**.
- **Can It Run at $N_s$?** **No.** At $N_r = N_s$, relative speed is zero, induced rotor EMF and torque drop to zero, and friction/windage decelerate the rotor below $N_s$.

#### 51. **(p. 4, Q.5 (c) — Topic-Wise PYQ, Series 17)** Show with necessary figures that if a three phase set of currents, each of equal magnitude and differing in phase by $120^\circ$, flows in a three phase winding consisting of three separate windings spaced 120 electrical degrees apart around the surface of a machine, then it will produce a rotating magnetic field of constant magnitude.

→ *Very similar to Q.14 above — see vector resolution proof in Q.14; at $\omega t = 0^\circ, 60^\circ, 120^\circ$, the resultant flux $\Phi_R = 1.5\Phi_m$ rotates by $60^\circ$ per $60^\circ$ electrical cycle.*

#### 52. **(p. 4, Q.6 (a) — Topic-Wise PYQ, Series 17)** Prove that for 3-$\phi$ induction motor the resultant flux is 1.5 times of the maximum value of the induced flux in any phase.

→ *Exact duplicate of Q.14 above — see Q.14.*

#### 53. **(p. 4, Q.6 (b) — Topic-Wise PYQ, Series 17)** With the necessary diagram determine the average torque of 3-$\phi$ induction motor when load is assumed inductive.

→ *Exact duplicate of Q.34 above — see Q.34.*

#### 54. **(p. 4, Q.6 (c) — Topic-Wise PYQ, Series 17)** Prove that, $P_m = (1-s)P_2$ where the symbols have their usual meanings.

- Rotor input (air-gap) power: $P_2 = P_{\text{ag}} = 3 I_2^2 \frac{R_2}{s}$.
- Rotor copper loss: $P_{\text{cu},r} = 3 I_2^2 R_2 = s P_2$.
- Gross mechanical power developed:
  $$P_m = P_2 - P_{\text{cu},r} = P_2 - s P_2 = \mathbf{(1 - s)P_2}$$

#### 55. **(p. 4, Q.7 (a) — Topic-Wise PYQ, Series 17)** Explain how induction motor can be used as an asynchronous generator?

→ *Exact duplicate of Q.8 above — see Q.8.*

#### 56. **(p. 4, Q.7 (b) — Topic-Wise PYQ, Series 17)** What is plugging? What actually happen when plugging of induction motor?

- **Plugging:** Rapidly stopping (braking) a running induction motor by **interchanging any two of the three stator supply leads**.
- **What Happens:**
  - The phase sequence reverses, so the RMF reverses direction while the rotor is still spinning forward ($N_r$ opposite to $N_s$).
  - Slip jumps to $s = \frac{N_s - (-N_r)}{N_s} = 2 - s_{\text{old}} > 1$.
  - Torque reverses, producing a **strong braking torque** that decelerates the motor rapidly.
  - *Caution:* Supply must be disconnected right at $N_r = 0$, or the motor will accelerate in reverse; rotor $I^2R$ heating is very high during plugging.

#### 57. **(p. 4, Q.7 (c) — Topic-Wise PYQ, Series 17)** What is the significance of negative phase sequence?

→ *Exact duplicate of Q.23 above — see Q.23.*

#### 58. **(p. 4, Q.7 (d) — Topic-Wise PYQ, Series 17)** A $440\text{ V}$, 4-pole, $1470\text{ rpm}$, $30\text{ KW}$, 3-$\phi$ induction motor is to be used as an asynchronous generator. The rated current of the motor is $40\text{ A}$, and full load power factor is $85\%$. Calculate: (i) Capacitance required per phase if it is connected in delta. (ii) speed of the driving engine for generating a frequency of $50\text{ Hz}$.

- **Given:** $V_L = 440\text{ V}$, $P = 4$, $N_{\text{fl}} = 1470\text{ rpm}$, $I_L = 40\text{ A}$, $\cos\phi = 0.85 \implies \sin\phi = \sqrt{1 - 0.85^2} = 0.5268$, $f = 50\text{ Hz}$.
- **(i) Capacitance Required per Phase (Delta-Connected):**
  - Reactive power required:
    $$Q = \sqrt{3} V_L I_L \sin\phi = \sqrt{3} \times 440 \times 40 \times 0.5268 = 16058.5\text{ VAR}$$
  - For delta-connected capacitors ($V_{\text{ph}} = V_L = 440\text{ V}$):
    $$Q = 3 V_L^2 (2\pi f C) \implies C = \frac{16058.5}{3 \times (440)^2 \times 2\pi(50)} = \mathbf{88.01\ \mu\text{F/phase}}$$
- **(ii) Driving Engine Speed for $50\text{ Hz}$:**
  - $N_s = \frac{120 \times 50}{4} = 1500\text{ rpm}$; Full-load motor slip: $s_{\text{fl}} = \frac{1500 - 1470}{1500} = 0.02$.
  - Generating at rated slip ($s = -0.02$):
    $$N_{\text{gen}} = N_s(1 + s_{\text{fl}}) = 1500(1 + 0.02) = \mathbf{1530\text{ rpm}}$$

#### 59. **(p. 5, (c) — Topic-Wise PYQ, Series 17)** Draw the circle diagram for a $3.73\text{ kW}$, $200\text{ V}$, $50\text{ Hz}$, 4-pole, 3-$\Phi$, star-connected induction motor from the following test data:

- No-load : Line voltage $200\text{ V}$, line current $5\text{ A}$, total input $350\text{ W}$
- Block-rotor: Line voltage $100\text{ V}$, line current $26\text{ A}$, total input $1700\text{ W}$

- **Step 1: Compute Phasor Angles & Scaled Short-Circuit Point:**
  - **No-load:** $\cos\phi_0 = \frac{350}{\sqrt{3} \times 200 \times 5} = \frac{350}{1732.05} = 0.2021 \implies \phi_0 = \cos^{-1}(0.2021) = 78.34^\circ$ ($I_0 = 5\text{ A}$).
  - **Blocked-rotor (at $100\text{ V}$):** $\cos\phi_{\text{sc}} = \frac{1700}{\sqrt{3} \times 100 \times 26} = \frac{1700}{4503.33} = 0.3775 \implies \phi_{\text{sc}} = \cos^{-1}(0.3775) = 67.82^\circ$.
  - **Scaled to rated $200\text{ V}$** (since $Z_{\text{lr}}$ is constant at $s = 1$, $I_{\text{sc}} \propto V$ and $W_{\text{sc}} \propto I_{\text{sc}}^2 \propto V^2$):
    $$I_{\text{sn}} = 26 \times \frac{200}{100} = \mathbf{52\text{ A}}, \qquad W_{\text{sn}} = 1700 \times \left(\frac{200}{100}\right)^2 = \mathbf{6800\text{ W}}$$
- **Step 2: Construction Steps (Choose Scale, e.g., $1\text{ cm} = 5\text{ A}$):**
  1. Draw vertical axis $OV$ (voltage) and horizontal axis $OX$.
  2. Plot **no-load point $O'$** at length $I_0 = 5\text{ A}$ lagging $OV$ by $\phi_0 = 78.34^\circ$. Draw horizontal line $O'B$ (constant loss line).
  3. Plot **short-circuit point $S$** at length $I_{\text{sn}} = 52\text{ A}$ lagging $OV$ by $\phi_{\text{sc}} = 67.82^\circ$.
  4. Join **$O'S$** (output line). Draw the **perpendicular bisector** of $O'S$ to intersect $O'B$ at **center $C$**.
  5. Draw the **semicircle** with center $C$ and radius $CO' = CS$.
  6. Drop vertical $SF$ to $O'B$; divide $SF$ at $K$ in the ratio $\frac{\text{Rotor Cu loss}}{\text{Stator Cu loss}}$ to get **torque line $O'K$**.

#### 60. **(p. 5, Q.5 (a) — Topic-Wise PYQ, Series 16)** Does the induction motor rotates at the synchronous speed? Comment your answer.

→ *Very similar to Q.50 above — **No**, an induction motor can never run at $N_s$ because zero relative speed means zero induced rotor EMF, zero rotor current, and zero torque.*

#### 61. **(p. 5, Q.5 (b) — Topic-Wise PYQ, Series 16)** Why the induction motor with squirrel cage rotor not useful where motor has to start against heavy load?

→ *Very similar to Q.3 & Q.13 above — squirrel-cage motors have fixed low $R_2$ and high $X_2$ at $s=1$, yielding poor starting torque ($\sim 1.0\text{–}1.5\times T_{\text{fl}}$) and huge starting current ($5\text{–}7\times I_{\text{fl}}$), unsuitable for heavy starting loads.*

#### 62. **(p. 5, Q.5 (c) — Topic-Wise PYQ, Series 16)** For a induction motor, prove that maximum torque under running condition varies directly as the square of the applied voltage.

- From the running torque derivation (neglecting $R_1$):
  $$T_{\max} = \frac{3 E_2^2}{2\omega_s X_2}$$
- Since the rotor standstill EMF $E_2$ is directly proportional to the stator applied voltage $V_1$ ($E_2 = \frac{N_2}{N_1} V_1$):
  $$T_{\max} \propto E_2^2 \implies \mathbf{T_{\max} \propto V_1^2}$$

#### 63. **(p. 5, Q.5 (d) — Topic-Wise PYQ, Series 16)** A 6-pole, 3-phase, $50\text{ Hz}$ induction motor has rotor resistance of $0.2\ \Omega$ and rotor reactance of $0.1\ \Omega$ per phase. At what speed would it develop maximum torque? Find out the value of resistance necessary to give half of maximum torque at starting.

- **Given:** $P = 6$, $f = 50\text{ Hz} \implies N_s = \frac{120 \times 50}{6} = 1000\text{ rpm}$, $R_2 = 0.2\ \Omega$, $X_2 = 0.1\ \Omega$.
- **Speed at Maximum Torque:**
  $$s_m = \frac{R_2}{X_2} = \frac{0.2}{0.1} = 2.0 \implies N_{\max} = 1000(1 - 2.0) = \mathbf{-1000\text{ rpm}}$$
  *(Note: Since $R_2 > X_2$, $s_m = 2 > 1$, so maximum torque lies in the plugging/braking region. If $R_2$ were $0.02\ \Omega$, $s_m = 0.2$ and $N_{\max} = 800\text{ rpm}$.)*
- **External Resistance for $T_{\text{st}} = 0.5\,T_{\max}$:**
  - Using $\frac{T}{T_{\max}} = \frac{2 s s_m}{s^2 + s_m^2}$ at starting ($s = 1$) with $s_m = \frac{R_{\text{tot}}}{X_2}$:
    $$\frac{T_{\text{st}}}{T_{\max}} = \frac{2 R_{\text{tot}} X_2}{R_{\text{tot}}^2 + X_2^2} = 0.5 \implies 4 R_{\text{tot}} X_2 = R_{\text{tot}}^2 + X_2^2 \implies R_{\text{tot}}^2 - 4 X_2 R_{\text{tot}} + X_2^2 = 0$$
  - Solving via the quadratic formula:
    $$R_{\text{tot}} = \frac{4 X_2 \pm \sqrt{16 X_2^2 - 4 X_2^2}}{2} = X_2(2 \pm \sqrt{3})$$
  - Choosing the root with $R_{\text{tot}} > R_2$ ($2 + \sqrt{3} = 3.732$; the root $2 - \sqrt{3} = 0.268$ gives $0.0268\ \Omega < R_2$, impossible by adding resistance):
    $$R_{\text{tot}} = 0.1 \times 3.732 = 0.3732\ \Omega \implies R_{\text{ext}} = R_{\text{tot}} - R_2 = 0.3732 - 0.2 = \mathbf{0.1732\ \Omega/\text{phase}}$$

#### 64. **(p. 5, Q.6 (a) — Topic-Wise PYQ, Series 16)** With the helps of neat sketch, determine the average torque of an induction motor if the rotor is assumed to be fully inductive.

→ *Exact duplicate of Q.34 above — see Q.34.*

#### 65. **(p. 5, Q.6 (b) — Topic-Wise PYQ, Series 16)** Explain the relationship between rotor efficiency and slip of an induction motor.

- Rotor efficiency: $\eta_r = \frac{P_m}{P_{\text{ag}}} = \frac{(1 - s)P_{\text{ag}}}{P_{\text{ag}}} = \mathbf{1 - s}$.
- As **slip $s$ increases**, rotor copper loss ($s P_{\text{ag}}$) increases proportionally, so **rotor efficiency decreases linearly**. For high efficiency, induction motors must operate at small slip ($2\text{–}5\%$).

#### 66. **(p. 5, Q.6 (c) — Topic-Wise PYQ, Series 16)** The power input to a $500\text{ V}$, $50\text{ Hz}$, 6-pole, 3-$\varphi$ induction motor running at $975\text{ rpm}$ is $40\text{ kW}$. The stator losses are $1\text{ kW}$ and friction and windage losses total $2\text{ kW}$. Calculate (i) the slip, (ii) the rotor Cu loss, (iii) shaft power, and (iv) the efficiency.

- **Given:** $f = 50\text{ Hz}$, $P = 6 \implies N_s = 1000\text{ rpm}$, $N_r = 975\text{ rpm}$, $P_{\text{in}} = 40\text{ kW}$, $P_{\text{stator}} = 1\text{ kW}$, $P_{\text{fw}} = 2\text{ kW}$.
- **(i) Slip:** $s = \frac{1000 - 975}{1000} = \mathbf{0.025\ (2.5\%)}$
- **(ii) Rotor Cu Loss:**
  $$P_{\text{ag}} = P_{\text{in}} - P_{\text{stator}} = 40 - 1 = 39\text{ kW}$$
  $$P_{\text{cu},r} = s P_{\text{ag}} = 0.025 \times 39\text{ kW} = \mathbf{975\text{ W}}$$
- **(iii) Shaft Power:**
  $$P_m = (1 - s)P_{\text{ag}} = 0.975 \times 39 = 38.025\text{ kW} \implies P_{\text{sh}} = P_m - P_{\text{fw}} = 38.025 - 2 = \mathbf{36.025\text{ kW}}$$
- **(iv) Efficiency:**
  $$\eta = \frac{P_{\text{sh}}}{P_{\text{in}}} \times 100\% = \frac{36.025}{40} \times 100\% = \mathbf{90.06\%}$$

#### 67. **(p. 5, Q.7 (a) — Topic-Wise PYQ, Series 16)** Explain the $\text{Y}-\Delta$ starter to start 3-$\varphi$ induction motor with the help of neat sketch. Why is it necessary for 3-$\varphi$ induction motor?

→ *Exact duplicate of Q.19 above — see Q.19.*

#### 68. **(p. 5, Q.7 (b) — Topic-Wise PYQ, Series 16)** A $15\text{ hp}$, 3-$\varphi$, 6-pole, $50\text{ Hz}$, $400\text{ V}$, $\Delta$-connected induction motor runs at $960\text{ rpm}$ on full load. If it takes $86.4\text{ A}$ on direct starting, find the ratio of starting torque to full load torque with a star-delta starter. Full load efficiency and power factor are $88\%$ and $0.85$, respectively.

- **Given:** $P_{\text{out}} = 15 \times 746 = 11190\text{ W}$, $\eta = 0.88$, $\text{pf} = 0.85$, $V_L = 400\text{ V}$, $N_s = 1000\text{ rpm}$, $N_{\text{fl}} = 960\text{ rpm}$, $I_{\text{st,DOL}} = 86.4\text{ A}$.
- **Full-Load Slip & Current:**
  $$s_{\text{fl}} = \frac{1000 - 960}{1000} = 0.04, \qquad P_{\text{in}} = \frac{11190}{0.88} = 12715.9\text{ W}$$
  $$I_{\text{fl}} = \frac{P_{\text{in}}}{\sqrt{3} V_L \cos\phi} = \frac{12715.9}{\sqrt{3} \times 400 \times 0.85} = 21.59\text{ A}$$
- **Torque Ratio with $\text{Y-}\Delta$ Starter:**
  - Since $T \propto I_2^2 \frac{R_2}{s}$, for DOL starting ($s = 1$), $\frac{T_{\text{st,DOL}}}{T_{\text{fl}}} = \left(\frac{I_{\text{st,DOL}}}{I_{\text{fl}}}\right)^2 s_{\text{fl}}$.
  - A $\text{Y-}\Delta$ starter reduces phase voltage to $\frac{V_L}{\sqrt{3}}$, reducing starting torque to $\frac{1}{3}$ of the DOL value:
    $$\frac{T_{\text{st,Y}\Delta}}{T_{\text{fl}}} = \frac{1}{3} \left(\frac{I_{\text{st,DOL}}}{I_{\text{fl}}}\right)^2 s_{\text{fl}} = \frac{1}{3} \left(\frac{86.4}{21.59}\right)^2 (0.04) = \frac{1}{3}(16.01)(0.04) = \mathbf{0.213}$$

#### 69. **(p. 5, Q.7 (c) — Topic-Wise PYQ, Series 16)** Explain no load test of induction motor. Also, briefly explain, how windage and friction losses can be separated using no load test.

- **No-Load Test:**
  - The motor runs unloaded ($s \approx 0$) at rated frequency while rated voltage $V_1$ is applied; measure $V_{\text{nl}}, I_{\text{nl}}, P_{\text{nl}}$.
  - Neglecting rotor losses at $s \approx 0$: $P_{\text{nl}} = P_{\text{cu1}} + P_{\text{core}} + P_{f\&w} \implies P_{\text{rot}} = P_{\text{nl}} - 3 I_{\text{nl,ph}}^2 R_1$.
- **Separating Friction & Windage ($P_{f\&w}$) from Core Loss ($P_{\text{core}}$):**
  1. Vary the applied voltage from $125\%$ down to $\sim 25\%$ of rated voltage (at rated frequency) while recording $P_{\text{nl}} - 3I_{\text{nl}}^2 R_1$ at each voltage.
  2. Plot $(P_{\text{nl}} - 3I_{\text{nl}}^2 R_1)$ versus $V^2$ (since $P_{\text{core}} \propto V^2$ and $P_{f\&w}$ is constant with speed).
  3. Extrapolate the straight-line graph to **$V = 0$**: the **y-intercept** gives **$P_{f\&w}$** (since $P_{\text{core}} = 0$ at $V = 0$).

#### 70. **(p. 5, (c) — Topic-Wise PYQ, Series 16)** Slip-ring motor can be started with external resistance though it is operated with full line voltage-explain.

- Adding external resistance $R_{\text{ext}}$ in series with the rotor via slip rings increases total rotor impedance $Z_2 = \sqrt{(R_2 + R_{\text{ext}})^2 + X_2^2}$.
- Even at **full line voltage**, this limits starting current $I_{\text{st}}$ to safe values while simultaneously **increasing rotor power factor** ($\cos\phi_2$) and **boosting starting torque** ($T_{\text{st}}$).

#### 71. **(p. 5, (d) — Topic-Wise PYQ, Series 16)** What is crawling of an induction motor?

- **Crawling** is the tendency of a squirrel-cage induction motor to run steadily at a **very low sub-synchronous speed** (typically **$\frac{1}{7} N_s$**), accompanied by humming and overheating.
- **Cause:** Space harmonics (especially the **7th harmonic**) in the stator MMF wave create a parasitic forward torque peak around $\frac{1}{7}N_s$ that dips below the load torque curve, trapping the motor at that speed.

#### 72. **(p. 5, Q.5 (a) — Topic-Wise PYQ, Series 15)** An induction motor is running from 3-$\phi$ balanced ac supply. During its operation assume a phase is open circuited suddenly. Will the motor continue to supply the mechanical power? Explain.

- **Yes, it will continue running** and supplying mechanical power (single-phasing), provided the load torque is within its reduced breakdown capacity.
- **Explanation:** Once already spinning, the remaining two phases produce a pulsating field, which (by double-revolving field theory) sustains a net forward torque for $0 < s < 1$.
- **Consequences:** Line currents in the remaining two phases increase by $\sim \sqrt{3}\times$ for the same load, causing **severe overheating**, reduced efficiency, and vibration; if stopped, it **will not self-start**.

#### 73. **(p. 5, Q.5 (b) — Topic-Wise PYQ, Series 15)** What are the effect of rotor resistance on the developed torque of an induction motor under both starting and running conditions?

→ *Very similar to Q.6 & Q.7 above — increasing $R_2$ increases $T_{\text{st}}$ (up to $R_2 = X_2$), leaves $T_{\max}$ unchanged, shifts $s_{\max}$ higher (lowers pullout speed), and increases running slip/losses.*

#### 74. **(p. 5–6, Q.5 (c) — Topic-Wise PYQ, Series 15)** A 3-$\phi$ slip ring induction motor with star connected rotor has an induced emf of $120\text{ volts}$ between slip rings at standstill with normal voltage applied to the stator. The rotor winding has a resistance per phase of $0.3\ \Omega$ and standstill leakage reactance per phase of $1.5\ \Omega$. Calculate

(i) rotor current/phase when running short-circuited with $4\%$ slip and
(ii) the slip and rotor current per phase when the rotor is developing maximum torque.

- **Given:** $E_{2,\text{line}} = 120\text{ V} \implies E_2 = \frac{120}{\sqrt{3}} = 69.28\text{ V/phase}$, $R_2 = 0.3\ \Omega$, $X_2 = 1.5\ \Omega$.
- **(i) Rotor Current at $s = 0.04$:**
  $$I_{2r} = \frac{s E_2}{\sqrt{R_2^2 + (s X_2)^2}} = \frac{0.04 \times 69.28}{\sqrt{0.3^2 + (0.04 \times 1.5)^2}} = \frac{2.771}{0.3059} = \mathbf{9.06\text{ A}}$$
- **(ii) Slip & Rotor Current at Maximum Torque:**
  $$s_m = \frac{R_2}{X_2} = \frac{0.3}{1.5} = \mathbf{0.20\ (20\%)}$$
  $$I_{2,\max} = \frac{s_m E_2}{\sqrt{R_2^2 + (s_m X_2)^2}} = \frac{0.20 \times 69.28}{\sqrt{0.3^2 + 0.3^2}} = \frac{13.856}{0.4243} = \mathbf{32.66\text{ A}}$$

#### 75. **(p. 6, Q.6 (a) — Topic-Wise PYQ, Series 15)** Differences between squirrel cage and wound rotor IM

→ *Exact duplicate of Q.1 above — see comparison table in Q.1.*

#### 76. **(p. 6, Q.6 (b) — Topic-Wise PYQ, Series 15)** Show that $P_2 : P_m : P_{cr} :: 1 : (1 - s) : s$, where $P_2$, $P_m$, and $P_{cr}$ are respectively the power delivered to the rotor, the gross mechanical power and the rotor core loss.

*(Note: $P_{cr}$ here denotes rotor copper loss $P_{\text{cu},r}$.)*

- $P_2 = P_{\text{ag}} = 3 I_2^2 \frac{R_2}{s}$
- $P_{cr} = 3 I_2^2 R_2 = s P_2$
- $P_m = P_2 - P_{cr} = (1 - s)P_2$
- Dividing each by $P_2$:
  $$P_2 : P_m : P_{cr} = \mathbf{1 : (1 - s) : s}$$

#### 77. **(p. 6, Q.6 (c) — Topic-Wise PYQ, Series 15)** A $280\text{ V}$, $10\text{ hp}$, four pole, $60\text{ Hz}$, Y-connected induction motor has a full load slip of $5\%$.

(i) What is the synchronous speed of this motor?
(ii) What is the rotor speed of this motor at rated load?
(iii) What is the rotor frequency at the rated load?
(iv) What is shaft torque at the rated load?

- **Given:** $P = 4$, $f = 60\text{ Hz}$, $s = 0.05$, $P_{\text{out}} = 10 \times 746 = 7460\text{ W}$.
- **(i) Synchronous Speed:** $N_s = \frac{120 \times 60}{4} = \mathbf{1800\text{ rpm}}$
- **(ii) Rotor Speed:** $N_r = 1800(1 - 0.05) = \mathbf{1710\text{ rpm}}$
- **(iii) Rotor Frequency:** $f_r = s f = 0.05 \times 60 = \mathbf{3.0\text{ Hz}}$
- **(iv) Shaft Torque:**
  $$\omega_r = \frac{2\pi(1710)}{60} = 179.07\text{ rad/s} \implies T_{\text{sh}} = \frac{7460}{179.07} = \mathbf{41.66\text{ N}\cdot\text{m}}$$

#### 78. **(p. 6, Q.7 (a) — Topic-Wise PYQ, Series 15)** Describe the DC test for determining stator resistance in the laboratory of a 3-$\phi$ induction motor.

- **Procedure:**
  1. Connect a variable **DC voltage source** across any **two stator terminals** (with the rotor stationary).
  2. Adjust DC voltage until current equals rated stator current (to account for normal temperature/contact conditions without saturating or overheating).
  3. Measure $V_{\text{dc}}$ and $I_{\text{dc}}$; compute $R_{\text{dc}} = \frac{V_{\text{dc}}}{I_{\text{dc}}}$.
- **Per-Phase Stator Resistance ($R_1$):**
  - **Y-connected stator:** Two phases are in series $\implies R_1 = \frac{R_{\text{dc}}}{2} = \frac{V_{\text{dc}}}{2 I_{\text{dc}}}$.
  - **$\Delta$-connected stator:** One phase in parallel with two series phases $\implies R_1 = \frac{3}{2} R_{\text{dc}}$.

#### 79. **(p. 6, Q.7 (b) — Topic-Wise PYQ, Series 15)** What is meant by plugging of an induction motor? How does a 3-$\phi$ induction motor operate as a generator?

→ *Plugging: see Q.56 above. Induction generator: see Q.8 above.*

#### 80. **(p. 6, Q.7 (c) — Topic-Wise PYQ, Series 15)** Explain the method for starting of an induction motor using star-delta starter.

→ *Exact duplicate of Q.19 above — see Q.19.*

#### 81. **(p. 6, Q.7 (d) — Topic-Wise PYQ, Series 15)** Draw the equivalent circuit of a 3-$\phi$ induction motor.

- **Per-Phase Exact Equivalent Circuit (Referred to Stator):**
  ```text
       I_1 ──[ R1 ]──[ jX1 ]──┬──────┬──[ jX2' ]──[ R2'/s ]──┐
                              │      │                       │
                            [ Rc ] [ jXm ]                   │
                              │      │                       │
       ───────────────────────┴──────┴───────────────────────┘
       (where R2'/s = R2' + R2'(1-s)/s represents rotor Cu loss + mechanical load)
  ```

#### 82. **(p. 6, (d) — Topic-Wise PYQ, Series 15)** The following impedances in ohms per phase referred to the stator circuit of a $460\text{ V}$, $25\text{ hp}$, $60\text{ Hz}$, four pole, Y connected wound rotor induction motor are:

$$R_1 = 0.641\ \Omega,\quad R_2 = 0.332\ \Omega$$
$$X_1 = 1.106\ \Omega,\quad X_2 = 0.464\ \Omega,\quad X_m = 26.3\ \Omega$$
(i) What is the maximum torque of this motor? At what speed and slip does it occur?
(ii) When the rotor resistance is doubled, what is the speed at which maximum torque occurs? What is the new starting torque of the motor?

- **Given:** $V_{\text{ph}} = \frac{460}{\sqrt{3}} = 265.58\text{ V}$, $N_s = 1800\text{ rpm}$, $\omega_s = 188.50\text{ rad/s}$.
- **Thevenin Equivalent:**
  - $|0.641 + j27.406| = \sqrt{0.641^2 + 27.406^2} = 27.4135\ \Omega$:
    $$V_{\text{th}} = 265.58 \times \frac{26.3}{27.4135} = 254.79\text{ V}$$
    $$Z_{\text{th}} = \frac{j26.3(0.641 + j1.106)}{0.641 + j27.406} = \frac{-29.088 + j16.858}{0.641 + j27.406} = \frac{33.6200\angle 149.90^\circ}{27.4135\angle 88.66^\circ} = 1.2264\angle 61.24^\circ = 0.5900 + j1.0752\ \Omega$$
- **(i) Original $R_2 = 0.332\ \Omega$:**
  - $\sqrt{R_{\text{th}}^2 + (X_{\text{th}} + X_2)^2} = \sqrt{0.5900^2 + (1.0752 + 0.464)^2} = \sqrt{0.3481 + 2.3691} = 1.6484\ \Omega$
  - $s_m = \frac{0.332}{1.6484} = \mathbf{0.2014\ (20.14\%)}$
  - $N_m = 1800(1 - 0.2014) = \mathbf{1437.5\text{ rpm}}$
  - $T_{\max} = \frac{3(254.79)^2}{2(188.50)(0.5900 + 1.6484)} = \frac{194754}{843.88} = \mathbf{230.80\text{ N}\cdot\text{m}}$
- **(ii) When Rotor Resistance is Doubled ($R_2' = 0.664\ \Omega$):**
  - $s_{m2} = 2 \times 0.2014 = 0.4028 \implies N_{m2} = 1800(1 - 0.4028) = \mathbf{1074.9\text{ rpm}}$
  - New Starting Torque ($s = 1$):
    $$T_{\text{st2}} = \frac{3 V_{\text{th}}^2 R_2'}{\omega_s \left[(R_{\text{th}} + R_2')^2 + (X_{\text{th}} + X_2)^2\right]} = \frac{3(254.79)^2(0.664)}{188.50\left[(0.5900 + 0.664)^2 + (1.0752 + 0.464)^2\right]} = \frac{129317}{188.50(1.5725 + 2.3691)} = \mathbf{174.06\text{ N}\cdot\text{m}}$$

#### 83. **(p. 7, Q.8 (a) — Topic-Wise PYQ, Series 18)** Why is $\text{Y-}\Delta$ starter need for 3-$\varphi$ induction motor? Explain with the help of neat sketch the $\text{Y-}\Delta$ starter to start 3-$\varphi$ induction motor.

→ *Exact duplicate of Q.19 above — see Q.19.*

---

### **Additional 3-Phase Induction Motor Questions from Bundled EEE 321 / 321C Papers & Class Tests**

> [!abstract]- Core Concepts: Induction vs. Synchronous Motors & Lab Tests
> - **Induction vs. Synchronous Motor:** IM is self-starting, runs at $N_r < N_s$, always operates at lagging PF, and needs no DC excitation. Synchronous motor is not self-starting, runs strictly at $N_s$, and can operate at lagging, unity, or leading PF (used as a synchronous condenser when over-excited at no load).
> - **Lab Parameter Determination:**
>   - DC Test: $R_1 = \frac{V_{\text{dc}}}{2I_{\text{dc}}}$ (Y-connected).
>   - Locked-Rotor Test (at $f_{\text{test}}$): $R_{\text{lr}} = \frac{P_{\text{lr}}}{3I_{\text{lr}}^2}$, $R_2 = R_{\text{lr}} - R_1$, $X_{\text{lr,rated}} = \frac{f_{\text{rated}}}{f_{\text{test}}}\sqrt{Z_{\text{lr}}^2 - R_{\text{lr}}^2}$ (split by NEMA class, e.g., Class B: $X_1 = 0.4X_{\text{lr}}, X_2 = 0.6X_{\text{lr}}$).
>   - No-Load Test: $P_{\text{rot}} = P_{\text{nl}} - 3I_{\text{nl}}^2 R_1$, $X_m = X_{\text{nl}} - X_1$.

#### 84. **(p. 43, Q.6 (b) — 5th Semester Exam 2014 (EEE 321, 11 Series))** Make a comparison between the characteristics of a synchronous motor and an induction motor.

| Characteristic | Synchronous Motor | 3-$\phi$ Induction Motor |
| :--- | :--- | :--- |
| **Speed** | Strictly constant ($N_r = N_s$) regardless of load | Decreases slightly with load ($N_r < N_s$, $2\text{–}5\%$ slip) |
| **Power Factor** | Adjustable (lagging, unity, or **leading** via $I_f$) | **Always lagging** (especially poor at light loads) |
| **Self-Starting** | **Not** self-starting (needs damper winding/pony motor) | **Self-starting** |
| **Excitation** | Requires **DC excitation** on rotor | No DC excitation needed |
| **Cost & Maintenance** | Higher cost, needs slip rings/brushes or exciter | Lower cost, rugged, minimal maintenance |

#### 85. **(p. 48, Q.6 (a) — 5th Semester Exam 2011 (EEE 321, 08 Series))** What are the differences between polyphase synchronous motor and polyphase induction motor?

*(Exact duplicate also on: p. 49, Q.6(a) (5th Semester Exam 2011, duplicate scan))*

→ *Exact duplicate of Q.84 above — see comparison table in Q.84.*

#### 86. **(p. 51, Q.6 (a) — 5th Semester Exam 2010 (EEE 321, 07 Series))** Differentiate between Synchronous motor and Induction motor.

→ *Exact duplicate of Q.84 above — see comparison table in Q.84.*

#### 87. **(p. 56, Q.4 (b) — 5th Semester Exam 2006 (EEE 321C, 03 Series))** What is the inherent advantage of synchronous motor over an induction motor as a source of mechanical power? How a synchronous capacitor can be distinguished from a synchronous motor?

- **Inherent Advantage of Synchronous Motor:**
  1. **Power Factor Control:** Can operate at **unity or leading power factor**, improving plant PF and reducing line losses/kVA demand.
  2. **Constant Speed:** Maintains exact synchronous speed $N_s$ regardless of load variations.
- **Synchronous Capacitor vs. Synchronous Motor:**
  - A **synchronous capacitor (condenser)** is an **over-excited synchronous motor running at no mechanical load** (no shaft extension/coupling), designed solely to supply **leading reactive power (kVAR)** for power factor correction and voltage regulation.

#### 88. **(p. 58, Q.7 (a) — 5th Semester Exam 2005 (EEE 321C))** What happens to a 3-phase induction motor if one of its three supply leads gets disconnected?

→ *Very similar to Q.72 above — see answer to Q.72 (single-phasing: continues running if already rotating with $\sim\sqrt{3}\times$ current in remaining lines and overheating; fails to start if at standstill).*

#### 89. **(p. 59, Q.8 (a) — 5th Semester Exam 2004 (EEE 321C))** Describe some industrial applications of (i) Induction motor (ii) Synchronous motor.

- **(i) Induction Motor Applications:**
  - *Squirrel-cage:* Centrifugal pumps, fans, blowers, lathes, compressors, conveyors, machine tools.
  - *Wound-rotor (slip-ring):* Cranes, hoists, elevators, rolling mills, crushers (high starting torque).
- **(ii) Synchronous Motor Applications:**
  - Constant-speed drives: reciprocating compressors, large centrifugal pumps, paper/cement mills, crushers.
  - Power-factor correction (synchronous condensers) in substations and large industrial plants.

#### 90. **(p. 60, Q.3 (c) — 5th Semester Exam 2003 (EEE 321C))** What happens to a 3-phase induction motor if one of its three phase leads gets disconnected?

→ *Exact duplicate of Q.88 / Q.72 above — see Q.72.*

#### 91. **(p. 69–70, Q.1 — CT#4, EEE: 3107)** **[figure Involved]** A $208\text{-V}$ six-pole, $60\text{ Hz}$ Y-connected $25\text{-hp}$ design class B induction motor is tested in the laboratory, with the following results:

- No load: $208\text{ V},\ 24.0\text{ A},\ 1400\text{ W},\ 60\text{ Hz}$
- Locked rotor: $24.6\text{ V},\ 64.5\text{ A},\ 2200\text{ W},\ 15\text{ Hz}$
- Dc test: $13.5\text{ V},\ 64\text{ A}$
Find the followings
a) Determine the equivalent circuit parameters.
b) Draw the equivalent circuit.
c) The rotational loss.
d) The slip at the pullout torque.
e) The value of the pullout torque itself.
f) $P_{conv}$ & $P_{AG}$ if the slip is $5\%$ for rated operating condition.

![[attachments/fig_p69_q1.png]]

- **a) Equivalent Circuit Parameters:**
  - **DC Test:** $R_1 = \frac{13.5}{2 \times 64} = \mathbf{0.1055\ \Omega}$
  - **Locked-Rotor Test (at $15\text{ Hz}$):**
    $$Z_{\text{lr}} = \frac{24.6/\sqrt{3}}{64.5} = \frac{14.203}{64.5} = 0.2202\ \Omega, \qquad R_{\text{lr}} = \frac{2200}{3 \times (64.5)^2} = \frac{2200}{12480.75} = 0.1763\ \Omega$$
    $$R_2 = R_{\text{lr}} - R_1 = 0.1763 - 0.1055 = \mathbf{0.0708\ \Omega}$$
    $$X_{\text{lr,15}} = \sqrt{0.2202^2 - 0.1763^2} = \sqrt{0.01741} = 0.1320\ \Omega \implies X_{\text{lr,60}} = 0.1320 \times \frac{60}{15} = 0.5279\ \Omega$$
    - For **NEMA Class B** ($X_1 = 0.4 X_{\text{lr}}$, $X_2 = 0.6 X_{\text{lr}}$):
      $$X_1 = 0.4(0.5279) = \mathbf{0.2112\ \Omega}, \qquad X_2 = 0.6(0.5279) = \mathbf{0.3167\ \Omega}$$
  - **No-Load Test (at $60\text{ Hz}$):**
    $$Z_{\text{nl}} = \frac{208/\sqrt{3}}{24.0} = \frac{120.09}{24.0} = 5.004\ \Omega, \qquad R_{\text{nl}} = \frac{1400}{3 \times 24^2} = \frac{1400}{1728} = 0.810\ \Omega$$
    $$X_{\text{nl}} = \sqrt{5.004^2 - 0.810^2} = \sqrt{24.384} = 4.938\ \Omega \implies X_m = X_{\text{nl}} - X_1 = 4.938 - 0.211 = \mathbf{4.727\ \Omega}$$
- **b) Equivalent Circuit:** Per-phase Y-equivalent circuit as in Q.81 with $R_1 = 0.1055\ \Omega$, $X_1 = 0.2112\ \Omega$, $X_m = 4.727\ \Omega$, $X_2 = 0.3167\ \Omega$, $R_2 = 0.0708\ \Omega$.
- **c) Rotational Loss:**
  $$P_{\text{rot}} = P_{\text{nl}} - 3 I_{\text{nl}}^2 R_1 = 1400 - 3(24.0)^2(0.1055) = 1400 - 182.25 = \mathbf{1217.75\text{ W}}$$
- **d) Slip at Pullout Torque:**
  - $V_{\text{ph}} = \frac{208}{\sqrt{3}} = 120.09\text{ V}$; $|0.1055 + j4.938| = 4.939\ \Omega \implies V_{\text{th}} = 120.09 \times \frac{4.727}{4.939} = 114.93\text{ V}$
  - $Z_{\text{th}} = \frac{j4.727(0.1055 + j0.2112)}{0.1055 + j4.938} = \frac{-0.9983 + j0.4987}{0.1055 + j4.938} = \frac{1.1159\angle 153.46^\circ}{4.9388\angle 88.78^\circ} = 0.2259\angle 64.68^\circ = 0.0966 + j0.2042\ \Omega$
  $$s_{\max} = \frac{0.0708}{\sqrt{0.0966^2 + (0.2042 + 0.3167)^2}} = \frac{0.0708}{\sqrt{0.00933 + 0.27134}} = \frac{0.0708}{0.5298} = \mathbf{0.1336\ (13.36\%)}$$
- **e) Pullout Torque:**
  - $N_s = \frac{120 \times 60}{6} = 1200\text{ rpm} \implies \omega_s = \frac{2\pi(1200)}{60} = 125.66\text{ rad/s}$
  $$T_{\max} = \frac{3(114.93)^2}{2(125.66)(0.0966 + 0.5298)} = \frac{39626.7}{157.43} = \mathbf{251.70\text{ N}\cdot\text{m}}$$
- **f) $P_{\text{conv}}$ & $P_{\text{AG}}$ at $s = 0.05$:**
  - $Z_r = \frac{0.0708}{0.05} + j0.3167 = 1.416 + j0.3167\ \Omega$
  - $Z_p = j4.727 \parallel Z_r = \frac{j4.727(1.416 + j0.3167)}{1.416 + j(4.727 + 0.3167)} = \frac{-1.497 + j6.693}{1.416 + j5.044} = \frac{6.8581\angle 102.61^\circ}{5.2382\angle 74.32^\circ} = 1.3092\angle 28.29^\circ = 1.153 + j0.621\ \Omega$
  - $Z_{\text{in}} = (0.1055 + j0.2112) + (1.153 + j0.621) = 1.258 + j0.832\ \Omega$, $\quad |Z_{\text{in}}| = \sqrt{1.258^2 + 0.832^2} = 1.508\ \Omega$
  - $I_1 = \frac{120.09}{1.508} = 79.62\text{ A} \implies P_{\text{AG}} = 3(79.62)^2(1.153) = 21923\text{ W} = \mathbf{21.92\text{ kW}}$, $\quad P_{\text{conv}} = 0.95 P_{\text{AG}} = \mathbf{20.83\text{ kW}}$.

#### 92. **(p. 70, Q.No.2 (Top Slip) — CT(1) on EEE-3107)** Draw the connection diagram of $\text{Y-}\Delta$ starter to start three phase induction motor.

→ *Exact duplicate of Q.38 / Q.19 above — see Q.19.*

#### 93. **(p. 70, Q.No.1 (Bottom Slip) — CT(1) on EEE-3107)** Why is induction motor called rotating transformer? Prove that a 2-phase induction motor produces a rotating magnetic field of constant magnitude of $\phi_m$.

- **Why Called Rotating Transformer:** → *See Q.1 above.*
- **2-Phase RMF Proof:**
  - Let two windings displaced by $90^\circ$ in space carry 2-$\phi$ currents producing fluxes $90^\circ$ apart in time:
    $$\Phi_A = \Phi_m \sin(\omega t) \text{ (along x-axis)}, \qquad \Phi_B = \Phi_m \cos(\omega t) \text{ (along y-axis)}$$
  - **Resultant Flux Magnitude:**
    $$\Phi_R = \sqrt{\Phi_A^2 + \Phi_B^2} = \sqrt{\Phi_m^2\sin^2\omega t + \Phi_m^2\cos^2\omega t} = \mathbf{\Phi_m}$$
  - Angle $\theta = \tan^{-1}\left(\frac{\Phi_B}{\Phi_A}\right) = 90^\circ - \omega t$, rotating at constant speed $\omega$.

#### 94. **(p. 70, Q.No.2 (Bottom Slip) — CT(1) on EEE-3107)** Draw the complete torque-speed curve of a three-phase induction machine.

*(Exact duplicate also on: p. 71, Q.No.3 (Bottom Slip, CT(1) on EEE-3107))*

→ *Exact duplicate of Q.48 above — see Q.48.*

#### 95. **(p. 70, Q.No.3 (Bottom Slip) — CT(1) on EEE-3107)** A 3 phase, $50\text{ Hz}$, 8-pole induction motor has full load slip of $4\%$. The rotor resistance/phase is $0.01\text{ ohm}$ and standstill reactance/phase=$0.1\text{ ohm}$. Find the ratio of maximum to full-load torque and the speed at which the maximum torque occurs.

→ *Exact duplicate of Q.32 above — $T_{\max}/T_{\text{fl}} = \mathbf{1.45}$, $N_{\max} = \mathbf{675\text{ rpm}}$.*

#### 96. **(p. 71, Q.No.2 (Block 2) — CT(4) on EEE-3107)** How does the behavior of synchronous motor differ from that of 3-phase induction motor?

→ *Exact duplicate of Q.84 above — see comparison table in Q.84.*

#### 97. **(p. 71, Q.No.1 (Block 4) — CT(1) on EEE-3107)** Why is induction motor called rotating transformer. Determine the average torque of an induction when rotor current is assumed fully inductive

→ *Exact duplicate of Q.1 (first part) and Q.34 above — see Q.1 and Q.34.*

#### 98. **(p. 71, Q.No.2 (Block 4) — CT(1) on EEE-3107)** Prove that a 2-phase induction motor produces a rotating magnetic field of constant magnitude of $\phi_m$

→ *Exact duplicate of Q.93 (second part) above — see Q.93.*

#### 99. **(p. 71, Q.No.4 (Block 4) — CT(1) on EEE-3107)** A $50\text{ Hz}$, 8-pole induction motor has full load slip of $4\%$. The rotor resistance/phase is $0.01\text{ ohm}$ and standstill reactance/phase=$0.1\text{ ohm}$. Find the ratio of maximum to full-load torque and the speed at which the maximum torque occurs.

→ *Exact duplicate of Q.32 above — $T_{\max}/T_{\text{fl}} = \mathbf{1.45}$, $N_{\max} = \mathbf{675\text{ rpm}}$.*
