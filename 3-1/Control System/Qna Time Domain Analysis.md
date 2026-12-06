# EEE 3105 — Time Domain Analysis (QnA)

**Syllabus:** Transient and steady-state responses of first, second and multi-order dynamic systems, Steady state errors, Control of transient response, Basic control actions and their effects on transient and steady state responses.

> **Questions:** [[Q Time Domain Analysis]]

---

### **Transient and Steady-State Responses of First, Second, and Multi-Order Dynamic Systems**

> [!abstract]- Core Concepts: First- & Second-Order Time Responses
> - **Standard Test Signals:** Unit Impulse $\delta(t) \leftrightarrow 1$, Unit Step $u(t) \leftrightarrow \frac{1}{s}$, Unit Ramp $t\,u(t) \leftrightarrow \frac{1}{s^2}$, Unit Parabolic $\frac{1}{2}t^2 u(t) \leftrightarrow \frac{1}{s^3}$.
> - **First-Order System:** $T(s) = \frac{1}{\tau s + 1}$; unit step response $c(t) = 1 - e^{-t/\tau}$ (time constant $\tau$, $t_r = 2.2\tau$, $t_s = 4\tau$ for 2%).
> - **Prototype Second-Order System:**
>   $$T(s) = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$$
> - **Underdamped ($0 < \zeta < 1$) Step Response Specifications:**
>   - Damped frequency: $\omega_d = \omega_n\sqrt{1 - \zeta^2}$, $\quad \beta = \cos^{-1}\zeta$
>   - Delay time: $t_d \approx \frac{1 + 0.7\zeta}{\omega_n}$
>   - Rise time (0–100%): $t_r = \frac{\pi - \beta}{\omega_d}$
>   - Peak time: $t_p = \frac{\pi}{\omega_d}$
>   - Maximum % overshoot: $\%M_p = e^{-\frac{\pi\zeta}{\sqrt{1-\zeta^2}}} \times 100$
>   - Settling time: $t_s \approx \frac{4}{\zeta\omega_n}$ (2% band) or $\frac{3}{\zeta\omega_n}$ (5% band).

#### 1. **Page 20, Row 1 (Question Analysis Table (Year 21)):** The unit step response of a linear control system is shown below: (i) Find the transfer function of a $2^{\text{nd}}$ order system. (ii) Find the delay time, rise time, and settling time. **[figure Involved]**

![[attachments/fig_p20_row_1.png]]

From the response curve: steady-state value $c(\infty) = 1$, peak value $c_{\max} = 1.3$, and peak time $t_p = 0.12\text{ s}$.

1. **(i) Transfer Function:**
   - Maximum overshoot: $M_p = \frac{1.3 - 1}{1} = 0.30$ ($30\%$).
   - Damping ratio:
     $$\zeta = \frac{-\ln(M_p)}{\sqrt{\pi^2 + \ln^2(M_p)}} = \frac{-\ln(0.30)}{\sqrt{\pi^2 + \ln^2(0.30)}} \approx 0.3579$$
   - Natural frequency from $t_p = \frac{\pi}{\omega_n\sqrt{1-\zeta^2}} = 0.12$:
     $$\omega_d = \frac{\pi}{0.12} = 26.18\text{ rad/s}, \qquad \omega_n = \frac{26.18}{\sqrt{1 - 0.3579^2}} \approx 28.04\text{ rad/s}$$
   - Compute coefficients: $\omega_n^2 = (28.037)^2 \approx 786.05$, $\quad 2\zeta\omega_n = 2(0.3579)(28.037) \approx 20.07$.
   - **Transfer Function:**
     $$T(s) = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2} = \frac{786.05}{s^2 + 20.07s + 786.05}$$

2. **(ii) Time-Domain Specifications:**
   - **Delay time:** $t_d \approx \frac{1 + 0.7\zeta}{\omega_n} = \frac{1 + 0.7(0.3579)}{28.04} \approx \mathbf{0.0446\text{ s}}$
   - **Rise time:** $\beta = \cos^{-1}(0.3579) = 1.2047\text{ rad} \implies t_r = \frac{\pi - 1.2047}{26.18} \approx \mathbf{0.0740\text{ s}}$
   - **Settling time (2% criterion):** $t_s = \frac{4}{\zeta\omega_n} = \frac{4}{0.3579 \times 28.04} \approx \mathbf{0.3987\text{ s}}$ *(or $0.2990\text{ s}$ for 5%)*.

#### 2. **Page 37, Q.4(a) (RUET 2021 Odd Semester (Page 2/2)):** The unit step response of a linear control system in shown below: (i) Find the transfer function of a $2^{nd}$ order system. (ii) Find the rise time and settling time. **[figure Involved]** *(Exact duplicate also on: Page 20, Row 9 Q.1(a) (p.20-21) (Question Analysis Table (Year 18)); Page 59, Q2 (CT#03 on EEE 3105 (Section: A)))*

![[attachments/fig_p37_q_4_a.png]]

From the curve: $c(\infty) = 1.0$, $c_{\max} = 1.2$, $t_p = 0.1\text{ s}$.

1. **(i) Transfer Function:**
   - Maximum overshoot: $M_p = \frac{1.2 - 1.0}{1.0} = 0.20$ ($20\%$).
   - Damping ratio: $\zeta = \frac{-\ln(0.20)}{\sqrt{\pi^2 + \ln^2(0.20)}} \approx 0.4559$.
   - Frequencies: $\omega_d = \frac{\pi}{0.1} = 31.42\text{ rad/s} \implies \omega_n = \frac{31.42}{\sqrt{1 - 0.4559^2}} \approx 35.30\text{ rad/s}$.
   - Coefficients: $\omega_n^2 = (35.299)^2 \approx 1246.0$, $\quad 2\zeta\omega_n = 2(0.4559)(35.299) \approx 32.19$.
   - **Transfer Function:**
     $$T(s) = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2} = \frac{1246.0}{s^2 + 32.19s + 1246.0}$$

2. **(ii) Rise Time & Settling Time:**
   - $\beta = \cos^{-1}(0.4559) = 1.0974\text{ rad} \implies t_r = \frac{\pi - 1.0974}{31.42} \approx \mathbf{0.0651\text{ s}}$
   - **Settling time (2%):** $t_s = \frac{4}{\zeta\omega_n} = \frac{4}{0.4559 \times 35.30} \approx \mathbf{0.2485\text{ s}}$ *(or $0.1864\text{ s}$ for 5%)*.

#### 3. **Page 40, Q.1(c) (RUET 2018 Odd Semester (SECTION-A)):** A series circuit in the following figure consisting of resistance R and an inductance L is connected to a supply $v(t)$. Find the expression of the current in S domain. Also, calculate the value of current at $t = 0.5\text{ ms}$ with $R = 1\times 10^3\,\Omega$, $L = 25\text{ mH}$ and supply is a step voltage of $50\text{ V}$. Neglect initial condition. **[figure Involved]** *(Exact duplicate also on: Page 12, Row 8 (c) (p.12-13) (Question Analysis Table (Year 15, SECTION-A)))*

![[attachments/fig_p40_q_1_c.png]]

1. **Current in $s$-domain** (with zero initial conditions):
   $$V(s) = (R + sL)I(s) \implies I(s) = \frac{V(s)}{R + sL}$$
   For a step voltage $v(t) = 50\,u(t) \implies V(s) = \frac{50}{s}$:
   $$I(s) = \frac{50}{s(R + sL)} = \frac{50/L}{s(s + R/L)}$$

2. **Time-domain current and value at $t = 0.5\text{ ms}$:**
   - Partial fraction expansion:
     $$I(s) = \frac{50/L}{s(s + R/L)} = \frac{A}{s} + \frac{B}{s + R/L}$$
     where $A = \left.\frac{50/L}{s + R/L}\right|_{s=0} = \frac{50}{R}$ and $B = \left.\frac{50/L}{s}\right|_{s=-R/L} = -\frac{50}{R}$, so:
     $$I(s) = \frac{50}{R}\left(\frac{1}{s} - \frac{1}{s + R/L}\right)$$
   - Taking inverse Laplace transform:
     $$i(t) = \frac{50}{R}\left(1 - e^{-\frac{R}{L}t}\right)$$
   - Given $R = 1000\;\Omega$, $L = 25\text{ mH} = 0.025\text{ H}$, $\frac{R}{L} = \frac{1000}{0.025} = 40000\text{ s}^{-1}$:
     $$i(0.5\text{ ms}) = \frac{50}{1000}\left(1 - e^{-40000 \times 0.5\times 10^{-3}}\right) = 0.05\left(1 - e^{-20}\right) \approx \mathbf{0.0500\text{ A}} = \mathbf{50\text{ mA}}$$

#### 4. **Page 48, Q.3(c) (RUET 2015 3rd Year 5th Semester (Page 2 of 2)):** The unit-step response of a linear control system is shown in the following figure. Find the transfer function of a second-order prototype system to model the system. Also find rise time. **[figure Involved]**

![[attachments/fig_p48_q_3_c.png]]

From the curve: $c(\infty) = 1$, $c_{\max} = 1.25$, $t_p = 0.01\text{ s}$.
- $M_p = \frac{1.25 - 1}{1} = 0.25 \implies \zeta = \frac{-\ln(0.25)}{\sqrt{\pi^2 + \ln^2(0.25)}} \approx 0.4037$
- $\omega_d = \frac{\pi}{0.01} = 314.16\text{ rad/s} \implies \omega_n = \frac{314.16}{\sqrt{1 - 0.4037^2}} \approx 343.39\text{ rad/s}$
- Coefficients: $\omega_n^2 = (343.386)^2 \approx 117914.2$, $\quad 2\zeta\omega_n = 2(0.4037)(343.386) \approx 277.26$.
- **Transfer Function:**
  $$T(s) = \frac{117914.2}{s^2 + 277.26s + 117914.2}$$
- **Rise Time:** $\beta = \cos^{-1}(0.4037) = 1.1552\text{ rad} \implies t_r = \frac{\pi - 1.1552}{314.16} \approx \mathbf{0.0063\text{ s}}$ ($6.32\text{ ms}$).

#### 5. **Page 51, Q.4(a) (RUET 2014 3rd Year 6th Semester (Page 2 of 2)):** [For the] unit step response shown in following figure, find rise time, peak time, maximum overshoot and [settling time]. **[figure Involved]**

![[attachments/fig_p51_q_4_a.png]]

