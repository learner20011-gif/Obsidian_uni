### EEE 3107 — Synchronous Generator (QnA)

**Syllabus:** Windings, Excitation systems, Equivalent circuit, Phasor diagrams at different power factor loads, Effect of load changes with constant power factor and the respective phasor diagrams, Effect of field excitation changes and the respective phasor diagrams, Factors affecting voltage regulation, Synchronous impedance, Synchronous impedance methods of predicting voltage regulation and its limitations, and Synchronous generator ratings, Parallel operation: Necessary conditions, Synchronizing, Circulating current, Vector diagram, Frequency-power and voltage-reactive power characteristics of a synchronous generator, Frequency-versus power diagram (or house diagram) for a synchronous generator in parallel with an infinite bus, Effect of increasing the governor's set points on the house diagram and the phasor diagram, Operation of generators in parallel with other generators of the same size and the respective house diagrams, Shifting power sharing without affecting system frequency, Shifting system frequency without affecting power sharing, Shifting reactive power sharing without affecting terminal voltage, and Shifting terminal voltage without affecting reactive power sharing.

> **Questions:** [[Q Synchronous Generator]]

---

### **Construction, Windings, Excitation Systems & Ratings**

> [!abstract]- Core Concepts: Construction, Windings, Excitation Systems & Ratings
> - **Rotor Types:**
>   - **Salient-pole:** Projected poles, large diameter, short axial length, low/medium speeds (hydro, diesel), non-uniform air gap ($X_d > X_q$).
>   - **Non-salient (cylindrical):** Smooth rotor, small diameter, long axial length, high speeds (2- or 4-pole steam/gas turbines), uniform air gap ($X_d \approx X_q$).
> - **Stationary Armature & Rotating Field:** High-voltage/high-power armature on the stator is easier to insulate, cool, and tap without heavy slip rings; low-power DC field on the rotor needs only two small slip rings (or none with a brushless exciter).
> - **Frequency & Speed:** $f = \dfrac{P n_s}{120}$ (Hz), where $\theta_e = \dfrac{P}{2}\theta_m$.
> - **Generated EMF Equation:**
>   $$E_{\text{ph}} = 4.44 f N_{\text{ph}} \Phi K_p K_d$$
>   - **Pitch (Chording) Factor:** $K_p = \cos\left(\dfrac{\alpha}{2}\right) = \sin\left(\dfrac{\rho}{2}\right)$, where $\alpha = 180^\circ - \rho$ is the chording angle and $\rho$ is the coil span in electrical degrees. Eliminates $n$-th harmonic if $\alpha = 180^\circ/n$.
>   - **Distribution Factor:** $K_d = \dfrac{\sin(q\gamma/2)}{q\sin(\gamma/2)}$, where $q = \dfrac{S}{m P}$ (slots/pole/phase) and $\gamma = \dfrac{180^\circ}{S/P}$ (slot pitch in electrical degrees).
>   - **Winding Factor:** $K_w = K_p K_d$.
> - **Excitation Systems:** DC exciter, AC exciter with static/rotating rectifiers (**brushless exciter** eliminates brushes/slip rings), and **pilot exciter** (permanent-magnet generator) for self-contained excitation.
> - **Ratings:** Alternators are rated in **kVA** (or **MVA**) because copper loss depends on current ($I$) and core loss depends on voltage ($V$), independent of load power factor ($\cos\phi$).

#### 1. **(p. 8, Q.5 (a) — Topic-Wise PYQ, Series 21)** Differentiate between salient pole and non-salient pole rotors of synchronous generators.

| Feature | Salient-Pole Rotor | Non-Salient (Cylindrical) Rotor |
|---|---|---|
| **Construction** | Projecting poles bolted/keyed to a laminated steel spider | Solid forged steel cylinder with milled slots for field coils |
| **Dimensions** | Large diameter, short axial length | Small diameter, long axial length |
| **Air Gap** | Non-uniform (minimum at pole center, maximum in interpolar space) | Uniform all around the periphery |
| **Operating Speed** | Low to medium ($100\text{–}1500\text{ rpm}$), many poles ($P \ge 4$) | High ($1500\text{–}3600\text{ rpm}$), $2$ or $4$ poles |
| **Prime Mover** | Hydraulic turbines, diesel engines | Steam turbines, gas turbines (turbo-alternators) |
| **Mechanical Strength** | Lower; cannot withstand high centrifugal forces | Very high; suitable for high-speed operation |
| **Reactance & Windage** | $X_d > X_q$; higher windage loss and noise | $X_d \approx X_q$; lower windage loss, quieter operation |
| **Damper Winding** | Usually provided in pole faces to damp hunting | Solid rotor body itself acts as a damper |

#### 2. **(p. 8, Q.5 (b) — Topic-Wise PYQ, Series 21)** Discuss the construction and operating principle of brushless exciters used in synchronous generators.

- **Construction:**
  - Consists of a small **AC exciter** (with a stationary DC field on the stator and a 3-phase armature on the main shaft), a **rotating 3-phase diode rectifier bridge**, and optionally a **permanent-magnet (PM) pilot exciter**, all mounted on the **same shaft** as the main synchronous generator.
  - **No brushes, commutator, or slip rings** are used for the main field circuit.
- **Operating Principle:**
  1. A small DC current (controlled by an Automatic Voltage Regulator, AVR) is supplied to the **stationary field** of the AC exciter.
  2. As the shaft rotates, 3-phase AC voltage is induced in the **rotating armature** of the AC exciter.
  3. This AC output is fed directly along the shaft to the **rotating rectifier**, which converts it to DC.
  4. The rectified DC is fed directly into the **main generator's rotating field winding**, producing the main magnetic flux.
- **Key Advantages:** Eliminates brush/slip-ring maintenance, sparking, and carbon-dust contamination; ideal for high-power and hazardous environments.

#### 3. **(p. 14, Q.5 (a) — Odd Semester Exam 2023 (20 Series))** With the help of suitable example, explain the usefulness of using fractional pitch winding for synchronous generator.

- **Definition:** A winding where the coil span (pitch) is less than one full pole pitch ($180^\circ$ electrical) is called a **fractional-pitch (short-pitch or chorded) winding**.
- **Usefulness:**
  1. **Suppression of Harmonics:** For the $n$-th harmonic, the pitch factor is $K_{pn} = \cos\left(\dfrac{n\alpha}{2}\right)$. Choosing the chording angle $\alpha = \dfrac{180^\circ}{n}$ makes $K_{pn} = 0$, completely eliminating the $n$-th harmonic.
     - *Example:* A **$4/5$ pitch** ($\rho = \frac{4}{5}\times 180^\circ = 144^\circ$, $\alpha = 36^\circ$) gives $K_{p5} = \cos\left(\frac{5 \times 36^\circ}{2}\right) = \cos(90^\circ) = 0$, **completely eliminating the 5th harmonic**, while keeping the fundamental $K_{p1} = \cos(18^\circ) = 0.9511$ high. Similarly, a **$5/6$ pitch** ($\rho = 150^\circ$, $\alpha = 30^\circ$) gives $K_{p5} = \cos(75^\circ) = 0.2588$ and $K_{p7} = \cos(105^\circ) = -0.2588$ (greatly reducing both 5th and 7th harmonics) with $K_{p1} = \cos(15^\circ) = 0.9659$.
  2. **Copper Saving & Shorter End Connections:** Shorter coil spans require less copper in the end-turns, reducing $I^2R$ losses, coil overhang, and machine axial length.
  3. **Reduced Tooth/Slot Harmonics & Improved Waveform:** Produces a cleaner, nearly sinusoidal terminal voltage.

#### 4. **(p. 14, Q.5 (b) — Odd Semester Exam 2023 (20 Series))** Draw schematic diagram of synchronous generator with brushless exciter. Then determine the equation of $V_P$ with the help of armature reaction model diagram.

- **Brushless Exciter Schematic (Block Flow):**
  $$\text{AVR} \longrightarrow \text{Exciter Stationary Field} \xrightarrow{\text{air gap}} \text{Exciter Rotating Armature (3-}\phi\text{)} \longrightarrow \text{Rotating Rectifier} \longrightarrow \text{Main Rotor Field} \xrightarrow{\text{air gap}} \text{Main Stator Armature}$$
- **Armature Reaction Model & Equation of $V_\phi$ (or $V_P$):**
  - When load current $\mathbf{I}_A$ flows in the stator, it produces an armature-reaction flux $\mathbf{B}_A$ (which lags/leads $\mathbf{B}_R$ depending on power factor), inducing an armature-reaction voltage $\mathbf{E}_{\text{stat}} = -j X_{\text{AR}} \mathbf{I}_A$ so that $\mathbf{E}_{\text{net}} = \mathbf{E}_A - j X_{\text{AR}}\mathbf{I}_A$.
  - Subtracting the stator leakage reactance drop ($j X_A \mathbf{I}_A$) and armature resistance drop ($R_A \mathbf{I}_A$), and defining synchronous reactance $X_S = X_{\text{AR}} + X_A$:
    $$\mathbf{V}_\phi = \mathbf{E}_A - j X_{\text{AR}}\mathbf{I}_A - j X_A\mathbf{I}_A - R_A\mathbf{I}_A = \mathbf{E}_A - \mathbf{I}_A (R_A + j X_S)$$
    (or $\mathbf{E}_A = \mathbf{V}_\phi + \mathbf{I}_A (R_A + j X_S)$).

#### 5. **(p. 15, Q.5 (d) — Odd Semester Exam 2023 (20 Series))** A 3-$\varphi$, Y-connected, $50\text{ Hz}$, 2-pole synchronous machine has a starter with 18 slots. It coils form a double layered chorded winding (2-coil per slot) and each coil has 60 turns. The pitch of the stator coil is $8/9$. What rotor flux would be required to produce a terminal ( line to line) voltage of $6\text{ KV}$?

- **Given:** $m = 3$, Y-connected, $f = 50\text{ Hz}$, $P = 2$, $S = 18$ slots, $60\text{ turns/coil}$, pitch $= 8/9$, $V_L = 6000\text{ V}$.
- **Phase Voltage:**
  $$E_{\text{ph}} = \frac{V_L}{\sqrt{3}} = \frac{6000}{\sqrt{3}} = 3464.10\text{ V}$$
- **Winding Factors:**
  - Slots/pole/phase: $q = \dfrac{S}{P m} = \dfrac{18}{2 \times 3} = 3$
  - Slot pitch: $\gamma = \dfrac{180^\circ}{S/P} = \dfrac{180^\circ}{9} = 20^\circ$
  - Distribution factor:
    $$K_d = \frac{\sin(q\gamma/2)}{q\sin(\gamma/2)} = \frac{\sin(3 \times 10^\circ)}{3\sin(10^\circ)} = \frac{0.5}{3 \times 0.17365} = 0.9598$$
  - Pitch factor ($\rho = \frac{8}{9} \times 180^\circ = 160^\circ$, $\alpha = 20^\circ$):
    $$K_p = \sin\left(\frac{160^\circ}{2}\right) = \sin(80^\circ) = 0.9848$$
  - Winding factor: $K_w = K_p K_d = 0.9848 \times 0.9598 = 0.9452$.
- **Number of Turns per Phase ($N_{\text{ph}}$):**
  - *Standard double-layer convention (2 coil-sides/slot = 1 coil/slot):* $18\text{ coils total} \implies 6\text{ coils/phase} \implies N_{\text{ph}} = 6 \times 60 = 360\text{ turns}$.
    $$\Phi = \frac{E_{\text{ph}}}{4.44 f N_{\text{ph}} K_w} = \frac{3464.10}{4.44 \times 50 \times 360 \times 0.9452} = \mathbf{0.04586\text{ Wb}\ (45.86\text{ mWb})}$$
  - *(Note: If "2-coil per slot" is taken literally as $2 \times 18 = 36$ coils total $\implies N_{\text{ph}} = 12 \times 60 = 720$, then $\Phi = \mathbf{0.02293\text{ Wb}}$.)*

#### 6. **(p. 20, Q.5 (a) — Even Semester Exam 2019 (EEE 2205))** How does electrical degree differ from mechanical degree? Derive the equation of frequency of the generated voltage in a P-pole ac generator rotating at $n_m\text{ rpm}$.

- **Electrical vs. Mechanical Degrees:**
  - **Mechanical degree ($\theta_m$):** Physical angular displacement around the rotor/stator circumference ($1\text{ revolution} = 360^\circ\text{ mech}$).
  - **Electrical degree ($\theta_e$):** Angular measure of the alternating voltage/flux cycle ($1\text{ full cycle} = 360^\circ\text{ elec}$, i.e., passing one North and one South pole pair).
  - **Relation:** $\theta_e = \dfrac{P}{2}\theta_m$, where $P$ is the number of poles.
- **Frequency Derivation:**
  - One complete electrical cycle is generated when the rotor moves past **one pair of poles** ($2$ poles).
  - In $1\text{ revolution}$, the number of electrical cycles is $\dfrac{P}{2}$.
  - At speed $n_m\text{ rpm}$, the revolutions per second is $\dfrac{n_m}{60}$.
  - Therefore, electrical cycles per second (frequency $f$):
    $$f = \left(\frac{P}{2}\right)\left(\frac{n_m}{60}\right) = \mathbf{\frac{P n_m}{120}\text{ Hz}}$$

#### 7. **(p. 21, Q.5 (c) — Even Semester Exam 2019 (EEE 2205))** A polyphaser stator is wound for four poles and has a double layer winding placed in 24 slots. If the flux per pole of the above generator is $0.022\text{ Webbers}$ and the speed of the rotor is $1800\text{ rpm}$.
(i) Find the distribution factor, $K_d$.
(ii) Find the voltage generated per phase.

- **Given:** $P = 4$, $S = 24$, $m = 3$ (standard 3-phase), $\Phi = 0.022\text{ Wb}$, $n_m = 1800\text{ rpm}$.
- **(i) Distribution Factor ($K_d$):**
  - $q = \dfrac{S}{P m} = \dfrac{24}{4 \times 3} = 2$ slots/pole/phase.
  - $\gamma = \dfrac{180^\circ}{S/P} = \dfrac{180^\circ}{6} = 30^\circ$.
  - $K_d = \dfrac{\sin(q\gamma/2)}{q\sin(\gamma/2)} = \dfrac{\sin(2 \times 15^\circ)}{2\sin(15^\circ)} = \dfrac{0.5}{2 \times 0.25882} = \mathbf{0.9659}$.
- **(ii) Generated Voltage per Phase ($E_{\text{ph}}$):**
  - Frequency: $f = \dfrac{P n_m}{120} = \dfrac{4 \times 1800}{120} = 60\text{ Hz}$.
  - Assuming full-pitch ($K_p = 1$) and $1\text{ turn/coil}$ (double-layer $\implies 24\text{ coils} \implies N_{\text{ph}} = \dfrac{24}{3} = 8\text{ turns/phase}$):
    $$E_{\text{ph}} = 4.44 f N_{\text{ph}} \Phi K_d = 4.44 \times 60 \times 8 \times 0.022 \times 0.9659 = \mathbf{45.29\text{ V}}$$
    *(In general, $E_{\text{ph}} = 5.661 \times N_{\text{ph}}\text{ V}$ if each coil has $N_c$ turns, i.e., $N_{\text{ph}} = 8 N_c$.)*

#### 8. **(p. 9–10, Q.5 (a) — Topic-Wise PYQ, Series 16)** Why almost all large size synchronous machines are constructed with rotating machine field system?

1. **Easier High-Voltage Insulation:** Stationary armature windings are not subjected to centrifugal forces, allowing thicker, safer insulation for high voltages ($11\text{–}33\text{ kV}$).
2. **Simpler Power Extraction:** High-power 3-phase output is taken directly from stationary terminals without heavy, expensive slip rings and brushes.
3. **Low-Power Excitation via Two Slip Rings:** The DC field requires much less power at low voltage, needing only two small slip rings and brushes (or none if brushless).
4. **Better Mechanical Strength & Higher Speed:** The lighter, simpler rotor field can withstand high centrifugal forces at high speeds.
5. **Improved Cooling:** Stationary stator core and windings allow easier ventilation ducts and hydrogen/water cooling.

#### 9. **(p. 10, Q.5 (b) — Topic-Wise PYQ, Series 16)** What are the different methods of emerging the rotor circuit of an alternator? Explain the merits and demerits in brief.

*(Note: "emerging" = energizing/exciting the rotor field circuit.)*
1. **DC Exciter (Shunt/Compound DC Generator on Main Shaft):**
   - *Merits:* Self-contained, simple, reliable.
   - *Demerits:* Commutator and brushes require frequent maintenance; slow response for very large machines.
2. **Static Excitation System (Thyristor Rectifier + Transformer):**
   - *Merits:* Very fast response (improves transient stability), no rotating exciter.
   - *Demerits:* Requires slip rings/brushes to feed DC to rotor; depends on bus voltage (needs initial flashing/battery).
3. **Brushless Excitation System (AC Exciter + Rotating Diode Bridge):**
   - *Merits:* Zero brushes/slip rings/commutator; minimal maintenance, no sparking.
   - *Demerits:* Cannot directly measure rotor field current/voltage; slightly slower response than static systems.

#### 10. **(p. 10, Q.5 (c) — Topic-Wise PYQ, Series 16)** Define and derive the equations of pitch and distribution factors.

- **Pitch Factor ($K_p$):** Ratio of the vector sum of induced EMFs in a short-pitched coil to the arithmetic sum (full-pitched coil EMF).
  - If a coil is short-pitched by angle $\alpha$ electrical degrees, the two coil-side EMFs $E_c$ are out of phase by $\alpha$ (when reversed and summed in series).
  - Resultant coil EMF: $E_{\text{coil}} = 2 E_c \cos\left(\dfrac{\alpha}{2}\right)$.
  - Full-pitch EMF: $2 E_c$.
  - Therefore:
    $$K_p = \frac{2 E_c \cos(\alpha/2)}{2 E_c} = \mathbf{\cos\left(\frac{\alpha}{2}\right)} = \sin\left(\frac{\rho}{2}\right)$$
- **Distribution Factor ($K_d$):** Ratio of the vector sum of EMFs induced in $q$ adjacent coils of a phase belt to their arithmetic sum.
  - Let $q$ coils be displaced by slot angle $\gamma$ electrical degrees each.
  - Constructing the polygon of $q$ equal phasors $E_c$ (each subtending angle $\gamma$ at center $O$ of radius $R$):
    - Each chord: $E_c = 2 R \sin(\gamma/2)$.
    - Arithmetic sum: $q E_c = 2 q R \sin(\gamma/2)$.
    - Vector sum (closing chord subtending angle $q\gamma$): $E_r = 2 R \sin(q\gamma/2)$.
  - Therefore:
    $$K_d = \frac{2 R \sin(q\gamma/2)}{2 q R \sin(\gamma/2)} = \mathbf{\frac{\sin(q\gamma/2)}{q\sin(\gamma/2)}}$$

#### 11. **(p. 10, Q.8 (d) — Topic-Wise PYQ, Series 16)** Why are alternators rated in kVA and not in kW?

- The maximum power output of an alternator is limited by **temperature rise** caused by internal losses:
  1. **Copper ($I^2R$) losses** depend only on **current ($I$)**.
  2. **Core (iron) losses** depend only on **voltage ($V$)** and frequency.
- Neither loss depends on the **load power factor ($\cos\phi$)**, which is determined by the external load, not the alternator.
- Since heating depends on the product $V \times I$ (apparent power), alternators are rated in **kVA** (or **MVA**) rather than kW.

#### 12. **(p. 10, Q.5 (a) — Topic-Wise PYQ, Series 15)** What is pilot exciter?.Explain how pilot exciter can be used to make the excitation of a synchronous generator completely independent of any external power sources.

- **Pilot Exciter:** A small auxiliary generator (typically a **permanent-magnet generator, PMG**) mounted on the same shaft as the main generator and main exciter.
- **Independent Excitation:**
  - Because the pilot exciter uses **permanent magnets** on its rotor, it requires **no external DC source** to build up voltage as soon as the prime mover rotates the shaft.
  - Its AC output is rectified and regulated by the **AVR** to supply the **stationary field** of the main AC exciter.
  - The main exciter then feeds the rotating rectifier and main generator field, making the entire excitation chain **100% self-contained and independent** of external power or grid disturbances.

#### 13. **(p. 10, (b) [Q.5] — Topic-Wise PYQ, Series 15)** Would you expect a $400\text{ Hz}$ generator to be longer or smaller than a $60\text{ Hz}$ generator of the same power and voltage rating. why?

- **Smaller.**
- **Why:** From the EMF equation $E = 4.44 f N_{\text{ph}} \Phi K_w$ and output equation $S \propto D^2 L n_s B_{\text{av}} ac$:
  - For the same voltage and turns, higher frequency ($400\text{ Hz}$ vs. $60\text{ Hz}$) requires **much less magnetic flux** ($\Phi \propto 1/f$), allowing a **smaller iron core cross-section**.
  - Higher frequency also allows higher rotational speeds ($n_s = 120 f / P$), meaning for the same power $P = \tau \omega$, **less torque** ($\tau$) is needed, which directly reduces the required rotor volume ($D^2 L$).
  - Hence $400\text{ Hz}$ aircraft/aerospace generators are much smaller and lighter than $60\text{ Hz}$ units.

#### 14. **(p. 10, (c) [Q.5, bottom] — Topic-Wise PYQ, Series 15)** Define distribution factor and deduce its expression.

→ *Very similar to Q.10 above — see the Distribution Factor definition and derivation in Q.10.*

---

### **Equivalent Circuit, Armature Reaction, Phasor Diagrams & Voltage Regulation**

> [!abstract]- Core Concepts: Equivalent Circuit, Armature Reaction, Phasor Diagrams & Voltage Regulation
> - **Per-Phase Equivalent Circuit:**
>   $$\mathbf{E}_A = \mathbf{V}_\phi + \mathbf{I}_A (R_A + j X_S), \qquad X_S = X_{\text{AR}} + X_A$$
> - **Armature Reaction Effects ($\mathbf{B}_A$ vs. $\mathbf{B}_R$):**
>   - **Unity PF:** Cross-magnetizing (distorts main flux).
>   - **Lagging PF (Inductive):** Demagnetizing (opposes $\mathbf{B}_R$, reduces $V_\phi$, **positive** voltage regulation).
>   - **Leading PF (Capacitive):** Magnetizing (aids $\mathbf{B}_R$, raises $V_\phi$, can cause **negative** voltage regulation).
> - **Voltage Regulation (VR):**
>   $$\text{VR (\%)} = \frac{V_{\text{NL}} - V_{\text{FL}}}{V_{\text{FL}}} \times 100\% = \frac{E_A - V_\phi}{V_\phi} \times 100\%$$
> - **Determining $X_S$ & $R_A$:**
>   - **OCC (Open-Circuit Test):** $E_A = V_{\text{OC}}/\sqrt{3}$ vs. $I_f$ (saturates due to core saturation).
>   - **SCC (Short-Circuit Test):** $I_{\text{SC}}$ vs. $I_f$ (linear because flux is very small and core is unsaturated).
>   - **Synchronous Impedance:** $Z_S = \dfrac{V_{\text{OC,ph}}}{I_{\text{SC}}}\Big|_{\text{same } I_f}$, $X_S = \sqrt{Z_S^2 - R_A^2}$.
> - **Methods of Predicting Voltage Regulation:**
>   1. **Synchronous Impedance (EMF) Method:** Simple, **pessimistic** (gives higher VR than actual because $Z_S$ is found under unsaturated SC conditions).
>   2. **Ampere-Turn (MMF) Method:** Combines field MMF $F_0$ and armature-reaction MMF $F_{\text{AR}}$ vectorially; **optimistic** (gives lower VR than actual).
>   3. **Zero Power Factor (Potier) Method:** Separates leakage reactance drop ($I_A X_P$) and armature-reaction MMF ($I_{f,\text{AR}}$) using OCC + ZPF curve; **most accurate**.

#### 15. **(p. 8, Q.5 (c) — Topic-Wise PYQ, Series 21)** Mention the factors that cause the difference between $E_A$ and $V_\phi$. Then develop the equation of $V_\phi$ with the help of armature reaction model. Also explain the armature reaction for inductive, capacitive and resistive load.

- **Factors Causing Difference Between $E_A$ and $V_\phi$:**
  1. **Armature Reaction ($E_{\text{stat}} = -j X_{\text{AR}} \mathbf{I}_A$):** Distortion/opposition/aiding of main air-gap flux by stator current $\mathbf{I}_A$.
  2. **Self-Inductance (Leakage Reactance, $j X_A \mathbf{I}_A$):** Voltage drop across stator leakage reactance.
  3. **Armature Resistance ($R_A \mathbf{I}_A$):** Ohmic voltage drop in stator windings.
  4. **Salient-Pole Rotor Shape:** Difference between direct-axis ($X_d$) and quadrature-axis ($X_q$) reactances.
- **Equation of $V_\phi$:**
  - Total air-gap voltage: $\mathbf{E}_{\text{net}} = \mathbf{E}_A + \mathbf{E}_{\text{stat}} = \mathbf{E}_A - j X_{\text{AR}} \mathbf{I}_A$.
  - Subtracting leakage reactance and resistance drops:
    $$\mathbf{V}_\phi = \mathbf{E}_A - j(X_{\text{AR}} + X_A)\mathbf{I}_A - R_A \mathbf{I}_A = \mathbf{E}_A - \mathbf{I}_A (R_A + j X_S)$$
- **Armature Reaction by Load Type:**
  - **Resistive (Unity PF):** $\mathbf{I}_A$ is in phase with $\mathbf{V}_\phi$; $\mathbf{B}_A$ is $90^\circ$ behind $\mathbf{B}_R$ (**cross-magnetizing**), distorting flux and slightly reducing $V_\phi$.
  - **Inductive (Lagging PF):** $\mathbf{I}_A$ lags $\mathbf{V}_\phi$; $\mathbf{B}_A$ opposes $\mathbf{B}_R$ (**demagnetizing**), weakening net flux $\mathbf{B}_{\text{net}}$ and dropping $V_\phi$.
  - **Capacitive (Leading PF):** $\mathbf{I}_A$ leads $\mathbf{V}_\phi$; $\mathbf{B}_A$ aids $\mathbf{B}_R$ (**magnetizing**), strengthening $\mathbf{B}_{\text{net}}$ and raising $V_\phi$ (often $V_\phi > E_A$).

#### 16. **(p. 8, Q.7 (a) — Topic-Wise PYQ, Series 21)** Draw and explain the phasor diagram of synchronous generator for lagging, leading and unity power factor under increased loading conditions.

- **Conditions:** Fixed speed ($f$ constant) and fixed field current ($I_f$ constant $\implies |\mathbf{E}_A| = \text{constant}$). As load current $I_A$ increases at constant power factor:
  - **Lagging PF:** $\mathbf{I}_A$ lags $\mathbf{V}_\phi$ by $\theta$. The $-j X_S \mathbf{I}_A$ drop points downward/leftward, opposing $\mathbf{E}_A$. As $I_A$ increases, $V_\phi$ **decreases significantly** (large positive VR).
  - **Unity PF:** $\mathbf{I}_A$ is in phase with $\mathbf{V}_\phi$. The $j X_S \mathbf{I}_A$ drop is perpendicular to $\mathbf{V}_\phi$. As $I_A$ increases, $V_\phi$ **decreases slightly**.
  - **Leading PF:** $\mathbf{I}_A$ leads $\mathbf{V}_\phi$ by $\theta$. The $-j X_S \mathbf{I}_A$ drop has a component **in phase** with $\mathbf{V}_\phi$. As $I_A$ increases, $V_\phi$ **increases** (often $V_\phi > E_A$, negative VR).
  - *(In all three phasor diagrams, $\mathbf{E}_A = \mathbf{V}_\phi + \mathbf{I}_A R_A + j X_S \mathbf{I}_A$, with $|\mathbf{E}_A|$ tracing a constant-radius circle as $\delta$ and $I_A$ change.)*

