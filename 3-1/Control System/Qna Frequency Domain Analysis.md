# EEE 3105 — Frequency Domain Analysis (QnA)

**Syllabus:** Introduction of frequency response, Bode diagram, Polar plot, Nyquist Plot, and Nichols chart.

> **Questions:** [[Q Frequency Domain Analysis]]

---

### **Introduction to Frequency Response & Specifications**

> [!abstract]- Core Concepts: Introduction to Frequency Response & Specifications
> - **Frequency Response:** Steady-state response of an LTI system to a sinusoidal input $r(t) = A\sin(\omega t)$ as $\omega$ varies from $0$ to $\infty$, characterized by magnitude $|G(j\omega)|$ and phase $\angle G(j\omega)$.
> - **Crossover Frequencies:**
>   - **Gain Crossover Frequency ($\omega_{gc}$):** Frequency where $|G(j\omega_{gc})H(j\omega_{gc})| = 1$ ($0\text{ dB}$).
>   - **Phase Crossover Frequency ($\omega_{pc}$):** Frequency where $\angle G(j\omega_{pc})H(j\omega_{pc}) = -180^\circ$.
> - **Stability Margins:**
>   - **Gain Margin ($\text{GM}$):** $\text{GM} = \frac{1}{|G(j\omega_{pc})H(j\omega_{pc})|}$, or in dB: $\text{GM}_{\text{dB}} = -20\log_{10}|G(j\omega_{pc})H(j\omega_{pc})|$.
>   - **Phase Margin ($\text{PM}$):** $\text{PM} = 180^\circ + \angle G(j\omega_{gc})H(j\omega_{gc})$.
>   - For a minimum-phase system, **stable** iff $\text{GM} > 1$ ($\text{GM}_{\text{dB}} > 0\text{ dB}$) and $\text{PM} > 0^\circ$ (equivalently $\omega_{gc} < \omega_{pc}$).
> - **Non-Minimum Phase System:** Has at least one **RHP pole or RHP zero** (or time delay $e^{-sT}$), causing extra phase lag compared to a minimum-phase system with the same magnitude plot.

#### 1. **Page 6, Q.(37) (Handwritten Theory Questions List):** What is nonminium phase system?

- A **non-minimum phase system** is a transfer function $G(s)$ that has **one or more poles or zeros in the Right-Half $s$-Plane (RHP)** (or contains a pure time delay $e^{-sT}$).
- **Key property:** For a given magnitude response $|G(j\omega)|$, a non-minimum phase system exhibits a **larger negative phase shift** (more phase lag) than a minimum-phase system (whose poles and zeros all lie in the LHP).
- **Example:** $G(s) = \frac{1 - sT}{1 + sT}$ (zero at $s = +1/T$ in RHP; exhibits initial **undershoot** in step response).

#### 2. **Page 32, Q.7(b) (RUET 2023 Odd Semester (SECTION-B)):** Define: (i) Gain margin, (ii) Phase margin. *(Exact duplicate also on: Page 27, Row 2 (b) (Question Analysis Table (Year 20)))*

- **(i) Gain Margin ($\text{GM}$):** The factor by which the open-loop gain can be multiplied before the closed-loop system reaches the verge of instability (marginal stability). Measured at the **phase crossover frequency $\omega_{pc}$** (where $\angle G(j\omega_{pc})H(j\omega_{pc}) = -180^\circ$):
  $$\text{GM} = \frac{1}{|G(j\omega_{pc})H(j\omega_{pc})|}, \quad \text{GM}_{\text{dB}} = -20\log_{10}|G(j\omega_{pc})H(j\omega_{pc})|$$
- **(ii) Phase Margin ($\text{PM}$):** The amount of additional phase lag required at the **gain crossover frequency $\omega_{gc}$** (where $|G(j\omega_{gc})H(j\omega_{gc})| = 1$ or $0\text{ dB}$) to bring the system to the verge of instability:
  $$\text{PM} = 180^\circ + \angle G(j\omega_{gc})H(j\omega_{gc})$$

#### 3. **Page 34, Q.6(a) (RUET 2022 Odd Semester (SECTION-B)):** Write short notes on: (i) Gain margin, (ii) Phase margin, (iii) critically damped system, (iv) non-minimum phase system. *(Exact duplicate also on: Page 27, Row 3 (a) (Question Analysis Table (Year 19)))*

- **(i) Gain Margin & (ii) Phase Margin:** → *See answer to Q.2 above.*
- **(iii) Critically Damped System ($\zeta = 1$):** A 2nd-order system with two **real, repeated poles** at $s = -\omega_n$. It gives the **fastest possible non-oscillatory step response** without any overshoot ($M_p = 0\%$).
- **(iv) Non-Minimum Phase System:** → *See answer to Q.1 above.*

#### 4. **Page 37, Q.8(a) (RUET 2021 Odd Semester (SECTION-B)):** Define gain margin and phase margin. *(Exact duplicate also on: Page 28, Row 2 Q.8(a) (Question Analysis Table (Year 18)); Page 4, Q.(14) (Handwritten Theory Questions List))*

→ *Exact same as Q.2 above — see answer to Q.2.*

#### 5. **Page 39, Q.7(a) (RUET 2020 Odd Examination (SECTION-B)):** Define (i) phase margin and (ii) gain margin with net sketch. *(Exact duplicate also on: Page 28, Row 3 (a) (Question Analysis Table (Year 17)))*

→ *Definitions: see Q.2 above.*
- **Neat Sketch (Bode Plot Illustration):**
  - Plot Magnitude (dB) vs. $\log\omega$: mark $\omega_{gc}$ where curve crosses $0\text{ dB}$; at $\omega_{pc}$, the vertical distance from the magnitude curve up to $0\text{ dB}$ is $\text{GM}_{\text{dB}}$.
  - Plot Phase (deg) vs. $\log\omega$: mark $\omega_{pc}$ where curve crosses $-180^\circ$; at $\omega_{gc}$, the vertical distance from the phase curve down to $-180^\circ$ is $\text{PM}$.

#### 6. **Page 41, Q.8(b) (RUET 2018 Odd Semester (SECTION-B)):** Define frequency response. What are advantages of frequency response? *(Exact duplicate also on: Page 10, Row 3 (b) (Question Analysis Table (Year 15)); Page 6, Q.(36) (Handwritten Theory Questions List))*

- **Frequency Response:** The steady-state response of a system subjected to a sinusoidal input of variable frequency $\omega$, expressed as magnitude ratio $|G(j\omega)|$ and phase shift $\angle G(j\omega)$ vs. $\omega$.
- **Advantages:**
  1. **Experimental modeling:** Transfer function can be obtained directly from sinusoidal lab tests without knowing internal physics.
  2. **Relative stability:** Directly yields $\text{GM}$ and $\text{PM}$ (via Bode/Nyquist).
  3. **Handles time delays & non-rational plants:** Easily accommodates $e^{-sT}$ without approximation (unlike Routh-Hurwitz).
  4. **Easy controller/compensator design:** Loop shaping (lead/lag/PID) is straightforward on Bode plots.
  5. **Noise & bandwidth insight:** Clearly shows high-frequency noise attenuation and system bandwidth.

#### 7. **Page 41, Q.8(c) (RUET 2018 Odd Semester (SECTION-B)):** What is nonminimum phase system? *(Exact duplicate also on: Page 10, Row 3 (c) (Question Analysis Table (Year 15)))*

→ *Exact same as Q.1 above — see answer to Q.1.*

#### 8. **Page 43, Q.5(b) (RUET 2017 Odd Semester (SECTION-B)):** Define (i) Gain margin and (ii) Phase margin.

→ *Exact same as Q.2 above — see answer to Q.2.*

#### 9. **Page 44, Q.8(c) (RUET 2017 Odd Semester (Page 3)):** Define frequency response. Write down the advantages of frequency response.

→ *Exact same as Q.6 above — see answer to Q.6.*

#### 10. **Page 44, Q.8(d) (RUET 2017 Odd Semester (Page 3)):** Define the followings: (i) Nonminimum phase system (ii) Transition matrix (iii) corner frequency

- **(i) Non-minimum phase system:** → *See answer to Q.1 above.*
- **(ii) State Transition Matrix ($\Phi(t)$):** For $\dot{x} = Ax$, $\Phi(t) = e^{At} = \mathcal{L}^{-1}\{(sI - A)^{-1}\}$ maps the initial state $x(0)$ to the zero-input state $x(t) = \Phi(t)x(0)$.
- **(iii) Corner (Break) Frequency ($\omega_c$):** The frequency at which two straight-line asymptotes of a Bode magnitude plot intersect (e.g., for $(1 + s/\omega_c)^{\pm 1}$, $\omega_c = 1/T$), where the slope changes by $\pm 20\text{ dB/dec}$.

#### 11. **Page 46, Q.7(a) (RUET 2016 Odd Semester (SECTION-B)):** Define frequency response. What are the advantages of frequency response?

→ *Exact same as Q.6 above — see answer to Q.6.*

#### 12. **Page 56, Q.1 (CT-4/EEE/21-C):** Define Gain margin and Phase margin with a net sketch

→ *Exact same as Q.5 above — see answer to Q.5.*

#### 13. **Page 67, Q.1 (CT-02/20-Series/B-Section (20 B CT 4)):** Define Gain crossover frequency, phase crossover frequency, gain margin, and phase margin.

- **Gain Crossover Frequency ($\omega_{gc}$):** Frequency where $|G(j\omega)H(j\omega)| = 1$ ($0\text{ dB}$).
- **Phase Crossover Frequency ($\omega_{pc}$):** Frequency where $\angle G(j\omega)H(j\omega) = -180^\circ$.
- **Gain Margin & Phase Margin:** → *See answer to Q.2 above.*

