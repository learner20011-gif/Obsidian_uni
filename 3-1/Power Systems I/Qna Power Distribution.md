# EEE 3111 — Power Distribution (QnA)

**Syllabus:** Calculation of voltage drop and power loss in different DC and AC distribution network configurations.

> **Questions:** [[Q Power Distribution]]

---

### **Distribution Fundamentals, Copper Saving & Comparison of AC/DC Systems**

> [!abstract]- Core Concepts: Distribution Fundamentals, Copper Saving & Comparison of AC/DC Systems
> - **Main Parts:** **Feeder** (connects substation to distribution area; no tappings; sized for current capacity), **Distributor** (consumers tapped off along it; sized for voltage drop $\le \pm 6\%$), **Service Main** (connects distributor to consumer meter).
> - **3-Wire DC Copper Saving:** A 3-wire DC system (with neutral area $= \frac{1}{2}$ outer) requires only **$31.25\%$** ($5/16$) as much copper as a 2-wire DC system for the same power, distance, and losses.
> - **Balancer Set:** Two identical DC shunt machines mechanically coupled in series across outer wires with midpoint connected to neutral; equalizes positive and negative side voltages under unbalanced loads (heavily loaded side acts as generator, lightly loaded side as motor).
> - **Booster:** A series-connected DC/AC generator or transformer inserted in a feeder to compensate for voltage drop.

#### 1. **(p. 18, Q.7 (a) — Odd Semester Exam 2023 (20 Series))** Mention some applications where DC supply is absolutely necessary and explain the function of balancers in 3-wires DC system with necessary diagrams. *(Exact duplicate also on: p. 15, Q.7 (a) (Topic-Wise PYQ, Series 20))*

- **Applications Where DC Supply is Necessary:**
  1. **Electrochemical processes:** Electroplating, electrolysis, and battery charging.
  2. **Variable-speed DC traction & cranes:** Electric trains, trams, and heavy rolling mills.
  3. **Arc lamps, cinema projectors, and DC welding.**
  4. **Data centers, telecom equipment, and HVDC transmission.**
- **Function of Balancers in a 3-Wire DC System:**
  ```
  (+) Outer  ----o---------------- Load I1 (heavy)
                 |   +         |
               [M/G] A (Motor) |--- Neutral (I1 - I2)
                 |=== (Coupled)|
               [M/G] B (Gen)   |
                 |   -         |
  (-) Outer  ----o---------------- Load I2 (light)
  ```
  - Consists of **two identical DC shunt machines** ($A$ and $B$) mechanically coupled on the same shaft and connected in series across the $+V$ and $-V$ outer wires, with their junction connected to the **neutral wire**.
  - **Balanced load ($I_1 = I_2$):** Both machines run lightly as motors with zero neutral current.
  - **Unbalanced load ($I_1 > I_2$):** Voltage on the heavily loaded side drops slightly, so machine $A$ (on the $+V$ side) **acts as a generator** supplying part of $I_1$, while machine $B$ (on the $-V$ side, higher voltage) **acts as a motor** driving $A$. This maintains nearly equal voltages on both sides.

#### 2. **(p. 18, Q.7 (c) — Odd Semester Exam 2023 (20 Series))** Prove that a 3-wire DC distribution system requires only $31.25\%$ as much copper as a 2-wire DC distribution system. *(Exact duplicate also on: p. 15, (c) [Q.7] (Topic-Wise PYQ, Series 20))*

- Compare for **same power $P$**, **same distance $l$**, **same consumer voltage $V$**, and **same line loss $W$**:
  - **2-Wire DC System:**
    - Current $I_1 = \frac{P}{V}$. Let each conductor have cross-section $a_1$ and resistance $R_1 = \frac{\rho l}{a_1}$.
    - Line loss: $W = 2 I_1^2 R_1 = 2 \left(\frac{P}{V}\right)^2 \frac{\rho l}{a_1} \implies a_1 = \frac{2 P^2 \rho l}{W V^2}$.
    - Total copper volume: $V_{\text{Cu},2} = 2 a_1 l$.
  - **3-Wire DC System (balanced, neutral area $= 0.5 a_2$):**
    - Voltage between outers $= 2V$, so outer current $I_2 = \frac{P}{2V} = \frac{I_1}{2}$. Neutral carries zero current.
    - Line loss: $W = 2 I_2^2 R_2 = 2 \left(\frac{P}{2V}\right)^2 \frac{\rho l}{a_2} = \frac{P^2 \rho l}{2 V^2 a_2} \implies a_2 = \frac{P^2 \rho l}{2 W V^2} = \frac{a_1}{4}$.
    - Total copper volume (2 outers + 1 half-size neutral): $V_{\text{Cu},3} = (2 a_2 + 0.5 a_2) l = 2.5 a_2 l = 2.5 \left(\frac{a_1}{4}\right) l = 0.625 a_1 l$.
- **Ratio:**
  $$\frac{V_{\text{Cu},3}}{V_{\text{Cu},2}} = \frac{0.625 a_1 l}{2 a_1 l} = 0.3125 = \mathbf{31.25\%} \quad \text{(Proved)}$$

#### 3. **(p. 19, Q.7 a) — Odd Semester Exam 2021 (EEE 4141))** Discuss the usage areas of DC and AC distribution. Write down short notes on, (i) feeder, (ii) bus bar and (iii) distributor. *(Exact duplicate also on: p. 15, Q.7 a) (Topic-Wise PYQ, Series 17))*

- **Usage Areas:**
  - **AC Distribution:** Standard for residential, commercial, and industrial grids due to easy voltage transformation, simple AC induction motors, and efficient switchgear.
  - **DC Distribution:** Electrolysis, electroplating, DC traction, battery charging, telecom/data centers, and DC microgrids.