#### 17. **(p. 8, Q.7 (b) — Topic-Wise PYQ, Series 21)** A $200\text{-kVA}$, $480\text{-V}$, $50\text{-Hz}$, Y-connected synchronous generator with a rated field current of $5\text{ A}$ was tested and the following data were taken: *(note: data table cut off in scan)*

- *(Since the test data table—$V_{\text{OC}}$, $I_{\text{SC}}$, and $R_{\text{DC}}$—is cut off in the source scan, a complete numerical solution cannot be computed. Below is the standard procedure to solve it once data are given:)*
  1. **Rated Current:** $I_{A,\text{rated}} = \dfrac{200\times 10^3}{\sqrt{3}\times 480} = 240.56\text{ A}$.
  2. **Synchronous Impedance:** From OCC and SCC at the same $I_f$ (e.g., $I_f = 5\text{ A}$), $Z_S = \dfrac{V_{\text{OC,LL}}/\sqrt{3}}{I_{\text{SC}}}$.
  3. **Armature Resistance:** From DC test (Y-connected), $R_A = \dfrac{V_{\text{DC}}}{2 I_{\text{DC}}}$ (times skin-effect factor if specified).
  4. **Synchronous Reactance:** $X_S = \sqrt{Z_S^2 - R_A^2}$.
  5. **Internal Voltage & VR:** Compute $\mathbf{E}_A = V_\phi + \mathbf{I}_A(R_A + j X_S)$ and $\text{VR} = \dfrac{E_A - V_\phi}{V_\phi}\times 100\%$.

#### 18. **(p. 15, Q.5 (c) — Odd Semester Exam 2023 (20 Series))** Explain, why during the determination test of $X_s$, the OCC curve gets saturated but not the SCC curve.

- **OCC (Open-Circuit Characteristic):** Stator terminals are open ($I_A = 0$), so there is **no demagnetizing armature reaction**. The entire field MMF $F_f$ produces air-gap flux $\Phi$. At high $I_f$, the stator and rotor iron core **saturates**, causing $V_{\text{OC}}$ to bend over and flatten.
- **SCC (Short-Circuit Characteristic):** Stator terminals are shorted ($V_\phi = 0$), so $I_A$ lags $E_A$ by nearly $90^\circ$ (purely inductive impedance $Z_S \approx X_S$). The armature reaction is **strongly demagnetizing**, canceling most of $F_f$. Consequently, the net air-gap flux remains **very small** (only enough to overcome small leakage impedance drop), keeping the iron core completely **unsaturated** and making $I_{\text{SC}}$ vs. $I_f$ a **straight line**.

#### 19. **(p. 15, Q.6 (a) — Odd Semester Exam 2023 (20 Series))** With the help of proper vector diagram, show the effect of changing the laod (from inductive to capacitive) after synchronous generator operating alone.

- For a standalone generator at constant speed and constant $I_f$ ($|\mathbf{E}_A| = \text{const}$):
  - **At Inductive (Lagging) Load:** $\mathbf{I}_A$ lags $\mathbf{V}_\phi$; $j X_S \mathbf{I}_A$ adds in a direction that makes $|\mathbf{V}_\phi| < |\mathbf{E}_A|$ (demagnetizing armature reaction reduces net flux).
  - **Transition to Capacitive (Leading) Load:** $\mathbf{I}_A$ now leads $\mathbf{V}_\phi$; $j X_S \mathbf{I}_A$ swings by nearly $180^\circ$ so that $-j X_S \mathbf{I}_A$ has a component **adding** to $\mathbf{E}_A$ (magnetizing armature reaction boosts net flux).
  - **Result:** The terminal voltage $V_\phi$ **rises sharply** from below $E_A$ to above $E_A$ ($V_{\phi,\text{cap}} > E_A > V_{\phi,\text{ind}}$).

#### 20. **(p. 15, Q.6 (d) — Odd Semester Exam 2023 (20 Series))** A $480\text{-V}$, $50\text{ Hz}$, 6-pole synchronous generator has per phase $X_s$ of $1.0\ \Omega$. Its full load current is $60\text{ A}$ at $0.8\text{ p.f.}$ lagging. The generator has friction and windage loss of $1.5\text{ KW}$ and core loss of $1.0\text{ kW}$ of $60\text{ Hz}$ at full load. Ignore, $I^2R$ loss. The $I_f$ is adjusted so that the terminal voltage is $480\text{ volt}$ at no load. Determine the terminal voltage if
(i) It is loaded with rated current at $0.8\text{ p.f.}$ lagging.
(ii) It is loaded with rated current at $1.0\text{ p.f.}$
(iii) It is loaded with rated current at $0.8\text{ p.f.}$ leading.

- **Given:** Y-connected (standard for 480 V), $E_A = V_{\text{NL,ph}} = \dfrac{480}{\sqrt{3}} = 277.13\text{ V}$ (constant since $I_f$ is fixed), $I_A = 60\text{ A}$, $X_S = 1.0\ \Omega$, $R_A = 0$.
- **Formula:** Resolving $\mathbf{E}_A = V_\phi\angle 0^\circ + j X_S \mathbf{I}_A$ along and perpendicular to $\mathbf{I}_A$ ($R_A = 0$):
  $$E_A^2 = (V_\phi \cos\theta)^2 + (V_\phi \sin\theta \pm I_A X_S)^2 = V_\phi^2 \pm 2 V_\phi (I_A X_S \sin\theta) + (I_A X_S)^2$$
  $$V_\phi^2 \pm 2 V_\phi (I_A X_S \sin\theta) + (I_A X_S)^2 - E_A^2 = 0$$
  where $+$ is for lagging PF and $-$ is for leading PF. Here $I_A X_S = 60\times 1.0 = 60\text{ V}$, $E_A^2 = 277.13^2 = 76800$, and $(I_A X_S)^2 - E_A^2 = 3600 - 76800 = -73200$.
- **(i) $0.8\text{ PF lagging}$ ($\sin\theta = +0.6$):**
  $$V_\phi^2 + 2(60)(0.6)V_\phi - 73200 = 0 \implies V_\phi^2 + 72 V_\phi - 73200 = 0$$
  $$V_\phi = \frac{-72 + \sqrt{72^2 - 4(1)(-73200)}}{2} = \frac{-72 + 545.88}{2} = 236.94\text{ V} \implies V_T = \sqrt{3} V_\phi = \mathbf{410.39\text{ V}}$$
- **(ii) $1.0\text{ PF}$ ($\sin\theta = 0$):**
  $$V_\phi = \sqrt{277.13^2 - 60^2} = \sqrt{73200} = 270.55\text{ V} \implies V_T = \sqrt{3} V_\phi = \mathbf{468.61\text{ V}}$$
- **(iii) $0.8\text{ PF leading}$ ($\sin\theta = -0.6$):**
  $$V_\phi^2 - 72 V_\phi - 73200 = 0 \implies V_\phi = \frac{72 + \sqrt{72^2 - 4(1)(-73200)}}{2} = \frac{72 + 545.88}{2} = 308.94\text{ V} \implies V_T = \sqrt{3} V_\phi = \mathbf{535.10\text{ V}}$$

#### 21. **(p. 16, Q.5 a) — Even Semester Exam 2021 (EEE 2205))** What is armature reaction in the alternator? Explain the armature reaction when load p.f. is unity, lagging and leading with necessary phasor diagrams.

→ *Very similar to Q.15 above — see the armature reaction explanation in Q.15.*
- **Definition:** Armature reaction is the effect of the magnetic flux produced by the stator (armature) load current on the distribution and magnitude of the main rotor field flux in the air gap.

#### 22. **(p. 16, Q.5 b) — Even Semester Exam 2021 (EEE 2205))** Why voltage regulation is important for alternator? Describe any indirect method for determining the voltage regulation of an alternator with neat diagrams.

- **Importance of Voltage Regulation:**
  - Measures how well the alternator maintains constant terminal voltage under varying loads.
  - Low VR ensures connected equipment receives rated voltage (preventing overheating in motors, dimming of lights, or overvoltage damage on load rejection) and guides AVR/excitation sizing.
- **Indirect Method — Synchronous Impedance (EMF) Method:**
  1. Perform **Open-Circuit Test (OCC)** at rated speed: measure $V_{\text{OC}}$ vs. $I_f$.
  2. Perform **Short-Circuit Test (SCC)** at rated speed: measure $I_{\text{SC}}$ vs. $I_f$.
  3. Measure **DC Armature Resistance ($R_A$)** (multiply by $1.2\text{–}1.3$ for effective AC resistance).
  4. Compute $Z_S = \dfrac{V_{\text{OC,ph}}}{I_{\text{SC}}}$ (at the same $I_f$) and $X_S = \sqrt{Z_S^2 - R_A^2}$.
  5. Calculate $\mathbf{E}_A = \mathbf{V}_\phi + \mathbf{I}_A(R_A + j X_S)$ for the desired load PF, then $\text{VR} = \dfrac{E_A - V_\phi}{V_\phi}\times 100\%$.

#### 23. **(p. 16, Q.5 c) — Even Semester Exam 2021 (EEE 2205))** From the following test results, determine the voltage regulation of a $2000\text{ V}$, single phase alternator delivering a current of $100\text{ A}$ at (i) unity p.f., (ii) $0.8$ leading p.f. and (iii) $0.71$ lagging p.f.
Test Results: Full-load current of $100\text{ A}$ is produced on short-circuit by a field excitation of $2.5\text{ A}$. An emf of $500\text{ V}$ is produced on open-circuit by the same excitation. The armature resistance $0.8\ \Omega$.

- **Given:** $V = 2000\text{ V}$ ($1$-phase), $I_A = 100\text{ A}$, $R_A = 0.8\ \Omega$.
- **Synchronous Parameters (at $I_f = 2.5\text{ A}$):**
  $$Z_S = \frac{E_{\text{OC}}}{I_{\text{SC}}} = \frac{500}{100} = 5.0\ \Omega, \qquad X_S = \sqrt{Z_S^2 - R_A^2} = \sqrt{5^2 - 0.8^2} = 4.9356\ \Omega$$
- **Formula:** $E_A = \sqrt{(V\cos\theta + I_A R_A)^2 + (V\sin\theta \pm I_A X_S)^2}$ ($+$ lag, $-$ lead), or complex $\mathbf{E}_A = 2000 + \mathbf{I}_A(0.8 + j 4.9356)$.
- **(i) Unity PF ($\theta = 0^\circ$, $\mathbf{I}_A = 100 + j 0\text{ A}$):**
  $$\mathbf{E}_A = 2000 + 100(0.8 + j 4.9356) = 2000 + 80 + j 493.56 = 2080 + j 493.56\text{ V}$$
  $$E_A = \sqrt{2080^2 + 493.56^2} = \mathbf{2137.76\text{ V}} \implies \text{VR} = \frac{2137.76 - 2000}{2000}\times 100\% = \mathbf{+6.89\%}$$
- **(ii) $0.8\text{ PF leading}$ ($\theta = +\cos^{-1}0.8 = +36.87^\circ$, $\mathbf{I}_A = 100(0.8 + j 0.6) = 80 + j 60\text{ A}$):**
  $$\mathbf{E}_A = 2000 + (80 + j 60)(0.8 + j 4.9356) = 2000 + (64 - 296.14) + j(394.85 + 48) = 1767.86 + j 442.85\text{ V}$$
  $$E_A = \sqrt{1767.86^2 + 442.85^2} = \mathbf{1822.49\text{ V}} \implies \text{VR} = \frac{1822.49 - 2000}{2000}\times 100\% = \mathbf{-8.88\%}$$
- **(iii) $0.71\text{ PF lagging}$ ($\theta = -\cos^{-1}0.71 = -44.77^\circ$, $\sin\theta = -0.7042$, $\mathbf{I}_A = 71 - j 70.42\text{ A}$):**
  $$\mathbf{E}_A = 2000 + (71 - j 70.42)(0.8 + j 4.9356) = 2000 + (56.80 + 347.56) + j(350.43 - 56.34) = 2404.36 + j 294.09\text{ V}$$
  $$E_A = \sqrt{2404.36^2 + 294.09^2} = \mathbf{2422.28\text{ V}} \implies \text{VR} = \frac{2422.28 - 2000}{2000}\times 100\% = \mathbf{+21.11\%}$$

#### 24. **(p. 16, Q.6 a) — Even Semester Exam 2021 (EEE 2205))** What is synchronous reactance? Draw the phasor diagram of a loaded alternator considering three cases: (i) when load p.f. is unity, (ii) when load p.f. is zero lagging and (iii) when load p.f. is zero leading.

- **Synchronous Reactance ($X_S$):** A fictitious reactance representing the combined effect of **armature leakage reactance ($X_A$)** and **armature-reaction reactance ($X_{\text{AR}}$)**, i.e., $X_S = X_A + X_{\text{AR}}$.
- **Phasor Diagrams ($R_A \approx 0$):**
  - **(i) Unity PF:** $\mathbf{I}_A$ is along $\mathbf{V}_\phi$; $j X_S \mathbf{I}_A$ is at $90^\circ$ ahead of $\mathbf{V}_\phi$. Thus $\mathbf{E}_A = \mathbf{V}_\phi + j X_S \mathbf{I}_A$ leads $\mathbf{V}_\phi$ by $\delta$, with $E_A > V_\phi$.
  - **(ii) Zero PF Lagging:** $\mathbf{I}_A$ lags $\mathbf{V}_\phi$ by $90^\circ$; $j X_S \mathbf{I}_A$ is **in phase** with $\mathbf{V}_\phi$. Thus $E_A = V_\phi + I_A X_S$ ($\delta = 0^\circ$).
  - **(iii) Zero PF Leading:** $\mathbf{I}_A$ leads $\mathbf{V}_\phi$ by $90^\circ$; $j X_S \mathbf{I}_A$ is **opposite ($180^\circ$)** to $\mathbf{V}_\phi$. Thus $E_A = |V_\phi - I_A X_S|$ ($\delta = 0^\circ$).

#### 25. **(p. 16–17, Q.6 c) — Even Semester Exam 2021 (EEE 2205))** **[figure Involved]** A 3-phase, $600\text{ V}$ alternator has the following O.C.C. at normal speed:

| Field Amperes | 14 | 18 | 23 | 30 | 43 |
|---|---|---|---|---|---|
| Terminal Volts | 4000 | 5000 | 6000 | 7000 | 8000 |

With armature short-circuited and full-load current flowing the field current is $17\text{ A}$ and when the machine is supplying full-load of $2000\text{ kVA}$ at zero power factor, the field current is $42.5\text{ A}$ and the terminal voltage is $6000\text{ V}$. Determine the field current required when the machine is supplying full-load at $0.8\text{ p.f.}$ lagging.

![[attachments/fig_p09_q6_c.png]]

- *(Note: "600 V" in the problem text is a typographical error for **$6000\text{ V}$**, consistent with the OCC table and ZPF voltage.)*
- **Step 1 — Potier Triangle:**
  - Air-gap line passes through $(0,0)$ and $(14\text{ A}, 4000\text{ V})$, slope $= 4000/14 = 285.71\text{ V/A}$.
  - ZPF point: $B = (42.5\text{ A}, 6000\text{ V})$. Shift left by $I_{f,\text{SC}} = 17\text{ A}$ to get $A = (25.5\text{ A}, 6000\text{ V})$.
  - Draw a line from $A$ parallel to the air-gap line: $V = 6000 + 285.71(I_f - 25.5)$. It intersects the OCC at $C \approx (28.0\text{ A}, 6714.3\text{ V})$.
  - **Potier Reactance Drop (line):** $I_A X_P \text{ (line)} = 6714.3 - 6000 = 714.3\text{ V}$.
  - **Armature-Reaction Field Current:** $I_{f,\text{AR}} = 42.5 - 28.0 = 14.5\text{ A}$.
- **Step 2 — Internal EMF at $0.8\text{ PF Lagging}$ ($R_A \approx 0$, $\phi = 36.87^\circ$):**
  $$\mathbf{E}_L = 6000 + j 714.3(0.8 - j 0.6) = 6000 + 428.58 + j 571.44 = 6428.58 + j 571.44\text{ V}$$
  $$E_L = \sqrt{6428.58^2 + 571.44^2} = 6453.9\text{ V}, \qquad \delta = \tan^{-1}\left(\frac{571.44}{6428.58}\right) = 5.08^\circ$$
- **Step 3 — Field Current from OCC & Vector Sum:**
  - Interpolating OCC between $(23\text{ A}, 6000\text{ V})$ and $(30\text{ A}, 7000\text{ V})$:
    $$I_{f,e} = 23 + \frac{6453.9 - 6000}{7000 - 6000}(30 - 23) = 26.18\text{ A}$$
  - Total field current:
    $$I_f = \sqrt{I_{f,e}^2 + I_{f,\text{AR}}^2 + 2 I_{f,e} I_{f,\text{AR}} \sin(\phi + \delta)} = \sqrt{26.18^2 + 14.5^2 + 2(26.18)(14.5)\sin(36.87^\circ + 5.08^\circ)} = \mathbf{37.46\text{ A}}$$

#### 26. **(p. 18, Q.6 a) — Even Semester Exam 2020 (EEE 2205))** Draw the phasor diagram of a loaded alternator for leading power factor.

- For a **leading PF** ($\mathbf{I}_A$ leads $\mathbf{V}_\phi$ by $\theta$):
  1. Draw $\mathbf{V}_\phi$ along the horizontal reference ($0^\circ$).
  2. Draw $\mathbf{I}_A$ **leading** $\mathbf{V}_\phi$ by $+\theta$.
  3. Add $\mathbf{I}_A R_A$ parallel to $\mathbf{I}_A$ from the tip of $\mathbf{V}_\phi$.
  4. Add $j X_S \mathbf{I}_A$ perpendicular ($+90^\circ$) to $\mathbf{I}_A$ to reach the tip of $\mathbf{E}_A$.
  5. $\mathbf{E}_A$ leads $\mathbf{V}_\phi$ by torque angle $\delta$, and typically $|\mathbf{E}_A| < |\mathbf{V}_\phi|$.

#### 27. **(p. 18, Q.6 b) — Even Semester Exam 2020 (EEE 2205))** In which condition alternator produces negative voltage regulation? Explain with phasor diagram.

- **Condition:** When the alternator supplies a **leading (capacitive) power factor** load such that the magnetizing effect of armature reaction causes the full-load terminal voltage to exceed the no-load generated EMF ($V_\phi > E_A$).
- **Explanation:** From $\text{VR} = \dfrac{E_A - V_\phi}{V_\phi}\times 100\%$, when $V_\phi > E_A$, $\text{VR} < 0$. On the phasor diagram, because $\mathbf{I}_A$ leads $\mathbf{V}_\phi$, the $-j X_S \mathbf{I}_A$ drop points partially in the same direction as $\mathbf{E}_A$, boosting $V_\phi$ above $E_A$.

#### 28. **(p. 18, Q.6 d) — Even Semester Exam 2020 (EEE 2205))** **[figure Involved]** A $3.5\text{ MVA}$, Y-connected alternator rated at $4160\text{ V}$ at $50\text{ Hz}$ has the open circuit characteristic given by the following data:

| Field Current (A) | 50 | 100 | 150 | 200 | 250 | 300 | 350 | 400 | 450 |
|---|---|---|---|---|---|---|---|---|---|
| EMF (V) | 1620 | 3150 | 4160 | 4750 | 5130 | 5550 | 5700 | 5850 | 6000 |

A field current of $200\text{ A}$ is found necessary to circulate full load current on short circuit of the alternator. Calculate the full load voltage regulation at $0.8\text{ pf}$ lagging by ampere-turn method. Neglect resistance.

![[attachments/fig_p09_q6_d.png]]

- **Given:** $V_L = 4160\text{ V}$, $R_A = 0$, $\cos\phi = 0.8\text{ lag}$ ($\sin\phi = 0.6$).
- **Step 1 — Field Current for Rated Voltage ($I_{f0}$):** From OCC, $V_{\text{OC}} = 4160\text{ V}$ at $I_{f0} = 150\text{ A}$.
- **Step 2 — Field Current for Full-Load SC ($I_{f,\text{SC}}$):** Given $I_{f,\text{SC}} = 200\text{ A}$.
- **Step 3 — Total Field Current ($I_f$):**
  $$I_f = \sqrt{I_{f0}^2 + I_{f,\text{SC}}^2 + 2 I_{f0} I_{f,\text{SC}} \sin\phi} = \sqrt{150^2 + 200^2 + 2(150)(200)(0.6)} = \sqrt{98500} = 313.85\text{ A}$$
- **Step 4 — Open-Circuit Voltage & Regulation:**
  - Interpolating OCC between $I_f = 300\text{ A}$ ($5550\text{ V}$) and $350\text{ A}$ ($5700\text{ V}$):
    $$V_{\text{OC}} = 5550 + \frac{313.85 - 300}{350 - 300}(5700 - 5550) = 5591.5\text{ V}$$
  - Voltage Regulation:
    $$\text{VR} = \frac{5591.5 - 4160}{4160} \times 100\% = \mathbf{34.41\%}$$

#### 29. **(p. 20, Q.5 (b) — Even Semester Exam 2019 (EEE 2205))** Define static stability limit of a synchronous generator. Explain the effect of load changes on synchronous generator operating alone with necessary phasor diagram for unity lagging and leading pf.

- **Static Stability Limit:** The maximum steady-state electrical power a synchronous generator can deliver before losing synchronism when the load is increased gradually:
  $$P_{\max} = \frac{3 E_A V_\phi}{X_S} \quad (\text{occurring at torque angle } \delta = 90^\circ, \text{ assuming } R_A \approx 0)$$
- **Effect of Load Changes (Standalone Generator):**
  → *See Q.16 above for the phasor diagrams and terminal voltage behavior at lagging, unity, and leading PF.*

#### 30. **(p. 21, Q.6 (d) — Even Semester Exam 2019 (EEE 2205))** A $480\text{ V}$, $50\text{ Hz}$, Y-connected, six pole synchronous generator has a per phase synchronous reactance of $1.0\ \Omega$. Its full-load armature current is $60\text{ A}$ at $0.8\text{ pf.}$ Lagging. This generator has friction & windage losses of $1.5\text{ kW}$ and core losses of $1\text{ kW}$ at $60\text{ Hz}$ at full load. Ignore armature resistance. The field current has been adjusted so that the terminal voltage is $480\text{ V}$ at no load.
Determine the voltage regulation of this generator at $0.8\text{ pf.}$ Lagging, at $1.0\text{ pf.}$ and $0.8\text{ pf.}$ Leading.

- **Method A (Holding $E_A = V_{\text{NL,ph}} = 277.13\text{ V}$ constant, using $V_T$ from Q.20):**
  - (i) $0.8\text{ lag}$: $V_T = 410.39\text{ V} \implies \text{VR} = \dfrac{480 - 410.39}{410.39}\times 100\% = \mathbf{16.96\%}$
  - (ii) $1.0\text{ PF}$: $V_T = 468.61\text{ V} \implies \text{VR} = \dfrac{480 - 468.61}{468.61}\times 100\% = \mathbf{2.43\%}$
  - (iii) $0.8\text{ lead}$: $V_T = 535.10\text{ V} \implies \text{VR} = \dfrac{480 - 535.10}{535.10}\times 100\% = \mathbf{-10.30\%}$
- *(Note: If instead $V_{\text{FL,ph}} = 277.13\text{ V}$ is taken as rated full-load voltage and $E_A = |V_\phi + j X_S \mathbf{I}_A|$ is computed, the values are $14.31\%$, $2.32\%$, and $-11.28\%$; Method A matches the given condition "$V_T = 480\text{ V}$ at no load".)*

#### 31. **(p. 22, Q.6 (a) — Even Semester Exam 2018 (EEE 2205))** Considering the leading pf balanced load, draw the phasor diagram of an alternator and hence derive the equation of generated voltage.

- **Phasor Diagram:** Same as Q.26 ($\mathbf{I}_A$ leads $\mathbf{V}_\phi$ by $\theta$).
- **Derivation:** Projecting $\mathbf{E}_A = \mathbf{V}_\phi + \mathbf{I}_A R_A + j X_S \mathbf{I}_A$ onto the $\mathbf{V}_\phi$ (horizontal) and perpendicular (vertical) axes:
  - Horizontal component: $V_\phi + I_A R_A \cos\theta + I_A X_S \sin\theta$
  - Vertical component: $I_A X_S \cos\theta - I_A R_A \sin\theta$
  - Magnitude of generated EMF per phase:
    $$E_A = \sqrt{(V_\phi + I_A R_A \cos\theta + I_A X_S \sin\theta)^2 + (I_A X_S \cos\theta - I_A R_A \sin\theta)^2}$$
    *(Equivalently, resolving along $\mathbf{I}_A$: $E_A = \sqrt{(V_\phi\cos\theta + I_A R_A)^2 + (V_\phi\sin\theta - I_A X_S)^2}$.)*

#### 32. **(p. 22, Q.6 (b) — Even Semester Exam 2018 (EEE 2205))** Explain the effect of change in load on the terminal voltage of a synchronous generator, with necessary phasor diagrams, if it is operated under lagging power pf loading conditions.

→ *Very similar to Q.16 (lagging PF case) — see Q.16.*
- **Key Summary:** As $I_A$ increases at a lagging PF (with $I_f$ and speed fixed), the demagnetizing armature reaction and $j X_S \mathbf{I}_A$ drop increase, causing $V_\phi$ to **drop markedly**.

#### 33. **(p. 22, Q.6 (c) — Even Semester Exam 2018 (EEE 2205))** The effective resistance of a 3-phase, Y-connected $50\text{ Hz}$, $2200\text{ V}$ alternator is $0.5\ \Omega/\text{phase}$. On short circuit a field current of $40\text{ A}$ gives the full load current $200\text{ A}$. A line to line emf of $1100\text{ V}$ is produced on open circuit with the same field current. Determine the synchronous impedance. Also compute the power angle at full load $0.8$ lagging pf.

- **Given:** $V_L = 2200\text{ V} \implies V_\phi = \dfrac{2200}{\sqrt{3}} = 1270.17\text{ V}$, $R_A = 0.5\ \Omega$, $I_A = 200\text{ A}$, $V_{\text{OC,LL}} = 1100\text{ V}$ at $I_f = 40\text{ A}$.
- **Synchronous Impedance & Reactance:**
  $$Z_S = \frac{V_{\text{OC,LL}}/\sqrt{3}}{I_{\text{SC}}} = \frac{1100/\sqrt{3}}{200} = \mathbf{3.1754\ \Omega/\text{ph}}$$
  $$X_S = \sqrt{Z_S^2 - R_A^2} = \sqrt{3.1754^2 - 0.5^2} = \mathbf{3.1358\ \Omega/\text{ph}}$$
