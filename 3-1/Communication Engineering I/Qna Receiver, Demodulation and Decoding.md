# EEE 3117 — Receiver, Demodulation and Decoding (QnA)

**Syllabus:** Receivers, Elements of receiver and their functions, Superheterodyne receiver, Design and fabrication of matched filter circuit and analog, Digital and correlator receiver circuits, Receiving antennas and channel state information at the receiver, Demodulation and Decoding: Principle of demodulation and decoding, Importance of demodulation, Demodulation and decoding of AM, FM and PM modulated signals, Design and fabrication of AM, FM and PM receiver circuits.

> **Questions:** [[Q Receiver, Demodulation and Decoding]]

---

### **Receiver Elements, Superheterodyne Receiver, Receiving Antennas & CSI**

> [!abstract]- Core Concepts: Receivers & Superheterodyne Architecture
> - **TRF (Tuned Radio Frequency) Receiver:** Amplifies and tunes directly at $f_s$. Suffers from **varying bandwidth** ($\text{BW} = f_s / Q$) across the tuning band, poor selectivity at high $f_s$, and instability/oscillation.
> - **Superheterodyne Receiver:** Mixes incoming RF ($f_s$) with Local Oscillator ($f_{LO} = f_s + f_{IF}$) to convert every station to a **fixed Intermediate Frequency ($f_{IF}$)** (e.g., $455\text{ kHz}$ for AM).
> - **Image Frequency:** $f_{si} = f_s + 2f_{IF}$ (for high-side injection $f_{LO} = f_s + f_{IF}$).
> - **Image Rejection Ratio ($\alpha$):**
>   $$\alpha = \sqrt{1 + Q^2 \rho^2}, \qquad \text{where } \rho = \frac{f_{si}}{f_s} - \frac{f_s}{f_{si}}$$
>   *(If there is an RF amplifier + mixer input tuned circuit with equal $Q$, total $\alpha_{\text{total}} = \alpha_{\text{RF}} \times \alpha_{\text{mixer}} = 1 + Q^2\rho^2$.)*
> - **LC Tank Resonance:** $f_0 = \frac{1}{2\pi\sqrt{LC}}$, $Q = \frac{f_0}{\text{BW}}$.

#### 1. **(p. 4, (c) [Rx] — Topic-Wise PYQ, Series 21)** Suppose you have two available radio receivers. One is TRF and another is superheterodyne. You are tuning to $550\text{ kHz}$ using both receivers where the quality factor is $160$ in each case. Investigate the associated problem with TRF receiver while tuning to this low end frequency of AM stations and clarify how this issue is eliminated with the use of superheterodyne receiver.
- **Given:** $f_s = 550\text{ kHz}$, $Q = 160$. (Standard AM station bandwidth $= 10\text{ kHz}$.)
- **Problem with TRF Receiver at $550\text{ kHz}$:**
  $$\text{BW}_{\text{TRF}} = \frac{f_s}{Q} = \frac{550\text{ kHz}}{160} = \mathbf{3.4375\text{ kHz}}$$
  - Since $3.4375\text{ kHz} < 10\text{ kHz}$, the TRF bandwidth is **too narrow**! It clips/cuts off the outer sidebands of the AM signal, causing **severe high-frequency audio distortion (sideband cutting)**.
  - *(Conversely, at the high end e.g., $1600\text{ kHz}$, $\text{BW} = 10\text{ kHz}$, and at $1620\text{ kHz}$ it becomes too wide, causing poor selectivity.)*
- **How Superheterodyne Eliminates This:**
  - The mixer translates any incoming station $f_s$ to a **fixed Intermediate Frequency** ($f_{IF} = 455\text{ kHz}$).
  - The IF amplifier uses fixed-tuned filters designed specifically for $\text{BW} = 10\text{ kHz}$ at $455\text{ kHz}$, ensuring **uniform selectivity and bandwidth** across the entire tuning range without sideband cutting.

#### 2. **(p. 4, (b) [Rx2] — Topic-Wise PYQ, Series 21)** What is meant by image frequency of a radio receiver? How does it arise? If the image frequency rejection of a receiver is insufficient, what steps could be taken to improve it?
- **Definition:** The **image frequency ($f_{si}$)** is an unwanted RF signal frequency that mixes with the local oscillator ($f_{LO}$) to produce the exact same intermediate frequency ($f_{IF}$) as the desired signal ($f_s$).
- **How it arises:**
  - For high-side injection ($f_{LO} = f_s + f_{IF}$), if an unwanted signal exists at $f_{si} = f_s + 2f_{IF}$, then:
    $$f_{si} - f_{LO} = (f_s + 2f_{IF}) - (f_s + f_{IF}) = f_{IF}$$
  - Both $f_s$ and $f_{si}$ pass through the IF amplifier, causing interference.