- **Short Notes:**
  - **(i) Feeder:** Conductor connecting the substation to the area to be fed; **no tappings** are taken from it, so current is constant throughout. Designed based on **current-carrying capacity**.
  - **(ii) Bus Bar:** Heavy copper/aluminium bar in a substation to which incoming feeders and outgoing distributors/feeders are connected at common voltage.
  - **(iii) Distributor:** Conductor from which **tappings are taken** to supply consumers. Current varies along its length; designed based on **permissible voltage drop** ($\pm 6\%$).

#### 4. **(p. 20, Q.7 c) — Odd Semester Exam 2021 (EEE 4141))** Discuss the function of balances in a 3-wire DC system. Show that a 3-wire system requires only $31.25\%$ as much copper as a 2-wire system *(Exact duplicate also on: p. 16, c) [Q.7] (Topic-Wise PYQ, Series 17))*

→ *See Q.1 (balancer) and Q.2 ($31.25\%$ copper proof) above.*

#### 5. **(p. 21, Q.4 (a) — Odd Semester Exam 2020 (EEE-4141))** Give a comparative study of ac and dc power distribution network. *(Exact duplicate also on: p. 16, Q.4 (a) (Topic-Wise PYQ, Series 16))*

| Feature | AC Distribution | DC Distribution |
|---|---|---|
| **Voltage Transformation** | Easy & cheap via transformers | Complex/expensive (DC-DC converters) |
| **Power Factor & Reactance** | Has $\cos\phi < 1$ and $IX_L$ drop | Unity pf ($\cos\phi = 1$), no $X_L$ or $X_C$ drop |
| **Skin Effect** | Present (higher AC resistance) | Absent (uniform current density) |
| **Switchgear & Protection** | Easy (natural current zero-crossing) | Difficult (no natural zero, arc quenching needed) |
| **Applications** | General utility power grids | Traction, electrolysis, data centers, HVDC |

#### 6. **(p. 23, Q.3 (c) — Odd Semester Exam 2019 (EEE 4141))** What is a booster? Why is it used on a feeder? *(Exact duplicate also on: p. 16, (c) (Topic-Wise PYQ, Series 15))*

- **Booster:** A low-voltage, high-current **DC series generator** (or AC boosting transformer) connected **in series with a feeder** to inject a compensating voltage proportional to the feeder current.
- **Why Used on a Feeder:** Long feeders experience large $IR$ voltage drops during peak load, causing low voltage at the distribution point. A booster raises the feeder voltage at the sending/intermediate end to **compensate for the line drop** without needing thicker conductors.

#### 7. **(p. 23, Q.4 (a) — Odd Semester Exam 2019 (EEE 4141))** What is a 3-wire DC system? What is the function of balancers in 3-wire DC system? Explain with necessary diagram. *(Exact duplicate also on: p. 16, Q.4. (a) (Topic-Wise PYQ, Series 15))*

- **3-Wire DC System:** A DC distribution system using two outer wires ($+V$ and $-V$, total $2V$ between outers) and a grounded middle/neutral wire ($0\text{ V}$). It supplies $V$ to lighting/small loads (outer-to-neutral) and $2V$ to heavy motors (across outers), saving $68.75\%$ copper.
- **Balancer Function & Diagram:** → *See Q.1 above.*

#### 8. **(p. 25, Q.4 (a) — Odd Semester Exam 2018 (EEE 4141))** Define (i) Feeder, (ii) Distributor, and (iii) Service main.

- **(i) Feeder & (ii) Distributor:** → *See Q.3 above.*
- **(iii) Service Main:** A small cable connecting the **distributor** (pole/junction box) to the **consumer's meter/premises**.

#### 9. **(p. 26, Q.5 (a) — Odd Semester Exam 2018 (EEE 4141))** Prove that "There is a great saving of conductor material if we use 3-wire system instead of 2-wire system for dc distribution".

→ *See Q.2 above ($31.25\%$ copper required, i.e., $68.75\%$ saving).*

#### 10. **(p. 26, Q.5 (b) — Odd Semester Exam 2018 (EEE 4141))** In which respects ac distribution calculations differ from dc distribution.

1. **Power Factor:** AC loads have lagging/leading power factors ($\cos\phi$), whereas DC is purely resistive.
2. **Line Reactance ($X$):** AC lines have both resistance $R$ and inductive reactance $X$ ($Z = R + jX$), whereas DC has only $R$.
3. **Phasor/Complex Algebra:** AC voltage drops ($\Delta V = I(R\cos\phi \pm X\sin\phi)$ or $\vec{I}\vec{Z}$) must be added **vectorially**, not algebraically as in DC.
4. **Reference Voltage:** AC load power factors may be referred either to the **receiving-end voltage** or to **respective load-point voltages**.

#### 11. **(p. 28, Q.5 (a) — Odd Semester Exam 2017 (EEE 4141))** Describe (i) Booster in the feeders, (ii) Ground detectors.