- **Generated EMF & Power Angle ($\delta$) at $0.8\text{ PF Lagging}$ ($\theta = -\cos^{-1}0.8 = -36.87^\circ$):**
  - Polar-to-rectangular current: $\mathbf{I}_A = 200\angle{-36.87^\circ} = 200(0.8 - j 0.6) = 160 - j 120\text{ A}$.
  - Impedance drop: $\mathbf{I}_A Z_S = (160 - j 120)(0.5 + j 3.1358) = (80 + 376.30) + j(501.73 - 60) = 456.30 + j 441.73\text{ V}$.
  - Internal EMF:
    $$\mathbf{E}_A = 1270.17 + (456.30 + j 441.73) = 1726.47 + j 441.73\text{ V}$$
    $$E_A = \sqrt{1726.47^2 + 441.73^2} = 1782.08\text{ V}, \qquad \delta = \tan^{-1}\left(\frac{441.73}{1726.47}\right) = \mathbf{14.35^\circ}$$
  - **Power angle:** $\delta = \mathbf{14.35^\circ}$.

#### 34. **(p. 23, Q.5 (c) — Even Semester Exam 2017 (EEE 2205))** A $187\text{ kVA}$, $600\text{ V}$, $60\text{ Hz}$ three-phase generator is Y-connected. The effective armature resistance per phase is $0.15\ \Omega$ and the armature reactance per phase is $0.60\ \Omega$. At full load, determine the generated line voltage for (i) $0.80$ lagging power factor and (ii) $0.80$ leading power factor.

- **Given:** $S = 187\text{ kVA}$, $V_L = 600\text{ V} \implies V_\phi = \dfrac{600}{\sqrt{3}} = 346.41\text{ V}$, $Z_S = 0.15 + j 0.60\ \Omega$.
- **Full-Load Current:** $I_A = \dfrac{187\times 10^3}{\sqrt{3}\times 600} = 179.94\text{ A}$.
- **(i) $0.80\text{ PF Lagging}$ ($\mathbf{I}_A = 179.94\angle{-36.87^\circ} = 143.95 - j 107.96\text{ A}$):**
  $$\mathbf{E}_A = 346.41 + (143.95 - j 107.96)(0.15 + j 0.60) = 346.41 + (21.59 + 64.78) + j(86.37 - 16.19) = 432.78 + j 70.18\text{ V}$$
  $$E_A = \sqrt{432.78^2 + 70.18^2} = 438.43\text{ V} \implies E_L = \sqrt{3} E_A = \mathbf{759.39\text{ V}}$$
- **(ii) $0.80\text{ PF Leading}$ ($\mathbf{I}_A = 179.94\angle{+36.87^\circ} = 143.95 + j 107.96\text{ A}$):**
  $$\mathbf{E}_A = 346.41 + (143.95 + j 107.96)(0.15 + j 0.60) = 346.41 + (21.59 - 64.78) + j(86.37 + 16.19) = 303.22 + j 102.57\text{ V}$$
  $$E_A = \sqrt{303.22^2 + 102.57^2} = 320.10\text{ V} \implies E_L = \sqrt{3} E_A = \mathbf{554.43\text{ V}}$$

#### 35. **(p. 23–24, Q.6 (b) — Even Semester Exam 2017 (EEE 2205))** Why is it generally unnecessary and even undesirable to compensate for armature reaction in ac dynamos?

1. **No Commutation Issue:** Unlike DC machines, AC synchronous machines have no commutator, so flux distortion by armature reaction does not cause brush sparking.
2. **Voltage Easily Regulated:** Terminal voltage drop from demagnetizing armature reaction is easily compensated by adjusting the DC field current via an **AVR**.
3. **High Short-Circuit Current Limiting:** Synchronous reactance ($X_S$, largely due to armature reaction) limits destructive short-circuit fault currents; compensating it would dangerously increase fault currents.
4. **Cost & Complexity:** Adding compensating windings in stator/rotor faces would add significant cost, weight, and copper loss with little benefit.

#### 36. **(p. 24, Q.6 (c) — Even Semester Exam 2017 (EEE 2205))** Explain how the synchronous impedance and armature resistance can be determined in a synchronous generator.

1. **Armature Resistance ($R_A$):**
   - Apply a low **DC voltage** between any two stator terminals (with rotor stationary) and measure $V_{\text{DC}}$ and $I_{\text{DC}}$.
   - For a Y-connected stator: $R_{\text{DC}} = \dfrac{V_{\text{DC}}}{2 I_{\text{DC}}}$.
   - Multiply by an AC/skin-effect factor ($\approx 1.2\text{–}1.3$) to obtain effective AC resistance $R_A$.
2. **Synchronous Impedance ($Z_S$):**
   - Run the generator at rated speed with open terminals (**OCC**) to record $V_{\text{OC,LL}}$ vs. $I_f$.
   - Short-circuit the stator terminals through ammeters (**SCC**) and record $I_{\text{SC}}$ vs. $I_f$.
   - At a common field current $I_f$:
     $$Z_S = \frac{V_{\text{OC,LL}}/\sqrt{3}}{I_{\text{SC}}}, \qquad X_S = \sqrt{Z_S^2 - R_A^2}$$

---

### **Parallel Operation, Synchronizing, House Diagrams & Grid Interaction (2017–2023)**

> [!abstract]- Core Concepts: Parallel Operation, Synchronizing, House Diagrams & Grid Interaction (2017–2023)
> - **Four Conditions for Paralleling:**
>   1. Equal **RMS line-to-line voltages** ($V_{L,\text{gen}} = V_{L,\text{bus}}$).
>   2. Equal **frequencies** ($f_{\text{gen}}$ slightly higher than $f_{\text{bus}}$ so it picks up load as a generator rather than motoring).
>   3. Same **phase sequence** (e.g., $A\text{-}B\text{-}C$).
>   4. **Zero phase difference** ($\Delta\theta = 0^\circ$) at the instant of closing the breaker.
> - **Infinite Bus:** A power system so large that its **terminal voltage ($V_T$) and frequency ($f$)** remain constant regardless of the active ($P$) or reactive ($Q$) power supplied or absorbed by the single generator.
> - **Frequency–Power & Voltage–Reactive Power Characteristics:**
>   $$P = s_p (f_{\text{nl}} - f_{\text{sys}}), \qquad Q = s_q (V_{\text{nl}} - V_T)$$
>   - **Increasing Governor Set Point ($f_{\text{nl}} \uparrow$):** Increases **active power $P$** and torque angle $\delta$ while $|\mathbf{E}_A|$ remains constant (assuming $I_f$ is unchanged).
>   - **Increasing Field Current ($I_f \uparrow \implies E_A \uparrow$):** On an infinite bus, $P$ stays constant ($E_A \sin\delta = \text{const}$) while **reactive power $Q$ supplied increases** (more lagging PF / over-excited).
> - **Two Generators in Parallel (Isolated Grid):**
>   - $P_1 + P_2 = P_{\text{load}}$, $Q_1 + Q_2 = Q_{\text{load}}$, $f_1 = f_2 = f_{\text{sys}}$, $V_1 = V_2 = V_T$.
>   - **Shift $P$ without changing $f_{\text{sys}}$:** Increase governor set point of one, decrease the other by the same amount.
>   - **Shift $f_{\text{sys}}$ without changing $P$ sharing:** Increase (or decrease) both governor set points equally.
>   - **Shift $Q$ without changing $V_T$:** Increase $I_f$ of one, decrease $I_f$ of the other.
>   - **Shift $V_T$ without changing $Q$ sharing:** Increase (or decrease) both field currents equally.

#### 37. **(p. 10, Q.6 (a) — Topic-Wise PYQ, Series 21)** Explain why is using a synchroscope a better approach in synchronizing an alternator to a bus?

1. **Direct Visual Indication of Speed Difference:** The pointer rotates **clockwise ("Fast")** if $f_{\text{gen}} > f_{\text{bus}}$ and **counterclockwise ("Slow")** if $f_{\text{gen}} < f_{\text{bus}}$, whereas lamps only flicker at $|f_{\text{gen}} - f_{\text{bus}}|$ without showing which machine is faster.
2. **Exact Phase-Angle Measurement:** The 12 o'clock position ($0^\circ$) shows the **exact instant of zero phase difference** with high precision, unlike lamps which appear dark over a wide band of angles ($\pm 15^\circ\text{–}30^\circ$).
3. **Combined with Phase-Sequence Check:** Once phase sequence is verified, a synchroscope makes closing the breaker smooth, fast, and free of damaging synchronizing surges.

#### 38. **(p. 10, Q.6 (b) — Topic-Wise PYQ, Series 21)** With the help of the house diagram explain the necessity of having a higher frequency of the upcoming generator than the infinite bus.

