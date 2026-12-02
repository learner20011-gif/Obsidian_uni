# EEE 3111 — EHV Transmission and HVDC Transmission Systems (QnA)

**Syllabus:** Necessity of EHV transmission system, Types of DC links, Advantages of HVDC transmission systems, Power system harmonics, HVDC systems in Bangladesh.

> **Questions:** [[Q EHV Transmission and HVDC Transmission Systems]]

---

### **Necessity of EHV & Advantages of HVDC Transmission**

> [!abstract]- Core Concepts: Necessity of EHV & Advantages of HVDC Transmission
> - **EHV AC Transmission:** Stepping up voltage reduces current ($I = P / (\sqrt{3}V\cos\phi)$) for the same power, drastically cutting $I^2 R$ line losses, voltage drop, and conductor volume.
> - **Break-Even Distance:** HVDC has **higher terminal (converter) cost** but **lower line cost** (2 conductors vs. 3, smaller towers, no skin effect/charging current). Beyond the **break-even distance** (~500–800 km overhead, ~50 km submarine), HVDC is more economical than HVAC.
> - **Key HVDC Advantages:** No charging current or reactive power loss on the line, asynchronous interconnection (links grids of different frequencies), no stability/distance limit, lower corona loss & radio interference, and fast, precise power flow control.
> - **Converter Station Components:** Converter transformers, thyristor/IGBT valves (with **snubber circuits** for $dv/dt$ and $di/dt$ protection), **smoothing reactors**, **harmonic filters** (AC & DC), reactive power compensators, and DC switchgear.

#### 1. **(p. 17, Q.4 a) — Topic-Wise PYQ, Series 21)** Illustrate the cost versus transmission distance characteristics for HVAC and HVDC system using a diagram, and explain how the curve highlights the economic advantages of each system.

- **Cost vs. Distance Characteristics:**
  ```
  Total Cost
    ^
    |           /  HVAC (Lower terminal cost, steeper line cost)
    |          /  /  HVDC (Higher terminal cost, flatter line cost)
    |         /  /
    |        / /
    |-------X--------> Break-even point (500–800 km overhead; ~50 km cable)
    |      / \
    |     /   \
    |    /     \  (Terminal cost of HVDC > HVAC)
    +----------------------> Transmission Distance (km)
  ```
- **Economic Interpretation:**
  - **Terminal (Station) Cost:** HVDC converter stations (rectifier + inverter, filters, transformers) are significantly more expensive than HVAC substations. Thus, at $d = 0$, the HVDC curve starts higher.
  - **Line Cost per km:** An HVDC line requires only **2 conductors** (bipolar) instead of 3 (or 6 for double-circuit AC), narrower right-of-way, lighter towers, and has no skin effect or charging current. Hence, its slope (cost/km) is much smaller.
  - **Break-Even Distance:** Where the two cost curves intersect (~500–800 km for overhead lines, ~40–50 km for submarine cables).
    - **Short distances ($d < d_{\text{break-even}}$):** HVAC is more economical.
    - **Long distances ($d > d_{\text{break-even}}$):** HVDC is more economical because line savings outweigh higher converter costs.

#### 2. **(p. 18, Q.8 (b) — Odd Semester Exam 2023 (20 Series))** Mention the problems with AC interconnection and explain how HVDC transmission can contribute to the solution of those situations. *(Exact duplicate also on: p. 17, (b) (Topic-Wise PYQ, Series 20))*

- **Problems with AC Interconnection:**
  1. **Synchronism & Frequency Mismatch:** Both grids must operate at the exact same nominal frequency and remain synchronized.
  2. **Fault Propagation:** A fault or disturbance in one AC grid easily propagates across the tie-line to the other grid, risking cascading blackouts.
  3. **Short-Circuit Level Increase:** Interconnecting AC systems increases the fault current level, often exceeding existing circuit breaker ratings.
  4. **Power Flow Control:** AC power flow follows impedances ($P \propto \frac{V_1 V_2}{X}\sin\delta$), making it hard to control tie-line flow independently and causing loop flows.
- **How HVDC Solves These:**
  1. **Asynchronous Tie:** HVDC decouples the two AC grids, allowing interconnection of grids with **different frequencies** (e.g., 50 Hz and 60 Hz) or unsynchronized phase angles.
  2. **Fault Isolation (Firewall):** DC link controls limit fault current contribution between networks, preventing cascading outages.
  3. **No Increase in Short-Circuit MVA:** Converter controls cap the fault current fed into the AC bus.
  4. **Fast, Independent Power Control:** Firing-angle control ($\alpha, \gamma$) precisely regulates the magnitude and direction of power flow regardless of AC phase angles.