- **Steps to Improve Image Rejection:**
  1. **Add or improve the RF amplifier** (increases front-end selectivity before the mixer).
  2. **Increase the $Q$-factor** of the RF and mixer input tuned circuits.
  3. **Use a higher Intermediate Frequency ($f_{IF}$)** so $f_{si}$ is pushed farther away from $f_s$.
  4. **Use double-conversion** (a high first IF for image rejection, followed by a low second IF for adjacent-channel selectivity).

#### 3. **(p. 5, (c) [Rx] — Topic-Wise PYQ, Series 21)** A super-heterodyne receiver having an RF amplifier and an IF of $450\text{ kHz}$ is tuned to $15\text{ MHz}$. Calculate the $Q_s$ of the RF and mixer input tuned circuits, both being the same, if the receivers image rejection is to be $120$.
- **Given:** $f_{IF} = 450\text{ kHz} = 0.45\text{ MHz}$, $f_s = 15\text{ MHz}$, $\alpha_{\text{total}} = 120$.
- **Image frequency:**
  $$f_{si} = f_s + 2f_{IF} = 15 + 2(0.45) = 15.9\text{ MHz}$$
- **Calculate $\rho$:**
  $$\rho = \frac{f_{si}}{f_s} - \frac{f_s}{f_{si}} = \frac{15.9}{15} - \frac{15}{15.9} = 1.06 - 0.9434 = 0.1166$$
- **Find $Q$:** With two identical tuned stages (RF + mixer input), total rejection is $\alpha_{\text{total}} = \alpha_{\text{RF}} \times \alpha_{\text{mixer}} = \alpha_{\text{stage}}^2$:
  $$\alpha_{\text{stage}} = \sqrt{1 + Q^2 \rho^2} \implies \alpha_{\text{total}} = 1 + Q^2 \rho^2$$
  $$120 = 1 + Q^2 (0.1166)^2 \implies Q^2 = \frac{120 - 1}{0.013596} = \frac{119}{0.013596} \approx 8752.6 \implies Q = \sqrt{8752.6} \approx \mathbf{93.56}$$

#### 4. **(p. 5, (c) [Rx2] — Topic-Wise PYQ, Series 21)** Explain how the use of an RF amplifier improves the SNR of a super-heterodyne receiver.
- **Why an RF amplifier improves SNR:**
  1. **Lower Noise Figure at Front-End:** According to Friis's formula for cascaded stages ($F_{\text{total}} = F_1 + \frac{F_2 - 1}{G_1} + \dots$), placing a low-noise RF amplifier with high gain ($G_1$) before the noisy mixer suppresses the mixer's noise contribution by $1/G_1$.
  2. **Pre-selection Filtering:** Its tuned circuit rejects out-of-band noise and image-frequency noise before they reach the mixer, preventing noise folding into the IF band.

#### 5. **(p. 11, 01 — CT-04, 22 Series, Sec C (Sarwar Sir))** Suppose a superheterodyne receiver is tuned to $700\text{ kHz}$. Draw the block diagram of the superheterodyne receiver and mention the frequencies at each stage of this receiver for this particular operation. Also briefly explain the operation.
- **Block Diagram with Stage Frequencies ($f_s = 700\text{ kHz}$, standard AM $f_{IF} = 455\text{ kHz}$):**
  ```
  [Antenna] -> [RF Amp] -----> [Mixer] -----> [IF Amp] -----> [Detector] -> [Audio Amp] -> [Speaker]
               (700 kHz)      (455 kHz)       (455 kHz)       (0-5 kHz)     (0-5 kHz)
                                  ^
                                  |
                         [Local Oscillator]
                        (1155 kHz = 700+455)
  ```
- **Operation:**
  1. **RF Amplifier:** Selects and amplifies the desired $700\text{ kHz}$ station while rejecting image frequency ($700 + 2(455) = 1610\text{ kHz}$).
  2. **Local Oscillator (LO):** Generates an unmodulated sine wave at $f_{LO} = f_s + f_{IF} = 700 + 455 = \mathbf{1155\text{ kHz}}$.
  3. **Mixer:** Multiplies $700\text{ kHz}$ and $1155\text{ kHz}$, producing sum ($1855\text{ kHz}$) and difference ($\mathbf{455\text{ kHz}}$) frequencies.
  4. **IF Amplifier:** Fixed-tuned to $\mathbf{455\text{ kHz}}$ ($\text{BW} = 10\text{ kHz}$); provides most of the receiver's gain and selectivity.
  5. **Detector & Audio Amp:** Envelope detector extracts the $0\text{–}5\text{ kHz}$ audio message, which the audio amplifier boosts to drive the speaker.