From the plot: steady-state value $= 1.0$, peak value $= 1.4$, and **peak time $t_p = 5.0\text{ s}$**.
- **Maximum Overshoot:** $M_p = \frac{1.4 - 1.0}{1.0} = \mathbf{0.40\; (40\%)}$
- **Damping Ratio:** $\zeta = \frac{-\ln(0.40)}{\sqrt{\pi^2 + \ln^2(0.40)}} \approx 0.2800$
- **Frequencies:** $\omega_d = \frac{\pi}{5.0} = 0.6283\text{ rad/s}$, $\quad \omega_n = \frac{0.6283}{\sqrt{1 - 0.2800^2}} \approx 0.6545\text{ rad/s}$
- **Rise Time:** $\beta = \cos^{-1}(0.2800) = 1.2870\text{ rad} \implies t_r = \frac{\pi - 1.2870}{0.6283} \approx \mathbf{2.95\text{ s}}$
- **Settling Time (2%):** $t_s = \frac{4}{\zeta\omega_n} = \frac{4}{0.2800 \times 0.6545} \approx \mathbf{21.83\text{ s}}$ *(or $16.37\text{ s}$ for 5%)*.

#### 6. **Page 52, Q.2(c) (RUET 2013 3rd Year 6th Semester (SECTION A)):** Discuss about different types of test signals for designing a control system. Why are these signals used as test signals?

- **Common Standard Test Signals:**
  1. **Impulse Signal:** $\delta(t)$ ($\mathcal{L} = 1$) — tests natural/transient modes and impulse response $h(t)$.
  2. **Step Signal:** $r(t) = A\,u(t)$ ($\mathcal{L} = A/s$) — represents a sudden constant change (e.g., turning on a motor or changing thermostat setpoint).
  3. **Ramp Signal:** $r(t) = A t\,u(t)$ ($\mathcal{L} = A/s^2$) — represents a constant-velocity input (e.g., tracking a steadily moving target).
  4. **Parabolic Signal:** $r(t) = \frac{1}{2}A t^2 u(t)$ ($\mathcal{L} = A/s^3$) — represents a constant-acceleration input (e.g., tracking an accelerating aircraft).
  5. **Sinusoidal Signal:** $r(t) = A\sin(\omega t)$ — used for frequency response analysis (Bode/Nyquist).
- **Why They Are Used:**
  - Real-world inputs are unpredictable and complex; standard test signals are **mathematically simple** ($1, 1/s, 1/s^2, 1/s^3$), **easily reproducible** in a lab, and allow **standardized comparison** of transient and steady-state performance across different systems.

#### 7. **Page 61, Q2 (CT#02 on EEE 3105 (Section: B (21 Series))):** The unit step response of a linear control system in shown below: Find the rise time, maximum overshoot, and settling time. **[figure Involved]**

![[attachments/fig_p61_q2.png]]

→ *Exact same figure as Q.2 above ($c_{\max} = 1.2$, $c(\infty) = 1.0$, $t_p = 0.1\text{ s}$):*
- **Maximum Overshoot:** $M_p = \mathbf{20\%}$ ($\zeta \approx 0.4559$, $\omega_n \approx 35.30\text{ rad/s}$)
- **Rise Time:** $t_r \approx \mathbf{0.0651\text{ s}}$
- **Settling Time (2%):** $t_s \approx \mathbf{0.2485\text{ s}}$

#### 8. **Page 69, Q1 (Class Test (Page 2)):** For the following dynamic system determine: $$T(s) = \frac{s+1}{s^2+4}$$ (i) Order and type of the system. (ii) The nature of stability of the system. (iii) The nature of response of the system with unity step input.

1. **(i) Order and Type:**
   - **Order:** **2** (highest power of $s$ in the denominator $s^2 + 4$ is $2$).
   - **Type:** **Type 0** (no poles at the origin $s = 0$ in $T(s)$; assuming unity feedback $G(s) = \frac{s+1}{s^2-s+3}$, also Type 0).
2. **(ii) Nature of Stability:**
   - Poles are at $s^2 + 4 = 0 \implies s = \pm j2$ (non-repeated poles on the imaginary axis).
   - Therefore, the system is **marginally stable**.
3. **(iii) Nature of Response with Unit Step Input:**
   - Apply $R(s) = \frac{1}{s}$ and use partial fractions:
     $$C(s) = \frac{s+1}{s(s^2+4)} = \frac{A}{s} + \frac{Bs + D}{s^2+4}$$
     Clearing denominators: $s + 1 = A(s^2 + 4) + (Bs + D)s = (A + B)s^2 + Ds + 4A$.
     Equating coefficients: $4A = 1 \implies A = \frac{1}{4}$; $\; D = 1$; $\; A + B = 0 \implies B = -\frac{1}{4}$.
     $$C(s) = \frac{1/4}{s} - \frac{1}{4}\frac{s}{s^2+4} + \frac{1}{2}\frac{2}{s^2+4}$$
   - Taking inverse Laplace transform:
     $$c(t) = \frac{1}{4} - \frac{1}{4}\cos(2t) + \frac{1}{2}\sin(2t)$$
   - The response consists of **sustained (undamped) sinusoidal oscillations** at $\omega = 2\text{ rad/s}$ around a steady average value of $0.25$.

---

### **Damping Ratio, Pole Locations, and Time-Domain Specifications**

> [!abstract]- Core Concepts: Damping Ratio, Pole Locations & Specifications
> - **Pole Locations for $s^2 + 2\zeta\omega_n s + \omega_n^2 = 0$:** $s = -\zeta\omega_n \pm \omega_n\sqrt{\zeta^2 - 1}$
>   - **Undamped ($\zeta = 0$):** Purely imaginary poles $\pm j\omega_n$ $\to$ sustained oscillations.
>   - **Underdamped ($0 < \zeta < 1$):** Complex conjugate poles $-\sigma \pm j\omega_d$ in LHP $\to$ damped oscillations.
>   - **Critically Damped ($\zeta = 1$):** Repeated real poles $-\omega_n, -\omega_n$ $\to$ fastest non-oscillatory response.
>   - **Overdamped ($\zeta > 1$):** Two distinct negative real poles $\to$ sluggish, non-oscillatory response.
> - **Adding a Pole:** Shifts root locus right $\to$ slows response (increases $t_r, t_s$), reduces stability/damping.
> - **Adding a Zero:** Shifts root locus left $\to$ speeds up response (decreases $t_r$), increases overshoot $M_p$, improves stability.

#### 9. **Page 3, Q.(07) (Handwritten Theory Questions List):** Mathematically prove that for a zero damping ratio, the system response will be oscillatory when subjected to a unit step input.

For a standard second-order system:
$$T(s) = \frac{C(s)}{R(s)} = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$$

1. Set **$\zeta = 0$**:
   $$T(s) = \frac{\omega_n^2}{s^2 + \omega_n^2}$$
2. Apply a **unit step input** $R(s) = \frac{1}{s}$ and decompose by partial fractions:
   $$C(s) = \frac{\omega_n^2}{s(s^2 + \omega_n^2)} = \frac{A}{s} + \frac{Bs + C}{s^2 + \omega_n^2}$$
   Clearing denominators: $\omega_n^2 = A(s^2 + \omega_n^2) + (Bs + C)s = (A + B)s^2 + Cs + A\omega_n^2$.
   Equating coefficients gives $A = 1$, $C = 0$, $B = -1$, so:
   $$C(s) = \frac{1}{s} - \frac{s}{s^2 + \omega_n^2}$$
3. Take the **inverse Laplace transform**:
   $$c(t) = 1 - \cos(\omega_n t), \quad t \ge 0$$
4. **Conclusion:** Since $\cos(\omega_n t)$ has no decaying exponential factor ($e^{-\zeta\omega_n t} = 1$), $c(t)$ oscillates indefinitely between $0$ and $2$ with constant amplitude and frequency $\omega_n$. Hence, the response is **purely oscillatory**.

#### 10. **Page 3, Q.(08) (Handwritten Theory Questions List):** Write short notes about the followings: (i) Absolute stability (ii) damping ratio (iii) frequency response (iv) under-damped system

- **(i) Absolute Stability:** A binary property indicating whether a system is stable or unstable. A linear system is *absolutely stable* if all closed-loop poles lie strictly in the left-half $s$-plane (so its impulse response decays to zero as $t \to \infty$).
- **(ii) Damping Ratio ($\zeta$):** A dimensionless parameter defined as the ratio of actual damping to critical damping ($\zeta = \frac{B}{2\sqrt{MK}}$). It governs the oscillatory nature and overshoot of a second-order system.
- **(iii) Frequency Response:** The steady-state response of a linear system to a sinusoidal input $r(t) = A\sin(\omega t)$ as frequency $\omega$ varies from $0$ to $\infty$, characterized by magnitude ratio $|G(j\omega)|$ and phase shift $\angle G(j\omega)$.
- **(iv) Under-Damped System:** A second-order system with $0 < \zeta < 1$. Its poles are complex conjugates in the LHP ($-\zeta\omega_n \pm j\omega_d$), producing a fast response with decaying oscillations and overshoot before settling.

#### 11. **Page 4, Q.(22) (Handwritten Theory Questions List):** Define undamped natural frequency and damping ratio.

- **Undamped Natural Frequency ($\omega_n$):** The frequency (in $\text{rad/s}$) at which a second-order system would oscillate if all damping were removed ($\zeta = 0$).
- **Damping Ratio ($\zeta$):** The dimensionless ratio of the system's actual damping to its critical damping ($\zeta = \frac{\text{actual damping}}{\text{critical damping}}$), which determines whether the response is undamped, underdamped, critically damped, or overdamped.

#### 12. **Page 5, Q.(25) (Handwritten Theory Questions List):** What are the effects of adding pole and zero on a system?

- **Adding a Pole (to open-loop/closed-loop TF):**
  - Pulls the root locus toward the right-half plane (reduces relative stability).
  - Increases **rise time ($t_r$)** and **settling time ($t_s$)** (makes the system more sluggish).
  - Reduces bandwidth; generally decreases overshoot if dominant, or can cause instability if loop gain is high.
- **Adding a Zero (to open-loop/closed-loop TF):**
  - Pulls the root locus toward the left-half plane (improves relative stability).
  - Decreases **rise time ($t_r$)** (speeds up the transient response).
  - Increases **maximum overshoot ($M_p$)** (due to derivative/predictive action of the zero).

