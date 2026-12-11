### EEE 3117 — Modulation (AM, FM and PM) (QnA)

**Syllabus:** Modulation and its principle, Importance of modulation, Definition, Graphical representation, Generation, Modulated signal's expression, Frequency spectrum and bandwidth requirements of AM, FM and PM, Design and fabrication of AM, FM and PM transmitter circuits.

> **Questions:** [[Q Modulation (AM, FM and PM)]]

---

### **Modulation Principles, Need for Modulation & Amplitude Modulation (AM / DSB / SSB / VSB)**

> [!abstract]- Core Concepts: Modulation Principles & Amplitude Modulation
> - **Modulation:** Process of varying a high-frequency carrier's amplitude, frequency, or phase in accordance with a low-frequency baseband message signal $m(t)$.
> - **Need for Modulation:** Reduces antenna height ($h \propto \lambda/4$), prevents mutual interference (FDM), enables multiplexing, improves radiation efficiency, and increases noise immunity.
> - **Standard AM (A3E / DSB-FC):** $s(t) = A_c[1 + \mu m_n(t)]\cos(\omega_c t)$, where modulation index $\mu = \frac{A_m}{A_c} = \frac{V_{\max}-V_{\min}}{V_{\max}+V_{\min}}$.
>   - **Bandwidth:** $BW_{\text{AM}} = 2f_m$ (USB + LSB).
>   - **Single-tone Total Power:** $P_t = P_c\left(1 + \frac{\mu^2}{2}\right)$, **Multi-tone:** $\mu_{\text{eff}} = \sqrt{\mu_1^2 + \mu_2^2 + \dots}$, $P_t = P_c\left(1 + \frac{\mu_{\text{eff}}^2}{2}\right)$.
>   - **Antenna Current:** $I_t = I_c\sqrt{1 + \frac{\mu_{\text{eff}}^2}{2}}$.
> - **Suppressed-Carrier Variants:**
>   - **DSB-SC:** Suppresses carrier; $P_{\text{DSB-SC}} = \frac{1}{2}P_c\mu^2$, $BW = 2f_m$.
>   - **SSB-SC (J3E):** Transmits only one sideband; $P_{\text{SSB}} = \frac{1}{4}P_c\mu^2$, $BW = f_m$.
>   - **VSB:** Passes one full sideband + vestige of the other; $BW \approx f_m + f_v$ (used in TV video).

#### 1. **(p. 2, (b) — Topic-Wise PYQ, Series 21)** Suppose two users are transmitting signals, one is performing modulation and the other person is sending without modulation. Analyze the problems which will be faced by the person sending signals without modulation. Also the person who is performing modulation, will be get any advantages?
- **Problems faced without modulation (baseband transmission):**
  1. **Impractical antenna size:** Antenna length $h \ge \lambda/4 = \frac{c}{4f}$. For a $3\text{ kHz}$ audio signal, $\lambda = \frac{3\times 10^8}{3\times 10^3} = 100\text{ km}$, requiring $h \ge \frac{100\text{ km}}{4} = 25\text{ km}$.
  2. **Severe interference (signal mixing):** All baseband signals occupy the same low-frequency band ($0\text{–}4\text{ kHz}$), causing them to overlap and become inseparable at the receiver.
  3. **Poor radiation & high attenuation:** Low-frequency electromagnetic waves do not radiate efficiently into free space and suffer heavy attenuation over distance.
  4. **No multiplexing:** Multiple users cannot share the same channel simultaneously.
- **Advantages gained by the person performing modulation:**
  1. **Practical antenna height:** Shifting to MHz/GHz carriers shrinks $\lambda/4$ to centimeters or meters.
  2. **Frequency Division Multiplexing (FDM):** Different stations use distinct carrier frequencies, avoiding interference.
  3. **Better noise immunity & SNR:** Especially with angle modulation (FM/PM), bandwidth can be traded for higher SNR.
  4. **Long-distance transmission** with efficient power radiation.

#### 2. **(p. 2, (c) [AM] — Topic-Wise PYQ, Series 21)** An AM transmitter radiates $10\text{ kW}$ with the carrier unmodulated and $11.50\text{ kW}$ when the carrier is sinusoidally modulated. Calculate the modulation index. If another sine wave is simultaneously transmitted with modulation index $0.5$, determine the total radiated power.
- **Given:** $P_c = 10\text{ kW}$, $P_t = 11.50\text{ kW}$, $\mu_2 = 0.5$.
- **Step 1: Find $\mu_1$:**
  $$P_t = P_c\left(1 + \frac{\mu_1^2}{2}\right) \implies 11.50 = 10\left(1 + \frac{\mu_1^2}{2}\right)$$
  $$1 + \frac{\mu_1^2}{2} = 1.15 \implies \frac{\mu_1^2}{2} = 0.15 \implies \mu_1^2 = 0.30 \implies \mu_1 = \sqrt{0.30} \approx \mathbf{0.5477} \text{ (or } 54.77\%)$$
- **Step 2: Total power with second sine wave ($\mu_2 = 0.5$):**
  $$\mu_{\text{eff}}^2 = \mu_1^2 + \mu_2^2 = 0.30 + (0.5)^2 = 0.55$$
  $$P_{t,\text{new}} = P_c\left(1 + \frac{\mu_{\text{eff}}^2}{2}\right) = 10\left(1 + \frac{0.55}{2}\right) = 10(1.275) = \mathbf{12.75\text{ kW}}$$