- On the **house diagram** ($f$ vs. $P$, with the infinite bus vertical line at $f_{\text{sys}}$ and the generator's drooping $P$-$f$ curve):
  - **If $f_{\text{nl,gen}} > f_{\text{sys}}$ (slightly higher):** When the breaker closes, the generator operates below its no-load frequency, so $P = s_p(f_{\text{nl}} - f_{\text{sys}}) > 0$. It immediately **supplies positive real power** to the bus (acts as a **generator**).
  - **If $f_{\text{nl,gen}} < f_{\text{sys}}$ (lower):** When the breaker closes, $P = s_p(f_{\text{nl}} - f_{\text{sys}}) < 0$. The machine **absorbs real power** from the bus and acts as a **motor**, tripping reverse-power protection relays.

#### 39. **(p. 10, Q.6 (c) — Topic-Wise PYQ, Series 21)** Suppose a generator is connected to an infinite bus. Then show the impact of changing the value of the field current without changing the rotor speed. Explain with suitable phasor diagram.

- **Constraints on Infinite Bus:** $V_\phi$ and $f$ are fixed; since governor/prime mover input is unchanged, real power $P = \dfrac{3 E_A V_\phi}{X_S}\sin\delta = \text{constant} \implies E_A\sin\delta = \text{constant}$ (tip of $\mathbf{E}_A$ moves along a **horizontal line** parallel to $\mathbf{V}_\phi$) and $I_A\cos\theta = \text{constant}$ (tip of $\mathbf{I}_A$ moves along a **vertical line**).
- **Increasing $I_f$ (Over-excitation):**
  - $|\mathbf{E}_A|$ increases, $\delta$ decreases so $E_A\sin\delta$ stays constant.
  - $\mathbf{I}_A$ shifts more **lagging**, increasing **reactive power $Q$ supplied** to the bus.
- **Decreasing $I_f$ (Under-excitation):**
  - $|\mathbf{E}_A|$ decreases, $\delta$ increases.
  - $\mathbf{I}_A$ shifts toward **leading**, so the generator supplies less $Q$ (or absorbs $Q$ from the bus).

#### 40. **(p. 10–11, Q.6 (d) — Topic-Wise PYQ, Series 21)** A $480\text{-V}$, $250\text{ kVA}$, $0.8\text{ pf-lagging}$, two-pole, three phase, $60\text{ Hz}$ synchronous generators prime mover speed (No load) is $3650\text{ rpm}$ and speed (Full load) is $3570\text{ rpm}$. It is operating in parallel with a $480\text{-V}$, $250\text{ kVA}$, $0.85\text{ pf-lagging}$, 4-pole, $60\text{ Hz}$ synchronous generator whose prime mover has a no load speed of $1800\text{ rpm}$ and full load speed of $1780\text{ rpm}$. The load supplied by two generators consists of $300\text{ kW}$ at $0.8\text{ pf}$ lagging. (i) Find the operating frequency of the system, (ii) Find the power supplied by each generators.

- **Generator 1 ($P_1 = 2$-pole):**
  - $f_{\text{nl},1} = \dfrac{2 \times 3650}{120} = 60.8333\text{ Hz}$, $\quad f_{\text{fl},1} = \dfrac{2 \times 3570}{120} = 59.5000\text{ Hz}$
  - $P_{\text{rated},1} = 250 \times 0.8 = 200\text{ kW} \implies s_{p1} = \dfrac{200}{60.8333 - 59.5000} = 150.00\text{ kW/Hz}$
- **Generator 2 ($P_2 = 4$-pole):**
  - $f_{\text{nl},2} = \dfrac{4 \times 1800}{120} = 60.0000\text{ Hz}$, $\quad f_{\text{fl},2} = \dfrac{4 \times 1780}{120} = 59.3333\text{ Hz}$
  - $P_{\text{rated},2} = 250 \times 0.85 = 212.5\text{ kW} \implies s_{p2} = \dfrac{212.5}{60.0000 - 59.3333} = 318.75\text{ kW/Hz}$
- **(i) Operating Frequency ($f_{\text{sys}}$):**
  $$P_1 + P_2 = s_{p1}(f_{\text{nl},1} - f_{\text{sys}}) + s_{p2}(f_{\text{nl},2} - f_{\text{sys}}) = 300$$
  $$150(60.8333 - f_{\text{sys}}) + 318.75(60 - f_{\text{sys}}) = 300 \implies 9125.0 + 19125.0 - 468.75 f_{\text{sys}} = 300$$
  $$468.75 f_{\text{sys}} = 28250.0 - 300 = 27950.0 \implies f_{\text{sys}} = \mathbf{59.6267\text{ Hz}}$$
- **(ii) Power Supplied by Each Generator:**
  - $P_1 = 150(60.8333 - 59.6267) = \mathbf{181.00\text{ kW}}$
  - $P_2 = 318.75(60.0000 - 59.6267) = \mathbf{119.00\text{ kW}}$

#### 41. **(p. 11, (c) — Topic-Wise PYQ, Series 21)** Explain the conditions for paralleling of alternators.

1. **Equal RMS Line Voltages:** Prevents large circulating reactive currents upon closing the breaker.
2. **Equal Frequencies:** ($f_{\text{incoming}}$ slightly higher than $f_{\text{bus}}$) ensures the incoming machine immediately takes load as a generator rather than motoring.
3. **Same Phase Sequence:** ($A\text{-}B\text{-}C$ matches bus) prevents catastrophic short-circuit currents across two phases.
4. **Zero Phase Angle Difference:** Phase voltages of the incoming machine and bus must be in phase ($\Delta\theta = 0^\circ$) at the instant of breaker closure to avoid severe mechanical and electrical shock.

#### 42. **(p. 15, Q.6 (b) — Odd Semester Exam 2023 (20 Series))** For synchronization, using 3-lamps method, which condition cannot be fulfilled. Explain the process to solve this problem.

- **Condition Not Directly Fulfilled (or Checked):** The **3-lamps method** (all-dark or two-bright-one-dark) checks frequency equality, phase sequence, and approximate phase coincidence, **but it cannot directly indicate whether the incoming generator's voltage magnitude equals the bus voltage** (since lamps only respond to voltage *differences*, and cannot distinguish small voltage mismatches from phase mismatches) **nor can the all-dark method tell which machine is faster**.
- **How to Solve:**
  1. Use a **voltmeter** across the incoming generator and bus to match RMS line voltages ($V_{\text{gen}} = V_{\text{bus}}$) before checking the lamps.
  2. Use the **two-bright, one-dark** lamp connection (or a **synchroscope** + **phase-sequence indicator**) so the direction of lamp-glow rotation (or synchroscope needle) explicitly shows whether the incoming machine is **fast** or **slow** and pinpoints the exact $0^\circ$ closing instant.

#### 43. **(p. 15, Q.6 (c) — Odd Semester Exam 2023 (20 Series))** With the help of proper vector diagram, show the process of increasing the active power sharing of a generator connected to an infinite bus.

- **Process:** Increase the **governor set point** (fuel/steam/water admission to the prime mover) while keeping field current $I_f$ constant.
- **Effect on Vector Diagram:**
  - Since $I_f$ and $f$ are constant, $|\mathbf{E}_A|$ remains **constant** (its tip moves along a circular arc of radius $E_A$).
  - Increasing mechanical torque advances the rotor, increasing **torque angle $\delta$**.
  - Since $P = \dfrac{3 E_A V_\phi}{X_S}\sin\delta$, active power $P$ increases, and $I_A\cos\theta$ (in-phase current component) increases proportionally.

#### 44. **(p. 16, Q.6 b) — Even Semester Exam 2021 (EEE 2205))** Describe the following effects when paralleling alternators under loaded condition:
(i) change in excitation
(ii) change in mechanical input

- **(i) Change in Excitation ($I_f$):**
  - Alters the internal EMF $E_A$ and therefore changes the **reactive power ($Q$) sharing** (and power factor) between alternators.
  - **Active power ($P$) sharing is unaffected** (since prime mover mechanical input hasn't changed); only a reactive circulating current flows between the machines.
- **(ii) Change in Mechanical Input (Governor Set Point):**
  - Shifts the $P$-$f$ droop curve up/down, changing the **active power ($P$) sharing** and/or system frequency.
  - The machine whose governor set point is raised takes **more active load**; if the other machine's governor is unchanged, system frequency also rises slightly.

#### 45. **(p. 18, Q.6 c) — Even Semester Exam 2020 (EEE 2205))** Why it is preferred to have the frequency of the incoming alternator slightly higher than that of the running one? Briefly describe the synchronizing lamp for synchronizing two 3-phase alternators.

- **Why Slightly Higher Frequency:** → *See Q.38 above (ensures the machine immediately supplies positive power as a generator rather than motoring).*
- **Synchronizing Lamps:**
  - **All-Dark Method:** Three lamps connected directly across the corresponding breaker contacts ($A\text{-}A'$, $B\text{-}B'$, $C\text{-}C'$). All three flicker together if phase sequence is correct; breaker is closed at the middle of the dark period.
  - **Two-Bright, One-Dark (Siemens-Halske) Method:** One lamp across $A\text{-}A'$, and two cross-connected across $B\text{-}C'$ and $C\text{-}B'$. Lamps appear to rotate; the breaker is closed when the direct lamp ($A\text{-}A'$) is **dark** and the two cross-connected lamps are **equally bright**.

#### 46. **(p. 21, Q.6 (a) — Even Semester Exam 2019 (EEE 2205))** Define infinite Bus Bar. Explain the effect of armature reaction of Alternator for over-excited & under-excited condition.

- **Infinite Bus Bar:** A power grid/bus so large that its **terminal voltage ($V_T$) and frequency ($f$)** remain constant regardless of the real or reactive power drawn or supplied by any single generator connected to it.
- **Armature Reaction on Infinite Bus:**
  - **Over-Excited ($E_A \cos\delta > V_\phi$):** Generator supplies lagging current ($Q > 0$); armature reaction is **demagnetizing** (opposes the excess rotor flux to keep net air-gap flux constant at the value required by $V_\phi$).
  - **Under-Excited ($E_A \cos\delta < V_\phi$):** Generator draws lagging / supplies leading current ($Q < 0$); armature reaction is **magnetizing** (aids the weak rotor flux to maintain constant net air-gap flux).

#### 47. **(p. 21, Q.6 (b) — Even Semester Exam 2019 (EEE 2205))** Write down the condition of parallel operation of synchronous generator.

→ *Very similar to Q.41 above — see Q.41.*

#### 48. **(p. 21, Q.6 (c) — Even Semester Exam 2019 (EEE 2205))** Why must the oncoming generator on power system be paralleled at a higher frequency than that of the running system?

→ *Very similar to Q.38 above — see Q.38.*

#### 49. **(p. 22, Q.8 (a) — Even Semester Exam 2018 (EEE 2205))** Why do we prefer to use generators in parallel instead of using a large generator to meet up the load?

1. **Reliability & Continuity of Supply:** If one unit fails or trips, the remaining units continue supplying critical loads.
2. **Scheduled Maintenance:** Individual units can be shut down for inspection/repair without interrupting power.
3. **Higher Efficiency (Economic Dispatch):** Units can be switched on/off as load varies so running machines operate near their peak-efficiency rated load.
4. **Future Expansion:** Additional units can be added as system demand grows without replacing the entire plant.
5. **Physical Size & Cost Limits:** Avoids the prohibitive size, weight, and spare-parts cost of a single gigantic unit.

#### 50. **(p. 22, Q.8 (b) — Even Semester Exam 2018 (EEE 2205))** What do you mean by infinite bus? Point out the conditions that have to be satisfied before an alternator can be connected to the bus.

→ *Very similar to Q.46 (infinite bus) and Q.41 (paralleling conditions) — see Q.46 and Q.41.*

#### 51. **(p. 22, Q.8 (c) — Even Semester Exam 2018 (EEE 2205))** Two generators are set to supply the same load. Generator 1 has a no-load frequency of $51.5\text{ Hz}$ and a slope $s_{p1}$ of $1\text{ MW/Hz}$. Generator 2 has a no-load frequency of $51.0\text{ Hz}$ and a slope $s_{p2}$ of $1\text{ MW/Hz}$. The two generators are supplying a real load of $2.5\text{ MW}$ at $0.8\text{ PF}$ lagging. Find the system frequency and power supplied by each generator.

- **Given:** $f_{\text{nl},1} = 51.5\text{ Hz}$, $s_{p1} = 1\text{ MW/Hz}$, $f_{\text{nl},2} = 51.0\text{ Hz}$, $s_{p2} = 1\text{ MW/Hz}$, $P_{\text{load}} = 2.5\text{ MW}$.
- **System Frequency ($f_{\text{sys}}$):**
  $$P_1 + P_2 = s_{p1}(f_{\text{nl},1} - f_{\text{sys}}) + s_{p2}(f_{\text{nl},2} - f_{\text{sys}}) = 2.5$$
  $$1(51.5 - f_{\text{sys}}) + 1(51.0 - f_{\text{sys}}) = 2.5 \implies 2 f_{\text{sys}} = 100.0 \implies f_{\text{sys}} = \mathbf{50.00\text{ Hz}}$$
- **Power Supplied by Each Generator:**
  - $P_1 = 1(51.5 - 50.0) = \mathbf{1.50\text{ MW}}$
  - $P_2 = 1(51.0 - 50.0) = \mathbf{1.00\text{ MW}}$

#### 52. **(p. 23, Q.6 (a) — Even Semester Exam 2017 (EEE 2205))** How can the reactive power sharing between two generators be controlled without affecting the system's terminal voltage?

- **Method:** Simultaneously **increase the field current ($I_f$) of one generator** and **decrease the field current ($I_f$) of the other generator** by an equal amount (assuming identical $Q$-$V$ droop slopes).
- **Effect:** The generator with higher $I_f$ supplies **more reactive power ($Q$)**, while the generator with lower $I_f$ supplies **less $Q$**, keeping $Q_1 + Q_2 = Q_{\text{load}}$ and the **terminal voltage $V_T$ constant**.

---

### **Additional Synchronous Generator Questions from 2016–2002 Papers**

> [!abstract]- Core Concepts: Additional Synchronous Generator Questions from 2016–2002 Papers
> - **Winding & Harmonic Principles:**
>   - Distributed windings spread coils over $q$ slots/pole/phase ($K_d < 1$), smoothing the EMF waveform and improving cooling.
>   - Y-connected 3-phase alternators naturally cancel **3rd-order (triplen) harmonics** in line-to-line voltage ($V_{L} = \sqrt{3}V_{\text{ph}}$ for fundamental, $0$ for $3n$ harmonics).
>   - **60 Hz $\to$ 50 Hz Derating:** At $50\text{ Hz}$, flux must not exceed saturation ($V/f = \text{const}$), so terminal voltage (and kVA) must be derated to $\dfrac{5}{6} \approx 83.3\%$ of $60\text{ Hz}$ rating.
> - **Salient-Pole Two-Reaction Theory (Blondel):**
>   - Resolves $\mathbf{I}_A$ into direct-axis ($\mathbf{I}_d$, along field poles) and quadrature-axis ($\mathbf{I}_q$, interpolar) components:
>     $$E_A = V_\phi\cos\delta + I_A R_A \cos\psi + I_d X_d, \qquad P = \frac{E_A V_\phi}{X_d}\sin\delta + \frac{V_\phi^2}{2}\left(\frac{1}{X_q} - \frac{1}{X_d}\right)\sin 2\delta$$
>   - **Slip Test:** Measures $X_d = V_{\max}/I_{\min}$ and $X_q = V_{\min}/I_{\max}$.
> - **Synchronizing Power & Torque:**
>   $$P_{\text{syn}} = \frac{3 E_A V_\phi}{X_S}\cos\delta\ \text{(W/elec rad)}, \qquad T_{\text{syn}} = \frac{P_{\text{syn}}}{\omega_s}$$
> - **Damper Windings:** Short-circuited copper bars in pole faces that damp **hunting** (rotor oscillations) and suppress negative-sequence fields during unbalanced faults.
> - **Losses & Calibrated DC Motor:** Copper ($I^2R$), core (hysteresis + eddy), mechanical (friction & windage), and stray-load losses; separated by driving the alternator with a calibrated DC motor.

#### 53. **(p. 26, Q.5 (a) — Even Semester Exam 2016 (EEE 2205))** Explain the operation of a brushless exciter based synchronous generator.

→ *Very similar to Q.2 above — see answer to Q.2.*

#### 54. **(p. 26, Q.5 (b) — Even Semester Exam 2016 (EEE 2205))** Define salient and cylindrical poles. What factors determine the type of field construction to be used for a particular ac generator?

- **Definitions:** → *See Q.1 above for salient-pole vs. cylindrical-pole rotor definitions.*
- **Determining Factors:**
  1. **Prime Mover Speed:** High-speed steam/gas turbines ($1500\text{–}3600\text{ rpm}$, $2\text{–}4$ poles) require **cylindrical** rotors; low/medium-speed hydro/diesel units ($100\text{–}1500\text{ rpm}$, many poles) use **salient-pole** rotors.
  2. **Centrifugal Stress & Mechanical Strength:** High-speed rotors need solid forged cylindrical construction.
  3. **Cooling & Windage Losses:** Cylindrical rotors have lower windage loss and noise at high speeds.

#### 55. **(p. 26, Q.5 (c) — Even Semester Exam 2016 (EEE 2205))** Explain synchronous method to determine the synchronous impedance of an alternator. Why is the synchronous impedance method known as pessimistic method?

- **Determining $Z_S$:** → *See Q.36 above (OCC + SCC + DC resistance test).*
- **Why Pessimistic:**
  - $Z_S$ is calculated from the **unsaturated** short-circuit test (or air-gap line), which yields a **larger $Z_S$** than exists under normal saturated load conditions.
  - Using this larger $Z_S$ predicts a **higher voltage drop** and therefore a **higher (worse) voltage regulation** than the actual machine exhibits—hence "pessimistic".

#### 56. **(p. 26, Q.6 (b) — Even Semester Exam 2016 (EEE 2205))** Why are distributed winding used instead of concentrated winding in an ac machine stator?

1. **More Sinusoidal EMF Waveform:** Distribution ($K_d < 1$) significantly attenuates higher-order slot/space harmonics.
2. **Better Heat Dissipation:** Spreading conductors across multiple slots distributes copper losses evenly and improves cooling.
3. **Better Utilization of Stator Core:** Uses the entire stator periphery instead of concentrating flux in a few teeth.
4. **Reduced Armature Leakage Reactance:** Spreading coils lowers slot leakage inductance.

#### 57. **(p. 26, Q.6 (c) — Even Semester Exam 2016 (EEE 2205))** Explain why the output waveform of Y-connected alternator displays no third order `[harmonics]`.

- In a balanced 3-phase system, the fundamental phase voltages are $120^\circ$ apart, but the **3rd harmonics** are $3 \times 120^\circ = 360^\circ$ apart—meaning they are **in phase (co-phasal)** across all three phases ($a$, $b$, $c$).
- In a **Y-connection**, the line-to-line voltage is $v_{ab} = v_{an} - v_{bn}$.
- Since the 3rd-harmonic components $v_{an,3}$ and $v_{bn,3}$ are identical in magnitude and phase, they **cancel out completely**:
  $$v_{ab,3} = v_{an,3} - v_{bn,3} = 0$$
- Thus, line-to-line output voltages contain **no 3rd-order (or triplen) harmonics**.

#### 58. **(p. 26, Q.6 (d) — Even Semester Exam 2016 (EEE 2205))** `[Find]` the pitch factor for a polyphase alternator whose coils are wound with a $9/10$ coil pitch.

- **Coil span ($\rho$):** $\dfrac{9}{10} \times 180^\circ = 162^\circ$ electrical ($\alpha = 180^\circ - 162^\circ = 18^\circ$).
- **Pitch Factor:**
  $$K_p = \cos\left(\frac{18^\circ}{2}\right) = \sin\left(\frac{162^\circ}{2}\right) = \cos(9^\circ) = \mathbf{0.9877}$$

#### 59. **(p. 26, Q.8 (b) — Even Semester Exam 2016 (EEE 2205))** How an operator can determine which alternator is slightly faster during synchronizing two alternators using lamp method? Also mention the advantages of two-bright one-dark lamp method of synchronization?

- **Determining Which Alternator is Faster:**
  - Using the **all-dark method** alone, it is **impossible** to tell which machine is faster; however, if the operator **slightly increases** the incoming machine's governor speed and the **flicker rate decreases**, the incoming machine was **slower** (and vice versa).
  - Using the **two-bright, one-dark** method, the apparent **direction of rotation** of the glowing lamps (e.g., clockwise vs. counterclockwise) directly indicates whether the incoming machine is **fast** or **slow**.
- **Advantages of Two-Bright, One-Dark Method:**
  1. Clearly indicates whether the incoming machine is **too fast or too slow** via lamp rotation direction.
  2. Higher sensitivity near $0^\circ$ phase difference (the two bright lamps change brightness rapidly with phase angle, giving a sharper synchronizing instant than the flat dark band).

#### 60. **(p. 26, Q.8 (c) — Even Semester Exam 2016 (EEE 2205))** Two alternators, working in parallel, supply the following loads:
(i) Lighting load of $500\text{ kW}$.
(ii) $1000\text{ kW}$ at pf $0.9$ lagging
(iii) $800\text{ kW}$ at pf $0.8$ lagging
(iv) $500\text{ kW}$ at pf $0.9$ leading
One alternator is supplying $1400\text{ kW}$ at $0.95$ pf lagging. Calculate the kW output and pf of the other machine.

- **Total Load:**
  - $P_{\text{tot}} = 500 + 1000 + 800 + 500 = 2800\text{ kW}$
  - $Q_{\text{tot}} = 0 + 1000\tan(25.84^\circ) + 800\tan(36.87^\circ) - 500\tan(25.84^\circ)$
    $$Q_{\text{tot}} = 0 + 484.32 + 600.00 - 242.16 = 842.16\text{ kVAR (lagging)}$$
- **Alternator 1:** $P_1 = 1400\text{ kW}$, $\quad Q_1 = 1400\tan(\cos^{-1}0.95) = 1400\tan(18.19^\circ) = 460.16\text{ kVAR (lagging)}$.
- **Alternator 2:**
  - $P_2 = P_{\text{tot}} - P_1 = 2800 - 1400 = \mathbf{1400\text{ kW}}$
  - $Q_2 = Q_{\text{tot}} - Q_1 = 842.16 - 460.16 = 382.00\text{ kVAR (lagging)}$
  - $\phi_2 = \tan^{-1}\left(\dfrac{382.00}{1400}\right) = 15.26^\circ \implies \text{pf}_2 = \cos(15.26^\circ) = \mathbf{0.9647\text{ lagging}}$

#### 61. **(p. 27, Q.6 (a) — Even Semester Exam 2015 (EEE 2205))** Explain how the division of load is accomplished by controlling the admission of fuel to the prime movers.

- Each alternator's prime mover governor has a drooping frequency–power characteristic: $P = s_p (f_{\text{nl}} - f_{\text{sys}})$.
- Increasing fuel/steam admission to Machine 1's prime mover raises its no-load frequency set point $f_{\text{nl},1}$ (shifting its $P$-$f$ curve upward).
- Since both machines are locked to the same system frequency $f_{\text{sys}}$, Machine 1 picks up **more active power ($P_1 \uparrow$)** while Machine 2's active power **decreases ($P_2 \downarrow$)** (if $f_{\text{nl},2}$ is lowered or held fixed on an infinite bus).

#### 62. **(p. 27, Q.6 (c) — Even Semester Exam 2015 (EEE 2205))** **[figure Involved]** The open and short circuit test readings for a 3-phase star connected $1000\text{ kVA}$, $2000\text{ V}$, $50\text{ Hz}$ synchronous generator are:

| Field Current in Amps: | 10 | 20 | 25 | 30 | 40 | 50 |
|---|---|---|---|---|---|---|
| O.C. Terminal Voltage in Volts: | 800 | 1500 | 1760 | 2000 | 2350 | 2600 |
| S.C. Armature Current in Amps: | -- | 200 | 250 | 300 | -- | -- |

The armature effective resistance is $0.2\ \Omega$ per phase. Calculate the full load percentage voltage regulation at (i) $0.7\text{ p.f.}$ lagging and (ii) $0.7\text{ p.f.}$ leading by mmf method.

![[attachments/fig_p27_q6_c.png]]

- **Rated Values:** $V_\phi = \dfrac{2000}{\sqrt{3}} = 1154.70\text{ V}$, $\quad I_{A,\text{rated}} = \dfrac{1000\times 10^3}{\sqrt{3}\times 2000} = 288.68\text{ A}$, $R_A = 0.2\ \Omega$.
- **Field Current for SC Rated Current ($I_{f,\text{SC}}$):** From SCC, $I_{\text{SC}} = 300\text{ A}$ at $I_f = 30\text{ A}$ (linear: $10\text{ A/A}_f$), so $I_{f,\text{SC}} = 30 \times \dfrac{288.68}{300} = 28.87\text{ A}$.
- **(i) $0.7\text{ PF Lagging}$ ($\phi = 45.57^\circ$, $\sin\phi = 0.7141$):**
  - $\mathbf{E}' = 1154.70 + 288.68(0.2)\angle{-45.57^\circ} = 1154.70 + (40.42 - j 41.23) = 1195.12 - j 41.23\text{ V/ph}$.
  - $E' = \sqrt{1195.12^2 + (-41.23)^2} = 1195.83\text{ V/ph} \implies E'_L = \sqrt{3}(1195.83) = 2071.23\text{ V}$.
  - Interpolating OCC between $(30\text{ A}, 2000\text{ V})$ and $(40\text{ A}, 2350\text{ V})$:
    $$I_{f0} = 30 + \frac{2071.23 - 2000}{2350 - 2000}(40 - 30) = 32.04\text{ A}$$
  - $I_f = \sqrt{32.04^2 + 28.87^2 + 2(32.04)(28.87)(0.7141)} = \sqrt{3180.7} = 56.40\text{ A}$.
  - Linearly extrapolating OCC past $(40\text{ A}, 2350\text{ V})$ and $(50\text{ A}, 2600\text{ V})$:
    $$V_{\text{OC}} = 2600 + \frac{56.40 - 50}{50 - 40}(2600 - 2350) = 2759.9\text{ V}$$
  - $\text{VR} = \dfrac{2759.9 - 2000}{2000}\times 100\% = \mathbf{+37.99\%}$.
- **(ii) $0.7\text{ PF Leading}$ ($\phi = 45.57^\circ$, $\sin\phi = 0.7141$):**
  - $\mathbf{E}' = 1154.70 + 57.74\angle{+45.57^\circ} = 1195.12 + j 41.23\text{ V/ph} \implies E'_L = 2071.23\text{ V} \implies I_{f0} = 32.04\text{ A}$.
  - $I_f = \sqrt{32.04^2 + 28.87^2 - 2(32.04)(28.87)(0.7141)} = \sqrt{538.8} = 23.21\text{ A}$.
  - Interpolating OCC between $(20\text{ A}, 1500\text{ V})$ and $(25\text{ A}, 1760\text{ V})$:
    $$V_{\text{OC}} = 1500 + \frac{23.21 - 20}{25 - 20}(1760 - 1500) = 1667.0\text{ V}$$
  - $\text{VR} = \dfrac{1667.0 - 2000}{2000}\times 100\% = \mathbf{-16.65\%}$.

#### 63. **(p. 27, Q.7 (a) — Even Semester Exam 2015 (EEE 2205))** Explain why the armature reaction voltage can be modeled as an inductor in series with the internal generated voltage.

- Stator current $\mathbf{I}_A$ produces a rotating armature-reaction flux $\mathbf{B}_A$ in phase with $\mathbf{I}_A$.
- By Faraday's law, the voltage $\mathbf{E}_{\text{stat}}$ induced in the stator by $\mathbf{B}_A$ **lags $\mathbf{B}_A$ (and hence $\mathbf{I}_A$) by $90^\circ$**:
  $$\mathbf{E}_{\text{stat}} = -j X_{\text{AR}} \mathbf{I}_A$$
- This is identical to the voltage drop across an **inductive reactance $X_{\text{AR}}$** in series with $\mathbf{E}_A$, so $\mathbf{E}_{\text{net}} = \mathbf{E}_A - j X_{\text{AR}} \mathbf{I}_A$.

#### 64. **(p. 27, Q.7 (b) — Even Semester Exam 2015 (EEE 2205))** Why must a $60\text{ Hz}$ generator be derated if it is to be operated at $50\text{ Hz}$? How much derating must be done?

- **Why:** From $E = 4.44 f N_{\text{ph}} \Phi K_w$, flux $\Phi \propto \dfrac{V}{f}$. Running a $60\text{ Hz}$ generator at $50\text{ Hz}$ at full $60\text{ Hz}$ voltage would increase $\Phi$ by $20\%$, causing **severe magnetic core saturation**, excessive magnetizing current, and overheating. Also, at lower speed ($5/6$ speed), **ventilation/cooling** is reduced.
- **Amount of Derating:** To keep flux constant ($V/f = \text{const}$), the terminal voltage—and hence kVA rating (at constant rated current)—must be derated to:
  $$\frac{50}{60} = \mathbf{83.33\%}\text{ of its } 60\text{ Hz rating (a } \mathbf{16.67\%}\text{ derating)}.$$

#### 65. **(p. 27, Q.7 (c) — Even Semester Exam 2015 (EEE 2205))** What is house diagram? Explain house diagram for a synchronous generator in parallel with an infinite bus.

- **House Diagram:** A graphical plot of **frequency ($f$)** on the vertical axis vs. **active power ($P$)** on the horizontal axis for two power sources (or a generator and an infinite bus) placed back-to-back, resembling the pitched roof of a house.
- **Generator in Parallel with Infinite Bus:**
  - The infinite bus is represented by a **horizontal/vertical rigid line** at constant frequency $f_{\text{sys}}$ (zero droop, infinite $s_p$).
  - The generator is represented by its drooping line $P_{\text{gen}} = s_p (f_{\text{nl}} - f_{\text{sys}})$.
  - The intersection determines the generator's real power $P_{\text{gen}}$; raising the governor set point shifts the generator's line upward, increasing $P_{\text{gen}}$ without changing $f_{\text{sys}}$.

#### 66. **(p. 28, Q.5 (a) — 4th Semester Exam 2014 (EEE 2205))** Explain how it is possible for an alternator to operate with negative voltage regulation.

→ *Very similar to Q.27 above — see answer to Q.27.*

#### 67. **(p. 28, Q.5 (b) — 4th Semester Exam 2014 (EEE 2205))** Prove that, the generated voltage of synchronous alternator is directly proportional to the flux.

- Consider a full-pitch coil of $N$ turns in a $P$-pole machine rotating at $n_s\text{ rpm}$ ($f = \dfrac{P n_s}{120}$).
- In one revolution, each conductor cuts total flux $P\Phi$ in time $T_{\text{rev}} = \dfrac{60}{n_s}\text{ s}$.
- Average EMF induced per conductor:
  $$e_{\text{avg}} = \frac{P \Phi}{60/n_s} = \frac{P n_s}{60}\Phi = 2 f \Phi$$
- For $N_{\text{ph}}$ turns ($2 N_{\text{ph}}$ conductors in series) with form factor $1.11$ (sinusoidal flux) and winding factor $K_w$:
  $$E_{\text{ph}} = 1.11 \times 2 f \Phi \times 2 N_{\text{ph}} K_w = 4.44 f N_{\text{ph}} \Phi K_w$$
- For a given machine at constant frequency ($f, N_{\text{ph}}, K_w$ constant), **$E_{\text{ph}} \propto \Phi$**.

#### 68. **(p. 28, Q.5 (c) — 4th Semester Exam 2014 (EEE 2205))** Explain distribution factor with the help phasor diagram for a polyphase stator which is wound for four poles and has double-layer winding placed in a total of 48 slots. What is the maximum value it can have and what condition gives this maximum?

- **Calculation:**
  - $P = 4$, $S = 48$, $m = 3 \implies q = \dfrac{48}{4 \times 3} = 4$ slots/pole/phase.
  - Slot angle: $\gamma = \dfrac{180^\circ}{48/4} = 15^\circ$.
  - Distribution factor:
    $$K_d = \frac{\sin(q\gamma/2)}{q\sin(\gamma/2)} = \frac{\sin(4 \times 7.5^\circ)}{4\sin(7.5^\circ)} = \frac{\sin(30^\circ)}{4\sin(7.5^\circ)} = \mathbf{0.9577}$$
- **Maximum Value:** $K_{d,\max} = \mathbf{1.0}$, achieved when the winding is **concentrated** in a single slot per pole per phase ($q = 1$, or $\gamma \to 0^\circ$).

#### 69. **(p. 28, Q.6 (a) — 4th Semester Exam 2014 (EEE 2205))** For a balanced 3-phase load, briefly summarize the effects of armature reaction caused by the magnitude and power factor of the load.

- **Effect of Load Magnitude ($I_A$):** Armature-reaction MMF $F_a \propto I_A$; larger load current produces stronger armature-reaction flux $\mathbf{B}_A$ and greater voltage change.
- **Effect of Load Power Factor ($\cos\phi$):**
  - **Unity PF:** Cross-magnetizing (flux distortion, slight voltage drop).
  - **Lagging PF:** Demagnetizing (opposes main field, causes significant voltage drop).
  - **Leading PF:** Magnetizing (aids main field, causes voltage rise).

#### 70. **(p. 28, Q.6 (b) — 4th Semester Exam 2014 (EEE 2205))** Describe the dark-lamp method for synchronization of alternators. What are the disadvantages of dark lamp method?

- **Dark-Lamp Method:** Three lamps are connected directly across the three poles of the synchronizing switch ($A\text{-}A'$, $B\text{-}B'$, $C\text{-}C'$). When voltages, frequencies, and phase sequence match, all three lamps brighten and darken simultaneously. The breaker is closed at the **middle of the dark period**.
- **Disadvantages:**
  1. Lamps remain dark over a wide phase band ($\pm 15^\circ\text{–}30^\circ$), making exact $0^\circ$ closure imprecise.
  2. Cannot indicate whether the incoming alternator is **faster or slower** than the bus.
  3. A **burned-out lamp filament** can be mistaken for the dark (in-phase) condition, causing dangerous out-of-phase closing.

#### 71. **(p. 28, Q.6 (c) — 4th Semester Exam 2014 (EEE 2205))** A $187\text{ kVA}$, $600\text{ V}$, $60\text{ Hz}$, 3-phase generator is Y-connected. The effective armature resistance per phase is $0.15\ \Omega$, and armature reactance per phase is $0.60\ \Omega$. At full load, determine the generated line voltage for (i) unity power factor, (ii) $0.80$ lagging power factor, (iii) $0.80$ leading power factor.

→ *Very similar to Q.34 above (adds unity PF).*
- **(i) Unity PF ($\mathbf{I}_A = 179.94\angle 0^\circ\text{ A}$):**
  $$\mathbf{E}_A = 346.41 + 179.94(0.15 + j 0.60) = 346.41 + 26.99 + j 107.96 = 373.40 + j 107.96\text{ V}$$
  $$E_A = \sqrt{373.40^2 + 107.96^2} = 388.70\text{ V} \implies E_L = \sqrt{3}(388.70) = \mathbf{673.24\text{ V}}$$
- **(ii) $0.80\text{ PF Lagging}$:** $E_L = \mathbf{759.39\text{ V}}$ *(from Q.34)*.
- **(iii) $0.80\text{ PF Leading}$:** $E_L = \mathbf{554.43\text{ V}}$ *(from Q.34)*.

#### 72. **(p. 28, Q.7 (b) — 4th Semester Exam 2014 (EEE 2205))** Describe the ampere turn method of alternator to calculate the percentage of voltage regulation.

1. Find $I_{f0}$ from the **OCC** corresponding to $E' = V_\phi + I_A R_A \cos\phi$ (or $V_\phi$ if $R_A$ is neglected).
2. Find $I_{f,\text{SC}}$ from the **SCC** required to circulate rated full-load current $I_A$.
3. Combine $I_{f0}$ and $I_{f,\text{SC}}$ vectorially (accounting for load angle $\phi$):
   $$I_f = \sqrt{I_{f0}^2 + I_{f,\text{SC}}^2 \pm 2 I_{f0} I_{f,\text{SC}} \sin\phi} \quad (+ \text{ for lagging, } - \text{ for leading})$$
4. Read $V_{\text{OC}}$ from the **OCC** at $I_f$, and compute $\text{VR} = \dfrac{V_{\text{OC}} - V_{\text{rated}}}{V_{\text{rated}}}\times 100\%$.

#### 73. **(p. 28, Q.7 (c) — 4th Semester Exam 2014 (EEE 2205))** A synchronous generator has 9 slots per pole. If each coil spans 8 slot pitches, what is the value of pitch factor?

- Coil span: $\rho = \dfrac{8}{9}\times 180^\circ = 160^\circ \implies \alpha = 20^\circ$.
- $K_p = \cos\left(\dfrac{20^\circ}{2}\right) = \sin(80^\circ) = \mathbf{0.9848}$.

#### 74. **(p. 43, Q.1 (a) — 5th Semester Exam 2014 (EEE 321, 11 Series))** Explain why the armature of an alternator is placed on stator and field on rotor.

→ *Very similar to Q.8 above — see answer to Q.8.*

#### 75. **(p. 43, Q.1 (b) — 5th Semester Exam 2014 (EEE 321, 11 Series))** Briefly discuss the factors that determine the type of field used for a particular alternator.

→ *Very similar to Q.54 above — see answer to Q.54.*

#### 76. **(p. 43, Q.1 (c) — 5th Semester Exam 2014 (EEE 321, 11 Series))** The stator of a 3-phase, 16 pole alternator has 144 slots and there are 4 conductors per slot connected in two layers and conductors of each phase are connected in series. If the speed of the alternator is $375\text{ rpm}$, calculate the e.m.f induced per phase. Resultant flux in the air gap is $5\times10^{-2}\text{ webers}$ per pole sinusoidally distributed. Assume the coil span is $150^\circ$ electrical.

- **Frequency:** $f = \dfrac{P n}{120} = \dfrac{16 \times 375}{120} = 50\text{ Hz}$.
- **Turns per Phase:** Total conductors $= 144 \times 4 = 576 \implies Z_{\text{ph}} = \dfrac{576}{3} = 192 \implies N_{\text{ph}} = \dfrac{192}{2} = 96\text{ turns}$.
- **Winding Factors:**
  - $q = \dfrac{144}{16 \times 3} = 3$, $\quad \gamma = \dfrac{180^\circ}{144/16} = 20^\circ \implies K_d = \dfrac{\sin(30^\circ)}{3\sin(10^\circ)} = 0.9598$.
  - $K_p = \sin\left(\dfrac{150^\circ}{2}\right) = \sin(75^\circ) = 0.9659$.
- **Induced EMF per Phase:**
  $$E_{\text{ph}} = 4.44 \times 50 \times 96 \times 0.05 \times 0.9659 \times 0.9598 = \mathbf{987.91\text{ V}}$$

#### 77. **(p. 43, Q.2 (a) — 5th Semester Exam 2014 (EEE 321, 11 Series))** What are the necessary requirements in the selection of alternators before they can be connected in parallel? Why is it preferred to have the frequency of the incoming alternator slightly greater than that of the running one?

→ *Very similar to Q.41 and Q.38 above — see Q.41 and Q.38.*

#### 78. **(p. 43, Q.2 (b) — 5th Semester Exam 2014 (EEE 321, 11 Series))** Two $50\text{ MVA}$, 3 phase alternators operate in parallel. The settings of the governors are such that the rise in speed from full load to no load is $2\%$ in one machine and $3\%$ in other, the characteristics being straight lines in both cases. If each machine is fully loaded when the total load is $100\text{ MW}$, what would be the load on each machine when the total load is $60\text{ MW}$?

- At $100\text{ MW}$ total load, each machine delivers $50\text{ MW}$ at the same full-load frequency $f_{\text{fl}}$.
- Let $y = \dfrac{f - f_{\text{fl}}}{f_{\text{fl}}}$ be the fractional frequency rise when total load drops to $60\text{ MW}$:
  $$P_1 = 50\left(1 - \frac{y}{0.02}\right), \qquad P_2 = 50\left(1 - \frac{y}{0.03}\right)$$
- Sum: $P_1 + P_2 = 60 \implies 100 - 50 y\left(\dfrac{1}{0.02} + \dfrac{1}{0.03}\right) = 60 \implies 50 y (50 + 33.333) = 40 \implies 4166.67 y = 40 \implies y = 0.0096\ (0.96\%)$.
- **Load on Each Machine:**
  - $P_1 = 50\left(1 - \dfrac{0.96}{2}\right) = \mathbf{26.00\text{ MW}}$
  - $P_2 = 50\left(1 - \dfrac{0.96}{3}\right) = \mathbf{34.00\text{ MW}}$

#### 79. **(p. 43, Q.3 (a) — 5th Semester Exam 2014 (EEE 321, 11 Series))** Briefly describe the synchronizing lamp method for synchronizing two 3 phase alternators.

→ *Very similar to Q.45 above — see Q.45.*

#### 80. **(p. 43, Q.3 (b) — 5th Semester Exam 2014 (EEE 321, 11 Series))** Show that field control does not affect the division of load, it affects only the reactive power carried by the alternator when two alternators are operating in parallel.

- Active power supplied by each alternator is fixed by its **prime mover governor** ($P = s_p(f_{\text{nl}} - f_{\text{sys}})$). Changing field current $I_f$ does not change mechanical input power.
- When $I_{f1}$ is increased, $E_{A1}$ rises, creating a voltage difference $\Delta\mathbf{E} = \mathbf{E}_{A1} - \mathbf{E}_{A2}$.
- Because the synchronous impedance is almost purely **inductive** ($X_S \gg R_A$), the resulting circulating current $\mathbf{I}_c = \dfrac{\Delta\mathbf{E}}{j(X_{S1} + X_{S2})}$ **lags $\Delta\mathbf{E}$ by $\approx 90^\circ$**—meaning $\mathbf{I}_c$ is **quadrature (reactive)** with respect to terminal voltage $\mathbf{V}_T$.
- Hence, field control changes **only reactive power ($Q$) sharing**, not active power ($P$) division.

#### 81. **(p. 43, Q.3 (c) — 5th Semester Exam 2014 (EEE 321, 11 Series))** How can the losses of an alternator be determined by using a calibrated dc motor?

1. Couple the alternator mechanically to a **calibrated DC motor** (whose efficiency/loss curve is known) and drive the alternator at **rated speed** with **unexcited field** ($I_f = 0$):
   - Motor output $= \mathbf{P_{\text{fw}}}$ (**friction & windage losses**).
2. Excite the alternator field to give **rated open-circuit voltage** at rated speed:
   - Increase in motor output $= \mathbf{P_{\text{core}}}$ (**core/iron losses**).
3. Short-circuit the alternator armature and adjust $I_f$ to circulate **rated full-load current**:
   - Motor output minus ($P_{\text{fw}} + I_A^2 R_{\text{DC}}$) $= \mathbf{P_{\text{stray}}}$ (**stray-load losses**).
4. **Total Losses** $= P_{\text{fw}} + P_{\text{core}} + 3 I_A^2 R_A + P_{\text{stray}} + I_f^2 R_f$.

#### 82. **(p. 43, Q.4 (a) — 5th Semester Exam 2014 (EEE 321, 11 Series))** Why the synchronous impedance `[method gives higher/pessimistic regulation]`?

→ *Very similar to Q.55 above — see Q.55.*

#### 83. **(p. 43, Q.4 (b) — 5th Semester Exam 2014 (EEE 321, 11 Series))** Define alternator regulation?

- **Voltage Regulation:** The percentage change in terminal voltage when full rated load at a specified power factor is thrown off (removed), with speed and field excitation held constant:
  $$\text{VR (\%)} = \frac{V_{\text{NL}} - V_{\text{FL}}}{V_{\text{FL}}} \times 100\%$$

#### 84. **(p. 43, Q.4 (c) — 5th Semester Exam 2014 (EEE 321, 11 Series))** **[figure Involved]** An $11\text{ kV}$, $1000\text{ kVA}$, 3-phase Y-connected alternator has a resistance of $2\ \Omega$ per phase. The open circuit and full load zero-power factor characteristics are given below:

| Field current (A) | 40 | 50 | 140 | 160 | 180 |
|---|---|---|---|---|---|
| O.C.C. line voltage | 5800 | 7000 | 12500 | 13750 | 15000 |
| Line voltage zero p.f | 0 | 1500 | 8500 | 10500 | 12500 |

Find the voltage regulation of the alternator for full load current at $0.8\text{ p.f}$ lagging by Potier method.

![[attachments/fig_p43_q4_c.png]]

- *(Note: In the OCC table, the 3rd column $12500\text{ V}$ corresponds to $I_f = 110\text{ A}$ as in Q.112/121/182, with $I_{f,\text{SC}} = 40\text{ A}$.)*
- **Rated Values:** $V_\phi = \dfrac{11000}{\sqrt{3}} = 6350.85\text{ V}$, $\quad I_A = \dfrac{1000\times 10^3}{\sqrt{3}\times 11000} = 52.49\text{ A}$, $R_A = 2\ \Omega$.
- **Potier Triangle:**
  - Air-gap line slope $\approx 7000/50 = 140\text{ V/A}$.
  - Shift ZPF point $(180\text{ A}, 12500\text{ V})$ left by $I_{f,\text{SC}} = 40\text{ A}$ to $(140\text{ A}, 12500\text{ V})$.
  - Line parallel to air-gap line intersects OCC at $\approx (151.5\text{ A}, 14109\text{ V})$.
  - Line voltage drop $I_A X_P \text{ (line)} = 14109 - 12500 = 1609\text{ V}$ ($X_P = 17.70\ \Omega/\text{ph}$), $\quad I_{f,\text{AR}} = 180 - 151.5 = 28.5\text{ A}$.
- **Internal EMF & Regulation at $0.8\text{ PF Lagging}$ ($\mathbf{I}_A = 52.49\angle{-36.87^\circ} = 41.99 - j 31.49\text{ A}$):**
  - $\mathbf{E}_A = 6350.85 + (41.99 - j 31.49)(2 + j 17.70) = 6350.85 + (83.98 + 557.37) + j(743.22 - 62.98) = 6992.20 + j 680.24\text{ V/ph}$.
  - $E_A = \sqrt{6992.20^2 + 680.24^2} = 7025.2\text{ V/ph}$, $\quad \delta = \tan^{-1}\left(\dfrac{680.24}{6992.20}\right) = 5.56^\circ$, $\quad E_L = \sqrt{3}(7025.2) = 12168\text{ V}$.
  - Interpolating OCC between $(50\text{ A}, 7000\text{ V})$ and $(110\text{ A}, 12500\text{ V})$:
    $$I_{f,e} = 50 + \frac{12168 - 7000}{12500 - 7000}(110 - 50) = 106.38\text{ A}$$
  - $I_f = \sqrt{106.38^2 + 28.5^2 + 2(106.38)(28.5)\sin(36.87^\circ + 5.56^\circ)} = \sqrt{11316.7 + 812.25 + 4091.0} = 127.36\text{ A}$.
  - Interpolating OCC between $(110\text{ A}, 12500\text{ V})$ and $(140\text{ A}, 13750\text{ V})$:
    $$V_{\text{OC}} = 12500 + \frac{127.36 - 110}{140 - 110}(13750 - 12500) = 13223\text{ V} \implies \text{VR} = \frac{13223 - 11000}{11000}\times 100\% = \mathbf{20.21\%}$$

#### 85. **(p. 44, Q.1 (a) — 5th Semester Exam 2013 (EEE 321, 10 Series))** Define Pitch factor. Why fractional pitch winding is used in alternator?

→ *Very similar to Q.10 (pitch factor definition) and Q.3 (why fractional pitch is used) — see Q.10 and Q.3.*

#### 86. **(p. 44, Q.1 (b) — 5th Semester Exam 2013 (EEE 321, 10 Series))** Prove that the direction of armature flux is exactly in same phase with the main field when it operates in leading power factor.

- At **zero leading power factor** ($\phi = 90^\circ$ leading), the armature current $\mathbf{I}_A$ leads the generated EMF $\mathbf{E}_A$ by $90^\circ$.
- Since $\mathbf{E}_A$ lags the main field flux $\mathbf{\Phi}_f$ by $90^\circ$, $\mathbf{I}_A$ is **in phase ($0^\circ$)** with $\mathbf{\Phi}_f$.
- Because the armature-reaction flux $\mathbf{\Phi}_a$ is produced by and in phase with $\mathbf{I}_A$, **$\mathbf{\Phi}_a$ is in the exact same phase (direction) as the main field flux $\mathbf{\Phi}_f$** (purely magnetizing).

#### 87. **(p. 44, Q.1 (c) — 5th Semester Exam 2013 (EEE 321, 10 Series))** A $5\text{ kVA}$, $220\text{ V}$, $60\text{ Hz}$ poly phase alternator is Y-connected. The effective armature resistance per phase is $0.60\ \Omega$, and the armature reactance per phase is $3.2\ \Omega$. What is the generated voltage when rated load is being supplied at (a) unity power factor, and (b) $0.8$ leading power factor?

- **Given:** $V_\phi = \dfrac{220}{\sqrt{3}} = 127.02\text{ V}$, $\quad I_A = \dfrac{5000}{\sqrt{3}\times 220} = 13.12\text{ A}$, $\quad Z_S = 0.60 + j 3.2\ \Omega$.
- **(a) Unity PF ($\mathbf{I}_A = 13.12\angle 0^\circ\text{ A}$):**
  $$\mathbf{E}_A = 127.02 + 13.12(0.60 + j 3.2) = 127.02 + 7.87 + j 41.98 = 134.89 + j 41.98\text{ V/ph}$$
  $$E_A = \sqrt{134.89^2 + 41.98^2} = \mathbf{141.27\text{ V/ph}}\quad (E_L = \sqrt{3}(141.27) = \mathbf{244.69\text{ V}})$$
- **(b) $0.8\text{ PF Leading}$ ($\mathbf{I}_A = 13.12\angle{+36.87^\circ} = 10.50 + j 7.87\text{ A}$):**
  $$\mathbf{E}_A = 127.02 + (10.50 + j 7.87)(0.60 + j 3.2) = 127.02 + (6.30 - 25.18) + j(33.60 + 4.72) = 108.14 + j 38.32\text{ V/ph}$$
  $$E_A = \sqrt{108.14^2 + 38.32^2} = \mathbf{114.71\text{ V/ph}}\quad (E_L = \sqrt{3}(114.71) = \mathbf{198.68\text{ V}})$$

#### 88. **(p. 44, Q.2 (b) — 5th Semester Exam 2013 (EEE 321, 10 Series))** Why is it preferred to have the frequency of the incoming alternator slightly greater than that of the running one? What are the advantages of operating alternators in parallel over operating a single unit to provide electrical energy to load?

→ *Very similar to Q.38 and Q.49 above — see Q.38 and Q.49.*

#### 89. **(p. 44, Q.2 (c) — 5th Semester Exam 2013 (EEE 321, 10 Series))** Two $20\text{ kVA}$, $400\text{ V}$, 3-$\phi$ alternators in parallel supply a total load of $30\text{ kVA}$ at $0.8\text{ pf}$ lagging. If one alternator shares half the power at unity pf, determine the pf and kVA shared by other alternator.

- **Total Load:** $P_{\text{tot}} = 30 \times 0.8 = 24\text{ kW}$, $\quad Q_{\text{tot}} = 30 \times 0.6 = 18\text{ kVAR (lag)}$.
- **Alternator 1:** $P_1 = 12\text{ kW}$, $\quad Q_1 = 0\text{ kVAR}$ (unity PF).
- **Alternator 2:**
  - $P_2 = 24 - 12 = 12\text{ kW}$, $\quad Q_2 = 18 - 0 = 18\text{ kVAR (lag)}$.
  - $S_2 = \sqrt{12^2 + 18^2} = \mathbf{21.63\text{ kVA}}$, $\quad \text{pf}_2 = \dfrac{12}{21.63} = \mathbf{0.5547\text{ lagging}}$.

#### 90. **(p. 44, Q.3 (a) — 5th Semester Exam 2013 (EEE 321, 10 Series))** List the power losses that occur in an alternator, and state where they occur.

1. **Armature Copper Loss ($3 I_A^2 R_A$):** Stator armature windings.
2. **Field Copper Loss ($I_f^2 R_f$):** Rotor field winding (and brush/exciter losses if applicable).
3. **Core (Iron) Losses (Hysteresis + Eddy Current):** Stator laminated core and pole faces.
4. **Mechanical Losses (Friction & Windage):** Bearings, brushes/slip rings, and rotor air drag.
5. **Stray-Load Losses:** End-turn leakage flux eddy currents in structural parts and non-uniform current distribution.

#### 91. **(p. 44, Q.3 (b) — 5th Semester Exam 2013 (EEE 321, 10 Series))** **[figure Involved]** The open-circuit and short-circuit test reading for a 3-$\phi$ star connected, $1000\text{ kVA}$, $2000\text{ V}$, $50\text{ Hz}$ synchronous generator are:

| Field Amps | 10 | 20 | 25 | 30 | 40 | 50 |
|---|---|---|---|---|---|---|
| Open circuit terminal voltage(V) | 800 | 1500 | 1760 | 2000 | 2350 | 2600 |
| Short-circuit armature current (A) | - | 200 | 250 | 300 | - | - |

The armature effective resistance is $0.2\ \Omega$ per phase. Draw the characteristics curves and estimate the full load percentage regulation at (i) $0.8\text{ pf.}$ lagging, and (ii) $0.8\text{ pf.}$ leading.

![[attachments/fig_p44_q3_b.png]]

- **Rated Values:** $V_\phi = 1154.70\text{ V}$, $I_A = 288.68\text{ A}$, $R_A = 0.2\ \Omega$.
- **By Synchronous Impedance Method:** At $I_f = 30\text{ A}$, $Z_S = \dfrac{2000/\sqrt{3}}{300} = 3.849\ \Omega$, $\quad X_S = \sqrt{3.849^2 - 0.2^2} = 3.844\ \Omega$.
  - (i) $0.8\text{ PF Lagging}$ ($\mathbf{I}_A = 288.68\angle{-36.87^\circ} = 230.94 - j 173.21\text{ A}$):
    $$\mathbf{E}_A = 1154.70 + (230.94 - j 173.21)(0.2 + j 3.844) = 1154.70 + (46.19 + 665.82) + j(887.73 - 34.64) = 1866.71 + j 853.09\text{ V}$$
    $$E_A = \sqrt{1866.71^2 + 853.09^2} = 2052.3\text{ V} \implies \text{VR} = \frac{2052.3 - 1154.70}{1154.70}\times 100\% = \mathbf{+77.74\%}$$
  - (ii) $0.8\text{ PF Leading}$ ($\mathbf{I}_A = 288.68\angle{+36.87^\circ} = 230.94 + j 173.21\text{ A}$):
    $$\mathbf{E}_A = 1154.70 + (230.94 + j 173.21)(0.2 + j 3.844) = 1154.70 + (46.19 - 665.82) + j(887.73 + 34.64) = 535.07 + j 922.37\text{ V}$$
    $$E_A = \sqrt{535.07^2 + 922.37^2} = 1066.3\text{ V} \implies \text{VR} = \frac{1066.3 - 1154.70}{1154.70}\times 100\% = \mathbf{-7.65\%}$$
- **By MMF Method (more realistic):**
  - $I_{f,\text{SC}} = 30 \times \dfrac{288.68}{300} = 28.87\text{ A}$.
  - $\mathbf{E}' = 1154.70 + 288.68(0.2)\angle{\mp 36.87^\circ} = 1154.70 + 46.19 \mp j 34.64 = 1200.89 \mp j 34.64\text{ V/ph} \implies E' = 1201.39\text{ V/ph}\ (E'_L = 2080.9\text{ V})$.
  - Interpolating OCC between $(30\text{ A}, 2000\text{ V})$ and $(40\text{ A}, 2350\text{ V})$: $I_{f0} = 30 + \dfrac{2080.9 - 2000}{2350 - 2000}(10) = 32.31\text{ A}$.
  - (i) $0.8\text{ PF Lagging}$ ($\sin\phi = 0.6$):
    $$I_f = \sqrt{32.31^2 + 28.87^2 + 2(32.31)(28.87)(0.6)} = 54.74\text{ A} \implies V_{\text{OC}} = 2600 + \frac{54.74 - 50}{10}(2600 - 2350) = 2718.5\text{ V}$$
    $$\text{VR} = \frac{2718.5 - 2000}{2000}\times 100\% = \mathbf{+35.93\%}$$
  - (ii) $0.8\text{ PF Leading}$ ($\sin\phi = 0.6$):
    $$I_f = \sqrt{32.31^2 + 28.87^2 - 2(32.31)(28.87)(0.6)} = 27.53\text{ A} \implies V_{\text{OC}} = 1760 + \frac{27.53 - 25}{5}(2000 - 1760) = 1881.6\text{ V}$$
    $$\text{VR} = \frac{1881.6 - 2000}{2000}\times 100\% = \mathbf{-5.92\%}$$

#### 92. **(p. 44, Q.3 (c) — 5th Semester Exam 2013 (EEE 321, 10 Series))** Draw phasor diagrams showing the relationship between generated (no load) and terminal (Full load) voltages of synchronous alternator for three types of load conditions.

→ *Very similar to Q.16 above — see Q.16 (lagging, unity, and leading PF phasor diagrams).*

#### 93. **(p. 44, Q.4 (c) — 5th Semester Exam 2013 (EEE 321, 10 Series))** A frequency converter having two synchronous dynamos coupled together consists of a 10 pole, $50\text{ Hz}$ alternator driven by a $60\text{ Hz}$ motor. Calculate the number of poles required for the motor.

- Shaft speed: $n = \dfrac{120 f_{\text{alt}}}{P_{\text{alt}}} = \dfrac{120 \times 50}{10} = 600\text{ rpm}$.
- Motor poles: $P_{\text{motor}} = \dfrac{120 f_{\text{motor}}}{n} = \dfrac{120 \times 60}{600} = \mathbf{12\text{ poles}}$.

#### 94. **(p. 46, Q.1 (b) — 5th Semester Exam 2012 (EEE 321, 09 Series))** Define (i) Direct axis, (ii) Quadrature axis, (iii) Direct axis synchronous reactance and (iv) Direct axis sub-transient reactance and (v) Direct axis transient reactance.

- **(i) Direct Axis ($d$-axis):** The magnetic axis passing through the center of the rotor's **North-South poles** (axis of minimum reluctance).
- **(ii) Quadrature Axis ($q$-axis):** The magnetic axis **$90^\circ$ electrical** from the direct axis, passing through the **interpolar space** (axis of maximum reluctance).
- **(iii) Direct-Axis Synchronous Reactance ($X_d$):** Steady-state ratio of armature-induced voltage to $d$-axis armature current (includes leakage + $d$-axis armature reaction).
- **(iv) Direct-Axis Sub-Transient Reactance ($X_d''$):** Initial reactance during the first few cycles of a sudden short circuit, determined by leakage flux paths around both **damper** and **field** windings ($X_d'' < X_d' < X_d$).
- **(v) Direct-Axis Transient Reactance ($X_d'$):** Reactance after damper-winding currents decay (during the transient period), determined by flux linking the **field** and armature windings.

#### 95. **(p. 46, Q.2 (a) — 5th Semester Exam 2012 (EEE 321, 09 Series))** What are the differences between salient pole and cylindrical pole rotor?

→ *Very similar to Q.1 above — see Q.1.*

#### 96. **(p. 46, Q.2 (b) — 5th Semester Exam 2012 (EEE 321, 09 Series))** Show that, the resultant field set up by the armature current of an alternator remains constant in magnitude and rotates at synchronous speed.

- Let balanced 3-phase currents produce pulsating MMFs along axes displaced by $120^\circ$:
  $$F_a = F_m \cos(\omega t), \quad F_b = F_m \cos(\omega t - 120^\circ)\angle{120^\circ}, \quad F_c = F_m \cos(\omega t - 240^\circ)\angle{240^\circ}$$
- Resolving into horizontal ($x$) and vertical ($y$) components:
  - $F_x = F_a + F_b\cos 120^\circ + F_c\cos 240^\circ = \frac{3}{2} F_m \cos(\omega t)$
  - $F_y = 0 + F_b\sin 120^\circ + F_c\sin 240^\circ = \frac{3}{2} F_m \sin(\omega t)$
- **Resultant Field:**
  $$\mathbf{F}_{\text{net}} = \mathbf{1.5 F_m \angle{\omega t}}$$
  Thus, its magnitude is **constant ($1.5 F_m$)** and its angle advances at **synchronous angular speed $\omega$** ($n_s = 120 f / P$).

#### 97. **(p. 46, Q.2 (c) — 5th Semester Exam 2012 (EEE 321, 09 Series))** What is meant by fractional pitch winding? How does it affect the induced emf of an alternator.

- **Fractional-Pitch Winding:** Coil span is less than $180^\circ$ electrical (chording angle $\alpha > 0$).
- **Effect on Induced EMF:** Reduces the fundamental EMF slightly by the factor $K_p = \cos(\alpha/2) < 1$, while **greatly suppressing or eliminating specific harmonics** ($K_{pn} = \cos(n\alpha/2)$), producing a cleaner sinusoidal waveform.

#### 98. **(p. 46, Q.3 (a) — 5th Semester Exam 2012 (EEE 321, 09 Series))** Explain how is it possible for an alternator to operate with an induced emf which is lower than the terminal voltage.

→ *Very similar to Q.27 above — see Q.27 (leading/capacitive PF load produces magnetizing armature reaction, boosting $V_\phi > E_A$).*

#### 99. **(p. 46, Q.3 (b) — 5th Semester Exam 2012 (EEE 321, 09 Series))** Why synchronous-impedance method is called pessimistic method? What are the errors of this method?

- **Why Pessimistic:** → *See Q.55 above.*
- **Errors/Limitations:**
  1. Uses a single constant **unsaturated $Z_S$**, ignoring magnetic saturation at rated voltage.
  2. Assumes $X_{\text{AR}}$ is constant for all power factors and load currents.
  3. Overestimates voltage drop and predicts higher VR than actual.

#### 100. **(p. 46, Q.3 (c) — 5th Semester Exam 2012 (EEE 321, 09 Series))** **[figure Involved]** A $3.5\text{ MVA}$, Y-connected alternator rated at $4160\text{ V}$ at $50\text{ Hz}$ has the open circuit characteristic given by the following data:

| Field Current (Amp) | 50 | 100 | 150 | 200 | 250 | 300 | 350 | 400 | 450 |
|---|---|---|---|---|---|---|---|---|---|
| E.M.F (Volts) | 1620 | 3150 | 4160 | 4750 | 5130 | 5550 | 5700 | 5850 | 6000 |

A field current of $200\text{ A}$ is found necessary to circulate full load current on short circuit of the alternator. Calculate by (i) synchronous impedance method and (ii) ampere-turn method the full load voltage regulation at $0.8\text{ pf}$ lagging. Neglecting resistance, comment on the results that obtained.

![[attachments/fig_p46_q3_c.png]]

- **(i) Synchronous Impedance Method:**
  - At $I_f = 200\text{ A}$, $V_{\text{OC}} = 4750\text{ V}$ and $I_{\text{SC}} = I_{\text{rated}} \implies X_{S,\text{pu}} = \dfrac{4750}{4160} = 1.1418\text{ pu}$.
  - $\mathbf{E}_{A,\text{pu}} = 1.0 + j 1.1418(0.8 - j 0.6) = 1.0 + 0.6851 + j 0.9134 = 1.6851 + j 0.9134\text{ pu}$.
  - $E_{A,\text{pu}} = \sqrt{1.6851^2 + 0.9134^2} = 1.9168\text{ pu} \implies \text{VR} = (1.9168 - 1.0)\times 100\% = \mathbf{91.68\%}$.
- **(ii) Ampere-Turn (MMF) Method:** $\text{VR} = \mathbf{34.41\%}$ *(from Q.28 above)*.
- **Comment:** The synchronous impedance method gives a **much higher (pessimistic)** regulation ($91.68\%$) because it uses unsaturated $X_S$, whereas the MMF method gives a **lower (optimistic)** value ($34.41\%$).

#### 101. **(p. 46, Q.4 (a) — 5th Semester Exam 2012 (EEE 321, 09 Series))** What is synchronizing? What are the conditions for synchronizing procedure? What are the effects of wrong synchronizing?

- **Synchronizing:** The process of matching an incoming alternator's voltage, frequency, phase sequence, and phase angle with a live busbar before closing the main circuit breaker.
- **Conditions:** → *See Q.41 above.*
- **Effects of Wrong Synchronizing:** Massive circulating/short-circuit currents, severe mechanical torque shocks (damaging shaft, couplings, and stator end-windings), voltage/frequency dips on the bus, and tripping of protection relays.

#### 102. **(p. 46, Q.4 (b) — 5th Semester Exam 2012 (EEE 321, 09 Series))** Discuss the experimental procedure of determining $x_d$ and $x_q$ in slip test of an alternator.

1. Leave the rotor **field circuit open** (unexcited).
2. Apply a reduced balanced 3-phase voltage ($V_{\text{applied}} \approx 20\text{–}30\%$ of rated) to the stator armature.
3. Drive the rotor with an auxiliary motor at a speed **slightly different** from synchronous speed (small slip $s \approx 1\text{–}2\%$).
4. Record the oscillating stator terminal voltage ($V_{\max}, V_{\min}$) and armature current ($I_{\max}, I_{\min}$):
   $$X_d = \frac{V_{\max}/\sqrt{3}}{I_{\min}}, \qquad X_q = \frac{V_{\min}/\sqrt{3}}{I_{\max}}$$

#### 103. **(p. 46, Q.4 (c) — 5th Semester Exam 2012 (EEE 321, 09 Series))** A three phase armature is wound for six poles and has a double-layer winding placed in a total of 90 slots. The speed of the rotor is $104.7\text{ rad/sec}$. The flux per pole is $0.032\text{ Wb}$ and is sinusoidally distributed. Determine (i) the total number of conductors per phase, (ii) the distribution factor, (iii) the total generated voltage per phase considering full-pitch winding.

- **Speed & Frequency:** $n = \dfrac{104.7 \times 60}{2\pi} \approx 1000\text{ rpm} \implies f = \dfrac{6 \times 1000}{120} = 50\text{ Hz}$.
- **(i) Conductors per Phase:** Assuming 1 turn/coil (double-layer $\implies 2$ coil-sides/slot $= 2$ conductors/slot):
  $$Z_{\text{ph}} = \frac{90 \times 2}{3} = \mathbf{60\text{ conductors/phase}}\quad (N_{\text{ph}} = 30\text{ turns/ph})$$
- **(ii) Distribution Factor:** $q = \dfrac{90}{6 \times 3} = 5$, $\quad \gamma = \dfrac{180^\circ}{90/6} = 12^\circ$:
  $$K_d = \frac{\sin(5 \times 6^\circ)}{5\sin(6^\circ)} = \frac{0.5}{5 \times 0.10453} = \mathbf{0.9567}$$
- **(iii) Generated Voltage per Phase ($K_p = 1$):**
  $$E_{\text{ph}} = 4.44 \times 50 \times 30 \times 0.032 \times 0.9567 = \mathbf{203.89\text{ V}}$$

#### 104. **(p. 48, Q.1 (a) — 5th Semester Exam 2011 (EEE 321, 08 Series))** Give the reasons for placing the armature of an alternator on the stator and field on the rotor.

→ *Very similar to Q.8 above — see Q.8.*

#### 105. **(p. 48, Q.1 (b) — 5th Semester Exam 2011 (EEE 321, 08 Series))** Define pitch factor. What is the maximum value it can have ? What condition gives this maximum ?

- **Pitch Factor:** → *See Q.10 above.*
- **Maximum Value:** $K_{p,\max} = \mathbf{1.0}$, occurring when the winding is **full-pitched** (coil span $= 180^\circ$ electrical, $\alpha = 0^\circ$).

#### 106. **(p. 48, Q.1 (c) — 5th Semester Exam 2011 (EEE 321, 08 Series))** A $5\text{ kVA}$, $220\text{ V}$, $60\text{ Hz}$ polyphase alternator is Y-connected. The effective armature resistance per phase is $0.6\ \Omega$, and the armature reactance per phase is $3.2\ \Omega$. What is the generated voltage when rated load is being supplied at (a) unity power factor, and (b) $0.7$ leading power factor?

- **(a) Unity PF:** $E_{\text{ph}} = \mathbf{141.27\text{ V}}$ ($E_L = \mathbf{244.69\text{ V}}$) *(from Q.87)*.
- **(b) $0.7\text{ PF Leading}$ ($\theta = +\cos^{-1}0.7 = +45.57^\circ$, $\sin\theta = 0.7141$, $\mathbf{I}_A = 13.12(0.7 + j 0.7141) = 9.19 + j 9.37\text{ A}$):**
  $$\mathbf{E}_{\text{ph}} = 127.02 + (9.19 + j 9.37)(0.60 + j 3.2) = 127.02 + (5.51 - 29.98) + j(29.41 + 5.62) = 102.55 + j 35.03\text{ V/ph}$$
  $$E_{\text{ph}} = \sqrt{102.55^2 + 35.03^2} = \mathbf{108.36\text{ V/ph}}\quad (E_L = \sqrt{3}(108.36) = \mathbf{187.68\text{ V}})$$

#### 107. **(p. 48, Q.2 (a) — 5th Semester Exam 2011 (EEE 321, 08 Series))** What factors affect the alternator size ? Write down the advantages of having stationary armature of an alternator.

- **Factors Affecting Alternator Size:**
  1. **Power/kVA Rating & Speed:** Volume $D^2 L \propto \dfrac{S}{n_s B_{\text{av}} ac}$ (higher speed = smaller size).
  2. **Frequency:** Higher frequency allows smaller core flux and smaller size.
  3. **Cooling & Insulation Class:** Better cooling allows higher electric/magnetic loading, reducing physical size.
  4. **Power Factor & Voltage Regulation:** Low-PF machines require larger field windings and frames.
- **Advantages of Stationary Armature:** → *See Q.8 above.*

#### 108. **(p. 48, Q.2 (b) — 5th Semester Exam 2011 (EEE 321, 08 Series))** Define distribution factor. What are the main advantages and disadvantages of a fractional pitch winding over a distributed winding in case of alternator ?

- **Distribution Factor:** → *See Q.10 above.*
- **Fractional-Pitch Winding:**
  - *Advantages:* Eliminates/suppresses specific harmonics ($5\text{th}, 7\text{th}$), saves end-turn copper, reduces axial length and $I^2R$ loss.
  - *Disadvantage:* Slightly reduces fundamental induced EMF ($K_p < 1$), requiring slightly more turns or flux for the same voltage.

#### 109. **(p. 48, Q.2 (c) — 5th Semester Exam 2011 (EEE 321, 08 Series))** Two $15\text{ kVA}$, $400\text{ V}$, 3-$\varphi$ alternators in parallel supply a total load of $25\text{ kVA}$ at $0.8\text{ pf}$ lagging. If one alternator shares half the power at unity power factor, determine the power factor and kVA shared by the other alternator.

- **Total Load:** $P_{\text{tot}} = 25 \times 0.8 = 20\text{ kW}$, $\quad Q_{\text{tot}} = 25 \times 0.6 = 15\text{ kVAR (lag)}$.
- **Alternator 1:** $P_1 = 10\text{ kW}$, $Q_1 = 0\text{ kVAR}$.
- **Alternator 2:** $P_2 = 10\text{ kW}$, $Q_2 = 15\text{ kVAR (lag)} \implies S_2 = \sqrt{10^2 + 15^2} = \mathbf{18.03\text{ kVA}}$, $\quad \text{pf}_2 = \dfrac{10}{18.03} = \mathbf{0.5547\text{ lagging}}$.

#### 110. **(p. 48, Q.3 (a) — 5th Semester Exam 2011 (EEE 321, 08 Series))** Why Potier method is called zero power factor method ? What are steps required to determine voltage regulation using Potier method ?

- **Why Called Zero Power Factor Method:** It requires a load test at **zero lagging power factor** (using an under-excited synchronous motor or pure inductive reactor) to plot the ZPF curve and construct the Potier triangle.
- **Steps:**
  1. Plot **OCC** and **ZPF** curves; draw the air-gap line.
  2. Shift a high-voltage ZPF point $B$ left by $I_{f,\text{SC}}$ to $A$, draw $AC \parallel$ air-gap line to intersect OCC at $C$, and drop perpendicular $CD \perp AB$ to form **Potier triangle $ABC$** ($CD = I_A X_P$, $BD = I_{f,\text{AR}}$).
  3. Compute $\mathbf{E}_A = \mathbf{V}_\phi + \mathbf{I}_A(R_A + j X_P)$ for the given load PF; find $I_{f,e}$ from OCC at $E_A$.
  4. Combine $I_{f,e}$ and $I_{f,\text{AR}}$ vectorially to get $I_f$; read $V_{\text{OC}}$ from OCC at $I_f$ and compute $\text{VR} = \dfrac{V_{\text{OC}} - V_{\text{rated}}}{V_{\text{rated}}}\times 100\%$.

#### 111. **(p. 48, Q.3 (b) — 5th Semester Exam 2011 (EEE 321, 08 Series))** Write down the requirements for parallel operation of the alternators.

→ *Very similar to Q.41 above — see Q.41.*

#### 112. **(p. 48, Q.3 (c) — 5th Semester Exam 2011 (EEE 321, 08 Series))** **[figure Involved]** An $11\text{ kV}$, $1100\text{ kVA}$, 3-$\varphi$, Y-connected alternator has a resistance of $2\ \Omega/\text{phase}$. The open circuit and full load zero power factor characteristic are given below. Find the voltage regulation of the alternator for full load current at $0.8\text{ pf}$ lagging by Potier method.

| Field Current (A) | 40 | 50 | 110 | 140 | 180 |
|---|---|---|---|---|---|
| OCC line voltage (V) | 5800 | 7000 | 12500 | 13750 | 15000 |
| Line voltage zero pf (V) | 0 | 1500 | 8500 | 10500 | 12500 |

![[attachments/fig_p48_q3_c.png]]

→ *Same OCC/ZPF curves as Q.84 above (here $S = 1100\text{ kVA} \implies I_A = 57.74\text{ A}$, $X_P = 16.09\ \Omega$, giving the same $I_A X_P \text{ drop} = 1609\text{ V}$ and $\text{VR} \approx \mathbf{20.2\%}$; see Q.84).*

#### 113. **(p. 50, Q.1 (a) — 5th Semester Exam 2010 (EEE 321, 07 Series))** What are the functions of damper winding? Why fractional pitch winding is used in alternator?

- **Functions of Damper Winding:**
  1. **Damps Hunting:** Develops induction-motor torque whenever rotor speed deviates from synchronous speed, suppressing oscillations.
  2. **Suppresses Negative-Sequence Fields:** Reduces voltage unbalance and overvoltages during unbalanced loads/faults.
  3. **Starting Torque (Synchronous Motors):** Enables self-starting as an induction motor.
- **Fractional-Pitch Winding:** → *See Q.3 above.*

#### 114. **(p. 50, Q.1 (b) — 5th Semester Exam 2010 (EEE 321, 07 Series))** What factors does the phase voltage generated in an alternator depend? Demonstrate mathematically.

- From $E_{\text{ph}} = 4.44 f N_{\text{ph}} \Phi K_p K_d$, the generated phase voltage depends on:
  1. **Frequency ($f$)** (or speed $n_s$ and poles $P$),
  2. **Flux per pole ($\Phi$)** (controlled by field current $I_f$),
  3. **Turns per phase ($N_{\text{ph}}$)**,
  4. **Winding factors ($K_p, K_d$)**.
- *(See Q.67 above for the mathematical derivation.)*

#### 115. **(p. 50, Q.1 (c) — 5th Semester Exam 2010 (EEE 321, 07 Series))** An Alternator on open-circuit generates $360\text{ V}$ at $60\text{ Hz}$ when the field current is $3.6\text{ A}$. Neglecting saturation, determine the open-circuit e.m.f. when the frequency is $40\text{ Hz}$ and the field current is $2.4\text{ A}$.

- Neglecting saturation, $E_{\text{OC}} \propto f \cdot I_f$:
  $$E_2 = E_1 \left(\frac{f_2}{f_1}\right)\left(\frac{I_{f2}}{I_{f1}}\right) = 360 \times \left(\frac{40}{60}\right)\left(\frac{2.4}{3.6}\right) = 360 \times \frac{2}{3} \times \frac{2}{3} = \mathbf{160\text{ V}}$$

#### 116. **(p. 50, Q.2 (a) — 5th Semester Exam 2010 (EEE 321, 07 Series))** Define pitch factor. What is the maximum value it can have? What condition gives this maximum?

→ *Exact duplicate of Q.105 above — see Q.105.*

#### 117. **(p. 50, Q.2 (b) — 5th Semester Exam 2010 (EEE 321, 07 Series))** Prove that, the direction of armature reaction flux is exactly opposite to the main field when it operates in lagging power factor.

- At **zero lagging power factor** ($\phi = 90^\circ$ lagging), armature current $\mathbf{I}_A$ lags generated EMF $\mathbf{E}_A$ by $90^\circ$.
- Since $\mathbf{E}_A$ lags main field flux $\mathbf{\Phi}_f$ by $90^\circ$, $\mathbf{I}_A$ lags $\mathbf{\Phi}_f$ by $90^\circ + 90^\circ = \mathbf{180^\circ}$.
- Because armature-reaction flux $\mathbf{\Phi}_a$ is in phase with $\mathbf{I}_A$, **$\mathbf{\Phi}_a$ is $180^\circ$ out of phase with (directly opposite to) $\mathbf{\Phi}_f$** (purely demagnetizing).

#### 118. **(p. 50, Q.2 (c) — 5th Semester Exam 2010 (EEE 321, 07 Series))** A $187\text{ KVA}$, $600\text{ V}$, $60\text{ Hz}$ three phase generator is Y-connected. The effective armature resistance and reactance per phase is $0.15\ \Omega$ and $0.60\ \Omega$ respectively. At full load, determine the generated line voltage for $0.8$ lagging power factor.

→ *Very similar to Q.34(i) above — $E_L = \mathbf{759.39\text{ V}}$ (see Q.34).*

#### 119. **(p. 50, Q.3 (a) — 5th Semester Exam 2010 (EEE 321, 07 Series))** Define alternator regulation? How does this definition differ from that for a d-c generator?

- **Definition:** → *See Q.83 above.*
- **Difference from DC Generator:** For a DC generator, voltage regulation depends only on load **magnitude** ($I_a R_a$ and armature reaction), so it is almost always positive (except over-compounded). For an alternator, VR depends strongly on both **load magnitude and power factor ($\cos\phi$)**—it is positive for lagging/unity PF and can become **negative** for leading PF.

#### 120. **(p. 50, Q.3 (b) — 5th Semester Exam 2010 (EEE 321, 07 Series))** Why the synchronous impedance test is sometimes called the "pessimistic" method?

→ *Very similar to Q.55 above — see Q.55.*

#### 121. **(p. 50, Q.3 (c) — 5th Semester Exam 2010 (EEE 321, 07 Series))** **[figure Involved]** An $11\text{ KV}$, $1000\text{ KVA}$, 3-$\varphi$, Y-connected alternator has a resistance of $2\ \Omega$ per phase. The open-circuit and full load zero power factor characteristics are given below:

| Field current (A) | 40 | 50 | 110 | 140 | 180 |
|---|---|---|---|---|---|
| O.C.C line voltage | 5800 | 7000 | 12500 | 13750 | 15000 |
| Line volts zero p.f. | 0 | 1500 | 8500 | 10500 | 12500 |

Find the voltage regulation of the alternator for full load current at $0.8\text{ p.f.}$ lagging by Potier method.

![[attachments/fig_p50_q3_c.png]]

→ *Exact duplicate of Q.84 above — $\text{VR} = \mathbf{20.21\%}$ (see Q.84).*

#### 122. **(p. 50, Q.4 (a) — 5th Semester Exam 2010 (EEE 321, 07 Series))** What are the advantages of operating alternators in parallel over operating a single unit to provide electrical energy to a load?

→ *Very similar to Q.49 above — see Q.49.*

#### 123. **(p. 50, Q.4 (c) — 5th Semester Exam 2010 (EEE 321, 07 Series))** Two $50\text{ MVA}$, 3-$\varphi$ alternators operates in parallel. The settings of the governors are such that the rise in speed from full-load to no-load is $2\%$ in one machine and $3\%$ in the other, the characteristics being straight lines in both cases. If each machine is fully loaded when the total load is $100\text{ MW}$, what would be the load on each machine when the total load is $60\text{ MW}$?

→ *Exact duplicate of Q.78 above — $P_1 = \mathbf{26.00\text{ MW}}$, $P_2 = \mathbf{34.00\text{ MW}}$ (see Q.78).*

#### 124. **(p. 50, Q.5 (c) — 5th Semester Exam 2010 (EEE 321, 07 Series))** A $50\text{ HZ}$ synchronous motor drives an alternator. What is the smallest number of poles on both machines necessary to give $400\text{ HZ}$ output.

- Both machines share the same shaft speed $n = \dfrac{120 f_1}{P_1} = \dfrac{120 f_2}{P_2} \implies \dfrac{P_2}{P_1} = \dfrac{f_2}{f_1} = \dfrac{400}{50} = 8$.
- Since poles must be even integers, the smallest pair is:
  $$P_{\text{motor}} = \mathbf{2\text{ poles}}, \qquad P_{\text{alt}} = \mathbf{16\text{ poles}}\quad (n = 3000\text{ rpm})$$

#### 125. **(p. 52, Q.1 (a) — 5th Semester Exam 2009 (EEE 321))** What are the differences between salient pole and cylindrical pole rotor? Write short note about damper winding.

→ *Very similar to Q.1 (rotor differences) and Q.113 (damper winding) — see Q.1 and Q.113.*

#### 126. **(p. 52, Q.1 (b) — 5th Semester Exam 2009 (EEE 321))** Prove that the voltage induced in each phase for an alternator by the armature reaction lag the respective phase currents by $90^\circ$. Only for leading power factor.

- Let phase current be $i_a(t) = I_m \sin(\omega t)$ (leading reference).
- Armature-reaction flux is in phase with $i_a$: $\phi_a(t) = \Phi_{am}\sin(\omega t)$.
- By Faraday's law, induced armature-reaction voltage is:
  $$e_{\text{ar}}(t) = -N\frac{d\phi_a}{dt} = -N\omega \Phi_{am}\cos(\omega t) = N\omega \Phi_{am}\sin(\omega t - 90^\circ)$$
- Thus, $e_{\text{ar}}$ **lags $i_a$ by $90^\circ$** (which for a purely leading load puts $e_{\text{ar}}$ in phase with the main generated EMF $E_A$, aiding it).

#### 127. **(p. 52, Q.1 (c) — 5th Semester Exam 2009 (EEE 321))** The stator of a three-phase, 16 pole alternator has 144 slots and there are 4 conductors per slot connected in two layers and the conductors of each phase are connected in series. If the speed of the alternator is $375\text{ r.p.m}$, calculate the e.m.f induced per phase. Resultant flux in the air gap is $5\times10^{-2}\text{ wb}$ per pole sinusoidally distributed. Assume the coil span is $150^\circ$ electrical.

→ *Exact duplicate of Q.76 above — $E_{\text{ph}} = \mathbf{987.91\text{ V}}$ (see Q.76).*

#### 128. **(p. 52, Q.2 (a) — 5th Semester Exam 2009 (EEE 321))** For a balanced three-phase load, briefly summarize the effects of armature reaction caused by the magnitude and power factor of the load.

→ *Exact duplicate of Q.69 above — see Q.69.*

#### 129. **(p. 52, Q.2 (b) — 5th Semester Exam 2009 (EEE 321))** Describe the ampere turn method of alternator to calculate the percentage of voltage regulation.

→ *Exact duplicate of Q.72 above — see Q.72.*

#### 130. **(p. 52, Q.2 (c) — 5th Semester Exam 2009 (EEE 321))** A three-phase alternator rated at $3750\text{ kVA}$, $4160\text{ V}$, $25\text{ Hz}$ carries rated load at unity power factor. The stator is Y-connected and has an effective resistance per phase of $0.2\ \Omega$ and a synchronous reactance per phase of $2.50\ \Omega$.
(i) What will be the open-circuit line voltage when the load is removed?
(ii) What is the percent regulation?

- **Given:** $V_\phi = \dfrac{4160}{\sqrt{3}} = 2401.78\text{ V}$, $\quad I_A = \dfrac{3750\times 10^3}{\sqrt{3}\times 4160} = 520.45\text{ A}$, $\quad Z_S = 0.2 + j 2.50\ \Omega$, unity PF.
- **(i) Open-Circuit Line Voltage ($E_L$):**
  $$\mathbf{E}_A = 2401.78 + 520.45(0.2 + j 2.50) = 2401.78 + 104.09 + j 1301.13 = 2505.87 + j 1301.13\text{ V/ph}$$
  $$E_A = \sqrt{2505.87^2 + 1301.13^2} = 2823.52\text{ V/ph} \implies V_{\text{OC,LL}} = \sqrt{3}(2823.52) = \mathbf{4890.48\text{ V}}$$
- **(ii) Percent Regulation:**
  $$\text{VR} = \frac{4890.48 - 4160}{4160} \times 100\% = \mathbf{17.56\%}$$

#### 131. **(p. 52, Q.3 (a) — 5th Semester Exam 2009 (EEE 321))** What is meant by synchronizing current? Draw the characteristics curve of an alternator.

- **Synchronizing Current ($I_{\text{sy}}$):** The corrective circulating current that flows between two paralleled alternators (or an alternator and an infinite bus) whenever one rotor momentarily drifts by angle $\Delta\delta$ from its equilibrium position. It produces a **synchronizing torque** that pulls the rotors back into synchronism:
  $$I_{\text{sy}} = \frac{E_{\text{sy}}}{Z_S} \approx \frac{2 E_A \sin(\Delta\delta/2)}{X_S}$$
- **Characteristics Curves of an Alternator:**
  - **External Characteristic ($V_T$ vs. $I_A$):** Droops for lagging/unity PF, rises for leading PF.
  - **Compounding/Regulation Curve ($I_f$ vs. $I_A$ for constant $V_T$):** $I_f$ must increase with $I_A$ at lagging/unity PF, and decrease at leading PF.

#### 132. **(p. 52, Q.3 (b) — 5th Semester Exam 2009 (EEE 321))** What are the advantages of having stationary armature of an alternator? Discuss the experimental procedure of determining $X_d$ and $X_q$ in slip test.

→ *Very similar to Q.8 (stationary armature) and Q.102 (slip test) — see Q.8 and Q.102.*

#### 133. **(p. 52, Q.3 (c) — 5th Semester Exam 2009 (EEE 321))** Two $20\text{ MVA}$, three-phase alternators operate in parallel to supply a load of $35\text{ MVA}$ at $0.8\text{ p.f.}$ lagging. If the output of one machine is $25\text{ MVA}$ at $0.9$ lagging. What is the output and p.f. of the other machine?

- **Total Load:** $P_{\text{tot}} = 35 \times 0.8 = 28\text{ MW}$, $\quad Q_{\text{tot}} = 35 \times 0.6 = 21\text{ MVAR (lag)}$.
- **Machine 1:** $P_1 = 25 \times 0.9 = 22.5\text{ MW}$, $\quad Q_1 = 25 \times \sqrt{1 - 0.9^2} = 10.90\text{ MVAR (lag)}$.
- **Machine 2:**
  - $P_2 = 28 - 22.5 = 5.50\text{ MW}$, $\quad Q_2 = 21 - 10.90 = 10.10\text{ MVAR (lag)}$.
  - $S_2 = \sqrt{5.50^2 + 10.10^2} = \mathbf{11.50\text{ MVA}}$, $\quad \text{pf}_2 = \dfrac{5.50}{11.50} = \mathbf{0.4781\text{ lagging}}$.

#### 134. **(p. 53, Q.2 (a) — 5th Semester Exam 2008 (EEE 321))** What is meant by fractional pitch winding?

→ *Very similar to Q.97 above — see Q.97.*

#### 135. **(p. 53, Q.2 (b) — 5th Semester Exam 2008 (EEE 321))** Why is the armature of an alternator placed in the stator and the field on the rotor?

→ *Very similar to Q.8 above — see Q.8.*

#### 136. **(p. 53, Q.2 (c) — 5th Semester Exam 2008 (EEE 321))** Why do most of the three phase alternators have their windings connected in Y?

1. **Lower Phase Voltage Insulation:** Phase winding only needs insulation for $V_L / \sqrt{3}$ ($57.7\%$ of line voltage), saving insulation cost.
2. **Elimination of 3rd-Harmonic Line Voltages:** Triplen harmonics cancel out in line-to-line voltages (no circulating harmonic currents as in $\Delta$).
3. **Neutral Point Available for Grounding:** Provides a solid reference for protective relaying and ground-fault detection.

#### 137. **(p. 53, Q.2 (d) — 5th Semester Exam 2008 (EEE 321))** A 3-phase, 4-pole, $60\text{ Hz}$, star connected alternator has 6 slots per pole per phase. The pole pitch is 10 slots and the coil pitch is 9 slots. The winding is double layered and has 30 turns per phase. If the air gap flux is sinusoidally distributed, what must be its maximum value to give $600\text{ V}$ across the lines?

- **Given:** $f = 60\text{ Hz}$, $N_{\text{ph}} = 30\text{ turns}$, $q = 6$, $V_L = 600\text{ V} \implies E_{\text{ph}} = \dfrac{600}{\sqrt{3}} = 346.41\text{ V}$.
- **Pitch Factor:** $K_p = \sin\left(\dfrac{9}{10} \times 90^\circ\right) = \sin(81^\circ) = 0.9877$.
- **Distribution Factor:** For 3-phase with $q = 6$ slots/pole/phase, there are $3q = 18$ slots/pole ($\gamma = 180^\circ / 18 = 10^\circ$):
  $$K_d = \frac{\sin(6 \times 5^\circ)}{6\sin(5^\circ)} = 0.9561$$
- **Flux per Pole ($\Phi$):**
  $$\Phi = \frac{346.41}{4.44 \times 60 \times 30 \times 0.9877 \times 0.9561} = \mathbf{0.04590\text{ Wb}\ (45.90\text{ mWb})}$$

#### 138. **(p. 53, Q.3 (a) — 5th Semester Exam 2008 (EEE 321))** Why synchronous impedance method of determining voltage regulation is referred to as 'pessimistic method'? What assumptions should be made to obtain higher regulation using this method?

- **Why Pessimistic:** → *See Q.55 above.*
- **Assumptions Leading to Higher Regulation:**
  1. Constant synchronous impedance $Z_S$ measured from the unsaturated SCC and air-gap/linear OCC (ignoring magnetic saturation at full load).
  2. Armature reaction MMF is treated as an equivalent constant reactance $X_{\text{AR}}$ independent of load PF and saturation.

#### 139. **(p. 53, Q.3 (b) — 5th Semester Exam 2008 (EEE 321))** From the following test results, determine the voltage regulation of a $2000\text{ V}$, 1-$\phi$ alternator delivering current of $100\text{ A}$ at $0.8\text{ p.f.}$ leading.
Test results:
Full load current at $100\text{ A}$ is produced on short circuit by a field excitation of $2.5\text{ A}$. An emf of $500\text{ V}$ is produced on open circuit by the same excitation. The armature resistance is $0.8\ \text{ohm}$.

→ *Exact duplicate of Q.23(ii) above — $\text{VR} = \mathbf{-8.88\%}$ (see Q.23).*

#### 140. **(p. 53, Q.4 (a) — 5th Semester Exam 2008 (EEE 321))** What are the conditions that must be fulfilled for parallel operation of alternators?

→ *Very similar to Q.41 above — see Q.41.*

#### 141. **(p. 53, Q.4 (b) — 5th Semester Exam 2008 (EEE 321))** What is hunting? Why does it occur? How can it be minimized?

- **Hunting:** Mechanical oscillation (swinging) of the synchronous machine rotor around its steady-state torque angle $\delta$ after a disturbance.
- **Causes:** Sudden changes in load, prime mover torque pulsations (e.g., reciprocating engines), or switching/fault transients.
- **Minimization:**
  1. **Damper (Amortisseur) Windings** in the pole faces (develop damping torque proportional to slip).
  2. **Flywheels** on the shaft to increase inertia $J$ (for diesel/piston prime movers).
  3. **Fast-acting AVR and Governor** damping controls (Power System Stabilizers, PSS).

#### 142. **(p. 53, Q.4 (c) — 5th Semester Exam 2008 (EEE 321))** The following two synchronous machines are operating in parallel
Machine-A: $60\text{ MW}$, $5\%$ speed regulation
Machine-B: $50\text{ MW}$, $4\%$ speed regulation
Determine the load taken by each machine for total load of $80\text{ MW}$ when the speed changers are set to give rated speed at $100\%$ rated output.

- At $100\%$ rated output ($60 + 50 = 110\text{ MW}$), both run at rated speed $f_{\text{rated}}$.
- Let $y = \dfrac{f - f_{\text{rated}}}{f_{\text{rated}}}$ be the fractional speed rise at $80\text{ MW}$:
  $$P_A = 60\left(1 - \frac{y}{0.05}\right), \qquad P_B = 50\left(1 - \frac{y}{0.04}\right)$$
- $P_A + P_B = 80 \implies 110 - y\left(\dfrac{60}{0.05} + \dfrac{50}{0.04}\right) = 80 \implies 2450 y = 30 \implies y = 0.012245\ (1.2245\%)$.
- **Load on Each Machine:**
  - $P_A = 60\left(1 - \dfrac{1.2245}{5}\right) = \mathbf{45.31\text{ MW}}$
  - $P_B = 50\left(1 - \dfrac{1.2245}{4}\right) = \mathbf{34.69\text{ MW}}$

#### 143. **(p. 53, Q.6 (d) — 5th Semester Exam 2008 (EEE 321))** A $50\text{ Hz}$ synchronous motor drives an alternator. What is the smallest number of poles on both machines necessary to give a $60\text{ Hz}$ output?

- $\dfrac{P_{\text{alt}}}{P_{\text{motor}}} = \dfrac{60}{50} = \dfrac{6}{5}$. Since poles must be **even integers**:
  $$P_{\text{motor}} = \mathbf{10\text{ poles}}, \qquad P_{\text{alt}} = \mathbf{12\text{ poles}}\quad (n = 600\text{ rpm})$$

#### 144. **(p. 56, Q.1 (a) — 5th Semester Exam 2006 (EEE 321C, 03 Series))** Show that the resultant field set up by the armature current of an alternator remains constant in magnitude and rotates at synchronous speed.

→ *Exact duplicate of Q.96 above — see Q.96.*

#### 145. **(p. 56, Q.1 (b) — 5th Semester Exam 2006 (EEE 321C, 03 Series))** Explain why alternators are designed intentionally to have a high ratio of armature reactance to resistance. Under what conditions are current-limiting reactors used?

- **Why High $X_S / R_A$ Ratio:**
  1. High $R_A$ causes large $I^2 R_A$ copper losses, overheating, and poor efficiency.
  2. High $X_S$ limits **short-circuit fault currents** without dissipating real power ($I^2 X_S$ is reactive).
  3. High $X_S / R_A$ ensures strong **synchronizing torque** between parallel generators ($T_{\text{sy}} \propto X_S / Z_S^2$).
- **When Current-Limiting Reactors Are Used:** In large power stations/busbars where the fault MVA exceeds circuit-breaker interrupting ratings, external series reactors are added to limit short-circuit currents.

#### 146. **(p. 56, Q.1 (c) — 5th Semester Exam 2006 (EEE 321C, 03 Series))** A $1000\text{ kVA}$, $4600\text{ V}$, $3\phi$, Y-connected alternator has an armature resistance of $2\ \Omega$ per phase and a synchronous armature reactance of $20\ \Omega$ per phase. Find the full load generated voltage per phase and voltage regulation at (i) $0.75\text{ p.f.}$ lagging (ii) $0.75\text{ p.f.}$ leading. Explain under what condition the voltage regulation becomes negative?

- **Given:** $V_\phi = \dfrac{4600}{\sqrt{3}} = 2655.81\text{ V}$, $\quad I_A = \dfrac{1000\times 10^3}{\sqrt{3}\times 4600} = 125.51\text{ A}$, $\quad Z_S = 2 + j 20\ \Omega$.
- **(i) $0.75\text{ PF Lagging}$ ($\theta = -\cos^{-1}0.75 = -41.41^\circ$, $\sin\theta = -0.6614$, $\mathbf{I}_A = 94.13 - j 83.02\text{ A}$):**
  $$\mathbf{E}_{\text{ph}} = 2655.81 + (94.13 - j 83.02)(2 + j 20) = 2655.81 + (188.26 + 1660.40) + j(1882.60 - 166.04) = 4504.47 + j 1716.56\text{ V/ph}$$
  $$E_{\text{ph}} = \sqrt{4504.47^2 + 1716.56^2} = \mathbf{4820.45\text{ V/ph}}, \qquad \text{VR} = \frac{4820.45 - 2655.81}{2655.81}\times 100\% = \mathbf{+81.51\%}$$
- **(ii) $0.75\text{ PF Leading}$ ($\mathbf{I}_A = 94.13 + j 83.02\text{ A}$):**
  $$\mathbf{E}_{\text{ph}} = 2655.81 + (94.13 + j 83.02)(2 + j 20) = 2655.81 + (188.26 - 1660.40) + j(1882.60 + 166.04) = 1183.67 + j 2048.64\text{ V/ph}$$
  $$E_{\text{ph}} = \sqrt{1183.67^2 + 2048.64^2} = \mathbf{2366.09\text{ V/ph}}, \qquad \text{VR} = \frac{2366.09 - 2655.81}{2655.81}\times 100\% = \mathbf{-10.91\%}$$
- **Negative VR Condition:** Occurs at **leading (capacitive) power factors** when magnetizing armature reaction raises $V_\phi > E_{\text{ph}}$.

#### 147. **(p. 56, Q.2 (a) — 5th Semester Exam 2006 (EEE 321C, 03 Series))** Why synchronous impedance method of determining voltage regulation is referred to as 'pessimestic' method? What assumptions should be made to obtain higher regulation using synchronous impedance method?

→ *Exact duplicate of Q.138 above — see Q.138.*

#### 148. **(p. 56, Q.2 (b) — 5th Semester Exam 2006 (EEE 321C, 03 Series))** A $3\text{ MVA}$, 6 pole alternator runs at $1000\text{ rpm}$ on $3.3\text{ kV}$ bus bars. The synchronous reactance is $25\text{ percent}$. Calculate the synchronizing power and torque per mechanical degree of displacement when the alternator is supplying full load at $0.8\text{ p.f.}$ lagging.

- **Given:** $S = 3\text{ MVA}$, $P = 6$, $n_s = 1000\text{ rpm}$ ($\omega_s = \dfrac{2\pi(1000)}{60} = 104.72\text{ rad/s}$), $V_\phi = \dfrac{3300}{\sqrt{3}} = 1905.26\text{ V}$, $I_A = \dfrac{3\times 10^6}{\sqrt{3}\times 3300} = 524.86\text{ A}$.
- **Synchronous Reactance:** $Z_{\text{base}} = \dfrac{1905.26}{524.86} = 3.63\ \Omega \implies X_S = 0.25 \times 3.63 = 0.9075\ \Omega$.
- **Generated EMF & Torque Angle ($\mathbf{I}_A = 524.86\angle{-36.87^\circ} = 419.89 - j 314.92\text{ A}$):**
  $$\mathbf{E}_A = 1905.26 + (419.89 - j 314.92)(j 0.9075) = 1905.26 + 285.79 + j 381.05 = 2191.05 + j 381.05\text{ V/ph}$$
  $$E_A = \sqrt{2191.05^2 + 381.05^2} = 2223.93\text{ V/ph}, \qquad \delta = \tan^{-1}\left(\frac{381.05}{2191.05}\right) = 9.87^\circ$$
- **Synchronizing Power & Torque (per mechanical degree, $1\text{ mech deg} = \dfrac{6}{2}\times\dfrac{\pi}{180} = 0.05236\text{ elec rad}$):**
  $$P_{\text{syn}} = \left(\frac{3 E_A V_\phi}{X_S}\cos\delta\right) \times 0.05236 = \frac{3(2223.93)(1905.26)}{0.9075}\cos(9.87^\circ) \times 0.05236 = \mathbf{722.57\text{ kW/mech}^\circ}$$
  $$T_{\text{syn}} = \frac{P_{\text{syn}}}{\omega_s} = \frac{722570}{104.72} = \mathbf{6900.0\text{ N}\cdot\text{m/mech}^\circ}$$

#### 149. **(p. 58, Q.1 — 5th Semester Exam 2005 (EEE 321C))** *(Partially clipped top right)* `[...]` induced emf of an alternator? `[...]` alternator be negative and `[...]` and has 48 slots with four `[...]` flux per pole is $80\text{ mwb}$. Determining the open circuit line-to-line voltage.

- *(Because key numerical parameters—poles $P$, frequency $f$ or speed $n$, and turns/coil or pitch—are clipped in the scan, the exact numerical value cannot be uniquely determined.)*
- **Method:**
  1. For the conceptual parts: induced EMF depends on $f, N_{\text{ph}}, \Phi, K_p, K_d$ (see Q.114); negative VR occurs at leading PF (see Q.27).
  2. For the numerical part: find $f = Pn/120$, $q = 48/(3P)$, $K_d$, $K_p$, and $N_{\text{ph}}$ from the given conductors/turns, then compute $E_{\text{ph}} = 4.44 f N_{\text{ph}} \Phi K_p K_d$ ($\Phi = 0.08\text{ Wb}$) and $V_L = \sqrt{3} E_{\text{ph}}$.

#### 150. **(p. 58, Q.2 (a) — 5th Semester Exam 2005 (EEE 321C))** What is armature reaction? How does it affect the regulation of the alternator? Discuss the procedure of obtaining regulation using American Standard Association method.

- **Armature Reaction & Regulation:** → *See Q.15 and Q.21 above.*
- **ASA (American Standard Association) Method:**
  1. Construct the Potier triangle from **OCC** and **ZPF** curves to get $I_A X_P$ and $I_{f,\text{AR}}$.
  2. Compute $E_A = |V_\phi + \mathbf{I}_A(R_A + j X_P)|$ and find the air-gap-line field current $I_{f,g}$ for $V_\phi$ (or $E_A$) plus saturation correction $\Delta I_f$ (vertical distance between OCC and air-gap line at $E_A$).
  3. Combine $I_{f,g}$ and $I_{f,\text{AR}}$ vectorially at the load PF angle, then add $\Delta I_f$ algebraically to get total $I_f$.
  4. Read $V_{\text{OC}}$ from OCC at $I_f$ and compute $\text{VR} = \dfrac{V_{\text{OC}} - V_{\text{rated}}}{V_{\text{rated}}}\times 100\%$.

#### 151. **(p. 58, Q.2 (b) — 5th Semester Exam 2005 (EEE 321C))** An alternator rated at $180\text{ kVA}$, $440\text{ V}$, $300\text{ rpm}$, 60 cycles, 3-phase is Y-connected. The effective resistance per phase is $0.048\text{ ohm}$. The voltage to neutral is $254\text{ V}$ and the rated line current is $236\text{ amperes}$ per terminal. Draw the necessary curves and potier triangle and hence calculate the voltage regulation of the alternator.

- *(Note: This classic textbook problem omits the OCC and ZPF test data table in the exam paper scan, which is required to plot the curves and Potier triangle.)*
- **Known Rated Values:** $V_\phi = 254\text{ V}$, $I_A = 236\text{ A}$, $R_A = 0.048\ \Omega$, $I_A R_A = 11.33\text{ V}$.
- **Procedure:** Follow Q.110 using the OCC and ZPF curves once provided to extract $I_A X_P$ and $I_{f,\text{AR}}$, then compute $\mathbf{E}_A = V_\phi + \mathbf{I}_A(R_A + j X_P)$, total $I_f$, $V_{\text{OC}}$, and $\text{VR}$.

#### 152. **(p. 58, Q.3 (a) — 5th Semester Exam 2005 (EEE 321C))** What is synchronizing? What are the effects of wrong synchronizing?

→ *Very similar to Q.101 above — see Q.101.*

#### 153. **(p. 58, Q.3 (b) — 5th Semester Exam 2005 (EEE 321C))** Show that for alternators running in parallel, the division of load between them is governed mainly by the speed load characteristics of prime movers.

- In parallel operation, electrical frequency is locked to $f_{\text{sys}} = \dfrac{P n}{120}$, forcing both prime movers to run at the same proportional speed.
- Because each governor has a linear speed–load droop ($P = s_p(f_{\text{nl}} - f_{\text{sys}})$), the total load $P_{\text{tot}} = P_1 + P_2$ uniquely determines $f_{\text{sys}}$ and therefore **uniquely fixes $P_1$ and $P_2$** solely from the governor droop slopes ($s_{p1}, s_{p2}$) and no-load speed settings ($f_{\text{nl},1}, f_{\text{nl},2}$)—independent of field excitation.

#### 154. **(p. 58, Q.4 (a) — 5th Semester Exam 2005 (EEE 321C))** "Blondel's two reaction analysis can be applied for salient pole machines only"-explain. Show that the demagnetizing ampere-turns for a given machine are proportional to $\sin\theta$, where $\theta$ is the lagging angle between armature current and generated voltage $E_0$.

- **Why Salient-Pole Only:** Cylindrical-rotor machines have a uniform air gap ($X_d = X_q = X_S$), so a single synchronous reactance suffices. Salient-pole machines have a **non-uniform air gap** (low reluctance along poles/$d$-axis, high reluctance between poles/$q$-axis), requiring two separate reactances ($X_d > X_q$) via **Blondel's Two-Reaction Theory**.
- **Demagnetizing Ampere-Turns $\propto \sin\theta$:**
  - Resolve $\mathbf{I}_A$ (lagging $\mathbf{E}_0$ by angle $\theta = \psi$) into:
    - **Quadrature-axis component (cross-magnetizing):** $I_q = I_A \cos\theta$ (aligned with $\mathbf{E}_0$).
    - **Direct-axis component (demagnetizing):** $I_d = I_A \sin\theta$ (lagging $\mathbf{E}_0$ by $90^\circ$, directly opposing $\mathbf{\Phi}_f$).
  - Since demagnetizing MMF is proportional to $I_d$, the demagnetizing ampere-turns are **$F_d \propto I_A \sin\theta$**.

#### 155. **(p. 58, Q.4 (b) — 5th Semester Exam 2005 (EEE 321C))** What is slip test? Discuss the experimental procedure of determining $X_d$ and $X_q$. Construct the two-reaction diagram from test data.

- **Slip Test & Procedure:** → *See Q.102 above ($X_d = \dfrac{V_{\max}/\sqrt{3}}{I_{\min}}$, $X_q = \dfrac{V_{\min}/\sqrt{3}}{I_{\max}}$).*
- **Two-Reaction Phasor Diagram Construction:**
  1. Draw $\mathbf{V}_\phi$ and $\mathbf{I}_A$ at load angle $\phi$.
  2. Locate $\mathbf{E}_0$ direction using $\mathbf{E}' = \mathbf{V}_\phi + \mathbf{I}_A(R_A + j X_q)$ (its angle from $\mathbf{V}_\phi$ gives $\delta$, and $\psi = \delta + \phi$).
  3. Resolve $\mathbf{I}_A$ into $I_d = I_A\sin\psi$ and $I_q = I_A\cos\psi$.
  4. Add $I_d(X_d - X_q)$ along $\mathbf{E}_0$ to $\mathbf{E}'$ to obtain $E_0 = V_\phi\cos\delta + I_A R_A\cos\psi + I_d X_d$.

#### 156. **(p. 59, Q.1 (a) — 5th Semester Exam 2004 (EEE 321C))** What is meant by fractional pitch winding? How does fractional pitch winding affect the induced emf of an alternator?

→ *Exact duplicate of Q.97 above — see Q.97.*

#### 157. **(p. 59, Q.1 (c) — 5th Semester Exam 2004 (EEE 321C))** A three phase, $60\text{ Hz}$, Y-connected armature winding of an alternator has 6 slots per pole per phase. The pole pitch is 10 slots and the coil pitch is 9 slots. The winding is double layered and has 30 turns per phase. If the air gap flux is sinusoidally distributed, what must be its maximum value to give $600\text{ V}$ across the lines?

→ *Exact duplicate of Q.137 above — $\Phi_{\max} = \mathbf{0.04590\text{ Wb}}$ (see Q.137).*

#### 158. **(p. 59, Q.2 (a) — 5th Semester Exam 2004 (EEE 321C))** Why does an alternator's voltage rise when it is loaded down with a leading load?

→ *Very similar to Q.27 above — see Q.27.*

#### 159. **(p. 59, Q.2 (b), (c) — 5th Semester Exam 2004 (EEE 321C))** **[figure Involved]** What is Blondel's two reaction theory? What are the applications of this theory?
A $1500\text{ kVA}$, $2300\text{ V}$, $60\text{ Hz}$, Y-connected polyphase alternator gives following test data:
- Short Circuit test: Field current-28 Amps, Line Current-Rated
- Open Circuit test: Field current-28 Amps, Line voltage-900 Volts
- DC resistance test: DC line voltage-16 Volts, DC line current-100 Amps
Calculate the percentage regulation at full loads and at $0.8\text{ p.f}$ lagging.

![[attachments/fig_p59_q2_c.png]]

- **Blondel's Two-Reaction Theory & Applications:** → *See Q.154 above. Applications: analyzing steady-state performance, voltage regulation, and power–angle characteristics ($P$-$\delta$) of **salient-pole** synchronous machines.*
- **Numerical Calculation:**
  - $V_\phi = \dfrac{2300}{\sqrt{3}} = 1327.91\text{ V}$, $\quad I_A = \dfrac{1500\times 10^3}{\sqrt{3}\times 2300} = 376.53\text{ A}$.
  - $Z_S = \dfrac{900/\sqrt{3}}{376.53} = 1.3800\ \Omega$, $\quad R_A = \dfrac{16}{2 \times 100} = 0.0800\ \Omega$, $\quad X_S = \sqrt{1.3800^2 - 0.0800^2} = 1.3777\ \Omega$.
  - At $0.8\text{ PF lagging}$ ($\mathbf{I}_A = 376.53\angle{-36.87^\circ} = 301.22 - j 225.92\text{ A}$):
    $$\mathbf{E}_A = 1327.91 + (301.22 - j 225.92)(0.0800 + j 1.3777) = 1327.91 + (24.10 + 311.25) + j(414.99 - 18.07) = 1663.26 + j 396.92\text{ V/ph}$$
    $$E_A = \sqrt{1663.26^2 + 396.92^2} = 1709.95\text{ V/ph}$$
  - $\text{VR} = \dfrac{1709.95 - 1327.91}{1327.91}\times 100\% = \mathbf{28.77\%}$.

#### 160. **(p. 59, Q.3 (a) — 5th Semester Exam 2004 (EEE 321C))** What are the conditions to be fulfilled when two alternators are to be connected in parallel?

→ *Very similar to Q.41 above — see Q.41.*

#### 161. **(p. 59, Q.3 (c) — 5th Semester Exam 2004 (EEE 321C))** Describe the necessary tests to be performed to determine the losses in an alternator.

→ *Very similar to Q.81 above — see Q.81 (calibrated DC motor / retardation test for $P_{\text{fw}}$, $P_{\text{core}}$, $P_{\text{stray}}$ + DC resistance test for $I^2 R$).*

#### 162. **(p. 59, Q.4 (a) — 5th Semester Exam 2004 (EEE 321C))** What is hunting? Discuss the causes of transients in an alternator.

- **Hunting:** → *See Q.141 above.*
- **Causes of Transients in an Alternator:**
  1. Sudden short-circuit faults (3-phase, line-to-line, or line-to-ground).
  2. Sudden large load switching or load rejection.
  3. Out-of-phase synchronizing or circuit-breaker reclosing.
  4. Lightning/switching surges on connected transmission lines.

#### 163. **(p. 59, Q.4 (b) — 5th Semester Exam 2004 (EEE 321C))** Two $15\text{ kVA}$, $400\text{ V}$, three phase alternators in parallel supply a total load of $25\text{ kVA}$ at $0.8\text{ pf}$ lagging. If one alternator shares the half power at unity pf determine the pf and kVA shared by the other alternator.

→ *Exact duplicate of Q.109 above — $S_2 = \mathbf{18.03\text{ kVA}}$, $\text{pf}_2 = \mathbf{0.5547\text{ lagging}}$ (see Q.109).*

#### 164. **(p. 59, Q.4 (c) — 5th Semester Exam 2004 (EEE 321C))** What is armature reaction? How does it affect the generated voltage of an alternator?

→ *Very similar to Q.15 and Q.21 above — see Q.15 and Q.21.*

#### 165. **(p. 60, Q.1 (a) — 5th Semester Exam 2003 (EEE 321C))** What are the advantages of fractional pitch winding and distributed winding?

→ *Very similar to Q.3 (fractional pitch) and Q.56 (distributed) — see Q.3 and Q.56.*

#### 166. **(p. 60, Q.1 (b) — 5th Semester Exam 2003 (EEE 321C))** Discuss the factors that affect the alternator size.

→ *Very similar to Q.107 above — see Q.107.*

#### 167. **(p. 60, Q.1 (c) — 5th Semester Exam 2003 (EEE 321C))** A 10 pole, 3-phase, $50\text{ Hz}$ alternator has 2 slots per pole per phase and 4 conductors per slot in 2 layers. The coil span is $150^\circ$. The flux per pole has a fundamental component of $0.12\text{ wb}$ and $20\%$ 3rd harmonic. Calculate the rms value of induced emf per phase.

- **Turns per Phase:** $S = 10 \times 3 \times 2 = 60\text{ slots} \implies Z_{\text{ph}} = \dfrac{60 \times 4}{3} = 80 \implies N_{\text{ph}} = 40\text{ turns}$.
- **Fundamental ($h=1$):** $\gamma = 30^\circ$, $q = 2$:
  - $K_{d1} = \dfrac{\sin(30^\circ)}{2\sin(15^\circ)} = 0.9659$, $\quad K_{p1} = \sin(75^\circ) = 0.9659$.
  - $E_1 = 4.44 \times 50 \times 40 \times 0.12 \times 0.9659 \times 0.9659 = 994.22\text{ V}$.
- **3rd Harmonic ($h=3$):** $f_3 = 150\text{ Hz}$, $\Phi_3 = \dfrac{0.20}{3}\Phi_1$ (since $B_3 = 0.20 B_1 \implies f_3 \Phi_3 = f_1 (0.20 \Phi_1)$):
  - $K_{d3} = \dfrac{\sin(90^\circ)}{2\sin(45^\circ)} = 0.7071$, $\quad |K_{p3}| = |\sin(225^\circ)| = 0.7071$.
  - $E_3 = 4.44 \times 50 \times 40 \times (0.20 \times 0.12) \times 0.7071 \times 0.7071 = 106.56\text{ V}$.
- **Total RMS Induced EMF per Phase:**
  $$E_{\text{rms}} = \sqrt{E_1^2 + E_3^2} = \sqrt{994.22^2 + 106.56^2} = \mathbf{999.91\text{ V}}$$

#### 168. **(p. 60, Q.2 (a) — 5th Semester Exam 2003 (EEE 321C))** What is Potier reactance? How can it be calculated graphically?

- **Potier Reactance ($X_P$):** The effective armature leakage reactance (closely approximating $X_A$) determined graphically from the OCC and ZPF curves via the **Potier triangle**.
- **Graphical Calculation:** → *See Q.110 Steps 1–2 above ($X_P = \dfrac{CD_{\text{ph}}}{I_A}$).*

#### 169. **(p. 60, Q.2 (b) — 5th Semester Exam 2003 (EEE 321C))** **[figure Involved]** A 3-phase $6000\text{ V}$ alternator has the following O.C.C at normal speed:

| Field current (A): | 14 | 18 | 23 | 30 | 43 |
|---|---|---|---|---|---|
| Terminal Voltage (V): | 4000 | 5000 | 6000 | 7000 | 8000 |

With armature short circuited and full-load current flowing the field current is $17\text{ A}$ and when the machine is supplying full load of $2000\text{ kVA}$ at zero p.f., the field current is $42.5\text{ A}$ and the terminal voltage is $6000\text{ V}$. Determine the voltage regulation and the field current required when the machine is supplying the full load at $0.8\text{ p.f.}$ lagging in Potier method.

![[attachments/fig_p60_q2_b.png]]

→ *Same problem as Q.25 above (plus voltage regulation).*
- **Field Current Required:** $I_f = \mathbf{37.46\text{ A}}$ *(from Q.25)*.
- **Voltage Regulation:** Interpolating OCC between $(30\text{ A}, 7000\text{ V})$ and $(43\text{ A}, 8000\text{ V})$ at $I_f = 37.46\text{ A}$:
  $$V_{\text{OC}} = 7000 + \frac{37.46 - 30}{43 - 30}(8000 - 7000) = 7573.6\text{ V} \implies \text{VR} = \frac{7573.6 - 6000}{6000}\times 100\% = \mathbf{26.23\%}$$

#### 170. **(p. 60, Q.3 (a) — 5th Semester Exam 2003 (EEE 321C))** What do you mean by armature reaction of an alternator?

→ *Very similar to Q.21 above — see Q.21.*

#### 171. **(p. 60, Q.3 (b) — 5th Semester Exam 2003 (EEE 321C))** What are the causes of transient in alternator? Find the expression of armature current and field current when a short circuit occurs in a single phase alternator.

- **Causes of Transients:** → *See Q.162 above.*
- **Short-Circuit Armature & Field Currents ($1$-$\phi$ Alternator):**
  - By constant-flux-linkage theorem, when a short circuit occurs at rotor angle $\theta_0$ ($t=0$):
    - **Armature current:** Contains a fundamental AC component decaying through sub-transient ($X_d''$), transient ($X_d'$), and steady-state ($X_d$) reactances, plus a decaying DC offset (depends on $\theta_0$):
      $$i_a(t) = \sqrt{2} E_0 \left[ \left(\frac{1}{X_d''} - \frac{1}{X_d'}\right)e^{-t/\tau_d''} + \left(\frac{1}{X_d'} - \frac{1}{X_d}\right)e^{-t/\tau_d'} + \frac{1}{X_d} \right]\sin(\omega t + \theta_0) - \frac{\sqrt{2} E_0}{X_d''}e^{-t/\tau_a}\sin\theta_0$$
    - **Field current:** Rises from steady $I_{f0}$ by a transient DC component (to maintain constant flux linkage) plus a decaying AC component induced by the DC armature current:
      $$i_f(t) = I_{f0} + I_{f,\text{tr}} e^{-t/\tau_d'} - I_{f,\text{ac}} e^{-t/\tau_a}\cos(\omega t + \theta_0)$$

#### 172. **(p. 60, Q.4 (a) — 5th Semester Exam 2003 (EEE 321C))** Summarize the steps necessary to place an incoming alternator in parallel with other alternators to carry a share of the load.

1. Start the prime mover and bring the incoming alternator up to **rated speed** ($f_{\text{in}}$ slightly higher than $f_{\text{bus}}$).
2. Adjust field excitation so **$V_{\text{in}} = V_{\text{bus}}$**.
3. Verify **phase sequence** matches the bus (using phase-sequence indicator or 3-lamp method).
4. Monitor **synchroscope / lamps**; close the main breaker at the exact instant of **zero phase difference** ($\Delta\theta = 0^\circ$).
5. Increase prime-mover **governor set point** to take active power ($P$) and adjust **field current** to share reactive power ($Q$).

#### 173. **(p. 60, Q.4 (b) — 5th Semester Exam 2003 (EEE 321C))** Two alternators A and B are operating in parallel and supplying a load of $10\text{ MW}$ at $0.9\text{ p.f}$ lagging. By adjusting the input of A, its power output is adjusted to $6\text{ MW}$ and by changing its excitation the p.f. is adjusted to $0.95$ lagging. Find the output power and power factor of alternator B to be adjusted.

- **Total Load:** $P_{\text{tot}} = 10\text{ MW}$, $\quad Q_{\text{tot}} = 10\tan(\cos^{-1}0.9) = 4.843\text{ MVAR (lag)}$.
- **Alternator A:** $P_A = 6\text{ MW}$, $\quad Q_A = 6\tan(\cos^{-1}0.95) = 1.972\text{ MVAR (lag)}$.
- **Alternator B:**
  - $P_B = 10 - 6 = \mathbf{4.00\text{ MW}}$, $\quad Q_B = 4.843 - 1.972 = 2.871\text{ MVAR (lag)}$.
  - $\text{pf}_B = \cos\left(\tan^{-1}\frac{2.871}{4.00}\right) = \mathbf{0.8124\text{ lagging}}$.

#### 174. **(p. 60, Q.4 (c) — 5th Semester Exam 2003 (EEE 321C))** Two identical $2\text{ MVA}$ alternators operate in parallel. The governor of the first machine is such that the frequency drops uniformly from $50\text{ Hz}$ on no load to $48\text{ Hz}$ on full load. The corresponding uniform speed drop of second machine is $50$ to $47.5\text{ Hz}$. (i) How will the two alternators share a total load of $3\text{ MW}$? (ii) What is the maximum load at unity p.f that can be delivered without overloading either machine?

- **Droop Slopes:** $s_{p1} = \dfrac{2}{50 - 48} = 1.0\text{ MW/Hz}$, $\quad s_{p2} = \dfrac{2}{50 - 47.5} = 0.8\text{ MW/Hz}$.
- **(i) Sharing a $3\text{ MW}$ Load:**
  $$1.0(50 - f) + 0.8(50 - f) = 3 \implies 50 - f = \frac{3}{1.8} = 1.667\text{ Hz}\quad (f = 48.333\text{ Hz})$$
  $$P_1 = 1.0 \times 1.667 = \mathbf{1.667\text{ MW}}, \qquad P_2 = 0.8 \times 1.667 = \mathbf{1.333\text{ MW}}$$
- **(ii) Maximum Load at Unity PF Without Overloading:**
  - Machine 1 reaches its $2\text{ MW}$ limit first at $f = 48\text{ Hz}$ ($\Delta f = 2\text{ Hz}$).
  - At $f = 48\text{ Hz}$, Machine 2 delivers $P_2 = 0.8 \times 2 = 1.6\text{ MW}$.
  - Maximum total load $= 2.0 + 1.6 = \mathbf{3.60\text{ MW}}$.

#### 175. **(p. 61, Q.6 (b) — 5th Semester Exam 2003 (EEE 321C))** Discuss the brushless excitation system with necessary block diagram.

→ *Very similar to Q.2 and Q.4 above — see Q.2 and Q.4.*

#### 176. **(p. 62, Q.1 (a) — 5th Semester Regular Exam 2002 (EEE-321C))** Write down the advantages of an alternator having a stationary armature.

→ *Very similar to Q.8 above — see Q.8.*

#### 177. **(p. 62, Q.1 (c) — 5th Semester Regular Exam 2002 (EEE-321C))** Draw the different shapes of the armature slot used in alternators and write their advantages and disadvantages.

1. **Open Slots:**
   - *Advantages:* Pre-formed, insulated coils can be easily inserted and replaced.
   - *Disadvantages:* Increases effective air-gap reluctance (more field MMF needed) and produces **slot/tooth harmonics** in the EMF waveform.
2. **Semi-Closed Slots:**
   - *Advantages:* Reduces air-gap reluctance and tooth-ripple harmonics; good compromise for medium/large machines.
   - *Disadvantages:* Winding insertion is slower (conductors threaded through slot opening).
3. **Closed Slots:**
   - *Advantages:* Smooth air gap, minimal tooth harmonics and noise.
   - *Disadvantages:* Very difficult to wind (must thread wire from the ends) and increases slot leakage reactance; rarely used in large alternators.

#### 178. **(p. 62, Q.1 (d) — 5th Semester Regular Exam 2002 (EEE-321C))** A synchronous generator runs at $250\text{ rpm}$ and generates at $50\text{ Hz}$. There are 216 slots, each containing 5 conductors arranged in a full pitched winding for 3 phase star connection. All the conductors of each phase are in series and the flux per pole at no load sinusoidally distributed over the pole-pitch is $30\text{ mWb}$. Determine the emf induced in each phase winding and the terminal voltage after determining the distribution factor.

- **Poles:** $P = \dfrac{120 f}{n} = \dfrac{120 \times 50}{250} = 24\text{ poles}$.
- **Distribution Factor:** $q = \dfrac{216}{24 \times 3} = 3$, $\quad \gamma = \dfrac{180^\circ}{216/24} = 20^\circ \implies K_d = \dfrac{\sin(30^\circ)}{3\sin(10^\circ)} = \mathbf{0.9598}$.
- **Turns per Phase:** $N_{\text{ph}} = \dfrac{216 \times 5}{3 \times 2} = 180\text{ turns}$ ($K_p = 1$).
- **Induced EMF & Terminal Voltage:**
  $$E_{\text{ph}} = 4.44 \times 50 \times 180 \times 0.030 \times 0.9598 = \mathbf{1150.60\text{ V}}, \qquad V_L = \sqrt{3} E_{\text{ph}} = \mathbf{1992.90\text{ V}}$$

#### 179. **(p. 62, Q.2 (a) — 5th Semester Regular Exam 2002 (EEE-321C))** What are the technical factors to be considered while running alternators in parallel?

→ *Very similar to Q.41 above (plus governor droop matching for $P$ sharing and excitation/AVR droop for $Q$ sharing) — see Q.41.*

#### 180. **(p. 62, Q.2 (b) — 5th Semester Regular Exam 2002 (EEE-321C))** Discuss the synchronizing procedure while connecting an alternator in parallel to a running system.

→ *Very similar to Q.172 above — see Q.172.*

#### 181. **(p. 62, Q.3 (a) — 5th Semester Regular Exam 2002 (EEE-321C))** Describe the Ampere turn method of alternators to calculate the percentage of voltage regulation.

→ *Exact duplicate of Q.72 above — see Q.72.*

#### 182. **(p. 62, Q.3 (b) — 5th Semester Regular Exam 2002 (EEE-321C))** **[figure Involved]** An $11\text{ kV}$, $1000\text{ kVA}$, 3-$\varphi$, Y-connected alternator has a resistance of $2\ \Omega$ per phase. The open circuit and full load zero pf characteristics are given below. Find the voltage regulation of the alternator for full load current at $0.8\text{ pf.}$ lagging by potier method.

| Field Current (A) | 40 | 50 | 110 | 140 | 180 |
|---|---|---|---|---|---|
| OCC line voltage (V) | 5800 | 7000 | 12500 | 13750 | 15000 |
| Line volts at zero p.f | 0 | 1500 | 8500 | 10500 | 12500 |

![[attachments/fig_p62_q3_b.png]]

→ *Exact duplicate of Q.84 above — $\text{VR} = \mathbf{20.21\%}$ (see Q.84).*

#### 183. **(p. 63, Q.7 (a) — 5th Semester Regular Exam 2002 (EEE-321C))** Define the following terminologies in case of a polyphase alternator- (i) Distribution factor, (ii) Pitch factor.

→ *Very similar to Q.10 above — see Q.10.*

#### 184. **(p. 63, Q.7 (c) — 5th Semester Regular Exam 2002 (EEE-321C))** What is voltage regulation of an alternator?
A $500\text{ kVA}$, $1100\text{ V}$, $50\text{ Hz}$, 3-$\varphi$ alternator is Y-connected. The per phase effective armature resistance and reactance are $0.15\ \Omega$ and $1.20\ \Omega$ respectively. Determine the voltage regulation in percent (i) for unity power factor, (ii) for $0.9$ lagging power factor.

- **Voltage Regulation:** → *See Q.83 above.*
- **Given:** $V_\phi = \dfrac{1100}{\sqrt{3}} = 635.09\text{ V}$, $\quad I_A = \dfrac{500\times 10^3}{\sqrt{3}\times 1100} = 262.43\text{ A}$, $\quad Z_S = 0.15 + j 1.20\ \Omega$.
- **(i) Unity PF ($\mathbf{I}_A = 262.43\angle 0^\circ\text{ A}$):**
  $$\mathbf{E}_{\text{ph}} = 635.09 + 262.43(0.15 + j 1.20) = 635.09 + 39.36 + j 314.92 = 674.45 + j 314.92\text{ V}$$
  $$E_{\text{ph}} = \sqrt{674.45^2 + 314.92^2} = 744.35\text{ V} \implies \text{VR} = \frac{744.35 - 635.09}{635.09}\times 100\% = \mathbf{17.20\%}$$
- **(ii) $0.9\text{ PF Lagging}$ ($\theta = -\cos^{-1}0.9 = -25.84^\circ$, $\sin\theta = -0.4359$, $\mathbf{I}_A = 236.19 - j 114.39\text{ A}$):**
  $$\mathbf{E}_{\text{ph}} = 635.09 + (236.19 - j 114.39)(0.15 + j 1.20) = 635.09 + (35.43 + 137.27) + j(283.43 - 17.16) = 807.79 + j 266.27\text{ V}$$
  $$E_{\text{ph}} = \sqrt{807.79^2 + 266.27^2} = 850.54\text{ V} \implies \text{VR} = \frac{850.54 - 635.09}{635.09}\times 100\% = \mathbf{33.92\%}$$

---

### **Class Test Questions (Synchronous Generator)**

> [!abstract]- Core Concepts: Class Test Questions (Synchronous Generator)
> - **Torque & Operating Mode ($\tau_{\text{ind}} = k\,\mathbf{B}_R \times \mathbf{B}_S$ or $k\,\mathbf{B}_R \times \mathbf{B}_{\text{net}}$):**
>   - If $\tau_{\text{ind}}$ is in the **same direction** as $\omega$ ($\mathbf{B}_S$ / $\mathbf{B}_{\text{net}}$ ahead of $\mathbf{B}_R$) $\implies$ **Motor**.
>   - If $\tau_{\text{ind}}$ **opposes** $\omega$ ($\mathbf{B}_R$ ahead of $\mathbf{B}_S$ / $\mathbf{B}_{\text{net}}$) $\implies$ **Generator**.
> - **Capability Curve & Field Current Limit:**
>   - On a $P$-$Q$ plane, constant $|\mathbf{E}_A| = E_{A,\max}$ (fixed by $I_{f,\max}$) traces a circle centered at $(P=0,\, Q = -3 V_\phi^2 / X_S)$ with radius $\dfrac{3 E_{A,\max} V_\phi}{X_S}$.
>   - Its intersection with the armature current limit circle ($S_{\text{rated}} = 3 V_\phi I_{A,\max}$) defines the **rated lagging power factor**.
> - **Salient-Pole Power–Angle Equation:**
>   $$P = \underbrace{\frac{3 E_A V_\phi}{X_d}\sin\delta}_{\text{excitation power}} + \underbrace{\frac{3 V_\phi^2}{2}\left(\frac{1}{X_q} - \frac{1}{X_d}\right)\sin 2\delta}_{\text{reluctance power (independent of } E_A\text{)}}$$

#### 185. **(p. 64, Q.1 — CT#1, EEE: 3107)** **[figure Involved]** For an AC machine having the rotor and stator magnetic fields shown in the figure below, determine the direction of the induced torque, state whether the machine operates as a motor or as a generator, and explain your reasoning.

![[attachments/fig_p64_q1.png]]

- **Direction of Induced Torque:** **Counterclockwise (CCW)** (out of the page by the right-hand rule).
- **Operating Mode:** **Motor**.
- **Reasoning:**
  - Induced torque is given by $\boldsymbol{\tau}_{\text{ind}} = k\,\mathbf{B}_R \times \mathbf{B}_S$.
  - In the diagram, $\mathbf{B}_R$ points straight up (12 o'clock) while $\mathbf{B}_S$ points up-left (ahead of $\mathbf{B}_R$ in the CCW direction).
  - By the right-hand rule, $\mathbf{B}_R \times \mathbf{B}_S$ points out of the page (**CCW**), trying to align $\mathbf{B}_R$ with $\mathbf{B}_S$.
  - Since $\boldsymbol{\tau}_{\text{ind}}$ acts in the **same direction** as the shaft rotation $\omega_{\text{sync}}$ (CCW), the machine converts electrical energy to mechanical energy and operates as a **motor**.

#### 186. **(p. 64, Q.2 — CT#1, EEE: 3107)** A 3-phase, 4-pole, Y-connected synchronous machine has 96 stator slots with a double-layer winding (2 coils/slot), 4 turns per coil, and a coil pitch of $19/24$. The rotor and magnetic field turn at $1500\text{ r/min}$ with a flux per pole of $0.019\text{ Wb}$. Calculate:
a) Slot pitch and coil pitch in mechanical degrees.
b) Slot pitch and coil pitch in electrical degrees.
c) Pitch factor, distribution factor, and winding factor.
d) Terminal voltage of the machine.
e) Effectiveness of this winding in suppressing the 3rd, 5th, 7th, 9th, and 11th harmonics (accounting for both coil pitch and winding distribution).

- **a) Mechanical Degrees:**
  - Slot pitch: $\gamma_m = \dfrac{360^\circ}{96} = \mathbf{3.75^\circ\text{ mech}}$
  - Coil pitch: $\rho_m = \dfrac{19}{24}\times \dfrac{360^\circ}{4} = \mathbf{71.25^\circ\text{ mech}}$
- **b) Electrical Degrees ($\theta_e = \frac{P}{2}\theta_m = 2\theta_m$):**
  - Slot pitch: $\gamma_e = 2 \times 3.75^\circ = \mathbf{7.5^\circ\text{ elec}}$
  - Coil pitch: $\rho_e = 2 \times 71.25^\circ = \mathbf{142.5^\circ\text{ elec}}$
- **c) Winding Factors ($q = \frac{96}{4\times 3} = 8$):**
  - Pitch factor: $K_p = \sin\left(\dfrac{142.5^\circ}{2}\right) = \sin(71.25^\circ) = \mathbf{0.9469}$
  - Distribution factor: $K_d = \dfrac{\sin(8 \times 3.75^\circ)}{8\sin(3.75^\circ)} = \dfrac{\sin(30^\circ)}{8\sin(3.75^\circ)} = \mathbf{0.9556}$
  - Winding factor: $K_w = K_p K_d = 0.9469 \times 0.9556 = \mathbf{0.9049}$
- **d) Terminal Voltage:**
  - $f = \dfrac{4 \times 1500}{120} = 50\text{ Hz}$, $\quad N_{\text{ph}} = \dfrac{96}{3} \times 4 = 128\text{ turns}$ (standard 1 coil/slot double-layer convention):
    $$E_{\text{ph}} = 4.44 \times 50 \times 128 \times 0.019 \times 0.9049 = 488.56\text{ V} \implies V_T = \sqrt{3} E_{\text{ph}} = \mathbf{846.21\text{ V}}$$
    *(Note: If literally 2 coils/slot $\implies N_{\text{ph}} = 256$, then $V_T = \mathbf{1692.42\text{ V}}$.)*
- **e) Harmonic Suppression ($K_{pn} = |\sin(n\rho_e/2)|$, $K_{dn} = \left|\dfrac{\sin(n q \gamma_e/2)}{q\sin(n\gamma_e/2)}\right|$, $K_{wn} = K_{pn} K_{dn}$):**
  - **3rd:** $K_{p3} = 0.5556$, $K_{d3} = 0.6407 \implies K_{w3} = \mathbf{0.3560}$ *(and cancelled in Y line voltage)*
  - **5th:** $K_{p5} = 0.0654$, $K_{d5} = 0.1944 \implies K_{w5} = \mathbf{0.0127}$ *(almost completely suppressed, $\approx 98.7\%$ reduction)*
  - **7th:** $K_{p7} = 0.6593$, $K_{d7} = 0.1413 \implies K_{w7} = \mathbf{0.0932}$ *(strongly suppressed)*
  - **9th:** $K_{p9} = 0.9808$, $K_{d9} = 0.2250 \implies K_{w9} = \mathbf{0.2207}$ *(moderately suppressed, and cancelled in Y line voltage)*
  - **11th:** $K_{p11} = 0.8969$, $K_{d11} = 0.0948 \implies K_{w11} = \mathbf{0.0850}$ *(strongly suppressed)*

#### 187. **(p. 65, Q.1 — CT#2, EEE: 3107)** Explain concisely with a clear vector diagram and relevant equations how the rotor field current limit determines the rated power factor of a synchronous generator.

- **Phasor / Capability Diagram:**
  - From $\mathbf{E}_A = \mathbf{V}_\phi + j X_S \mathbf{I}_A$ ($R_A \approx 0$), multiplying by $\dfrac{3 V_\phi}{X_S}$ converts the voltage phasor diagram into the **$P$-$Q$ capability plane**:
    $$P = \frac{3 E_A V_\phi}{X_S}\sin\delta, \qquad Q = \frac{3 E_A V_\phi}{X_S}\cos\delta - \frac{3 V_\phi^2}{X_S}$$
  - **Armature Heating Limit ($I_{A,\max}$):** Circle centered at $(0, 0)$ with radius $S_{\text{rated}} = 3 V_\phi I_{A,\max}$.
  - **Rotor Field Heating Limit ($I_{f,\max} \implies E_{A,\max}$):** Circle centered at $\left(0, -\dfrac{3 V_\phi^2}{X_S}\right)$ with radius $D_E = \dfrac{3 E_{A,\max} V_\phi}{X_S}$.
- **How Rated PF is Determined:**
  - At lagging power factors (over-excited, $Q > 0$), the **field current limit** is more restrictive than the armature current limit.
  - The **intersection** of the $S_{\text{rated}}$ circle and the $E_{A,\max}$ circle fixes the maximum allowable lagging reactive power $Q_{\text{rated}}$ and active power $P_{\text{rated}}$, thereby defining the **rated lagging power factor**:
    $$\text{PF}_{\text{rated}} = \frac{P_{\text{rated}}}{S_{\text{rated}}}$$

#### 188. **(p. 65, Q.2 — CT#2, EEE: 3107)** A $100\text{-MVA}$, $14.4\text{-kV}$, $0.8\text{-PF}$ lagging, Y-connected synchronous generator ($R_A \approx 0$, $X_S = 2.07\ \Omega$) operates in parallel with a $60\text{-Hz}$, $14.4\text{-kV}$ infinite bus. Find:
a) Rated armature current $I_A$.
b) Rated internal generated voltage $E_A$.
c) New $I_A$ if $E_A$ is reduced by $5\%$.
d) New reactive power $Q$ under condition (c).
e) Phasor diagram illustrating the change in $Q$ and $I_A$ for condition (c).
f) Plot of real power vs. flux $\Phi$ from $0\%$ to $100\%$ of rated flux.
g) Plot of $|I_A|$ vs. $E_A$ as flux varies from $0\%$ to $100\%$ of rated conditions.