---

### **Bode Diagram**

> [!abstract]- Core Concepts: Bode Diagram
> - **Standard Time-Constant Form:** $G(j\omega) = \frac{K \prod (1 + j\omega/\omega_{zi}) \cdots}{(j\omega)^N \prod (1 + j\omega/\omega_{pk}) \prod [1 + j2\zeta(\omega/\omega_n) - (\omega/\omega_n)^2]}$
> - **Asymptotic Magnitude Rules ($20\log_{10}|G(j\omega)|$ in dB):**
>   - Gain $K$: horizontal line at $20\log_{10} K\text{ dB}$.
>   - $(j\omega)^{\pm N}$: straight line of slope $\pm 20N\text{ dB/dec}$ passing through $0\text{ dB}$ at $\omega = 1$ (or $20\log_{10}K$ at $\omega=1$).
>   - First-order zero/pole $(1 + j\omega/\omega_c)^{\pm 1}$: slope changes by $\pm 20\text{ dB/dec}$ at $\omega = \omega_c$.
>   - Second-order zero/pole: slope changes by $\pm 40\text{ dB/dec}$ at $\omega = \omega_n$.
> - **Stability from Bode Plot (minimum-phase):**
>   - **Stable:** $\text{GM}_{\text{dB}} > 0\text{ dB}$ and $\text{PM} > 0^\circ$ ($\omega_{gc} < \omega_{pc}$).
>   - **Marginally Stable:** $\text{GM}_{\text{dB}} = 0\text{ dB}$ and $\text{PM} = 0^\circ$ ($\omega_{gc} = \omega_{pc}$).
>   - **Unstable:** $\text{GM}_{\text{dB}} < 0\text{ dB}$ or $\text{PM} < 0^\circ$ ($\omega_{gc} > \omega_{pc}$).

#### 14. **Page 7, Q.(41) (Handwritten Theory Questions List):** Write a note on Bode plot. How does it help design a system?

- **Bode Plot:** A pair of semi-log graphs—**Magnitude (in dB)** vs. $\log_{10}\omega$ and **Phase (in degrees)** vs. $\log_{10}\omega$—representing the frequency response $G(j\omega)H(j\omega)$.
- **How it helps in system design:**
  1. **Logarithmic addition:** Multiplying transfer functions becomes simple **graphical addition** of dB magnitudes and angles.
  2. **Gain adjustment:** Changing gain $K$ simply shifts the magnitude plot vertically without changing the phase plot.
  3. **Direct margin reading:** $\omega_{gc}, \omega_{pc}, \text{GM}, \text{PM}$ are read directly to assess relative stability.
  4. **Compensator design:** Lead, lag, or PID compensators can be shaped directly to meet steady-state error ($K_p, K_v, K_a$) and phase margin specs.

#### 15. **Page 27, Row 1 (Question Analysis Table (Year 21)):** For control system design purpose check the stability of the following system using Bode-plot: $G(s) = \frac{50}{s(1+0.25s)(1+0.1s)}$

- **Time-constant form:** $G(j\omega) = \frac{50}{j\omega(1 + j\omega/4)(1 + j\omega/10)}$.
- **Corner frequencies:** $\omega_1 = 4\text{ rad/s}$, $\omega_2 = 10\text{ rad/s}$.
- **Asymptotic Magnitude:**
  - Initial slope ($< 4$): $-20\text{ dB/dec}$, passing through $20\log_{10}(50) = 33.98\text{ dB}$ at $\omega = 1$.
  - At $\omega = 4$: slope $\to -40\text{ dB/dec}$. At $\omega = 10$: slope $\to -60\text{ dB/dec}$.
- **Phase:** $\phi(\omega) = -90^\circ - \tan^{-1}(\omega/4) - \tan^{-1}(\omega/10)$.
- **Exact Crossovers & Margins:**
  - **Phase crossover ($\phi = -180^\circ$):** $\tan^{-1}(\omega/4) + \tan^{-1}(\omega/10) = 90^\circ \implies \frac{\omega}{4}\cdot\frac{\omega}{10} = 1 \implies \omega^2 = 40 \implies \omega_{pc} = \sqrt{40} \approx \mathbf{6.325\text{ rad/s}}$.
  - At $\omega_{pc} = 6.325$: $|G(j\omega_{pc})| = \frac{50}{\sqrt{40}\sqrt{1+40/16}\sqrt{1+40/100}} = \frac{50}{6.325\sqrt{3.5}\sqrt{1.4}} = 3.571 \implies \mathbf{\text{GM} = -20\log_{10}(3.571) = -11.06\text{ dB}}$.
  - **Gain crossover ($|G(j\omega_{gc})| = 1$):** $\frac{50}{\omega\sqrt{1+(\omega/4)^2}\sqrt{1+(\omega/10)^2}} = 1 \implies \omega_{gc} \approx \mathbf{11.20\text{ rad/s}}$.
  - Phase at $\omega_{gc}$: $\phi(11.20) = -90^\circ - \tan^{-1}(2.80) - \tan^{-1}(1.12) = -90^\circ - 70.35^\circ - 48.24^\circ \approx -208.6^\circ \implies \mathbf{\text{PM} = 180^\circ - 208.6^\circ = -28.6^\circ}$.
- **Conclusion:** Since $\text{GM} < 0\text{ dB}$ and $\text{PM} < 0^\circ$ ($\omega_{gc} > \omega_{pc}$), the closed-loop system is **Unstable**.

#### 16. **Page 32, Q.7(c) (RUET 2023 Odd Semester (SECTION-B)):** Draw the Bode diagram of the following system. Is this system stable or not? $G(s) = \frac{10(s+3)}{s(s+2)(s^2+s+2)}.$ *(Exact duplicate also on: Page 41, Q.8(a) (RUET 2018 Odd Semester (SECTION-B)); Page 27, Row 2 (c) (Question Analysis Table (Year 20)); Page 28, Row 4 (a) (Question Analysis Table (Year 15)))*

- **Time-constant form:** Factor out constants $\frac{10(3)(1 + s/3)}{s(2)(1 + s/2)(2)(1 + 0.5s + 0.5s^2)} \implies K = \frac{30}{4} = 7.5$:
  $$G(j\omega) = \frac{7.5\left(1 + j\frac{\omega}{3}\right)}{j\omega\left(1 + j\frac{\omega}{2}\right)\left(1 + j0.5\frac{\omega}{\sqrt{2}} - \left(\frac{\omega}{\sqrt{2}}\right)^2\right)}$$
- **Parameters:** $K = 7.5$ ($20\log_{10}7.5 = 17.5\text{ dB}$ at $\omega=1$); quadratic pole $\omega_n = \sqrt{2} \approx 1.414\text{ rad/s}$ ($\zeta = \frac{1}{2\sqrt{2}} \approx 0.354$); simple pole $\omega_p = 2\text{ rad/s}$; zero $\omega_z = 3\text{ rad/s}$.
- **Asymptotic Magnitude Slopes:** $-20\text{ dB/dec}$ ($\omega < 1.414$) $\to -60\text{ dB/dec}$ ($1.414 < \omega < 2$) $\to -80\text{ dB/dec}$ ($2 < \omega < 3$) $\to -60\text{ dB/dec}$ ($\omega > 3$).
- **Crossovers & Margins:**
  - Phase: $\phi(\omega) = -90^\circ + \tan^{-1}(\omega/3) - \tan^{-1}(\omega/2) - \tan^{-1}\!\left(\frac{\omega/2}{1 - \omega^2/2}\right)$.
  - Solving $\phi(\omega_{pc}) = -180^\circ$ gives $\omega_{pc} \approx \mathbf{1.331\text{ rad/s}}$, where $|G(j1.331)| = 7.603 \implies \mathbf{\text{GM} = -20\log_{10}(7.603) = -17.62\text{ dB}}$.
  - Solving $|G(j\omega_{gc})| = 1$ gives $\omega_{gc} \approx \mathbf{2.493\text{ rad/s}}$, where $\phi(2.493) = -250.9^\circ \implies \mathbf{\text{PM} = 180^\circ - 250.9^\circ = -70.9^\circ}$.
- **Conclusion:** Since $\text{GM} < 0\text{ dB}$ and $\text{PM} < 0^\circ$, the system is **Unstable**.

#### 17. **Page 35, Q.7(b) (RUET 2022 Odd Semester (Page 3 of 3)):** For control system design purpose, check the stability of the following system using Bode Plot: $G(s) = \frac{1000}{(1+0.1s)(1+0.001s)}$ *(Exact duplicate also on: Page 27, Row 4 (b) (Question Analysis Table (Year 19)))*

- **Time-constant form:** $G(j\omega) = \frac{1000}{(1 + j\omega/10)(1 + j\omega/1000)}$.
- **Asymptotic Magnitude:**
  - DC gain: $20\log_{10}(1000) = \mathbf{60\text{ dB}}$ ($0\text{ dB/dec}$ for $\omega < 10$).
  - At $\omega_1 = 10\text{ rad/s}$: slope $\to -20\text{ dB/dec}$.
  - At $\omega_2 = 1000\text{ rad/s}$: slope $\to -40\text{ dB/dec}$.