#### 3. **(p. 20, Q.8 b) — Odd Semester Exam 2021 (EEE 4141))** Explain the necessity of HVDC transmission in terms of stability, voltage control and line compensation. *(Exact duplicate also on: p. 17, b) (Topic-Wise PYQ, Series 17))*

- **Stability:**
  - In HVAC, steady-state power transfer is limited by $P_{\max} = \frac{V_1 V_2}{X}\sin\delta$, where $X$ increases with distance, reducing stability margin.
  - In HVDC, power transfer ($P = V_d I_d$) is **independent of transmission distance and phase angle**, eliminating synchronous stability limits and damping AC power oscillations via fast converter modulation.
- **Voltage Control:**
  - Long HVAC lines suffer from Ferranti effect at light loads and large reactive voltage drops at heavy loads.
  - HVDC lines have **no inductive reactance drop ($IX = 0$)** in steady state and no charging current; terminal AC voltage can be supported using converter reactive power control or STATCOM/SVC/VSC-HVDC.
- **Line Compensation:**
  - Long HVAC lines require expensive series capacitors and shunt reactors along the route to compensate line $L$ and $C$.
  - HVDC lines carry DC ($f = 0$), so $X_L = 0$ and $I_C = 0$ — **no intermediate line compensation stations are needed**.

#### 4. **(p. 24, Q.8 (a) — Odd Semester Exam 2019 (EEE 4141))** Why is HVDC transmission gaining popularity over the HVAC transmission system? Write down some applications of HVDC transmission system. *(Exact duplicate also on: p. 17, 8. (a) (Topic-Wise PYQ, Series 15))*

- **Why HVDC is Gaining Popularity:**
  - Lower line cost and smaller right-of-way (2 conductors vs. 3).
  - No distance/stability limit and no charging current (crucial for long cables).
  - Asynchronous interconnection capability and fault isolation between grids.
  - Lower line losses (no skin effect, lower corona loss) and fast bidirectional power flow control.
  - Advances in power electronics (high-power thyristors, IGBTs, VSC-HVDC) have reduced converter cost and footprint.
- **Major Applications:**
  1. **Long-distance bulk power transmission** (e.g., remote hydro/solar/wind farms to load centers).
  2. **Submarine and underground cable transmission** (e.g., offshore wind farms, island/cross-sea links).
  3. **Asynchronous grid interconnection** (back-to-back stations linking 50 Hz / 60 Hz or independent regional grids, e.g., Bangladesh–India Bheramara link).
  4. **Infeed to congested urban areas** via underground DC cables without increasing short-circuit levels.

#### 5. **(p. 26, Q.8 (a) — Odd Semester Exam 2018 (EEE 4141))** Draw a schematic diagram of a typical HVDC converter station. Why Snubber circuits are used in a HVDC converter station?

- **Schematic Diagram of a Typical HVDC Converter Station:**
  ```
  AC Bus ──[AC Harmonic]──[Converter   ]──[Thyristor/IGBT]──[Smoothing]── DC Line
           [  Filters  ]  [Transformer ]  [ Valve Bridge ]  [ Reactor ]
                 |                              |
           [Shunt Var  ]                 [Snubber Circuits]
           [Compensator]                 (across each valve)
  ```
- **Why Snubber Circuits are Used:**
  - **Voltage Sharing:** Ensure uniform voltage distribution across series-connected thyristors in a valve during turn-off and blocking.
  - **$dv/dt$ Protection:** Limit the rate of rise of forward/recovery voltage ($dv/dt$) across thyristors to prevent false (spurious) triggering.
  - **$di/dt$ & Overvoltage Damping:** Damp high-frequency switching transients and recovery overvoltages during commutation.

#### 6. **(p. 28, Q.8 (d) — Odd Semester Exam 2017 (EEE 4141))** List the components of HVDC transmission. Draw and explain the schematic arrangement of a bipolar HVDC system.

- **Main Components of an HVDC System:**
  1. Converter stations (Rectifier & Inverter valves)
  2. Converter transformers
  3. Smoothing reactors
  4. AC and DC harmonic filters
  5. Reactive power sources (capacitor banks / SVC / synchronous condensers)
  6. DC transmission line / cable and earth electrodes
  7. DC circuit breakers / switchgear and control & protection systems