- **a) Rated Armature Current:**
  $$I_A = \frac{100\times 10^6}{\sqrt{3}\times 14400} = \mathbf{4009.38\text{ A}} \quad (\text{at } \angle{-36.87^\circ})$$
- **b) Rated Internal Voltage ($V_\phi = \frac{14400}{\sqrt{3}} = 8313.84\text{ V}$, $\mathbf{I}_A = 4009.38\angle{-36.87^\circ} = 3207.50 - j 2405.63\text{ A}$):**
  $$\mathbf{E}_A = 8313.84 + (3207.50 - j 2405.63)(j 2.07) = 8313.84 + 4979.65 + j 6639.53 = 13293.49 + j 6639.53\text{ V/ph}$$
  $$E_A = \sqrt{13293.49^2 + 6639.53^2} = 14859.35\text{ V/ph}, \quad \delta = \tan^{-1}\left(\frac{6639.53}{13293.49}\right) = 26.54^\circ \implies \mathbf{E}_A = \mathbf{14859.35\angle{26.54^\circ}\text{ V/ph}}$$
- **c) New $I_A$ if $E_A$ is Reduced by $5\%$:**
  - $E_{A,\text{new}} = 0.95 \times 14859.35 = 14116.38\text{ V}$.
  - On an infinite bus with constant $P$, $E_A \sin\delta = \text{const} \implies \sin\delta_{\text{new}} = \dfrac{14859.35\sin(26.54^\circ)}{14116.38} = 0.4703 \implies \delta_{\text{new}} = 28.06^\circ$.
  - $\mathbf{E}_{A,\text{new}} = 14116.38(\cos 28.06^\circ + j\sin 28.06^\circ) = 12457.48 + j 6639.53\text{ V/ph}$.
  - $\mathbf{I}_{A,\text{new}} = \dfrac{(12457.48 + j 6639.53) - 8313.84}{j 2.07} = \dfrac{4143.64 + j 6639.53}{j 2.07} = 3207.50 - j 2001.76 = \mathbf{3780.89\angle{-31.97^\circ}\text{ A}}$