- **Phase:** $\phi(\omega) = -\tan^{-1}(\omega/10) - \tan^{-1}(\omega/1000)$. Since $\phi(\omega) > -180^\circ$ for all finite $\omega$, **$\omega_{pc}$ does not exist ($\text{GM} = +\infty\text{ dB}$)**.
- **Gain crossover ($|G(j\omega_{gc})| = 1$):** $\frac{1000}{\sqrt{1+(\omega/10)^2}\sqrt{1+(\omega/1000)^2}} = 1 \implies \omega_{gc} \approx \mathbf{3084\text{ rad/s}}$.
  - $\phi(3084) = -\tan^{-1}(308.4) - \tan^{-1}(3.084) = -89.81^\circ - 72.03^\circ = -161.85^\circ \implies \mathbf{\text{PM} = 180^\circ - 161.85^\circ = +18.15^\circ > 0^\circ}$.
- **Conclusion:** System is **Stable**.

#### 18. **Page 35, Q.7(c) (RUET 2022 Odd Semester (Page 3 of 3)):** Evaluate the transfer function from the following asymptotic log-magnitude plot. **[figure Involved]** *(Exact duplicate also on: Page 27, Row 5 (Fig. 7c) (Question Analysis Table (Year 19)))*

![[attachments/fig_p35_q_7_c.png]]

- **Corner 1 ($\omega_1$):**
  - Initial slope is $-20\text{ dB/dec}$ $\implies$ **pole at origin** ($1/s$).
  - At $\omega_1$, mag is $36\text{ dB}$, slope changes to $-40\text{ dB/dec}$ (pole at $\omega_1$).
  - Crosses $0\text{ dB}$ at $\omega = 4$: $36 - 0 = 40\log_{10}(4/\omega_1) \implies 4/\omega_1 = 10^{0.9} = 7.943 \implies \mathbf{\omega_1 \approx 0.504\text{ rad/s}}$.
  - Gain $K$: $20\log_{10}(K/\omega_1) = 36 \implies K = 0.504 \times 10^{1.8} \approx \mathbf{31.8}$ (approx. $32$).
- **Corner 2 ($\omega_2$) & Corner 3 ($\omega_3$):**
  - *(Note: The figure labels the slope between $\omega_2$ and $\omega_3$ as $-30\text{ dB/dec}$ and after $\omega_3$ as $-60\text{ dB/dec}$, which are non-integer multiples of $20\text{ dB/dec}$—likely a print typo for $-20\text{ dB/dec}$ and $-40\text{ dB/dec}$ as in Q.31.)*
  - Using standard asymptotic steps (zero at $\omega_2$, pole at $\omega_3$), the general form is:
    $$G(s) = \frac{K(1 + s/\omega_2)}{s(1 + s/\omega_1)(1 + s/\omega_3)} \approx \frac{31.8(1 + s/\omega_2)}{s(1 + s/0.504)(1 + s/\omega_3)}$$
  - *(With $\omega_2$ and $\omega_3$ determined once the exact intersection dB level at $\omega_2$ is specified; at $\omega_3$, mag $= -21\text{ dB}$.)*

#### 19. **Page 37, Q.7(b) (RUET 2021 Odd Semester (SECTION-B)):** Draw the asymptotic Bode diagram of the system: $G(j\omega) = \frac{6\left\{1 + j\left(\frac{\omega}{2}\right)\right\}}{j\omega(1+j2\omega)\left\{1 + j0.4\left(\frac{\omega}{8}\right) - \left(\frac{\omega}{8}\right)^2\right\}}$ Determine whether the system is stable or not? *(Exact duplicate also on: Page 27, Row 6 (b) (p.27-28) (Question Analysis Table (Year 18)))*

- **Corner Frequencies:**
  - Gain $K = 6 \implies 20\log_{10}(6) = \mathbf{15.56\text{ dB}}$ at $\omega = 1$ (extended initial line).
  - Pole at $\omega_{p1} = 1/2 = \mathbf{0.5\text{ rad/s}}$ ($-20 \to -40\text{ dB/dec}$).
  - Zero at $\omega_{z1} = \mathbf{2\text{ rad/s}}$ ($-40 \to -20\text{ dB/dec}$).
  - Quadratic pole at $\omega_n = \mathbf{8\text{ rad/s}}$, $\zeta = 0.2$ ($-20 \to -60\text{ dB/dec}$).
- **Crossovers & Margins:**
  - Phase: $\phi(\omega) = -90^\circ - \tan^{-1}(2\omega) + \tan^{-1}(\omega/2) - \tan^{-1}\!\left(\frac{0.05\omega}{1 - (\omega/8)^2}\right)$.
  - Solving $|G(j\omega_{gc})| = 1$ gives $\omega_{gc} \approx \mathbf{2.14\text{ rad/s}}$; $\phi(2.14) = -90^\circ - 76.87^\circ + 46.93^\circ - 6.55^\circ = -126.5^\circ \implies \mathbf{\text{PM} = 180^\circ - 126.5^\circ = +53.5^\circ > 0^\circ}$.
  - Solving $\phi(\omega_{pc}) = -180^\circ$ gives $\omega_{pc} \approx \mathbf{7.70\text{ rad/s}}$; $|G(j7.70)| = 0.5125 \implies \mathbf{\text{GM} = -20\log_{10}(0.5125) = +5.81\text{ dB} > 0\text{ dB}}$.
- **Conclusion:** Since both $\text{GM} > 0\text{ dB}$ and $\text{PM} > 0^\circ$, the system is **Stable**.

#### 20. **Page 39, Q.7(b) (RUET 2020 Odd Examination (SECTION-B)):** Draw the bode diagram for the following system and also determine (i) gain and phase cross over frequency, (ii) gain and phase margins, and (iii) stability of the system. $G(j\omega) = \frac{100(s+10)}{s(s+0.5)(4s+1)^2}; \quad H(s) = 1.$ *(Exact duplicate also on: Page 28, Row 3 (b) (Question Analysis Table (Year 17)))*

- **Time-constant form:** Factor out constants $\frac{100(10)(1 + s/10)}{s(0.5)(1 + s/0.5)(1 + 4s)^2} \implies K = \frac{1000}{0.5} = 2000$:
  $$G(j\omega) = \frac{2000(1 + j\omega/10)}{j\omega(1 + j\omega/0.5)(1 + j\omega/0.25)^2}$$
- **Corners:** $K = 2000$ ($20\log_{10}2000 = 66.02\text{ dB}$ at $\omega=1$); double pole at $\omega = 0.25$; simple pole at $\omega = 0.5$; zero at $\omega = 10$.
- **(i) Crossover Frequencies:**
  - Solving $|G(j\omega_{gc})| = 1$ gives $\mathbf{\omega_{gc} \approx 2.82\text{ rad/s}}$.
  - Solving $\phi(\omega) = -90^\circ + \tan^{-1}(\omega/10) - \tan^{-1}(2\omega) - 2\tan^{-1}(4\omega) = -180^\circ$ gives $\mathbf{\omega_{pc} \approx 0.179\text{ rad/s}}$.
- **(ii) Margins:**
  - At $\omega_{pc} = 0.179$: $|G(j0.179)| \approx 6934 \implies \mathbf{\text{GM} = -20\log_{10}(6934) \approx -76.8\text{ dB}}$.
  - At $\omega_{gc} = 2.82$: $\phi(2.82) = -90^\circ + 15.75^\circ - 79.95^\circ - 2(84.93^\circ) = -324.1^\circ \implies \mathbf{\text{PM} = 180^\circ - 324.1^\circ \approx -144.1^\circ}$.
- **(iii) Stability:** Since $\text{GM} < 0\text{ dB}$ and $\text{PM} < 0^\circ$ ($\omega_{gc} > \omega_{pc}$), the system is **Unstable**.

#### 21. **Page 43, Q.6(a) (RUET 2017 Odd Semester (SECTION-B)):** Write a note on Bode plot. How does it help of system design?

→ *Exact same as Q.14 above — see answer to Q.14.*

#### 22. **Page 43, Q.6(b) (RUET 2017 Odd Semester (SECTION-B)):** Draw the Bode diagram of the following system where feedback is unity. $G(s) = \frac{50}{s(1+0.25s)(1+0.1s)}$ Check the stability of the system

→ *Exact same system as Q.15 above — see answer to Q.15 ($\omega_{pc} = 6.325$, $\text{GM} = -11.06\text{ dB}$, $\omega_{gc} = 11.20$, $\text{PM} = -28.6^\circ$; Unstable).*

#### 23. **Page 46, Q.5(b) (RUET 2016 Odd Semester (SECTION-B)):** Draw the Bode plots for the following system Where, $G(s) = \frac{K(s+3)}{s(s+1)(s+2)}$. **[figure Involved]**

![[attachments/fig_p46_q_5_b.png]]

- **Time-constant form:** $G(j\omega) = \frac{1.5K(1 + j\omega/3)}{j\omega(1 + j\omega)(1 + j\omega/2)}$.
- **Corners & Slopes:**
  - Initial slope: $-20\text{ dB/dec}$, passing through $20\log_{10}(1.5K)$ at $\omega = 1$.
  - $\omega = 1\text{ rad/s}$ (pole): slope $\to -40\text{ dB/dec}$.
  - $\omega = 2\text{ rad/s}$ (pole): slope $\to -60\text{ dB/dec}$.
  - $\omega = 3\text{ rad/s}$ (zero): slope $\to -40\text{ dB/dec}$.
- **Phase:** $\phi(\omega) = -90^\circ - \tan^{-1}(\omega) - \tan^{-1}(\omega/2) + \tan^{-1}(\omega/3)$ (starts at $-90^\circ$, approaches $-180^\circ$ as $\omega \to \infty$).

#### 24. **Page 46, Q.6(b) (RUET 2016 Odd Semester (SECTION-B)):** Find the transfer function $G(s)$ from the following magnitude plot. **[figure Involved]**