#### 13. **Page 5, Q.(30) (Handwritten Theory Questions List):** Short notes on (i) undamped system; (ii) Overdamped system; (iii) transition matrix; (iv) Detour

- **(i) Undamped System ($\zeta = 0$):** Poles lie on the $j\omega$-axis ($\pm j\omega_n$); step response exhibits sustained oscillations with zero decay.
- **(ii) Overdamped System ($\zeta > 1$):** Two distinct negative real poles; step response is slow and sluggish with **no overshoot or oscillation**.
- **(iii) State Transition Matrix ($\Phi(t)$):** Matrix $e^{At} = \mathcal{L}^{-1}\{(sI - A)^{-1}\}$ that maps initial state $x(0)$ to $x(t)$ in an unforced linear system ($x(t) = \Phi(t)x(0)$).
- **(iv) Detour (in Nyquist/Root Locus or Signal Flow):** In Nyquist stability analysis, a **detour** (small semicircular indentation of radius $\varepsilon \to 0$) is taken around open-loop poles/zeros lying on the $j\omega$-axis (e.g., at $s=0$) so the Nyquist contour avoids passing directly through a singularity.

#### 14. **Page 6, Q.(32) (Handwritten Theory Questions List):** What is the effect of feedback on time constant of a control system? Draw a typical transient response output for an under-damped 2nd order system and show the locations of all the transient response specifications.

1. **Effect of Feedback on Time Constant:**
   - Negative feedback **reduces the time constant** by a factor of $(1 + K)$: for $G(s) = \frac{K}{\tau s + 1}$ with unity feedback, $\tau_{cl} = \frac{\tau}{1 + K} < \tau$, making the response faster.
2. **Typical Underdamped 2nd-Order Step Response & Specifications:**
   - **Delay time ($t_d$):** Time to reach $50\%$ of final value for the first time.
   - **Rise time ($t_r$):** Time to go from $0\%$ to $100\%$ of final value (for underdamped; $10\%$–$90\%$ for overdamped).
   - **Peak time ($t_p$):** Time to reach the first (maximum) peak $c_{\max}$.
   - **Maximum Overshoot ($M_p$):** Vertical height above final value: $c_{\max} - c(\infty)$.
   - **Settling time ($t_s$):** Time after which $c(t)$ stays permanently within $\pm 2\%$ (or $\pm 5\%$) of $c(\infty)$.

#### 15. **Page 8, Q.(48) (Handwritten Theory Questions List):** Short notes on (i) critically damped system, (ii) over damped system.

- **(i) Critically Damped System ($\zeta = 1$):** Has two **equal, real negative poles** at $s = -\omega_n$. It provides the **fastest possible response without any overshoot or oscillation**.
- **(ii) Overdamped System ($\zeta > 1$):** Has two **distinct, real negative poles** at $s = -\zeta\omega_n \pm \omega_n\sqrt{\zeta^2 - 1}$. The response has no overshoot but is **slower** than the critically damped case due to the dominant slower pole.

#### 16. **Page 8, Q.(49) (Handwritten Theory Questions List):** What is damping?

**Damping** is the dissipation of energy in a dynamic system (e.g., via mechanical friction/dashpots or electrical resistance) that opposes motion or oscillation, causing transient oscillations to decay over time toward a steady-state value.

#### 17. **Page 9, Row 3 (Question Analysis Table (Year 21)):** How does the location of poles affect system performance in terms of stability, settling time, and overshoot?

For complex conjugate poles at $s = -\sigma \pm j\omega_d = -\zeta\omega_n \pm j\omega_n\sqrt{1-\zeta^2}$:
1. **Stability:**
   - **LHP ($\sigma > 0$):** Stable (response decays).
   - **$j\omega$-axis ($\sigma = 0$):** Marginally stable (sustained oscillations).
   - **RHP ($\sigma < 0$):** Unstable (response grows unbounded).
2. **Settling Time ($t_s \approx \frac{4}{\sigma}$):**
   - Determined by the **real part ($\sigma$)**. Moving poles further left into the LHP (larger $\sigma$) **decreases settling time** (faster decay).
3. **Overshoot ($\%M_p = e^{-\pi/\tan\theta}\times 100$):**
   - Determined by the **damping angle $\theta = \cos^{-1}\zeta$** from the negative real axis. Moving poles closer to the real axis (smaller $\theta$, larger $\zeta$) **reduces overshoot**.

#### 18. **Page 9, Row 4 (Question Analysis Table (Year 21)):** Explain the effect of damping ratio on the unit step response of a typical second order system.

- **$\zeta = 0$ (Undamped):** Sustained oscillations of constant amplitude; never settles.
- **$0 < \zeta < 1$ (Underdamped):** Oscillatory response with overshoot; smaller $\zeta$ gives **larger overshoot** and **longer settling time**, but **shorter rise time**.
- **$\zeta = 1$ (Critically Damped):** Fastest non-oscillatory response; zero overshoot.
- **$\zeta > 1$ (Overdamped):** Non-oscillatory, sluggish response; larger $\zeta$ makes the system slower.

#### 19. **Page 20, Row 4 (Question Analysis Table (Year 20)):** Consider the closed-loop system given by $\frac{C(s)}{R(s)} = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$. Determine the values of $\zeta$ and $\omega_n$ so that the system responds to a step input with approximately 5% overshoot and with a settling time of 2 sec (use the 2% criterion).

1. **Damping ratio $\zeta$ from $M_p = 0.05$:**
   $$\zeta = \frac{-\ln(0.05)}{\sqrt{\pi^2 + \ln^2(0.05)}} = \frac{2.9957}{\sqrt{9.8696 + 8.9744}} \approx \mathbf{0.6901}$$
2. **Natural frequency $\omega_n$ from $t_s = \frac{4}{\zeta\omega_n} = 2\text{ s}$:**
   $$\omega_n = \frac{4}{\zeta\, t_s} = \frac{4}{0.6901 \times 2} \approx \mathbf{2.898\text{ rad/s}}$$

#### 20. **Page 20, Row 7 (a) (Question Analysis Table (Year 19)):** Prove that the maximum overshoot occurs at $t_m = \frac{\cos^{-1}\zeta}{\omega_n\sqrt{1-\zeta^2}}$ for the case of transient response analysis of a second order system with impulse excitation.

1. For a prototype 2nd-order system $T(s) = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$ subjected to a **unit impulse** ($R(s) = 1$), complete the square in the denominator ($s^2 + 2\zeta\omega_n s + \omega_n^2 = (s + \zeta\omega_n)^2 + \omega_n^2(1 - \zeta^2) = (s + \zeta\omega_n)^2 + \omega_d^2$, where $\omega_d = \omega_n\sqrt{1-\zeta^2}$):
   $$C(s) = \frac{\omega_n^2}{(s + \zeta\omega_n)^2 + \omega_d^2} = \frac{\omega_n}{\sqrt{1-\zeta^2}}\cdot\frac{\omega_d}{(s + \zeta\omega_n)^2 + \omega_d^2}$$
2. Taking the inverse Laplace transform gives the impulse response:
   $$c(t) = \frac{\omega_n}{\sqrt{1-\zeta^2}} e^{-\zeta\omega_n t}\sin(\omega_d t)$$
3. Differentiate $c(t)$ using the product rule and set $\frac{dc(t)}{dt} = 0$ to find the peak at $t = t_m$:
   $$\frac{dc}{dt} = \frac{\omega_n}{\sqrt{1-\zeta^2}}\Big[-\zeta\omega_n e^{-\zeta\omega_n t}\sin(\omega_d t) + \omega_d e^{-\zeta\omega_n t}\cos(\omega_d t)\Big] = 0$$
   $$\implies \zeta\omega_n \sin(\omega_d t_m) = \omega_d \cos(\omega_d t_m)$$
4. Dividing by $\cos(\omega_d t_m)$ and substituting $\omega_d = \omega_n\sqrt{1-\zeta^2}$:
   $$\tan(\omega_d t_m) = \frac{\omega_d}{\zeta\omega_n} = \frac{\sqrt{1-\zeta^2}}{\zeta}$$
   From the right triangle with opposite $\sqrt{1-\zeta^2}$, adjacent $\zeta$, and hypotenuse $\sqrt{\zeta^2 + (1-\zeta^2)} = 1$:
   $$\cos(\omega_d t_m) = \zeta \implies \omega_d t_m = \cos^{-1}\zeta$$
5. Therefore, the maximum overshoot occurs at:
   $$t_m = \frac{\cos^{-1}\zeta}{\omega_n\sqrt{1-\zeta^2}}$$

#### 21. **Page 31, Q.3(c) (RUET 2023 Odd Semester (SECTION-A)):** Mathematically prove that for a zero damping ratio the system response will be oscillatory when subjected to a unit step input. *(Exact duplicate also on: Page 37, Q.4(b) (RUET 2021 Odd Semester (Page 2/2)); Page 20, Row 3 (Question Analysis Table (Year 20)); Page 21, Row 2 (b) (Question Analysis Table (Year 18)))*

→ *Exact duplicate of Q.9 above — see answer to Q.9.*

#### 22. **Page 32, Q.4(a) (RUET 2023 Odd Semester (Page 2/2)):** Consider the closed-loop system given by $\frac{C(s)}{R(s)} = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$. Determine the values of $\zeta$ and $\omega_n$, so that the system responds to a step input with approximately 5% overshoot and with a settling time of 2 sec (use the 2% criterion).

→ *Exact duplicate of Q.19 above — see answer to Q.19.*

#### 23. **Page 32, Q.4(b) (RUET 2023 Odd Semester (Page 2/2)):** Define: (i) Undamped, (ii) underdamped, (iii) over-damped, and (iv) critically damped. Also show the roots positions. *(Exact duplicate also on: Page 20, Row 5 (Question Analysis Table (Year 20)))*

For $s^2 + 2\zeta\omega_n s + \omega_n^2 = 0$, the roots are $s_{1,2} = -\zeta\omega_n \pm \omega_n\sqrt{\zeta^2 - 1}$:
1. **(i) Undamped ($\zeta = 0$):** Sustained oscillations with no decay.
   - *Root positions:* Purely imaginary conjugate pair on the $j\omega$-axis: $s_{1,2} = \pm j\omega_n$.
2. **(ii) Underdamped ($0 < \zeta < 1$):** Decaying oscillations with overshoot.
   - *Root positions:* Complex conjugate pair in the LHP: $s_{1,2} = -\zeta\omega_n \pm j\omega_n\sqrt{1-\zeta^2}$.