- **Bipolar HVDC System:**
  ```
  AC Grid 1                                         AC Grid 2
     |                                                 |
  [Conv. 1 (+)] -------- (+ Pole, +Vd) -------- [Conv. 3 (+)]
     |--- (Neutral / Ground Electrode) ---|
  [Conv. 2 (-)] -------- (- Pole, -Vd) -------- [Conv. 4 (-)]
  ```
  - Consists of **two conductors**: one at positive polarity ($+V_d$) and one at negative polarity ($-V_d$) with respect to ground, giving a total pole-to-pole voltage of $2V_d$.
  - Under **balanced operation**, neutral/ground current is **zero** ($I_+ = I_-$).
  - If one pole experiences a fault, the **other pole continues operating as a monopolar link** (using ground/metallic return), maintaining **50% power transfer** for high reliability.

#### 7. **(p. 31, Q.1 (part 1) — Class Test-01, EEE 3203)** Write down the necessity of HVDC transmission.

→ *Very similar to Q.3 and Q.4 above — see answers to Q.3 and Q.4.*

---

### **Types of DC Links & HVDC Converter Stations**

> [!abstract]- Core Concepts: Types of DC Links & HVDC Converter Stations
> - **Three Types of HVDC Links:**
>   1. **Monopolar:** 1 conductor (usually negative polarity for lower corona), ground/sea or metallic return. Low cost, used for submarine cables.
>   2. **Bipolar:** 2 conductors ($+V_d$ and $-V_d$), grounded neutral. Zero ground current in balanced mode; 50% capacity remains if one pole fails. **Most widely used.**
>   3. **Homopolar:** 2+ conductors of the **same polarity** (usually negative) with ground/metallic return. Less corona, but continuous ground return current causes corrosion.
> - **Key Station Equipment:**
>   - **Smoothing Reactor:** Large series DC inductor that smooths DC current ripple, prevents discontinuous current at light load, limits fault $di/dt$, and prevents commutation failure.
>   - **Harmonic Filters:** Tuned RLC shunt branches (e.g., 5th, 7th, 11th, 13th + high-pass) on AC side and DC filters on DC side to absorb converter harmonics and supply reactive power.

#### 8. **(p. 18, Q.8 (c) — Odd Semester Exam 2023 (20 Series))** Classify and explain the HVDC links with necessary figures. *(Exact duplicate also on: p. 17, (c) (Topic-Wise PYQ, Series 20))*

1. **Monopolar Link:**
   ```
   [Rectifier] -------- (-Vd conductor) -------- [Inverter]
       |                                             |
      === (Earth / Sea Return or Metallic Return) ===
   ```
   - Uses **one conductor** (typically negative polarity to minimize corona loss and radio interference) with earth, sea, or a low-voltage metallic return.
   - Economical; commonly used in submarine cable systems.

2. **Bipolar Link:**
   ```
   [Rectifier +] -------- (+Vd) -------- [Inverter +]
        |--- (Grounded Neutral) ---|
   [Rectifier -] -------- (-Vd) -------- [Inverter -]
   ```
   - Uses **two conductors**: one positive ($+V_d$) and one negative ($-V_d$).
   - Midpoint is grounded; under normal balanced load, **ground current is zero**.
   - High reliability: if one pole fails, the other operates as a monopolar link at **50% rated power**.

3. **Homopolar Link:**
   ```
   [Rectifier] ==== (2 or more conductors, both -Vd) ==== [Inverter]
       |                                                     |
      ===              (Earth / Metallic Return)           ===
   ```
   - Uses **two or more conductors of the same polarity** (usually negative) with earth or metallic return.
   - Advantage: lower corona loss and easy switching if one conductor fails; Disadvantage: continuous large earth-return current causes corrosion of nearby underground pipes/cables.

#### 9. **(p. 20, Q.8 c) — Odd Semester Exam 2021 (EEE 4141))** Show the comparison between bipolar and homopolar HVDC links with necessary diagrams. *(Exact duplicate also on: p. 17, c) (Topic-Wise PYQ, Series 17))*

- **Diagrams:** *(See Bipolar and Homopolar diagrams in Q.8 above.)*
- **Comparison:**
  | Feature | Bipolar Link | Homopolar Link |
  |---|---|---|
  | **Conductor Polarity** | One positive ($+V_d$), one negative ($-V_d$) | Both/all same polarity (usually $-V_d$) |
  | **Ground Return Current** | Zero under balanced operation | Always carries full return current ($2I_d$) |
  | **Corrosion & Interference** | Negligible in normal operation | High (continuous earth current causes electrolysis) |
  | **Corona & RI** | Positive pole has higher corona than negative | Lower corona loss (all negative polarity) |
  | **Insulation & Cost** | Rated for $V_d$ to ground ($2V_d$ pole-to-pole) | Rated for $V_d$ to ground |
  | **Usage** | **Standard for bulk overhead HVDC** | Rare; used where ground return is acceptable |