- **d) New Reactive Power $Q$:**
  $$Q_{\text{new}} = 3 V_\phi I_{A,\text{new}} \sin(31.97^\circ) = 3(8313.84)(3780.89)(0.5295) = \mathbf{49.93\text{ MVAR (lagging)}}$$
- **e) Phasor Diagram:** As $E_A$ drops by $5\%$, the tip of $\mathbf{E}_A$ moves left along the horizontal constant-$P$ line ($E_A\sin\delta = \text{const}$), $\delta$ increases from $26.54^\circ$ to $28.06^\circ$, and $\mathbf{I}_A$ rotates upward along the vertical constant-$P$ line ($I_A\cos\theta = \text{const}$) from $-36.87^\circ$ to $-31.97^\circ$, reducing $Q$ from $60\text{ MVAR}$ to $49.93\text{ MVAR}$.
- **f) Plot of $P$ vs. $\Phi$ ($0\%$ to $100\%$):** Since $P$ is governed by the prime mover ($80\text{ MW}$), $P$ remains a **flat horizontal line at $80\text{ MW}$** across $\Phi$ (assuming stability limit $E_A > \dfrac{P X_S}{3 V_\phi} = 6640\text{ V}$, i.e., $\Phi > 44.7\%$ of rated flux; below that, the machine loses synchronism).
- **g) Plot of $|I_A|$ vs. $E_A$ (V-curve):** As $E_A$ varies from $44.7\%$ to $100\%$ of rated ($6.64\text{ kV}$ to $14.86\text{ kV}$), $|I_A|$ traces the classic **V-curve**, reaching its minimum ($I_A = I_A\cos\theta = 3207.5\text{ A}$ at unity PF) when $E_A = \sqrt{V_\phi^2 + (I_A X_S)^2} = \sqrt{8313.84^2 + (3207.5 \times 2.07)^2} = \mathbf{10.64\text{ kV}}$ ($71.6\%$ flux), and rising on both sides (leading for $E_A < 10.64\text{ kV}$, lagging for $E_A > 10.64\text{ kV}$).