3. **(iii) Overdamped ($\zeta > 1$):** Sluggish, non-oscillatory response.
   - *Root positions:* Two distinct negative real roots on the real axis: $s_{1,2} = -\zeta\omega_n \pm \omega_n\sqrt{\zeta^2 - 1}$.
4. **(iv) Critically Damped ($\zeta = 1$):** Fastest non-oscillatory response.
   - *Root positions:* Two repeated negative real roots at $s_{1,2} = -\omega_n$.

#### 24. **Page 32, Q.5(b) (RUET 2023 Odd Semester (SECTION-B)):** Prove that settling time of a second order dynamic system is $t_s = \frac{4}{\zeta\omega_n}$ for 2% tolerance band. *(Exact duplicate also on: Page 20, Row 6 (Question Analysis Table (Year 20)))*

1. The unit step response of an underdamped 2nd-order system is:
   $$c(t) = 1 - \frac{e^{-\zeta\omega_n t}}{\sqrt{1-\zeta^2}}\sin(\omega_d t + \beta)$$
2. The response is bounded by the upper and lower exponential envelopes $1 \pm \frac{e^{-\zeta\omega_n t}}{\sqrt{1-\zeta^2}}$ (approximated as $1 \pm e^{-\zeta\omega_n t}$ for small/moderate $\zeta$).
3. For a **2% tolerance band**, the envelope decays to $0.02$ of the final value at $t = t_s$:
   $$e^{-\zeta\omega_n t_s} = 0.02 \implies -\zeta\omega_n t_s = \ln(0.02) = -3.912 \approx -4$$
4. Solving for $t_s$:
   $$t_s = \frac{4}{\zeta\omega_n} = 4\tau$$

#### 25. **Page 32, Q.6(a) (RUET 2023 Odd Semester (SECTION-B)):** What are the effects of adding a pole and a zero in a system? *(Exact duplicate also on: Page 59, Q2 (CT#04 on EEE 3105 (Section: A)); Page 22, Row 5 (Question Analysis Table (Year 20)))*

→ *Exact duplicate of Q.12 above — see answer to Q.12.*

#### 26. **Page 34, Q.3(a) (RUET 2022 Odd Semester (Page 2 of 3)):** Prove that the maximum overshoot occurs at $t_m = \frac{\cos^{-1}\zeta}{\omega_n\sqrt{1-\zeta^2}}$ for the case of transient response analysis of a second order system with impulse excitation. Here, $\zeta$ is damping ratio and $\omega_n$ is undamped natural frequency.

→ *Exact duplicate of Q.20 above — see answer to Q.20.*

#### 27. **Page 37, Q.4(c) (RUET 2021 Odd Semester (Page 2/2)):** Write short notes about the followings: (i) Absolute stability, (ii) damping ratio, (iii) frequency response, (iv) under-damped system. *(Exact duplicate also on: Page 9, Row 10 (c) (Question Analysis Table (Year 18)))*

→ *Exact duplicate of Q.10 above — see answer to Q.10.*

#### 28. **Page 38, Q.4(a) (RUET 2020 Odd Examination (SECTION-A)):** Consider the closed-loop system given by $\frac{C(s)}{R(s)} = \frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$ Determine the values of $\zeta$ and $\omega_n$ so that the system responds to a step input with approximately 5% overshoot and with a settling time of 2 sec (Use the 2% criterion). *(Exact duplicate also on: Page 21, Row 3 Q.4(a) (Question Analysis Table (Year 17)))*

→ *Exact duplicate of Q.19 above — see answer to Q.19.*

#### 29. **Page 39, Q.4(b) (RUET 2020 Odd Examination (Page 2/2)):** Write short notes about the followings: (a) critically damped system, (b) over damped system, (c) transition matrix, and (d) relative stability. *(Exact duplicate also on: Page 9, Row 13 (b) (Question Analysis Table (Year 17)))*

- **(a) Critically Damped System & (b) Overdamped System:** → *See Q.15 above.*
- **(c) Transition Matrix:** → *See Q.13(iii) above.*
- **(d) Relative Stability:** A quantitative measure of *how* stable a system is (i.e., how close its poles are to the $j\omega$-axis), measured by gain margin, phase margin, settling time, or damping ratio $\zeta$.

#### 30. **Page 39, Q.5(a) (RUET 2020 Odd Examination (SECTION-B)):** What is damping ratio and natural angular frequency? Explain the effect of damping ratio on the unit step response of a typical second order system. *(Exact duplicate also on: Page 21, Row 4 (a) (Question Analysis Table (Year 17)))*

→ *Very similar to Q.11 and Q.18 above — see answers to Q.11 and Q.18.*

#### 31. **Page 39, Q.5(b) (RUET 2020 Odd Examination (SECTION-B)):** When the system, shown in figure below, is subjected to a unit step input, the maximum overshoot and the peak time obtained are 25.4% and 3 sec, respectively. Determine the values of K and T. **[figure Involved]** *(Exact duplicate also on: Page 21, Row 5 (b) (Question Analysis Table (Year 17)); Page 57, Q1 (CT#02 on EEE 3105 (Section: B)))*

![[attachments/fig_p39_q_5_b.png]]

1. **Closed-Loop Transfer Function** (from $G(s) = \frac{K}{s(Ts+1)}$ with unity negative feedback):
   $$T(s) = \frac{G(s)}{1 + G(s)} = \frac{\frac{K}{s(Ts+1)}}{1 + \frac{K}{s(Ts+1)}} = \frac{K}{Ts^2 + s + K} = \frac{K/T}{s^2 + \frac{1}{T}s + \frac{K}{T}}$$
   Comparing with $\frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$: $\quad \omega_n^2 = \frac{K}{T}$, $\quad 2\zeta\omega_n = \frac{1}{T}$.
2. **Find $\zeta$ and $\omega_n$:**
   - $M_p = 0.254 \implies \zeta = \frac{-\ln(0.254)}{\sqrt{\pi^2 + \ln^2(0.254)}} \approx \mathbf{0.3998 \approx 0.4}$
   - $t_p = 3\text{ s} \implies \omega_d = \frac{\pi}{3} = 1.0472\text{ rad/s} \implies \omega_n = \frac{1.0472}{\sqrt{1 - 0.3998^2}} \approx \mathbf{1.1425\text{ rad/s}}$
3. **Solve for $T$ and $K$:**
   - $T = \frac{1}{2\zeta\omega_n} = \frac{1}{2(0.3998)(1.1425)} \approx \mathbf{1.095\text{ s}}$
   - $K = T\omega_n^2 = 1.0946 \times (1.1425)^2 \approx \mathbf{1.429}$

#### 32. **Page 40, Q.3(a) (RUET 2018 Odd Semester (SECTION-A)):** Write short notes about the followings: (i) Undamped system, (ii) Overdamped system, (iii) Transition matrix, and (iv) Detour *(Exact duplicate also on: Page 9, Row 14 (a) (Question Analysis Table (Year 15)))*

→ *Exact duplicate of Q.13 above — see answer to Q.13.*

#### 33. **Page 41, Q.4(a) (RUET 2018 Odd Semester (Page 2)):** What is the effect of feedback on time constant of a control system? Draw a typical transient response output for an underdamped second order system and show the locations of all the transient response specifications. *(Exact duplicate also on: Page 21, Row 7 (a) (Question Analysis Table (Year 15)))*

→ *Exact duplicate of Q.14 above — see answer to Q.14.*

#### 34. **Page 41, Q.4(b) (RUET 2018 Odd Semester (Page 2)):** Explain the relationship between damping ratio and % overshoot. For a system having transfer function, $\frac{C(s)}{R(s)} = \frac{64}{s^2 + 5s + 64}$; determine: (i) $\omega_n$, (ii) $\zeta$, and (iii) $\omega_d$. *(Exact duplicate also on: Page 21, Row 7 (b) (Question Analysis Table (Year 15)))*

- **Relationship between $\zeta$ and $\%M_p$:**
  $$\%M_p = e^{-\frac{\pi\zeta}{\sqrt{1-\zeta^2}}} \times 100$$
  As $\zeta$ increases ($0 \to 1$), $\%M_p$ decreases monotonically from $100\%$ to $0\%$.
- **For $T(s) = \frac{64}{s^2 + 5s + 64}$:**
  - **(i) Natural frequency:** $\omega_n^2 = 64 \implies \mathbf{\omega_n = 8\text{ rad/s}}$
  - **(ii) Damping ratio:** $2\zeta\omega_n = 5 \implies \zeta = \frac{5}{2(8)} = \mathbf{0.3125}$
  - **(iii) Damped frequency:** $\omega_d = \omega_n\sqrt{1-\zeta^2} = 8\sqrt{1 - 0.3125^2} \approx \mathbf{7.599\text{ rad/s}}$

#### 35. **Page 41, Q.4(c) (RUET 2018 Odd Semester (Page 2)):** Find the values of $K_1$ and $K_2$ so that $M_p = 25\%$ and $T_p = 4\text{s}$ for the control system shown in the following figure. Assume, unit step input. **[figure Involved]**

![[attachments/fig_p41_q_4_c.png]]

1. **Closed-Loop Transfer Function** (forward path $G(s) = \frac{K_1}{s^2}$, feedback $H(s) = 1 + K_2 s$):
   $$T(s) = \frac{G(s)}{1 + G(s)H(s)} = \frac{\frac{K_1}{s^2}}{1 + \frac{K_1(1 + K_2 s)}{s^2}} = \frac{K_1}{s^2 + K_1 K_2 s + K_1}$$
   Comparing with $\frac{\omega_n^2}{s^2 + 2\zeta\omega_n s + \omega_n^2}$ gives $\omega_n^2 = K_1$ and $2\zeta\omega_n = K_1 K_2$.
2. **Find $\zeta$ and $\omega_n$:**
   - $M_p = 0.25 \implies \zeta = \frac{-\ln(0.25)}{\sqrt{\pi^2 + \ln^2(0.25)}} \approx 0.4037$
   - $T_p = 4\text{ s} \implies \omega_d = \frac{\pi}{4} = 0.7854\text{ rad/s} \implies \omega_n = \frac{0.7854}{\sqrt{1 - 0.4037^2}} \approx 0.8585\text{ rad/s}$
