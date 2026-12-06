# EEE 3111 — Mechanical Design and Characteristics of Overhead Transmission Lines (QnA)

**Syllabus:** Types of insulators and their coordination, Electric stress string efficiency, Insulator testing, Corona formation, Calculation of the potential gradient, Disruptive, and visual critical voltage, Corona power loss, Factors affecting corona loss, Sag and tensions, Effect of temperature change, Catenary and parabolic methods, Effect of ice and wind, Effect of sag and tension on line design.

> **Questions:** [[Q Mechanical Design and Characteristics of Overhead Transmission Lines]]

---

### **Insulators, String Efficiency & Insulator Testing**

> [!abstract]- Core Concepts: Insulators, String Efficiency & Insulator Testing
> - **Common Insulator Types:** Pin-type (up to $33\text{ kV}$), Suspension-type ($> 33\text{ kV}$, modular discs), Strain-type (dead-ends, sharp turns, river crossings), Shackle/Spool (low-voltage distribution).
> - **Potential Distribution Across Suspension String:**
>   Due to shunt capacitance $C_1$ (pin-to-earth) alongside self-capacitance $C$, let $K = C_1 / C$. The disc nearest the conductor carries the **highest voltage**:
>   $$V_2 = V_1(1 + K), \qquad V_3 = V_1(1 + 3K + K^2), \qquad V_4 = V_1(1 + 6K + 5K^2 + K^3)$$
> - **String Efficiency ($\eta$):**
>   $$\eta = \frac{\text{Total voltage across string } (V)}{n \times \text{Voltage across disc nearest conductor } (V_n)} \times 100\%$$
> - **Methods to Improve String Efficiency:** (1) Longer cross-arms (reduces $K$), (2) Grading of insulators (larger $C$ near conductor), (3) **Guard ring / static shield** (introduces line-to-pin capacitance to cancel earth leakage current).
> - **Insulator Failure:** **Flashover** (arc through air over insulator surface; non-destructive if cleared) vs. **Puncture** (breakdown through solid porcelain/glass; permanently destroys unit).

#### 1. (p. 11–12, Q.5 a) — Topic-Wise PYQ, Series 21) Define flashover and puncture on insulator. Briefly explain the following testing procedure on insulator- (i) Impulse withstand test (ii) Puncture test (iii) 50 % dry impulse flashover test.

- **Flashover:** An electrical discharge (arc) through the surrounding air across the external surface of the insulator between the line conductor and the earthed pin/cross-arm. It does not permanently damage the insulator if the fault is cleared quickly.
- **Puncture:** Dielectric breakdown directly through the solid insulating body (porcelain/glass) from the conductor/cap to the earthed pin. It permanently destroys the insulator.
- **Testing Procedures:**
  - **(i) Impulse Withstand Test:** A standard lightning impulse wave ($1.2/50\ \mu\text{s}$) of specified peak voltage is applied to the dry insulator (typically 15 positive and 15 negative impulses). The insulator passes if no puncture occurs and no more than 2 flashovers occur.
  - **(ii) Puncture Test:** The insulator is immersed in insulating oil to prevent external flashover, and a high power-frequency ($50\text{ Hz}$) or impulse voltage is raised until puncture occurs (or held at $\ge 1.3\times$ dry flashover voltage). The insulator must not puncture below the specified minimum puncture voltage.
  - **(iii) 50% Dry Impulse Flashover Test:** A $1.2/50\ \mu\text{s}$ impulse voltage is applied to a dry, clean insulator. The peak voltage is adjusted until **50% of the applied impulses cause flashover** (critical impulse flashover voltage, CFO).

#### 2. (p. 12, b) [Q.5] — Topic-Wise PYQ, Series 21) Define string efficiency. Expalin the method for improving string efficiency.

- **String Efficiency ($\eta$):** The ratio of the total voltage across a string of $n$ suspension discs to $n$ times the voltage across the disc nearest to the conductor:
  $$\eta = \frac{V}{n \, V_n} \times 100\%$$
- **Methods for Improving String Efficiency:**
  1. **Using Longer Cross-Arms:** Increases the distance between insulator pins and the earthed tower, reducing shunt capacitance $C_1$ and thus reducing $K = C_1/C$ (practically limited by tower cost/mechanical strength).
  2. **Grading of Insulators:** Units of different capacities are selected so that capacitance increases toward the conductor ($C_n > \dots > C_2 > C_1$), making $I \approx \omega C_k V_k$ yield equal $V_k$ across all discs.
  3. **Using a Guard Ring (Static Shield):** A metal ring connected to the line conductor surrounds the bottom disc. It introduces capacitance $C_1'$ between the line and metal pins, supplying charging current that cancels the earth-leakage current through $C_1$, equalizing disc voltages.

#### 3. (p. 12, c) [Q.5] — Topic-Wise PYQ, Series 21) A string of four insulators has a self-capacitance equal to 5 times pin to earth capacitance. Find (i) the voltage distribution across various units as a percentage of total voltage across the string, and (ii) string efficiency.

- **Given:** $n = 4$, $C = 5 C_1 \implies K = \frac{C_1}{C} = \frac{1}{5} = 0.2$.
- **Voltage relations in terms of $V_1$ (top unit):**
  - $V_1 = 1.000\,V_1$
  - $V_2 = V_1(1 + K) = 1.200\,V_1$
  - $V_3 = V_1(1 + 3K + K^2) = V_1(1 + 0.6 + 0.04) = 1.640\,V_1$
  - $V_4 = V_1(1 + 6K + 5K^2 + K^3) = V_1(1 + 1.2 + 0.20 + 0.008) = 2.408\,V_1$
  - Total voltage: $V = V_1 + V_2 + V_3 + V_4 = 6.248\,V_1$
- **(i) Percentage Voltage Distribution:**
  - $V_1 = \frac{1.000}{6.248} \times 100\% = \mathbf{16.01\%}$
  - $V_2 = \frac{1.200}{6.248} \times 100\% = \mathbf{19.21\%}$
  - $V_3 = \frac{1.640}{6.248} \times 100\% = \mathbf{26.25\%}$
  - $V_4 = \frac{2.408}{6.248} \times 100\% = \mathbf{38.54\%}$
- **(ii) String Efficiency:**
  $$\eta = \frac{V}{4 V_4} \times 100\% = \frac{6.248}{4 \times 2.408} \times 100\% = \mathbf{64.87\%}$$

#### 4. (p. 12, b) — Topic-Wise PYQ, Series 21) Demonstrate the standard test procedure for a suspension type $11\text{ kV}$ disc insulator as specified in IEC standard, covering the following test: Power frequency dry withstand test, Power frequency wet withstand test, lighting impulse withstand test, and tensile strength test. In your answer, clearly describe the purpose of the test, the step-by-step procedure, and specify the standard applied voltage and mechanical load value as per IEC guidelines.

*(Per IEC 60383-1 for a standard $11\text{ kV}$ / $12\text{ kV}$ highest-voltage-for-equipment disc insulator, e.g., $70\text{ kN}$ class):*
1. **Power Frequency Dry Withstand Test:**
   - **Purpose:** Verify dry insulation strength against sustained power-frequency overvoltages.
   - **Procedure:** Clean, dry insulator is mounted in its normal operating arrangement; $50\text{ Hz}$ voltage is raised rapidly to $75\%$ of test voltage, then smoothly to the specified withstand value and held for **$1\text{ minute}$**.
   - **Standard Value:** **$28\text{ kV (rms)}$** (for $U_m = 12\text{ kV}$ class; or $35\text{–}70\text{ kV}$ depending on specific disc rating). Must show no flashover or puncture.
2. **Power Frequency Wet Withstand Test:**
   - **Purpose:** Verify insulation performance under rain/wet pollution conditions.
   - **Procedure:** Insulator is sprayed with water (resistivity $\approx 100\ \Omega\cdot\text{m}$, precipitation rate $1\text{–}2\text{ mm/min}$ at $45^\circ$) for $15\text{ min}$ prior and during test; $50\text{ Hz}$ voltage is applied for **$1\text{ minute}$**.
   - **Standard Value:** **$28\text{ kV (rms)}$** (no flashover/puncture).
