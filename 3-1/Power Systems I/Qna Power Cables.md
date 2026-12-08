### EEE 3111 — Power Cables (QnA)

**Syllabus:** Construction of cable, Classification of cables, Insulation resistance, Dielectric stress, Capacitance of the cables, Charging current, KVAR due to capacitive current, Measurement of capacitance of a cable, Dielectric losses and heating, Skin effect, Proximity effect, Thermal breakdown, Testing of insulated cables, Kelvin’s law, Economic conductor section, Limitations.

> **Questions:** [[Q Power Cables]]


    3, 4, 5, 33, 35
---

### **Construction, Classification, Requirements & Comparison with Overhead Lines**

> [!abstract]- Core Concepts: Construction, Classification, Requirements & Comparison with Overhead Lines
> - **Cable Layers (inside-out):** Core/Conductor $\rightarrow$ Insulation $\rightarrow$ Metallic Sheath (lead/Al, moisture barrier) $\rightarrow$ Bedding (jute/hessian) $\rightarrow$ Armouring (steel wire/tape, mechanical protection) $\rightarrow$ Serving (outer weatherproof layer).
> - **Voltage Classification:** LT ($\le 1\text{ kV}$), HT ($1\text{–}11\text{ kV}$), Super-Tension ($22\text{–}33\text{ kV}$), EHT ($33\text{–}66\text{ kV}$), Extra Super Voltage ($>132\text{ kV}$).
> - **Overhead vs. Underground:** Underground cables have **no weather/lightning exposure**, better aesthetics, and lower inductance, but suffer from **high capital cost**, **high capacitance/charging current**, **heat dissipation limits**, and **dielectric stress/breakdown** at EHV ($\ge 400\text{ kV}$).

#### 1. **(p. 18, Q.6 (a) — Odd Semester Exam 2023 (20 Series))** Write down the advantages of underground cables, and also explain the Vulcanization in V.I.R. *(Exact duplicate also on: p. 14, Q.6 (a) (Topic-Wise PYQ, Series 20))*

- **Advantages of Underground Cables:**
  1. **Weather & Lightning Immunity:** Protected from storms, wind, ice, birds, and direct lightning strikes.
  2. **Low Maintenance & Fewer Faults:** Lower probability of transient faults and minimal routine maintenance.
  3. **Public Safety & Aesthetics:** No unsightly poles/towers; safe in densely populated urban areas.
  4. **Low Voltage Drop:** Smaller conductor spacing gives much lower inductance than overhead lines.
- **Vulcanization in V.I.R. (Vulcanized India Rubber):**
  - Pure India rubber is soft, sticky when warm, brittle when cold, and absorbs moisture.
  - **Vulcanization** is the chemical process of heating pure rubber with **3–5% sulfur** (and additives like zinc oxide) at **$130^\circ\text{C}–150^\circ\text{C}$**.
  - Sulfur forms **cross-links** between polymer chains, giving V.I.R. **high mechanical strength, elasticity, heat resistance, moisture resistance, and high dielectric strength**. *(Note: Conductors are tinned to prevent sulfur from corroding copper.)*

#### 2. **(p. 19, Q.6 a) — Odd Semester Exam 2021 (EEE 4141))** Write down the advantages and disadvantages of underground cables and classify it briefly. *(Exact duplicate also on: p. 14, Q.6 a) (Topic-Wise PYQ, Series 17))*

- **Advantages:** *(See Q.1 above — weather immunity, safety, aesthetics, low maintenance, low inductance.)*
- **Disadvantages:**
  1. **High Initial Cost:** 5–10 times more expensive than overhead lines (insulation + trenching).
  2. **High Charging Current:** Large capacitance limits maximum transmission distance.
  3. **Fault Location & Repair:** Hard to locate and slow/expensive to excavate and splice.
  4. **Lower Thermal Limit:** Poor heat dissipation in soil limits current capacity.
- **Brief Classification:**
  - **By Voltage:** LT ($\le 1\text{ kV}$), HT ($\le 11\text{ kV}$), ST ($22\text{–}33\text{ kV}$), EHT ($33\text{–}66\text{ kV}$), Extra Super Voltage ($>132\text{ kV}$).
  - **By Cores:** Single-core, 2-core, 3-core, 3.5-core, 4-core.
  - **By Insulation:** PVC, XLPE, Paper-insulated (PILC), V.I.R., Oil-filled/Gas-pressure.

#### 3. **(p. 22, Q.7 (a) — Odd Semester Exam 2020 (EEE-4141))** Give a comparative study of overhead high voltage power transmission line and underground high voltage cables. *(Exact duplicate also on: p. 15, Q.7 (a) (Topic-Wise PYQ, Series 16))*

| Parameter | Overhead Line | Underground Cable |
|---|---|---|
| **Initial Cost** | Low | Very high (5–10×) |
| **Insulation** | Air (free) + porcelain/glass insulators | Solid/oil/XLPE insulation (costly) |
| **Charging Current ($I_C$)** | Low (large spacing) | Very high (small spacing, $\varepsilon_r \approx 3\text{–}4$) |
| **Voltage Limit** | Up to $765\text{ kV}–1200\text{ kV}$ | Practical limit $\sim 400\text{–}500\text{ kV}$ (short lengths) |
| **Heat Dissipation** | Excellent (open air) | Poor (soil thermal resistance) |
| **Faults & Repair** | More frequent faults, easy/fast repair | Rare faults, slow/costly repair |
| **Safety & Aesthetics** | Hazardous in cities, unsightly | Very safe, hidden underground |

#### 4. **(p. 25, Q.2 (c) — Odd Semester Exam 2018 (EEE 4141))** Compare the merits and demerits of underground system versus over ground system. Mention some commonly used insulating materials for cables.

- **Comparison:** → *See Q.2 and Q.3 above.*
- **Commonly Used Insulating Materials:**
  1. **XLPE (Cross-Linked Polyethylene)** — most common modern HT/EHV insulation.
  2. **PVC (Polyvinyl Chloride)** — common for LT/domestic cables.
  3. **Impregnated Paper (PILC)** — traditional HT/EHT cables.
  4. **V.I.R. (Vulcanized India Rubber)** — older flexible/LT wiring.
  5. **Varnished Cambric** and **EPR (Ethylene Propylene Rubber)**.