- **(i) Booster in Feeders:** → *See Q.6 above.*
- **(ii) Ground Detectors:** Devices installed on ungrounded distribution systems to **detect accidental earth/ground faults** on any line/phase (e.g., two lamps in series across DC lines with midpoint grounded, or three lamps/voltmeters in star with grounded neutral in AC; an earth fault dims/extinguishes the faulted line's lamp and brightens the others).

#### 12. **(p. 28, Q.6 (a) — Odd Semester Exam 2017 (EEE 4141))** Define and classify power distribution system.

- **Definition:** The part of the power system between the distribution substation and the consumer's service entrance (meters).
- **Classification:**
  - **By Current:** AC distribution (primary 11/33 kV, secondary 400/230 V) and DC distribution (2-wire, 3-wire).
  - **By Construction:** Overhead and Underground.
  - **By Connection Scheme:** **Radial** (simple, low reliability), **Ring Main** (closed loop, high reliability), and **Interconnected** (grid/mesh, highest reliability & voltage regulation).

#### 13. **(p. 30, Q.7 (a) — 7th Semester Exam 2016 (EEE 4141))** Define feeder and distributor. What factors should be taken in mind to design feeder and distributor?

- **Definitions:** → *See Q.3 above.*
- **Design Factors:**
  - **Feeder:** Current-carrying capacity (thermal limit / ampacity), Kelvin's law (economic conductor size), and acceptable voltage drop.
  - **Distributor:** Permissible voltage drop at the consumer's terminal (typically $\pm 6\%$ of nominal voltage), load distribution, and future load growth.

#### 14. **(p. 31, Q.1 (part 2) — Class Test-01, EEE 3203)** Show that, a 3-wire dc distribution system requires only $31.25\%$ as much copper as a 2-wire system.

→ *See Q.2 above.*

---

### **DC Distribution Calculations (Concentrated, Uniformly Loaded, Ring Main & Traction)**

> [!abstract]- Core Concepts: DC Distribution Calculations
> - **Uniformly Loaded (current $i$ A/m, resistance $r$ $\Omega$/m, length $l$ m):**
>   - **Fed at one end:** Total drop $V_d = \frac{1}{2} i r l^2 = I_{\text{total}} \left(\frac{r l}{2}\right)$; Power loss $P = \frac{1}{3} i^2 r l^3$.
>   - **Fed at both ends (equal voltages):** Min voltage at midpoint ($l/2$); Max drop $V_d = \frac{1}{8} i r l^2$; Power loss $P = \frac{1}{12} i^2 r l^3$.
> - **Both-End Fed (Unequal Voltages $V_A \ne V_B$):** Use KVL around the loop ($\sum I_k R_k = V_A - V_B$) to find feeding current $I_A$; the **point of minimum potential** is where current changes direction (receives current from both ends).
> - **Ring Main:** Apply $\sum I_k R_k = 0$ around the closed loop to find section currents, then compute node voltages. For an **interconnector**, use **Thevenin's theorem** across the two nodes.

#### 15. **(p. 15, Q.8 a) — Topic-Wise PYQ, Series 21)** Show that the voltage drop in a uniformly loaded distributor fed from one end is the same as the voltage drop produced if the total load were concentrated at the midpoint of the distributor.

- Consider a distributor of length $l$, resistance $r\ \Omega/\text{m}$ (go & return), uniformly loaded with $i\text{ A/m}$, fed from one end $A$.
- At distance $x$ from $A$, current is $I_x = i(l - x)$.
- Voltage drop over elemental length $dx$: $dV = I_x (r\,dx) = i r (l - x)\,dx$.
- Total voltage drop over length $l$:
  $$V_d = \int_0^l i r (l - x)\,dx = i r \left[lx - \frac{x^2}{2}\right]_0^l = \frac{1}{2} i r l^2 = (i l) \cdot \left(\frac{r l}{2}\right) = I_{\text{total}} \cdot R_{l/2}$$
- Since $I_{\text{total}} = i l$ and $R_{l/2} = \frac{r l}{2}$ is the resistance up to the midpoint, this equals the drop if the total load were **concentrated at the midpoint**. *(Proved)*

#### 16. **(p. 15, Q.8 c) — Topic-Wise PYQ, Series 21)** A DC ring main ABCDA is fed from point A from a $250\text{ V}$ supply and the resistance (including both lead and return) of various section are as follows: $AB = 0.02\ \Omega$; $BC = 0.018\ \Omega$; $CD = 0.025\ \Omega$ and $DA = 0.02\ \Omega$. The main supplies loads of $150\text{ A}$ at B; $300\text{ A}$ at C and $250\text{ A}$ at D. Determine the voltage at each load point. If the points A and C are lined through an interconnector of resistance $0.02\ \Omega$, determine the new voltage at each load point.

- **Case 1: Without Interconnector**
  - Let $I_{AB} = x$. By KCL at each node: $I_{BC} = x - 150$, $I_{CD} = x - 450$, $I_{DA} = x - 700$.
  - By KVL around loop ABCDA ($\sum I R = 0$):
    $$0.02 x + 0.018(x - 150) + 0.025(x - 450) + 0.02(x - 700) = 0$$
    $$(0.02 + 0.018 + 0.025 + 0.02)x - (2.7 + 11.25 + 14.0) = 0 \implies 0.083 x = 27.95 \implies x = 336.75\text{ A}$$
  - Section currents: $I_{AB} = 336.75\text{ A}$, $I_{BC} = 336.75 - 150 = 186.75\text{ A}$, $I_{CD} = 336.75 - 450 = -113.25\text{ A}$.
  - **Voltages:**
    - $V_B = 250 - 336.75(0.02) = 250 - 6.735 = \mathbf{243.27\text{ V}}$
    - $V_C = 243.265 - 186.75(0.018) = 243.265 - 3.361 = \mathbf{239.90\text{ V}}$
    - $V_D = 239.904 - (-113.25)(0.025) = 239.904 + 2.831 = \mathbf{242.74\text{ V}}$
- **Case 2: With Interconnector AC ($R_{AC} = 0.02\ \Omega$)**
  - Using Thevenin's theorem between A and C:
    $$V_{\text{th}} = V_A - V_C = 250 - 239.904 = 10.096\text{ V}$$
    $$R_{\text{th}} = R_{ABC} \parallel R_{ADC} = (0.02 + 0.018) \parallel (0.025 + 0.02) = 0.038 \parallel 0.045 = \frac{0.038 \times 0.045}{0.038 + 0.045} = 0.02060\ \Omega$$
  - Interconnector current: $I_{AC} = \frac{V_{\text{th}}}{R_{\text{th}} + R_{AC}} = \frac{10.096}{0.02060 + 0.02} = \frac{10.096}{0.04060} = 248.67\text{ A}$ (from A to C).
  - **New Voltages:**
    - $V_C' = V_A - I_{AC} R_{AC} = 250 - 248.67(0.02) = 250 - 4.973 = \mathbf{245.03\text{ V}}$
    - In branch ABC: $I_{AB}'(0.02) + (I_{AB}' - 150)(0.018) = 250 - 245.027 = 4.973 \implies 0.038 I_{AB}' = 4.973 + 2.7 = 7.673 \implies I_{AB}' = 201.93\text{ A} \implies V_B' = 250 - 201.93(0.02) = \mathbf{245.96\text{ V}}$
    - In branch ADC: $I_{AD}'(0.02) + (I_{AD}' - 250)(0.025) = 250 - 245.027 = 4.973 \implies 0.045 I_{AD}' = 4.973 + 6.25 = 11.223 \implies I_{AD}' = 249.40\text{ A} \implies V_D' = 250 - 249.40(0.02) = \mathbf{245.01\text{ V}}$