#### 3. **(p. 2, (c) [AM] — Topic-Wise PYQ, Series 17)** What is meant by $100\%$ modulation of an AM transmitter?
- **$100\%$ modulation ($\mu = 1$)** occurs when the peak amplitude of the modulating signal equals the unmodulated carrier amplitude ($A_m = A_c$).
- **Key characteristics:**
  - The envelope varies symmetrically between $V_{\max} = A_c + A_m = 2A_c$ (maximum) and $V_{\min} = A_c - A_m = 0$ (minimum).
  - It is the **maximum undistorted modulation** possible for standard AM (envelope detection).
  - Total transmitted power is $P_t = P_c\left(1 + \frac{1^2}{2}\right) = 1.5 P_c$, with maximum transmission efficiency $\eta = \frac{\mu^2}{2 + \mu^2} = \frac{1^2}{2 + 1^2} = \frac{1}{3} = 33.33\%$.

#### 4. **(p. 2, (d) [AM] — Topic-Wise PYQ, Series 17)** A $10\text{ kW}$ carrier is amplitude modulated by two sine waves to a depth of $0.5$ & $0.6$ respectively. Calculate total power content of modulated carrier.
- **Given:** $P_c = 10\text{ kW}$, $\mu_1 = 0.5$, $\mu_2 = 0.6$.
- **Effective modulation index:**
  $$\mu_{\text{eff}}^2 = \mu_1^2 + \mu_2^2 = 0.5^2 + 0.6^2 = 0.25 + 0.36 = 0.61$$
- **Total power:**
  $$P_t = P_c\left(1 + \frac{\mu_{\text{eff}}^2}{2}\right) = 10\left(1 + \frac{0.61}{2}\right) = 10(1.305) = \mathbf{13.05\text{ kW}}$$

#### 5. **(p. 2, Q.2 (a) — Topic-Wise PYQ, Series 17)** "The maximum power transmitted in A3E modulated wave is $1.5 P_c$ at $100\%$ modulation index"-Justify this statement with numerical example.
- **Justification:** For A3E (standard DSB-FC AM), total power is:
  $$P_t = P_c\left(1 + \frac{\mu^2}{2}\right)$$
  For distortion-free envelope detection, the maximum modulation index is $\mu_{\max} = 1$ ($100\%$ modulation). Substituting $\mu = 1$:
  $$P_{t,\max} = P_c\left(1 + \frac{1^2}{2}\right) = 1.5\,P_c$$
  (Exceeding $\mu = 1$ causes over-modulation and envelope distortion.)
- **Numerical Example:** Let $P_c = 10\text{ kW}$ and $\mu = 1$:
  - $P_{\text{USB}} = P_{\text{LSB}} = \frac{\mu^2}{4}P_c = \frac{1^2}{4} \times 10 = 2.5\text{ kW}$ each.
  - $P_t = P_c + P_{\text{USB}} + P_{\text{LSB}} = 10 + 2.5 + 2.5 = 15\text{ kW} = 1.5\,P_c$.

#### 6. **(p. 2, (b) — Topic-Wise PYQ, Series 17)** Define and describe vestigial sideband transmission with its application.
- **Definition:** Vestigial Sideband (VSB) modulation is a compromise between DSB and SSB in which **one sideband is transmitted completely** along with a **small vestige (partial trace)** of the other sideband (and optionally a reduced carrier).
- **Description:**
  - A sharp cutoff filter for SSB is difficult to realize when the baseband signal has significant low-frequency components (near DC).
  - VSB uses a gradual roll-off bandpass filter around $f_c$ with a vestige width $f_v$, avoiding phase/amplitude distortion near $f_c$.
  - **Bandwidth:** $BW_{\text{VSB}} = f_m + f_v$ (much smaller than $2f_m$ of DSB, slightly larger than $f_m$ of SSB).
- **Applications:** Analog television video broadcasting (NTSC/PAL), high-speed digital data transmission (8-VSB in ATSC HDTV).

#### 7. **(p. 2, (b) [AM] — Topic-Wise PYQ, Series 15)** State the need of modulation. As related to AM, what is over modulation and $100\%$ modulation?
- **Need for modulation:** → *See Q.1 above.*
- **$100\%$ modulation ($\mu = 1$):** → *See Q.3 above.*
- **Over-modulation ($\mu > 1$):**
  - Occurs when the modulating signal amplitude exceeds the carrier amplitude ($A_m > A_c$).
  - The carrier envelope drops to zero for finite intervals (phase reversal occurs), causing **severe envelope distortion** and **splatter** (excessive sideband interference). An ordinary envelope detector cannot recover the original message without distortion.

#### 8. **(p. 3, (c) — Topic-Wise PYQ, Series 15)** Show that the bandwidth required for A3E modulation is twice the frequency of the modulating signal.
- Let the carrier be $c(t) = A_c\cos(2\pi f_c t)$ and single-tone message be $m(t) = A_m\cos(2\pi f_m t)$.
- The A3E (AM) wave is:
  $$s(t) = A_c\left[1 + \mu\cos(2\pi f_m t)\right]\cos(2\pi f_c t) = A_c\cos(2\pi f_c t) + \mu A_c\cos(2\pi f_c t)\cos(2\pi f_m t)$$
- Expanding the product term using $\cos A\cos B = \frac{1}{2}[\cos(A+B) + \cos(A-B)]$:
  $$s(t) = A_c\cos(2\pi f_c t) + \frac{\mu A_c}{2}\cos\left[2\pi(f_c + f_m)t\right] + \frac{\mu A_c}{2}\cos\left[2\pi(f_c - f_m)t\right]$$
- The spectrum contains three frequencies: $f_c - f_m$ (LSB), $f_c$ (carrier), and $f_c + f_m$ (USB).
- **Bandwidth:**
  $$BW = f_{\max} - f_{\min} = (f_c + f_m) - (f_c - f_m) = \mathbf{2f_m}$$

