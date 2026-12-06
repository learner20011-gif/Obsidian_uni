# EEE 3117 — Noise, Fading, Interference and Correlation (QnA)

**Syllabus:** Effects of noise, Fading, Interference and correlation on the transmission media, Noise: Sources of noise, Characteristics of various types of noise, Signal-to-noise ratio, Noise figure, Fading: Types of fading, Measures of fading channels, Interference: Types of interference and their mitigation techniques, Correlation: Types of correlation and their mitigation technologies.

> **Questions:** [[Q Noise, Fading, Interference and Correlation]]

---

### **Noise Sources, Noise Types, SNR & Noise Figure**

> [!abstract]- Core Concepts: Noise, SNR & Noise Figure
> - **Thermal (Johnson-Nyquist) Noise:** $\overline{V_n^2} = 4kTB R$ (where $k = 1.38 \times 10^{-23}\text{ J/K}$).
>   - Series resistors: $R_{\text{eq}} = R_1 + R_2$. Parallel resistors: $R_{\text{eq}} = \frac{R_1 R_2}{R_1 + R_2}$.
>   - Parallel $RLC$ tank noise: $V_{n,\text{rms}} = \sqrt{kT/C}$ (with noise BW $B_n = \frac{\pi}{2}\frac{f_0}{Q}$).
> - **Cascaded Stages (Equivalent Input Noise Resistance):** $R_{\text{eq}} = R_{\text{eq}1} + \frac{R_{\text{eq}2}}{A_{v1}^2} + \frac{R_{\text{eq}3}}{A_{v1}^2 A_{v2}^2} + \dots$ (including interstage $R_{o1} \parallel R_{i2}$ if specified).
> - **SNR & Noise Figure:** $\text{SNR} = \frac{P_s}{P_n}$; $F = \frac{\text{SNR}_{\text{in}}}{\text{SNR}_{\text{out}}} = 1 + \frac{R_{\text{eq}}}{R_a} = 1 + \frac{T_e}{T_0}$; $\text{NF (dB)} = 10\log_{10}(F)$.
> - **Equivalent Noise Temperature:** $T_e = (F - 1)T_0$ (standard $T_0 = 290\text{ K}$ or $300\text{ K}$).

#### 1. **(p. 3, Q.4 (a) — Topic-Wise PYQ, Series 21)** **[figure Involved]** Obtain the noise voltage for the following network.

   ![[attachments/fig_p03_q_4_a.png]]

- Each resistor $R_1, R_2$ has an independent thermal noise source $\overline{V_{n1}^2} = 4kTBR_1$ and $\overline{V_{n2}^2} = 4kTBR_2$.
- Using superposition (shorting one source at a time):
  - Contribution of $V_{n1}$ across output: $V_{o1} = V_{n1}\frac{R_2}{R_1 + R_2} \implies \overline{V_{o1}^2} = 4kTBR_1\left(\frac{R_2}{R_1 + R_2}\right)^2$.
  - Contribution of $V_{n2}$ across output: $V_{o2} = V_{n2}\frac{R_1}{R_1 + R_2} \implies \overline{V_{o2}^2} = 4kTBR_2\left(\frac{R_1}{R_1 + R_2}\right)^2$.
- Since the noise sources are uncorrelated, total mean-square noise voltage is:
  $$\overline{V_n^2} = \overline{V_{o1}^2} + \overline{V_{o2}^2} = 4kTB\frac{R_1 R_2^2 + R_2 R_1^2}{(R_1 + R_2)^2} = 4kTB\frac{R_1 R_2(R_2 + R_1)}{(R_1 + R_2)^2} = 4kTB\left(\frac{R_1 R_2}{R_1 + R_2}\right)$$
- **RMS Noise Voltage:**
  $$V_n = \sqrt{4kTB\left(\frac{R_1 R_2}{R_1 + R_2}\right)}$$