#### 5. **(p. 26, Q.5 (c) — Odd Semester Exam 2018 (EEE 4141))** Overhead system can be operated at 400 KV or above but underground system offers problems at such voltages. Explain why?.

1. **Excessive Dielectric Stress:** Insulation thickness must be huge to keep $g_{\max} = \frac{2V}{d\ln(D/d)}$ below breakdown, making the cable bulky, stiff, and hard to manufacture/install.
2. **Huge Charging Current & Limited Critical Length:** High capacitance ($C \propto \varepsilon_r$) draws massive charging current ($I_C = \omega C V$). At 400 kV, $I_C$ can equal the cable's thermal current rating within **20–40 km**, leaving zero capacity for real power!
3. **High Dielectric Losses:** $P_d = \omega C V^2 \tan\delta$ increases with $V^2$, causing severe heating and **thermal runaway/breakdown**.
4. **Prohibitive Cost & Jointing Complexity:** Cost rises exponentially with voltage, and EHV cable joints/terminations are complex and prone to partial discharge.

#### 6. **(p. 27, Q.4 (a) — Odd Semester Exam 2017 (EEE 4141))** What are the requirements of underground cable? Prove that in a single core underground cable $\frac{g_{\max}}{g_{\min}} = \frac{D}{d}$ where the symbols have their usual meanings.

- **Requirements of Insulating Material / Cable:**
  - High insulation resistance and high dielectric strength.
  - Low permittivity ($\varepsilon_r$) and low dielectric loss ($\tan\delta$).
  - Non-hygroscopic (moisture-proof), chemically inert, non-inflammable, and mechanically flexible/strong.
- **Proof of $\frac{g_{\max}}{g_{\min}} = \frac{D}{d}$:**
  - For a single-core cable of conductor diameter $d$ ($r = d/2$) and inner sheath diameter $D$ ($R = D/2$) carrying charge $q$ per unit length, Gauss's law gives the electric field at radius $x$ ($r \le x \le R$):
    $$g_x = \frac{q}{2\pi \varepsilon_0 \varepsilon_r x}$$
  - Integrating $g_x$ from $r$ to $R$ gives the potential difference $V$:
    $$V = \int_r^R \frac{q}{2\pi \varepsilon_0 \varepsilon_r x}\,dx = \frac{q}{2\pi \varepsilon_0 \varepsilon_r}\ln\left(\frac{R}{r}\right) = \frac{q}{2\pi \varepsilon_0 \varepsilon_r}\ln\left(\frac{D}{d}\right) \implies \frac{q}{2\pi \varepsilon_0 \varepsilon_r} = \frac{V}{\ln(D/d)}$$
  - Substituting back into $g_x$: $g_x = \frac{V}{x \ln(D/d)}$. Since $g_x \propto \frac{1}{x}$:
    - Maximum stress occurs at the **conductor surface** ($x = r = d/2$): $g_{\max} = \frac{2V}{d \ln(D/d)}$.
    - Minimum stress occurs at the **sheath inner surface** ($x = R = D/2$): $g_{\min} = \frac{2V}{D \ln(D/d)}$.
  - Dividing the two:
    $$\frac{g_{\max}}{g_{\min}} = \frac{2V / [d \ln(D/d)]}{2V / [D \ln(D/d)]} = \frac{D}{d} \quad \text{(Proved)}$$

#### 7. **(p. 29, Q.4 (a) — 7th Semester Exam 2016 (EEE 4141))** What are the most general criterion for the classification of cables? Sketch the single core low tension cable and label the various parts.

- **General Criteria for Classification:**
  1. **Operating Voltage** (LT, HT, ST, EHT, Extra Super Voltage)
  2. **Number of Conductors/Cores** (1-core, 2-core, 3-core, 3.5-core, 4-core)
  3. **Type of Insulating Material** (PVC, XLPE, PILC, V.I.R., Oil/Gas-filled)
  4. **Construction / Screening** (Belted, Screened/H-type, SL-type, Pressure cables)
- **Sketch of Single-Core Low-Tension Cable (Concentric Cross-Section):**
  ```
      +-----------------------------------+
      |  Serving (Outer Hessian/PVC)      |
      |   +---------------------------+   |
      |   |  Armouring (Steel Wire)   |   |
      |   |   +-------------------+   |   |
      |   |   | Bedding (Jute)    |   |   |
      |   |   |   +-----------+   |   |   |
      |   |   |   | Lead      |   |   |   |
      |   |   |   | Sheath    |   |   |   |
      |   |   |   |  +-----+  |   |   |   |
      |   |   |   |  |Insul|  |   |   |   |
      |   |   |   |  | (O) |  |   |   |   |  <-- O = Stranded Cu/Al Core
      |   |   |   |  +-----+  |   |   |   |
      |   |   |   +-----------+   |   |   |
      |   |   +-------------------+   |   |
      |   +---------------------------+   |
      +-----------------------------------+
  ```

#### 8. **(p. 31, Q.1 (part 1) — Class Test: 02, EEE 3111)** Discuss the applications of underground cables. *(Continued with grading problem below)*

- **Applications of Underground Cables:**
  1. **Urban & Densely Populated Areas:** Safe, space-saving power distribution where overhead lines are impractical.
  2. **Submarine & River Crossings:** Powering islands, offshore oil/wind platforms, and cross-channel interconnectors.
  3. **Industrial Plants & Substations:** High-reliability feeders protected from cranes, dust, and corrosive fumes.
  4. **Airports & Bridges:** Where overhead towers pose aviation hazards or structural constraints.

#### 9. **(p. 32, Q.1 (part 1) — Class Test: 02, EEE 3111 (Bsec))** Explain the vulcanisation process of V.I.R in brief. *(Continued with economical conductor diameter below)*

→ *See Q.1 (second part) above.*

---

### **Insulation Resistance, Dielectric Stress, Grading & Economical Conductor Size**