#### 9. **(p. 3, (d) — Topic-Wise PYQ, Series 15)** A J3E transmitter radiates $0.5\text{ kW}$ when the modulation percentage is $50\%$. How much of carrier power is required if we want to transmit the same message by an A3E transmitter?
- **Given:** J3E (SSB-SC) power $P_{\text{SSB}} = 0.5\text{ kW}$, $\mu = 0.5$.
- In SSB-SC, only one sideband is transmitted:
  $$P_{\text{SSB}} = \frac{\mu^2}{4}P_c \implies 0.5 = \frac{(0.5)^2}{4}P_c = \frac{0.25}{4}P_c = \frac{P_c}{16}$$
  $$P_c = 0.5 \times 16 = \mathbf{8\text{ kW}}$$
- *(Note: Total radiated power for the A3E transmitter at $\mu=0.5$ would be $P_{\text{A3E}} = P_c(1 + \mu^2/2) = 8(1 + 0.125) = 9\text{ kW}$.)*

#### 10. **(p. 3, (b) — Topic-Wise PYQ, Series 15)** Describe the VSB modulation technique with its application.
→ *Very similar to Q.6 above — see answer to Q.6.*

#### 11. **(p. 3, (c) [Q.5] — Topic-Wise PYQ, Series 15)** An AM transmitter radiates $9\text{ kW}$ with the carrier unmodulated and $10.15\text{ kW}$ when the carrier is sinusoidally modulated. Calculate the modulation index, if another sine wave corresponding to $50\%$ modulation is transmitted simultaneously, and determine the total radiated power.
- **Given:** $P_c = 9\text{ kW}$, $P_t = 10.15\text{ kW}$, $\mu_2 = 0.5$.
- **Step 1 (Find $\mu_1$):**
  $$P_t = P_c\left(1 + \frac{\mu_1^2}{2}\right) \implies 10.15 = 9\left(1 + \frac{\mu_1^2}{2}\right)$$
  $$1 + \frac{\mu_1^2}{2} = \frac{10.15}{9} \approx 1.1278 \implies \frac{\mu_1^2}{2} = 0.1278 \implies \mu_1^2 = 0.2556 \implies \mu_1 = \sqrt{0.2556} \approx \mathbf{0.5055}\text{ (}50.55\%\text{)}$$
- **Step 2 (Total power with $\mu_2 = 0.5$):**
  $$\mu_{\text{eff}}^2 = \mu_1^2 + \mu_2^2 = 0.2556 + 0.5^2 = 0.2556 + 0.25 = 0.5056$$
  $$P_{t,\text{new}} = P_c\left(1 + \frac{\mu_{\text{eff}}^2}{2}\right) = 9\left(1 + \frac{0.5056}{2}\right) = 9(1.2528) = \mathbf{11.275\text{ kW}}$$

#### 12. **(p. 8, Q1 — CT-1, 2022 Series, Sec A (Selim Sir))** A DSB AM transmitter radiates $11\text{ kW}$ with the carrier unmodulated, and $13\text{ kW}$ while the carrier is sinusoidally modulated. For Multi-tone signal, If another sine wave is simultaneously transmitted with modulation index $0.6$ determine the total radiated power.
- **Given:** $P_c = 11\text{ kW}$, $P_t = 13\text{ kW}$, $\mu_2 = 0.6$.
- **Step 1 (Find $\mu_1^2$):**
  $$P_t = P_c\left(1 + \frac{\mu_1^2}{2}\right) \implies 13 = 11\left(1 + \frac{\mu_1^2}{2}\right)$$
  $$1 + \frac{\mu_1^2}{2} = \frac{13}{11} \implies \frac{\mu_1^2}{2} = \frac{13}{11} - 1 = \frac{2}{11} \implies \mu_1^2 = \frac{4}{11} \approx 0.3636\text{ (}\mu_1 \approx 0.6030\text{)}$$
- **Step 2 (Total power with $\mu_2 = 0.6$):**
  $$\mu_{\text{eff}}^2 = \mu_1^2 + \mu_2^2 = 0.3636 + 0.6^2 = 0.3636 + 0.36 = 0.7236$$
  $$P_{t,\text{new}} = P_c\left(1 + \frac{\mu_{\text{eff}}^2}{2}\right) = 11\left(1 + \frac{0.7236}{2}\right) = 11(1.3618) = \mathbf{14.98\text{ kW}}$$

#### 13. **(p. 9, Q1 — CT-1, 2022 Series, Sec B (Selim Sir))** An AM transmitter radiates $9\text{ kW}$ with the carrier unmodulated, and $10.50\text{ kW}$ while the carrier is sinusoidally modulated. For Multi-tone signal, If another sine wave is simultaneously transmitted with modulation index $0.5$ determine the total radiated power.
- **Given:** $P_c = 9\text{ kW}$, $P_t = 10.50\text{ kW}$, $\mu_2 = 0.5$.
- **Step 1 (Find $\mu_1^2$):**
  $$P_t = P_c\left(1 + \frac{\mu_1^2}{2}\right) \implies 10.50 = 9\left(1 + \frac{\mu_1^2}{2}\right)$$
  $$1 + \frac{\mu_1^2}{2} = \frac{10.50}{9} \implies \frac{\mu_1^2}{2} = \frac{1.5}{9} = \frac{1}{6} \implies \mu_1^2 = \frac{1}{3} \approx 0.3333\text{ (}\mu_1 \approx 0.5774\text{)}$$
- **Step 2 (Total power with $\mu_2 = 0.5$):**
  $$\mu_{\text{eff}}^2 = \mu_1^2 + \mu_2^2 = 0.3333 + 0.5^2 = 0.3333 + 0.25 = 0.5833$$
  $$P_{t,\text{new}} = P_c\left(1 + \frac{\mu_{\text{eff}}^2}{2}\right) = 9\left(1 + \frac{0.5833}{2}\right) = 9(1.2917) = \mathbf{11.625\text{ kW}}$$

