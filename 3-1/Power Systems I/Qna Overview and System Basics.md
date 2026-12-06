# EEE 3111 — Overview and System Basics (QnA)

**Syllabus:** Power generation, Transmission, and Distribution, Single line diagram of power systems. *(Also includes per-unit representation, impedance diagrams, and substations from the Topic-Wise "System Basics" section.)*

> **Questions:** [[Q Overview and System Basics]]

---

### **Power Generation, Transmission, Distribution & Single-Line Diagrams**

> [!abstract]- Core Concepts: Power Generation, Transmission, Distribution & Single-Line Diagrams
> - **Structure of Power Systems:**
>   - **Generation:** Alternators generate AC power at $11\text{ kV}$ (or $10.5\text{–}15.75\text{ kV}$ / $21\text{ kV}$), stepped up for long-distance transmission to reduce $I^2R$ losses.
>   - **Transmission (Bangladesh Grid — PGCB):** Extra High Voltage (EHV) at $400\text{ kV}$ and $230\text{ kV}$, High Voltage (HV) primary transmission at $132\text{ kV}$.
>   - **Sub-transmission & Primary Distribution:** $33\text{ kV}$ (sub-transmission to $33/11\text{ kV}$ substations), $11\text{ kV}$ (primary distribution feeders).
>   - **Secondary / Tertiary Distribution:** $400\text{ V}$ (3-phase, 4-wire) / $230\text{ V}$ (1-phase) via $11/0.4\text{ kV}$ distribution transformers.
> - **Single-Line Diagram (SLD):** A simplified symbolic representation of a balanced 3-phase power system using standard symbols (generators, transformers, circuit breakers, isolators, buses, lines, loads) where a single line represents all three phases.
> - **Interconnected Grid:** Connects multiple generating stations and load centers in parallel to improve **reliability**, **reserve sharing**, **economic dispatch**, and **load factor**.

#### 1. (p. 2, Q.1 (a) — Topic-Wise PYQ, Series 21) Draw a typical single line diagram of the power system from generation to distribution with proper rating in Bangladesh.

- **Standard Voltage Hierarchy in Bangladesh:**
  - **Generation:** $11\text{ kV}$ (typical) or $15.75\text{ kV}$ / $21\text{ kV}$ at $50\text{ Hz}$.
  - **Step-Up Substation:** $11/132\text{ kV}$ or $11/230\text{ kV}$ (or $15.75/400\text{ kV}$).
  - **Primary Transmission (EHV/HV):** $400\text{ kV}$ / $230\text{ kV}$ / $132\text{ kV}$ (PGCB).
  - **Grid Substation (Step-Down):** $230/132\text{ kV}$ and $132/33\text{ kV}$.
  - **Sub-Transmission:** $33\text{ kV}$ lines feeding distribution utilities (BREB, DESCO, DPDC, NESCO, WZPDCL).
  - **Primary Distribution:** $33/11\text{ kV}$ substation $\rightarrow$ $11\text{ kV}$ feeders.
  - **Secondary Distribution:** $11/0.4\text{ kV}$ pole-mounted / pad-mounted transformer $\rightarrow$ $400\text{ V}$ (3-$\phi$) / $230\text{ V}$ (1-$\phi$) consumer service.

```text
[Generator: 11 kV, 50 Hz]
        │
  (Step-up Tx: 11/230 kV or 11/132 kV)
        │
═══ 230 kV / 400 kV Primary Transmission (PGCB) ═══
        │
  (Grid Tx: 230/132 kV)
        │
═══ 132 kV Secondary Transmission ═══
        │
  (Grid Tx: 132/33 kV)
        │
═══ 33 kV Sub-Transmission ═══
        │
  (Dist. Substation Tx: 33/11 kV)
        │
═══ 11 kV Primary Distribution ═══  ──► Industrial Loads (11 kV)
        │
  (Pole Tx: 11/0.4 kV)
        │
═══ 400 V (3-φ) / 230 V (1-φ) Secondary Distribution ═══ ──► Domestic/Commercial Loads
```