3. **Lightning Impulse Withstand Test:**
   - **Purpose:** Verify withstand capability against lightning surges.
   - **Procedure:** Standard $1.2/50\ \mu\text{s}$ impulse wave is applied dry (15 impulses of each polarity).
   - **Standard Value:** **$75\text{ kV (peak)}$** BIL for $11/12\text{ kV}$ class (pass if $\le 2$ flashovers and $0$ punctures).
4. **Tensile Strength (Electromechanical / Mechanical Failing Load) Test:**
   - **Purpose:** Verify mechanical strength under conductor tension, wind, and ice loads.
   - **Procedure:** Tensile load is applied axially between cap and pin at a steady rate up to the specified **Routine Test Load** ($50\%$ of rated failing load for $1\text{ min}$) or **Failing Load** (for sample test).
   - **Standard Value:** Typical rated electromechanical failing load (SML) for $11\text{ kV}$ disc is **$45\text{ kN}$ or $70\text{ kN}$** (must withstand rated load without mechanical failure or electrical puncture).

#### 5. (p. 18, Q.5 (a) — Odd Semester Exam 2023 (20 Series)) An insulator string consists of three units, each having a safe working voltage of $15\text{ KV}$. The ratio of self-capacitance to shunt capacitance of each unit is 8:1. Find the maximum safe working voltage of the string. Also, find the string efficiency. *(Exact duplicate also on: p. 12, Q.5 (a) (Topic-Wise PYQ, Series 20))*

- **Given:** $n = 3$, $V_3 = 15\text{ kV}$ (bottom unit reaches limit first), $K = \frac{1}{8} = 0.125$.
- **Voltage Ratios:**
  - $V_2 = V_1(1 + 0.125) = 1.125\,V_1$
  - $V_3 = V_1(1 + 3(0.125) + 0.125^2) = 1.390625\,V_1$
- **Unit Voltages:**
  - $V_1 = \frac{15}{1.390625} = 10.787\text{ kV}$
  - $V_2 = 1.125 \times 10.787 = 12.135\text{ kV}$
  - $V_3 = 15.000\text{ kV}$
- **Maximum Safe Working Voltage of String:**
  - Phase voltage: $V_{\text{ph}} = V_1 + V_2 + V_3 = 10.787 + 12.135 + 15 = \mathbf{37.92\text{ kV}}$
  - (Line-to-line equivalent: $V_{L-L} = \sqrt{3} \times 37.92 = \mathbf{65.68\text{ kV}}$)
- **String Efficiency:**
  $$\eta = \frac{37.92}{3 \times 15} \times 100\% = \mathbf{84.27\%}$$

#### 6. (p. 19, Q.5 a) — Odd Semester Exam 2021 (EEE 4141)) Write down short notes on , (i) guard ring, (ii) critical disruptive voltage, and (iii) sag. *(Exact duplicate also on: p. 13, Q.5 a) (Topic-Wise PYQ, Series 17))*

- **(i) Guard Ring:** A metallic ring electrically connected to the line conductor and placed around the lowest insulator unit. It introduces capacitance between the line and metal pins, compensating for earth shunt capacitance and equalizing voltage distribution across the string (improving string efficiency).
- **(ii) Critical Disruptive Voltage ($V_d$):** The minimum phase-to-neutral voltage at which the electric stress at the conductor surface reaches the dielectric strength of air ($g_0 \approx 30\text{ kV/cm}$ peak or $21.2\text{ kV/cm}$ rms), initiating air ionization (corona).
- **(iii) Sag:** The vertical difference in level between the points of support and the lowest point on the suspended overhead conductor. Proper sag prevents excessive conductor tension while maintaining safe ground clearance.

#### 7. (p. 19, Q.5 b) — Odd Semester Exam 2021 (EEE 4141)) Discuss the causes of insulator failure in overhead transmission lines with necessary sketches. *(Exact duplicate also on: p. 13, Q.5 b) (Topic-Wise PYQ, Series 17))*

- **Main Causes of Insulator Failure:**
  1. **Mechanical Stress:** Excessive tension due to wind, ice loading, or improper sag causes cracking of porcelain.
  2. **Thermal Stress / Flashover Arc:** Sudden temperature changes or power arcs from lightning/switching surges crack the glaze and porcelain.
  3. **Porosity & Moisture Ingress:** Imperfectly vitrified porcelain absorbs moisture, lowering dielectric strength and leading to **puncture**.
  4. **Pollution & Salt Deposition:** Dust/salt on wet surfaces creates conductive paths, causing tracking and **flashover**.
  5. **Short-Circuit / Lightning Surges:** Overvoltages exceeding BIL cause flashover or puncture.

```text
   Cross-Arm (Earth)                  Cross-Arm (Earth)
     ┌───┴───┐                          ┌───┴───┐
     │  Pin  │                          │  Pin  │
     └───┬───┘                          └───┬───┘
    ╭────┴────╮   <-- Flashover        ╭────┴────╮
    │ Porcelain│  (arc in air)         │  │ X │  │ <-- Puncture (through solid)
    ╰────┬────╯                        ╰────┬────╯
     Conductor                          Conductor
```

#### 8. (p. 22, Q.6 (a) — Odd Semester Exam 2020 (EEE-4141)) That is meant by puncture and flush-over of insulator failure of overhead transmission lines? *(Exact duplicate also on: p. 13, Q.6 (a) (Topic-Wise PYQ, Series 16))*

→ *Very similar to Q.1 above — see definitions of flashover and puncture in Q.1.*

#### 9. (p. 22, Q.6 (b) — Odd Semester Exam 2020 (EEE-4141)) List some insulators which are used in an overhead transmission line. What are the advantages of the suspension type insulators? *(Exact duplicate also on: p. 13, Q.6 (b) (Topic-Wise PYQ, Series 16))*

- **Types of Overhead Insulators:** Pin-type, Suspension-type, Strain-type, Shackle/Spool-type, Post-type.
- **Advantages of Suspension-Type Insulators:**
  1. **Economical for HV/EHV ($>33\text{ kV}$):** Each disc is rated $\approx 11\text{ kV}$; any system voltage can be accommodated by adding discs in series.
  2. **Easy Replacement:** If one disc is damaged, only that unit needs replacement, not the entire assembly.
  3. **Mechanical Flexibility:** The string swings with wind, reducing mechanical stress at the cross-arm.
  4. **Lightning Protection:** Positioned below the earthed cross-arm, conductors are naturally shielded from direct lightning strokes.
  5. **Upgradable:** Line voltage can be increased later by simply adding more discs.

#### 10. (p. 22, Q.6 (c) — Odd Semester Exam 2020 (EEE-4141)) In a $33\text{ KV}$ overhead line, there are three units in the string of insulators. If the capacitance between each insulator pin and earth is $11\%$ of self-capacitance of each insulator, find (i) the distribution of voltage over three insulators, and (ii) string efficiency. *(Exact duplicate also on: p. 13, Q.6 (c) (Topic-Wise PYQ, Series 16))*

- **Given:** $V_{L-L} = 33\text{ kV} \implies V_{\text{ph}} = \frac{33}{\sqrt{3}} = 19.053\text{ kV}$; $n = 3$; $K = 0.11$.
- **Voltage Relations:**
  - $V_2 = V_1(1 + 0.11) = 1.11\,V_1$
  - $V_3 = V_1(1 + 3(0.11) + 0.11^2) = 1.3421\,V_1$
  - $V_{\text{ph}} = V_1(1 + 1.11 + 1.3421) = 3.4521\,V_1 = 19.053\text{ kV}$
- **(i) Voltage Distribution:**
  - $V_1 = \frac{19.053}{3.4521} = \mathbf{5.52\text{ kV}}$
  - $V_2 = 1.11 \times 5.519 = \mathbf{6.13\text{ kV}}$
  - $V_3 = 1.3421 \times 5.519 = \mathbf{7.41\text{ kV}}$