#### 2. **(p. 3, Q.6 (a) — Topic-Wise PYQ, Series 21)** **[figure Involved]** Observe the circuit in the following figure and find out the amount of noise generated at the input of the amplifier.

   ![[attachments/fig_p04_q_6_a.png]]

- **Ideal Case (Lossless $L$ and $C$):**
  - Purely reactive components ($L$ and $C$) have **zero resistive loss** ($R = 0$) and dissipate no real power. Therefore, an ideal $LC$ tank generates **zero thermal noise** ($V_n = 0\text{ V}$) at the amplifier input.
- **Practical Case (Lossy $LC$ tank with coil resistance):**
  - A practical inductor has series resistance $R_s$, giving a parallel resonant impedance $R_p = Q\omega_0 L = \frac{Q}{\omega_0 C}$.
  - With noise bandwidth $B_n = \frac{\pi}{2}\frac{f_0}{Q}$ and $R_p = \frac{Q}{2\pi f_0 C}$, the RMS noise voltage at the amplifier input is:
    $$V_n = \sqrt{4kT B_n R_p} = \sqrt{4kT\left(\frac{\pi}{2}\frac{f_0}{Q}\right)\left(\frac{Q}{2\pi f_0 C}\right)} = \sqrt{\frac{kT}{C}}$$

#### 3. **(p. 4, (b) — Topic-Wise PYQ, Series 21)** You are assigned to design a two stage amplifier which operates over a bandwidth of $20\text{ kHz}$ at a temperature of $300\text{K}$. The two stages have respectively output resistor of $30\text{ k}\Omega$ and $320\text{ k}\Omega$, voltage gain of $12$ and $20$, input resistance of $500\ \Omega$ and $120\text{ k}\Omega$, and the equivalent noise resistance of $3000\ \Omega$ and $9\text{ k}\Omega$. For this two stage amplifier determine: (i) equivalent noise resistance and (ii) equivalent noise voltage.
- **Given:** $B = 20\text{ kHz}$, $T = 300\text{ K}$, $A_{v1} = 12$, $R_{o1} = 30\text{ k}\Omega$, $R_{i2} = 120\text{ k}\Omega$, $R_{eq1} = 3000\ \Omega$, $R_{eq2} = 9000\ \Omega$.
- **(i) Equivalent Noise Resistance ($R_{eq}$):**
  - Interstage parallel resistance: $R_{\text{int}} = R_{o1} \parallel R_{i2} = \frac{30 \times 120}{30 + 120} = 24\text{ k}\Omega = 24000\ \Omega$.
  - Total equivalent input noise resistance:
    $$R_{eq} = R_{eq1} + \frac{R_{\text{int}} + R_{eq2}}{A_{v1}^2} = 3000 + \frac{24000 + 9000}{12^2} = 3000 + 229.17 = \mathbf{3229.17\ \Omega}$$
    *(Note: Neglecting interstage loading gives $R_{eq} = 3000 + \frac{9000}{144} = 3062.5\ \Omega$.)*
- **(ii) Equivalent Noise Voltage ($V_n$):**
  $$V_n = \sqrt{4kTB R_{eq}} = \sqrt{4 \times 1.38 \times 10^{-23} \times 300 \times 20000 \times 3229.17} = \sqrt{1.0695 \times 10^{-12}} \approx \mathbf{1.034\ \mu\text{V}}$$

#### 4. **(p. 4, (b) — Topic-Wise PYQ, Series 18)** Explain the different types of noise involved in communication system.
- **External Noise** (originates outside the receiver):
  1. **Atmospheric Noise:** Caused by lightning discharges; dominant at LF/MF/HF ($<30\text{ MHz}$).
  2. **Extraterrestrial Noise:** Solar noise (sun) and cosmic/galactic noise (stars/Milky Way) in VHF/UHF.
  3. **Man-made (Industrial) Noise:** Impulse noise from ignition systems, electric motors, switching gear, and power lines.