#### 10. **(p. 24, Q.8 (b) — Odd Semester Exam 2019 (EEE 4141))** Classify HVDC links. Briefly explain each DC links and which one is more suitable to transmit DC power and why? *(Exact duplicate also on: p. 17, (b) (Topic-Wise PYQ, Series 15))*

- **Classification & Explanation:** → *See Q.8 above for the three types (Monopolar, Bipolar, Homopolar).*
- **Which is Most Suitable and Why:**
  - The **Bipolar HVDC link** is the most suitable and widely used for bulk DC power transmission because:
    1. **Zero earth current** under normal balanced operation (no underground corrosion or telephone interference).
    2. **Double power capacity** ($2V_d I_d$) using only two conductors.
    3. **High reliability (50% redundancy):** During a single-pole outage, the healthy pole continues transmitting 50% power using earth/metallic return.

#### 11. **(p. 24, Q.8 (c) — Odd Semester Exam 2019 (EEE 4141))** Draw the schematic diagram of a typical HVDC converter station. What are the functions of smoothing reactors and Harmonic filters in HVDC station? *(Exact duplicate also on: p. 17, (c) (Topic-Wise PYQ, Series 15))*

- **Schematic Diagram:** → *See Q.5 above.*
- **Functions of Smoothing Reactor:**
  1. **Smooths DC current** by reducing harmonic ripple on the DC line.
  2. **Limits rate of rise of fault current ($di/dt$)** during DC line or converter faults, aiding protection.
  3. **Prevents discontinuous current** at light loads.
  4. **Reduces commutation failure** in the inverter during AC voltage dips and blocks high-frequency transients/lightning surges from reaching the valves.
- **Functions of Harmonic Filters:**
  1. **AC Harmonic Filters:** Absorb characteristic AC harmonics ($6k \pm 1$ for 6-pulse, $12k \pm 1$ for 12-pulse, e.g., 5th, 7th, 11th, 13th) to prevent waveform distortion and overheating, while **supplying reactive power** at fundamental frequency to the converter.
  2. **DC Harmonic Filters:** Shunt DC-side harmonics ($6k, 12k$, e.g., 6th, 12th) to prevent telephone/communication interference along the DC line.

---

### **HVDC Systems in Bangladesh**

> [!abstract]- Core Concepts: HVDC Systems in Bangladesh
> - **First HVDC Station:** **Bheramara HVDC Back-to-Back (BtB) Substation** (Kushtia), interconnecting the **Bangladesh grid (PGCB)** and **Indian grid (PGCIL)** via a **400 kV** double-circuit AC line (Baharampur–Bheramara).
> - **Capacity:** Initially **500 MW** (Block-1, commissioned Oct 2013), expanded by another **500 MW** (Block-2, 2018) to **1000 MW** total.
> - **Why Back-to-Back:** Both grids are 50 Hz, but they operate **asynchronously** (independent frequency/voltage control and fault isolation).

#### 12. **(p. 17, b) [Q.4] — Topic-Wise PYQ, Series 21)** Describe the back-to-back HVDC interconnection system between Bangladesh and India.

- **Overview:** The Bangladesh–India cross-border power link is a **Back-to-Back (BtB) HVDC** interconnection located at **Bheramara, Kushtia (Bangladesh)**, connected to **Baharampur (West Bengal, India)** via a ~71 km, **400 kV** double-circuit AC transmission line.
- **Configuration:**
  - Both the rectifier and inverter are housed in the **same Bheramara converter hall** with a zero-length DC bus (no DC transmission line).
  - Uses **12-pulse thyristor-based LCC (Line-Commutated Converter)** technology.
  - **Block-1 (500 MW):** Commissioned in October 2013.
  - **Block-2 (500 MW):** Added in 2018, bringing total capacity to **1000 MW**.
- **Purpose & Benefits:**
  - Allows **asynchronous interconnection** between the Indian and Bangladeshi 50 Hz grids without requiring frequency or phase synchronization.
  - Prevents faults or frequency swings in one national grid from cascading into the other.
  - Enables precise, controllable power import into Bangladesh's western grid (connected to 230 kV Ishwardi/Khulna network).

#### 13. **(p. 20, Q.8 a) — Odd Semester Exam 2021 (EEE 4141))** Define HVDC systems. Mention the technical features of the first HVDC sub-station in Bangladesh. *(Exact duplicate also on: p. 17, Q.8 a) (Topic-Wise PYQ, Series 17))*