- **(ii) String Efficiency:**
  $$\eta = \frac{19.053}{3 \times 7.407} \times 100\% = \mathbf{85.74\%}$$

#### 11. (p. 23, Q.1 (a) — Odd Semester Exam 2019 (EEE 4141)) "String efficiency for a DC system is $100\%$" - prove this statement. Is it also true for an AC system? *(Exact duplicate also on: p. 13, Q.1. (a) (Topic-Wise PYQ, Series 15))*

- **Proof for DC System:**
  In steady-state DC, frequency $f = 0$, so capacitive reactance $X_C = \frac{1}{2\pi f C} = \infty$. No charging current flows through either self-capacitance $C$ or shunt capacitance $C_1$. Instead, voltage distribution is governed purely by equal insulation resistances $R$ of the identical discs, so the same leakage current flows through all units:
  $$V_1 = V_2 = \dots = V_n = \frac{V}{n} \implies \eta_{\text{DC}} = \frac{V}{n(V/n)} \times 100\% = \mathbf{100\%}$$
- **Is it true for AC?** **No.** In AC ($f = 50/60\text{ Hz}$), charging currents flow through shunt capacitances $C_1$ to earth, causing unequal currents in the discs. The bottom disc carries the highest charging current and highest voltage, so $\eta_{\text{AC}} < 100\%$.

#### 12. (p. 23, Q.1 (b) — Odd Semester Exam 2019 (EEE 4141)) A string of 4 insulators has a self-capacitance equal to ten times the pin to earth capacitance. Find (i) the voltage distribution across various units expressed as a percentage of total voltage across the string, and (ii) string efficiency. *(Exact duplicate also on: p. 13, Q.1. (b) (Topic-Wise PYQ, Series 15))*

- **Given:** $n = 4$, $K = \frac{1}{10} = 0.1$.
- **Voltage Ratios:**
  - $V_1 = 1.000\,V_1$
  - $V_2 = 1.100\,V_1$
  - $V_3 = (1 + 0.3 + 0.01)V_1 = 1.310\,V_1$
  - $V_4 = (1 + 0.6 + 0.05 + 0.001)V_1 = 1.651\,V_1$
  - Total $V = 5.061\,V_1$
- **(i) Percentage Voltage Distribution:**
  - $V_1 = \frac{1.000}{5.061} \times 100\% = \mathbf{19.76\%}$
  - $V_2 = \frac{1.100}{5.061} \times 100\% = \mathbf{21.73\%}$
  - $V_3 = \frac{1.310}{5.061} \times 100\% = \mathbf{25.88\%}$
  - $V_4 = \frac{1.651}{5.061} \times 100\% = \mathbf{32.62\%}$
- **(ii) String Efficiency:**
  $$\eta = \frac{5.061}{4 \times 1.651} \times 100\% = \mathbf{76.64\%}$$

#### 13. (p. 25, Q.1 (a) — Odd Semester Exam 2018 (EEE 4141)) Define string efficiency. Why it is necessary? Discuss any one method to improve string efficiency.

- **String Efficiency:** → *See Q.2 above.*
- **Why Necessary:** High string efficiency ensures uniform voltage stress across all discs. If $\eta$ is low, the bottom disc experiences excessive voltage stress and may puncture/flashover, triggering a cascade failure of the entire string.
- **Method to Improve:** → *See Guard Ring (or Grading / Longer Cross-arms) in Q.2 above.*

#### 14. (p. 25, Q.1 (b) — Odd Semester Exam 2018 (EEE 4141)) Show that in a string of suspension insulators, the disc nearest to the conductor has the highest voltage across it.

- **Derivation (for a 3-disc string, self-capacitance $C$, shunt capacitance $C_1 = KC$):**
  - **At Node A (between top unit 1 and middle unit 2):**
    $$I_2 = I_1 + i_1 \implies \omega C V_2 = \omega C V_1 + \omega C_1 V_1 \implies V_2 = V_1(1 + K)$$
  - **At Node B (between middle unit 2 and bottom unit 3):**
    $$I_3 = I_2 + i_2 \implies \omega C V_3 = \omega C V_2 + \omega C_1 (V_1 + V_2)$$
    $$V_3 = V_2 + K(V_1 + V_2) = V_1(1+K) + K[V_1 + V_1(1+K)] = V_1(1 + 3K + K^2)$$
  - Since $K > 0$, we have $V_3 > V_2 > V_1$. Thus, the disc nearest the conductor ($V_n$) always carries the highest voltage.

#### 15. (p. 25, Q.1 (c) — Odd Semester Exam 2018 (EEE 4141)) A 3-phase line is suspended by strings of three identical insulators, each having self-capacitance $C$ Farad, shunt capacitance to earth $0.2C$, and shunt capacitance to line $0.1C$ per unit. If a guard ring increases the lowest insulator's line-to-metalwork capacitance to $0.3C$, calculate the resulting string efficiency.

- **Given:** $n = 3$, earth capacitance $C_e = 0.2C$, line capacitance at Node 1 (between top & middle) $C_{L1} = 0.1C$, line capacitance at Node 2 (between middle & bottom) $C_{L2} = 0.3C$.
- **KCL at Node 1 (between $V_1$ and $V_2$):**
  $$V_2 C + (V_2 + V_3)(0.1C) = V_1 C + V_1(0.2C) \implies 1.1 V_2 + 0.1 V_3 = 1.2 V_1$$
- **KCL at Node 2 (between $V_2$ and $V_3$):**
  $$V_3 C + V_3(0.3C) = V_2 C + (V_1 + V_2)(0.2C) \implies 1.3 V_3 = 1.2 V_2 + 0.2 V_1$$
- **Solving in terms of $V_1$:**
  - Substitute $V_3 = \frac{1.2 V_2 + 0.2 V_1}{1.3}$ into the first equation:
    $$1.1 V_2 + 0.1\left(\frac{1.2 V_2 + 0.2 V_1}{1.3}\right) = 1.2 V_1$$
    Multiplying through by $1.3$:
    $$1.43 V_2 + 0.12 V_2 + 0.02 V_1 = 1.56 V_1 \implies 1.55 V_2 = 1.54 V_1 \implies V_2 = 0.9935\,V_1$$
  - $V_3 = \frac{1.2(0.9935) + 0.2}{1.3}\,V_1 = 1.0710\,V_1$
  - Total voltage: $V = V_1 + V_2 + V_3 = 3.0645\,V_1$
- **String Efficiency:**
  $$\eta = \frac{3.0645}{3 \times 1.0710} \times 100\% = \mathbf{95.38\%}$$

#### 16. (p. 27, Q.1 (a) — Odd Semester Exam 2017 (EEE 4141)) Write down the properties of insulators. Also mention the causes of insulation failure.

- **Desirable Properties of Overhead Insulators:**
  1. **High Mechanical Strength** to withstand conductor weight, wind, and ice loads.
  2. **High Dielectric Strength** to prevent puncture under normal and surge voltages.
  3. **High Insulation Resistance** to minimize leakage currents to earth.
  4. **Non-porous & Impervious** to moisture, gases, and liquids.
  5. **High Ratio of Puncture Strength to Flashover Voltage** so flashover occurs before destructive puncture.
- **Causes of Failure:** → *See Q.7 above.*

#### 17. (p. 27, Q.1 (b) — Odd Semester Exam 2017 (EEE 4141)) After deducing string efficiency formulae for 3 disc suspension type insulator show that shorter string has more efficiency than the larger one.

- **3-Disc String Efficiency Formula:**
  From Q.14, $V = V_1 + V_2 + V_3 = V_1\left[1 + (1 + K) + (1 + 3K + K^2)\right] = V_1(3 + 4K + K^2)$ and $V_3 = V_1(1 + 3K + K^2)$:
  $$\eta_3 = \frac{3 + 4K + K^2}{3(1 + 3K + K^2)} \times 100\%$$