![[attachments/fig_p46_q_6_b.png]]

- **Initial flat region ($\omega < 5$):** Slope $= 0\text{ dB/dec}$ at $100\text{ dB}$ $\implies$ Type 0, $20\log_{10} K = 100 \implies \mathbf{K = 10^5}$.
- **At $\omega = 5$:** Slope $0 \to -20\text{ dB/dec}$ $\implies$ 1 pole at $\omega = 5$: $(1 + s/5)$.
- **At $\omega = 40$:** Slope $-20 \to -60\text{ dB/dec}$ ($\Delta = -40\text{ dB/dec}$) $\implies$ **double pole** at $\omega = 40$: $(1 + s/40)^2$.
- **At $\omega = 100$:** Slope $-60 \to -80\text{ dB/dec}$ ($\Delta = -20\text{ dB/dec}$) $\implies$ 1 pole at $\omega = 100$: $(1 + s/100)$.
- **Transfer Function:**
  $$G(s) = \frac{10^5}{\left(1 + \frac{s}{5}\right)\left(1 + \frac{s}{40}\right)^2\left(1 + \frac{s}{100}\right)}$$

#### 25. **Page 46, Q.7(b) (RUET 2016 Odd Semester (SECTION-B)):** What is corner frequency? *(Exact duplicate also on: Page 7, Q.(43) (Handwritten Theory Questions List))*

→ *See Q.10(iii) above.*

#### 26. **Page 46, Q.7(c) (RUET 2016 Odd Semester (SECTION-B)):** Draw the bode diagram of the following system. Is this system stable or not? $G(s) = \frac{4\left(1 + \frac{s}{2}\right)}{s(1+2s)\left[1 + 0.4\left(\frac{s}{8}\right) + \left(\frac{s}{8}\right)^2\right]}$

- Same corner frequencies as Q.19 ($\omega_{p1}=0.5, \omega_{z1}=2, \omega_n=8$), except $K = 4$ ($12.04\text{ dB}$ at $\omega = 1$).
- **Crossovers & Margins:**
  - $\omega_{gc} \approx \mathbf{1.59\text{ rad/s}}$, $\mathbf{\text{PM} \approx +51.2^\circ > 0^\circ}$.
  - $\omega_{pc} \approx \mathbf{7.70\text{ rad/s}}$, $\mathbf{\text{GM} \approx +9.33\text{ dB} > 0\text{ dB}}$.
- **Conclusion:** System is **Stable**.

#### 27. **Page 51, Q.8(a) (RUET 2014 3rd Year 6th Semester (SECTION-B)):** Draw the bode diagram for the following system and also determine (i) gain and phase cross over frequencies, (ii) the gain margin and phase margin, (iii) the stability of the system. $G(s)H(s) = \frac{20(s+20)}{s(2s+1)(s^2+4s+2)}$ [Note: numerator/constant term partially faded in scan]

- **Time-constant form:** $\frac{20(20)(1+s/20)}{s(1+2s)(2)(1+2s+0.5s^2)} \implies G(s)H(s) = \frac{200(1 + s/20)}{s(1 + s/0.5)(1 + 2s + 0.5s^2)}$.
- **Corners:** $K = 200$ ($46.02\text{ dB}$ at $\omega=1$); pole at $\omega = 0.5$; quadratic pole at $\omega_n = \sqrt{2} \approx 1.414\text{ rad/s}$ ($\zeta = \sqrt{2} = 1.414$, overdamped: poles at $-0.586, -3.414$); zero at $\omega = 20$.
- **(i) Crossovers:** Solving $|GH(j\omega_{gc})| = 1$ gives $\mathbf{\omega_{gc} \approx 3.44\text{ rad/s}}$; solving $\phi(\omega_{pc}) = -180^\circ$ gives $\mathbf{\omega_{pc} \approx 0.482\text{ rad/s}}$.
- **(ii) Margins:** At $\omega_{pc}$, $|GH| \approx 228.8 \implies \mathbf{\text{GM} = -20\log_{10}(228.8) \approx -47.2\text{ dB}}$; at $\omega_{gc}$, $\phi \approx -287.6^\circ \implies \mathbf{\text{PM} = 180^\circ - 287.6^\circ \approx -107.6^\circ}$.
- **(iii) Stability:** **Unstable** ($\text{GM} < 0\text{ dB}, \text{PM} < 0^\circ$).

#### 28. **Page 54, Q.8(a) (RUET 2013 3rd Year 6th Semester (Page 3)):** Draw the Bode plot for the transfer function $G(s) = \frac{50}{s(1+0.25s)(1+0.1s)}.$ From the graph determine: (i) Gain crossover frequency (ii) Phase crossover frequency (iii) Gain Margin and Phase Margin (iv) Stability of the system.

→ *Exact same system as Q.15 above — see answer to Q.15.*

#### 29. **Page 56, Q.2 (CT-4/EEE/21-C):** Consider the system is $G(s) = \frac{10(s+2)}{s(s+3)(s^2+16)}$ Draw the complete Bode Diagram. Find out the stability of this System

- **Time-constant form:** $G(j\omega) = \frac{0.4167(1 + j\omega/2)}{j\omega(1 + j\omega/3)[1 - (\omega/4)^2]}$.
- **Corners:** $K = \frac{20}{48} = 0.4167$ ($-7.60\text{ dB}$ at $\omega = 1$); zero at $\omega = 2$; pole at $\omega = 3$; undamped complex poles at $\omega_n = 4\text{ rad/s}$ ($\zeta = 0 \implies$ infinite resonant peak at $\omega = 4$, phase jumps by $-180^\circ$ at $\omega = 4$).
- **Stability:** Because $G(s)$ has **undamped $j\omega$-axis open-loop poles** at $s = \pm j4$ and multiple $0\text{ dB}$ crossings around $\omega = 4$ ($\omega_{gc} \approx 0.43, 3.69, 4.26\text{ rad/s}$), standard Bode margins are insufficient; checking the characteristic equation $s(s+3)(s^2+16) + 10(s+2) = s^4 + 3s^3 + 16s^2 + 58s + 20 = 0$ via Routh:
  - $s^4(1, 16, 20)$, $s^3(3, 58)$, $s^2(\frac{3(16) - 58}{3} = -\frac{10}{3}, \; 20)$, $s^1(\frac{(-10/3)(58) - 3(20)}{-10/3} = 76)$, $s^0(20)$.
  - 2 sign changes ($+3 \to -10/3 \to +76$) $\implies$ **Unstable** (2 RHP poles).

#### 30. **Page 64, Q.2 (CT#04 on EEE 3105 (Section: A)):** Using Bode plots, explain how to determine whether a dynamic system is stable, unstable, or marginally stable based on gain and phase margins.

- For a **minimum-phase** open-loop system:
  - **Stable:** Both $\text{GM} > 0\text{ dB}$ ($\text{GM} > 1$) and $\text{PM} > 0^\circ$ (equivalently $\omega_{gc} < \omega_{pc}$).
  - **Marginally Stable:** $\text{GM} = 0\text{ dB}$ ($\text{GM} = 1$) and $\text{PM} = 0^\circ$ ($\omega_{gc} = \omega_{pc}$).
  - **Unstable:** Either $\text{GM} < 0\text{ dB}$ or $\text{PM} < 0^\circ$ ($\omega_{gc} > \omega_{pc}$).

#### 31. **Page 66, Q.3 (CT-02/20-Series/B-Section):** Find out the transfer function from the following bode plot. **[figure Involved]**

![[attachments/fig_p66_q_3.png]]

- **Initial slope ($< \omega_1$):** $-20\text{ dB/dec}$ $\implies$ pole at origin ($1/s$).
- **At $\omega_1$:** Mag $= 36\text{ dB}$, slope $-20 \to -40\text{ dB/dec}$ (pole at $\omega_1$). Crosses $0\text{ dB}$ at $\omega = 4$:
  $$36 = 40\log_{10}(4/\omega_1) \implies \omega_1 = \frac{4}{10^{0.9}} \approx \mathbf{0.504\text{ rad/s}}$$
  $$K = 0.504 \times 10^{36/20} \approx \mathbf{31.8}$$
- **At $\omega_2$:** Slope $-40 \to -20\text{ dB/dec}$ $\implies$ zero at $\omega_2$.
- **At $\omega_3$:** Mag $= -21\text{ dB}$, slope $-20 \to -40\text{ dB/dec}$ $\implies$ pole at $\omega_3$.
- **Transfer Function:**
  $$G(s) = \frac{31.8\left(1 + \frac{s}{\omega_2}\right)}{s\left(1 + \frac{s}{0.504}\right)\left(1 + \frac{s}{\omega_3}\right)}$$

#### 32. **Page 67, Q.2 (CT-02/20-Series/B-Section (20 B CT 4)):** Consider the system $\frac{10(j\omega+2)}{j\omega(j\omega+0.5)[(j\omega)^2+16]}$ Draw the complete bode diagram and find out the stability of this system.