3. **Solve for $K_1$ and $K_2$:**
   - $K_1 = \omega_n^2 = (0.8585)^2 \approx \mathbf{0.737}$
   - $K_2 = \frac{2\zeta\omega_n}{K_1} = \frac{2(0.4037)(0.8585)}{0.737} \approx \mathbf{0.941}$

#### 36. **Page 42, Q.2(a) (RUET 2017 Odd Semester (SECTION-A)):** Find the followings for the system shown below: (i) The equivalent single block that represents the transfer function, $T(s) = C(s)/R(s)$. (ii) The damping ratio, natural frequency, percent overshoot, settling time, peak time, rise time, and damped frequency of oscillation. **[figure Involved]**

![[attachments/fig_p42_q_2_a.png]]

1. **(i) Equivalent Transfer Function:**
   - Inner loop: forward $\frac{20}{s(s+1)}$, negative feedback $0.2s$:
     $$G_{\text{inner}}(s) = \frac{\frac{20}{s(s+1)}}{1 + \frac{20(0.2s)}{s(s+1)}} = \frac{\frac{20}{s(s+1)}}{1 + \frac{4}{s+1}} = \frac{20}{s(s + 1 + 4)} = \frac{20}{s(s + 5)}$$
   - Parallel blocks at input: $10 + 10 = 20 \implies$ total forward path $G(s) = 20 \cdot \frac{20}{s(s+5)} = \frac{400}{s(s+5)}$.
   - Outer unity negative feedback:
     $$T(s) = \frac{C(s)}{R(s)} = \frac{\frac{400}{s(s+5)}}{1 + \frac{400}{s(s+5)}} = \frac{400}{s^2 + 5s + 400}$$
2. **(ii) Time-Domain Parameters:**
   - **Natural frequency:** $\omega_n = \sqrt{400} = \mathbf{20\text{ rad/s}}$
   - **Damping ratio:** $\zeta = \frac{5}{2(20)} = \mathbf{0.125}$
   - **Damped frequency:** $\omega_d = 20\sqrt{1 - 0.125^2} \approx \mathbf{19.843\text{ rad/s}}$
   - **Percent overshoot:** $\%M_p = e^{-\frac{\pi(0.125)}{\sqrt{1-0.125^2}}}\times 100 \approx \mathbf{67.3\%}$
   - **Peak time:** $t_p = \frac{\pi}{19.843} \approx \mathbf{0.158\text{ s}}$
   - **Rise time:** $\beta = \cos^{-1}(0.125) = 1.4455\text{ rad} \implies t_r = \frac{\pi - 1.4455}{19.843} \approx \mathbf{0.0855\text{ s}}$
   - **Settling time (2%):** $t_s = \frac{4}{0.125 \times 20} = \mathbf{1.60\text{ s}}$

#### 37. **Page 42, Q.2(c) (RUET 2017 Odd Semester (SECTION-A)):** What is the difference between the natural frequency and the damped frequency of oscillation? *(Exact duplicate also on: Page 7, Q.(40) (Handwritten Theory Questions List))*

- **Natural Frequency ($\omega_n$):** The frequency of oscillation if the system had **zero damping** ($\zeta = 0$). It depends only on energy-storage elements (e.g., $\sqrt{K/M}$ or $1/\sqrt{LC}$).
- **Damped Frequency ($\omega_d$):** The **actual frequency of oscillation** observed in an underdamped system ($0 < \zeta < 1$). It is always smaller than $\omega_n$:
  $$\omega_d = \omega_n\sqrt{1 - \zeta^2} < \omega_n$$

#### 38. **Page 45, Q.3(b) (RUET 2016 Odd Semester (SECTION-A)):** Write short notes about the followings: (i) critically damped system, (ii) over damped system, and (iii) transition matrix.

→ *Very similar to Q.15 and Q.13(iii) above — see answers to Q.15 and Q.13(iii).*

#### 39. **Page 46, Q.4(c) (RUET 2016 Odd Semester (Page 2)):** Design the value of gain K, for the following feedback control system, so that the system will respond with a 10% overshoot. **[figure Involved]**

![[attachments/fig_p46_q_4_c.png]]

1. **Closed-Loop Transfer Function** (from $G(s) = \frac{K}{s(s+5)}$ with unity negative feedback):
   $$T(s) = \frac{G(s)}{1 + G(s)} = \frac{\frac{K}{s(s+5)}}{1 + \frac{K}{s(s+5)}} = \frac{K}{s^2 + 5s + K} \implies \omega_n^2 = K,\quad 2\zeta\omega_n = 5$$
2. **Find $\zeta$ for $M_p = 0.10$:**
   $$\zeta = \frac{-\ln(0.10)}{\sqrt{\pi^2 + \ln^2(0.10)}} \approx 0.5912$$
3. **Solve for $\omega_n$ and $K$:**
   $$\omega_n = \frac{5}{2\zeta} = \frac{5}{2(0.5912)} \approx 4.229\text{ rad/s} \implies K = \omega_n^2 \approx \mathbf{17.88}$$

#### 40. **Page 46, Q.8(b) (RUET 2016 Odd Semester (SECTION-B)):** What is the effect of adding a pole and zero in a system? What is detouring?

→ *Very similar to Q.12 and Q.13(iv) above — see answers to Q.12 and Q.13(iv).*

#### 41. **Page 48, Q.4(b) (RUET 2015 3rd Year 5th Semester (Page 2 of 2)):** A servo system is given by the following block diagram. Determine the value of $K_1$ and $K_2$, so that the maximum overshoot is 30% of a unit step response and the peak time is 2.2 sec. **[figure Involved]**

![[attachments/fig_p48_q_4_b.png]]

Same topology as Q.35: $T(s) = \frac{K_1}{s^2 + K_1 K_2 s + K_1}$, so $\omega_n^2 = K_1$ and $2\zeta\omega_n = K_1 K_2$.
- $M_p = 0.30 \implies \zeta = \frac{-\ln(0.30)}{\sqrt{\pi^2 + \ln^2(0.30)}} \approx 0.3579$
- $t_p = 2.2\text{ s} \implies \omega_d = \frac{\pi}{2.2} = 1.4280\text{ rad/s} \implies \omega_n = \frac{1.4280}{\sqrt{1 - 0.3579^2}} \approx 1.5293\text{ rad/s}$
- **$K_1 = \omega_n^2 \approx \mathbf{2.339}$**
- **$K_2 = \frac{2\zeta\omega_n}{K_1} \approx \mathbf{0.468}$**

#### 42. **Page 48, Q.4(c) (RUET 2015 3rd Year 5th Semester (Page 2 of 2)):** Explain the critically damped and overdamped conditions.

→ *Very similar to Q.15 above — see answer to Q.15.*

#### 43. **Page 49, Q.6(a) (RUET 2015/Old Semester (Section-B cont.)):** Describe the effect of adding a pole and a zero to a closed-loop transfer function on system performance. *(Exact duplicate also on: Page 53, Q.5(c) (RUET 2013 3rd Year 6th Semester (SECTION B)))*

→ *Very similar to Q.12 above — see answer to Q.12.*

#### 44. **Page 50, Q.3(b) (RUET 2014 3rd Year 6th Semester (SECTION-A)):** Define rise time and peak time. Show that the maximum % overshoot of a second order system for unit step response is $\% M_p = e^{-\frac{\pi\zeta}{\sqrt{1-\zeta^2}}} \times 100$.

- **Rise Time ($t_r$):** Time required for the step response to rise from $0\%$ to $100\%$ of its final value (for underdamped systems) or $10\%$ to $90\%$ (for overdamped systems).
- **Peak Time ($t_p$):** Time required for the step response to reach its first (maximum) peak.
- **Derivation of $\%M_p$:**
  1. Unit step response: $c(t) = 1 - \frac{e^{-\zeta\omega_n t}}{\sqrt{1-\zeta^2}}\sin(\omega_d t + \beta)$, where $\tan\beta = \frac{\sqrt{1-\zeta^2}}{\zeta}$, so $\sin\beta = \sqrt{1-\zeta^2}$ and $\cos\beta = \zeta$.
  2. At peak time $t = t_p = \frac{\pi}{\omega_d}$, we have $\omega_d t_p = \pi$, and using $\sin(\pi + \beta) = -\sin\beta = -\sqrt{1-\zeta^2}$:
     $$c(t_p) = 1 - \frac{e^{-\zeta\omega_n (\pi/\omega_d)}}{\sqrt{1-\zeta^2}}(-\sqrt{1-\zeta^2}) = 1 + e^{-\frac{\pi\zeta}{\sqrt{1-\zeta^2}}}$$
  3. Maximum percent overshoot ($c(\infty) = 1$):
     $$\%M_p = \frac{c(t_p) - c(\infty)}{c(\infty)} \times 100 = e^{-\frac{\pi\zeta}{\sqrt{1-\zeta^2}}} \times 100$$

#### 45. **Page 50, Q.3(c) (RUET 2014 3rd Year 6th Semester (SECTION-A)):** A system has shown in following figure. Determine the value of k, where the system has a damping ratio of $\zeta$ of [faint value, ~0.7] and undamped natural frequency $\omega_n$ of 4 rad/sec. **[figure Involved]**

![[attachments/fig_p50_q_3_c.png]]

1. **Closed-Loop Transfer Function:**
   - Inner negative feedback loop (forward $\frac{K}{s+2}$, feedback $k$):
     $$G_{\text{inner}}(s) = \frac{\frac{K}{s+2}}{1 + \frac{kK}{s+2}} = \frac{K}{s + 2 + kK}$$
   - Cascade with $\frac{1}{s}$: $G(s) = \frac{K}{s(s + 2 + kK)}$.
   - Outer unity negative feedback:
     $$T(s) = \frac{G(s)}{1 + G(s)} = \frac{\frac{K}{s(s+2+kK)}}{1 + \frac{K}{s(s+2+kK)}} = \frac{K}{s^2 + (2 + kK)s + K}$$
2. **Match with $\omega_n = 4\text{ rad/s}$ and $\zeta = 0.7$:**
   - $K = \omega_n^2 = 4^2 = \mathbf{16}$
   - $2 + kK = 2\zeta\omega_n = 2(0.7)(4) = 5.6 \implies 16k = 3.6 \implies \mathbf{k = 0.225}$

#### 46. **Page 51, Q.7(c) (RUET 2014 3rd Year 6th Semester (SECTION-B)):** What are effects of adding poles and zeros in the system?

→ *Exact duplicate of Q.12 above — see answer to Q.12.*