- **Internal Noise** (generated within receiver components):
  1. **Thermal (Johnson) Noise:** Random thermal agitation of electrons in resistors/conductors; white noise ($\overline{V_n^2} = 4kTBR$).
  2. **Shot Noise:** Random arrival of discrete charge carriers across potential barriers (diodes, BJTs); $\overline{I_n^2} = 2qI_{dc}B$.
  3. **Flicker ($1/f$) Noise:** Low-frequency noise in semiconductors due to surface/crystal defects; power $\propto 1/f$.
  4. **Partition Noise:** Random division of current between collector and base in multi-electrode devices.
  5. **Transit-Time Noise:** Occurs at very high frequencies when carrier transit time approaches the signal period.

#### 5. **(p. 4, (c) — Topic-Wise PYQ, Series 17)** Calculate the noise voltage at the input of a television RF amplifier, using a device that has a $200\ \Omega$ equivalent noise resistance and $350\ \Omega$ parallel resistor with equivalent noise resistance. The bandwidth of the amplifier is $6.2\text{ MHz}$ and temperature is $18^{\circ}\text{C}$.
- **Given:** $R_{eq} = 200\ \Omega$, $R_p = 350\ \Omega$ (in parallel), $B = 6.2\text{ MHz}$, $T = 18 + 273 = 291\text{ K}$.
- **Effective resistance:**
  $$R_{\text{eff}} = R_{eq} \parallel R_p = \frac{200 \times 350}{200 + 350} = 127.27\ \Omega$$
- **Noise voltage:**
  $$V_n = \sqrt{4kTB R_{\text{eff}}} = \sqrt{4 \times 1.38 \times 10^{-23} \times 291 \times 6.2 \times 10^6 \times 127.27} = \sqrt{1.2675 \times 10^{-11}} \approx \mathbf{3.56\ \mu\text{V}}$$
  *(Note: If $R_{eq} = 200\ \Omega$ is treated as in series with $R_i = 350\ \Omega$, $R_{\text{total}} = 550\ \Omega \implies V_n \approx 7.40\ \mu\text{V}$.)*

#### 6. **(p. 4, Q.7. (a) — Topic-Wise PYQ, Series 15)** Name the different sources of random noise and impulse noise external to a receiver. How can these noises be avoided or at least minimized?
- **External Sources:**
  - **Random Noise:** Atmospheric noise (distant lightning), Solar noise, Cosmic/Galactic noise.
  - **Impulse Noise:** Man-made sources—automobile ignitions, AC/DC motors, fluorescent lights, power-line arcs, switching relays.
- **Minimization Techniques:**
  1. **Use higher carrier frequencies** (VHF/UHF/microwave) where atmospheric and man-made noise drop sharply.
  2. **Directional antennas** aimed away from noise sources (e.g., urban areas or the sun).
  3. **Shielding, grounding & filtering** (RF chokes, bypass capacitors, twisted/coaxial cables).
  4. **Noise limiters / blankers** in the receiver to clip high-amplitude impulse spikes.