#### 17. **(p. 18, Q.7 (b) — Odd Semester Exam 2023 (20 Series))** Differentiate between concentrated loading and uniform loading. Show that, the expression for the power loss in a uniformly loaded distribution fed at both ends with equal voltages is $P = i^2 r l^3 / 12$ *(Exact duplicate also on: p. 15, (b) [Q.7] (Topic-Wise PYQ, Series 20))*

- **Concentrated vs. Uniform Loading:**
  - *Concentrated loading:* Loads are tapped at discrete points along the distributor; current changes in steps.
  - *Uniform loading:* Load is distributed continuously at a constant current per unit length ($i\text{ A/m}$); current varies linearly.
- **Proof of $P = \frac{i^2 r l^3}{12}$:**
  - Since both ends are at equal voltage, minimum voltage occurs at the **midpoint ($l/2$)**. Each half of length $l/2$ acts like a one-end-fed distributor of length $l/2$.
  - For one half, at distance $x$ from the midpoint ($0 \le x \le l/2$), current is $I_x = i x$.
  - Power loss in one half: $P_{\text{half}} = \int_0^{l/2} I_x^2 r\,dx = \int_0^{l/2} i^2 r x^2\,dx = \frac{i^2 r}{3}\left(\frac{l}{2}\right)^3 = \frac{i^2 r l^3}{24}$.
  - Total power loss in both halves: $P = 2 P_{\text{half}} = \mathbf{\frac{i^2 r l^3}{12}}$. *(Proved)*

#### 18. **(p. 20, Q.7 b) — Odd Semester Exam 2021 (EEE 4141))** **[figure Involved]** A d.c. 2-wire distributor AB is $500\text{ m}$ long and is fed at both ends at $240\text{ V}$. The distributor is loaded as shown in given figure. The resistance of the distributor (go and return) is $0.01\ \Omega$ per meter. Calculate (i) the point of minimum voltage and (ii) the value of this voltage. *(Exact duplicate also on: p. 15–16, b) [Q.7] (Topic-Wise PYQ, Series 17))*

![[attachments/fig_p15_q7_b.png]]

- **From Figure:** $V_A = V_B = 240\text{ V}$, $r = 0.01\ \Omega/\text{m}$. Sections: $AC = 100\text{ m}$ ($100\text{ A}$ at C), $CD = 150\text{ m}$ ($60\text{ A}$ at D), $DE = 50\text{ m}$, $EB = 200\text{ m}$ (uniformly loaded $1\text{ A/m}$, total $200\text{ A}$).
- **Find $I_A$ (KVL from A to B = 0, since $V_A = V_B$):**
  $$I_A(100)(0.01) + (I_A - 100)(150)(0.01) + (I_A - 160)(50)(0.01) + \int_0^{200} (I_A - 160 - x)(0.01)\,dx = 0$$
  Evaluating the uniform-load integral: $0.01\left[(I_A - 160)x - \frac{x^2}{2}\right]_0^{200} = 2.0(I_A - 160) - 200$:
  $$1.0 I_A + 1.5(I_A - 100) + 0.5(I_A - 160) + 2.0(I_A - 160) - 200 = 0$$
  $$(1.0 + 1.5 + 0.5 + 2.0) I_A = 150 + 80 + 320 + 200 \implies 5.0 I_A = 750 \implies I_A = 150\text{ A}, \quad I_B = 360 - 150 = 210\text{ A}$$
- **Section Currents:** $I_{AC} = 150\text{ A}$, $I_{CD} = 50\text{ A}$, $I_{DE} = 50 - 60 = -10\text{ A}$ (current flows from E to D!).
- **(i) Point of Minimum Voltage:** **Point D** ($250\text{ m}$ from A), since current enters D from both sides.
- **(ii) Minimum Voltage:**
  $$V_D = 240 - [150(1.0) + 50(1.5)] = 240 - 225 = \mathbf{15.0\text{ V}}$$
  *(Note: With the printed $r = 0.01\ \Omega/\text{m}$, total drop is $225\text{ V}$ leaving $15\text{ V}$; if $r = 0.001\ \Omega/\text{m}$ was intended, drop is $22.5\text{ V}$ and $V_{\min} = 217.5\text{ V}$.)*

#### 19. **(p. 22, Q.4 (c) — Odd Semester Exam 2020 (EEE-4141))** An electric train runs between two sub-stations $6\text{ Km}$ apart maintained at voltage $600\text{ V}$ and $590\text{ V}$ respectively and draws a constant current of $300\text{ A}$ while in motion. The track resistance of go and return path is $0.04\ \Omega/\text{Km}$. Calculate: (i) The point along the track where minimum potential occurs. (ii) The current supplied by the two sub-stations when the train is at the point of minimum potential. *(Exact duplicate also on: p. 16, (c) [Q.4] (Topic-Wise PYQ, Series 16))*