#### 189. **(p. 66, Q.1 — CT#1, EEE: 3107)** **[figure Involved]** Given the rotor, stator, and net magnetic fields in the AC machine diagram below, find the direction of induced torque, determine whether it acts as a motor or a generator, and explain why.

![[attachments/fig_p66_q1.png]]

- **Direction of Induced Torque:** **Clockwise (CW)** (into the page by the right-hand rule).
- **Operating Mode:** **Generator**.
- **Reasoning:**
  - The rotor rotates **counterclockwise (CCW)** ($\omega$).
  - $\mathbf{B}_R$ is **ahead** of $\mathbf{B}_{\text{net}}$ (and $\mathbf{B}_S$) in the CCW direction of rotation.
  - Thus $\boldsymbol{\tau}_{\text{ind}} = k\,\mathbf{B}_R \times \mathbf{B}_{\text{net}}$ points into the page (**CW**), **opposing** the CCW rotation $\omega$.
  - Because the prime mover must apply mechanical torque against this opposing electromagnetic torque, the machine operates as a **generator**.

#### 190. **(p. 66–67, Q.2 — CT#1, EEE: 3107)** A $13.8\text{-kV}$, Y-connected, $60\text{-Hz}$, 12-pole, 3-phase synchronous generator has 180 stator slots with a double-layer winding, 8 turns per coil, and a coil pitch of 12 slots (phase groups connected in series). Determine:
a) Pitch factor.
b) Distribution factor.
c) Flux per pole needed for a $13.8\text{-kV}$ no-load line terminal voltage.
d) Winding factor.
e) Rotor speed of the machine.