- **Time-constant form:** $\frac{10(2)(1+s/2)}{s(0.5)(1+s/0.5)(16)(1+s^2/16)} \implies G(j\omega) = \frac{2.5(1 + j\omega/2)}{j\omega(1 + j\omega/0.5)[1 - (\omega/4)^2]}$.
- **Corners:** $K = \frac{20}{8} = 2.5$ ($7.96\text{ dB}$ at $\omega = 1$); pole at $\omega = 0.5$; zero at $\omega = 2$; undamped complex poles at $\omega_n = 4$ ($\zeta = 0$, resonant spike at $\omega = 4$).
- **Stability:** At $\omega_{pc} \approx 4\text{ rad/s}$, $|G| \approx 259 \implies \text{GM} \approx -48.3\text{ dB} < 0\text{ dB}$, and at third $\omega_{gc} \approx 4.31\text{ rad/s}$, $\phi \approx -288.3^\circ \implies \text{PM} \approx -108.3^\circ < 0^\circ$ $\implies$ **Unstable** (confirmed by Routh on $s^4 + 0.5s^3 + 16s^2 + 18s + 20 = 0$: $s^2 = \frac{0.5(16)-18}{0.5} = -20 < 0$).

#### 33. **Page 67, Q.3 (CT-02/20-Series/B-Section (20 B CT 4)):** Find out the transfer function from the bode plot. **[figure Involved]**

![[attachments/fig_p67_q_3.png]]

→ *Same figure structure as Q.18 above — see answer to Q.18 ($K \approx 31.8, \omega_1 \approx 0.504\text{ rad/s}$).*

#### 34. **Page 68, Q.1 (CT-4/EEE/19-A):** Mention the importance of Bode plot?

→ *Very similar to Q.14 above — see answer to Q.14.*

#### 35. **Page 68, Q.2 (CT-4/EEE/19-A):** Consider the system is $G(s) = \frac{10(s+2)}{s(s+1)(s+3)(s+4)}$ Draw the complete Bode Diagram. Find out the stability of this System

- **Time-constant form:** $G(j\omega) = \frac{1.667(1 + j\omega/2)}{j\omega(1 + j\omega)(1 + j\omega/3)(1 + j\omega/4)}$.
- **Corners:** $K = \frac{20}{12} = 1.667$ ($4.44\text{ dB}$ at $\omega=1$); pole at $\omega=1$; zero at $\omega=2$; poles at $\omega=3, 4$.
- **Crossovers & Margins:**
  - Phase: $\phi(\omega) = -90^\circ + \tan^{-1}(\omega/2) - \tan^{-1}(\omega) - \tan^{-1}(\omega/3) - \tan^{-1}(\omega/4)$.
  - Solving $|G(j\omega_{gc})| = 1$ gives $\omega_{gc} \approx \mathbf{1.14\text{ rad/s}}$; $\phi(1.14) = -90^\circ + 29.6^\circ - 48.7^\circ - 20.8^\circ - 15.9^\circ = -145.7^\circ \implies \mathbf{\text{PM} = 180^\circ - 145.7^\circ = +34.3^\circ > 0^\circ}$.
  - Solving $\phi(\omega_{pc}) = -180^\circ$ gives $\omega_{pc} \approx \mathbf{2.57\text{ rad/s}}$; $|G(j2.57)| = 0.2441 \implies \mathbf{\text{GM} = -20\log_{10}(0.2441) = +12.25\text{ dB} > 0\text{ dB}}$.
- **Conclusion:** System is **Stable**.

#### 36. **Page 68, Q.3 (CT-4/EEE/19-A):** Find out the transfer function by using following curves **[figure Involved]**

![[attachments/fig_p68_q_3.png]]

- **Initial slope ($\omega < 1$):** $-20\text{ dB/dec}$ $\implies$ pole at origin ($1/s$). At $\omega = 1$, mag $= 40\text{ dB} \implies 20\log_{10} K = 40 \implies \mathbf{K = 100}$.
- **At $\omega = 1$:** Slope $-20 \to -40\text{ dB/dec}$ $\implies$ pole at $\omega = 1$: $(1 + s)$.
- **At $\omega = 20$:** Slope $-40 \to -60\text{ dB/dec}$ $\implies$ pole at $\omega = 20$: $(1 + s/20)$.
- **Transfer Function:**
  $$G(s) = \frac{100}{s(1 + s)(1 + s/20)} = \frac{2000}{s(s + 1)(s + 20)}$$

---

### **Polar Plot**

> [!abstract]- Core Concepts: Polar Plot
> - **Polar Plot:** Locus of $G(j\omega)H(j\omega) = |GH|\angle GH$ in the complex $G(j\omega)H(j\omega)$-plane as $\omega$ varies from $0$ to $\infty$.
> - **Key Checkpoints:**
>   1. **Start ($\omega \to 0^+$):** Type $N$ gives starting angle $-90^\circ N$ and magnitude $\to \infty$ (if $N \ge 1$) or $K$ (if $N = 0$).
>   2. **End ($\omega \to \infty$):** Excess poles $(n - m)$ gives ending angle $-90^\circ(n - m)$ and magnitude $\to 0$.
>   3. **Real/Imaginary Axis Crossings:** Set $\text{Im}[G(j\omega)] = 0$ (for real-axis crossing $\omega_{pc}$) and $\text{Re}[G(j\omega)] = 0$ (for imaginary-axis crossing).

#### 37. **Page 32, Q.8(c) (RUET 2023 Odd Semester (SECTION-B)):** Sketch polar plot for (i) $G(s) = \frac{K}{(1+sT_1)(1+sT_2)}$ and (ii) $G(s)H(s) = \frac{K}{s(s+1)(s+5)}$. *(Exact duplicate also on: Page 28, Row 7 (c) (Question Analysis Table (Year 20)))*

- **(i) $G(s) = \frac{K}{(1+sT_1)(1+sT_2)}$:**
  - $\omega = 0$: $G(j0) = K\angle 0^\circ$ (starts on $+$-real axis at $K$).
  - $\omega \to \infty$: $|G| \to 0$, $\angle G \to -180^\circ$ (approaches origin tangent to $-$-real axis).
  - Imaginary-axis crossing ($\angle G = -90^\circ$): $-\tan^{-1}(\omega T_1) - \tan^{-1}(\omega T_2) = -90^\circ \implies \omega T_1 \cdot \omega T_2 = 1 \implies \omega = \frac{1}{\sqrt{T_1 T_2}}$.
  - **Shape:** Smooth curve in Quadrants IV and III from $(K, 0)$ to $(0, 0)$ tangent to $-180^\circ$.
- **(ii) $G(s)H(s) = \frac{K}{s(s+1)(s+5)}$:**
  - Rationalize: $GH(j\omega) = \frac{K}{j\omega(1+j\omega)(5+j\omega)} = \frac{K}{-6\omega^2 + j\omega(5-\omega^2)} = \frac{-6K\omega^2 - jK\omega(5-\omega^2)}{36\omega^4 + \omega^2(5-\omega^2)^2}$.
  - $\omega \to 0^+$: $|GH| \to \infty$, $\angle GH \to -90^\circ$; vertical asymptote at $\text{Re}[GH] = \lim_{\omega \to 0^+} \frac{-6K}{36\omega^2 + (5 - \omega^2)^2} = -\frac{6K}{25} = -0.24K$.
  - $\omega \to \infty$: $|GH| \to 0$, $\angle GH \to -270^\circ$ ($+90^\circ$, approaches origin from $+$-imaginary axis).
  - Real-axis crossing ($\text{Im} = 0$): $5 - \omega^2 = 0 \implies \omega = \sqrt{5}$, $GH(j\sqrt{5}) = -\frac{K}{6(5)} = \mathbf{-\frac{K}{30}}$.

#### 38. **Page 35, Q.7(a) (RUET 2022 Odd Semester (Page 3 of 3)):** Sketch the Polar Plot for $G(s) = \frac{K}{s^2(1+sT)}$ *(Exact duplicate also on: Page 28, Row 8 (a) (Question Analysis Table (Year 19)))*

- Rationalize: $G(j\omega) = \frac{K}{-\omega^2(1+j\omega T)} = -\frac{K}{\omega^2(1+\omega^2 T^2)} + j\frac{KT}{\omega(1+\omega^2 T^2)}$.
- $\omega \to 0^+$: $|G| \to \infty$, $\angle G = -180^\circ - \tan^{-1}(\omega T) \to -180^\circ$ ($\text{Re} \to -\infty, \text{Im} \to +\infty$).
- $\omega \to \infty$: $|G| \to 0$, $\angle G \to -270^\circ$ ($+90^\circ$, approaches origin along $+j$ axis).
- **No real-axis crossing** for $0 < \omega < \infty$ ($\text{Im}[G] > 0$ strictly; phase stays between $-180^\circ$ and $-270^\circ$).
- **Shape:** Lies entirely in **Quadrant II**, sweeping from $(-\infty, +j\infty)$ into the origin along $+90^\circ$.

#### 39. **Page 37, Q.8(d) (RUET 2021 Odd Semester (SECTION-B)):** Sketch polar plot for $G(s) = \frac{K}{(1+sT_1)(1+sT_2)}$. *(Exact duplicate also on: Page 29, Row 2 (d) (Question Analysis Table (Year 18)))*

→ *Exact same as Q.37(i) above — see answer to Q.37(i).*

#### 40. **Page 41, Q.6(c) (RUET 2018 Odd Semester (SECTION-B)):** Sketch the polar plot of the following systems: (i) $G(s)H(s) = \frac{K}{s^2(Ts+1)}$, (ii) $G(s)H(s) = \frac{K}{(T_1 s + 1)(T_2 s + 1)}$. *(Exact duplicate also on: Page 29, Row 6 (c) (Question Analysis Table (Year 15)))*

→ *(i) is Q.38 above; (ii) is Q.37(i) above — see answers to Q.38 and Q.37(i).*

#### 41. **Page 44, Q.7(c) (RUET 2017 Odd Semester (Page 3)):** Sketch the poles plot of the followings:- (i) $G(s) = \frac{10(s+1)}{s+10}$; (ii) $G(s) = \frac{20s}{(s+1)(s+10)}$