#### 2. (p. 17, Q.1 (a) — Odd Semester Exam 2023 (20 Series)) Draw a typical single-line diagram of the power system from generation to distribution with proper rating in Bangladesh. *(Exact duplicate also on: p. 2, Q.1 (a) (Topic-Wise PYQ, Series 20))*

→ *Very similar to Q.1 above — see answer to Q.1.*

#### 3. (p. 2, Q.1 (a) — Topic-Wise PYQ, Series 17) Why is interconnected power system important? Draw the single line diagram of a power system showing in detail from the generation to tertiary distribution, where various voltage levels should consider with respect to Bangladesh.

- **Importance of an Interconnected Power System:**
  1. **Increased Reliability:** If one generator or line fails, power is supplied from other stations via alternate paths.
  2. **Reduced Spinning Reserve:** Total reserve capacity required is much smaller than the sum of reserves needed for isolated systems.
  3. **Economic Operation:** Base-load plants (e.g., thermal/nuclear/combined cycle) run continuously at high efficiency while peak-load plants handle peaks.
  4. **Improved Load Factor & Diversity Factor:** Non-coincident peak demands across regions smooth out the overall load curve.
  5. **Exchange of Peak Loads:** Surplus power in one region can be wheeled to deficit areas.
- **Single-Line Diagram (Generation to Tertiary Distribution in Bangladesh):**
  → *See the voltage hierarchy and SLD in Q.1 above, noting that $11\text{ kV}$ is primary distribution, $400\text{ V}$ (3-$\phi$) is secondary distribution, and $230\text{ V}$ (1-$\phi$) service mains represent tertiary/consumer-level distribution.*

#### 4. (p. 2, Q.4 (b) — Topic-Wise PYQ, Series 17) Draw the single line diagram of 33/11 kV, $2\times14\text{ MVA}$ indoor substation which is controlled by BREB.

- **Key Components of a BREB $33/11\text{ kV}$, $2 \times 14\text{ MVA}$ Indoor Substation:**
  - **Incoming $33\text{ kV}$ Feeders (2 Nos.):** Lightning Arrester (LA) $\rightarrow$ Isolator with Earth Switch $\rightarrow$ Current Transformer (CT) $\rightarrow$ $33\text{ kV}$ Vacuum Circuit Breaker (VCB) $\rightarrow$ $33\text{ kV}$ Busbar (with PT and Bus Coupler).
  - **Power Transformers ($2 \times 10/14\text{ MVA}$, $33/11\text{ kV}$, $\Delta$-Y, ONAN/ONAF):** Protected on both $33\text{ kV}$ and $11\text{ kV}$ sides by VCBs, CTs, and differential/Buchholz relays.
  - **$11\text{ kV}$ Switchgear (Indoor Metal-Clad):** Incoming VCBs $\rightarrow$ $11\text{ kV}$ Busbar with Bus Coupler $\rightarrow$ Outgoing $11\text{ kV}$ Feeders (typically 6–8 feeders, each with VCB, CT, and relays) + Auxiliary Station Transformer ($11/0.4\text{ kV}$).

```text
33 kV Incomer-1 ──[LA]──[Isolator]──[CT]──[VCB]──┐
                                                 ├── 33 kV Busbar (with PT & Bus Coupler)
33 kV Incomer-2 ──[LA]──[Isolator]──[CT]──[VCB]──┘
                         │                │
                      [VCB/CT]         [VCB/CT]
                         │                │
                  [Tx-1: 10/14 MVA] [Tx-2: 10/14 MVA]
                    (33/11 kV)        (33/11 kV)
                         │                │
                      [VCB/CT]         [VCB/CT]
                         │                │
        ═══ 11 kV Busbar-1 ══[Bus Coupler]══ 11 kV Busbar-2 ═══
           │      │      │                  │      │      │
          F-1    F-2    F-3                F-4    F-5   Aux Tx (11/0.4 kV)
```

#### 5. (p. 2, Q.1 — Topic-Wise PYQ, Series 16) Define single line diagram of a power system. Draw the single line diagram of the Katakhali 50 MW peaking power plant.