- **Parameters:** Pole pitch $= \dfrac{180}{12} = 15$ slots; $\gamma = \dfrac{180^\circ}{15} = 12^\circ$; $q = \dfrac{180}{12 \times 3} = 5$.
- **a) Pitch Factor:** $K_p = \sin\left(\dfrac{12}{15} \times 90^\circ\right) = \sin(72^\circ) = \mathbf{0.9511}$
- **b) Distribution Factor:** $K_d = \dfrac{\sin(5 \times 6^\circ)}{5\sin(6^\circ)} = \mathbf{0.9567}$
- **d) Winding Factor:** $K_w = K_p K_d = 0.9511 \times 0.9567 = \mathbf{0.9099}$
- **c) Flux per Pole ($\Phi$):**
  - $N_{\text{ph}} = \dfrac{180}{3} \times 8 = 480\text{ turns}$, $\quad E_{\text{ph}} = \dfrac{13800}{\sqrt{3}} = 7967.43\text{ V}$.
  - $\Phi = \dfrac{7967.43}{4.44 \times 60 \times 480 \times 0.9099} = \mathbf{0.06848\text{ Wb}\ (68.48\text{ mWb})}$
- **e) Rotor Speed:** $n_s = \dfrac{120 f}{P} = \dfrac{120 \times 60}{12} = \mathbf{600\text{ rpm}}$

#### 191. **(p. 67, Q.1 — CT#2, EEE: 3107)** With the help of proper phasor diagram show the effect of increasing & decreasing filed current of a synchronous generator connected to an infinite bus.

→ *Very similar to Q.39 above — see answer to Q.39.*

#### 192. **(p. 67–68, Q.2 — CT#2, EEE: 3107)** Two $480\text{-V}$, $250\text{-kVA}$, $60\text{-Hz}$ three-phase synchronous generators operate in parallel supplying a combined load of $300\text{ kW}$ at $0.8\text{ PF}$ lagging. Generator 1 ($0.8\text{-PF-lagging}$, 2-pole) has prime-mover speeds of $3650\text{ r/min}$ at no load and $3570\text{ r/min}$ at full load. Generator 2 ($0.85\text{-PF-lagging}$, 4-pole) has prime-mover speeds of $1800\text{ r/min}$ at no load and $1780\text{ r/min}$ at full load.
a) Calculate the speed droops of generator 1 and generator 2.
b) Find the operating frequency of the power system.
c) Find the power being supplied by each of the generators in this system.
d) What must the generator's operators do to adjust the operating frequency to $60\text{ Hz}$?
e) If the current line voltage is $460\text{ V}$, what must the generator's operators do to correct for the low terminal voltage?

- **a) Speed Droops:**
  - $\text{SD}_1 = \dfrac{3650 - 3570}{3570} \times 100\% = \mathbf{2.24\%}$ $\quad \left(s_{p1} = \mathbf{150.00\text{ kW/Hz}}\right)$
  - $\text{SD}_2 = \dfrac{1800 - 1780}{1780} \times 100\% = \mathbf{1.12\%}$ $\quad \left(s_{p2} = \mathbf{318.75\text{ kW/Hz}}\right)$
- **b) Operating Frequency:** $f_{\text{sys}} = \mathbf{59.6267\text{ Hz}}$ *(from Q.40)*.
- **c) Power Supplied by Each Generator:** $P_1 = \mathbf{181.00\text{ kW}}$, $P_2 = \mathbf{119.00\text{ kW}}$ *(from Q.40)*.
- **d) Adjusting Frequency to $60\text{ Hz}$:** **Increase the governor set points** of both generators (or raise Generator 2's governor set point while adjusting Generator 1's) so $f_{\text{sys}}$ rises from $59.63\text{ Hz}$ to $60.0\text{ Hz}$ without overloading either machine.
- **e) Correcting Low Terminal Voltage ($460\text{ V} \to 480\text{ V}$):** **Increase the field currents ($I_f$)** of both generators equally to boost terminal voltage without upsetting reactive power sharing.

#### 193. **(p. 71, Q.No.1 (Block 1) — CT(3) on EEE-3107)** Derive the equation of power developed in salient-pole synchronous generator and prove that reluctance power is independent of excitation.

- Neglecting $R_A$, from the two-reaction phasor diagram:
  $$I_d = \frac{E_A - V_\phi\cos\delta}{X_d}, \qquad I_q = \frac{V_\phi\sin\delta}{X_q}$$
- Three-phase active power developed:
  $$P = 3 V_\phi (I_q \cos\delta + I_d \sin\delta)$$
- Substituting $I_d$ and $I_q$, and using $\sin\delta\cos\delta = \frac{1}{2}\sin 2\delta$:
  $$P = 3 V_\phi \left[ \frac{V_\phi\sin\delta\cos\delta}{X_q} + \frac{E_A\sin\delta - V_\phi\sin\delta\cos\delta}{X_d} \right] = 3 V_\phi \left[ \frac{E_A}{X_d}\sin\delta + V_\phi\left(\frac{1}{X_q} - \frac{1}{X_d}\right)\sin\delta\cos\delta \right]$$
  $$P = \mathbf{\frac{3 E_A V_\phi}{X_d}\sin\delta + \frac{3 V_\phi^2}{2}\left(\frac{1}{X_q} - \frac{1}{X_d}\right)\sin 2\delta}$$
- **Proof:** The second term $\dfrac{3 V_\phi^2}{2}\left(\dfrac{1}{X_q} - \dfrac{1}{X_d}\right)\sin 2\delta$ is the **reluctance power**; it depends only on $V_\phi, X_d, X_q$, and $\delta$, and **does not contain $E_A$**—hence it is completely **independent of field excitation**.

#### 194. **(p. 71, Q.No.2 (Block 1) — CT(3) on EEE-3107)** Explain the condition for paralleling alternators with infinite bus-bars.

→ *Very similar to Q.41 above — see Q.41.*

#### 195. **(p. 71, Q.No.3 (Block 1) — CT(3) on EEE-3107)** A $36\text{ MVA}$, $21\text{ kVB}$, $1800\text{ rpm}$ alternator has a armature resistance of $6\text{ ohms}$ and synchronous reactance of $5\text{ ohms}$. If the line to neural exciting voltage is $12\text{ kV}$ and line to line system voltage is $17.3\text{ kV}$, then calculate (i) the power which the machine delivers when torque angle is $45^\circ$, and (ii) the peak power which the machine can deliver before it falls out of step.

- **Given:** $E_{\text{ph}} = 12000\text{ V}$, $\quad V_\phi = \dfrac{17300}{\sqrt{3}} = 9988.16\text{ V}$, $\quad Z_S = \sqrt{6^2 + 5^2} = 7.8102\ \Omega$, $\quad \theta_z = \tan^{-1}(5/6) = 39.81^\circ$ ($\mathbf{Z}_S = 7.8102\angle{39.81^\circ}\ \Omega$).
- **Formula (with $R_A \ne 0$):**
  $$P = 3 \left[ \frac{E_{\text{ph}} V_\phi}{Z_S}\cos(\theta_z - \delta) - \frac{V_\phi^2}{Z_S}\cos\theta_z \right]$$
- **(i) Power at $\delta = 45^\circ$:**
  $$P = 3\left[ \frac{12000 \times 9988.16}{7.8102}\cos(39.81^\circ - 45^\circ) - \frac{9988.16^2}{7.8102}\cos(39.81^\circ) \right] = \mathbf{16.41\text{ MW}}$$
- **(ii) Peak Power (at $\delta = \theta_z = 39.81^\circ$):**
  $$P_{\max} = 3\left[ \frac{12000 \times 9988.16}{7.8102} - \frac{9988.16^2}{7.8102}\cos(39.81^\circ) \right] = \mathbf{16.60\text{ MW}}$$

#### 196. **(p. 71, Q.No.3 (Block 3) — CT(2) on EEE-3107)** What are the advantages of static armature winding of an alternator?

→ *Very similar to Q.8 above — see Q.8.*

#### 197. **(p. 71, Q.No.4 (Block 3) — CT(2) on EEE-3107)** What will happen when a capacitive load is connected to the load of an alternator?

- Armature current $\mathbf{I}_A$ **leads** $\mathbf{V}_\phi$.
- Armature reaction is **magnetizing** (aids the main rotor field flux).
- Consequently, the terminal voltage **rises** (often exceeding no-load voltage $E_A$, producing **negative voltage regulation**).

#### 198. **(p. 72, Q1 (Slip 1) — CT-2, EEE-2205)** What is the armature reaction in the alternator? Mention its effects on the alternator.

→ *Very similar to Q.15 and Q.21 above — see Q.15 and Q.21.*

#### 199. **(p. 72, Q2 (Slip 1) — CT-2, EEE-2205)** An alternator produces short-circuit armature current of $200\text{ A}$ and open-circuit generated e.m.f. of $50\text{ V}$. Find the synchronous impedance and reactance if the armature resistance is $0.1\ \Omega$. To what induced voltage must the alternator be excited if it is to deliver a load of $100\text{ A}$ at p.f. of $0.8$ lagging with a terminal voltage of $200\text{ V}$. Draw the phasor diagram.

- **Synchronous Impedance & Reactance:**
  $$Z_S = \frac{50}{200} = \mathbf{0.25\ \Omega}, \qquad X_S = \sqrt{0.25^2 - 0.1^2} = \mathbf{0.2291\ \Omega}$$
- **Required Induced Voltage ($V = 200\text{ V}$, $\mathbf{I} = 100\angle{-36.87^\circ} = 80 - j 60\text{ A}$):**
  $$\mathbf{E}_A = 200 + (80 - j 60)(0.1 + j 0.2291) = 200 + (8.00 + 13.75) + j(18.33 - 6.00) = 221.75 + j 12.33\text{ V}$$
  $$E_A = \sqrt{221.75^2 + 12.33^2} = 222.09\text{ V}, \qquad \delta = \tan^{-1}\left(\frac{12.33}{221.75}\right) = 3.18^\circ \implies \mathbf{E}_A = \mathbf{222.09\angle{3.18^\circ}\text{ V}}$$
- **Phasor Diagram:** $\mathbf{V}$ at $0^\circ$, $\mathbf{I}$ lagging by $36.87^\circ$, $\mathbf{I}R_A = 10\text{ V}$ parallel to $\mathbf{I}$, $j\mathbf{I}X_S = 22.91\text{ V}$ at $+90^\circ$ to $\mathbf{I}$, closing to $\mathbf{E}_A = 222.09\text{ V}$ at $+3.18^\circ$.

#### 200. **(p. 72, Q1 (Slip 3) — CT-1, EEE-2205)** Define short-pitch or chorded winding. What are the advantages and disadvantages of it?

→ *Very similar to Q.108 above — see Q.108.*

#### 201. **(p. 72, Q2 (Slip 3) — CT-1, EEE-2205)** A 3-phase, 16-pole alternator has a star-connected winding with 144 slots. There are 4 conductors per slot connected in two layers, and the conductors of each phase are connected in series. If the speed of the alternator is $375\text{ r.p.m.}$, calculate the induced phase and line e.m.f. Resultant flux in the air gap is $0.05\text{ Wb}$ per pole sinusoidally distributed. Assume the coil span as $150^\circ$ electrical.

→ *Same as Q.76 above (plus line EMF).*
- **Induced Phase EMF:** $E_{\text{ph}} = \mathbf{987.91\text{ V}}$ *(from Q.76)*.
- **Induced Line EMF:** $E_L = \sqrt{3} \times 987.91 = \mathbf{1711.11\text{ V}}$.

#### 202. **(p. 73, Q1 (Slip 5) — CT-1, EEE-2205)** What are the advantages of stationary armature of an alternator?

→ *Very similar to Q.8 above — see Q.8.*