- **(i) $G(s) = \frac{10(s+1)}{s+10}$ (Lead network):**
  - Rationalize: $G(j\omega) = \frac{10(1+j\omega)}{10+j\omega} = \frac{10[(10+\omega^2) + j9\omega]}{100+\omega^2}$ ($\text{Im} > 0$, lies in **Quadrant I**).
  - $\omega = 0$: $G(0) = 1\angle 0^\circ$; $\omega \to \infty$: $G(j\infty) = 10\angle 0^\circ$; max phase lead at $\omega = \sqrt{10}$.
  - **Shape:** Semicircle in Quadrant I from $(1, 0)$ to $(10, 0)$ with center $(5.5, 0)$ and radius $4.5$.
- **(ii) $G(s) = \frac{20s}{(s+1)(s+10)}$ (Bandpass):**
  - $G(j\omega) = \frac{j20\omega}{(10-\omega^2) + j11\omega}$.
  - $\omega = 0$: $G(0) = 0\angle +90^\circ$; $\omega \to \infty$: $G(j\infty) = 0\angle -90^\circ$.
  - Real-axis crossing ($10 - \omega^2 = 0$): $\omega = \sqrt{10}$, $G(j\sqrt{10}) = \frac{j20\sqrt{10}}{j11\sqrt{10}} = \frac{20}{11} \approx 1.818$.
  - **Shape:** Circle passing through $(0, 0)$ and $(1.818, 0)$, starting in Quadrant I ($+90^\circ$) and returning to origin in Quadrant IV ($-90^\circ$).

#### 42. **Page 49, Q.7(b) (RUET 2015/Old Semester (Section-B cont.)):** Sketch the polar plot of (i) $G(s) = \frac{10}{s(s+1)}$ (ii) $G(s) = \frac{20}{s(s+1)(s+2)}$

- **(i) $G(s) = \frac{10}{s(s+1)}$:**
  - $G(j\omega) = \frac{10}{-\omega^2 + j\omega} = \frac{-10}{\omega^2+1} - j\frac{10}{\omega(\omega^2+1)}$.
  - $\omega \to 0^+$: $|G| \to \infty$, $\angle G \to -90^\circ$, vertical asymptote at $\text{Re} = -10$.
  - $\omega \to \infty$: $|G| \to 0$, $\angle G \to -180^\circ$. Lies entirely in **Quadrant III**.
- **(ii) $G(s) = \frac{20}{s(s+1)(s+2)}$:**
  - $G(j\omega) = \frac{20}{-3\omega^2 + j\omega(2-\omega^2)}$.
  - $\omega \to 0^+$: $|G| \to \infty$, $\angle G \to -90^\circ$, vertical asymptote at $\text{Re} = \lim_{\omega\to 0^+} \frac{-60}{9\omega^2 + (2-\omega^2)^2} = -15$.
  - Real-axis crossing ($2 - \omega^2 = 0$): $\omega = \sqrt{2}$, $G(j\sqrt{2}) = -\frac{20}{3(2)} = \mathbf{-3.33}$.
  - $\omega \to \infty$: $|G| \to 0$, $\angle G \to -270^\circ$ ($+90^\circ$).

#### 43. **Page 54, Q.7(b) (RUET 2013 3rd Year 6th Semester (Page 3)):** Sketch the expected polar plot of $G_1(s) = \frac{K}{s(1+sT_1)(1+sT_2)}$ [and] $G_2(s) = \frac{K}{s^2(1+sT_1)(1+sT_2)}$

- **$G_1(s)$:** $G_1(j\omega) = \frac{K}{-\omega^2(T_1+T_2) + j\omega(1-\omega^2 T_1 T_2)}$. Starts at $\infty \angle -90^\circ$ ($\omega \to 0^+$), crosses negative real axis ($\text{Im}=0 \implies 1 - \omega^2 T_1 T_2 = 0$) at $\omega_{pc} = \frac{1}{\sqrt{T_1 T_2}}$ with value $-\frac{K T_1 T_2}{T_1 + T_2}$, and ends at $0 \angle -270^\circ$ ($\omega \to \infty$).
- **$G_2(s)$:** $\angle G_2 = -180^\circ - \tan^{-1}(\omega T_1) - \tan^{-1}(\omega T_2)$. Starts at $\infty \angle -180^\circ$ ($\omega \to 0^+$), sweeps through Quadrant II to cross the $+$-imaginary axis ($-270^\circ$) at $\omega = \frac{1}{\sqrt{T_1 T_2}}$, and ends in Quadrant I at $0 \angle -360^\circ = 0^\circ$ ($\omega \to \infty$, tangent to $+$-real axis).

#### 44. **Page 56, Q.3 (CT-4/EEE/21-C):** Draw the polar plot $\omega = -\infty$ to $\infty$ [for $G(s)$ in Q.2: $G(s) = \frac{10(s+2)}{s(s+3)(s^2+16)}$]

- For $\omega = 0^+ \to \infty$: Starts at $\infty \angle -90^\circ$; jumps to $\infty$ at $\omega = 4$ (due to $s^2 + 16 = 0$, phase jumps $-180^\circ$); ends at $0 \angle -270^\circ$.
- For $\omega = -\infty \to 0^-$: Exact **mirror image across the real axis** ($G(-j\omega) = \overline{G(j\omega)}$).

---

### **Nyquist Plot & Nyquist Stability Criterion**

> [!abstract]- Core Concepts: Nyquist Plot & Nyquist Stability Criterion
> - **Nyquist Criterion:** $Z = N + P$
>   - $P$: Number of **open-loop RHP poles** of $G(s)H(s)$.
>   - $N$: Net **clockwise (CW)** encirclements of $(-1 + j0)$ by the Nyquist plot as $s$ traverses the Nyquist contour CW (if CCW, $N$ is negative).
>   - $Z$: Number of **closed-loop RHP poles**. System is **closed-loop stable iff $Z = 0$** (i.e., $N = -P$, meaning $P$ CCW encirclements of $-1+j0$).
> - **Detour:** Small semicircle of radius $\epsilon \to 0^+$ indented to the right around any open-loop pole on the $j\omega$-axis (e.g., at $s = 0$), mapping to a large arc of radius $\to \infty$ in the $GH$-plane.

#### 45. **Page 4, Q.(15) (Handwritten Theory Questions List):** What are the conditions and limitations for stability of a system subjected to Nyquist stability criterion.

- **Conditions:**
  1. The system must be **linear and time-invariant (LTI)**.
  2. The open-loop transfer function $G(s)H(s)$ must be **proper** (or strictly proper) so the infinite semicircle maps cleanly.
  3. The Nyquist contour must **not pass through any open-loop poles** (poles on $j\omega$-axis require an infinitesimal right-hand **detour**).
  4. **Stability condition:** $Z = N + P = 0 \implies N = -P$ (for $P = 0$, zero encirclements of $-1 + j0$).
- **Limitations:**
  1. Graphical plotting is tedious for high-order systems without software.
  2. Does **not** directly give closed-loop pole locations or transient specs ($\zeta, \omega_n, t_s$).
  3. Cannot be applied to **nonlinear** or **time-varying** systems.

#### 46. **Page 8, Q.(53) (Handwritten Theory Questions List):** What is asymtote? How to examine the stability of a linear control system using Nyquist stability criterion?

- **Asymptote:** A straight line that a curve (e.g., root locus as $K \to \infty$, or Bode/Nyquist plot as $\omega \to 0/\infty$) approaches arbitrarily closely.
- **Examining Stability via Nyquist Criterion:**
  1. Count open-loop RHP poles $P$ from $G(s)H(s)$.
  2. Construct the Nyquist contour in the $s$-plane (enclosing RHP, detouring around $j\omega$-axis poles).
  3. Map the contour to the $G(s)H(s)$-plane (polar plot for $\omega: 0^+ \to \infty$, mirror image for $\omega: -\infty \to 0^-$, plus $\epsilon$-detour arcs).
  4. Count net CW encirclements $N$ of $(-1 + j0)$.
  5. Compute $Z = N + P$: **Stable iff $Z = 0$**.

#### 47. **Page 28, Row 5 (Question Analysis Table (Year 21)):** A system has the following open-loop transfer function $G(s)H(s) = \frac{K}{s^2(T_1 s + 1)}$. Check the stability of this system with and without derivative control using Nyquist plot.

- **Without Derivative Control:** $G(s)H(s) = \frac{K}{s^2(T_1 s + 1)}$, $P = 0$.
  - Detour around double pole at $s=0$ ($s = \epsilon e^{j\theta}, \theta: -90^\circ \to +90^\circ$) maps to a large $360^\circ$ CCW arc at $\infty$.
  - For $\omega > 0$, $\angle GH = -180^\circ - \tan^{-1}(\omega T_1)$ lies in Quadrant II (between $-180^\circ$ and $-270^\circ$), so the contour **encircles $(-1, j0)$ twice CW** ($N = +2$).
  - $Z = N + P = 2 + 0 = 2 \implies$ **Unstable** for all $K > 0$.
- **With Derivative Control:** Adds a zero $(1 + T_d s)$: $G(s)H(s) = \frac{K(1 + T_d s)}{s^2(T_1 s + 1)}$.
  - If **$T_d > T_1$** (phase lead): $\angle GH = -180^\circ + \tan^{-1}(\omega T_d) - \tan^{-1}(\omega T_1) > -180^\circ$ (lies in Quadrant III, **to the right** of $-1+j0$).
  - Thus $(-1, j0)$ is **not encircled** ($N = 0 \implies Z = 0$) $\implies$ **Stable** for all $K > 0$ (when $T_d > T_1$).