#### 47. **Page 52, Q.3(c) (RUET 2013 3rd Year 6th Semester (SECTION A)):** Show graphically the unit step response of the second order system for different values of damping ratio.

Sketch $c(t)$ vs. $\omega_n t$ starting from $c(0) = 0$ toward $c(\infty) = 1$:
- **$\zeta = 0$ (Undamped):** Sinusoid oscillating continuously between $0$ and $2$.
- **$0 < \zeta < 1$ (Underdamped):** Overshoots $1.0$ and oscillates with decaying amplitude (smaller $\zeta \implies$ higher peak, more oscillations).
- **$\zeta = 1$ (Critically Damped):** Rises smoothly to $1.0$ as fast as possible with **no overshoot**.
- **$\zeta > 1$ (Overdamped):** Rises smoothly to $1.0$ **more slowly** than $\zeta = 1$, with no overshoot.

#### 48. **Page 53, Q.4(a) (RUET 2013 3rd Year 6th Semester (Page 2)):** Consider the system [shown in the figure below so] that the system has a damping ratio $\zeta$ of 0.7 and an undamped natural frequency $\omega_n$ of 4 rad/sec. Then obtain the rise time $t_r$, peak time $t_p$, maximum overshoot $M_p$ and settling time $t_s$ in the unit-step response. **[figure Involved]**

![[attachments/fig_p53_q_4_a.png]]

Given $\zeta = 0.7$, $\omega_n = 4\text{ rad/s}$ (so $K = 16, k = 0.225$ as in Q.45):
- $\omega_d = \omega_n\sqrt{1-\zeta^2} = 4\sqrt{1 - 0.7^2} \approx 2.857\text{ rad/s}$
- **Rise time:** $\beta = \cos^{-1}(0.7) = 0.7954\text{ rad} \implies t_r = \frac{\pi - 0.7954}{2.857} \approx \mathbf{0.821\text{ s}}$
- **Peak time:** $t_p = \frac{\pi}{2.857} \approx \mathbf{1.100\text{ s}}$
- **Maximum overshoot:** $\%M_p = e^{-\frac{\pi(0.7)}{\sqrt{1-0.7^2}}} \times 100 \approx \mathbf{4.60\%}$
- **Settling time (2%):** $t_s = \frac{4}{\zeta\omega_n} = \frac{4}{0.7 \times 4} \approx \mathbf{1.429\text{ s}}$

#### 49. **Page 55, Q.1 (CT-02/21-Series/B-Section):** Consider the following system, (a) determine the Rise time($t_r$), Peak time($t_p$), maximum overshoot($M_p$) and the settling time($t_s$) in the unit step response. (b) Determine the steady state error for the unit-step response, unit-ramp response, unit-Parabolic response. $$\frac{C(s)}{R(s)} = \frac{9}{s^2+5s+9}$$

1. **(a) Transient Response Specifications:**
   - $\omega_n = \sqrt{9} = 3\text{ rad/s}$, $\quad 2\zeta\omega_n = 5 \implies \zeta = \frac{5}{6} \approx 0.8333$
   - $\omega_d = 3\sqrt{1 - (5/6)^2} = \frac{\sqrt{11}}{2} \approx 1.658\text{ rad/s}$
   - **Rise time:** $\beta = \cos^{-1}(5/6) = 0.5857\text{ rad} \implies t_r = \frac{\pi - 0.5857}{1.658} \approx \mathbf{1.541\text{ s}}$
   - **Peak time:** $t_p = \frac{\pi}{1.658} \approx \mathbf{1.895\text{ s}}$
   - **Maximum overshoot:** $\%M_p = e^{-\frac{\pi(5/6)}{\sqrt{1-(5/6)^2}}} \times 100 \approx \mathbf{0.877\%}$
   - **Settling time (2%):** $t_s = \frac{4}{\zeta\omega_n} = \frac{4}{2.5} = \mathbf{1.60\text{ s}}$

2. **(b) Steady-State Errors:**
   - Assuming unity feedback, solve for open-loop $G(s)$ from $T(s) = \frac{G(s)}{1 + G(s)}$:
     $$G(s) = \frac{T(s)}{1 - T(s)} = \frac{\frac{9}{s^2+5s+9}}{1 - \frac{9}{s^2+5s+9}} = \frac{9}{(s^2+5s+9) - 9} = \frac{9}{s(s+5)} \quad (\text{Type 1 system})$$
     - **Unit-step:** $K_p = \lim_{s\to 0} \frac{9}{s(s+5)} = \infty \implies e_{ss} = \frac{1}{1 + K_p} = \mathbf{0}$
     - **Unit-ramp:** $K_v = \lim_{s\to 0} s\frac{9}{s(s+5)} = \frac{9}{5} = 1.8 \implies e_{ss} = \frac{1}{K_v} = \frac{5}{9} \approx \mathbf{0.556}$
     - **Unit-parabolic:** $K_a = \lim_{s\to 0} s^2\frac{9}{s(s+5)} = 0 \implies e_{ss} = \frac{1}{K_a} = \mathbf{\infty}$

#### 50. **Page 57, Q2 (CT#02 on EEE 3105 (Section: B)):** Write short notes on maximum overshoot and settling time with suitable figures.

- **Maximum Overshoot ($M_p$):** The maximum peak value of the response curve measured from unity (desired steady-state value):
  $$\%M_p = \frac{c(t_p) - c(\infty)}{c(\infty)} \times 100 = e^{-\frac{\pi\zeta}{\sqrt{1-\zeta^2}}} \times 100$$
  It indicates the **relative stability** of the system.
- **Settling Time ($t_s$):** The time required for the response curve to reach and stay within a specified tolerance band (typically $\pm 2\%$ or $\pm 5\%$) of its final steady-state value:
  $$t_s \approx \frac{4}{\zeta\omega_n}\; (2\%\text{ band}), \qquad t_s \approx \frac{3}{\zeta\omega_n}\; (5\%\text{ band})$$

#### 51. **Page 59, Q1 (CT#03 on EEE 3105 (Section: A)):** What is meant by time response? Differentiate between critically damped and over-damped system.

- **Time Response:** The output behavior $c(t)$ of a control system as a function of time $t$ when subjected to an input signal, consisting of a **transient response** (decays as $t \to \infty$) and a **steady-state response** (as $t \to \infty$).
- **Critically Damped vs. Overdamped:** → *See Q.15 above.*

#### 52. **Page 61, Q1 (CT#02 on EEE 3105 (Section: B (21 Series))):** Prove that the expression of maximum overshoot of a second order dynamic system is $M_p = e^{-\frac{\pi\zeta}{\sqrt{1-\zeta^2}}} \times 100$ where the symbols have their usual meaning.

→ *Exact duplicate of Q.44 above — see derivation in Q.44.*

#### 53. **Page 64, Q1 (CT#02 on EEE 3105 (Section: A, 21 Series)):** A unity-feedback control system has the open-loop transfer function $$G(s) = \frac{K}{s(Ts+1)}$$ If the system responds to a unit step input with a peak time of 3 seconds and a maximum overshoot of 25.4%, determine the system parameters $K$ and $T$.

→ *Exact duplicate of Q.31 above — see answer to Q.31 ($T \approx 1.095\text{ s}$, $K \approx 1.429$).*

#### 54. **Page 64, Q2 (CT#02 on EEE 3105 (Section: A, 21 Series)):** Derive the expression for the settling time of a second-order dynamic system in response to a unit step input, assuming a 4% tolerance band.

Following the same steps as Q.24, for a **4% tolerance band**, the envelope $e^{-\zeta\omega_n t_s}$ decays to $0.04$:
$$e^{-\zeta\omega_n t_s} = 0.04 \implies -\zeta\omega_n t_s = \ln(0.04) \approx -3.219$$
Therefore:
$$t_s = \frac{3.219}{\zeta\omega_n}$$

#### 55. **Page 66, Q.1 (CT-03/20-Series/C-Section):** Discuss and draw with neat sketch the following terms: (i) undamped, (ii) underdamped, (iii) critical damped, (iv) overdamped, with roots positions

→ *Very similar to Q.23 and Q.47 above — see answers to Q.23 and Q.47.*

#### 56. **Page 66, Q.2 (CT-03/20-Series/C-Section):** Show that the rise time $t_r = \frac{\pi - \beta}{\omega_d}$, where symbols have their usual meanings.

1. The unit step response of an underdamped 2nd-order system is:
   $$c(t) = 1 - \frac{e^{-\zeta\omega_n t}}{\sqrt{1-\zeta^2}}\sin(\omega_d t + \beta), \qquad \beta = \cos^{-1}\zeta$$
2. By definition, at the rise time $t = t_r$, the response reaches $1.0$ (100% of final value) for the first time:
   $$c(t_r) = 1 \implies \frac{e^{-\zeta\omega_n t_r}}{\sqrt{1-\zeta^2}}\sin(\omega_d t_r + \beta) = 0 \implies \sin(\omega_d t_r + \beta) = 0$$
3. Taking the first positive solution ($\omega_d t_r + \beta = \pi$):
   $$\omega_d t_r = \pi - \beta \implies t_r = \frac{\pi - \beta}{\omega_d}$$

#### 57. **Page 69, Q2 (Class Test (Page 2)):** Differentiate between over damped and critically damped system.

→ *Very similar to Q.15 above — see answer to Q.15.*

---

### **Steady-State Errors & Static Error Constants**

> [!abstract]- Core Concepts: Steady-State Errors & Dynamic Error Coefficients
> - **Steady-State Error ($e_{ss}$):** $e_{ss} = \lim_{t\to\infty} e(t) = \lim_{s\to 0} s E(s) = \lim_{s\to 0} \frac{s R(s)}{1 + G(s)}$ (for unity feedback).
> - **Static Error Constants (Unity Feedback):**
>   - Position: $K_p = \lim_{s\to 0} G(s) \implies e_{ss,\text{step}} = \frac{1}{1 + K_p}$
>   - Velocity: $K_v = \lim_{s\to 0} s G(s) \implies e_{ss,\text{ramp}} = \frac{1}{K_v}$
>   - Acceleration: $K_a = \lim_{s\to 0} s^2 G(s) \implies e_{ss,\text{parabolic}} = \frac{1}{K_a}$
> - **Dynamic Error Coefficients:** Expanding $E(s)/R(s) = \frac{1}{1+G(s)} = \frac{1}{K_0} + \frac{1}{K_1}s + \frac{1}{K_2}s^2 + \dots$ (or $C_0 + C_1 s + \frac{C_2}{2!}s^2 + \dots$):
>   $$e_{ss}(t) = C_0 r(t) + C_1 \dot{r}(t) + \frac{C_2}{2!} \ddot{r}(t) + \dots$$