- **Given:** $L = 6\text{ km}$, $V_A = 600\text{ V}$, $V_B = 590\text{ V}$, $I = 300\text{ A}$, $r = 0.04\ \Omega/\text{km}$.
- **(i) Point of Minimum Potential ($x$ km from A):**
  - KVL from A to B gives $I_A r x - (I - I_A) r (L - x) = V_A - V_B \implies I_A r L - I r(L - x) = V_A - V_B \implies I_A = \frac{V_A - V_B}{r L} + \frac{I(L - x)}{L}$.
  - Voltage at train:
    $$V_T(x) = V_A - I_A r x = V_A - \left(\frac{V_A - V_B}{L}\right)x - \frac{I r}{L}(L x - x^2)$$
  - Differentiating w.r.t. $x$ and setting $\frac{dV_T}{dx} = 0$:
    $$\frac{dV_T}{dx} = -\frac{V_A - V_B}{L} - \frac{I r}{L}(L - 2x) = 0 \implies 2 I r x = I r L + (V_A - V_B)$$
    $$x = \frac{L}{2} + \frac{V_A - V_B}{2 I r} = \frac{6}{2} + \frac{600 - 590}{2 \times 300 \times 0.04} = 3 + \frac{10}{24} = 3 + 0.4167 = \mathbf{3.417\text{ km from A}}$$
- **(ii) Currents Supplied at Minimum Potential:**
  $$I_A = \frac{10}{0.04 \times 6} + 300\left(\frac{6 - 3.4167}{6}\right) = \frac{10}{0.24} + 300\left(\frac{2.5833}{6}\right) = 41.67 + 129.17 = \mathbf{170.83\text{ A}}$$
  $$I_B = 300 - 170.83 = \mathbf{129.17\text{ A}}$$

#### 20. **(p. 23, Q.4 (b) — Odd Semester Exam 2019 (EEE 4141))** Prove that power loss in a uniformly loaded DC distributor fed at both ends with equal voltages is $P = \frac{i^2 r l^3}{12}$; where the symbols have their usual meanings. *(Exact duplicate also on: p. 16, (b) [Q.4] (Topic-Wise PYQ, Series 15))*

→ *See Q.17 (second part) above.*

#### 21. **(p. 24, Q.4 (c) — Odd Semester Exam 2019 (EEE 4141))** **[figure Involved]** A 2-wire DC distributor AB is $300\text{ m}$ long. It is fed at point A. The various loads and their positions are given below: *(Exact duplicate also on: p. 16, (c) [Q.4] (Topic-Wise PYQ, Series 15))*

| At point | Distance from A in m | Concentrated load in A |
|----------|----------------------|------------------------|
| C | 40 | 30 |
| D | 100 | 40 |
| E | 150 | 100 |
| F | 250 | 50 |

If the maximum permissible voltage drop is not to exceed $10\text{ V}$, find the cross sectional area of the distributor. Take $\rho = 1.78 \times 10^{-8}\ \Omega\text{m}$.

![[attachments/fig_p16_q4_c.png]]

- **Sum of Current-Distance Moments:**
  $$\sum (I_k \cdot d_k) = (30 \times 40) + (40 \times 100) + (100 \times 150) + (50 \times 250) = 1200 + 4000 + 15000 + 12500 = 32,700\text{ A}\cdot\text{m}$$
- **Cross-Sectional Area ($A$):**
  - For a 2-wire distributor (go and return resistance per meter $r = \frac{2\rho}{A}$), total voltage drop at the far end is $V_d = r \sum (I_k d_k)$:
    $$V_d = \frac{2 \rho}{A} \sum (I_k d_k) \le 10\text{ V}$$
    $$A = \frac{2 \times 1.78 \times 10^{-8} \times 32700}{10} = \mathbf{1.164 \times 10^{-4}\text{ m}^2} = \mathbf{1.164\text{ cm}^2} \text{ (or } 116.4\text{ mm}^2\text{)}$$

#### 22. **(p. 25, Q.4 (b) — Odd Semester Exam 2018 (EEE 4141))** Derive an expression for the voltage drop for a uniformly loaded distributor fed at both ends with equal voltages.

- Let length $= l$, loading $= i\text{ A/m}$, resistance $= r\ \Omega/\text{m}$ (go & return), and $V_A = V_B$.
- By symmetry, each end supplies half the total load ($I_A = I_B = \frac{il}{2}$) and the **minimum voltage occurs at the midpoint ($x = l/2$)**.
- At distance $x$ from end A ($0 \le x \le l/2$), current is $I(x) = \frac{il}{2} - ix$.
- Maximum voltage drop (at midpoint):
  $$V_d = \int_0^{l/2} \left(\frac{il}{2} - ix\right) r\,dx = i r \left[\frac{lx}{2} - \frac{x^2}{2}\right]_0^{l/2} = i r \left(\frac{l^2}{4} - \frac{l^2}{8}\right) = \mathbf{\frac{1}{8} i r l^2}$$

#### 23. **(p. 25, Q.4 (c) — Odd Semester Exam 2018 (EEE 4141))** A dc ring main ABCDA is fed from point A from $250\text{ V}$ supply and the resistance (including both lead and return) of various sections are as follows: $AB = 0.02\Omega$; $BC = 0.018\Omega$; $CD = 0.025\Omega$; and $DA = 0.02\Omega$. The main supplies loads of $150\text{ A}$ at B; $300\text{ A}$ at C and $250\text{ A}$ at D. Determine the voltage at each load point. If the points A and C are linked through an interconnector of resistance $0.02\ \Omega$, determine the new voltage at each load point.

→ *Exact duplicate of Q.16 above — see answer to Q.16.*

#### 24. **(p. 28, Q.5 (b) — Odd Semester Exam 2017 (EEE 4141))** Show that the power loss in uniformly loaded distributor fed at one end can be given by $P = i^2 r l^3 / 3$, where the symbols have their usual meanings.