#### 48. **Page 32, Q.8(a) (RUET 2023 Odd Semester (SECTION-B)):** Consider the following unity feedback system: $G(s) = \frac{K(1-s)}{(s+1)}$ Determine the stability of the system using Nyquist plot for two cases: (i) the gain $K$ is small and (ii) $K$ is large. *(Exact duplicate also on: Page 28, Row 6 Q.8(a) (Question Analysis Table (Year 20)))*

- **Open-loop RHP poles:** $P = 0$ (pole at $s = -1$ is in LHP; zero at $s = +1$ is non-minimum phase).
- **Nyquist plot:** $G(j\omega) = K\frac{1 - j\omega}{1 + j\omega} = K\frac{(1 - \omega^2) - j2\omega}{1 + \omega^2}$, so $|G(j\omega)| = K$ (constant circle of radius $K$ centered at origin) and $\angle G(j\omega) = -2\tan^{-1}(\omega)$:
  - $\omega = 0$: $+K\angle 0^\circ$; $\omega = 1$: $K\angle -90^\circ$; $\omega \to \infty$: $K\angle -180^\circ$ (at $-K + j0$).
  - Complete Nyquist plot ($\omega: -\infty \to +\infty$) is a **circle of radius $K$ centered at $(0, 0)$**, traversed **CW** ($+K \to -jK \to -K \to +jK \to +K$).
- **Cases:**
  - **(i) $K$ is small ($0 < K < 1$):** The circle of radius $K < 1$ does **not** enclose $(-1, j0) \implies N = 0 \implies Z = 0 \implies$ **Stable**.
  - **(ii) $K$ is large ($K > 1$):** The circle of radius $K > 1$ encloses $(-1, j0)$ once **CW** ($N = +1$) $\implies Z = 1 + 0 = 1 \implies$ **Unstable**.

#### 49. **Page 32, Q.8(b) (RUET 2023 Odd Semester (SECTION-B)):** What is meant by detour? Why the Nyquist criterion is called a frequency response method? *(Exact duplicate also on: Page 28, Row 7 (b) (Question Analysis Table (Year 20)))*

- **Detour:** An infinitesimal semicircular indentation (radius $\epsilon \to 0^+$) in the $s$-plane Nyquist contour to the right of any open-loop pole lying on the $j\omega$-axis (e.g., at $s = 0$ or $\pm j\omega_0$), so the contour avoids passing directly through a singularity.
- **Why called a frequency response method:** Because the main portion of the Nyquist plot is simply the **polar frequency response $G(j\omega)H(j\omega)$** evaluated along the $j\omega$-axis ($s = j\omega$, $\omega \in (-\infty, \infty)$), which can even be measured experimentally.

#### 50. **Page 35, Q.8(a) (RUET 2022 Odd Semester (Page 3 of 3)):** Consider the following unity feedback system: $G(s) = \frac{K}{s(1+sT_1)(1+sT_2)}$ Determine the stability of the system using Nyquist plot for two cases: (i) the gain K is small and (ii) K is large. *(Exact duplicate also on: Page 28, Row 9 (a) (Question Analysis Table (Year 19)))*

- **Open-loop RHP poles:** $P = 0$.
- **Real-axis crossing:** $G(j\omega) = \frac{K}{-\omega^2(T_1+T_2) + j\omega(1-\omega^2 T_1 T_2)}$. Setting $\text{Im} = 0 \implies 1 - \omega^2 T_1 T_2 = 0 \implies \omega_{pc} = \frac{1}{\sqrt{T_1 T_2}}$, where $G(j\omega_{pc}) = \frac{K}{-(T_1+T_2)/(T_1 T_2)} = -\frac{K T_1 T_2}{T_1 + T_2}$.
- **Cases:**
  - **(i) $K$ is small ($\frac{K T_1 T_2}{T_1 + T_2} < 1$, i.e., $K < \frac{T_1 + T_2}{T_1 T_2}$):** Crossing lies to the **right** of $-1 + j0 \implies N = 0 \implies Z = 0 \implies$ **Stable**.
  - **(ii) $K$ is large ($K > \frac{T_1 + T_2}{T_1 T_2}$):** Crossing lies to the **left** of $-1 + j0$; $(-1, j0)$ is encircled **twice CW** ($N = +2$) $\implies Z = 2 \implies$ **Unstable**.

#### 51. **Page 37, Q.8(b) (RUET 2021 Odd Semester (SECTION-B)):** What are the conditions and limitations for stability of a system subjected to Nyquist stability criterion?

→ *Exact same as Q.45 above — see answer to Q.45.*

#### 52. **Page 37, Q.8(c) (RUET 2021 Odd Semester (SECTION-B)):** Consider the unity feedback system: $G(s) = \frac{K(1-s)}{s+1}$ Determine the stability of the system using Nyquist plot for two cases: (i) the gain K is small and (ii) K is large. *(Exact duplicate also on: Page 28, Row 10 (c) (p.28-29) (Question Analysis Table (Year 18)))*

→ *Exact same as Q.48 above — see answer to Q.48.*

#### 53. **Page 39, Q.8(b) (RUET 2020 Odd Examination (SECTION-B)):** What are the conditions and limitations for stability of a system subjected to Nyquist criterion? *(Exact duplicate also on: Page 29, Row 4 (b) (Question Analysis Table (Year 17)))*

→ *Exact same as Q.45 above — see answer to Q.45.*

#### 54. **Page 39, Q.8(c) (RUET 2020 Odd Examination (SECTION-B)):** For the following unity feedback system determine the stability using Nyquist stability criterion. $G(s) = \frac{4s+1}{s^2(s+1)(2s+1)}$ *(Exact duplicate also on: Page 29, Row 4 (c) (Question Analysis Table (Year 17)))*

- **Open-loop RHP poles:** $P = 0$.
- **Frequency response:** $G(j\omega) = \frac{1 + j4\omega}{-\omega^2(1 + j\omega)(1 + j2\omega)}$.
  - **Detour around $s=0$:** $s = \epsilon e^{j\theta}$ ($\theta: -90^\circ \to +90^\circ$) gives $G(s) \approx \frac{1}{\epsilon^2 e^{j2\theta}} = \infty e^{-j2\theta}$, mapping to a $360^\circ$ **CW** infinite arc from $+180^\circ$ ($\omega = 0^-$) through $0^\circ$ to $-180^\circ$ ($\omega = 0^+$).
  - **Phase ($\omega > 0$):** $\angle G = -180^\circ + \tan^{-1}(4\omega) - \tan^{-1}(\omega) - \tan^{-1}(2\omega)$.
  - For small $\omega$, $4\omega > \omega + 2\omega = 3\omega$, so $\angle G > -180^\circ$ (lies in **Quadrant III**, below the negative real axis).
  - **Real-axis crossing ($\angle G = -180^\circ$):** $\tan^{-1}(4\omega) = \tan^{-1}(\omega) + \tan^{-1}(2\omega) \implies 4\omega = \frac{3\omega}{1 - 2\omega^2} \implies 1 - 2\omega^2 = \frac{3}{4} \implies \omega^2 = \frac{1}{8} \implies \omega_{pc} = \frac{1}{\sqrt{8}} \approx 0.354\text{ rad/s}$.
  - **Crossing value:** $G(j\omega_{pc}) = -\frac{\sqrt{1 + 16(1/8)}}{(1/8)\sqrt{1 + 1/8}\sqrt{1 + 4/8}} = -\frac{8\sqrt{3}}{\sqrt{9/8}\sqrt{3/2}} = -\frac{32}{3} \approx -10.67$ (lies to the **left** of $-1 + j0$).
  - **Encirclements:** As $\omega$ increases from $0^+$ to $\infty$, the locus moves from Quadrant III across $-10.67$ (left of $-1$) into Quadrant II and approaches $0\angle -270^\circ$. Combined with the $\omega < 0$ mirror image and the $360^\circ$ CW infinite detour arc, $(-1, j0)$ is encircled **twice CW** ($N = +2$).
  - **Conclusion:** $Z = N + P = 2 + 0 = 2 \implies$ **Unstable** (2 RHP closed-loop poles).

#### 55. **Page 41, Q.6(b) (RUET 2018 Odd Semester (SECTION-B)):** For the following unity feedback system determine the stability using Nyquist stability criterion. $G(s)H(s) = \frac{K}{s(T_1 s + 1)(T_2 s + 1)}; \text{ where K is large.}$ *(Exact duplicate also on: Page 29, Row 6 (b) (Question Analysis Table (Year 15)))*

→ *Exact same as Q.50(ii) above — see answer to Q.50(ii) ($N = +2, Z = 2 \implies$ Unstable).*

#### 56. **Page 43, Q.5(a) (RUET 2017 Odd Semester (SECTION-B)):** Plot the Nyquist diagram for the following system. Also find the stability. **[figure Involved]**

![[attachments/fig_p43_q_5_a.png]]

- **System:** $G(s) = \frac{K}{(s+2)(s+4)(s+6)}$ (Type 0, $P = 0$).
- **Nyquist Plot:**
  - $\omega = 0$: $G(0) = \frac{K}{48}\angle 0^\circ$.
  - $\omega \to \infty$: $0\angle -270^\circ$.
  - Real-axis crossing ($\text{Im} = 0$): $(s+2)(s+4)(s+6) = s^3 + 12s^2 + 44s + 48 \implies G(j\omega) = \frac{K}{(48 - 12\omega^2) + j\omega(44 - \omega^2)}$. Setting $44 - \omega^2 = 0 \implies \omega_{pc} = \sqrt{44} \approx 6.633\text{ rad/s}$.
  - At $\omega_{pc}$: $G(j\sqrt{44}) = \frac{K}{48 - 12(44)} = \frac{K}{48 - 528} = -\frac{K}{480}$.