#### 58. **Page 2, Q.(06) (Handwritten Theory Questions List):** Define steady-state error.

**Steady-state error ($e_{ss}$)** is the difference between the desired reference input $r(t)$ and the actual system output $c(t)$ as time approaches infinity ($t \to \infty$):
$$e_{ss} = \lim_{t\to\infty} [r(t) - c(t)] = \lim_{s\to 0} s E(s)$$

#### 59. **Page 14, Row 6 (clipped) (Question Analysis Table (Year 19)):** Evaluate the dynamic error co-efficient when the system is subjected to r(t). [Partially clipped in table scan]

→ *This is the clipped version of Q.64 below — see answer to Q.64.*

#### 60. **Page 21, Row 6 (c) (Question Analysis Table (Year 17)):** Evaluate the dynamic error co-efficients whose $G(s) = \frac{10}{0.1s^2 + 10s}$ and $H(s) = 1$ Input $r(t) = A_0 + A_1 t + \frac{A_2}{2}t^2$.

1. **Error Transfer Function** (dividing numerator and denominator by $10$):
   $$\frac{E(s)}{R(s)} = \frac{1}{1 + G(s)H(s)} = \frac{1}{1 + \frac{10}{0.1s^2 + 10s}} = \frac{0.1s^2 + 10s}{0.1s^2 + 10s + 10} = \frac{s + 0.01s^2}{1 + s + 0.01s^2}$$
2. **Power Series Expansion** (long division in ascending powers of $s$):
   - First term: $\frac{s}{1} = s$; subtract $s(1 + s + 0.01s^2) = s + s^2 + 0.01s^3$ from $(s + 0.01s^2)$ $\to$ remainder $-0.99s^2 - 0.01s^3$.
   - Second term: $\frac{-0.99s^2}{1} = -0.99s^2$; subtract $-0.99s^2(1 + s + 0.01s^2)$ $\to$ remainder $+0.98s^3 + \dots$
   $$\frac{s + 0.01s^2}{1 + s + 0.01s^2} = 0 + s - 0.99s^2 + 0.98s^3 - \dots$$
3. **Dynamic Error Coefficients** (matching $E(s)/R(s) = C_0 + C_1 s + \frac{C_2}{2!}s^2 + \dots$):
   - **$C_0 = 0$**
   - **$C_1 = 1$**
   - **$\frac{C_2}{2!} = -0.99 \implies C_2 = -1.98$**
4. **Dynamic Error Series** (for $r(t) = A_0 + A_1 t + \frac{A_2}{2}t^2$, we have $\dot{r}(t) = A_1 + A_2 t$ and $\ddot{r}(t) = A_2$):
   $$e_{ss}(t) = C_0 r(t) + C_1 \dot{r}(t) + \frac{C_2}{2!}\ddot{r}(t) = 0 + (1)(A_1 + A_2 t) - 0.99 A_2 = A_1 + A_2 t - 0.99 A_2$$

#### 61. **Page 23, Row 5 (Question Analysis Table (Year 21)):** In steady state curve, find the following system's steady state error value for different input types. **[figure Involved]**

![[attachments/fig_p23_row_5.png]]

Unity feedback with $G(s) = \frac{k}{s(s+2)}$ (Type 1 system):
1. **Unit Step Input:** $K_p = \lim_{s\to 0} \frac{k}{s(s+2)} = \infty \implies e_{ss} = \frac{1}{1+K_p} = \mathbf{0}$
2. **Unit Ramp Input:** $K_v = \lim_{s\to 0} s\frac{k}{s(s+2)} = \frac{k}{2} \implies e_{ss} = \frac{1}{K_v} = \mathbf{\frac{2}{k}}$
3. **Unit Parabolic Input:** $K_a = \lim_{s\to 0} s^2\frac{k}{s(s+2)} = 0 \implies e_{ss} = \frac{1}{K_a} = \mathbf{\infty}$

#### 62. **Page 32, Q.4(c) (RUET 2023 Odd Semester (Page 2/2)):** Define steady-state error. Find the steady-state error of the following system for different types of inputs. **[figure Involved]** *(Exact duplicate also on: Page 23, Row 6 (Question Analysis Table (Year 20)))*

![[attachments/fig_p32_q_4_c.png]]

- **Steady-State Error:** → *See Q.58 above.*
- **Error for Different Inputs** ($G(s) = \frac{1}{Ts(s+1)}$, Type 1, unity feedback):
  1. **Unit Step:** $K_p = \infty \implies e_{ss} = \mathbf{0}$
  2. **Unit Ramp:** $K_v = \lim_{s\to 0} s \frac{1}{Ts(s+1)} = \frac{1}{T} \implies e_{ss} = \frac{1}{K_v} = \mathbf{T}$
  3. **Unit Parabolic:** $K_a = 0 \implies e_{ss} = \mathbf{\infty}$

#### 63. **Page 34, Q.3(b) (RUET 2022 Odd Semester (Page 2 of 3)):** Find the steady-state error of the following system for unit step input. **[figure Involved]** *(Exact duplicate also on: Page 24, Row 1 (Fig. 3b) (Question Analysis Table (Year 19)))*

![[attachments/fig_p34_q_3_b.png]]

Non-unity feedback with $G(s) = \frac{100}{s(s+10)}$ and $H(s) = \frac{1}{s+5}$:
1. **Closed-loop transfer function:**
   $$T(s) = \frac{G(s)}{1 + G(s)H(s)} = \frac{\frac{100}{s(s+10)}}{1 + \frac{100}{s(s+10)(s+5)}} = \frac{100(s+5)}{s(s+10)(s+5) + 100}$$
2. **Error for unit step input** ($R(s) = 1/s$, $E(s) = R(s) - C(s) = [1 - T(s)]R(s)$):
   $$e_{ss} = \lim_{s\to 0} s[1 - T(s)]\frac{1}{s} = 1 - T(0) = 1 - \frac{100(0 + 5)}{0 + 100} = 1 - 5 = \mathbf{-4}$$
   *(Note: Since $H(0) = 1/5 \neq 1$, the system tracks $R(s)/H(0) = 5$ instead of $1$, yielding $e_{ss} = 1 - 5 = -4$.)*

#### 64. **Page 34, Q.4(a) (RUET 2022 Odd Semester (Page 2 of 3)):** Consider the system whose $G(s) = \frac{10}{0.1s^2 + 10s}$, $H(s) = 1$ and $r(t) = A_0 + A_1 t + \frac{A_2}{2}t^2$. Evaluate the dynamic error co-efficient when the system is subjected to $r(t)$. *(Exact duplicate also on: Page 20, Row 8 (Question Analysis Table (Year 19)))*

→ *Exact duplicate of Q.60 above — see answer to Q.60.*

#### 65. **Page 36, Q.3(c) (RUET 2021 Odd Semester (SECTION-A)):** Define steady-state error. Find the steady-state error of the following system for different types of inputs. **[figure Involved]** *(Exact duplicate also on: Page 24, Row 2 (c) (Question Analysis Table (Year 18)))*

![[attachments/fig_p36_q_3_c.png]]

- **Steady-State Error:** → *See Q.58 above.*
- **Error for Different Inputs** ($G(s) = \frac{1}{Ts+1}$, Type 0, unity feedback):
  1. **Unit Step:** $K_p = \lim_{s\to 0} \frac{1}{Ts+1} = 1 \implies e_{ss} = \frac{1}{1+K_p} = \frac{1}{1+1} = \mathbf{0.5}$
  2. **Unit Ramp:** $K_v = 0 \implies e_{ss} = \mathbf{\infty}$
  3. **Unit Parabolic:** $K_a = 0 \implies e_{ss} = \mathbf{\infty}$

#### 66. **Page 38, Q.3(c) (RUET 2020 Odd Examination (SECTION-A)):** Consider a unity feedback control system with the closed-loop transfer function $$\frac{C(s)}{R(s)} = \frac{Ks+b}{s^2+as+b}$$ Determine the open-loop transfer function. Also determine the steady-state error for the unit ramp response. *(Exact duplicate also on: Page 12, Row 7 (c) (Question Analysis Table (Year 17)); Page 24, Row 3 (c) (Question Analysis Table (Year 17)))*

1. **Open-Loop Transfer Function:**
   Since $T(s) = \frac{G(s)}{1 + G(s)}$, solving for $G(s)$ gives:
   $$G(s) = \frac{T(s)}{1 - T(s)} = \frac{\frac{Ks + b}{s^2 + as + b}}{1 - \frac{Ks + b}{s^2 + as + b}} = \frac{Ks + b}{(s^2 + as + b) - (Ks + b)} = \frac{Ks + b}{s(s + a - K)}$$
2. **Steady-State Error for Unit Ramp Response:**
   - Velocity error constant: $K_v = \lim_{s\to 0} sG(s) = \frac{b}{a - K}$
   - **Steady-state error:** $e_{ss} = \frac{1}{K_v} = \mathbf{\frac{a - K}{b}}$

#### 67. **Page 39, Q.5(c) (RUET 2020 Odd Examination (SECTION-B)):** Evaluate the dynamic error co-efficients whose $G(s) = \frac{10}{0.1s^2+10s}$ and $H(s) = 1$ Input $r(t) = A_0 + A_1 t + \frac{A_2}{2}t^2$.

→ *Exact duplicate of Q.60 above — see answer to Q.60.*

#### 68. **Page 43, Q.4(b) (RUET 2017 Odd Semester (Page 2)):** A unity feedback system has the following forward transfer function. $$G(s) = \frac{K(s+2)}{(s+14)(s+18)}$$ Find the value of K to yield a 10% error in the steady state?

For a Type 0 system with unit step input, a $10\%$ steady-state error means $e_{ss} = 0.10$:
1. $K_p = \lim_{s\to 0} G(s) = \frac{2K}{14 \times 18} = \frac{K}{126}$
2. $e_{ss} = \frac{1}{1 + K_p} = 0.10 \implies 1 + K_p = 10 \implies K_p = 9$
3. $\frac{K}{126} = 9 \implies \mathbf{K = 1134}$

#### 69. **Page 43, Q.4(c) (RUET 2017 Odd Semester (Page 2)):** Find the system type of the following system. **[figure Involved]**