#### 7. **(p. 4, (b) — Topic-Wise PYQ, Series 15)** Explain the reasons for the following noises in a transistor: (i) flicker noise, (ii) transistor thermal noise, and (iii) partition noise.
- **(i) Flicker Noise ($1/f$ noise):** Caused by random trapping and release of charge carriers at semiconductor surface states and crystal lattice defects, as well as fluctuations in carrier mobility. Dominant below a few kHz.
- **(ii) Transistor Thermal Noise:** Caused by random thermal motion of charge carriers in the resistive regions of the transistor—primarily the **base spreading resistance ($r_{bb'}$)** and collector/emitter bulk resistances.
- **(iii) Partition Noise:** Caused by the random fluctuation in how emitter current divides (partitions) between the **base** and **collector** terminals as carriers cross the base region.

#### 8. **(p. 4, (c) — Topic-Wise PYQ, Series 15)** Define the signal-to-noise ratio (SNR) and noise figure (NF) of a receiver.
- **Signal-to-Noise Ratio (SNR):** The ratio of average signal power to average noise power at a given point in the system:
  $$\text{SNR} = \frac{P_{\text{signal}}}{P_{\text{noise}}}, \qquad \text{SNR}_{\text{dB}} = 10\log_{10}\left(\frac{P_s}{P_n}\right)$$
- **Noise Figure (NF):** A figure of merit measuring how much a receiver degrades the SNR from input to output:
  $$F = \frac{\text{SNR}_{\text{in}}}{\text{SNR}_{\text{out}}} \ge 1, \qquad \text{NF (dB)} = 10\log_{10}(F)$$
  *(An ideal noiseless receiver has $F = 1$ or $\text{NF} = 0\text{ dB}$.)*

#### 9. **(p. 4, (d) — Topic-Wise PYQ, Series 15)** A receiver having equivalent input noise resistance of $1000\ \Omega$ (neglecting input resistance $R_i$) is connected to an antenna of resistance $50\ \Omega$. The ambient temperature $T_0 = 300^{\circ}\text{K}$. Compute the noise figure, $F$ (in dB) and the equivalent noise temperature of the receiver.
- **Given:** $R_{eq} = 1000\ \Omega$, $R_a = 50\ \Omega$, $T_0 = 300\text{ K}$.
- **Noise Figure:**
  $$F = 1 + \frac{R_{eq}}{R_a} = 1 + \frac{1000}{50} = 21$$
  $$\text{NF (dB)} = 10\log_{10}(21) \approx \mathbf{13.22\text{ dB}}$$
- **Equivalent Noise Temperature:**
  $$T_e = (F - 1)T_0 = (21 - 1) \times 300 = \mathbf{6000\text{ K}}$$

#### 10. **(p. 8, Q.1 — CT-02, Sec A (Selim Sir))** Prove $\overline{V_n^2} = 4kTB\left(\frac{R_1 R_2}{R_1 + R_2}\right)$
→ *Identical to Q.1 above — see derivation in Q.1.*

#### 11. **(p. 9, Question 1 — CT-02, Sec B (Selim Sir))** Calculate the Noise voltage at the input of television RF amplifier using a device that has a $300\text{ ohm}$ equivalent noise resistance and $250\ \Omega$ input resistor parallel with $200\ \Omega$ resistor. The BW of amplifier is $5\text{ MHz}$ and temperature is $17^{\circ}\text{C}$.
- **Given:** $R_{eq} = 300\ \Omega$, $R_{\text{in}} = 250 \parallel 200 = \frac{250 \times 200}{450} = 111.11\ \Omega$, $B = 5\text{ MHz}$, $T = 17 + 273 = 290\text{ K}$.
- **Total equivalent resistance:** $R_{\text{total}} = R_{eq} + R_{\text{in}} = 300 + 111.11 = 411.11\ \Omega$.
- **Noise voltage:**
  $$V_n = \sqrt{4kTB R_{\text{total}}} = \sqrt{4 \times 1.38 \times 10^{-23} \times 290 \times 5 \times 10^6 \times 411.11} = \sqrt{3.2905 \times 10^{-11}} \approx \mathbf{5.74\ \mu\text{V}}$$

#### 12. **(p. 11, 01 — CT-03, 22 Series, Sec C (Sarwar Sir))** Draw the circuit diagram of a two-stage amplifier connected in cascade and find out the equivalent noise resistance of that system.
- **Circuit Diagram:**
  ```
  [Vi] -> [Stage 1: Gain A1, Req1] -> (Ro1 || Ri2) -> [Stage 2: Gain A2, Req2] -> [Vo]
  ```
- **Derivation:**
  - Total mean-square noise at input of Stage 1: $\overline{V_{n1}^2} = 4kTB R_{eq1}$.
  - Noise at input of Stage 2 (including interstage $R_{\text{int}} = R_{o1} \parallel R_{i2}$): $\overline{V_{n2}^2} = 4kTB(R_{\text{int}} + R_{eq2})$.
  - Referring Stage 2 noise back to the input of Stage 1 divides its power by $A_1^2$:
    $$\overline{V_{n,\text{total}}^2} = 4kTB\left(R_{eq1} + \frac{R_{\text{int}} + R_{eq2}}{A_1^2}\right) \implies R_{eq} = R_{eq1} + \frac{(R_{o1} \parallel R_{i2}) + R_{eq2}}{A_1^2}$$

#### 13. **(p. 11, 02 — CT-03, 22 Series, Sec C (Sarwar Sir))** A parallel tuned circuit is made to resonate at a frequency of $100\text{ MHz}$. The parallel tuned circuit uses a coil having quality factor $Q$ of $10$ and capacitance of $10\text{ pF}$. The temperature of the circuit is maintained at $17^{\circ}\text{C}$. Determine the output voltage across the circuit measured by a wideband voltmeter.
- **Given:** $f_0 = 100\text{ MHz}$, $Q = 10$, $C = 10\text{ pF} = 10^{-11}\text{ F}$, $T = 17 + 273 = 290\text{ K}$.
- **Dynamic parallel resistance:**
  $$R_p = \frac{Q}{2\pi f_0 C} = \frac{10}{2\pi \times 10^8 \times 10^{-11}} \approx 1591.55\ \Omega$$
- **Effective noise bandwidth:**
  $$B_n = \frac{\pi}{2}\frac{f_0}{Q} = \frac{\pi}{2} \times \frac{100\text{ MHz}}{10} \approx 15.71\text{ MHz}$$
- **Output RMS noise voltage:**
  $$V_n = \sqrt{4kT B_n R_p} = \sqrt{4kT\left(\frac{\pi}{2}\frac{f_0}{Q}\right)\left(\frac{Q}{2\pi f_0 C}\right)} = \sqrt{\frac{kT}{C}} = \sqrt{\frac{1.38 \times 10^{-23} \times 290}{10^{-11}}} = \sqrt{4.002 \times 10^{-10}} \approx \mathbf{20.0\ \mu\text{V}}$$

#### 14. **(p. 11, Q.1. — CT-3, Sec A)** The front end of a TV receiver, having a bandwidth of $7\text{ MHz}$ and operating at a temperature of $27^{\circ}\text{C}$, consists of an amplifier having a gain of $15$ followed by a mixer whose gain is $20$. The amplifier has a $300\text{-ohm}$ input resistance and a shot noise equivalent resistance of $500\text{ ohm}$; for the converter these values are $2.2$ and $13.5\text{ k-ohm}$; respectively, and the mixer load resistance is $470\text{ k-ohm}$. Calculate $R_{eq}$ for this TV receiver.
- **Given:** $A_1 = 15$, $R_{eq1} = 500\ \Omega$, $R_{i2} = 2.2\text{ k}\Omega = 2200\ \Omega$, $R_{eq2} = 13.5\text{ k}\Omega = 13500\ \Omega$.
- **Equivalent Noise Resistance ($R_{eq}$):**
  $$R_{eq} = R_{eq1} + \frac{R_{eq2}}{A_1^2} = 500 + \frac{13500}{15^2} = 500 + \frac{13500}{225} = 500 + 60 = \mathbf{560\ \Omega}$$
  *(Note: If mixer input resistance $R_{i2} = 2.2\text{ k}\Omega$ is included in the interstage term, $R_{eq} = 500 + \frac{2200 + 13500}{225} = 569.78\ \Omega$.)*

#### 15. **(p. 11, Q.2. — CT-3, Sec A)** Suppose you are designing an AM transmitter and receiver module at RUET laboratory using transistor amplifier in a rainy day with thunderstorm happening outside. You are using practical resistor as load. List and explain the noises which will arise during this design procedure.
- **External Noises:**
  1. **Atmospheric Noise:** Electromagnetic impulses from the outside **thunderstorm/lightning** picked up by the antenna (very strong in AM bands).
  2. **Man-made Noise:** Switching/motor noise from lab equipment and power lines.
- **Internal Noises:**
  3. **Thermal Noise:** Generated by the **practical load resistor** and transistor base resistance ($r_{bb'}$).
  4. **Shot Noise:** Random carrier flow across the transistor's emitter-base and collector-base junctions.
  5. **Partition Noise:** Random division of emitter current between base and collector in the BJT.
  6. **Flicker ($1/f$) Noise:** Low-frequency noise from semiconductor surface imperfections.

#### 16. **(p. 14, Q.5 (a) — Odd Semester Exam 2023 (20 Series))** Derive the expression for the rms noise voltage due to several sources in parallel.
*(Exact duplicate also on: p. 4, Q.5 (a) (Topic-Wise PYQ, Series 20))*
→ *Very similar to Q.1 above — generalize to $N$ parallel resistors $R_1, R_2, \dots, R_N$ where $R_{\text{eq}} = \left(\sum_{i=1}^N \frac{1}{R_i}\right)^{-1}$, giving $V_n = \sqrt{4kTB R_{\text{eq}}}$.*

#### 17. **(p. 14, Q.5 (b) — Odd Semester Exam 2023 (20 Series))** Make a relationship between SNR and noise figure of a receiver.
*(Exact duplicate also on: p. 4, (b) (Topic-Wise PYQ, Series 20))*
- Noise figure $F$ is defined as the ratio of input SNR to output SNR:
  $$F = \frac{\text{SNR}_{\text{in}}}{\text{SNR}_{\text{out}}} = \frac{S_i / N_i}{S_o / N_o}$$
- In decibels:
  $$\text{NF (dB)} = 10\log_{10}(F) = 10\log_{10}\left(\frac{\text{SNR}_{\text{in}}}{\text{SNR}_{\text{out}}}\right) = 10\log_{10}(\text{SNR}_{\text{in}}) - 10\log_{10}(\text{SNR}_{\text{out}}) = \text{SNR}_{\text{in (dB)}} - \text{SNR}_{\text{out (dB)}}$$
- Thus, $\text{SNR}_{\text{out (dB)}} = \text{SNR}_{\text{in (dB)}} - \text{NF (dB)}$; a higher noise figure directly reduces the output SNR.

#### 18. **(p. 15, Q.5 (c) — Odd Semester Exam 2023 (20 Series))** Calculate the noise temperature of a receiver connected to an antenna whose resistance is $60\ \Omega$, and equivalent noise resistance is $30\ \Omega$.
*(Exact duplicate also on: p. 4, (c) (Topic-Wise PYQ, Series 20))*
- **Given:** $R_a = 60\ \Omega$, $R_{eq} = 30\ \Omega$. Assume standard ambient temperature $T_0 = 290\text{ K}$.
- **Noise Figure:**
  $$F = 1 + \frac{R_{eq}}{R_a} = 1 + \frac{30}{60} = 1.5$$
- **Equivalent Noise Temperature:**
  $$T_e = (F - 1)T_0 = (1.5 - 1) \times 290 = \mathbf{145\text{ K}}$$
  *(Note: If $T_0 = 300\text{ K}$ is assumed, $T_e = 150\text{ K}$.)*

---

### **Fading Types & Measures of Fading Channels**

> [!abstract]- Core Concepts: Fading Channels
> - **Fading:** Rapid fluctuation of received signal amplitude/phase over time or frequency due to multipath propagation and Doppler shift.
> - **Time-Domain Fading (Doppler Spread $B_D$ vs. Signal Rate / Coherence Time $T_c$):**
>   - **Slow Fading:** $T_s \ll T_c$ (channel stays constant over a symbol period).
>   - **Fast Fading:** $T_s > T_c$ (channel changes within a symbol period).
> - **Frequency-Domain Fading (Delay Spread $\sigma_\tau$ vs. Signal BW $B_s$ / Coherence BW $B_c$):**
>   - **Frequency-Flat Fading:** $B_s \ll B_c$ (all frequency components experience same gain/phase; no ISI).
>   - **Frequency-Selective Fading:** $B_s > B_c$ (different frequencies fade differently; causes ISI).

#### 19. **(p. 6, (c) — Topic-Wise PYQ, Series 21)** Briefly explain the fading effect for the following channel with constant gain and phase shift.
- A channel with **constant gain ($\alpha$) and linear phase shift** over the signal bandwidth behaves as a **frequency-flat, slow-fading (or AWGN-like) channel**:
  - **No frequency distortion / No ISI:** Because the gain is constant across all frequencies in the signal's bandwidth ($B_s \ll B_c$), the pulse shape is preserved.
  - **Attenuation only:** The received signal is simply scaled by $\alpha$ and delayed/phase-shifted, i.e., $y(t) = \alpha e^{j\theta} x(t) + n(t)$.
  - **Slow fading:** If $\alpha$ and $\theta$ remain constant over multiple symbol periods ($T_s \ll T_c$), the receiver can easily estimate and compensate for them using pilot symbols.

#### 20. **(p. 10, 1. — CT-03, Sec B (Selim Sir))** What is frequency flat fading?
- **Frequency-flat fading** occurs when the wireless channel has a **constant gain and linear phase** over a bandwidth larger than the transmitted signal bandwidth ($B_s \ll B_c$, or symbol duration $T_s \gg \sigma_\tau$).
- All spectral components of the signal undergo the **same attenuation and phase shift**, so there is no intersymbol interference (ISI), though overall signal strength fluctuates over time.

#### 21. **(p. 15, Q.6 (b) — Odd Semester Exam 2023 (20 Series))** Briefly describe the slow fading, fast fading, and frequency flat fading with proper diagrams.
*(Exact duplicate also on: p. 6, (b) (Topic-Wise PYQ, Series 20))*
- **1. Slow Fading:**
  - Coherence time $T_c \gg T_s$ (Doppler spread $B_D \ll B_s$). Channel impulse response changes much slower than the symbol duration; caused by slow shadowing/movement.
- **2. Fast Fading:**
  - Coherence time $T_c < T_s$ (Doppler spread $B_D > B_s$). Channel changes rapidly within a single symbol period due to high user velocity; causes signal distortion.
- **3. Frequency-Flat Fading:**
  - Coherence bandwidth $B_c \gg B_s$ (delay spread $\sigma_\tau \ll T_s$). Channel frequency response $|H(f)|$ is flat across the entire signal spectrum.
- **Diagrams:**
  ```
  Slow Fading (Ts << Tc):          Fast Fading (Ts > Tc):           Flat Fading (Bs << Bc):
  |h(t)|                           |h(t)|                           |H(f)|
    |  /\__/\   (slow envelope)      | /\/\/\  (rapid swings)         |  ___________  |H(f)| flat
    | /      \                       |/      \                        | |  Signal   |
    +-------------> t                +-------------> t                +--+---------+--+--> f
       |Ts|                             |  Ts  |                         <-- Bs -->
  ```

---

### **Interference, Correlation & Mitigation Techniques**

> [!abstract]- Core Concepts: Interference & Correlation
> - **Interference:** Unwanted signals from other transmitters/channels disrupting desired reception (e.g., **Co-Channel Interference (CCI)**, **Adjacent Channel Interference (ACI)**, **Intersymbol Interference (ISI)**).
> - **Mitigation of Interference:** Frequency reuse planning, guard bands, directional antennas/beamforming, equalization, spread spectrum (CDMA/FHSS).
> - **Correlation:** Statistical similarity between two signals or channels.
>   - **Spatial/Antenna Correlation:** Occurs when antennas are spaced too closely ($<\lambda/2$), reducing diversity gain.
>   - **Negative Correlation ($\rho < 0$):** As one channel fades (drops), the other tends to strengthen (ideal for diversity combining!).

#### 22. **(p. 6, Q.8(a) — Topic-Wise PYQ, Series 21)** Suppose two mobile users are under the same base station and both are transmitting signal simultaneously to each other. Now find out the expression of the received signal for each other.
- Let User 1 transmit $x_1(t)$ with power $P_1$ over channel $h_1$, and User 2 transmit $x_2(t)$ with power $P_2$ over channel $h_2$ (with AWGN $n(t)$).
- **At the Base Station (or if receiving simultaneously in shared medium):**
  - If communicating **via the Base Station (BS)**, the BS receives the superposition:
    $$y_{\text{BS}}(t) = h_1 \sqrt{P_1}\, x_1(t) + h_2 \sqrt{P_2}\, x_2(t) + n(t)$$
  - **At User 1's receiver** (receiving User 2's signal with self-interference/echo $h_{11}x_1$ if full-duplex, or direct link $h_{21}$ + noise):
    $$y_1(t) = h_{21}\sqrt{P_2}\,x_2(t) + h_{11}\sqrt{P_1}\,x_1(t) + n_1(t)$$
  - **At User 2's receiver:**
    $$y_2(t) = h_{12}\sqrt{P_1}\,x_1(t) + h_{22}\sqrt{P_2}\,x_2(t) + n_2(t)$$

#### 23. **(p. 8, Q.1 — CT-04, Sec A (Selim Sir))** Multiple neg correlation
- *(Topic Note: Negative Correlation across Multiple Channels/Antennas)*
- **Concept:** In a multi-branch diversity system, **negative correlation** ($\rho_{ij} < 0$) between channel gains $h_i$ and $h_j$ means that when one branch experiences a deep fade, another branch is statistically likely to have a high gain.
- **Benefit:** Negative correlation provides **even better diversity gain** than uncorrelated ($\rho = 0$) channels, dramatically lowering outage probability and BER.
- **Constraint:** For $M$ identically distributed branches, the minimum possible uniform pairwise correlation is $\rho_{\min} = -\frac{1}{M - 1}$ (e.g., $-1$ for $M=2$, $-0.5$ for $M=3$).

#### 24. **(p. 15, Q.6 (a) — Odd Semester Exam 2023 (20 Series))** Define interference and correlation in the case of wireless communication systems.
*(Exact duplicate also on: p. 6, Q.6 (a) (Topic-Wise PYQ, Series 20))*
- **Interference:** Disruption of a desired wireless signal at a receiver caused by unwanted electromagnetic signals from other transmitters operating in the same band (**Co-Channel Interference**) or neighboring bands (**Adjacent-Channel Interference**).
- **Correlation:** A statistical measure of similarity between two random wireless signals or fading channels (e.g., across space, time, or frequency), quantified by the correlation coefficient $\rho \in [-1, 1]$. High positive correlation reduces the effectiveness of diversity schemes.

#### 25. **(p. 15, Q.6 (c) — Odd Semester Exam 2023 (20 Series))** Suppose two mobile users are under the same base station, and both are transmitting signals simultaneously to each other. Now, find out the expression of the received signals for each other.
*(Exact duplicate also on: p. 6, (c) (Topic-Wise PYQ, Series 20))*
→ *Exact duplicate of Q.22 above — see answer to Q.22.*

#### 26. **(p. 15, Q.7 (d) — Odd Semester Exam 2023 (20 Series))** What is meant by the negative correlation of signals?
*(Exact duplicate also on: p. 7, (d) (Topic-Wise PYQ, Series 20))*
- **Negative correlation** ($\rho < 0$) between two signals (or two diversity branches) means they vary in **opposite directions**: when one signal's amplitude/fading gain decreases, the other tends to increase.
- In diversity reception, negative correlation is **highly desirable** because it minimizes the probability that both branches fade simultaneously.