> [!abstract]- Core Concepts: Insulation Resistance, Dielectric Stress, Grading & Economical Conductor Size
> - **Insulation Resistance:** $R_i = \frac{\rho}{2\pi l}\ln\left(\frac{D}{d}\right)$ ($\propto \frac{1}{l}$, inversely proportional to length).
> - **Dielectric Stress:** $g_x = \frac{V}{x \ln(D/d)}$, so $g_{\max} = \frac{2V}{d\ln(D/d)}$ and $\frac{g_{\max}}{g_{\min}} = \frac{D}{d}$.
> - **Most Economical Conductor Diameter:** Minimizing $g_{\max}$ for fixed $D$ and $V$ gives $\ln(D/d) = 1 \implies \mathbf{d = \frac{D}{e} = \frac{D}{2.718}}$, where $g_{\max} = \frac{2V}{d}$.
> - **Cable Grading** (making stress uniform across insulation):
>   - **Capacitance Grading:** Use layers of different permittivities ($\varepsilon_1 > \varepsilon_2 > \dots$) such that $\varepsilon_1 r = \varepsilon_2 r_1 = \dots$ for equal $g_{\max}$.
>   - **Intersheath Grading:** Insert metallic intersheaths at radii $r_1, r_2$ held at fixed potentials $V_1, V_2$. For equal $g_{\max}$ & $g_{\min}$ in $n$ layers, $\alpha = (D/d)^{1/n}$.

#### 10. **(p. 14, Q.6 a) — Topic-Wise PYQ, Series 21)** Show that the most economical conductor diameter is $d = D/2.718$, where the symbols have their usual meaning.

- For a fixed sheath diameter $D$ and operating voltage $V$, the maximum dielectric stress at the conductor surface is:
  $$g_{\max} = \frac{2V}{d \ln(D/d)}$$
- For minimum insulation thickness (most economical cable), $g_{\max}$ must be **minimized** with respect to $d$, which means maximizing $f(d) = d \ln(D/d)$:
  $$\frac{d}{dd}\left[d \ln\left(\frac{D}{d}\right)\right] = \ln\left(\frac{D}{d}\right) + d \cdot \left(-\frac{1}{d}\right) = \ln\left(\frac{D}{d}\right) - 1 = 0$$
  $$\ln\left(\frac{D}{d}\right) = 1 \implies \frac{D}{d} = e = 2.718 \implies d = \frac{D}{2.718} \quad \text{(Proved)}$$

#### 11. **(p. 18, Q.5 (b) — Odd Semester Exam 2023 (20 Series))** Show that, $\frac{g_{\max}}{g_{\min}} = \frac{D}{d}$ where symbols have their usual meanings. *(Exact duplicate also on: p. 14, (b) (Topic-Wise PYQ, Series 20))*

→ *See Q.6 (second part) above.*

#### 12. **(p. 18, Q.5 (c) — Odd Semester Exam 2023 (20 Series))** Define capacitance grading. Show that the most economical conductor diameter is $d = \frac{D}{2.718}$, where symbols have their usual meanings. *(Exact duplicate also on: p. 14, (c) (Topic-Wise PYQ, Series 20))*

- **Capacitance Grading:** The process of achieving uniform dielectric stress distribution in a cable by using **two or more layers of different insulating materials** with **decreasing relative permittivities** ($\varepsilon_1 > \varepsilon_2 > \varepsilon_3$) from the conductor outward. Since $g_x \propto \frac{1}{\varepsilon_r x}$, higher $\varepsilon_r$ near the core lowers the stress there.
- **Most Economical Diameter Proof:** → *See Q.10 above.*

#### 13. **(p. 18, Q.6 (b) — Odd Semester Exam 2023 (20 Series))** Why grading of cables is necessary? A single-core $66\text{ kV}$ working on 3-phase system has a conductor diameter of $2\text{ cm}$ and a sheath of inside diameter of $5.3\text{ cm}$. If two inter-sheaths are introduced in such a way that the stress varies between the same maximum and minimum in the three layers, find; (i) positions of inter-sheaths (ii) voltage on the inter-sheaths (iii)maximum and minimum stress. *(Exact duplicate also on: p. 14, Q.6 (b) (Topic-Wise PYQ, Series 20))*

- **Why Grading is Necessary:** In an ungraded cable, stress is highest at the core and lowest at the sheath ($g_{\max}/g_{\min} = D/d$). To avoid breakdown near the core, thick insulation is wasted at the outer layers. Grading equalizes stress, reducing insulation thickness and cable size.
- **Given:** $V_{\text{ph}} = \frac{66}{\sqrt{3}} = 38.105\text{ kV}$ (rms), $d = 2\text{ cm}$, $D = 5.3\text{ cm}$, $n = 3$ layers.
- **(i) Positions of Intersheaths:**
  - For equal $g_{\max}$ and equal $g_{\min}$ in all 3 layers, the diameter ratios must be equal: $\frac{d_1}{d} = \frac{d_2}{d_1} = \frac{D}{d_2} = \alpha$, so $\alpha^3 = \frac{D}{d}$.
  $$\alpha = \left(\frac{D}{d}\right)^{1/3} = \left(\frac{5.3}{2}\right)^{1/3} = (2.65)^{1/3} = 1.3838$$
  $$d_1 = \alpha d = 1.3838 \times 2 = \mathbf{2.768\text{ cm}}, \qquad d_2 = \alpha d_1 = 1.3838 \times 2.768 = \mathbf{3.830\text{ cm}}$$
- **(ii) Voltage on the Intersheaths:**
  - Let $V_1', V_2', V_3'$ be the voltages across the 3 layers. Equal $g_{\max} = \frac{V_1'}{r\ln\alpha} = \frac{V_2'}{r_1\ln\alpha} = \frac{V_3'}{r_2\ln\alpha}$ gives $V_2' = \alpha V_1'$ and $V_3' = \alpha^2 V_1'$.
  - Since $V_{\text{ph}} = V_1' + V_2' + V_3' = V_1'(1 + \alpha + \alpha^2)$:
    $$V_1' = \frac{38.105}{1 + 1.3838 + (1.3838)^2} = \frac{38.105}{4.2987} = 8.864\text{ kV}$$
  - $V_1 = V_{\text{ph}} - V_1' = 38.105 - 8.864 = \mathbf{29.24\text{ kV}}$ (rms) *(or $41.35\text{ kV}$ peak)*.
  - $V_2 = V_1 - \alpha V_1' = 29.241 - 1.3838(8.864) = 29.241 - 12.266 = \mathbf{16.97\text{ kV}}$ (rms) *(or $24.01\text{ kV}$ peak)*.