![[attachments/fig_p43_q_4_c.png]]

1. Notice there are **two parallel feedback paths** from $C(s)$ to the summing junction: $(s+2)$ and $1$.
2. Combined feedback: $H(s) = (s + 2) + 1 = s + 3$.
3. Open-loop transfer function:
   $$G(s)H(s) = \frac{5}{s(s+1)(s+2)} \cdot (s+3)$$
4. Since there is **1 pole at the origin ($s = 0$)** in $G(s)H(s)$, this is a **Type 1** system.

#### 70. **Page 45, Q.3(c) (RUET 2016 Odd Semester (SECTION-A)):** What is damping? Consider a unity feedback control system with the closed-loop transfer function $$\frac{C(s)}{R(s)} = \frac{Ks+b}{s^2+as+b}$$ Determine the open-loop transfer function. Also, determine the steady state error for the unit ramp response.

- **Damping:** → *See Q.16 above.*
- **Open-loop TF & Ramp $e_{ss}$:** → *Exact duplicate of Q.66 above — see answer to Q.66.*

#### 71. **Page 48, Q.4(a) (RUET 2015 3rd Year 5th Semester (Page 2 of 2)):** Define steady state error. A unit feedback control system has the following transfer function $$G(s) = \frac{K_1}{s(s+1)(0.5s+1)}.$$ Determine the steady state error for the input $r(t) = 3t$ and $K_1 = 3$.

- **Steady-State Error:** → *See Q.58 above.*
- **Calculation:**
  - $r(t) = 3t \implies R(s) = \frac{3}{s^2}$ (ramp of slope $3$).
  - $K_v = \lim_{s\to 0} sG(s) = K_1 = 3$.
  - $e_{ss} = \frac{3}{K_v} = \frac{3}{3} = \mathbf{1}$

#### 72. **Page 51, Q.5(a) (RUET 2014 3rd Year 6th Semester (SECTION-B)):** Define steady state error, find the steady state error of the following system for different types of inputs. **[figure Involved]**

![[attachments/fig_p51_q_5_a.png]]

→ *Exact duplicate of Q.65 above ($G(s) = \frac{1}{1+Ts}$, Type 0, unity feedback) — see answer to Q.65.*

#### 73. **Page 66, Q.3 (CT-03/20-Series/C-Section):** Find out dynamics error coefficients and dynamic series of the system the system having $G(s) = \frac{100}{s(s+10)}$ and $H(s) = 1$ for the inputs $r(t) = A + At^3$

1. **Error Transfer Function** (dividing numerator and denominator by $100$):
   $$\frac{E(s)}{R(s)} = \frac{1}{1 + G(s)} = \frac{1}{1 + \frac{100}{s(s+10)}} = \frac{s(s+10)}{s^2 + 10s + 100} = \frac{0.1s + 0.01s^2}{1 + 0.1s + 0.01s^2}$$
2. **Power Series Expansion** (long division in ascending powers of $s$):
   - First term: $\frac{0.1s}{1} = 0.1s$; subtract $0.1s(1 + 0.1s + 0.01s^2) = 0.1s + 0.01s^2 + 0.001s^3$ from $(0.1s + 0.01s^2)$ $\to$ remainder $-0.001s^3$.
   - Second non-zero term: $\frac{-0.001s^3}{1} = -0.001s^3$ (the $s^2$ term vanishes).
   $$\frac{0.1s + 0.01s^2}{1 + 0.1s + 0.01s^2} = 0 + 0.1s + 0\cdot s^2 - 0.001s^3 + \dots$$
3. **Dynamic Error Coefficients** ($C_0 + C_1 s + \frac{C_2}{2!}s^2 + \frac{C_3}{3!}s^3 + \dots$):
   - **$C_0 = 0$**, **$C_1 = 0.1$**, **$C_2 = 0$**, **$\frac{C_3}{6} = -0.001 \implies C_3 = -0.006$**
4. **Dynamic Error Series** for $r(t) = A + At^3$ ($\dot{r} = 3At^2$, $\ddot{r} = 6At$, $\dddot{r} = 6A$):
   $$e_{ss}(t) = 0.1(3At^2) - 0.001(6A) = 0.3At^2 - 0.006A$$

---

### **Control of Transient Response & Basic Control Actions**

> [!abstract]- Core Concepts: Basic Control Actions (P, I, D, PD, PI, PID)
> - **Proportional (P) Control ($G_c = K_p$):** Reduces rise time and steady-state error, but cannot eliminate $e_{ss}$ for Type 0 systems; large $K_p$ reduces stability.
> - **Integral (I) Control ($G_c = K_i/s$):** Increases the **system type by 1** (adds a pole at $s=0$), **eliminating steady-state error** for step inputs, but can degrade transient stability.
> - **Derivative (D) Control ($G_c = K_d s$):** Adds a **zero** (anticipatory action), increasing damping, reducing overshoot $M_p$, and improving transient stability, but has no effect on steady-state error.

#### 74. **Page 3, Q.(09) (Handwritten Theory Questions List):** Integral control provides better improvement over proportional control in terms of elimination of steady-state error. Mathematically prove it.

Consider a Type 0 plant $G_p(s) = \frac{K}{\tau s + 1}$ with unity negative feedback and a unit step input $R(s) = \frac{1}{s}$:

1. **With Proportional (P) Controller ($G_c(s) = K_p$):**
   - Open-loop TF: $G(s) = \frac{K_p K}{\tau s + 1}$
   - Position error constant: $K_{\text{pos}} = \lim_{s\to 0} G(s) = K_p K$
   - Steady-state error:
     $$e_{ss,\text{P}} = \frac{1}{1 + K_p K} \neq 0$$
   A finite steady-state error always remains (cannot be zero for finite $K_p$).

2. **With Integral (I) Controller ($G_c(s) = \frac{K_i}{s}$):**
   - Open-loop TF: $G(s) = \frac{K_i K}{s(\tau s + 1)}$ (system type increases from Type 0 to **Type 1**)
   - Position error constant: $K_{\text{pos}} = \lim_{s\to 0} \frac{K_i K}{s(\tau s + 1)} = \infty$
   - Steady-state error:
     $$e_{ss,\text{I}} = \frac{1}{1 + \infty} = \mathbf{0}$$

**Conclusion:** Integral control adds a pole at the origin ($s=0$), increasing the system type by 1 and completely **eliminating steady-state error** for step inputs, whereas proportional control only reduces it.

#### 75. **Page 25, Row 1b (Question Analysis Table (Year 21)):** "Integral control provides better improvement over proportional control in terms of elimination of steady-state error." Mathematically prove it.

→ *Exact duplicate of Q.74 above — see proof in Q.74.*

#### 76. **Page 35, Q.8(c) (RUET 2022 Odd Semester (Page 3 of 3)):** Explain the effectiveness of integral controller over proportional control for compensating steady-state error. *(Exact duplicate also on: Page 25, Row 4 (Question Analysis Table (Year 19)))*

→ *Exact duplicate of Q.74 above — see proof and explanation in Q.74.*

#### 77. **Page 37, Q.5(c) (RUET 2021 Odd Semester (SECTION-B)):** "Integral control provides better improvement over proportional control in terms of elimination of steady-state error"- Mathematically prove it. *(Exact duplicate also on: Page 25, Row 5 (c) (Question Analysis Table (Year 18)))*

→ *Exact duplicate of Q.74 above — see proof in Q.74.*

#### 78. **Page 59, Q1 (CT#04 on EEE 3105 (Section: A)):** Explain the effectiveness of PD controller over P controller to control a system with inertia load with suitable block diagram and response curves for unit-step input.

Consider a pure inertia load $G_p(s) = \frac{1}{Js^2}$ with unity negative feedback:

1. **With P Controller ($G_c(s) = K_p$):**
   - Closed-loop TF: $T(s) = \frac{G_c(s)G_p(s)}{1 + G_c(s)G_p(s)} = \frac{K_p/(Js^2)}{1 + K_p/(Js^2)} = \frac{K_p / J}{s^2 + K_p / J}$
   - Poles lie on the $j\omega$-axis ($s = \pm j\sqrt{K_p/J}$), so $\zeta = 0$ (undamped).
   - **Unit-step response:** Sustained oscillations ($c(t) = 1 - \cos(\omega_n t)$) that never settle.

2. **With PD Controller ($G_c(s) = K_p + K_d s$):**
   - Closed-loop TF: $T(s) = \frac{G_c(s)G_p(s)}{1 + G_c(s)G_p(s)} = \frac{(K_p + K_d s)/(Js^2)}{1 + (K_p + K_d s)/(Js^2)} = \frac{(K_p + K_d s)/J}{s^2 + \frac{K_d}{J}s + \frac{K_p}{J}}$
   - Adding derivative action $K_d s$ introduces the damping term $\frac{K_d}{J}s$ ($2\zeta\omega_n = \frac{K_d}{J} > 0$), moving the poles into the **LHP**.
   - **Unit-step response:** Damped, stable response that settles quickly with controlled overshoot.

#### 79. **Page 62, Q.1 (CT#03 on EEE 3105 (Section: A)):** Mathematically justify the effectiveness of an integral controller compared to a proportional-derivative controller in compensating for steady-state error.

Consider a Type 0 plant $G_p(s) = \frac{K}{\tau s + 1}$ with unity feedback and unit step input $R(s) = \frac{1}{s}$:

1. **With PD Controller ($G_c(s) = K_p + K_d s$):**
   - Position error constant: $K_{\text{pos}} = \lim_{s\to 0} (K_p + K_d s)\frac{K}{\tau s + 1} = K_p K$
   - Steady-state error: $e_{ss,\text{PD}} = \frac{1}{1 + K_p K} \neq 0$ (the derivative term $K_d s$ vanishes as $s \to 0$, so PD control has **no effect** on steady-state error compared to P control).
2. **With Integral Controller ($G_c(s) = \frac{K_i}{s}$):**
   - Position error constant: $K_{\text{pos}} = \lim_{s\to 0} \frac{K_i}{s}\frac{K}{\tau s + 1} = \infty$
   - Steady-state error: $e_{ss,\text{I}} = \frac{1}{1 + \infty} = \mathbf{0}$.

**Conclusion:** While a PD controller improves transient stability and damping, it cannot eliminate steady-state error; an integral controller increases the system type by 1 and **completely eliminates steady-state error** for step inputs.