#### 14. **(p. 12, Q.2. — CT-01, 20 Series, Sec B)** Suppose you are assigned to simultaneously modulate a carrier signal of $9\text{ MHz}$ using two baseband signals of $2\text{ kHz}$ and $4\text{ kHz}$. The antenna current of an AM broadcast transmitter, modulated to a depth of $40\%$ by the audio sine wave of $2\text{ kHz}$, is $11\text{ A}$. It increases to $12\text{ A}$ as a result of simultaneous modulation by other audio sine wave of $4\text{ kHz}$. Compute the modulation index due to the second wave.
- **Given:** $\mu_1 = 0.40$, $I_1 = 11\text{ A}$, $I_2 = 12\text{ A}$.
- **Step 1 (Unmodulated carrier current $I_c$):**
  $$I_1 = I_c\sqrt{1 + \frac{\mu_1^2}{2}} \implies 11 = I_c\sqrt{1 + \frac{0.16}{2}} = I_c\sqrt{1.08} \implies I_c = \frac{11}{\sqrt{1.08}} \approx 10.5847\text{ A}$$
- **Step 2 (Find $\mu_2$):**
  $$I_2 = I_c\sqrt{1 + \frac{\mu_1^2 + \mu_2^2}{2}} \implies \left(\frac{12}{10.5847}\right)^2 = 1 + \frac{0.16 + \mu_2^2}{2}$$
  $$1.2853 = 1 + \frac{0.16 + \mu_2^2}{2} \implies \frac{0.16 + \mu_2^2}{2} = 0.2853 \implies 0.16 + \mu_2^2 = 0.5706 \implies \mu_2^2 = 0.4106 \implies \mu_2 \approx \mathbf{0.6408} \text{ (or } 64.08\%)$$

#### 15. **(p. 14, Q.2 (a) — Odd Semester Exam 2023 (20 Series))** Explain the difficulties that you will have to face if you transmit a baseband signal without modulation.
*(Exact duplicate also on: p. 2, Q.2 (a) (Topic-Wise PYQ, Series 20))*
→ *Very similar to Q.1 above — see the first part of Q.1.*

---

### **Angle Modulation (FM & PM): Expressions, Spectrum & Bandwidth**

> [!abstract]- Core Concepts: Angle Modulation (FM & PM)
> - **General Angle-Modulated Wave:** $s(t) = A_c\cos[\omega_c t + \theta(t)]$.
> - **FM:** Instantaneous frequency $f_i(t) = f_c + \frac{k_f}{2\pi} m(t)$ (or $\omega_i(t) = \omega_c + k_f m(t)$); phase $\theta(t) = k_f \int m(t)\,dt$.
>   - Single-tone modulation index: $\beta_f = \frac{\Delta f}{f_m} = \frac{k_f A_m}{2\pi f_m}$.
> - **PM:** Instantaneous phase $\theta(t) = k_p m(t)$; frequency $f_i(t) = f_c + \frac{k_p}{2\pi}\frac{dm(t)}{dt}$.
>   - Single-tone modulation index: $\beta_p = k_p A_m$ (independent of $f_m$).
> - **Bandwidth:**
>   - **Carson's Rule:** $BW = 2(\Delta f + f_m) = 2f_m(\beta + 1)$.
>   - **Bessel Function Rule:** $BW = 2 n f_m$, where $J_n(\beta)$ is the highest significant sideband.
> - **Pre-emphasis / De-emphasis:** Boosts high-frequency message components at Tx (differentiator/HPF) and attenuates them at Rx (integrator/LPF) to suppress high-frequency FM noise.

#### 16. **(p. 3, 3(a) — Topic-Wise PYQ, Series 21)** The equation of an angle modulated voltage $v = 10\sin(10^6 t + 3\sin 10^4 t)$. What form of angle modulation is this? Calculate the modulation index and power dissipation in a $100\ \Omega$ resistor.
- **Form of modulation:** Standard single-tone **Frequency Modulation (FM)** (can also represent PM, but conventionally written as FM with sinusoidal phase deviation).
- **Modulation index:** Comparing with $A_c\sin(\omega_c t + \beta\sin\omega_m t)$, $\mathbf{\beta = 3}$.
- **Power dissipation in $R = 100\ \Omega$:** Angle modulation has constant amplitude $A_c = 10\text{ V}$, so:
  $$P = \frac{V_{\text{rms}}^2}{R} = \frac{(A_c/\sqrt{2})^2}{R} = \frac{10^2}{2 \times 100} = \mathbf{0.5\text{ W}}$$

#### 17. **(p. 3, (b) [Q.3] — Topic-Wise PYQ, Series 21)** **[figure Involved]** Sketch FM and PM waves for the digital modulating signal shown in fig. below. The constants $k_f$ and $k_p$ are $2\pi \times 10^5$ and $\pi/2$ respectively, and $f_c = 100\text{ MHz}$.

   ![[attachments/fig_p03_b_q_3.png]]

- **Signal:** $M(t)$ is a bipolar square wave alternating between $+1$ and $-1$.
- **FM Wave:**
  - $f_i(t) = f_c + \frac{k_f}{2\pi}M(t) = 100\text{ MHz} + \frac{2\pi \times 10^5}{2\pi}(\pm 1) = 100\text{ MHz} \pm 10^5\text{ Hz} = 100\text{ MHz} \pm 0.1\text{ MHz}$.
  - When $M(t) = +1$: higher frequency $f_{\max} = 100.1\text{ MHz}$ (cycles compressed).
  - When $M(t) = -1$: lower frequency $f_{\min} = 99.9\text{ MHz}$ (cycles stretched).
  - Phase remains continuous at transitions.