- At distance $x$ from the far (open) end ($0 \le x \le l$), current is $I_x = i x$.
- Elemental power loss in $dx$: $dP = I_x^2 (r\,dx) = i^2 r x^2\,dx$.
- Total power loss:
  $$P = \int_0^l i^2 r x^2\,dx = i^2 r \left[\frac{x^3}{3}\right]_0^l = \mathbf{\frac{i^2 r l^3}{3}} \quad \text{(Proved)}$$

#### 25. **(p. 28, Q.5 (c) — Odd Semester Exam 2017 (EEE 4141))** A 2-wire dc distributor AB is fed from both ends. At feeding point A, the voltage is maintained at $230\text{ V}$ and at B $235\text{ V}$. The total length of the distributor is $200\text{ m}$ and loads are tapped of as under.
- $25\text{ A}$ at $50\text{ m}$ from A
- $30\text{ A}$ at $100\text{ m}$ from A
- $50\text{ A}$ at $75\text{ m}$ from A
- $40\text{ A}$ at $50\text{ m}$ from B
The resistance/Km of one conductor is $0.40\text{ ohm}$. Calculate: (i) Currents in various sections of the distributor. (ii) Minimum voltage and the point at which it occurs.

- **Given:** $V_A = 230\text{ V}$, $V_B = 235\text{ V}$, $L = 200\text{ m}$, go-and-return resistance $r = 2 \times 0.40 = 0.80\ \Omega/\text{km} = 0.0008\ \Omega/\text{m}$.
- **Load Positions from A:** C ($50\text{ m}, 25\text{ A}$), D ($75\text{ m}, 50\text{ A}$), E ($100\text{ m}, 30\text{ A}$), F ($150\text{ m}, 40\text{ A}$).
- **KVL from A to B:**
  $$[50 I_A + 25(I_A - 25) + 25(I_A - 75) + 50(I_A - 105) + 50(I_A - 145)] \times 0.0008 = 230 - 235 = -5$$
  $$(50 + 25 + 25 + 50 + 50) I_A - (625 + 1875 + 5250 + 7250) = \frac{-5}{0.0008} = -6250$$
  $$200 I_A - 15000 = -6250 \implies 200 I_A = 8750 \implies I_A = 43.75\text{ A}$$
- **(i) Currents in Sections:**
  - $I_{AC} = \mathbf{43.75\text{ A}}$ (A to C)
  - $I_{CD} = 43.75 - 25 = \mathbf{18.75\text{ A}}$ (C to D)
  - $I_{DE} = 18.75 - 50 = -31.25\text{ A} \implies \mathbf{31.25\text{ A}}$ (E to D)
  - $I_{EF} = -31.25 - 30 = -61.25\text{ A} \implies \mathbf{61.25\text{ A}}$ (F to E)
  - $I_{FB} = -61.25 - 40 = -101.25\text{ A} \implies \mathbf{101.25\text{ A}}$ (B to F)
- **(ii) Minimum Voltage & Point:**
  - Occurs at **point D ($75\text{ m}$ from A)**, where current enters from both sides.
  - $V_{\min} = V_D = 230 - (43.75 \times 50 + 18.75 \times 25) \times 0.0008 = 230 - (2187.5 + 468.75) \times 0.0008 = 230 - 2.125 = \mathbf{227.875\text{ V}}$.

#### 26. **(p. 30, Q.7 (c) — 7th Semester Exam 2016 (EEE 4141))** A dc ringmain ABCDA is fed from point A at $250\text{ V}$ supply and the resistances (including both lead and return) of various sections are as follows: $AB = 0.02\ \Omega$, $BC = 0.018\ \Omega$, $CD = 0.025\ \Omega$, and $DA = 0.02\ \Omega$. The main supplies loads of $150\text{ A}$ at B; $300\text{ A}$ at C, and $250\text{ A}$ at D. Determine the voltage at point C. If the points A and C are linked through an interconnector of resistance $0.02\ \Omega$, determine the new voltage at point C.

→ *Same data as Q.16 above — $V_C = \mathbf{239.90\text{ V}}$ (without interconnector) and $V_C' = \mathbf{245.03\text{ V}}$ (with interconnector). See Q.16 for full steps.*

#### 27. **(p. 31, Q.2 — Class Test-01, EEE 3203)** An electric train runs between two sub-stations $6\text{ km}$ apart maintained at voltages $600\text{ V}$ and $590\text{ V}$ respectively and draws a constant current of $390\text{ A}$ while in motion. The track resistance of go and return path is $0.04\ \Omega/\text{km}$. Calculate (a) the point along the track where minimum potential occurs, (b) the current supplied by the two sub-stations when the train is at the point of minimum potential.

- **Given:** $L = 6\text{ km}$, $V_A = 600\text{ V}$, $V_B = 590\text{ V}$, $I = 390\text{ A}$, $r = 0.04\ \Omega/\text{km}$.
- **(a) Point of Minimum Potential:**
  $$x = \frac{L}{2} + \frac{V_A - V_B}{2 I r} = 3 + \frac{10}{2 \times 390 \times 0.04} = 3 + \frac{10}{31.2} = 3 + 0.3205 = \mathbf{3.321\text{ km from A}}$$
- **(b) Substation Currents:**
  $$I_A = \frac{V_A - V_B}{r L} + I\left(\frac{L - x}{L}\right) = \frac{10}{0.04 \times 6} + 390\left(\frac{6 - 3.3205}{6}\right) = \frac{10}{0.24} + 390\left(\frac{2.6795}{6}\right) = 41.67 + 174.17 = \mathbf{215.83\text{ A}}$$
  $$I_B = 390 - 215.83 = \mathbf{174.17\text{ A}}$$

---

### **AC Distribution Calculations & Ground Detectors**