- **Shorter vs. Longer String:**
  For a 2-disc string, $\eta_2 = \frac{2 + K}{2(1 + K)}$. Comparing $\eta_2, \eta_3, \eta_4$ (e.g., for $K = 0.1$):
  - $n = 2$: $\eta_2 = \frac{2.1}{2.2} = 95.45\%$
  - $n = 3$: $\eta_3 = \frac{3.41}{3(1.31)} = 86.77\%$
  - $n = 4$: $\eta_4 = 76.64\%$ (from Q.12)
  As $n$ increases, more shunt current accumulates toward the bottom disc, making $V_n$ disproportionately larger than $V_1$ and reducing $\eta$. Thus, shorter strings have higher string efficiency.

#### 18. (p. 27, Q.1 (c) — Odd Semester Exam 2017 (EEE 4141)) Each conductor of a 3-phase high-voltage transmission line is supported by a 4-disc suspension insulator string. Given that the potential difference across the second disc from the top is $13.2\text{ KV}$ and across the third disc from the top is $18\text{ KV}$, find the line-to-line voltage between conductors.

- **Given:** $n = 4$, $V_2 = 13.2\text{ kV}$, $V_3 = 18\text{ kV}$.
- **Find $K$:**
  $$\frac{V_3}{V_2} = \frac{1 + 3K + K^2}{1 + K} = \frac{18}{13.2} = \frac{15}{11}$$
  $$11(1 + 3K + K^2) = 15(1 + K) \implies 11K^2 + 18K - 4 = 0 \implies K = \frac{-18 + \sqrt{324 + 176}}{22} = 0.1982$$
- **Disc Voltages:**
  - $V_1 = \frac{13.2}{1 + 0.1982} = 11.02\text{ kV}$
  - $V_4 = V_1(1 + 6K + 5K^2 + K^3) = 11.016(2.3934) = 26.37\text{ kV}$
- **Line-to-Line Voltage:**
  - $V_{\text{ph}} = 11.02 + 13.20 + 18.00 + 26.37 = 68.58\text{ kV}$
  - $V_{L-L} = \sqrt{3} \times 68.58 = \mathbf{118.79\text{ kV}}$

#### 19. (p. 29, Q.1 (b) — 7th Semester Exam 2016 (EEE 4141)) Discuss strain insulator with a neat sketch.

- **Strain Insulator:** A heavy-duty suspension insulator assembly mounted horizontally (in tension) rather than vertically.
- **Applications:** Used at **dead-ends** (line terminations), **sharp corners/angles**, and **long river crossings** where the conductor exerts high longitudinal tension. For very high tension, two or more strings are connected in parallel via a yoke plate.

```text
  Tower Cross-Arm ══╤══[Disc 1]──[Disc 2]──[Disc 3]───► Line Conductor (High Tension)
                    └── (Horizontal Dead-End / Anchor)
```

#### 20. (p. 29, Q.1 (c) — 7th Semester Exam 2016 (EEE 4141)) Three outdoor substation bus-bar conductors are supported by post-type insulator stacks, each consisting of 3 pin-type units mounted one above another. If the voltage across the bottom unit is $13.1\text{ kV}$ and across the middle unit is $11\text{ kV}$, determine the bus-bar voltage of the station.

- **Given:** $n = 3$, highest-stressed unit (nearest bus-bar/live end) $= 13.1\text{ kV}$, middle unit $= 11\text{ kV}$.
- **Find $K$:**
  $$\frac{1 + 3K + K^2}{1 + K} = \frac{13.1}{11} \implies 11(1 + 3K + K^2) = 13.1(1 + K)$$
  $$11K^2 + 33K + 11 = 13.1K + 13.1 \implies 11K^2 + 19.9K - 2.1 = 0$$
  $$K = \frac{-19.9 + \sqrt{19.9^2 - 4(11)(-2.1)}}{2(11)} = \frac{-19.9 + \sqrt{396.01 + 92.4}}{22} = \frac{-19.9 + 22.1}{22} = 0.1000$$
- **Remaining Unit Voltage:**
  - $V_{\text{earth-end}} = \frac{11}{1 + 0.1} = 10.0\text{ kV}$
- **Bus-Bar Voltage:**
  - $V_{\text{ph}} = 10.0 + 11.0 + 13.1 = 34.1\text{ kV}$
  - $V_{L-L} = \sqrt{3} \times 34.1 = \mathbf{59.06\text{ kV}}$

#### 21. (p. 31, Q.1 — Class Test: 01, EEE 3111 (C sec)) Differentiate between puncture strength and flash over voltage. Explain the methods of improving string efficiency with necessary figures.

- **Puncture Strength vs. Flashover Voltage:**
  | Feature | Flashover Voltage | Puncture Strength |
  |---------|-------------------|-------------------|
  | **Path** | Through air along the external surface | Through the solid porcelain/glass body |
  | **Effect** | Non-destructive if arc is cleared | Permanently destroys the insulator |
  | **Requirement** | Lower than puncture voltage (safety factor $\ge 1.3$) | Must exceed flashover voltage |
- **Methods of Improving String Efficiency:** → *See Q.2 above.*

#### 22. (p. 32, Q.1 (part 2) — Class Test: 01, EEE 3111 (Bsec)) Show that, the insulator disc nearest to the conductor in an overhead transmission line has the maximum voltage.

→ *Very similar to Q.14 above — see the derivation in Q.14.*

---

### **Corona Formation, Critical Voltages & Corona Power Loss**