- **PM Wave:**
  - $\theta(t) = k_p M(t) = \pm\frac{\pi}{2}$.
  - Frequency stays constant at $f_c = 100\text{ MHz}$ during each flat interval (since $\frac{d\theta}{dt} = 0$).
  - At every rising edge ($-1 \to +1$) and falling edge ($+1 \to -1$) of $M(t)$, the phase shifts by $|\Delta\theta| = \left|+\frac{\pi}{2} - \left(-\frac{\pi}{2}\right)\right| = \pi\text{ rad}$ ($180^\circ$ phase reversal).

#### 18. **(p. 3, (c) [FM] — Topic-Wise PYQ, Series 17)** Find the carrier and modulating frequencies, the modulation index and the maximum deviation of the FM wave represented by the voltage equation, $v = 10\sin(5 \times 10^8 t + 6\sin 1350t)$.
- Comparing with $v = A_c\sin(2\pi f_c t + \beta\sin 2\pi f_m t)$:
  1. **Carrier frequency:** $2\pi f_c = 5 \times 10^8 \implies f_c = \frac{5 \times 10^8}{2\pi} \approx \mathbf{79.58\text{ MHz}}$
  2. **Modulating frequency:** $2\pi f_m = 1350 \implies f_m = \frac{1350}{2\pi} \approx \mathbf{214.86\text{ Hz}}$
  3. **Modulation index:** $\mathbf{\beta = 6}$
  4. **Maximum frequency deviation:** $\Delta f = \beta f_m = 6 \times 214.86 \approx \mathbf{1289.15\text{ Hz}}$ (or $\Delta\omega = 8100\text{ rad/s}$).

#### 19. **(p. 3, (b) [FM] — Topic-Wise PYQ, Series 17)** Describe pre-emphasis and de-emphasis network in case of FM.
- **Why needed:** In FM, the output noise power spectral density increases parabolically with frequency ($S_n(f) \propto f^2$), degrading SNR at high audio frequencies where speech/music energy is low.
- **Pre-emphasis (Transmitter):**
  - A **high-pass RC filter** (differentiator-like above $f_1 = \frac{1}{2\pi\tau} = \frac{1}{2\pi(75\times 10^{-6})} \approx 2.12\text{ kHz}$) boosts the amplitude of high-frequency modulating components before FM modulation.
- **De-emphasis (Receiver):**
  - A complementary **low-pass RC filter** (same time constant $\tau = 75\ \mu\text{s}$) after the FM discriminator attenuates the boosted high frequencies back to normal while simultaneously suppressing the high-frequency noise.
- **Result:** Flat overall message frequency response with significantly improved output SNR.

#### 20. **(p. 8, Q2 — CT-1, 2022 Series, Sec A (Selim Sir))** **[figure Involved]** Draw the voltage output wave shape of FM for the following input signal with the carrier wave of $5\sin\omega t$.

   ![[attachments/fig_p08_q2.png]]

- **Input signal:** Unipolar square wave switching between $V_p$ (for $0 < t < T/2$) and $0$ (for $T/2 < t < T$).
- **Carrier:** $5\sin\omega t$ (peak amplitude remains constant at $5\text{ V}$).
- **FM Output Wave Shape:**
  - **Interval $0 < t < T/2$ ($v_m = V_p$):** Frequency increases to $f_c + \Delta f$ (cycles are closely packed/compressed), starting as a sine wave with amplitude $\pm 5\text{ V}$.
  - **Interval $T/2 < t < T$ ($v_m = 0$):** Frequency returns to unmodulated carrier frequency $f_c$ (normal cycle spacing), amplitude $\pm 5\text{ V}$, with continuous phase at $t = T/2$ and $t = T$.

#### 21. **(p. 9, Q2 — CT-1, 2022 Series, Sec B (Selim Sir))** **[figure Involved]** Draw the wave shape of $V_{FM}$ for the following input signal with the carrier wave of $10\cos\omega t$.

   ![[attachments/fig_p09_q2.png]]

- **Input signal:** Unipolar square wave ($V_p$ for $0 < t < T/2$, $0$ for $T/2 < t < T$).
- **Carrier:** $10\cos\omega t$ (constant peak amplitude $\pm 10\text{ V}$, starting at $+10\text{ V}$ at $t=0$).
- **FM Output Wave Shape:**
  - **Interval $0 < t < T/2$:** Higher frequency $f_c + \Delta f$ (compressed cycles), amplitude $\pm 10\text{ V}$.
  - **Interval $T/2 < t < T$:** Unmodulated carrier frequency $f_c$ (normal spacing), amplitude $\pm 10\text{ V}$, continuous phase at transitions.

#### 22. **(p. 13, Q.1. — CT-02, 20 Series, Sec B)** **[figure Involved]** Observe the following figure and sketch $Y_1(t)$ and $Y_2(t)$ for the modulating signal $m(t)$. The constants $k_f$ and $k_p$ are $2\pi*10^5$ and $10\pi$, respectively, and the carrier frequency $f_c$ is $100\text{ MHz}$.
*(Exact duplicate also on: p. 10, 01 (CT-02, 22 Series, Sec C (Sarwar Sir)))*

   ![[attachments/fig_p13_q_1.png]]