> [!abstract]- Core Concepts: AC Distribution Calculations & Ground Detectors
> - **AC Voltage Drop (Complex Form):** $\Delta \vec{V} = \sum \vec{I}_k \vec{Z}_k$, where $\vec{Z}_k = R_k + jX_k$.
> - **Reference Angle:**
>   - *Referred to receiving-end voltage $\vec{V}_B = V_B \angle 0^\circ$:* $\vec{I}_1 = I_1(\cos\phi_1 - j\sin\phi_1)$, $\vec{I}_2 = I_2(\cos\phi_2 - j\sin\phi_2)$.
>   - *Referred to respective load voltages:* First find $\vec{V}_M = \vec{V}_B + \vec{I}_B \vec{Z}_{MB} = V_M \angle \alpha$, then shift $\vec{I}_M$ to angle $(\alpha - \phi_M)$ before computing $\vec{V}_A = \vec{V}_M + (\vec{I}_B + \vec{I}_M)\vec{Z}_{AM}$.
> - **Open Neutral in 3-Phase 4-Wire:** Disconnecting neutral puts single-phase loads across line-to-line voltage ($400\text{ V}$) in series, causing overvoltage on the lower-wattage (higher-resistance) load.

#### 28. **(p. 18, Q.8 (a) — Odd Semester Exam 2023 (20 Series))** Define ground detectors. In a 3-phase, 4-wire, $400/230\text{ V}$ system, a lamp of $100\text{ watts}$ is connected to one phase and neutral, and a lamp of $150\text{ watts}$ is connected to the second phase and neutral. If the neutral wire is disconnected accidentally, find the voltage across each lamp. *(Exact duplicate also on: p. 15, Q.8 (a) (Topic-Wise PYQ, Series 20))*

- **Ground Detectors:** → *See Q.11 (ii) above.*
- **Numerical:**
  - Lamp resistances (rated at $230\text{ V}$):
    $$R_1 = \frac{230^2}{100} = 529.0\ \Omega, \qquad R_2 = \frac{230^2}{150} = 352.67\ \Omega$$
  - When the neutral disconnects, both lamps are in **series across the line-to-line voltage $V_L = 400\text{ V}$**:
    $$V_{100\text{W}} = 400 \times \frac{R_1}{R_1 + R_2} = 400 \times \frac{529}{529 + 352.67} = \mathbf{240.0\text{ V}}$$
    $$V_{150\text{W}} = 400 \times \frac{R_2}{R_1 + R_2} = 400 \times \frac{352.67}{881.67} = \mathbf{160.0\text{ V}}$$

#### 29. **(p. 22, Q.7 (c) — Odd Semester Exam 2020 (EEE-4141))** A single-phase ac distributor AB $300\text{ m}$ long is fed from end A and is loaded as under (i) $100\text{ A}$ at $0.707\text{ pf}$ lagging $200\text{ m}$ from point A. (ii) $200\text{ A}$ at $0.8\text{ pf}$ lagging $300\text{ m}$ from point A. The load resistance and reactance of the distributor is $0.2\ \Omega$ and $0.1\ \Omega$ per Km. Calculate the total voltage drop in the distributor. The load power factor refers to the voltage at the far end. *(Exact duplicate also on: p. 16, (c) [2nd] (Topic-Wise PYQ, Series 16))*

- **Impedances:**
  - Section AC ($200\text{ m} = 0.2\text{ km}$): $Z_{AC} = 0.2(0.2 + j0.1) = 0.04 + j0.02\ \Omega$.
  - Section CB ($100\text{ m} = 0.1\text{ km}$): $Z_{CB} = 0.1(0.2 + j0.1) = 0.02 + j0.01\ \Omega$.
- **Currents (referred to $\vec{V}_B \angle 0^\circ$):**
  - $\vec{I}_1 = 100(0.707 - j0.707) = 70.7 - j70.7\text{ A}$
  - $\vec{I}_2 = 200(0.8 - j0.6) = 160 - j120\text{ A}$
  - $\vec{I}_{AC} = \vec{I}_1 + \vec{I}_2 = 230.7 - j190.7\text{ A}$
- **Total Voltage Drop:**
  $$\Delta \vec{V} = \vec{I}_{AC} Z_{AC} + \vec{I}_2 Z_{CB} = (230.7 - j190.7)(0.04 + j0.02) + (160 - j120)(0.02 + j0.01)$$
  - $\vec{I}_{AC} Z_{AC} = (9.228 + 3.814) + j(4.614 - 7.628) = 13.042 - j3.014\text{ V}$
  - $\vec{I}_2 Z_{CB} = (3.20 + 1.20) + j(1.60 - 2.40) = 4.40 - j0.80\text{ V}$
  $$\Delta \vec{V} = (13.042 - j3.014) + (4.40 - j0.80) = 17.442 - j3.814\text{ V}$$
  $$|\Delta \vec{V}| = \sqrt{17.442^2 + (-3.814)^2} = \sqrt{304.22 + 14.55} = \mathbf{17.85\text{ V}} \quad (\text{approximate in-phase drop } = 17.44\text{ V})$$

#### 30. **(p. 24, Q.5 (c) — Odd Semester Exam 2019 (EEE 4141))** A single phase AC distributor $1\text{ Km}$ long has resistance and reactance per conductor of $0.1\ \Omega$ and $0.15\ \Omega$ respectively. At the far end, the voltage $V_B = 200\text{ V}$ and the current is $100\text{ A}$ at a pf of $0.8$ lagging. At the mid-point M of the distributor, a current of $100\text{ A}$ is tapped at a pf of $0.6$ lagging with reference to the voltage $V_M$ at the mid-point. Calculate (i) voltage at mid-point (ii) sending end voltage $V_A$ (iii) Phase angle between $V_A$ and $V_B$. *(Exact duplicate also on: p. 16, (c) [3rd] (Topic-Wise PYQ, Series 15))*