> [!abstract]- Core Concepts: Corona Formation, Critical Voltages & Corona Power Loss
> - **Corona:** Ionization of air surrounding a high-voltage conductor when the surface electric field exceeds the dielectric strength of air ($g_0 = 30\text{ kV/cm}$ peak $= 21.2\text{ kV/cm}$ rms at NTP), producing a violet glow, hissing noise, and ozone.
> - **Air Density Factor ($\delta$):**
>   $$\delta = \frac{3.92\,b}{273 + t} \qquad (b \text{ in cm Hg},\; t \text{ in } ^\circ\text{C})$$
> - **Disruptive Critical Voltage ($V_d$, phase-to-neutral rms):**
>   $$V_d = m_0\,g_0\,\delta\,r\,\ln\left(\frac{D}{r}\right) \text{ kV}$$
>   where $m_0$ is irregularity factor ($1.0$ smooth, $0.85\text{–}0.95$ stranded/weathered), $r$ is radius (cm), $D$ is spacing (cm).
> - **Visual Critical Voltage ($V_v$, phase-to-neutral rms):**
>   $$V_v = m_v\,g_0\,\delta\,r\left(1 + \frac{0.3}{\sqrt{\delta r}}\right)\ln\left(\frac{D}{r}\right) \text{ kV}$$
> - **Corona Power Loss (Peek's Formula):**
>   $$P = \frac{242.2}{\delta}(f + 25)\sqrt{\frac{r}{D}}(V_{\text{ph}} - V_d)^2 \times 10^{-5}\text{ kW/km/phase}$$

#### 23. (p. 17, Q.2 (c) — Odd Semester Exam 2023 (20 Series)) Define the Corona effect and state the advantages of Corona. *(Exact duplicate also on: p. 12, (c) (Topic-Wise PYQ, Series 20))*

- **Corona Effect:** The phenomenon of violet glow, hissing noise, and ozone production around high-voltage transmission conductors caused by partial breakdown (ionization) of the surrounding air when the potential gradient exceeds $\approx 30\text{ kV/cm}$ (peak).
- **Advantages of Corona:**
  1. **Increases Effective Conductor Radius:** The ionized air sheath acts as a conducting envelope, reducing the effective electric stress at the conductor surface.
  2. **Damps Steep-Front Surges:** Corona losses dissipate energy from lightning and switching surges, reducing their peak amplitude and protecting substation equipment.

#### 24. (p. 22, Q.8 (c) — Odd Semester Exam 2020 (EEE-4141)) A 3-$\phi$ overhead line has conductors, $2\text{ cm}$ in diameter spaced equilaterally $1\text{ m}$ apart. If the dielectric strength of air is $30\text{ KV (max)}$ per cm, find the disruptive critical voltage for the line. Take air density factor $\delta = 0.952$ and irregularity factor $m_o = 0.9$. *(Exact duplicate also on: p. 13, (c) (Topic-Wise PYQ, Series 16))*

- **Given:** $r = \frac{2}{2} = 1\text{ cm}$, $D = 1\text{ m} = 100\text{ cm}$, $g_0 = \frac{30}{\sqrt{2}} = 21.213\text{ kV/cm (rms)}$, $\delta = 0.952$, $m_0 = 0.9$.
- **Disruptive Critical Voltage (Phase-to-Neutral):**
  $$V_d = m_0\,g_0\,\delta\,r\,\ln\left(\frac{D}{r}\right) = 0.9 \times 21.213 \times 0.952 \times 1 \times \ln(100) = \mathbf{83.70\text{ kV}}$$
- **Line-to-Line Disruptive Critical Voltage:**
  $$V_{d,L-L} = \sqrt{3} \times 83.70 = \mathbf{144.97\text{ kV}}$$

#### 25. (p. 23, Q.1 (c) — Odd Semester Exam 2019 (EEE 4141)) A three phase $220\text{ KV}$, $50\text{ Hz}$ transmission line consists of $1.5\text{ cm}$ radius conductor spaced $2\text{ m}$ apart in equilateral triangle formation. If the temperature is $40^\circ\text{ C}$ and atmospheric pressure is $76\text{ cm}$, calculate the corona loss per km of the line. Take $m_o = 0.85$. *(Exact duplicate also on: p. 13, Q.1. (c) (Topic-Wise PYQ, Series 15))*

- **Given:** $V_{L-L} = 220\text{ kV} \implies V_{\text{ph}} = \frac{220}{\sqrt{3}} = 127.02\text{ kV}$; $f = 50\text{ Hz}$; $r = 1.5\text{ cm}$; $D = 200\text{ cm}$; $t = 40^\circ\text{C}$; $b = 76\text{ cm}$; $m_0 = 0.85$.
- **Air Density Factor:**
  $$\delta = \frac{3.92 \times 76}{273 + 40} = 0.9518$$
- **Disruptive Critical Voltage:**
  $$V_d = 0.85 \times 21.2 \times 0.9518 \times 1.5 \times \ln\left(\frac{200}{1.5}\right) = 125.88\text{ kV}$$
- **Corona Power Loss (Peek's Formula):**
  $$P_{\text{ph}} = \frac{242.2}{0.9518}(50 + 25)\sqrt{\frac{1.5}{200}}(127.02 - 125.88)^2 \times 10^{-5} = 0.021\text{ kW/km/phase}$$
  $$P_{3\phi} = 3 \times P_{\text{ph}} = \mathbf{0.064\text{ kW/km}}$$

#### 26. (p. 27, Q.2 (d) — Odd Semester Exam 2017 (EEE 4141)) What is critical disrupting voltage? Explain how corona is formed?

- **Critical Disruptive Voltage:** → *See Q.6(ii) above.*
- **Formation of Corona:**
  1. Free electrons are always present in air due to cosmic rays and natural radioactivity.
  2. When the AC potential gradient at the conductor surface exceeds $g_0 \approx 30\text{ kV/cm}$ (peak), these free electrons accelerate rapidly and collide with neutral air molecules.
  3. If kinetic energy is sufficient, electrons are knocked off (impact ionization), creating an **electron avalanche**.
  4. Recombination of ions and electrons emits photons (producing the violet glow), while rapid air expansion/contraction produces the hissing sound and converts $\text{O}_2$ into $\text{O}_3$ (ozone).

#### 27. (p. 32, Q.1 (part 1) — Class Test: 01, EEE 3111 (Bsec)) Differentiate between critical disruptive voltage and visual critical voltage.

| Feature | Disruptive Critical Voltage ($V_d$) | Visual Critical Voltage ($V_v$) |
|---------|--------------------------------------|----------------------------------|
| **Definition** | Minimum phase voltage at which air ionization begins ($g = g_0$) | Minimum phase voltage at which a visible violet glow appears |
| **Magnitude** | Lower ($V_d < V_v$) | Higher ($V_v > V_d$) |
| **Formula** | $m_0 g_0 \delta r \ln(D/r)$ | $m_v g_0 \delta r \left(1 + \frac{0.3}{\sqrt{\delta r}}\right)\ln(D/r)$ |
| **Physical State** | Ionization starts, no visible glow yet | Ionization extends over a finite air layer; glow is visible |

#### 28. (p. 32, Q.2 — Class Test: 01, EEE 3111 (Bsec)) A certain 3-phase equilateral transmission line has a total corona loss of $52\text{ kW}$ at $105\text{ kV}$ and a loss of $97\text{ kW}$ at $109.9\text{ kV}$. Fine the corona loss at $112\text{ kV}$.

- **Since $P \propto (V_{\text{ph}} - V_d)^2 \propto (V_{L-L} - V_{d,L-L})^2$:**
  $$\sqrt{\frac{P_2}{P_1}} = \frac{109.9 - V_{d,L-L}}{105 - V_{d,L-L}} \implies \sqrt{\frac{97}{52}} = 1.3658 = \frac{109.9 - V_{d,L-L}}{105 - V_{d,L-L}}$$
  $$1.3658(105 - V_{d,L-L}) = 109.9 - V_{d,L-L} \implies 0.3658\,V_{d,L-L} = 33.51 \implies V_{d,L-L} = 91.60\text{ kV}$$
- **Corona Loss at $112\text{ kV}$:**
  $$P_3 = 52 \times \left(\frac{112 - 91.60}{105 - 91.60}\right)^2 = 52 \times \left(\frac{20.40}{13.40}\right)^2 = \mathbf{120.55\text{ kW}}$$

#### 29. (p. 33, Q.1 (d) — EEE 3111, CT-3 (A sec)) Corona: i) Explain the factors that contribute to the formation of corona in transmission lines. ii) Discuss the positive and negative effects of corona discharge on the performance and efficiency of transmission lines.

- **(i) Factors Affecting Corona:**
  1. **Atmosphere:** Low pressure and high temperature reduce $\delta$, lowering $V_d$ and increasing corona loss; rain, snow, and fog drastically increase loss.
  2. **Conductor Size & Surface:** Smaller radius $r$ and rough/stranded/dirty surfaces ($m_0 < 1$) increase surface potential gradient and lower $V_d$.
  3. **Conductor Spacing ($D$):** Closer spacing increases electric stress and corona loss.
  4. **Line Voltage & Frequency ($V, f$):** Higher $V$ and $f$ directly increase corona power loss.
- **(ii) Positive and Negative Effects:**
  - **Positive:** Reduces steepness of lightning/switching surges; increases effective conductor diameter.
  - **Negative:** Continuous power loss (reduces transmission efficiency); audible noise and radio/TV interference (RI/TVI); ozone corrosion of conductors.

---

### **Sag, Tension, Catenary/Parabolic Methods, Ice/Wind & Mechanical Line Design**

> [!abstract]- Core Concepts: Sag, Tension, Catenary/Parabolic Methods, Ice/Wind & Mechanical Line Design
> - **Parabolic Method (Level Supports, Span $L$, Weight $w$, Horizontal Tension $T$):**
>   $$S = \frac{wL^2}{8T}$$
> - **Catenary Method (Exact, $C = H/w$):**
>   $$y = C\left[\cosh\left(\frac{x}{C}\right) - 1\right], \quad S = C\left[\cosh\left(\frac{L}{2C}\right) - 1\right], \quad l = 2C\sinh\left(\frac{L}{2C}\right), \quad T_{\max} = H + wS$$
> - **Unequal Supports (Heights $h_1, h_2$, difference $h = h_2 - h_1$):**
>   $$x_1 = \frac{L}{2} - \frac{Th}{wL}, \qquad x_2 = \frac{L}{2} + \frac{Th}{wL}, \qquad S_1 = \frac{wx_1^2}{2T}, \qquad S_2 = \frac{wx_2^2}{2T}$$
>   *(If $x_1 < 0$, the lowest point lies outside the span on the lower-tower side.)*
> - **Effect of Ice & Wind:**
>   $$W_i = \rho_{\text{ice}}\,\pi t(d + t), \qquad W_w = P_w(d + 2t), \qquad W_t = \sqrt{(W_c + W_i)^2 + W_w^2}$$
>   $$\text{Slant Sag } S = \frac{W_t L^2}{8T}, \qquad \text{Vertical Sag } S_v = S \cdot \frac{W_c + W_i}{W_t}$$

#### 30. (p. 17, Q.1 (c) — Odd Semester Exam 2023 (20 Series)) A transmission line has a span of $150\text{ m}$ between level supports. The conductor has a cross-sectional area of $2\text{ cm}^2$. The tension in the conductor is $2000\text{ Kg}$. If the specific gravity of the conductor material is $9.9\text{ gm/cm}^3$ and wind pressure is $1.5\text{ Kg/m}$ length. Calculate the Sag. What is the vertical Sag? *(Exact duplicate also on: p. 12, (c) (Topic-Wise PYQ, Series 20))*

- **Given:** $L = 150\text{ m}$, $A = 2\text{ cm}^2$, $T = 2000\text{ kg}$, $\rho = 9.9\text{ g/cm}^3$, $W_w = 1.5\text{ kg/m}$.
- **Conductor Weight per Meter:**
  $$W_c = A \times 100\text{ cm} \times 9.9\text{ g/cm}^3 = 2 \times 100 \times 9.9 = 1980\text{ g/m} = 1.98\text{ kg/m}$$
- **Total Resultant Weight:**
  $$W_t = \sqrt{W_c^2 + W_w^2} = \sqrt{1.98^2 + 1.5^2} = 2.484\text{ kg/m}$$
- **Slant Sag & Vertical Sag:**
  $$S = \frac{W_t L^2}{8T} = \frac{2.484 \times 150^2}{8 \times 2000} = \mathbf{3.493\text{ m}}$$
  $$S_{\text{vertical}} = S \times \frac{W_c}{W_t} = 3.493 \times \frac{1.98}{2.484} = \mathbf{2.784\text{ m}}$$

#### 31. (p. 19, Q.5 c) — Odd Semester Exam 2021 (EEE 4141)) An overhead transmission line at a river crossing is supported from two towers at heights of $40\text{ m}$ and $90\text{ m}$ above water level, the horizontal distance between the towers being $400\text{ m}$. If the maximum allowable tension is $2000\text{ kg}$, calculate the clearance between the conductor and water at a point mid-way between the towers. Weight of conductor is $1\text{ kg/m}$. *(Exact duplicate also on: p. 13, Q.5 c) (Topic-Wise PYQ, Series 17))*

- **Given:** $h_1 = 40\text{ m}$, $h_2 = 90\text{ m} \implies h = 50\text{ m}$; $L = 400\text{ m}$; $T = 2000\text{ kg}$; $w = 1\text{ kg/m}$.
- **Distance of Lowest Point $O$ from Lower Tower:**
  $$x_1 = \frac{L}{2} - \frac{Th}{wL} = 200 - \frac{2000 \times 50}{1 \times 400} = 200 - 250 = -50\text{ m}$$
  *(Negative sign means the virtual lowest point $O$ lies $50\text{ m}$ outside/left of the $40\text{ m}$ tower.)*
- **Height of Lowest Point $O$ Above Water:**
  $$S_1 = \frac{w x_1^2}{2T} = \frac{1 \times (-50)^2}{2 \times 2000} = 0.625\text{ m} \implies y_O = 40 - 0.625 = 39.375\text{ m}$$
- **Clearance at Mid-Way ($200\text{ m}$ from lower tower, i.e., $250\text{ m}$ from $O$):**
  $$y_{\text{mid}} = y_O + \frac{w (250)^2}{2T} = 39.375 + \frac{1 \times 250^2}{4000} = 39.375 + 15.625 = \mathbf{55.0\text{ m}}$$

#### 32. (p. 21–22, Q.4 (b) — Odd Semester Exam 2020 (EEE-4141)) A transmission line conductor has been suspended freely from two towers and has taken the form of a catenary that has $C = 487.68\text{ m}$. The span between the two towers is $152\text{ m}$, and the weight of the conductor is $1160\text{ Kg/Km}$. Calculate the followings: (i) Length of the conductor sag (ii) Maximum and minimum value of conductor tension using catenary method. (iii) Approximate value of tension by using parabolic method. *(Exact duplicate also on: p. 13, (b) (Topic-Wise PYQ, Series 16))*

- **Given:** $C = 487.68\text{ m}$, $L = 152\text{ m}$, $w = 1160\text{ kg/km} = 1.16\text{ kg/m}$.
- **(i) Conductor Length & Catenary Sag:**
  - Length of conductor: $l = 2C\sinh\left(\frac{L}{2C}\right) = 2(487.68)\sinh\left(\frac{76}{487.68}\right) = \mathbf{152.62\text{ m}}$
  - Catenary sag: $S_{\text{cat}} = C\left[\cosh\left(\frac{L}{2C}\right) - 1\right] = 487.68[\cosh(0.15584) - 1] = \mathbf{5.934\text{ m}}$
- **(ii) Max & Min Tension (Catenary Method):**
  - $T_{\min} = H = wC = 1.16 \times 487.68 = \mathbf{565.71\text{ kg}}$
  - $T_{\max} = H + wS_{\text{cat}} = 565.71 + 1.16(5.934) = \mathbf{572.59\text{ kg}}$
- **(iii) Approximate Tension (Parabolic Method):**
  - $S_{\text{par}} = \frac{wL^2}{8H} = \frac{1.16 \times 152^2}{8 \times 565.71} = 5.922\text{ m}$
  - $T_{\max,\text{par}} = H + wS_{\text{par}} = 565.71 + 1.16(5.922) = \mathbf{572.58\text{ kg}}$

#### 33. (p. 23, Q.2 (a) — Odd Semester Exam 2019 (EEE 4141)) Deduce an expression for sag $y = \frac{H}{W}\left[\cosh\left(\frac{Wx}{H}\right) - 1\right]$ in overhead lines when supports are at equal levels, where H is the tension at origin and W is the weight of the conductor. *(Exact duplicate also on: p. 13, Q.2 (a) (Topic-Wise PYQ, Series 15))*

- **Derivation (Catenary Equation):**
  Consider an elemental section of conductor of arc length $ds$ at distance $x$ from the lowest point $O$ (origin), where tension is horizontal ($H$). Let $W$ be weight per unit length, and $s$ be the arc length from $O$ to $(x, y)$.
  - **Force equilibrium at $(x, y)$:**
    $$T\cos\theta = H, \qquad T\sin\theta = Ws \implies \tan\theta = \frac{dy}{dx} = \frac{Ws}{H}$$
  - **Using $ds = \sqrt{1 + (dy/dx)^2}\,dx$, differentiate with respect to $x$:**
    $$\frac{d^2y}{dx^2} = \frac{W}{H}\frac{ds}{dx} = \frac{W}{H}\sqrt{1 + \left(\frac{dy}{dx}\right)^2}$$
  - Let $p = \frac{dy}{dx}$; separating variables gives $\frac{dp}{\sqrt{1 + p^2}} = \frac{W}{H}\,dx$. Integrating both sides:
    $$\sinh^{-1}\left(\frac{dy}{dx}\right) = \frac{Wx}{H} + C_1$$
    At the lowest point ($x = 0$), $\frac{dy}{dx} = 0 \implies C_1 = 0$, so $\frac{dy}{dx} = \sinh\left(\frac{Wx}{H}\right)$.
  - Integrating again: $y = \frac{H}{W}\cosh\left(\frac{Wx}{H}\right) + C_2$. Since $y = 0$ at $x = 0$, $C_2 = -\frac{H}{W}$:
    $$y = \frac{H}{W}\left[\cosh\left(\frac{Wx}{H}\right) - 1\right]$$

#### 34. (p. 23, Q.2 (b) — Odd Semester Exam 2019 (EEE 4141)) Give reasons for the followings (i) ACSR conductors are preferred for transmission and distribution lines. (ii) Conductors are not fully stretched between supports. *(Exact duplicate also on: p. 13, Q.2 (b) (Topic-Wise PYQ, Series 15))*

- **(i) ACSR (Aluminium Conductor Steel Reinforced):** Combines the high conductivity and low weight of outer aluminium strands with the high tensile strength of the central galvanized steel core, allowing longer spans, smaller sag, and lower cost than copper.
- **(ii) Conductors Not Fully Stretched:** Fully stretching a conductor increases tension toward its breaking limit ($T \propto 1/S$). Any temperature drop (contraction) or wind/ice load would then snap the conductor or damage the towers.

#### 35. (p. 23, Q.2 (c) — Odd Semester Exam 2019 (EEE 4141)) A transmission line has a span of $275\text{ m}$ between level supports. The conductor has an effective diameter of $1.96\text{ cm}$ and weights $0.865\text{ Kg/m}$. Its ultimate strength is $8060\text{ Kg}$. If the conductor has ice coating of radial thickness $1.27\text{ cm}$ and is subjected to a wind pressure of $3.9\text{ gm/cm}^2$ of projected area, calculate sag for a safety factor of 2. Weight of $1\text{ c.c.}$ of ice is $0.91\text{ gm}$. *(Exact duplicate also on: p. 13, Q.2 (c) (Topic-Wise PYQ, Series 15))*

- **Given:** $L = 275\text{ m}$, $d = 1.96\text{ cm}$, $W_c = 0.865\text{ kg/m}$, $T = \frac{8060}{2} = 4030\text{ kg}$, $t = 1.27\text{ cm}$, $\rho_{\text{ice}} = 0.91\text{ g/cm}^3$, $P_w = 3.9\text{ g/cm}^2 = 39\text{ kg/m}^2$.
- **Ice Weight per Meter:**
  $$W_i = \pi t(d + t) \times 100 \times \frac{0.91}{1000} = \pi(1.27)(1.96 + 1.27) \times 0.091 = 1.173\text{ kg/m}$$
- **Wind Force per Meter:**
  $$W_w = P_w \times \frac{d + 2t}{100} = 39 \times \frac{1.96 + 2.54}{100} = 1.755\text{ kg/m}$$
- **Total Weight & Sag:**
  $$W_t = \sqrt{(0.865 + 1.173)^2 + 1.755^2} = 2.689\text{ kg/m}$$
  $$S = \frac{W_t L^2}{8T} = \frac{2.689 \times 275^2}{8 \times 4030} = \mathbf{6.308\text{ m}}$$

#### 36. (p. 25, Q.2 (a) — Odd Semester Exam 2018 (EEE 4141)) What is sag in overhead lines? Discuss the disadvantages of providing too small and too large sag on a line.

- **Sag:** → *See Q.6(iii) above.*
- **Too Small Sag:** Conductor tension becomes dangerously high ($T = wL^2/8S$), risking conductor snapping or tower collapse during cold weather, wind, or ice storms.
- **Too Large Sag:** Reduces ground clearance (safety hazard), increases conductor swinging/galloping in wind (phase-to-phase short circuits), and requires taller, more expensive towers.

#### 37. (p. 25, Q.2 (b) — Odd Semester Exam 2018 (EEE 4141)) A transmission tower on level ground gives a minimum ground clearance of $8\text{ m}$ for its lowest conductor with a sag of $10\text{ m}$ over a $300\text{ m}$ span. If the same tower is used over a slope of 1 in 15, find the minimum ground clearance for the same span, conductor, and weather conditions.

- **Tower Attachment Height:** $H_t = 8 + 10 = 18\text{ m}$ above ground at each tower.
- **On a Slope of $1\text{ in }15$ ($\tan\theta = 1/15$):**
  - If the $300\text{ m}$ span is along the slope, horizontal span $L_h = 300\cos\theta = 299.34\text{ m}$ and height difference $h = 300\sin\theta = 19.96\text{ m}$ (or $L_h = 300\text{ m}$, $h = 20\text{ m}$).
  - The conductor height at distance $u$ from the lower tower is $y_c(u) = H_t + \frac{u}{L_h}h - \frac{w u(L_h - u)}{2T}$, while ground height is $y_g(u) = \frac{u}{L_h}h$.
  - Thus, vertical clearance is $C_v(u) = y_c(u) - y_g(u) = H_t - \frac{w u(L_h - u)}{2T}$, which is minimum at mid-span ($u = L_h/2$):
    $$C_{v,\min} = H_t - S_{\text{level}} = 18 - 10\left(\frac{299.34}{300}\right)^2 \approx \mathbf{8.04\text{ m}}\; (\text{or } \mathbf{8.0\text{ m}}\text{ if } L_h = 300\text{ m})$$
  - Perpendicular clearance to the sloped ground: $C_{\perp,\min} = C_{v,\min}\cos\theta = 8.04 \times \frac{15}{\sqrt{226}} \approx \mathbf{8.02\text{ m}}\; (\text{or } \mathbf{7.98\text{ m}})$.

#### 38. (p. 27, Q.2 (a) — Odd Semester Exam 2017 (EEE 4141)) Deduce the expression for sag when supports are at equal levels.

- **Parabolic Method Derivation:**
  For small sag ($S \ll L$), the arc length $ds \approx dx$. Taking moments about the support at $(L/2, S)$ of the half-span weight $w(L/2)$ acting at $L/4$ from the support, balanced by horizontal tension $T$ at the lowest point:
  $$T \cdot S = \left(w \frac{L}{2}\right)\left(\frac{L}{4}\right) \implies S = \frac{wL^2}{8T}$$

#### 39. (p. 27, Q.2 (b) — Odd Semester Exam 2017 (EEE 4141)) A transmission line has a span of $214\text{ m}$ between level supports. The conductors have a cross sectional area of $3.225\text{ cm}^2$. Calculate the factor of safety under following conditions. Vertical sag = $2.35\text{ m}$; Wind pressure = $1.5\text{ Kg/m}$ run; Breaking stress = $2540\text{ Kg/cm}^2$; Specific gravity of material = $8.9\text{ gm/cc}$; diameter of ice = $0.16\text{ cm}$; thickness of ice = $0.08\text{ cm}$.

- **Given:** $L = 214\text{ m}$, $A = 3.225\text{ cm}^2$, $S_v = 2.35\text{ m}$, $W_w = 1.5\text{ kg/m}$, breaking stress $= 2540\text{ kg/cm}^2$, $\rho = 8.9\text{ g/cm}^3$, $t = 0.08\text{ cm}$.
- **Conductor & Ice Weight:**
  - $W_c = 3.225 \times 100 \times 8.9 / 1000 = 2.870\text{ kg/m}$
  - Conductor diameter: $d = \sqrt{4A/\pi} = \sqrt{4(3.225)/\pi} = 2.026\text{ cm}$
  - Ice weight ($\rho_{\text{ice}} = 0.91\text{ g/cm}^3$): $W_i = \pi(0.08)(2.026 + 0.08) \times 0.091 = 0.048\text{ kg/m}$
  - Total vertical weight: $W_v = W_c + W_i = 2.918\text{ kg/m}$
- **Working Tension & Factor of Safety:**
  - Since $S_v = \frac{W_v L^2}{8T}$:
    $$T = \frac{2.918 \times 214^2}{8 \times 2.35} = 7109.2\text{ kg}$$
  - Breaking load: $T_{\text{break}} = 2540 \times 3.225 = 8191.5\text{ kg}$
  - Factor of safety: $\text{SF} = \frac{8191.5}{7109.2} = \mathbf{1.15}$

#### 40. (p. 27, Q.2 (c) — Odd Semester Exam 2017 (EEE 4141)) Why a compromise is made between the conductor sag and tension? Explain.

→ *Very similar to Q.36 above — too small sag causes excessive mechanical tension (risk of snapping), while too large sag violates ground clearance and increases tower height/cost. Hence, an economical and safe compromise is chosen (typically safety factor $\approx 2$).*

#### 41. (p. 29, Q.1 (a) — 7th Semester Exam 2016 (EEE 4141)) What are the main components of overhead transmission lines? Why are they used?

1. **Conductors:** Carry electric power from sending to receiving end (e.g., ACSR, AAAC).
2. **Supports (Poles/Towers):** Keep conductors at safe height above ground and maintain phase clearances.
3. **Insulators:** Electrically isolate live conductors from earthed towers/poles.
4. **Cross-Arms:** Hold insulators at required horizontal spacing on the tower.
5. **Miscellaneous:** Earth/shield wires (lightning protection), vibration dampers (prevent aeolian vibration), spacer-dampers (for bundled conductors), and lightning arresters.

#### 42. (p. 29, Q.2 (a) — 7th Semester Exam 2016 (EEE 4141)) What is sag in overhead lines? Discuss the disadvantages of providing too small or too large sag on a line.

→ *Exact duplicate of Q.36 above — see answer to Q.36.*

#### 43. (p. 29, Q.2 (b) — 7th Semester Exam 2016 (EEE 4141)) Calculate the sag of an overhead transmission line with unequal support levels considering the effect of ice and wind.

- Let two towers have support heights $h_1$ and $h_2$ ($h = h_2 - h_1$), separated by horizontal span $L$, with conductor tension $T$.
- **Resultant Weight ($W_t$):**
  $$W_t = \sqrt{(W_c + W_i)^2 + W_w^2}$$
- **Location of Lowest Point $O$:**
  Using $x_1 + x_2 = L$ and $S_2 - S_1 = \frac{W_t(x_2^2 - x_1^2)}{2T} = h$:
  $$\frac{W_t(x_2 - x_1)(x_2 + x_1)}{2T} = h \implies x_2 - x_1 = \frac{2Th}{W_t L}$$
  Solving $x_2 + x_1 = L$ and $x_2 - x_1 = \frac{2Th}{W_t L}$ simultaneously:
  $$x_1 = \frac{L}{2} - \frac{Th}{W_t L}, \qquad x_2 = \frac{L}{2} + \frac{Th}{W_t L}$$
- **Slant Sags & Vertical Sags:**
  $$S_1 = \frac{W_t x_1^2}{2T}, \qquad S_2 = \frac{W_t x_2^2}{2T}, \qquad S_{\text{vertical},1,2} = S_{1,2} \cdot \frac{W_c + W_i}{W_t}$$

#### 44. (p. 29, Q.2 (c) — 7th Semester Exam 2016 (EEE 4141)) Two towers of heights $40\text{ m}$ and $90\text{ m}$ support a transmission conductor across a water crossing with a horizontal span of $500\text{ m}$ (tower bases at water level). Given conductor tension $1500\text{ kg}$ and conductor weight $1.5\text{ kg/m}$, find the minimum clearance above water and the clearance mid-way between the towers.

- **Given:** $h_1 = 40\text{ m}$, $h_2 = 90\text{ m} \implies h = 50\text{ m}$; $L = 500\text{ m}$; $T = 1500\text{ kg}$; $w = 1.5\text{ kg/m}$.
- **Lowest Point Location:**
  $$x_1 = \frac{500}{2} - \frac{1500 \times 50}{1.5 \times 500} = 250 - 100 = 150\text{ m from lower tower}$$
- **Minimum Clearance Above Water (at lowest point $O$):**
  $$S_1 = \frac{1.5 \times 150^2}{2 \times 1500} = 11.25\text{ m} \implies y_{\min} = 40 - 11.25 = \mathbf{28.75\text{ m}}$$
- **Clearance Mid-Way ($250\text{ m}$ from lower tower, i.e., $100\text{ m}$ from $O$):**
  $$y_{\text{mid}} = 28.75 + \frac{1.5 \times 100^2}{2 \times 1500} = 28.75 + 5.00 = \mathbf{33.75\text{ m}}$$

#### 45. (p. 31, Q.2 — Class Test: 01, EEE 3111 (C sec)) A transmission line over a hillside with a gradient of 1:20 is supported by two $25\text{ m}$ high towers spaced $290\text{ m}$ apart, with the lowest conductor fixed $2\text{ m}$ below each tower top. Given conductor weight $1\text{ kg/m}$ and allowable tension $1500\text{ kg}$, find the clearance of the conductor from the ground.

- **Given:** Tower attachment height $H_t = 25 - 2 = 23\text{ m}$, $L = 290\text{ m}$, slope $1:20 \implies h = \frac{290}{20} = 14.5\text{ m}$, $w = 1\text{ kg/m}$, $T = 1500\text{ kg}$.
- **Lowest Point Position & Height:**
  - $x_1 = \frac{290}{2} - \frac{1500 \times 14.5}{1 \times 290} = 145 - 75 = 70\text{ m}$ from lower tower
  - $S_1 = \frac{1 \times 70^2}{2 \times 1500} = 1.63\text{ m}$
- **Minimum Ground Clearance (occurs at mid-span, $u = 145\text{ m}$):**
  $$C_{\min} = H_t - \frac{wL^2}{8T} = 23 - \frac{1 \times 290^2}{8 \times 1500} = 23 - 7.008 = \mathbf{15.99\text{ m}}$$

#### 46. (p. 33, Q.1 (a) — EEE 3111, CT-3 (A sec)) Design an overhead transmission line considering the following factors. Your answer should cover all mechanical aspects involved in the design. (a) Conductor Selection: Explain the criteria for selecting a conductor for overhead transmission lines. Consider factors like current-carrying capacity, strength, and environmental conditions.

- **Conductor Selection Criteria:**
  1. **Current-Carrying Capacity (Ampacity):** Cross-sectional area must carry maximum load current without exceeding thermal limits ($\approx 75^\circ\text{C}$ for ACSR) or causing excessive $I^2R$ loss.
  2. **Mechanical Strength:** High tensile strength-to-weight ratio (e.g., ACSR, AAAC) to support long spans with acceptable sag.
  3. **Corona & Voltage Drop:** Diameter must be large enough to keep surface electric stress below $V_d$ (or use bundled conductors at EHV).
  4. **Environmental Conditions:** Corrosion resistance (e.g., AAAC in coastal/industrial zones), low ice/wind profile, and vibration resistance.
  5. **Cost & Economics:** Kelvin's Law—balance capital cost of conductor against capitalized energy losses.

#### 47. (p. 33, Q.1 (b) — EEE 3111, CT-3 (A sec)) Sag and Tension Calculation: i) Derive the formula for sag in a transmission line between two supports of equal height. ii) A conductor spans a distance of $300\text{ meters}$ between two towers of equal height, and the tension in the conductor is $2500\text{ N}$. Calculate the sag if the weight of the conductor per meter is $0.5\text{ N/m}$

- **(i) Derivation:** → *See Q.38 above.*
- **(ii) Calculation:**
  $$S = \frac{wL^2}{8T} = \frac{0.5 \times 300^2}{8 \times 2500} = \mathbf{2.25\text{ m}}$$

#### 48. (p. 33, Q.1 (c) — EEE 3111, CT-3 (A sec)) Environmental Factors Affecting Design: Discuss how environmental factors such as wind and ice loading impact the mechanical design of overhead lines and how these factors influence safety and reliability.

- **Ice Loading:** Adds vertical weight $W_i = \rho_{\text{ice}}\pi t(d + t)$, increasing sag and conductor tension; uneven ice shedding causes conductor galloping and phase-to-phase faults.
- **Wind Loading:** Applies horizontal force $W_w = P_w(d + 2t)$, swinging insulators/conductors sideways (requiring wider tower clearances) and inducing aeolian vibration (mitigated by Stockbridge dampers).
- **Temperature Variations:** Low temperature contracts conductors, raising tension (worst-case tension check); high temperature increases sag, reducing ground clearance (worst-case clearance check).
- **Safety & Reliability Impact:** Lines are designed using worst-case combined loading (ice + wind at minimum temperature) with an adequate factor of safety ($\ge 2$) to prevent outages and structural collapse.