- **Single-Line Diagram (SLD):** A diagrammatic representation of a 3-phase power system in which each 3-phase component (generator, transformer, transmission line, breaker, bus) is represented by a single line and standard graphical symbols, omitting neutral and return paths.
- **Katakhali 50 MW Peaking Power Plant (Rajshahi, BPDB):**
  - **Generation Units:** 6 Heavy Fuel Oil (HFO) engine-driven generators, each rated around $8.9\text{–}9.3\text{ MW}$ ($\approx 11\text{ kV}$, $50\text{ Hz}$) totaling $\approx 50\text{ MW}$ net output.
  - **Generator Switchgear:** Each unit feeds through a Generator Circuit Breaker (GCB) and CT/PT into an $11\text{ kV}$ Main Busbar.
  - **Step-Up Substation:** Two $11/33\text{ kV}$ (or $11/132\text{ kV}$ grid-tie) power transformers step up voltage for export to the $33\text{ kV}$ / $132\text{ kV}$ Katakhali Grid Substation via VCBs, isolators, and lightning arresters, plus a station auxiliary transformer ($11/0.4\text{ kV}$).

```text
[G1] [G2] [G3] [G4] [G5] [G6]   (6 x ~8.9 MW, 11 kV HFO Units)
  │    │    │    │    │    │
 [CB] [CB] [CB] [CB] [CB] [CB]
  └────┴────┴────┴────┴────┘
         ═══ 11 kV Busbar ═══
          │                │
        [VCB]            [VCB]
          │                │
     [Tx-1: 11/33 kV] [Tx-2: 11/33 kV]   (+ Aux Tx 11/0.4 kV)
          │                │
        [VCB]            [VCB]
          └───────┬────────┘
           [LA / Isolator]
                  │
       To Katakhali Grid Substation
```

#### 6. (p. 3, Q.1 (a) — Topic-Wise PYQ, Series 15) Define the one-line diagram. What is the importance of power system studies?

- **One-Line Diagram:** → *See definition of Single-Line Diagram in Q.5 above.*
- **Importance of Power System Studies:**
  1. **Load Flow (Power Flow) Studies:** Determine bus voltages, phase angles, real/reactive power flows, and line losses under normal steady-state conditions for planning and operation.
  2. **Short-Circuit (Fault) Studies:** Calculate fault currents to properly size circuit breakers, fuses, and set protective relays.
  3. **Stability Studies (Transient & Steady-State):** Ensure synchronous generators remain in synchronism following disturbances (faults, switching, sudden load changes).
  4. **Economic Dispatch & Contingency Analysis:** Minimize fuel/generation cost while maintaining $(N-1)$ security.

#### 7. (p. 4, (c) — Topic-Wise PYQ, Series 15) Describe the various equipments required for outdoor substation.

- **Major Equipment in an Outdoor Substation:**
  1. **Power Transformer:** Steps voltage up or down between transmission and distribution levels (equipped with conservator, breather, Buchholz relay, tap changer).
  2. **Circuit Breaker (CB):** Automatically interrupts normal load current and high fault currents (e.g., $\text{SF}_6$, Vacuum, Oil CBs).
  3. **Isolator (Disconnecting Switch):** Mechanically isolates equipment for maintenance under **no-load** conditions.
  4. **Instrument Transformers (CT & PT/CVT):** Step down high currents and voltages to safe levels ($1\text{ A}/5\text{ A}$, $110\text{ V}$) for metering and protective relaying.
  5. **Lightning Arrester (Surge Arrester):** Diverts high-voltage lightning and switching surges safely to ground.
  6. **Busbars & Insulators:** Rigid tubular or ACSR conductors supported on post/strain insulators to collect and distribute power.
  7. **Earthing Switch & Grounding Grid:** Discharges trapped charges and maintains safe step/touch potentials.
  8. **Wave Trap & Coupling Capacitor:** Used in PLCC (Power Line Carrier Communication) for high-frequency data/voice communication.

---

### **Per-Unit System, Transformer Representation & Impedance Diagrams**