#### 6. **(p. 11, 02 — CT-04, 22 Series, Sec C (Sarwar Sir))** A TRF receiver has to be designed with a single tuned circuit using $9\times 10^{-6}$ Henry inductor. The ideal $10\text{ kHz}$ bandwidth occurs at $1100\text{ kHz}$.
   (i) Determine the capacitance range of the variable capacitor in the LC tank circuit required to tune the receiver in $550$ to $1550\text{ kHz}$ range.
   (ii) Determine the bandwidth (BW) of the receiver at $550$ and $1550\text{ kHz}$.
   (iii) Will the receiver face any problem while turning to these two particular frequencies? Investigate.
- **Given:** $L = 9 \times 10^{-6}\text{ H}$, $\text{BW} = 10\text{ kHz}$ at $f_0 = 1100\text{ kHz}$.
- **Quality Factor ($Q$):**
  $$Q = \frac{f_0}{\text{BW}} = \frac{1100\text{ kHz}}{10\text{ kHz}} = 110$$
- **(i) Capacitance Range** (from $f = \frac{1}{2\pi\sqrt{LC}} \implies C = \frac{1}{4\pi^2 f^2 L}$):
  - At $f_{\min} = 550\text{ kHz}$:
    $$C_{\max} = \frac{1}{4\pi^2 (550 \times 10^3)^2 (9 \times 10^{-6})} = \frac{1}{1.0748 \times 10^8} \approx \mathbf{9.30\text{ nF}}$$
  - At $f_{\max} = 1550\text{ kHz}$:
    $$C_{\min} = \frac{1}{4\pi^2 (1550 \times 10^3)^2 (9 \times 10^{-6})} = \frac{1}{8.5362 \times 10^8} \approx \mathbf{1.17\text{ nF}}$$
  - **Capacitance range:** **$1.17\text{ nF}$ to $9.30\text{ nF}$**.
- **(ii) Bandwidth at $550\text{ kHz}$ and $1550\text{ kHz}$** (using $\text{BW} = \frac{f}{Q}$ with constant $Q = 110$):
  - At $550\text{ kHz}$: $\text{BW}_{550} = \frac{550\text{ kHz}}{110} = \mathbf{5\text{ kHz}}$
  - At $1550\text{ kHz}$: $\text{BW}_{1550} = \frac{1550\text{ kHz}}{110} \approx \mathbf{14.09\text{ kHz}}$
- **(iii) Investigation of Problems:**
  - **At $550\text{ kHz}$ ($\text{BW} = 5\text{ kHz} < 10\text{ kHz}$):** Bandwidth is too narrow, causing **sideband cutting** and loss of high-frequency audio fidelity.
  - **At $1550\text{ kHz}$ ($\text{BW} = 14.09\text{ kHz} > 10\text{ kHz}$):** Bandwidth is too wide, admitting **adjacent-channel interference** (poor selectivity).

#### 7. **(p. 14, Q.3 (b) — Odd Semester Exam 2023 (20 Series))** Suppose you have two available radio receivers- one is TRF, and another is superheterodyne. You are tuning to $1620\text{ kHz}$ using both receivers, where the quality factor of the tuner circuits is $100$ in each case. Investigate the associated problem with TRF receiver while tuning to this type of high frequency AM stations, and clarify how this issue is eliminated with the use of a superheterodyne receiver.
*(Exact duplicate also on: p. 5, (b) (Topic-Wise PYQ, Series 20))*
- **Given:** $f_s = 1620\text{ kHz}$, $Q = 100$.
- **Problem with TRF Receiver at $1620\text{ kHz}$:**
  $$\text{BW}_{\text{TRF}} = \frac{f_s}{Q} = \frac{1620\text{ kHz}}{100} = \mathbf{16.2\text{ kHz}}$$
  - Since standard AM channel spacing is $10\text{ kHz}$, a $16.2\text{ kHz}$ bandwidth is **too wide**, causing **poor selectivity** and **adjacent-channel interference** (two neighboring stations heard simultaneously).
- **How Superheterodyne Eliminates This:** → *See Q.1 above (translates to fixed $f_{IF} = 455\text{ kHz}$ with fixed $10\text{ kHz}$ BW).*

#### 8. **(p. 14, Q.3 (c) — Odd Semester Exam 2023 (20 Series))** For a broadcast superheterodyne AM receiver having no RF amplifier, the loaded quality factor $Q$ of the antenna coupling circuit is $100$. Now if the intermediate frequency is $455\text{ kHz}$, then determine the following image frequency and its rejection ratio at an incoming frequency of $1000\text{ kHz}$.
*(Exact duplicate also on: p. 5, (c) (Topic-Wise PYQ, Series 20))*
- **Given:** $Q = 100$, $f_{IF} = 455\text{ kHz}$, $f_s = 1000\text{ kHz}$ (no RF amplifier $\implies$ 1 tuned circuit).
- **Image Frequency:**
  $$f_{si} = f_s + 2f_{IF} = 1000 + 2(455) = \mathbf{1910\text{ kHz}}$$