- **Loop Impedance (go + return = 2 conductors):**
  - Total $Z = 2(0.1 + j0.15) = 0.2 + j0.3\ \Omega$. Each half ($0.5\text{ km}$): $Z_{AM} = Z_{MB} = 0.1 + j0.15\ \Omega$.
- **(i) Voltage at Mid-Point ($V_M$):**
  - $\vec{V}_B = 200\angle 0^\circ\text{ V}$, $\vec{I}_B = 100(0.8 - j0.6) = 80 - j60\text{ A}$.
  - $\vec{I}_B Z_{MB} = (80 - j60)(0.1 + j0.15) = (8 + 9) + j(12 - 6) = 17 + j6\text{ V}$.
  - $\vec{V}_M = \vec{V}_B + \vec{I}_B Z_{MB} = 200 + (17 + j6) = 217 + j6 = \sqrt{217^2 + 6^2}\angle\tan^{-1}(6/217) = \mathbf{217.08\angle 1.58^\circ\text{ V}}$.
- **(ii) Sending End Voltage ($V_A$):**
  - $\vec{I}_M$ lags $\vec{V}_M$ by $\cos^{-1}(0.6) = 53.13^\circ$, so its angle w.r.t. $\vec{V}_B$ is $1.58^\circ - 53.13^\circ = -51.55^\circ$:
    $$\vec{I}_M = 100\angle{-51.55^\circ} = 100(\cos 51.55^\circ - j\sin 51.55^\circ) = 62.18 - j78.32\text{ A}$$
  - $\vec{I}_{AM} = \vec{I}_B + \vec{I}_M = (80 - j60) + (62.18 - j78.32) = 142.18 - j138.32\text{ A}$.
  - $\vec{I}_{AM} Z_{AM} = (142.18 - j138.32)(0.1 + j0.15) = (14.218 + 20.748) + j(21.327 - 13.832) = 34.97 + j7.50\text{ V}$.
  - $\vec{V}_A = \vec{V}_M + \vec{I}_{AM} Z_{AM} = (217 + j6) + (34.97 + j7.50) = 251.97 + j13.50 = \mathbf{252.33\angle 3.07^\circ\text{ V}}$.
- **(iii) Phase Angle between $V_A$ and $V_B$:** $\mathbf{3.07^\circ}$.

#### 31. **(p. 28, Q.6 (b) — Odd Semester Exam 2017 (EEE 4141))** Draw the phasor diagram for AC distribution when (i) Power factors referred to receiving end voltage. (ii) Power factors referred to respective load voltages.

- **(i) Power Factors Referred to Receiving-End Voltage ($\vec{V}_B$):**
  - $\vec{V}_B$ is taken on the horizontal reference axis. Both $\vec{I}_B$ and $\vec{I}_M$ lag $\vec{V}_B$ by $\phi_B$ and $\phi_M$ respectively.
  - $\vec{V}_M = \vec{V}_B + \vec{I}_B R_{MB} + j\vec{I}_B X_{MB}$; $\vec{V}_A = \vec{V}_M + \vec{I}_{AM} R_{AM} + j\vec{I}_{AM} X_{AM}$.
- **(ii) Power Factors Referred to Respective Load Voltages ($\vec{V}_B, \vec{V}_M$):**
  - $\vec{I}_B$ lags $\vec{V}_B$ by $\phi_B$, giving $\vec{V}_M$ at angle $\alpha$ ahead of $\vec{V}_B$.
  - $\vec{I}_M$ lags $\vec{V}_M$ (not $\vec{V}_B$) by $\phi_M$, so $\vec{I}_M$ is at angle $(\alpha - \phi_M)$ w.r.t. $\vec{V}_B$.

#### 32. **(p. 28, Q.6 (c) — Odd Semester Exam 2017 (EEE 4141))** A single phase distributor $2\text{ Km}$ long supplies a load of $120\text{ A}$ at $0.8\text{ pf}$ lagging at its far end and a load of $80\text{ A}$ at $0.9\text{ pf}$ lagging at its mid-point. Both power factors are referred to the voltage at the far end. The resistance and reactance per Km (go and return) are $0.05\text{ ohm}$ and $0.10\text{ ohm}$ respectively. If the voltage at the far end is maintained at $230\text{ V}$, calculate (i) voltage at the sending end, (ii) phase angle between voltages at the two ends.

- **Impedances (each half = $1\text{ km}$):** $Z_{AM} = Z_{MB} = 0.05 + j0.10\ \Omega$.
- **Currents (referred to $\vec{V}_B = 230\angle 0^\circ\text{ V}$):**
  - $\vec{I}_B = 120(0.8 - j0.6) = 96 - j72\text{ A}$
  - $\sin\phi_M = \sqrt{1 - 0.9^2} = 0.4359 \implies \vec{I}_M = 80(0.9 - j0.4359) = 72 - j34.87\text{ A}$
  - $\vec{I}_{AM} = \vec{I}_B + \vec{I}_M = (96 - j72) + (72 - j34.87) = 168 - j106.87\text{ A}$
- **(i) Sending End Voltage ($V_A$):**
  $$\vec{V}_A = \vec{V}_B + \vec{I}_B Z_{MB} + \vec{I}_{AM} Z_{AM} = 230 + (96 - j72)(0.05 + j0.10) + (168 - j106.87)(0.05 + j0.10)$$
  - $\vec{I}_B Z_{MB} = (4.8 + 7.2) + j(9.6 - 3.6) = 12.0 + j6.0\text{ V}$
  - $\vec{I}_{AM} Z_{AM} = (8.40 + 10.687) + j(16.80 - 5.343) = 19.087 + j11.457\text{ V}$
  $$\vec{V}_A = 230 + (12.0 + j6.0) + (19.087 + j11.457) = 261.09 + j17.46 = \mathbf{261.67\angle 3.83^\circ\text{ V}}$$
- **(ii) Phase Angle between $V_A$ and $V_B$:** $\mathbf{3.83^\circ}$.