- **Definition of HVDC System:** A high-voltage direct current (HVDC) system converts AC power to DC using a **rectifier** station, transmits it as DC (or via a short DC bus in back-to-back stations), and converts it back to AC at the receiving end using an **inverter** station.
- **Technical Features of Bangladesh's First HVDC Substation (Bheramara BtB HVDC):**
  - **Location:** Bheramara, Kushtia (PGCB).
  - **Type:** **Back-to-Back (BtB)** asynchronous HVDC link (LCC thyristor technology, 12-pulse).
  - **Rated Capacity:** **500 MW** (Block-1, 2013; later expanded to **1000 MW** with Block-2).
  - **AC Interfacing Voltage:** **400 kV** (Baharampur–Bheramara) stepped down/interfaced with Bangladesh's **230 kV** grid.
  - **Converter Transformer:** Single-phase 3-winding / 2-winding converter transformers with OLTC.
  - **Reactive Power & Filtering:** AC harmonic filter banks (tuned + high-pass) and shunt capacitor/reactor banks for reactive power compensation (~250–300 MVAR per 500 MW block).

---

### **Power System Harmonics**

> [!abstract]- Core Concepts: Power System Harmonics
> - **Harmonics:** Sinusoidal voltages or currents at integer multiples of the fundamental frequency ($f_n = n f_1$, e.g., 3rd = 150 Hz, 5th = 250 Hz, 7th = 350 Hz for 50 Hz).
> - **Total Harmonic Distortion (THD):** $\text{THD} = \frac{\sqrt{\sum_{n=2}^{\infty} V_n^2}}{V_1} \times 100\%$.
> - **Mitigation Techniques:** Passive RLC filters, Active Power Filters (APF), Hybrid filters, Multi-pulse converters (12-pulse, 24-pulse), Phase-shifting transformers, and PWM/MMC converters.

#### 14. **(p. 22, Q.8 (a) — Odd Semester Exam 2020 (EEE-4141))** Explain the negative effects of harmonics in power system network. *(Exact duplicate also on: p. 9, Q.8 (a) (Topic-Wise PYQ, Series 16))*

1. **Overheating & Equipment Stress:**
   - **Transformers & Motors:** Increased eddy-current, hysteresis, and $I^2 R$ (skin-effect) losses cause overheating and derating.
   - **Capacitor Banks:** Since $X_C = \frac{1}{2\pi n f C}$ decreases with $n$, capacitors draw excessive harmonic currents and risk **parallel/series resonance** and dielectric failure.
2. **Neutral Conductor Overloading:** Triplen harmonics ($3\text{rd}, 9\text{th}, 15\text{th}$) are zero-sequence and **add up in the neutral wire** of 3-phase 4-wire systems, causing neutral overheating.
3. **Maloperation of Protection & Metering:** Distorted waveforms cause nuisance tripping of relays/breakers and inaccurate energy meter readings.
4. **Communication Interference:** High-frequency harmonic currents induce noise in nearby telecommunication lines.
5. **Torque Pulsations & Vibration:** Harmonic currents in rotating machines produce pulsating torques, mechanical vibration, and acoustic noise.

#### 15. **(p. 22, Q.8 (b) — Odd Semester Exam 2020 (EEE-4141))** Give a list of modern "harmonics mitigation" techniques adopted in power transmission system. Explain any one of them in detail. *(Exact duplicate also on: p. 9, Q.8 (b) (Topic-Wise PYQ, Series 16))*

- **List of Modern Harmonic Mitigation Techniques:**
  1. **Passive Tuned & High-Pass Filters** (LC/RLC shunt branches)
  2. **Active Power Filters (APF)** (Shunt, Series, and UPQC)
  3. **Hybrid Harmonic Filters** (Passive + Active combination)
  4. **Multi-Pulse Converters** (12-pulse, 24-pulse using phase-shifting transformers)
  5. **Pulse Width Modulation (PWM) & Modular Multilevel Converters (MMC)**
  6. **Line Reactors / Harmonic Chokes**
- **Detailed Explanation — Active Power Filter (Shunt APF):**
  - **Principle:** A shunt APF uses a Voltage Source Inverter (VSI) with a DC-link capacitor connected in parallel at the Point of Common Coupling (PCC).
  - **Working:**
    1. Current sensors measure the distorted load current $i_L(t)$.
    2. A DSP/controller extracts the harmonic components $i_h(t) = i_L(t) - i_1(t)$ (using $p$-$q$ theory or $d$-$q$ synchronous reference frame).
    3. The VSI generates and injects an **equal and opposite compensating current** $i_c(t) = -i_h(t)$ into the PCC.
  - **Result:** The harmonic currents cancel out at the PCC, leaving a clean **sinusoidal source current** $i_s(t) = i_1(t)$. Unlike passive filters, APFs adapt dynamically to changing loads and **cannot cause grid resonance**.