- **Image Rejection Ratio ($\alpha$):**
  $$\rho = \frac{f_{si}}{f_s} - \frac{f_s}{f_{si}} = \frac{1910}{1000} - \frac{1000}{1910} = 1.91 - 0.5236 = 1.3864$$
  $$\alpha = \sqrt{1 + Q^2 \rho^2} = \sqrt{1 + (100)^2 (1.3864)^2} = \sqrt{1 + 10000 \times 1.9221} = \sqrt{19222} \approx \mathbf{138.64} \quad (\text{or } 20\log_{10}(138.64) \approx \mathbf{42.84\text{ dB}})$$

#### 9. **(p. 14, Q.4 (b) — Odd Semester Exam 2023 (20 Series))** What is meant by the selectivity of a Radio receiver? If the image frequency rejection of a receiver is insufficient, what steps could be taken to improve it?
*(Exact duplicate also on: p. 5, (b) [2nd] (Topic-Wise PYQ, Series 20))*
- **Selectivity:** The ability of a radio receiver to **accept a desired station's frequency band** while **rejecting all other unwanted frequencies** (adjacent channels and image frequencies).
- **Steps to improve image frequency rejection:** → *See Q.2 above.*

---

### **Matched Filter, Correlator, Analog & Digital Receiver Circuits**

> [!abstract]- Core Concepts: Matched Filter & Correlator Receivers
> - **Matched Filter:** Linear filter that maximizes output $\text{SNR}$ at $t = T_b$ for a known signal $s(t)$ in AWGN.
>   - Impulse response: $h(t) = s(T_b - t)$ (time-reversed, shifted copy of $s(t)$).
>   - Maximum output SNR: $\text{SNR}_{\max} = \frac{2E_b}{N_0}$.
> - **Correlator Receiver:** Multiplies received signal $r(t)$ by a local replica $s(t)$ and integrates over $[0, T_b]$; mathematically equivalent to a matched filter sampled at $t = T_b$.

_No questions found for this subtopic in the provided PYQ PDF._

---

### **Demodulation & Decoding of AM, FM and PM Signals & Receiver Circuits**

> [!abstract]- Core Concepts: Demodulation & Detection
> - **Envelope Detector (Noncoherent AM):** Diode + $RC$ low-pass filter; tracks the positive peaks of the AM wave. Requires $\frac{1}{f_c} \ll RC \ll \frac{1}{f_m}$ to avoid ripple and diagonal clipping.
> - **Coherent (Synchronous) Detection:** Multiplies received signal by a phase-locked local carrier $\cos(\omega_c t)$ and low-pass filters; required for DSB-SC and SSB-SC.
> - **Noncoherent Detection:** Recovers message without local carrier phase synchronization (e.g., envelope detector for AM, discriminator/PLL for FM).

#### 10. **(p. 4, (b) [Rx] — Topic-Wise PYQ, Series 21)** **[figure Involved]** Briefly explain the function of the following circuit in case of signal transmission and reception.

   ![[attachments/fig_p04_b_rx.png]]

- **Circuit Identification:** **Diode Envelope Detector** (AM Demodulator).
- **Function in Reception:**
  1. **Rectification (Diode $D$):** Passes only the positive half-cycles of the incoming AM signal.
  2. **Charging & Discharging ($RC$ Filter):** During each positive carrier peak, capacitor $C$ charges rapidly to the peak voltage. Between peaks, $C$ discharges slowly through resistor $R$.
  3. **Envelope Recovery ($V_0$):** Provided $\frac{1}{f_c} \ll RC \ll \frac{1}{f_m}$, the output $V_0$ closely follows the **message envelope** (with a small carrier ripple and DC offset, which a coupling capacitor removes).

#### 11. **(p. 5, (b) — Topic-Wise PYQ, Series 17)** Explain the terms 'envelope detection', 'coherent detection' and 'noncoherent detection'.
- **Envelope Detection:** A simple, noncoherent AM demodulation technique using a diode and $RC$ filter that extracts the amplitude envelope of an AM (DSB-FC) wave without requiring carrier phase recovery.
- **Coherent (Synchronous) Detection:** A demodulation method that multiplies the received signal with a locally generated carrier **synchronized in both frequency and phase** to the transmitter's carrier, followed by a low-pass filter. Essential for DSB-SC, SSB-SC, and BPSK.
- **Noncoherent Detection:** A demodulation method that **does not require phase synchronization** with the transmitted carrier (e.g., envelope detection for AM/ASK, frequency discrimination for FM/FSK). Simpler hardware, though slightly poorer noise performance than coherent detection.