> [!abstract]- Core Concepts: Per-Unit System, Transformer Representation & Impedance Diagrams
> - **Per-Unit (p.u.) Definition:**
>   $$\text{Quantity in p.u.} = \frac{\text{Actual Quantity}}{\text{Base Quantity}}$$
> - **Base Relationships (3-Phase):**
>   $$I_{\text{base}} = \frac{S_{\text{base},3\phi}}{\sqrt{3}\,V_{\text{base},L-L}}, \qquad Z_{\text{base}} = \frac{(V_{\text{base},L-L})^2}{S_{\text{base},3\phi}} = \frac{V_{\text{base},L-N}}{I_{\text{base}}}$$
> - **Change of Base Formula:**
>   $$Z_{\text{pu,new}} = Z_{\text{pu,old}} \times \left(\frac{S_{\text{base,new}}}{S_{\text{base,old}}}\right) \times \left(\frac{V_{\text{base,old}}}{V_{\text{base,new}}}\right)^2$$
> - **Transformer Base Voltage Rule:** Across a transformer with turns ratio $a = V_1/V_2$, base voltages scale by the transformer voltage ratio: $V_{\text{base},2} = V_{\text{base},1} \cdot (V_{2,\text{rated}} / V_{1,\text{rated}})$.
> - **Impedance Diagram Assumptions:** Neglect shunt magnetizing branches of transformers, line charging capacitances, and static loads (unless specified); represent generators/motors as an EMF behind subtransient/transient reactance $X_d''$.

#### 8. (p. 2, Q.1 (a) — Topic-Wise PYQ, Series 18) What is the per-unit system and single line diagram of a power system? Prove that per-unit impedance of a transformer is the same whether computed from primary or secondary side.

- **Per-Unit System:** A normalized system where every electrical quantity (voltage, current, power, impedance) is expressed as a dimensionless fraction of a chosen base value.
- **Single-Line Diagram:** → *See Q.5 above.*
- **Proof ($Z_{\text{pu,primary}} = Z_{\text{pu,secondary}}$):**
  Let a single-phase transformer have rated voltage ratio $V_1 / V_2 = N_1 / N_2 = a$, and base power $S_{\text{base}}$.
  Choose primary base voltage $V_{B1}$; then secondary base voltage is $V_{B2} = V_{B1} / a$.
  - **Base impedances:**
    $$Z_{B1} = \frac{V_{B1}^2}{S_{\text{base}}}, \qquad Z_{B2} = \frac{V_{B2}^2}{S_{\text{base}}} = \frac{V_{B1}^2}{a^2 S_{\text{base}}} = \frac{Z_{B1}}{a^2}$$
  - **Actual equivalent impedance referred to primary ($Z_1$) and secondary ($Z_2$):**
    Since $V_2 = V_1/a$ and $I_2 = a I_1$, we have:
    $$Z_2 = \frac{V_2}{I_2} = \frac{V_1/a}{a I_1} = \frac{Z_1}{a^2}$$
  - **Per-unit impedance on primary and secondary sides:**
    $$Z_{\text{pu},1} = \frac{Z_1}{Z_{B1}}, \qquad Z_{\text{pu},2} = \frac{Z_2}{Z_{B2}} = \frac{Z_1 / a^2}{Z_{B1} / a^2} = \frac{Z_1}{Z_{B1}} = Z_{\text{pu},1}$$
  Hence, the per-unit impedance is identical on both sides of the transformer.

#### 9. (p. 2, (b) — Topic-Wise PYQ, Series 18) `[...]` how an existing power system network's Y-bus matrix gets `[...]` Explain mathematically how an `[...]` affected when transmission is added to the network.