- **Input $m(t)$:** Triangular wave alternating between $-1$ and $+1$ with period $T_m = 2 \times 10^{-4}\text{ s}$ (half-period $= 10^{-4}\text{ s}$).
- **$Y_1(t)$ (Direct FM of $m(t)$):**
  - $f_i(t) = f_c + \frac{k_f}{2\pi}m(t) = 100\text{ MHz} + \frac{2\pi\times 10^5}{2\pi}m(t) = 100\text{ MHz} + 10^5 m(t)\text{ Hz}$.
  - Frequency varies **linearly** from $99.9\text{ MHz}$ (at $m=-1$) up to $100.1\text{ MHz}$ (at $m=+1$) and back down, smoothly compressing and stretching the carrier cycles.
- **$Y_2(t)$ ($m(t)$ passed through $d/dt$ then Frequency Modulator 2 $\equiv$ PM):**
  - Differentiating a triangular wave yields a **square wave** $m'(t)$ with slope $\pm \frac{\Delta m}{\Delta t} = \pm \frac{1 - (-1)}{10^{-4}} = \pm 2 \times 10^4\text{ s}^{-1}$.
  - Thus $Y_2(t)$ has instantaneous frequency $f_i(t) = f_c + \frac{k_p}{2\pi}m'(t) = 100\text{ MHz} + \frac{10\pi}{2\pi}m'(t) = 100\text{ MHz} + 5\,m'(t)$ (an FSK-like two-frequency wave):
    - During rising ramp ($m'(t) = +2\times 10^4$): $f_i = 100\text{ MHz} + 5(2\times 10^4)\text{ Hz} = 100\text{ MHz} + 10^5\text{ Hz} = \mathbf{100.1\text{ MHz}}$.
    - During falling ramp ($m'(t) = -2\times 10^4$): $f_i = 100\text{ MHz} - 5(2\times 10^4)\text{ Hz} = 100\text{ MHz} - 10^5\text{ Hz} = \mathbf{99.9\text{ MHz}}$.

#### 23. **(p. 14, Q.4 (a) — Odd Semester Exam 2023 (20 Series))** What is the basic difference between FM and PM? Make a relationship between the modulator index and the modulating frequency for FM.
*(Exact duplicate also on: p. 3, Q.4 (a) (Topic-Wise PYQ, Series 20))*
- **Basic difference between FM and PM:**
  - In **FM**, the instantaneous frequency varies linearly with $m(t)$: $\omega_i(t) = \omega_c + k_f m(t)$, so phase $\theta(t) = k_f \int m(t)\,dt$.
  - In **PM**, the instantaneous phase varies linearly with $m(t)$: $\theta(t) = k_p m(t)$, so frequency $\omega_i(t) = \omega_c + k_p \frac{dm(t)}{dt}$.
  - Practically, PM is equivalent to FM of the derivative of $m(t)$ (and FM is PM of the integral of $m(t)$).
- **Relationship between modulation index ($\beta_f$) and modulating frequency ($f_m$) for FM:**
  $$\beta_f = \frac{\Delta f}{f_m} = \frac{k_f A_m}{2\pi f_m} \implies \beta_f \propto \frac{1}{f_m}$$
  Thus, for a fixed modulating amplitude, the FM modulation index is **inversely proportional** to $f_m$ (whereas in PM, $\beta_p = k_p A_m$ is independent of $f_m$).

#### 24. **(p. 14, Q.4 (c) — Odd Semester Exam 2023 (20 Series))** Calculate the bandwidth required for an FM signal in which the modulating frequency is $2\text{ KHz}$ and the maximum deviation is $8\text{ KHz}$. The highest $J$ coefficient for the modulation index is $J_8$.
*(Exact duplicate also on: p. 3, (c) [Q.4] (Topic-Wise PYQ, Series 20))*
- **Given:** $f_m = 2\text{ kHz}$, $\Delta f = 8\text{ kHz}$, highest significant Bessel term $n = 8$ ($J_8$).
- **Exact (Bessel) Bandwidth:**
  $$BW = 2 n f_m = 2 \times 8 \times 2\text{ kHz} = \mathbf{32\text{ kHz}}$$
- *(Note: Carson's rule approximation gives $BW \approx 2(\Delta f + f_m) = 2(8 + 2) = 20\text{ kHz}$.)*

---

### **Design & Generation of AM, FM and PM Transmitter Circuits**

> [!abstract]- Core Concepts: Transmitter Circuits (AM, FM & PM)
> - **AM Generation:**
>   - **Square-law / Diode Modulator:** Passes $v_m(t) + v_c(t)$ through a nonlinear diode ($i = a_1 v + a_2 v^2$) followed by an LC bandpass filter tuned to $f_c$ (BW $= 2f_m$).
>   - **Balanced Modulator:** Uses two matched nonlinear devices/diodes in push-pull to cancel the carrier, producing **DSB-SC**.
> - **SSB Generation:**
>   - **Filter Method:** Balanced modulator (DSB-SC) $\to$ sharp crystal/mechanical BPF to pass only USB or LSB.
>   - **Phase-Shift Method:** Uses $90^\circ$ Hilbert phase shifters on both $m(t)$ and $c(t)$ to cancel one sideband.
> - **FM Generation:**
>   - **Direct FM (Varactor Diode):** $m(t)$ varies reverse bias of a varactor diode in an LC tank oscillator, shifting $C(v)$ and hence $f_i \propto \frac{1}{\sqrt{LC(v)}}$.
>   - **Indirect FM (Armstrong / NBFM):** Integrates $m(t) \to$ Balanced Modulator (creates $\pm 90^\circ$ shifted DSB-SC) $\to$ summed with carrier $\to$ NBFM $\to$ frequency multipliers to WBFM.

#### 25. **(p. 3, Q.5. (a) — Topic-Wise PYQ, Series 15)** Briefly explain a suitable method to generate SSB signal.
- **Filter Method (most common):**
  1. **Balanced Modulator:** Combines $m(t)$ and carrier $c(t)$ to produce a **DSB-SC** signal (carrier is suppressed, leaving only USB and LSB).
  2. **Sideband Filter (Crystal/Mechanical BPF):** A high-$Q$ bandpass filter passes only the desired sideband (e.g., USB: $f_c$ to $f_c + f_m$) and rejects the unwanted sideband.
  3. **Mixer & Power Amplifier:** Up-converts the SSB signal to the final transmission frequency if needed.
- *(Alternative: **Phase-Shift Method**, which uses two balanced modulators and $90^\circ$ phase shifters to cancel one sideband without sharp filters.)*

#### 26. **(p. 3, (d) [Q.5] — Topic-Wise PYQ, Series 15)** With the help of circuit diagram, explain how balanced modulator generates modulated signal.
- **Circuit Diagram:**
```
         +----[ Diode D1 ]----+
   c(t) -+                    +---> (+)
         +----[ Diode D2 ]----+      |---> [LC BPF @ fc] ---> DSB-SC Out
   m(t) ------( Center-tap )---------+
```
- **Operation:**
  - Two identical nonlinear devices (diodes or FETs) are arranged in a **balanced push-pull** configuration.
  - Carrier $c(t)$ drives both branches in phase, while message $m(t)$ drives them $180^\circ$ out of phase:
    - $v_1 = c(t) + m(t)$, $v_2 = c(t) - m(t)$.
  - Using square-law response $i = a_1 v + a_2 v^2$:
    - $i_1 = a_1(c + m) + a_2(c^2 + 2cm + m^2)$
    - $i_2 = a_1(c - m) + a_2(c^2 - 2cm + m^2)$
  - Taking the differential output $i_{\text{out}} = i_1 - i_2$, the $a_1 c$ and $a_2(c^2 + m^2)$ terms cancel:
    $$i_{\text{out}} = (a_1 c + a_1 m + a_2 c^2 + 2a_2 cm + a_2 m^2) - (a_1 c - a_1 m + a_2 c^2 - 2a_2 cm + a_2 m^2) = 2a_1 m(t) + 4a_2 c(t)m(t)$$
  - An LC bandpass filter tuned to $f_c$ rejects the low-frequency baseband term $2a_1 m(t)$, leaving only **$4a_2 c(t)m(t)$ (DSB-SC)**.

#### 27. **(p. 10, 02 — CT-02, 22 Series, Sec C (Sarwar Sir))** Design suitable systems which will generate narrowband FM and narrowband PM signals. (N.B.- Provide only figures and equations of the systems).
*(Exact duplicate also on: p. 13, Q.2. (CT-02, 20 Series, Sec B))*
- **Narrowband PM (NBPM) System:**
  ```
  m(t) ---> [Balanced Modulator] ---> (-90 deg shift or sin wc*t) ---> (+) ---> s_NBPM(t)
                   ^                                                     ^
                   |                                                     |
  A_c cos(wc*t) ---+------------------[ -90 deg ]---> (-A_c sin wc*t)    |
                   +-----------------------------------------------------+
  ```
  - **Equation:** $s_{\text{NBPM}}(t) \approx A_c\cos(\omega_c t) - A_c k_p m(t)\sin(\omega_c t)$ (valid for $|k_p m(t)| \ll 1\text{ rad}$).
- **Narrowband FM (NBFM) System (Armstrong Method):**
  ```
  m(t) ---> [Integrator] ---> [Balanced Modulator] ---> (+) ---> s_NBFM(t)
                                     ^                   ^
                                     |                   |
  A_c cos(wc*t) ----[ -90 deg ]------+                   |
       |                                                 |
       +-------------------------------------------------+
  ```
  - **Equation:** $s_{\text{NBFM}}(t) \approx A_c\cos(\omega_c t) - A_c k_f \left(\int m(t)\,dt\right)\sin(\omega_c t)$ (valid for $\left|k_f \int m(t)\,dt\right| \ll 1\text{ rad}$).

#### 28. **(p. 12, Q.1. — CT-01, 20 Series, Sec B)** **[figure Involved]** In the following system, $V_m = 10\sin(2\pi 1500t)$ and $V_c = 15\sin(2\pi 10^5 t)$. Apply the obtained knowledge in this course to find out $V_0$. Also analyze the waveshapes and frequency spectrum of $V_0$.

   ![[attachments/fig_p12_q_1.png]]

- **System Identification:** This is a **Square-Law AM Modulator** ($V_c$ and $V_m$ summed with DC bias, passed through a nonlinear diode and an LC tuned BPF centered at $f_c = 100\text{ kHz}$).
- **Given:** $V_m = 10\sin(2\pi \cdot 1500t)$ ($f_m = 1.5\text{ kHz}$), $V_c = 15\sin(2\pi \cdot 10^5 t)$ ($f_c = 100\text{ kHz}$).
- **Output Expression $V_0$:**
  - Input to diode: $v_i(t) = V_c + V_m$.
  - Diode current: $i(t) = a_1 v_i + a_2 v_i^2 = a_1(V_c + V_m) + a_2(V_c^2 + 2V_c V_m + V_m^2)$.
  - Expanding the cross and squared terms:
    - $a_2 V_c^2 = \frac{a_2 A_c^2}{2}[1 - \cos(2\pi \cdot 2f_c t)]$ (DC and $2f_c = 200\text{ kHz}$)
    - $a_2 V_m^2 = \frac{a_2 A_m^2}{2}[1 - \cos(2\pi \cdot 2f_m t)]$ (DC and $2f_m = 3\text{ kHz}$)
    - $a_1 V_m$ (baseband $f_m = 1.5\text{ kHz}$)
  - The LC tank tuned to $f_c = 100\text{ kHz}$ rejects DC, $f_m$, $2f_m$, and $2f_c$, passing only $a_1 V_c + 2a_2 V_c V_m$ across load $R_L$:
    $$V_0(t) = R_L\left[a_1 A_c + 2a_2 A_c A_m\sin(2\pi \cdot 1500t)\right]\sin(2\pi \cdot 10^5 t) = k\left[1 + \mu\sin(2\pi \cdot 1500t)\right]\sin(2\pi \cdot 10^5 t)$$
    where $k = a_1 R_L A_c$ and $\mu = \frac{2a_2 A_m}{a_1}$ (with $A_m = 10\text{ V}$, $A_c = 15\text{ V}$; normalized $\mu = \frac{10}{15} = 0.667$ if $\frac{2a_2}{a_1} = \frac{1}{A_c}$).
- **Waveshape:** A $100\text{ kHz}$ sine carrier whose envelope varies sinusoidally at $1.5\text{ kHz}$ (no phase reversal for $\mu < 1$).
- **Frequency Spectrum:** Three spectral lines:
  - **LSB:** $f_c - f_m = 100 - 1.5 = \mathbf{98.5\text{ kHz}}$
  - **Carrier:** $f_c = \mathbf{100\text{ kHz}}$
  - **USB:** $f_c + f_m = 100 + 1.5 = \mathbf{101.5\text{ kHz}}$
  - **Bandwidth:** $BW = 2f_m = \mathbf{3\text{ kHz}}$.

#### 29. **(p. 14, Q.2 (c) — Odd Semester Exam 2023 (20 Series))** The modulator part of an AM transmitter system is the most crucial one. Design an AM modulator with proper circuit diagrams and mathematically demonstrate how the illustrated system is generating AM wave.
*(Exact duplicate also on: p. 2, (c) [AM] (Topic-Wise PYQ, Series 20))*
- **Design (Square-Law Diode AM Modulator):**
  - **Circuit:** Message $v_m(t)$ and carrier $v_c(t)$ are connected in series with a DC bias to a nonlinear diode, whose output feeds a parallel **LC tank circuit** tuned to $f_c$ (with $BW \ge 2f_m$).
  - *(Diagram is identical to `fig_p12_q_1.png` in Q.28 above.)*
- **Mathematical Demonstration:**
  1. Summed input: $v_1(t) = A_c\cos(\omega_c t) + m(t)$.
  2. Nonlinear diode characteristic: $i(t) = a_1 v_1(t) + a_2 v_1^2(t)$.
     $$i(t) = a_1 A_c\cos(\omega_c t) + a_1 m(t) + a_2 A_c^2\cos^2(\omega_c t) + 2a_2 A_c m(t)\cos(\omega_c t) + a_2 m^2(t)$$
     Using $\cos^2(\omega_c t) = \frac{1 + \cos(2\omega_c t)}{2}$, the $a_2 A_c^2\cos^2(\omega_c t)$ term lies at DC and $2\omega_c$.
  3. The LC bandpass filter centered at $\omega_c$ rejects DC, $m(t)$, $m^2(t)$, and $2\omega_c$, passing only the $\omega_c$ and $\omega_c \pm \omega_m$ terms across $R_L$:
     $$v_{\text{AM}}(t) = R_L\left[a_1 A_c + 2a_2 A_c m(t)\right]\cos(\omega_c t) = a_1 R_L A_c\left[1 + \frac{2a_2}{a_1}m(t)\right]\cos(\omega_c t)$$
  4. Defining $k_a = \frac{2a_2}{a_1}$, this matches the standard AM wave $A'_c[1 + k_a m(t)]\cos(\omega_c t)$.

#### 30. **(p. 14, Q.3 (a) — Odd Semester Exam 2023 (20 Series))** Draw a suitable circuit diagram that contains a varactor diode to generate an FM signal and mathematically show how FM is obtained.
*(Exact duplicate also on: p. 3, Q.3 (a) (Topic-Wise PYQ, Series 20))*
- **Circuit Diagram (Direct FM Varactor Modulator):**
```
   m(t) ---> [RFC] ---+--- [Varactor Diode Cv] ---+
                      |                           |
                    [C_b] (coupling)              |
                      |                           |
                      +----[ L ]----[ C_0 ]-------+---> FM Tank Oscillator
```
  (Reverse DC bias $V_0$ is applied across the varactor diode in parallel with the LC tank of an oscillator.)
- **Mathematical Derivation:**
  1. Varactor junction capacitance varies with reverse bias $V_r(t) = V_0 - m(t)$:
     $$C_v(t) = C_d + \Delta C \cdot m(t)$$
  2. Total tank capacitance is $C(t) = C_{\text{eq}} + \Delta C \cdot m(t)$, where $C_{\text{eq}} = C_0 + C_d$.
  3. Instantaneous oscillation frequency:
     $$f_i(t) = \frac{1}{2\pi\sqrt{L C(t)}} = \frac{1}{2\pi\sqrt{L C_{\text{eq}}\left(1 + \frac{\Delta C}{C_{\text{eq}}}m(t)\right)}} = f_c\left(1 + \frac{\Delta C}{C_{\text{eq}}}m(t)\right)^{-1/2}$$
  4. For small capacitance variation ($\Delta C \ll C_{\text{eq}}$), binomial expansion $(1+x)^{-1/2} \approx 1 - \frac{1}{2}x$ gives:
     $$f_i(t) \approx f_c\left(1 - \frac{\Delta C}{2C_{\text{eq}}}m(t)\right) = f_c + k_f m(t)$$
     Thus, instantaneous frequency varies linearly with $m(t)$, generating an **FM wave**.