- **(iii) Maximum & Minimum Stress:**
  $$g_{\max} = \frac{V_1'}{r \ln\alpha} = \frac{8.864}{1 \times \ln(1.3838)} = \frac{8.864}{0.3248} = \mathbf{27.29\text{ kV/cm}}\text{ (rms)} \quad (\text{or } 38.59\text{ kV/cm peak})$$
  $$g_{\min} = \frac{g_{\max}}{\alpha} = \frac{27.29}{1.3838} = \mathbf{19.72\text{ kV/cm}}\text{ (rms)} \quad (\text{or } 27.89\text{ kV/cm peak})$$

#### 14. **(p. 19, Q.6 b) — Odd Semester Exam 2021 (EEE 4141))** "The most economical conductor diameter is, $d = D/2.718$" –Show the justification of this statement and explain the ways of achieving this without excessive copper usage. *(Exact duplicate also on: p. 14, Q.6 b) (Topic-Wise PYQ, Series 17))*

- **Proof:** → *See Q.10 above.*
- **Ways to Achieve $d = D/2.718$ Without Excessive Copper:**
  - If the required current-carrying conductor diameter $d_{\text{req}} < D/2.718$, increasing solid copper to $d$ wastes copper. Instead, we artificially increase the outer diameter $d$ using:
    1. **Hollow copper/aluminium conductor** (oil-filled cables also use the hollow duct for oil).
    2. **Aluminium/hemp/paper core filler** with copper strands laid around it.
    3. **Lead sheath over stranded copper** to bring the effective diameter up to $D/2.718$.

#### 15. **(p. 19, Q.6 c) — Odd Semester Exam 2021 (EEE 4141))** Define capacitance grading. A single core cable for use on $11\text{ kV}$, $50\text{ Hz}$ system has conductor area of $0.063\text{ m}^2$ and the internal sheath diameter is $0.24\text{ m}$. The permittivity of the dielectric used in the cable is $3.5$. Calculate the (i) maximum and minimum electrostatic stress in the cable and (ii) capaciatnce of the cable per meter length. *(Exact duplicate also on: p. 14–15, Q.6 c) (Topic-Wise PYQ, Series 17))*

- **Capacitance Grading:** → *See Q.12 above.*
- **Note on Given Data:** Using $A = 0.063\text{ m}^2$ directly gives $d = \sqrt{4A/\pi} = 0.283\text{ m} > D = 0.24\text{ m}$ (physically impossible; likely a paper typo for $A = 0.0063\text{ m}^2 = 63\text{ cm}^2$, or $0.63\text{ cm}^2$). Solving with $A = 0.0063\text{ m}^2$:
  - $r = \sqrt{\frac{A}{\pi}} = \sqrt{\frac{0.0063}{\pi}} = 0.04478\text{ m} \implies d = 2r = 0.08956\text{ m}$, $R = \frac{D}{2} = 0.12\text{ m}$, and $\ln(D/d) = \ln(0.24/0.08956) = 0.9857$.
  - $V = 11\text{ kV}$ (or $11/\sqrt{3} = 6.351\text{ kV}$ if 3-phase; using $V = 11\text{ kV}$ single-core):
    - **(i)** $g_{\max} = \frac{V}{r \ln(D/d)} = \frac{11}{0.04478 \times 0.9857} = \mathbf{249.2\text{ kV/m}}$ ($2.49\text{ kV/cm}$); $g_{\min} = g_{\max}\frac{d}{D} = 249.2 \times \frac{0.08956}{0.24} = \mathbf{93.0\text{ kV/m}}$.
    - **(ii)** $C/l = \frac{2\pi \varepsilon_0 \varepsilon_r}{\ln(D/d)} = \frac{2\pi \times 8.854\times 10^{-12} \times 3.5}{0.9857} = \mathbf{1.975 \times 10^{-10}\text{ F/m}}$ ($0.198\text{ nF/m}$).

#### 16. **(p. 22, Q.7 (b) — Odd Semester Exam 2020 (EEE-4141))** Prove that dielectric stress is maximum at the conductor surface of the underground cable. *(Exact duplicate also on: p. 15, (b) (Topic-Wise PYQ, Series 16))*

- Consider a single-core cable with core radius $r$ and sheath inner radius $R$, carrying charge $q$ per unit length. By Gauss's Law at radius $x$ ($r \le x \le R$):
  $$E_x = g_x = \frac{q}{2\pi \varepsilon_0 \varepsilon_r x}$$
- Integrating from $r$ to $R$: $V = \int_r^R g_x\,dx = \frac{q}{2\pi\varepsilon_0\varepsilon_r}\ln\left(\frac{R}{r}\right) \implies g_x = \frac{V}{x\ln(R/r)}$.
- Since $V$, $R$, and $r$ are constants, $g_x \propto \frac{1}{x}$. Thus, $g_x$ is **maximum where $x$ is minimum**, i.e., at the **conductor surface ($x = r = d/2$)**.

#### 17. **(p. 23, Q.3 (a) — Odd Semester Exam 2019 (EEE 4141))** Prove that $\frac{g_{\max}}{g_{\min}}$ is a single -core cable is equal to $D/d$. Where $g_{\max}$ and $g_{\min}$ are maximum and minimum stress, D is the intersheath diameter and d is the core diameter. *(Exact duplicate also on: p. 15, Q.3 (a) (Topic-Wise PYQ, Series 15))*

→ *See Q.6 (second part) above.*

#### 18. **(p. 23, Q.3 (d) — Odd Semester Exam 2019 (EEE 4141))** A single-core cable of conductor diameter $2\text{ cm}$ and lead sheath of diameter $5.3\text{ cm}$ is to be used on a $66\text{ KV}$ three phase system. Two intersheaths of diameter $3.1\text{ cm}$ and $4.2\text{ cm}$ are introduced between the core and lead sheath. If the maximum stress in the layers is same, find the voltage on the intersheaths. *(Exact duplicate also on: p. 15, (d) [Q.3] (Topic-Wise PYQ, Series 15))*

- **Given:** $V_{\text{ph}} = \frac{66}{\sqrt{3}} = 38.105\text{ kV}$ (rms), $d = 2\text{ cm}$, $d_1 = 3.1\text{ cm}$, $d_2 = 4.2\text{ cm}$, $D = 5.3\text{ cm}$.
- **Equal Maximum Stress Condition:**
  $$g_{\max} = \frac{V_{\text{ph}} - V_1}{r \ln(d_1/d)} = \frac{V_1 - V_2}{r_1 \ln(d_2/d_1)} = \frac{V_2}{r_2 \ln(D/d_2)}$$
  - $k_1 = r\ln(d_1/d) = 1.0 \ln(3.1/2.0) = 0.4383\text{ cm}$
  - $k_2 = r_1\ln(d_2/d_1) = 1.55 \ln(4.2/3.1) = 0.4707\text{ cm}$
  - $k_3 = r_2\ln(D/d_2) = 2.1 \ln(5.3/4.2) = 0.4885\text{ cm}$
  - Summing layer voltages: $V_{\text{ph}} = (V_{\text{ph}} - V_1) + (V_1 - V_2) + V_2 = g_{\max}(k_1 + k_2 + k_3)$:
    $$g_{\max} = \frac{38.105}{0.4383 + 0.4707 + 0.4885} = \frac{38.105}{1.3975} = 27.27\text{ kV/cm (rms)}$$
- **Voltages on Intersheaths:**
  - $V_2 = g_{\max} k_3 = 27.27 \times 0.4885 = \mathbf{13.32\text{ kV}}$ (rms) *(or $18.84\text{ kV}$ peak)*
  - $V_1 = g_{\max} (k_2 + k_3) = 27.27 \times (0.4707 + 0.4885) = \mathbf{26.16\text{ kV}}$ (rms) *(or $36.99\text{ kV}$ peak)*

#### 19. **(p. 25, Q.3 (b) — Odd Semester Exam 2018 (EEE 4141))** Prove that the most economical conductor size in an underground cable is $d = \frac{D}{2.718}$, where the symbols have their usual meaning.

→ *See Q.10 above.*

#### 20. **(p. 25, Q.3 (c) — Odd Semester Exam 2018 (EEE 4141))** A single core lead sheathed cable is graded by using three dielectrics of relative permittivity 5, 4, and 3 respectively. The conductor diameter is $2\text{ cm}$ and overall diameter is $8\text{ cm}$. If the three dielectrics are worked at the same maximum stress of $40\text{ KV/cm}$, find the safe working voltage of the cable.

- **Given:** $\varepsilon_1 = 5$, $\varepsilon_2 = 4$, $\varepsilon_3 = 3$, $r = 1\text{ cm}$, $R = 4\text{ cm}$, $g_{\max} = 40\text{ kV/cm}$ (peak).
- **Radii of Layers (for equal $g_{\max}$):** Since $g_{\max} = \frac{q}{2\pi\varepsilon_0 \varepsilon_1 r} = \frac{q}{2\pi\varepsilon_0 \varepsilon_2 r_1} = \frac{q}{2\pi\varepsilon_0 \varepsilon_3 r_2}$, we have $\varepsilon_1 r = \varepsilon_2 r_1 = \varepsilon_3 r_2$:
  $$r_1 = \frac{5 \times 1}{4} = 1.25\text{ cm}, \qquad r_2 = \frac{5 \times 1}{3} = 1.667\text{ cm}$$
- **Safe Working Voltage:**
  $$V_{\text{peak}} = g_{\max}\left[r\ln\left(\frac{r_1}{r}\right) + r_1\ln\left(\frac{r_2}{r_1}\right) + r_2\ln\left(\frac{R}{r_2}\right)\right]$$
  $$V_{\text{peak}} = 40\left[1\ln(1.25) + 1.25\ln\left(\frac{1.667}{1.25}\right) + 1.667\ln\left(\frac{4}{1.667}\right)\right] = 40\left[0.2231 + 1.25(0.2877) + 1.667(0.8755)\right]$$
  $$V_{\text{peak}} = 40(0.2231 + 0.3596 + 1.4591) = 40(2.0418) = \mathbf{81.67\text{ kV}}\text{ (peak)}$$
  $$V_{\text{rms}} = \frac{81.67}{\sqrt{2}} = \mathbf{57.75\text{ kV}}\text{ (rms)}$$

#### 21. **(p. 29, Q.3 (a) — 7th Semester Exam 2016 (EEE 4141))** What do you mean by grading of underground cable? What are the demerits of ungraded cable? How it can be overcome?

- **Grading of Cable:** The process of achieving uniform electrostatic stress distribution across the cable dielectric.
- **Demerits of Ungraded Cable:** Stress is maximum at the core and much lower at the sheath ($g_{\max}/g_{\min} = D/d$). Outer insulation is under-utilized, leading to **excessive insulation thickness, larger overall diameter, higher cost, and poor heat dissipation**.
- **How to Overcome:**
  1. **Capacitance Grading** (using multiple dielectric layers with $\varepsilon_1 > \varepsilon_2 > \dots$).
  2. **Intersheath Grading** (inserting metallic intersheaths held at fixed intermediate potentials).

#### 22. **(p. 29, Q.3 (b) — 7th Semester Exam 2016 (EEE 4141))** Show that maximum stress in a single core cable is $\frac{2V}{d\log_e\left(\frac{D}{d}\right)}$, where the symbols have their usual meaning.

→ *See Q.16 above (substituting $x = r = d/2$ and $R = D/2$ gives $g_{\max} = \frac{V}{(d/2)\ln(D/d)} = \frac{2V}{d\ln(D/d)}$).*

#### 23. **(p. 29, Q.3 (c) — 7th Semester Exam 2016 (EEE 4141))** A single core lead sheathed cable has a conductor diameter of $3\text{ cm}$, the diameter of cable being $9\text{ cm}$. The cable is graded by using dielectrics of relative permittivity 5 and 4, respectively with corresponding safe working stresses of $30\text{ kV/cm}$ and $20\text{ kV/cm}$. Calculate the radial thickness of each insulation and the safe working voltage of the cable.

- **Given:** $r = 1.5\text{ cm}$, $R = 4.5\text{ cm}$, $\varepsilon_1 = 5$, $g_{1\max} = 30\text{ kV/cm}$, $\varepsilon_2 = 4$, $g_{2\max} = 20\text{ kV/cm}$.
- **Interface Radius $r_1$:** Since the same core charge $q = 2\pi\varepsilon_0 \varepsilon_1 r g_{1\max} = 2\pi\varepsilon_0 \varepsilon_2 r_1 g_{2\max}$ passes through both layers, $\varepsilon_1 r g_{1\max} = \varepsilon_2 r_1 g_{2\max}$:
  $$5 \times 1.5 \times 30 = 4 \times r_1 \times 20 \implies r_1 = \frac{225}{80} = 2.8125\text{ cm}$$
- **Radial Thicknesses:**
  - Inner dielectric: $t_1 = r_1 - r = 2.8125 - 1.5 = \mathbf{1.3125\text{ cm}}$
  - Outer dielectric: $t_2 = R - r_1 = 4.5 - 2.8125 = \mathbf{1.6875\text{ cm}}$
- **Safe Working Voltage:**
  $$V_{\text{peak}} = g_{1\max} r \ln\left(\frac{r_1}{r}\right) + g_{2\max} r_1 \ln\left(\frac{R}{r_1}\right) = 30(1.5)\ln\left(\frac{2.8125}{1.5}\right) + 20(2.8125)\ln\left(\frac{4.5}{2.8125}\right)$$
  $$V_{\text{peak}} = 45(0.6286) + 56.25(0.4700) = 28.288 + 26.438 = \mathbf{54.73\text{ kV}}\text{ (peak)} \implies V_{\text{rms}} = \frac{54.73}{\sqrt{2}} = \mathbf{38.70\text{ kV}}\text{ (rms)}$$

#### 24. **(p. 29, Q.4 (d) — 7th Semester Exam 2016 (EEE 4141))** Show that the insulation resistance of a cable is inversely proportional to its length.

- Consider a cable of length $l$, core radius $r_1$, sheath inner radius $r_2$, and insulation resistivity $\rho$.
- For a thin cylindrical shell of radius $x$ and thickness $dx$, the radial current flows across area $A = 2\pi x l$, so its insulation resistance is:
  $$dR_i = \rho \frac{dx}{2\pi x l}$$
- Integrating from $r_1$ to $r_2$:
  $$R_i = \int_{r_1}^{r_2} \frac{\rho}{2\pi l} \frac{dx}{x} = \frac{\rho}{2\pi l} \ln\left(\frac{r_2}{r_1}\right) \implies R_i \propto \frac{1}{l} \quad \text{(Proved)}$$

#### 25. **(p. 31, Q.1 (part 2) — Class Test: 02, EEE 3111)** A single-core $66\text{ kV}$ cable working on 3 phase system has a conductor diameter of $2\text{ cm}$ and a sheath of inside diameter $5\text{ cm}$. If two intersheaths are introduced in such a way that the stress varies between the same maximum and minimum in the three layers, find (i) position of intersheaths, (ii) maximum and minimum stress.

- **Given:** $V_{\text{ph}} = \frac{66}{\sqrt{3}} = 38.105\text{ kV}$ (rms), $d = 2\text{ cm}$, $D = 5\text{ cm}$, $n = 3$.
- **(i) Positions:** $\alpha = (5/2)^{1/3} = 1.3572$.
  $$d_1 = 2 \times 1.3572 = \mathbf{2.714\text{ cm}}, \qquad d_2 = 2 \times (1.3572)^2 = \mathbf{3.684\text{ cm}}$$
- **(ii) Stresses:**
  $$V_1' = \frac{38.105}{1 + 1.3572 + (1.3572)^2} = \frac{38.105}{1 + 1.3572 + 1.8420} = \frac{38.105}{4.1992} = 9.074\text{ kV}$$
  $$g_{\max} = \frac{V_1'}{r \ln\alpha} = \frac{9.074}{1 \times \ln(1.3572)} = \frac{9.074}{0.3054} = \mathbf{29.71\text{ kV/cm}}\text{ (rms)}, \qquad g_{\min} = \frac{g_{\max}}{\alpha} = \frac{29.71}{1.3572} = \mathbf{21.89\text{ kV/cm}}\text{ (rms)}$$

#### 26. **(p. 32, Q.1 (part 2) — Class Test: 02, EEE 3111 (Bsec))** Show that, the most economical conductor diameter for an underground cable is, $d=D/2.718$, where the symbols have their usual meanings.

→ *See Q.10 above.*

#### 27. **(p. 32, Q.2 — Class Test: 02, EEE 3111 (Bsec))** A $66\text{ KV}$ single-core lead sheathed cable is graded by using two dielectrics of relative permittivity 5 and 3 respectively, thickness of each being $1\text{ cm}$. The core diameter is $2\text{ cm}$. Determine the maximum stress in the two dielectrics.

- **Given:** $r = 1\text{ cm}$, $r_1 = 1 + 1 = 2\text{ cm}$, $R = 2 + 1 = 3\text{ cm}$, $\varepsilon_1 = 5$, $\varepsilon_2 = 3$.
- **Formula:** Since $\varepsilon_1 r g_{1\max} = \varepsilon_2 r_1 g_{2\max} \implies g_{2\max} = \frac{\varepsilon_1 r}{\varepsilon_2 r_1} g_{1\max}$. Substituting into $V = g_{1\max} r \ln(r_1/r) + g_{2\max} r_1 \ln(R/r_1)$:
  $$V = g_{1\max} r \left[\ln\left(\frac{r_1}{r}\right) + \frac{\varepsilon_1}{\varepsilon_2}\ln\left(\frac{R}{r_1}\right)\right]$$
  - Bracket term: $1 \times \left[\ln(2) + \frac{5}{3}\ln(1.5)\right] = 0.6931 + 1.6667(0.4055) = 0.6931 + 0.6758 = 1.3689\text{ cm}$.
- **If $V = 66\text{ kV}$ (rms) applied to cable:**
  $$g_{1\max} = \frac{66}{1.3689} = \mathbf{48.21\text{ kV/cm}}, \qquad g_{2\max} = \frac{5 \times 1}{3 \times 2} \times 48.21 = \mathbf{40.18\text{ kV/cm}}$$
  *(Note: If $66\text{ kV}$ is 3-phase line voltage, $V_{\text{ph}} = 38.11\text{ kV}$, giving $g_{1\max} = 27.84\text{ kV/cm}$ and $g_{2\max} = 23.20\text{ kV/cm}$.)*

---

### **Capacitance, Measurement of Capacitance, Charging Current, Dielectric Losses & Thermal Limit**

> [!abstract]- Core Concepts: Capacitance, Measurement, Charging Current, Dielectric Losses & Thermal Limit
> - **Single-Core Capacitance:** $C = \frac{2\pi \varepsilon_0 \varepsilon_r l}{\ln(D/d)} = \frac{\varepsilon_r l}{41.4 \log_{10}(D/d)} \times 10^{-9}\text{ F}$.
> - **3-Core Cable Capacitance ($C_c$ = core-to-core, $C_e$ = core-to-earth):**
>   - Effective star capacitance per phase: $\mathbf{C_N = C_e + 3C_c}$.
>   - 3 cores bunched to sheath: $C_a = 3C_e \implies C_e = C_a/3$.
>   - 1 core vs. other 2 + sheath: $C_b = C_e + 2C_c$.
>   - 2 cores joined vs. 3rd core (sheath free): $C_2 = 2C_c + \frac{2}{3}C_e = \frac{2}{3}C_N$.
>   - 2 cores (sheath & 3rd core free): $C_1 = \frac{1}{2}C_N = \frac{1}{2}(C_e + 3C_c)$.
> - **Charging Current:** $I_C = 2\pi f C_N V_{\text{ph}}$.
> - **Dielectric Loss:** $P_d = \omega C V^2 \tan\delta$ (proportional to $V^2$).
> - **Thermal Limit:** $I = \sqrt{\frac{\Delta\theta - \Delta\theta_d}{n R (S_{\text{total}})}}$ (accounting for $I^2 R$ + dielectric losses vs. thermal resistances).

#### 28. **(p. 14, Q.7 a) — Topic-Wise PYQ, Series 21)** Identify the factors that influence the current carrying capacity of an underground cable and derive the general expression for permissible current loading considering thermal limit.

- **Factors Influencing Current Carrying Capacity:**
  1. Maximum permissible conductor temperature (e.g., $90^\circ\text{C}$ for XLPE).
  2. Ambient soil/air temperature and soil thermal resistivity.
  3. Depth of laying and spacing/grouping of adjacent cables.
  4. Thermal resistances of insulation, bedding/serving, and soil.
  5. Dielectric losses and sheath/armour eddy-current losses.
- **Derivation of Permissible Current ($I$):**
  - Let $\Delta\theta = \theta_{\max} - \theta_{\text{amb}}$ be the allowable temperature rise, $n$ = number of cores, $R$ = AC resistance per core per unit length, $W_d$ = dielectric loss, and $S = S_{\text{ins}} + S_{\text{sheath/serving}} + S_{\text{soil}}$ = total thermal resistance.
  - Under steady-state heat flow (ignoring dielectric loss or subtracting $\Delta\theta_d = W_d S_{\text{eff}}$):
    $$\Delta\theta - \Delta\theta_d = (n I^2 R)(1 + \lambda_1) S_{\text{total}}$$
    where $\lambda_1$ is the sheath loss factor.
  - Solving for permissible current:
    $$I = \sqrt{\frac{\Delta\theta - \Delta\theta_d}{n R (1 + \lambda_1) S_{\text{total}}}}$$

#### 29. **(p. 14, Q.7 b) — Topic-Wise PYQ, Series 21)** Explain the procedure measure both core-to-core capacitance (CC) and core-to-earth capacitance (CE) in a 3-core underground cable.

- Using a **Schering Bridge** (or capacitance bridge), two measurements are taken:
  1. **Test 1 (Three cores bunched together, measured against sheath):**
     - The three core-to-core capacitances $C_c$ are shorted out, leaving the three core-to-earth capacitances $C_e$ in parallel:
       $$C_a = 3C_e \implies \mathbf{C_e = \frac{C_a}{3}}$$
  2. **Test 2 (Two cores bunched with sheath, measured against the third core):**
     - Between the third core and the bunched pair + sheath, one $C_e$ and two $C_c$'s appear in parallel:
       $$C_b = C_e + 2C_c \implies \mathbf{C_c = \frac{C_b - C_e}{2} = \frac{3C_b - C_a}{6}}$$
- Effective per-phase capacitance is then $C_N = C_e + 3C_c$.

#### 30. **(p. 14, Q.7 c) — Topic-Wise PYQ, Series 21)** "The dielectric losses are proportional to the square of the voltage"- Justify this statement. Then explain the following two curves for cables- (i) Power factor Vs Temperature (ii) Power factor Vs Electric stuss

- **Justification ($P_d \propto V^2$):**
  - A cable dielectric behaves as a capacitor $C$ in parallel with a leakage resistance $R_i$ (or series loss angle $\delta$). The capacitive current is $I_C = \omega C V$.
  - The loss component is $I_R = I_C \tan\delta = \omega C V \tan\delta$.
  - Thus, dielectric power loss is:
    $$P_d = V I_R = \omega C V^2 \tan\delta \implies P_d \propto V^2 \quad \text{(Proved)}$$
- **(i) Power Factor ($\cos\phi$ or $\tan\delta$) vs. Temperature:**
  - Typically **U-shaped (V-curve)**: Initially decreases slightly as moisture/viscosity effects settle, reaches a minimum around $40^\circ\text{C}–60^\circ\text{C}$, and then **rises sharply at higher temperatures** due to increased ionic conduction and dipole mobility—which can trigger **thermal breakdown**.
- **(ii) Power Factor vs. Electric Stress:**
  - Remains nearly **constant** up to the **ionization inception stress**. Above this threshold, **internal voids ionize (partial discharge)**, causing $\tan\delta$ (power factor) to **rise steeply** with increasing electric stress.

#### 31. **(p. 18, Q.6 (c) — Odd Semester Exam 2023 (20 Series))** Find the core-core capacitance and core-earth capacitance for the given conditions, (i) The capacitance between two cores or lines is measured with the third core free-on connected to the sheath. (ii) Two conductor cores are joined and capacitance measured between them & remaining conductor. *(Exact duplicate also on: p. 14, Q.6 (c) (Topic-Wise PYQ, Series 20))*

- **(i) Between two cores (1 & 2) with 3rd core and sheath free (or 3rd connected to sheath):**
  - **If 3rd core and sheath are both free:** Between 1 and 2, there is direct $C_c$, plus two $C_c$'s in series via core 3 ($\frac{C_c}{2}$), plus two $C_e$'s in series via sheath ($\frac{C_e}{2}$):
    $$C_1 = C_c + \frac{C_c}{2} + \frac{C_e}{2} = \frac{1}{2}(C_e + 3C_c) = \frac{C_N}{2}$$
  - **If 3rd core is connected to sheath:** Between 1 and 2, $C_c$ is in parallel with $(C_c+C_e)$ in series with $(C_c+C_e)$, giving $C_1 = C_c + \frac{C_c + C_e}{2} = \frac{3C_c + C_e}{2} = \frac{C_N}{2}$. *(Same result!)*
- **(ii) Two cores (1 & 2) joined together, measured against 3rd core (3) with sheath free:**
  - Between $(1,2)$ and $3$: two $C_c$'s are in parallel ($2C_c$), and $2C_e$ (from cores 1 & 2 to sheath) is in series with $C_e$ (from sheath to core 3), giving $\frac{2C_e \cdot C_e}{2C_e + C_e} = \frac{2}{3}C_e$.
    $$C_2 = 2C_c + \frac{2}{3}C_e = \frac{2}{3}(3C_c + C_e) = \frac{2}{3}C_N$$
- *(Note: Since both $C_1 = \frac{1}{2}(C_e + 3C_c)$ and $C_2 = \frac{2}{3}(C_e + 3C_c)$ depend only on $C_N = C_e + 3C_c$, they determine $C_N$ directly, whereas separating $C_e$ and $C_c$ requires an earth/sheath test like $C_a = 3C_e$.)*

#### 32. **(p. 23, Q.3 (b) — Odd Semester Exam 2019 (EEE 4141))** Prove that capacitance of a single-core cable of $l$ meter is $C = \frac{\varepsilon_r l}{41.4 \log_{10} D/d} \times 10^{-9}\text{ F}$ where the symbols have their usual meanings. *(Exact duplicate also on: p. 15, (b) [Q.3] (Topic-Wise PYQ, Series 15))*

- For a single-core cable of length $l$, core radius $r = d/2$, sheath inner radius $R = D/2$, and charge $q$ C/m:
  $$E_x = \frac{q}{2\pi \varepsilon_0 \varepsilon_r x} \implies V = \int_r^R \frac{q}{2\pi \varepsilon_0 \varepsilon_r x}\,dx = \frac{q}{2\pi \varepsilon_0 \varepsilon_r} \ln\left(\frac{D}{d}\right)$$
- Total charge $Q = q l$, so capacitance $C = \frac{Q}{V} = \frac{2\pi \varepsilon_0 \varepsilon_r l}{\ln(D/d)}$.
- Substituting $\varepsilon_0 = 8.854 \times 10^{-12}\text{ F/m}$ and $\ln(D/d) = 2.3026 \log_{10}(D/d)$:
  $$C = \frac{2\pi \times 8.854 \times 10^{-12} \times \varepsilon_r l}{2.3026 \log_{10}(D/d)} = \frac{\varepsilon_r l}{41.4 \log_{10}(D/d)} \times 10^{-9}\text{ F} \quad \text{(Proved)}$$

#### 33. **(p. 25, Q.3 (a) — Odd Semester Exam 2018 (EEE 4141))** Why the capacitance of the underground cable is much more important than that of the overhead system? Explain the method of $C_c$ and $C_e$ measurements.

- **Why Cable Capacitance is Much More Important:**
  1. **Small spacing ($D/d$ is small)** between core and grounded sheath/other cores.
  2. **High relative permittivity** ($\varepsilon_r \approx 3\text{–}4$ vs. $1$ for air).
  - Thus, cable capacitance per km is **20–40 times higher** than overhead lines, causing huge **charging current** ($I_C = \omega C V$) that eats up thermal capacity and limits transmission length.
- **Measurement of $C_c$ and $C_e$:** → *See Q.29 above.*

#### 34. **(p. 27, Q.4 (c) — Odd Semester Exam 2017 (EEE 4141))** The capacitance per Km of a 3-phase cable are $0.63\ \mu\text{F}$ between the three cores bunched together and the sheath and $0.37\ \mu\text{F}$ between one core and the other two connected to the sheath. Calculate the charging current taken by $4\text{ Km}$ of this cable when connected to a 3-phase, $50\text{ Hz}$, $6600\text{ V}$ supply.

- **Given:** $C_a = 0.63\ \mu\text{F/km}$, $C_b = 0.37\ \mu\text{F/km}$, $l = 4\text{ km}$, $f = 50\text{ Hz}$, $V_L = 6600\text{ V}$.
- **Find $C_e$ and $C_c$:**
  - $3C_e = 0.63 \implies C_e = 0.21\ \mu\text{F/km}$.
  - $C_e + 2C_c = 0.37 \implies C_c = \frac{0.37 - 0.21}{2} = 0.08\ \mu\text{F/km}$.
- **Effective Per-Phase Capacitance ($4\text{ km}$):**
  $$C_N/\text{km} = C_e + 3C_c = 0.21 + 3(0.08) = 0.45\ \mu\text{F/km} \implies C_N = 0.45 \times 4 = 1.80\ \mu\text{F}$$
- **Charging Current:**
  $$I_C = 2\pi f C_N \frac{V_L}{\sqrt{3}} = 2\pi (50)(1.80 \times 10^{-6})\left(\frac{6600}{\sqrt{3}}\right) = \mathbf{2.15\text{ A}}$$

#### 35. **(p. 29, Q.4 (b) — 7th Semester Exam 2016 (EEE 4141))** Why are capacitances of a cable much more important than that of the overhead line?

→ *See Q.33 (first part) above.*

#### 36. **(p. 29, Q.4 (c) — 7th Semester Exam 2016 (EEE 4141))** What types of test can be undertaken to measure the earth and core capacitance of underground cable?

→ *See Q.29 above.*

#### 37. **(p. 31, Q.2 — Class Test: 02, EEE 3111)** Measure the capacitance of an underground cable when, (i) two cores are bunched with sheath and capacitance measured between them and third core, (ii) two cores joined, capacitance measured between them and third core.

- **(i) Two cores bunched with sheath, measured against 3rd core:**
  $$C_b = C_e + 2C_c$$
- **(ii) Two cores joined, measured against 3rd core (sheath free):**
  $$C_2 = 2C_c + \frac{2}{3}C_e = \frac{2}{3}(C_e + 3C_c) = \frac{2}{3}C_N$$
- Subtracting $C_2$ from $C_b$ to eliminate $C_c$:
  $$C_b - C_2 = (C_e + 2C_c) - \left(2C_c + \frac{2}{3}C_e\right) = \frac{1}{3}C_e \implies \mathbf{C_e = 3(C_b - C_2)}$$
  Substituting $C_e$ back into $C_b = C_e + 2C_c$ gives $\mathbf{C_c = \frac{C_b - C_e}{2}}$.