*(Note: The prompt asks about how adding a transmission line affects an existing network's $Y_{\text{bus}}$ matrix.)*
- **Mathematical Effect of Adding a Transmission Line:**
  Suppose a new transmission line of primitive admittance $y_{pq} = \frac{1}{z_{pq}}$ (and optional half-line charging admittance $y_{pq,0}/2$ at each end) is added between existing buses $p$ and $q$ of an $n$-bus network:
  1. **If $p$ and $q$ are both existing buses:**
     - **Diagonal elements** $Y_{pp}$ and $Y_{qq}$ increase by $(y_{pq} + y_{pq,0}/2)$:
       $$Y_{pp}^{\text{new}} = Y_{pp}^{\text{old}} + y_{pq} + \frac{y_{pq,0}}{2}, \qquad Y_{qq}^{\text{new}} = Y_{qq}^{\text{old}} + y_{pq} + \frac{y_{pq,0}}{2}$$
     - **Off-diagonal elements** $Y_{pq}$ and $Y_{qp}$ decrease by $y_{pq}$ (since $Y_{pq} = -y_{pq,\text{total}}$):
       $$Y_{pq}^{\text{new}} = Y_{qp}^{\text{new}} = Y_{pq}^{\text{old}} - y_{pq}$$
     - All other elements of $Y_{\text{bus}}$ remain **unchanged**.
  2. **If a line is added from an existing bus $p$ to a new bus $k$:**
     - The dimension of $Y_{\text{bus}}$ increases from $n \times n$ to $(n+1) \times (n+1)$, adding row/column $k$ with $Y_{kk} = y_{pk} + y_{pk,0}/2$, $Y_{pk} = Y_{kp} = -y_{pk}$, and $Y_{pp}^{\text{new}} = Y_{pp}^{\text{old}} + y_{pk} + y_{pk,0}/2$.

#### 10. (p. 2, (c) — Topic-Wise PYQ, Series 18) **[figure Involved]** Draw an impedance diagram for the following network showing in per-unit on a 100MVA base. Chose 20kV as the voltage base for generator. Three phase power and line-line ratings are given below.

| Equipment | Rating | Voltage | Reactance / Impedance |
|-----------|--------|---------|-----------------------|
| G1 | 90MVA | 20kV | $x = 9\%$ |
| T1 | 80MVA | 20/200kV | $x = 16\%$ |
| T2 | 80MVA | 200/20kV | $x = 20\%$ |
| G2 | 90MVA | 18Kv | $x = 9\%$ |
| Line | | 200kV | $x = 120\ \Omega$ |
| Load | | 200kV | $S = 48\text{ MW} + j64\text{ MVAR}$ |

![[attachments/fig_p02_q1_c.png]]

- **Step 1: Base Values in Each Zone ($S_{\text{base}} = 100\text{ MVA}$):**
  - **Zone 1 ($G_1$ side):** $V_{B1} = 20\text{ kV}$
  - **Zone 2 (Transmission line & Bus 1–2):** $V_{B2} = 20 \times \frac{200}{20} = 200\text{ kV}$
    $$Z_{B2} = \frac{V_{B2}^2}{S_{\text{base}}} = \frac{200^2}{100} = 400\ \Omega$$
  - **Zone 3 ($G_2$ side):** $V_{B3} = 200 \times \frac{20}{200} = 20\text{ kV}$
- **Step 2: Per-Unit Impedances:**
  - **$G_1$:** $X_{g1,\text{pu}} = 0.09 \times \frac{100}{90} \times \left(\frac{20}{20}\right)^2 = j0.10\text{ p.u.}$
  - **$T_1$:** $X_{t1,\text{pu}} = 0.16 \times \frac{100}{80} \times \left(\frac{20}{20}\right)^2 = j0.20\text{ p.u.}$
  - **Line:** $X_{\text{line,pu}} = \frac{120}{400} = j0.30\text{ p.u.}$
  - **$T_2$:** $X_{t2,\text{pu}} = 0.20 \times \frac{100}{80} \times \left(\frac{200}{200}\right)^2 = j0.25\text{ p.u.}$
  - **$G_2$:** $X_{g2,\text{pu}} = 0.09 \times \frac{100}{90} \times \left(\frac{18}{20}\right)^2 = j0.081\text{ p.u.}$
  - **Load (at Bus 1, $200\text{ kV}$):**
    $$Z_{\text{load},\Omega} = \frac{V^2}{S^*} = \frac{200^2}{48 - j64} = \frac{40000(48 + j64)}{48^2 + 64^2} = \frac{40000(48 + j64)}{6400} = 300 + j400\ \Omega$$
    $$Z_{\text{load,pu}} = \frac{300 + j400}{400} = 0.75 + j1.00\text{ p.u.}$$
- **Step 3: Per-Unit Impedance Diagram:**

```text
  (E_g1)───[j0.10]───[j0.20]───(Bus 1)───[j0.30]───(Bus 2)───[j0.25]───[j0.081]───(E_g2)
    │                            │                                                   │
    │                      [0.75 + j1.00]                                            │
    │                            │                                                   │
  ──┴────────────────────────────┴───────────────────────────────────────────────────┴── (Ref)
```

#### 11. (p. 2, Q.4 (a) — Topic-Wise PYQ, Series 17) Write down the advantages of per unit computation in a power system.

1. **Eliminates Transformer Turns Ratios:** Ideal transformer turns ratios disappear from the equivalent circuit, simplifying multi-voltage networks into a single continuous impedance diagram.
2. **Narrow Range of Values:** Equipment impedances in p.u. on their own rating fall within a predictable, narrow range regardless of kVA/kV size (making errors easy to spot).
3. **Uniformity Across 1-$\phi$ and 3-$\phi$:** Factors of $\sqrt{3}$ and $3$ are absorbed into base definitions, so 3-phase equations take the same form as 1-phase equations ($S_{\text{pu}} = V_{\text{pu}} I_{\text{pu}}^*$).
4. **Independence from Connection Type:** Per-unit impedance of a 3-$\phi$ transformer is the same regardless of $\text{Y-Y}$, $\text{Y-}\Delta$, or $\Delta\text{-}\Delta$ connection.

#### 12. (p. 2–3 — Topic-Wise PYQ, Series 16) Show that the per-unit equivalent impedance of a two winding transformer is the same whether the calculation is made from the high voltage side or the low voltage side.

→ *Very similar to Q.8 above — see the proof in Q.8.*

#### 13. (p. 3, (c) — Topic-Wise PYQ, Series 16) What are the functions of a tertiary winding in a three winding transformer?

1. **Stabilizes Neutral & Suppresses 3rd Harmonics:** Provides a closed $\Delta$ path for third-harmonic magnetizing currents, preventing zero-sequence voltage distortion in $\text{Y-Y}$ transformers.
2. **Supplies Auxiliary / Local Load:** Feeds substation auxiliaries or local distribution at a lower voltage level.
3. **Connects Reactive Compensation:** Allows connection of synchronous condensers, shunt reactors, or capacitor banks for voltage control.
4. **Reduces Zero-Sequence Impedance:** Provides a low-impedance path for zero-sequence currents during unbalanced faults.

#### 14. (p. 3, (d) — Topic-Wise PYQ, Series 16) **[figure Involved]** Draw the impedance diagram for the power system, which is shown in following figure. The ratings of the generators, motors, and transformers are given as
Generator 1: $20\text{ MVA}, 18\text{ kV}, X_d'' = 20\%$
Generator 2: $20\text{ MVA}, 18\text{ kV}, X_d'' = 20\%$
Synchronous motor 3: $30\text{ MVA}, 13.8\text{ kV}, X_d'' = 20\%$
Three phase Y-Y transformers : $20\text{ MVA}, 138\text{ Y}/20\text{ Y kV}, X = 10\%$
Three phase Y-$\Delta$ transformers : $15\text{ MVA}, 138\text{ Y}/13.8\ \Delta\text{ kV}, X = 10\%$
Assume base power = $50\text{ MVA}$, and Base voltage = $138\text{ kV}$ in the $40\ \Omega$ line.

![[attachments/fig_p03_q1_d.png]]

- **Step 1: Base Values ($S_{\text{base}} = 50\text{ MVA}$):**
  - **Transmission Line Zone:** $V_{B,\text{line}} = 138\text{ kV} \implies Z_{B,\text{line}} = \frac{138^2}{50} = 380.88\ \Omega$.
  - **$G_1$ and $G_2$ Zones (via $138/20\text{ kV}$ Y-Y Tx):** $V_{B,G} = 138 \times \frac{20}{138} = 20\text{ kV}$.
  - **Motor 3 Zone (via $138/13.8\text{ kV}$ Y-$\Delta$ Tx):** $V_{B,M3} = 138 \times \frac{13.8}{138} = 13.8\text{ kV}$.
- **Step 2: Per-Unit Reactances:**
  - **$G_1$ & $G_2$:** $X_{g1} = X_{g2} = 0.20 \times \frac{50}{20} \times \left(\frac{18}{20}\right)^2 = j0.405\text{ p.u.}$
  - **Motor 3:** $X_{m3} = 0.20 \times \frac{50}{30} \times \left(\frac{13.8}{13.8}\right)^2 = j0.3333\text{ p.u.}$
  - **Y-Y Transformers (4 units):** $X_{\text{Y-Y}} = 0.10 \times \frac{50}{20} \times \left(\frac{138}{138}\right)^2 = j0.25\text{ p.u.}$ each
  - **Y-$\Delta$ Transformers (2 units):** $X_{\text{Y-}\Delta} = 0.10 \times \frac{50}{15} \times \left(\frac{138}{138}\right)^2 = j0.3333\text{ p.u.}$ each
  - **Lines:**
    - $40\ \Omega$ line: $X_{40} = \frac{40}{380.88} = j0.1050\text{ p.u.}$
    - $20\ \Omega$ lines (2 lines): $X_{20} = \frac{20}{380.88} = j0.0525\text{ p.u.}$ each
- **Step 3: Impedance Diagram:**

```text
          ┌──[j0.25]──[j0.1050]──[j0.25]──┐
 (E_g1)─[j0.405]─(A)                     (B)─[j0.405]─(E_g2)
          │       │                       │       │
          │    [j0.25]                 [j0.25]    │
          │       │                       │       │
          │    [j0.0525]               [j0.0525]  │
          │       │                       │       │
          │    [j0.3333]               [j0.3333]  │
          │       └──────────(C)──────────┘       │
          │                   │                   │
          │               [j0.3333]               │
          │                   │                   │
          │                 (E_m3)                │
          └───────────────────┴───────────────────┘ (Ref)
```

#### 15. (p. 3, Q.3 (a) — Topic-Wise PYQ, Series 16) What is the importance of power system studies? Prove that an ideal transformer can be represented by a simple reactance in p.u. system.

- **Importance of Power System Studies:** → *See Q.6 above.*
- **Proof (Transformer Representation in p.u.):**
  For a transformer with turns ratio $a = V_1/V_2$ and leakage impedance $Z_{\text{eq},1}$ referred to primary, the terminal equations are:
  $$V_1 = aV_2 + I_1 Z_{\text{eq},1}, \qquad I_1 = \frac{I_2}{a}$$
  Selecting base voltages $V_{B1} = aV_{B2}$ and base currents $I_{B2} = aI_{B1}$ (since $S_{\text{base}} = V_{B1} I_{B1} = V_{B2} I_{B2}$):
  $$\frac{V_1}{V_{B1}} = \frac{aV_2}{aV_{B2}} + \frac{I_1}{I_{B1}} \cdot \frac{Z_{\text{eq},1}}{V_{B1}/I_{B1}} \implies V_{1,\text{pu}} = V_{2,\text{pu}} + I_{1,\text{pu}} Z_{\text{pu}}$$
  and $I_{1,\text{pu}} = I_{2,\text{pu}}$. Thus, the turns ratio $a$ vanishes, and neglecting winding resistance ($R \ll X$), the transformer reduces to a simple series reactance $jX_{\text{pu}}$.

#### 16. (p. 3, (c) — Topic-Wise PYQ, Series 16) **[figure Involved]** Draw the impedance diagram and find the power consumption by the load for the electric power system as shown in the following figure. All impedances in per unit on a 100 MVA base. Select 20 kV base voltage for generator, the three phase power and line ratings are given below:
- $G_1 : 90\text{ MVA}, 20\text{ kV}, X_{g1} = 0.09\text{ p.u.}$
- $G_2 : 90\text{ MVA}, 18\text{ kV}, X_{g2} = 0.09\text{ p.u.}$
- $T_1 : 80\text{ MVA}, 20/200\text{ kV}, X_{t1} = 0.16\text{ p.u.}$
- $T_2 : 80\text{ MVA}, 200/20\text{ kV}, X_{t2} = 0.20\text{ p.u.}$
- $\text{Line} : 200\text{ kV}, X_{\text{line}} = 120\ \Omega$
- $\text{Load} : 200\text{ kV}, S = (48 + j64)\text{ MVA}$

![[attachments/fig_p03_q3_c.png]]

- **Impedance Diagram & Per-Unit Values:** → *Identical system to Q.10 above — see Q.10 for all per-unit impedances ($X_{g1}=0.10$, $X_{t1}=0.20$, $X_{\text{line}}=0.30$, $X_{t2}=0.25$, $X_{g2}=0.081$, $Z_{\text{load}}=0.75+j1.00\text{ p.u.}$) and diagram.*
- **Power Consumption by the Load (Extra Part):**
  - At the nominal rated voltage ($V_{\text{bus A}} = 200\text{ kV} = 1.0\text{ p.u.}$):
    $$S_{\text{load,pu}} = \frac{|V_{\text{pu}}|^2}{Z_{\text{load,pu}}^*} = \frac{1.0^2}{0.75 - j1.00} = \frac{0.75 + j1.00}{0.75^2 + 1.00^2} = \frac{0.75 + j1.00}{1.5625} = 0.48 + j0.64\text{ p.u.}$$
  - Converting to actual MVA ($S_{\text{base}} = 100\text{ MVA}$):
    $$S_{\text{load}} = (0.48 + j0.64) \times 100 = 48 + j64\text{ MVA}$$
    $$P_{\text{load}} = 48\text{ MW}, \qquad Q_{\text{load}} = 64\text{ MVAR}, \qquad |S_{\text{load}}| = \sqrt{48^2 + 64^2} = 80\text{ MVA}$$

#### 17. (p. 3–4, Q.1 (b) — Topic-Wise PYQ, Series 15) **[figure Involved]** The ratings of the generators, motors and transformers of the following figure are:
Generator 1: $20\text{ MVA}, 18\text{ kV}, X_d'' = 20\%$, Generator 2: $20\text{ MVA}, 18\text{ kV}, X_d'' = 20\%$,
Synchronous motor 3: $30\text{ MVA}, 18\text{ kV}, X_d'' = 20\%$,
3-$\phi$ Y-Y transformers: $20\text{ MVA}, 138\text{ Y}/20\text{ Y kV}, X = 10\%$,
3-$\phi$ Y-$\Delta$ transformers: $15\text{ MVA}, 138\text{ Y}/13.8\ \Delta\text{ kV}, X = 10\%$,
(i) draw the impedance diagram for the given power system. Mark impedances in per unit. Neglect resistance and use a base of $50\text{ MVA}, 138\text{ kV}$ in the $40\ \Omega$ line.

![[attachments/fig_p04_q1_b.png]]

→ *Very similar to Q.14 above. All transformer, line, and generator reactances are identical ($X_{g1}=X_{g2}=j0.405$, $X_{\text{Y-Y}}=j0.25$, $X_{\text{Y-}\Delta}=j0.3333$, $X_{40}=j0.1050$, $X_{20}=j0.0525\text{ p.u.}$), except **Synchronous Motor 3** is rated at $18\text{ kV}$ instead of $13.8\text{ kV}$:*
- **Synchronous Motor 3 ($V_{B,M3} = 13.8\text{ kV}$):**
  $$X_{m3,\text{pu}} = 0.20 \times \frac{50}{30} \times \left(\frac{18}{13.8}\right)^2 = j0.5671\text{ p.u.}$$
- Replace $j0.3333\text{ p.u.}$ for Motor 3 in the Q.14 diagram with **$j0.5671\text{ p.u.}$**.