- **Stability:**
  - **Stable** ($N = 0, Z = 0$) if $-\frac{K}{480} > -1 \implies \mathbf{0 < K < 480}$.
  - **Marginally stable** if $\mathbf{K = 480}$.
  - **Unstable** ($N = +2, Z = 2$) if $\mathbf{K > 480}$.

#### 57. **Page 49, Q.6(b) (RUET 2015/Old Semester (Section-B cont.)):** A system having the following open-loop transfer function- $G(s)H(s) = \frac{1}{s(1+2s)(1+s)}.$ Determine whether the closed-loop system is stable or not using Nyquist criterion.

- **Here $K = 1, T_1 = 2, T_2 = 1, P = 0$.**
- **Real-axis crossing:** $\omega_{pc} = \frac{1}{\sqrt{2}} \approx 0.707\text{ rad/s}$, where $G(j\omega_{pc})H(j\omega_{pc}) = -\frac{1 \cdot 2 \cdot 1}{2 + 1} = \mathbf{-\frac{2}{3} \approx -0.667}$.
- Since $-0.667$ lies to the **right** of $-1 + j0$, the Nyquist plot does **not** encircle $(-1, j0)$ ($N = 0$).
- $Z = N + P = 0 + 0 = 0 \implies$ **Closed-loop system is Stable**.

#### 58. **Page 49, Q.8(b) (RUET 2015/Old Semester (Section-B cont.)):** State and explain Nyquist stability criterion.

→ *See Core Concepts and Q.46 above.*

#### 59. **Page 49, Q.8(c) (RUET 2015/Old Semester (Section-B cont.)):** How to examine the stability of a linear control system using Nyquist stability criterion?

→ *Exact same as Q.46 above — see answer to Q.46.*

#### 60. **Page 51, Q.8(b) (RUET 2014 3rd Year 6th Semester (SECTION-B)):** What are the limitations and conditions of using Nyquist stability criterion of a system?

→ *Exact same as Q.45 above — see answer to Q.45.*

#### 61. **Page 51, Q.8(c) (RUET 2014 3rd Year 6th Semester (SECTION-B)):** By completing the Nyquist diagram, investigate stability for the following plot. **[figure Involved]**

![[attachments/fig_p51_q_8_c.png]]

- **Plot (i) ($P = 0$):**
  - Complete the plot by reflecting the $\omega: 0^+ \to \infty$ curve across the real axis for $\omega: -\infty \to 0^-$.
  - The point $(-1 + j0)$ is encircled **2 times CW** (net $N = +2 \neq 0$).
  - $Z = N + P = 2 + 0 = 2 \implies$ **Unstable** (2 RHP closed-loop poles).
- **Plot (ii) ($P = 1$):**
  - Reflecting across the real axis, the completed contour encircles $(-1 + j0)$ **once CCW** ($N = -1$).
  - $Z = N + P = -1 + 1 = 0 \implies$ **Stable**.

#### 62. **Page 54, Q.8(c) (RUET 2013 3rd Year 6th Semester (Page 3)):** What is mapping of contour? Use Nyquist criterion, determine whether the closed loop system having the following open loop transfer function is stable or not. If not how many closed loop poles lie in the right half s-plane? $G(s)H(s) = \frac{1+4s}{s^2(1+2s)(1+s)}$

- **Mapping of Contour:** Transforming every point $s$ on a closed curve (contour) in the $s$-plane through $F(s) = G(s)H(s)$ to form a corresponding closed curve in the $F(s)$-plane; by Cauchy's Argument Principle, encirclements of the origin/critical point reveal the difference between zeros and poles inside the contour.
- **Stability Analysis:**
  - Exact same transfer function as **Q.54** above ($G(s)H(s) = \frac{4s+1}{s^2(s+1)(2s+1)}$).
  - $P = 0$, $N = +2$ CW encirclements of $(-1, j0) \implies Z = 2$.
  - **Conclusion:** **Unstable**, with **2 closed-loop poles in the RHP**.

---

### **Nichols Chart**

> [!abstract]- Core Concepts: Nichols Chart
> - **Nichols Plot:** Plots open-loop **Magnitude in dB** ($20\log_{10}|G(j\omega)|$) on the vertical axis vs. **Phase in degrees** ($\angle G(j\omega)$) on the horizontal axis, parametrized by $\omega$.
> - **Critical Point:** $(-180^\circ, 0\text{ dB})$ corresponds to $(-1 + j0)$.
> - **Stability:**
>   - **Gain Margin ($\text{GM}_{\text{dB}}$):** Vertical distance from the curve at $-180^\circ$ up to $0\text{ dB}$ (positive if curve is below $0\text{ dB}$ at $-180^\circ$).
>   - **Phase Margin ($\text{PM}$):** Horizontal distance from the curve at $0\text{ dB}$ to $-180^\circ$ (positive if phase is $> -180^\circ$ at $0\text{ dB}$).
>   - Minimum-phase system is **stable** iff the curve passes **below/to the right** of $(-180^\circ, 0\text{ dB})$ ($\text{GM} > 0\text{ dB}, \text{PM} > 0^\circ$).

#### 63. **Page 39, Q.7(c) (RUET 2020 Odd Examination (SECTION-B)):** Check the stability of the following unity feedback system by using Nichol's plot. $G(s) = \frac{10}{s(s+3)(s+4)}$ *(Exact duplicate also on: Page 29, Row 3 (c) (Question Analysis Table (Year 17)))*

- **Frequency Response:** $G(j\omega) = \frac{10}{j\omega(j\omega + 3)(j\omega + 4)}$.
  - $|G(j\omega)|_{\text{dB}} = 20\log_{10}\left(\frac{10}{\omega\sqrt{\omega^2+9}\sqrt{\omega^2+16}}\right)$
  - $\angle G(j\omega) = -90^\circ - \tan^{-1}(\omega/3) - \tan^{-1}(\omega/4)$
- **Key Points for Nichols Plot:**
  - $\omega = 0.5$: $+4.0\text{ dB}, \; -106.6^\circ$
  - $\omega_{gc} \approx \mathbf{0.791}$ ($|G| = 1$): $\phi(0.791) = -90^\circ - \tan^{-1}(0.791/3) - \tan^{-1}(0.791/4) = -115.9^\circ \implies \mathbf{\text{PM} = 180^\circ - 115.9^\circ = +64.1^\circ}$
  - $\omega = 2.0$: $-13.3\text{ dB}, \; -150.3^\circ$
  - $\omega_{pc}$ ($\phi = -180^\circ \implies \frac{\omega}{3}\cdot\frac{\omega}{4} = 1$): $\omega_{pc} = \sqrt{12} \approx \mathbf{3.464}$, $|G| = \frac{10}{\sqrt{12}\sqrt{21}\sqrt{28}} = \frac{10}{84} \approx \mathbf{-18.48\text{ dB}} \implies \mathbf{\text{GM} = +18.48\text{ dB}}$
- **Conclusion:** Since the Nichols curve passes well below and to the right of $(-180^\circ, 0\text{ dB})$ ($\text{GM} = +18.48\text{ dB} > 0$, $\text{PM} = +64.1^\circ > 0^\circ$), the system is **Stable**.

#### 64. **Page 41, Q.5(c) (RUET 2018 Odd Semester (SECTION-B)):** Check the stability of the following unity feedback system by using Nichol's plot. $G(s) = \frac{5}{s(s+2)(s+3)}.$ *(Exact duplicate also on: Page 29, Row 5 (c) (Question Analysis Table (Year 15)))*

- **Frequency Response:** $G(j\omega) = \frac{5}{j\omega(j\omega + 2)(j\omega + 3)}$.
  - $|G(j\omega)|_{\text{dB}} = 20\log_{10}\left(\frac{5}{\omega\sqrt{\omega^2+4}\sqrt{\omega^2+9}}\right)$
  - $\angle G(j\omega) = -90^\circ - \tan^{-1}(\omega/2) - \tan^{-1}(\omega/3)$
- **Key Points for Nichols Plot:**
  - $\omega = 0.5$: $+4.1\text{ dB}, \; -113.5^\circ$
  - $\omega_{gc} \approx \mathbf{0.756}$ ($|G| = 1$): $\phi(0.756) = -90^\circ - \tan^{-1}(0.756/2) - \tan^{-1}(0.756/3) = -124.8^\circ \implies \mathbf{\text{PM} = 180^\circ - 124.8^\circ = +55.2^\circ}$
  - $\omega = 1.5$: $-9.5\text{ dB}, \; -153.4^\circ$
  - $\omega_{pc}$ ($\phi = -180^\circ \implies \frac{\omega}{2}\cdot\frac{\omega}{3} = 1$): $\omega_{pc} = \sqrt{6} \approx \mathbf{2.449}$, $|G| = \frac{5}{\sqrt{6}\sqrt{10}\sqrt{15}} = \frac{5}{30} = \frac{1}{6} \approx \mathbf{-15.56\text{ dB}} \implies \mathbf{\text{GM} = +15.56\text{ dB}}$
- **Conclusion:** Since the Nichols curve passes below and to the right of $(-180^\circ, 0\text{ dB})$ ($\text{GM} = +15.56\text{ dB} > 0$, $\text{PM} = +55.2^\circ > 0^\circ$), the system is **Stable**.
