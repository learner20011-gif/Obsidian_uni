# EEE 3105 — Stability (QnA)

**Syllabus:** Basics of stability, Classification, Routh-Hurwitz criterion, Root-locus.

> **Questions:** [[Q Stability]]

---

### **Basics & Classification of Stability**

> [!abstract]- Core Concepts: Basics & Classification of Stability
> - **BIBO Stability:** A linear time-invariant (LTI) system is **Bounded-Input Bounded-Output (BIBO) stable** iff every bounded input produces a bounded output, equivalently iff all **closed-loop poles** lie strictly in the **Open Left-Half $s$-Plane (LHP)** ($\text{Re}(s_i) < 0$).
> - **Classification:**
>   - **Absolute Stability:** Binary property — whether a system is **stable** (all poles in LHP), **marginally stable** (non-repeated poles on $j\omega$-axis, none in RHP), or **unstable** (any pole in RHP or repeated poles on $j\omega$-axis).
>   - **Relative Stability:** Degree/margin of stability — how close poles are to the $j\omega$-axis (measured by settling time, damping ratio $\zeta$, gain margin $\text{GM}$, phase margin $\text{PM}$).
> - **Eigenvalues & Poles:** For $\dot{x} = Ax + Bu$, the eigenvalues of $A$ ($\det(sI - A) = 0$) are the system poles. Stability requires $\text{Re}(\lambda_i) < 0$ for all $i$.
> - **Effect of Adding Poles & Zeros:**
>   - **Adding a LHP pole:** Pulls root locus toward RHP $\implies$ **decreases** relative stability, increases overshoot/settling time.
>   - **Adding a LHP zero:** Pulls root locus toward LHP $\implies$ **increases** relative stability, improves damping and speeds up response.

#### 1. **Page 22, Row 1 (Question Analysis Table (Year 21)):** Explain the effects of adding poles and zeros on the stability of a system.

- **Adding an Open-Loop Pole (in LHP):**
  - Shifts the root-locus branches **toward the right (RHP)** and decreases asymptote angles.
  - **Reduces relative stability** (smaller gain/phase margins), increases maximum overshoot ($M_p$), and slows down settling time ($t_s$).
  - Adding a pole at the origin ($s=0$) improves steady-state error (increases Type) at the cost of stability.
- **Adding an Open-Loop Zero (in LHP):**
  - Pulls the root-locus branches **toward the left (LHP)**, away from the $j\omega$-axis.
  - **Improves relative stability** (larger damping $\zeta$ and phase margin), reduces overshoot, and speeds up transient response.
- **Adding a RHP Zero (Non-minimum phase):** Pulls branches toward RHP, degrading stability and causing initial undershoot.

#### 2. **Page 41, Q.6(a) (RUET 2018 Odd Semester (SECTION-B)):** State and explain stability criterion. *(Exact duplicate also on: Page 10, Row 2 (a) (Question Analysis Table (Year 15)); Page 6, Q.(34) (Handwritten Theory Questions List))*

- **General Stability Criterion (Pole-Location / BIBO):**
  - An LTI system with closed-loop transfer function $T(s) = \frac{N(s)}{D(s)}$ is:
    1. **Asymptotically / BIBO Stable:** All roots of $D(s) = 0$ lie strictly in the **Left-Half Plane (LHP)** ($\text{Re}(s) < 0$), so natural response $e^{\sigma t} \to 0$ as $t \to \infty$.
    2. **Marginally Stable:** Simple (non-repeated) roots lie on the **$j\omega$-axis** and all other roots in the LHP; produces sustained constant-amplitude oscillations.
    3. **Unstable:** At least one root lies in the **Right-Half Plane (RHP)** ($\text{Re}(s) > 0$) OR repeated roots lie on the $j\omega$-axis; natural response grows unbounded ($t \to \infty$).
- *(In practice, this is tested algebraically via **Routh-Hurwitz**, graphically in $s$-plane via **Root Locus**, or in frequency domain via **Nyquist/Bode**.)*

#### 3. **Page 53, Q.6(a) (RUET 2013 3rd Year 6th Semester (SECTION B)):** Define Absolute stability and relative stability. How relative stability can be measured by using Routh's stability criterion and Nyquist stability criterion.

- **Absolute Stability:** Indicates simply whether a system is **stable or unstable** (i.e., whether all closed-loop poles lie in the LHP).
- **Relative Stability:** Measures **how stable** a stable system is—quantified by how far the closed-loop poles lie from the $j\omega$-axis (e.g., settling time, damping ratio, Gain Margin, Phase Margin).
- **Measuring Relative Stability via Routh's Criterion:**
  - Substitute $s = \hat{s} - \sigma_0$ (shifting the vertical axis left by $\sigma_0 > 0$) into the characteristic equation.
  - Apply Routh-Hurwitz to the shifted polynomial in $\hat{s}$: if all first-column entries are positive, all poles lie to the left of $s = -\sigma_0$ (guaranteeing settling time $t_s \le \frac{4}{\sigma_0}$).
- **Measuring Relative Stability via Nyquist Criterion:**
  - Measured by proximity of the Nyquist plot $G(j\omega)H(j\omega)$ to the critical point $(-1, j0)$:
    - **Gain Margin ($\text{GM}$):** $\text{GM} = \frac{1}{|G(j\omega_{pc})H(j\omega_{pc})|}$ at $\angle GH = -180^\circ$.
    - **Phase Margin ($\text{PM}$):** $\text{PM} = 180^\circ + \angle G(j\omega_{gc})H(j\omega_{gc})$ at $|GH| = 1$.
  - Larger $\text{GM}$ and $\text{PM}$ indicate higher relative stability.

#### 4. **Page 56, Q.3 (CT-03/21-Series/B-Section):** Explain the significance of eigenvalue in a system's stability.

- For a state-space system $\dot{x} = Ax + Bu$, the **eigenvalues** $\lambda_i$ of matrix $A$ (roots of $\det(sI - A) = 0$) are identical to the **system's poles** (assuming no pole-zero cancellation).
- The homogeneous state response is a linear combination of modes $e^{\lambda_i t}$:
  - **All $\text{Re}(\lambda_i) < 0$:** All modes decay exponentially $\implies$ **Asymptotically stable**.
  - **Any $\text{Re}(\lambda_i) > 0$:** At least one mode grows exponentially $\implies$ **Unstable**.
  - **Simple $\text{Re}(\lambda_i) = 0$ (rest $< 0$):** Sustained oscillation $\implies$ **Marginally stable** (repeated $\text{Re}(\lambda_i) = 0$ with non-diagonalizable Jordan block causes $t e^{j\omega t}$ growth $\implies$ **Unstable**).
- Furthermore, $|\text{Re}(\lambda_i)|$ governs **decay rate**, while $\text{Im}(\lambda_i)$ governs **oscillation frequency**.

#### 5. **Page 67, Q.1 (CT-2/EEE/19-A (20 B CT 3)):** If you add a pole or a zero in the stabilized system, what happens to stability?

→ *Very similar to Q.1 above — see answer to Q.1.*

---

### **Routh-Hurwitz Stability Criterion**

> [!abstract]- Core Concepts: Routh-Hurwitz Stability Criterion
> - **Characteristic Equation:** $a_n s^n + a_{n-1} s^{n-1} + \dots + a_1 s + a_0 = 0$ (with $a_n > 0$).
> - **Necessary Condition:** All coefficients $a_i$ must exist and have the **same sign** (all $> 0$).
> - **Sufficient Condition (Routh Array):** Form the Routh table; the number of **RHP poles** equals the number of **sign changes in the 1st column**. System is stable iff **all 1st-column elements $> 0$**.
> - **Special Cases:**
>   1. **Zero in 1st column only:** Replace $0$ with $\epsilon \to 0^+$ and continue; check sign changes as $\epsilon \to 0^+$.
>   2. **Entire row of zeros:** Form **auxiliary polynomial $A(s)$** from the row just above; differentiate $A(s)$ w.r.t. $s$ to replace the zero row. Roots of $A(s) = 0$ are symmetric about the origin (often $j\omega$-axis pairs).

#### 6. **Page 22, Row 2 (Question Analysis Table (Year 21)):** For the following unity feedback system finds the number of poles in the left half-plane, the right half-plane and on the $j\omega$-axis. Draw the conclusion about the stability of the closed-loop system. **[figure Involved]**

![[attachments/fig_p22_row_2.png]]

- **Characteristic Equation:** $1 + G(s) = 0 \implies$
  $$s^8 + 3s^7 + 10s^6 + 24s^5 + 48s^4 + 96s^3 + 128s^2 + 192s + 128 = 0$$
- **Routh Array:**
  - $s^8$: $1, \; 10, \; 48, \; 128, \; 128$
  - $s^7$: $3, \; 24, \; 96, \; 192 \xrightarrow{\div 3} 1, \; 8, \; 32, \; 64$
  - $s^6$: $\frac{1(10)-1(8)}{1}=2, \; \frac{1(48)-1(32)}{1}=16, \; \frac{1(128)-1(64)}{1}=64, \; 128 \xrightarrow{\div 2} 1, \; 8, \; 32, \; 64$
  - $s^5$: $0, \; 0, \; 0, \; 0 \implies$ **Row of zeros!**
- **Auxiliary Polynomial** from $s^6$ row:
  $$A(s) = s^6 + 8s^4 + 32s^2 + 64 = 0 \implies \frac{dA}{ds} = 6s^5 + 32s^3 + 64s$$
  - Replace $s^5$ row with $6, \; 32, \; 64$ ($\div 2 \to 3, \; 16, \; 32$):
  - $s^4$: $\frac{3(8)-1(16)}{3} = \frac{8}{3}, \; \frac{3(32)-1(32)}{3} = \frac{64}{3}, \; 64 \xrightarrow{\times 3/8} 1, \; 8, \; 24$
  - $s^3$: $\frac{1(16)-3(8)}{1} = -8, \; \frac{1(32)-3(24)}{1} = -40 \xrightarrow{\div 8} -1, \; -5$
  - $s^2$: $\frac{(-1)(8)-1(-5)}{-1} = 3, \; 24 \xrightarrow{\div 3} 1, \; 8$
  - $s^1$: $\frac{1(-5)-(-1)(8)}{1} = 3$
  - $s^0$: $8$
- **Sign changes in 1st column:** $(+1, +1, +1, +3, +1, -1, +1, +3, +8) \implies$ **2 sign changes** ($+1 \to -1 \to +1$).
- **Roots of $A(s) = 0$:** Factoring $s^6 + 8s^4 + 32s^2 + 64 = (s^2 + 4)(s^4 + 4s^2 + 16) = 0$:
  - $s^2 + 4 = 0 \implies s = \pm j2$ (**2 poles on $j\omega$-axis**).
  - $s^4 + 4s^2 + 16 = 0 \implies s^2 = \frac{-4 \pm \sqrt{16 - 64}}{2} = -2 \pm j2\sqrt{3} = 4\angle \pm 120^\circ \implies s = \pm 2\angle \pm 60^\circ = 1 \pm j\sqrt{3}$ (**2 RHP**) and $-1 \pm j\sqrt{3}$ (**2 LHP**).
- **Remaining 2 poles** (polynomial division $D(s) \div A(s)$):
  $$\frac{s^8 + 3s^7 + 10s^6 + 24s^5 + 48s^4 + 96s^3 + 128s^2 + 192s + 128}{s^6 + 8s^4 + 32s^2 + 64} = s^2 + 3s + 2 = (s + 1)(s + 2) = 0$$
  giving $s = -1, -2$ (**2 LHP**).
- **Conclusion:**
  - **RHP poles:** **2**
  - **$j\omega$-axis poles:** **2**
  - **LHP poles:** $8 - 2 - 2 =$ **4**
  - System is **Unstable**.

#### 7. **Page 22, Row 3 (Question Analysis Table (Year 21)):** For applying conventional controllers, consider the following characteristics equation: $s^4 + 2s^3 + s^2 + 9s + k + 4 = 0$. (i) Determine the range of $k$ for stability. (ii) Find the value of $k$ for which the system is marginally stable.

- **Routh Array:**
  - $s^4$: $1, \; 1, \; k+4$
  - $s^3$: $2, \; 9$
  - $s^2$: $\frac{2(1) - 1(9)}{2} = \mathbf{-3.5}, \; k+4$
  - $s^1$: $\frac{(-3.5)(9) - 2(k+4)}{-3.5} = \frac{-39.5 - 2k}{-3.5} = \frac{2k + 39.5}{3.5}$
  - $s^0$: $k+4$
- **Observation:** The $s^2$ row's 1st-column entry is **$-3.5 < 0$** regardless of $k$, guaranteeing at least one sign change ($+2 \to -3.5$, plus further sign changes depending on $2k + 39.5$ and $k + 4$).
- **(i) Range of $k$ for stability:** **No value of $k$** can make the system stable (always at least 2 RHP poles due to sign changes in the 1st column).
- **(ii) Value of $k$ for marginal stability:** **None** (impossible to eliminate the negative entry $-3.5$, so the system cannot be marginally stable for any real $k$).

#### 8. **Page 32, Q.5(a) (RUET 2023 Odd Semester (SECTION-B)):** Consider the closed-loop system shown in the following figure. Determine the range of $K$ for stability. Assume that $K > 0$. **[figure Involved]** *(Exact duplicate also on: Page 22, Row 4 (Question Analysis Table (Year 20)))*

![[attachments/fig_p32_q_5_a.png]]

- **Open-loop TF:** $G(s) = \frac{K(s-2)}{(s+1)(s^2+6s+25)} = \frac{K(s-2)}{s^3 + 7s^2 + 31s + 25}$.
- **Characteristic Equation:** $1 + G(s) = 0 \implies (s^3 + 7s^2 + 31s + 25) + K(s - 2) = 0$:
  $$s^3 + 7s^2 + (31 + K)s + (25 - 2K) = 0$$
- **Routh Array:**
  - $s^3$: $1, \; 31 + K$
  - $s^2$: $7, \; 25 - 2K$
  - $s^1$: $\frac{7(31+K) - (25-2K)}{7} = \frac{192 + 9K}{7}$
  - $s^0$: $25 - 2K$
- **Stability Conditions ($K > 0$):**
  - $s^1$ row $> 0$: $192 + 9K > 0$ (always true for $K > 0$).
  - $s^0$ row $> 0$: $25 - 2K > 0 \implies K < 12.5$.
- **Range for stability:** $\mathbf{0 < K < 12.5}$.

#### 9. **Page 32, Q.5(c) (RUET 2023 Odd Semester (SECTION-B)):** Define stability. What does the Routh Hurwitz criteria tell us?

- **Stability:** The property of a system where any bounded input produces a bounded output (BIBO), or equivalently, all transient responses decay to zero as $t \to \infty$ (all closed-loop poles in the LHP).
- **What Routh-Hurwitz tells us:**
  1. **Absolute stability** (stable vs. unstable) without factoring the characteristic polynomial.
  2. **Exact number of RHP poles** (equals the number of sign changes in the first column).
  3. **Presence of $j\omega$-axis poles** (indicated by an all-zero row) and the **oscillation frequency** / **critical gain $K$** for marginal stability.

#### 10. **Page 34, Q.4(c) (RUET 2022 Odd Semester (Page 2 of 3)):** Open-loop transfer function of certain unity feedback system is $G(s) = \frac{K(s+1)}{s(s-1)(s+6)}$ Determine: (i) The range of values of K for which the system is stable. (ii) The value of K that will result in the system being marginally stable. (iii) The location of the roots of the characteristics equation for the value of K found in (ii). *(Exact duplicate also on: Page 22, Row 7 (c) (Question Analysis Table (Year 19)))*

- **Characteristic Equation:** $s(s-1)(s+6) + K(s+1) = 0 \implies s^3 + 5s^2 + (K - 6)s + K = 0$.
- **Routh Array:**
  - $s^3$: $1, \; K - 6$
  - $s^2$: $5, \; K$
  - $s^1$: $\frac{5(K-6) - K}{5} = \frac{4K - 30}{5}$
  - $s^0$: $K$
- **(i) Range of $K$ for stability:**
  - $K > 0$ and $4K - 30 > 0 \implies \mathbf{K > 7.5}$.
- **(ii) Value of $K$ for marginal stability:**
  - Set $s^1$ row $= 0$: $4K - 30 = 0 \implies \mathbf{K = 7.5}$.
- **(iii) Root locations at $K = 7.5$:**
  - Auxiliary equation from $s^2$ row: $5s^2 + 7.5 = 0 \implies s^2 = -1.5 \implies \mathbf{s = \pm j\sqrt{1.5} \approx \pm j1.225}$.
  - Remaining root: $s^3 + 5s^2 + 1.5s + 7.5 = s^2(s + 5) + 1.5(s + 5) = (s + 5)(s^2 + 1.5) = 0 \implies \mathbf{s = -5}$.

#### 11. **Page 34, Q.5(c) (RUET 2022 Odd Semester (SECTION-B)):** Write down the limitations and conditions of Routh's stability criterion. What is meant by breakaway and break-in point? *(Exact duplicate also on: Page 22, Row 8 (c) (Question Analysis Table (Year 19)))*

- **Conditions:**
  1. Characteristic equation must be a **finite-order polynomial** in $s$ with **real, constant coefficients**.
  2. All coefficients must be present and positive (necessary condition).
- **Limitations:**
  1. Gives only **absolute stability**, not relative stability directly (no $\text{GM}, \text{PM}, \zeta$).
  2. Does **not** give exact pole locations (only counts RHP/LHP/$j\omega$ poles).
  3. **Cannot** handle systems with **time delays** ($e^{-sT}$), irrational transfer functions, or non-linearities.
  4. Tells nothing about **zeros** or transient response shape.
- **Breakaway & Break-in Points:**
  - **Breakaway point:** Point on the real axis where two or more root-locus branches **leave** the real axis into the complex plane as $K$ increases (local maximum of $K$).
  - **Break-in point:** Point on the real axis where two or more complex root-locus branches **enter** the real axis as $K$ increases (local minimum of $K$).

#### 12. **Page 37, Q.5(b) (RUET 2021 Odd Semester (SECTION-B)):** For the following unity feedback system finds the number of poles in the left half plane, the right half plane, on the $j\omega$ axis. Draw the conclusion about the stability of the closed-loop system. **[figure Involved]** *(Exact duplicate also on: Page 23, Row 1 (b) (Question Analysis Table (Year 18)))*

![[attachments/fig_p37_q_5_b.png]]

→ *Exact same system as Q.6 above — see answer to Q.6 (2 RHP, 2 $j\omega$-axis, 4 LHP; Unstable).*

#### 13. **Page 37, Q.6(c) (RUET 2021 Odd Semester (SECTION-B)):** Write down the limitation and conditions of Routh's stability criterion. *(Exact duplicate also on: Page 23, Row 2 (c) (Question Analysis Table (Year 18)); Page 3, Q.(11) (Handwritten Theory Questions List))*

→ *Very similar to Q.11 above — see first two parts of Q.11.*

#### 14. **Page 39, Q.6(a) (RUET 2020 Odd Examination (SECTION-B)):** Write down the limitations and conditions of Routh's stability criterion. *(Exact duplicate also on: Page 23, Row 3 (a) (Question Analysis Table (Year 17)))*

→ *Very similar to Q.11 above — see first two parts of Q.11.*

#### 15. **Page 39, Q.6(b) (RUET 2020 Odd Examination (SECTION-B)):** Determine the stability of a system with the following characteristic equation. $s^5 + 4s^4 + 2s^3 + 8s^2 + s + 4 = 0$ *(Exact duplicate also on: Page 23, Row 3 (b) (Question Analysis Table (Year 17)))*

- **Routh Array:**
  - $s^5$: $1, \; 2, \; 1$
  - $s^4$: $4, \; 8, \; 4$ $\xrightarrow{\div 4}$ $1, \; 2, \; 1$
  - $s^3$: $0, \; 0, \; 0$ $\implies$ **Row of zeros!**
- **Auxiliary Polynomial:** $A(s) = s^4 + 2s^2 + 1 = (s^2 + 1)^2 = 0$.
  - $\frac{dA}{ds} = 4s^3 + 4s \implies$ replace $s^3$ row with $4, \; 4$ ($\div 4 \to 1, \; 1$).
  - $s^2$: $\frac{1(2) - 1(1)}{1} = 1, \; 1$
  - $s^1$: $0 \implies$ from $s^2$ row $A_2(s) = s^2 + 1$, $\frac{dA_2}{ds} = 2s \to 2$
  - $s^0$: $1$
- **Conclusion:** Factoring the characteristic polynomial gives $(s + 4)(s^4 + 2s^2 + 1) = (s + 4)(s^2 + 1)^2 = 0$. Although there are **no sign changes** in the first column (no RHP poles), $A(s) = (s^2 + 1)^2 = 0$ yields **repeated poles on the $j\omega$-axis** at $s = \pm j$ (multiplicity 2), plus one LHP pole at $s = -4$. Repeated $j\omega$-axis poles produce $t\sin(t)$ terms $\implies$ System is **Unstable**.

#### 16. **Page 41, Q.5(a) (RUET 2018 Odd Semester (SECTION-B)):** Define stability and classify it. What does the Routh Hurwitz criteria tell us? *(Exact duplicate also on: Page 23, Row 4 (a) (Question Analysis Table (Year 15)); Page 6, Q.(33) (Handwritten Theory Questions List))*

→ *Very similar to Q.2, Q.3 (classification into absolute/relative, or stable/marginally stable/unstable), and Q.9 above — see answers to Q.3 and Q.9.*

#### 17. **Page 41, Q.5(b) (RUET 2018 Odd Semester (SECTION-B)):** Using Routh Hurwitz criterion find the range of K for stability of the following system. $G(s) = \frac{K(s+2)}{s(s+1)(s+3)(s+5)}; \quad H(s) = 1.$ *(Exact duplicate also on: Page 23, Row 4 (b) (Question Analysis Table (Year 15)))*

- **Characteristic Equation:**
  $$s(s+1)(s+3)(s+5) + K(s+2) = 0 \implies s^4 + 9s^3 + 23s^2 + (15 + K)s + 2K = 0$$
- **Routh Array:**
  - $s^4$: $1, \; 23, \; 2K$
  - $s^3$: $9, \; 15 + K$
  - $s^2$: $\frac{207 - (15 + K)}{9} = \frac{192 - K}{9}, \; 2K$
  - $s^1$: $\frac{\frac{192-K}{9}(15+K) - 18K}{\frac{192-K}{9}} = \frac{-K^2 + 15K + 2880}{192 - K}$
  - $s^0$: $2K$
- **Conditions for stability ($K > 0$):**
  1. $192 - K > 0 \implies K < 192$
  2. $-K^2 + 15K + 2880 > 0 \implies K^2 - 15K - 2880 < 0$. Roots: $K = \frac{15 \pm \sqrt{225 + 11520}}{2} = \frac{15 \pm \sqrt{11745}}{2} \approx 61.69, -46.69 \implies K < 61.69$ (since $K > 0$).
  3. $2K > 0 \implies K > 0$
- **Range for stability:** $\mathbf{0 < K < 61.69}$ (exact: $0 < K < \frac{15 + \sqrt{11745}}{2}$).

#### 18. **Page 43, Q.7(a) (p.43-44) (RUET 2017 Odd Semester (SECTION-B)):** Find the number of poles in the left half plane, the right-half plane, and on the $j\omega$ axis for the following system. **[figure Involved]**

![[attachments/fig_p43_q_7_a_p_43_44.png]]

- **Characteristic Equation:** $1 + \frac{1}{s(2s^4 + 3s^3 + 2s^2 + 3s + 2)} = 0 \implies 2s^5 + 3s^4 + 2s^3 + 3s^2 + 2s + 1 = 0$.
- **Routh Array:**
  - $s^5$: $2, \; 2, \; 2$
  - $s^4$: $3, \; 3, \; 1$
  - $s^3$: $\frac{3(2)-2(3)}{3} = 0, \; \frac{3(2)-2(1)}{3} = \frac{4}{3} \implies$ Replace $0$ with $\epsilon > 0$: $\epsilon, \; \frac{4}{3}$
  - $s^2$: $\frac{3\epsilon - 3(4/3)}{\epsilon} = 3 - \frac{4}{\epsilon}, \; 1$
  - $s^1$: $\frac{\left(3 - \frac{4}{\epsilon}\right)\frac{4}{3} - \epsilon}{3 - \frac{4}{\epsilon}} = \frac{4 - \frac{16}{3\epsilon} - \epsilon}{3 - \frac{4}{\epsilon}} \xrightarrow{\epsilon \to 0^+} \frac{-16/(3\epsilon)}{-4/\epsilon} = +\frac{4}{3}$
  - $s^0$: $1$
- **First-column signs as $\epsilon \to 0^+$:** $(+2, +3, +\epsilon, -\infty, +\frac{4}{3}, +1)$ $\implies$ **2 sign changes** ($+\epsilon \to -\infty \to +\frac{4}{3}$).
- **Conclusion:**
  - **RHP poles:** **2**
  - **$j\omega$-axis poles:** **0** (no all-zero row)
  - **LHP poles:** $5 - 2 =$ **3**
  - System is **Unstable**.

#### 19. **Page 46, Q.5(a) (RUET 2016 Odd Semester (SECTION-B)):** Use the Routh-Hurwitz criterion to find how many poles of the following closed-loop system, $T(s)$ are in the rhp, in the lhp, and on the $j\omega$-axis. $T(s) = \frac{s^3 + 7s^2 + 21s + 10}{s^6 + s^5 - 6s^4 - s^2 - s + 6}.$

- **Denominator:** $s^6 + s^5 - 6s^4 + 0s^3 - s^2 - s + 6 = 0$.
- **Routh Array:**
  - $s^6$: $1, \; -6, \; -1, \; 6$
  - $s^5$: $1, \; 0, \; -1$
  - $s^4$: $\frac{1(-6)-1(0)}{1} = -6, \; \frac{1(-1)-1(-1)}{1} = 0, \; 6$
  - $s^3$: $\frac{-6(0)-1(0)}{-6} = 0, \; \frac{-6(-1)-1(6)}{-6} = 0 \implies$ **Row of zeros!**
- **Auxiliary Polynomial** (from $s^4$ row): $A(s) = -6s^4 + 6 = -6(s^4 - 1) = 0 \implies \frac{dA}{ds} = -24s^3$.
  - Replace $s^3$ row with $-24, \; 0$:
  - $s^2$: $\frac{-24(0) - (-6)(0)}{-24} = 0, \; 6 \implies$ Replace $0$ with $\epsilon \to 0^+$: $\epsilon, \; 6$
  - $s^1$: $\frac{\epsilon(0) - (-24)(6)}{\epsilon} = +\frac{144}{\epsilon}$
  - $s^0$: $6$
  - First-column signs as $\epsilon \to 0^+$: $(+1, +1, -6, -24, +\epsilon, +\frac{144}{\epsilon}, +6) \implies$ **2 sign changes** ($+1 \to -6$ and $-24 \to +\epsilon \implies$ **2 RHP poles**).
- **Exact Pole Locations:**
  - From $A(s) = 0$: $s^4 - 1 = (s^2 - 1)(s^2 + 1) = (s - 1)(s + 1)(s^2 + 1) = 0 \implies s = 1$ (**1 RHP**), $s = -1$ (**1 LHP**), $s = \pm j$ (**2 $j\omega$-axis**).
  - Dividing $D(s)$ by $(s^4 - 1)$: $s^6 + s^5 - 6s^4 - s^2 - s + 6 = (s^2 + s - 6)(s^4 - 1) = (s + 3)(s - 2)(s^4 - 1) = 0 \implies s = 2$ (**1 RHP**), $s = -3$ (**1 LHP**).
- **Conclusion:**
  - **RHP poles:** **2** ($s = 1, 2$)
  - **$j\omega$-axis poles:** **2** ($s = \pm j$)
  - **LHP poles:** **2** ($s = -1, -3$)

#### 20. **Page 46, Q.6(a) (RUET 2016 Odd Semester (SECTION-B)):** Find the range of gain K, for the following system that will cause the system to be stable, unstable, and marginally stable. Assume $K > 0$. **[figure Involved]**

![[attachments/fig_p46_q_6_a.png]]

- **Open-loop TF:** $G(s) = \frac{K}{s(s+7)(s+11)} = \frac{K}{s^3 + 18s^2 + 77s}$.
- **Characteristic Equation:** $s^3 + 18s^2 + 77s + K = 0$.
- **Routh Array:**
  - $s^3$: $1, \; 77$
  - $s^2$: $18, \; K$
  - $s^1$: $\frac{18 \times 77 - K}{18} = \frac{1386 - K}{18}$
  - $s^0$: $K$
- **Conclusion ($K > 0$):**
  - **Stable:** $\mathbf{0 < K < 1386}$
  - **Marginally stable:** $\mathbf{K = 1386}$
  - **Unstable:** $\mathbf{K > 1386}$

#### 21. **Page 48, Q.5(b) (RUET 2015 3rd Year 5th Semester (Section-B)):** The open loop transfer function of a unity feedback control system is given by $G(s) = \frac{K}{(s+2)(s+4)(s^2+6s+25)}$ By applying Routh criterion, discuss the stability of the closed loop system as a function of K. Determine the value of K which will cause sustained oscillations in the closed loop system. What are the corresponding oscillation frequencies?

- **Denominator expansion:** $(s^2 + 6s + 8)(s^2 + 6s + 25) = s^4 + 12s^3 + 69s^2 + 198s + 200$.
- **Characteristic Equation:** $s^4 + 12s^3 + 69s^2 + 198s + (200 + K) = 0$.
- **Routh Array:**
  - $s^4$: $1, \; 69, \; 200 + K$
  - $s^3$: $12, \; 198$ $\xrightarrow{\div 6}$ $2, \; 33$
  - $s^2$: $\frac{138 - 33}{2} = 52.5, \; 200 + K$
  - $s^1$: $\frac{52.5(33) - 2(200 + K)}{52.5} = \frac{1332.5 - 2K}{52.5}$
  - $s^0$: $200 + K$
- **Stability ($K > 0$):**
  - **Stable:** $-200 < K < 666.25$ (or $0 < K < 666.25$ for $K > 0$).
  - **Sustained oscillations (Marginally stable):** $1332.5 - 2K = 0 \implies \mathbf{K = 666.25}$.
  - **Unstable:** $K > 666.25$ (or $K < -200$).
- **Oscillation Frequency at $K = 666.25$:**
  - Auxiliary equation: $52.5s^2 + (200 + 666.25) = 0 \implies 52.5s^2 + 866.25 = 0 \implies s^2 = -16.5$.
  - $\mathbf{\omega = \sqrt{16.5} \approx 4.062\text{ rad/s}}$.

#### 22. **Page 51, Q.6(b) (RUET 2014 3rd Year 6th Semester (SECTION-B)):** Find the range of gain k, for the following system, that will cause the system to be stable, unstable and marginally stable. Assume $k > 0$. **[figure Involved]**

![[attachments/fig_p51_q_6_b.png]]

→ *Exact same system as Q.20 above ($G(s) = \frac{k}{s(s+7)(s+11)}$) — see answer to Q.20 ($0 < k < 1386$ stable, $k = 1386$ marginal, $k > 1386$ unstable).*

#### 23. **Page 51, Q.6(c) (RUET 2014 3rd Year 6th Semester (SECTION-B)):** Write down limitations and conditions of Routh's stability criterion

→ *Very similar to Q.11 above — see first two parts of Q.11.*

#### 24. **Page 53, Q.6(b) (RUET 2013 3rd Year 6th Semester (SECTION B)):** Using Routh's stability criterion determine the absolute stability of the closed loop transfer function $T(s) = \frac{10}{s^5 + 2s^4 + 3s^3 + 6s^2 + 5s + 3}$

- **Characteristic Equation:** $s^5 + 2s^4 + 3s^3 + 6s^2 + 5s + 3 = 0$.
- **Routh Array:**
  - $s^5$: $1, \; 3, \; 5$
  - $s^4$: $2, \; 6, \; 3$
  - $s^3$: $\frac{2(3)-1(6)}{2} = 0, \; \frac{2(5)-1(3)}{2} = 3.5 \implies$ Replace $0$ with $\epsilon \to 0^+$: $\epsilon, \; 3.5$
  - $s^2$: $\frac{6\epsilon - 2(3.5)}{\epsilon} = 6 - \frac{7}{\epsilon}, \; 3$
  - $s^1$: $\frac{\left(6 - \frac{7}{\epsilon}\right)(3.5) - 3\epsilon}{6 - \frac{7}{\epsilon}} = \frac{21 - \frac{24.5}{\epsilon} - 3\epsilon}{6 - \frac{7}{\epsilon}} \xrightarrow{\epsilon \to 0^+} \frac{-24.5/\epsilon}{-7/\epsilon} = +3.5$
  - $s^0$: $3$
- **First-column signs:** $(+1, +2, +\epsilon, -\infty, +3.5, +3)$ $\implies$ **2 sign changes** (2 RHP poles).
- **Conclusion:** System is **Unstable**.

#### 25. **Page 53, Q.6(c) (RUET 2013 3rd Year 6th Semester (SECTION B)):** Consider the system below and let $p = 0$. (i) Determine conditions on K and z so that the system is stable. (ii) Determine all possible conditions on K and z so that the system will have sustained oscillation. Find the oscillation frequency. **[figure Involved]**

![[attachments/fig_p53_q_6_c.png]]

- With $p = 0$, $G(s) = \frac{K(s+z)}{s^2(s^2 + 2s + 8)}$.
- **Characteristic Equation:** $s^4 + 2s^3 + 8s^2 + Ks + Kz = 0$.
- **Routh Array:**
  - $s^4$: $1, \; 8, \; Kz$
  - $s^3$: $2, \; K$
  - $s^2$: $\frac{16 - K}{2}, \; Kz$
  - $s^1$: $\frac{\frac{16-K}{2}K - 2Kz}{\frac{16-K}{2}} = \frac{K(16 - K - 4z)}{16 - K}$
  - $s^0$: $Kz$
- **(i) Conditions for stability:**
  1. $K > 0$ and $Kz > 0 \implies \mathbf{K > 0,\; z > 0}$
  2. $16 - K > 0 \implies \mathbf{K < 16}$
  3. $16 - K - 4z > 0 \implies \mathbf{K + 4z < 16}$ (which automatically ensures $K < 16$ when $z > 0$).
  - **Combined condition:** $\mathbf{K > 0,\; z > 0,\; K + 4z < 16}$.
- **(ii) Conditions for sustained oscillation & frequency:**
  - Set $s^1$ row $= 0$ while $s^2, s^0 > 0$: $\mathbf{K + 4z = 16}$ with $\mathbf{0 < K < 16,\; z > 0}$.
  - Auxiliary equation: $\frac{16 - K}{2}s^2 + Kz = 0 \implies s^2 = -\frac{2Kz}{16 - K}$.
  - Since $16 - K = 4z$, $s^2 = -\frac{2Kz}{4z} = -\frac{K}{2} \implies \mathbf{\omega = \sqrt{\frac{K}{2}}\text{ rad/s}}$.

#### 26. **Page 54, Q.7(c) (RUET 2013 3rd Year 6th Semester (Page 3)):** For a unity feedback system with forward path transfer function $G(s) = \frac{K}{s(s+3)(s+5)}$ Find the range of gain K for stability, instability and marginal stability.

- **Characteristic Equation:** $s(s+3)(s+5) + K = 0 \implies s^3 + 8s^2 + 15s + K = 0$.
- **Routh Array:**
  - $s^3$: $1, \; 15$
  - $s^2$: $8, \; K$
  - $s^1$: $\frac{120 - K}{8}$
  - $s^0$: $K$
- **Conclusion ($K > 0$):**
  - **Stable:** $\mathbf{0 < K < 120}$
  - **Marginally stable:** $\mathbf{K = 120}$
  - **Unstable:** $\mathbf{K > 120}$

---

### **Root-Locus Method**

> [!abstract]- Core Concepts: Root-Locus Method
> - **Angle & Magnitude Conditions:** For $1 + KG(s)H(s) = 0$:
>   - $\angle G(s)H(s) = \pm 180^\circ(2k + 1)$ (defines the locus)
>   - $K = \frac{1}{|G(s)H(s)|}$ (determines gain at any point on locus)
> - **Key Sketching Rules ($n =$ finite poles, $m =$ finite zeros):**
>   1. **Branches:** $n$ branches, starting at open-loop poles ($K=0$) and ending at finite zeros ($m$) or $\infty$ ($n-m$).
>   2. **Real-axis segments:** Points to the **left of an odd total count** of real poles + zeros.
>   3. **Asymptotes ($n > m$):** Centroid $\sigma_a = \frac{\sum p_i - \sum z_j}{n - m}$; Angles $\theta_a = \frac{(2k+1)180^\circ}{n - m}$, $k = 0, \dots, n-m-1$.
>   4. **Breakaway / Break-in:** Solve $\frac{dK}{ds} = 0$ (keep real roots lying on the locus).
>   5. **Departure / Arrival Angles:** $\theta_d = 180^\circ - \sum \angle(p_k - p_i) + \sum \angle(p_k - z_j)$.
>   6. **$j\omega$-axis Crossings:** Use Routh-Hurwitz on $1 + KG(s)H(s) = 0$.

#### 27. **Page 5, Q.(26) (Handwritten Theory Questions List):** What is root-locus? How can a system's stability be checked from the root-locus plot.

- **Root Locus:** A graphical plot in the $s$-plane showing the **trajectories of all closed-loop poles** of a feedback system as a single parameter (typically open-loop gain $K$) varies from $0$ to $\infty$.
- **Checking Stability from Root Locus:**
  - **Stable:** Gain $K$ values for which **all** closed-loop poles (all branches) lie in the **LHP**.
  - **Marginally stable:** Gain $K$ at which a branch **crosses the $j\omega$-axis** (with all other branches in LHP).
  - **Unstable:** Gain $K$ values for which **any** branch enters the **RHP**.

#### 28. **Page 25, Row 10 (Question Analysis Table (Year 21)):** For the unity feedback system the open-loop transfer function is given by $G(s) = \frac{4s+1}{s^2(s+1)(2s+1)}$ Sketch the root-locus.

- Rewrite in pole-zero form: $G(s) = \frac{4(s + 0.25)}{2s^2(s + 0.5)(s + 1)} = \frac{2(s + 0.25)}{s^2(s + 0.5)(s + 1)}$ (with $K=1$ as given; for general gain $K$, replace $2$ with $2K$).
- **Poles ($n = 4$):** $p = 0, 0, -0.5, -1$. **Zeros ($m = 1$):** $z = -0.25$.
- **Real-axis locus** (odd count of poles + zeros to the right):
  - $(-0.25, 0)$: count $= 2$ (double pole at $0$, even) $\implies$ not on locus.
  - $[-0.5, -0.25]$: count $= 3$ (odd) $\implies$ **on locus**.
  - $(-1, -0.5)$: count $= 4$ (even) $\implies$ not on locus.
  - $(-\infty, -1]$: count $= 5$ (odd) $\implies$ **on locus**.
- **Asymptotes ($n - m = 3$):**
  - $\sigma_a = \frac{(0 + 0 - 0.5 - 1) - (-0.25)}{3} = \frac{-1.25}{3} \approx -0.417$.
  - $\theta_a = \frac{(2k+1)180^\circ}{3} = 60^\circ, 180^\circ, 300^\circ$.
- **Breakaway:** $K(s) = -\frac{2s^4 + 3s^3 + s^2}{4s + 1} \implies \frac{dK}{ds} = 0 \implies (8s^3 + 9s^2 + 2s)(4s + 1) - 4(2s^4 + 3s^3 + s^2) = s(24s^3 + 32s^2 + 13s + 2) = 0$. The only real root on the locus is **$s = 0$** (double pole, where branches break away at $\pm 90^\circ$; the other real root $s = -0.771 \notin$ locus).
- **$j\omega$-axis crossing** ($2s^4 + 3s^3 + s^2 + 4Ks + K = 0$):
  - Routh: $s^4(2, 1, K)$, $s^3(3, 4K)$, $s^2(\frac{3-8K}{3}, K)$, $s^1(\frac{K(3-32K)}{3-8K})$, $s^0(K)$.
  - $s^1 = 0 \implies K = \frac{3}{32} = 0.09375$; auxiliary eq. $\frac{3 - 8(3/32)}{3}s^2 + \frac{3}{32} = 0.75s^2 + 0.09375 = 0 \implies s = \pm j\frac{1}{\sqrt{8}} \approx \pm j0.354\text{ rad/s}$.
- **Sketch:** Double pole at $0$ splits vertically ($\pm 90^\circ$), curves into LHP briefly then crosses the $j\omega$-axis at $\pm j0.354$ ($K = 0.09375$) into the RHP along $\pm 60^\circ$ asymptotes ($\sigma_a = -0.417$); branch from $-0.5$ moves right to $-0.25$; branch from $-1$ moves left to $-\infty$ along $180^\circ$. (At $K = 1 > 0.09375$, the system is unstable with 2 RHP poles.)

#### 29. **Page 32, Q.6(b) (RUET 2023 Odd Semester (SECTION-B)):** For the following system: $G(s)H(s) = \frac{K}{s(s^2+4s+8)}$. (i) Plot the complete the root-locus. (ii) Find the value of $K$ for the system just oscillates. (iii) For $K = 32$, find $\zeta$. *(Exact duplicate also on: Page 25, Row 11 (Question Analysis Table (Year 20)))*

- **(i) Root Locus:**
  - **Poles ($n = 3$):** $p_1 = 0$, $p_{2,3} = -2 \pm j2$. **Zeros ($m = 0$).**
  - **Real-axis locus:** $(-\infty, 0]$.
  - **Asymptotes:** $\sigma_a = \frac{0 - 2 - 2}{3} = -1.333$; $\theta_a = 60^\circ, 180^\circ, 300^\circ$.
  - **Angle of departure from $p_2 = -2 + j2$:**
    $$\theta_d = 180^\circ - (\angle(-2+j2 - 0) + \angle(-2+j2 - (-2-j2))) = 180^\circ - (135^\circ + 90^\circ) = -45^\circ$$
    (and $+45^\circ$ from $-2-j2$).
  - **Breakaway:** $\frac{d}{ds}(s^3 + 4s^2 + 8s) = 3s^2 + 8s + 8 = 0$ has no real roots (no breakaway).
- **(ii) $K$ for sustained oscillation ($j\omega$-crossing):**
  - Char. eq.: $s^3 + 4s^2 + 8s + K = 0$.
  - Routh: $s^1$ row $= \frac{32 - K}{4} = 0 \implies \mathbf{K = 32}$ (at $\omega = \sqrt{8} \approx 2.828\text{ rad/s}$).
- **(iii) Damping ratio $\zeta$ for $K = 32$:**
  - At $K = 32$, the dominant complex poles lie directly on the $j\omega$-axis ($s = \pm j\sqrt{8}$), so $\mathbf{\zeta = 0}$.

#### 30. **Page 35, Q.6(b) (RUET 2022 Odd Semester (Page 3 of 3)):** 'Root loci are continuous curves'-justify the statement. For the unity feedback system the open-loop transfer function is given by $G(s) = \frac{K(s+9)}{s(s^2+4s+11)}$ Sketch the root-locus. *(Exact duplicate also on: Page 26, Row 1 (Question Analysis Table (Year 19)))*

- **Justification ("Root loci are continuous curves"):**
  - The closed-loop poles are roots of the polynomial $D(s) + K N(s) = 0$. Since the roots of a polynomial are **continuous functions of its coefficients**, as $K$ varies continuously from $0$ to $\infty$, the roots trace **continuous paths (curves)** in the $s$-plane.
- **Root-Locus Sketch for $G(s) = \frac{K(s+9)}{s(s^2+4s+11)}$:**
  - **Poles ($n = 3$):** $p_1 = 0$, $p_{2,3} = -2 \pm j\sqrt{7}$ ($\approx -2 \pm j2.646$). **Zeros ($m = 1$):** $z_1 = -9$.
  - **Real-axis locus:** $[-9, 0]$.
  - **Asymptotes ($n - m = 2$):**
    - $\sigma_a = \frac{(0 - 2 - 2) - (-9)}{2} = \frac{-4 + 9}{2} = +2.5$, $\theta_a = \frac{(2k+1)180^\circ}{2} = \pm 90^\circ$.
  - **Breakaway check:** $K(s) = -\frac{s^3 + 4s^2 + 11s}{s+9} \implies \frac{dK}{ds} = 0 \implies 2s^3 + 31s^2 + 72s + 99 = 0$. Only real root is $s = -13.03 \notin [-9, 0]$, so no breakaway/break-in on the real axis.
  - **$j\omega$-axis crossing:** Char. eq. $s^3 + 4s^2 + (11 + K)s + 9K = 0$.
    - Routh: $s^3(1, 11+K)$, $s^2(4, 9K)$, $s^1(\frac{4(11+K) - 9K}{4} = \frac{44 - 5K}{4})$, $s^0(9K)$.
    - Setting $s^1 = 0 \implies K = 8.8$; auxiliary eq. $4s^2 + 9(8.8) = 4s^2 + 79.2 = 0 \implies \omega = \sqrt{19.8} \approx 4.45\text{ rad/s}$.
  - **Angle of departure from $-2 + j\sqrt{7}$:**
    - $\theta_{p1} = 180^\circ - \tan^{-1}(\frac{\sqrt{7}}{2}) = 127.1^\circ$, $\theta_{p3} = 90^\circ$, $\theta_{z1} = \tan^{-1}(\frac{\sqrt{7}}{7}) = 20.7^\circ$.
    - $\theta_d = 180^\circ - (127.1^\circ + 90^\circ) + 20.7^\circ = -16.4^\circ$.
  - **Sketch:** Pole at $0$ moves left to $-9$; complex poles leave $-2 \pm j2.65$ at $\mp 16.4^\circ$, cross the $j\omega$-axis at $\pm j4.45$ ($K = 8.8$), and approach vertical asymptotes at $\sigma_a = +2.5$.

#### 31. **Page 37, Q.6(a) (RUET 2021 Odd Semester (SECTION-B)):** What are the effects of adding pole and zero on the root locus? *(Exact duplicate also on: Page 26, Row 2 Q.6(a) (Question Analysis Table (Year 18)); Page 3, Q.(10) (Handwritten Theory Questions List))*

→ *Very similar to Q.1 above — see answer to Q.1.*

#### 32. **Page 37, Q.6(b) (RUET 2021 Odd Semester (SECTION-B)):** Consider the system $G(s) = \frac{K}{s(s+3)(s+4)}$ (i) Draw the complete root locus. (ii) Find the values of $K$ for which the system just oscillates. (iii) For $K = 84$, find the value of $\zeta$. *(Exact duplicate also on: Page 26, Row 3 (b) (Question Analysis Table (Year 18)))*

- **(i) Root Locus:**
  - **Poles ($n = 3$):** $0, -3, -4$. **Zeros ($m = 0$).**
  - **Real-axis locus:** $[-3, 0]$ and $(-\infty, -4]$.
  - **Asymptotes:** $\sigma_a = \frac{0 - 3 - 4}{3} = -2.333$; $\theta_a = 60^\circ, 180^\circ, 300^\circ$.
  - **Breakaway point:** $K(s) = -(s^3 + 7s^2 + 12s) \implies \frac{dK}{ds} = -(3s^2 + 14s + 12) = 0 \implies s = \frac{-14 \pm \sqrt{196 - 144}}{6} = -1.132$ (valid, in $[-3, 0]$; $-3.535 \notin$ locus).
  - **$j\omega$-axis crossing:** Char. eq. $s^3 + 7s^2 + 12s + K = 0$. Routh: $s^3(1, 12)$, $s^2(7, K)$, $s^1(\frac{84 - K}{7})$, $s^0(K) \implies K = 84$; auxiliary eq. $7s^2 + 84 = 0 \implies \omega = \sqrt{12} \approx 3.464\text{ rad/s}$.
- **(ii) $K$ for just oscillating:** $\mathbf{K = 84}$.
- **(iii) $\zeta$ for $K = 84$:** Since poles are on the $j\omega$-axis ($\pm j\sqrt{12}$), $\mathbf{\zeta = 0}$.

#### 33. **Page 39, Q.6(c) (RUET 2020 Odd Examination (SECTION-B)):** Consider the following system $G(s) = \frac{K}{s(s+2)(s+3)}; \ H(s) = 1$ (i) Draw the complete root locus. (ii) Find the value of K for which the system just oscillates. (iii) Find the value of $\zeta$ for $K = 6$. *(Exact duplicate also on: Page 26, Row 4 (c) (Question Analysis Table (Year 17)))*

- **(i) Root Locus:**
  - **Poles ($n = 3$):** $0, -2, -3$. **Zeros ($m = 0$).**
  - **Real-axis locus:** $[-2, 0]$ and $(-\infty, -3]$.
  - **Asymptotes:** $\sigma_a = \frac{0 - 2 - 3}{3} = -1.667$; $\theta_a = 60^\circ, 180^\circ, 300^\circ$.
  - **Breakaway point:** $K(s) = -(s^3 + 5s^2 + 6s) \implies \frac{dK}{ds} = -(3s^2 + 10s + 6) = 0 \implies s = \frac{-10 \pm \sqrt{100 - 72}}{6} = -0.785$ (valid, in $[-2, 0]$; $-2.549 \notin$ locus).
  - **$j\omega$-axis crossing:** $s^3 + 5s^2 + 6s + K = 0$. Routh: $s^3(1, 6)$, $s^2(5, K)$, $s^1(\frac{30 - K}{5})$, $s^0(K) \implies K = 30$; auxiliary eq. $5s^2 + 30 = 0 \implies \omega = \sqrt{6} \approx 2.449\text{ rad/s}$.
- **(ii) $K$ for just oscillating:** $\mathbf{K = 30}$.
- **(iii) $\zeta$ for $K = 6$:**
  - Factor $s^3 + 5s^2 + 6s + 6 = (s + 3.846)(s^2 + 1.154s + 1.560) = 0 \implies s_1 = -3.846$, $s_{2,3} = -0.577 \pm j1.108$.
  - $\mathbf{\zeta} = \frac{0.577}{\sqrt{0.577^2 + 1.108^2}} = \frac{0.577}{1.249} \approx \mathbf{0.462}$.

#### 34. **Page 41, Q.7(b) (RUET 2018 Odd Semester (SECTION-B)):** Consider a unity feedback control system with the following feedforward transfer function $G(s) = \frac{K}{s(s^2+4s+8)}.$ Plot the root locii for the system. *(Exact duplicate also on: Page 26, Row 5 (b) (Question Analysis Table (Year 15)))*

→ *Exact same system as Q.29(i) above — see answer to Q.29(i).*

#### 35. **Page 41, Q.7(c) (RUET 2018 Odd Semester (SECTION-B)):** What can you tell from the root locus if the settling time does not change over a region of gain? *(Exact duplicate also on: Page 26, Row 5 (c) (Question Analysis Table (Year 15)))*

- Settling time is $t_s \approx \frac{4}{\sigma}$ (2% criterion), where $\sigma = |\text{Re}(s)|$ is the distance of the dominant closed-loop poles from the $j\omega$-axis.
- If $t_s$ remains **constant** over a range of $K$, the dominant root-locus branches are moving along a **vertical line** ($\text{Re}(s) = -\sigma = \text{constant}$) parallel to the $j\omega$-axis (e.g., as in a 2nd-order system $G(s) = \frac{K}{s(s+a)}$ after breakaway at $-a/2$).

#### 36. **Page 44, Q.7(b) (RUET 2017 Odd Semester (Page 3)):** What is root locus? How would you determine whether or not a root locus plot crossed the real axis?

- **Root Locus:** → *See Q.27 above.*
- **Crossing/Entering the Real Axis:**
  - A root locus exists on a segment of the real axis iff the **total number of open-loop poles + zeros to the right** of that segment is **odd**.
  - Complex branches cross (break into or break away from) the real axis at points satisfying $\frac{dK}{ds} = 0$ (where $K = -\frac{1}{G(s)H(s)}$) that lie on a valid real-axis locus segment.

#### 37. **Page 46, Q.8(c) (RUET 2016 Odd Semester (SECTION-B)):** A unity feedback system has a loop transfer function $G_c(s)G(s) = \frac{K(s+1)}{s(s-1)(s+4)}$ (i) Sketch the root locus. (ii) Determine range of K for stability, and (iii) Determine the [cut off at bottom of scan]

- **(i) Root Locus:**
  - **Poles ($n = 3$):** $+1, 0, -4$. **Zeros ($m = 1$):** $-1$.
  - **Real-axis locus:** $[0, +1]$ and $[-4, -1]$.
  - **Asymptotes ($n - m = 2$):** $\sigma_a = \frac{(1 + 0 - 4) - (-1)}{2} = -1$; $\theta_a = \pm 90^\circ$.
  - **Breakaway:** $K(s) = -\frac{s^3 + 3s^2 - 4s}{s + 1} \implies \frac{dK}{ds} = 0 \implies (3s^2 + 6s - 4)(s + 1) - (s^3 + 3s^2 - 4s) = 0 \implies 2s^3 + 6s^2 + 6s - 4 = 0 \implies s^3 + 3s^2 + 3s - 2 = 0$. Real root: **$s = 0.442$** (valid breakaway in $[0, 1]$; other roots $-1.721 \pm j1.249$ are complex, so pole at $-4$ moves straight to $-1$).
  - **$j\omega$-axis crossing:** Char. eq. $s^3 + 3s^2 + (K - 4)s + K = 0$.
    - Routh: $s^3(1, K-4)$, $s^2(3, K)$, $s^1(\frac{3(K-4) - K}{3} = \frac{2K - 12}{3})$, $s^0(K)$.
    - Setting $s^1 = 0 \implies K = 6$; auxiliary eq. $3s^2 + 6 = 0 \implies \omega = \sqrt{2} \approx 1.414\text{ rad/s}$.
- **(ii) Range of $K$ for stability:** $\mathbf{K > 6}$.
- **(iii) *(Cut off in scan — likely breakaway/break-in or $j\omega$ crossing frequency $\omega = \sqrt{2}$ rad/s at $K=6$)*.**

#### 38. **Page 49, Q.7(a) (RUET 2015/Old Semester (Section-B cont.)):** Consider a unity feedback control system with the following feed forward transfer function- $G(s) = \frac{K}{s(s^2+4s+8)}$ (i) Draw the root locus. (ii) Find out the value of K for which the system just oscillates. (iii) For K=32, find the value of $\zeta$.

→ *Exact same question as Q.29 above — see answer to Q.29.*

#### 39. **Page 51, Q.7(a) (RUET 2014 3rd Year 6th Semester (SECTION-B)):** Prove that "Root loci are symmetrical".

- The closed-loop characteristic equation is $P(s) = D(s) + K N(s) = 0$, where $D(s)$ and $N(s)$ are polynomials with **real coefficients** and $K \in \mathbb{R}$.
- By the **Complex Conjugate Root Theorem**, if a complex number $s = \sigma + j\omega$ satisfies $P(s) = 0$, then taking the complex conjugate gives $\overline{P(s)} = P(\bar{s}) = 0$.
- Thus, every complex root $s = \sigma + j\omega$ is accompanied by its conjugate $\bar{s} = \sigma - j\omega$ for the exact same gain $K$. Hence, the root locus is **symmetrical about the real axis**.

#### 40. **Page 51, Q.7(b) (RUET 2014 3rd Year 6th Semester (SECTION-B)):** A unity feedback control system has the following transfer function $G(s) = \frac{k(s+2)}{s(s+3)(s+4)}$ (i) Sketch the root locus. (ii) Symmetry of the root locus. (iii) For what values of k does the system become unstable?

- **(i) Root Locus:**
  - **Poles ($n = 3$):** $0, -3, -4$. **Zeros ($m = 1$):** $-2$.
  - **Real-axis locus:** $[-2, 0]$ and $[-4, -3]$.
  - **Asymptotes ($n - m = 2$):** $\sigma_a = \frac{(0 - 3 - 4) - (-2)}{2} = -2.5$; $\theta_a = \pm 90^\circ$.
  - **Breakaway:** $K(s) = -\frac{s^3 + 7s^2 + 12s}{s + 2} \implies \frac{dK}{ds} = 0 \implies (3s^2 + 14s + 12)(s + 2) - (s^3 + 7s^2 + 12s) = 2s^3 + 13s^2 + 28s + 24 = 0 \implies s = -3.451$ (valid, in $[-4, -3]$; other roots $-1.525 \pm j1.074$ are complex). Branches leave $[-4, -3]$ at $\pm 90^\circ$ and approach vertical asymptotes at $\sigma_a = -2.5$; pole at $0$ moves straight to $-2$.
- **(ii) Symmetry:** Symmetrical about the real axis (since all polynomial coefficients are real).
- **(iii) Instability:** Char. eq. $s^3 + 7s^2 + (12 + k)s + 2k = 0$.
  - Routh: $s^3(1, 12+k)$, $s^2(7, 2k)$, $s^1(\frac{7(12+k) - 2k}{7} = \frac{84 + 5k}{7})$, $s^0(2k)$.
  - All 1st-column entries are $> 0$ for all $k > 0$. Thus, the system is **stable for all $k > 0$** (unstable only for $k < 0$).

#### 41. **Page 54, Q.7(a) (RUET 2013 3rd Year 6th Semester (Page 3)):** [For] a unity feedback system the open-loop transfer function is [given by] $G(s) = \frac{K}{s(s+1)(s^2+4s+5)}$ (i) sketch the root locus for $0 < K < \infty$. (ii) At what value of K the system become unstable. (iii) At this point of instability determine the frequency of oscillation of the system.

- **(i) Root Locus:**
  - **Poles ($n = 4$):** $0, -1, -2 \pm j1$. **Zeros ($m = 0$).**
  - **Real-axis locus:** $[-1, 0]$.
  - **Asymptotes:** $\sigma_a = \frac{0 - 1 - 2 - 2}{4} = -1.25$; $\theta_a = 45^\circ, 135^\circ, 225^\circ, 315^\circ$.
  - **Breakaway:** $K(s) = -(s^4 + 5s^3 + 9s^2 + 5s) \implies \frac{dK}{ds} = -(4s^3 + 15s^2 + 18s + 5) = 0 \implies s = -0.393$ (valid, in $[-1, 0]$; other roots $-1.679 \pm j0.603$ are complex). Branches split at $\pm 90^\circ$ and curve into RHP along $\pm 45^\circ$ asymptotes.
  - **Angle of departure** from $p_3 = -2 + j1$: $\theta_{p1} = 180^\circ - \tan^{-1}(1/2) = 153.4^\circ$, $\theta_{p2} = 180^\circ - \tan^{-1}(1) = 135^\circ$, $\theta_{p4} = 90^\circ \implies \theta_d = 180^\circ - (153.4^\circ + 135^\circ + 90^\circ) = -198.4^\circ = +161.6^\circ$ (branches head toward $\pm 135^\circ$ asymptotes).
- **(ii) Gain $K$ at instability:**
  - Char. eq.: $s^4 + 5s^3 + 9s^2 + 5s + K = 0$.
  - Routh: $s^4(1, 9, K)$, $s^3(5, 5) \xrightarrow{\div 5} (1, 1)$, $s^2(1(9)-1(1)=8, K)$, $s^1(\frac{8(1) - 1(K)}{8} = \frac{8 - K}{8})$, $s^0(K) \implies \mathbf{K = 8}$ (unstable for $K > 8$).
- **(iii) Frequency of oscillation at $K = 8$:**
  - Auxiliary eq.: $8s^2 + 8 = 0 \implies s^2 = -1 \implies \mathbf{\omega = 1\text{ rad/s}}$.

#### 42. **Page 64, Q.1 (CT#04 on EEE 3105 (Section: A)):** A unity feedback system has a loop transfer function $G(s) = \frac{K}{s(s+3)(s+8)}$ (i) Sketch the root locus and (ii) Determine the range of K for stability

- **(i) Root Locus:**
  - **Poles ($n = 3$):** $0, -3, -8$. **Zeros ($m = 0$).**
  - **Real-axis locus:** $[-3, 0]$ and $(-\infty, -8]$.
  - **Asymptotes:** $\sigma_a = \frac{-11}{3} \approx -3.667$; $\theta_a = 60^\circ, 180^\circ, 300^\circ$.
  - **Breakaway:** $K(s) = -(s^3 + 11s^2 + 24s) \implies \frac{dK}{ds} = -(3s^2 + 22s + 24) = -(3s + 4)(s + 6) = 0 \implies s = -\frac{4}{3} \approx -1.333$ (valid, in $[-3, 0]$; $s = -6 \notin$ locus).
- **(ii) Range of $K$ for stability:**
  - Char. eq.: $s^3 + 11s^2 + 24s + K = 0$.
  - Routh: $s^3(1, 24)$, $s^2(11, K)$, $s^1(\frac{11(24) - K}{11} = \frac{264 - K}{11})$, $s^0(K) \implies \mathbf{0 < K < 264}$.

#### 43. **Page 66, Q.1 (CT-02/20-Series/B-Section):** Consider the following system $G(s)H(s) = \frac{k(s+2)}{s(2s+1)(s^2+8s+7)}$ (i) Draw the complete root locus and determine the stability. (ii) Sketch the Bode diagram, determine the gain & phase margin, and stability. (iii) Find the value of k for the system just oscillates.

- Factor $s^2 + 8s + 7 = (s + 1)(s + 7)$, so $G(s)H(s) = \frac{0.5k(s+2)}{s(s+0.5)(s+1)(s+7)}$.
- **(i) Root Locus & Stability:**
  - **Poles ($n = 4$):** $0, -0.5, -1, -7$. **Zeros ($m = 1$):** $-2$.
  - **Real-axis locus:** $[-0.5, 0]$, $[-2, -1]$, $(-\infty, -7]$.
  - **Asymptotes ($n - m = 3$):** $\sigma_a = \frac{(0 - 0.5 - 1 - 7) - (-2)}{3} = -2.167$; $\theta_a = 60^\circ, 180^\circ, 300^\circ$.
  - **Stability:** Char. eq. $2s^4 + 17s^3 + 22s^2 + (7+k)s + 2k = 0$.
    - Routh: $s^4(2, 22, 2k)$, $s^3(17, 7+k)$, $s^2(\frac{17(22) - 2(7+k)}{17} = \frac{360 - 2k}{17}, \; 2k)$, $s^1(\frac{-2k^2 - 232k + 2520}{360 - 2k} = \frac{-(k - 10)(k + 126)}{180 - k})$, $s^0(2k)$.
    - For $k > 0$: $s^2 > 0 \implies k < 180$, $s^1 > 0 \implies k < 10 \implies$ stable for $\mathbf{0 < k < 10}$.
- **(ii) Bode Diagram & Margins (at $k = 1$):**
  - Low-frequency gain: $K_v = \frac{2}{7} \approx 0.286$ ($-10.9\text{ dB}$ at $\omega = 1$); corner frequencies at $\omega = 0.5, 1, 2, 7\text{ rad/s}$.
  - At $\omega_{pc} = 1\text{ rad/s}$: $\angle GH = -90^\circ - \tan^{-1}(2) - \tan^{-1}(1) + \tan^{-1}(0.5) - \tan^{-1}(1/7) = -180^\circ$, and $|GH(j1)| = \frac{0.5\sqrt{5}}{1\sqrt{1.25}\sqrt{2}\sqrt{50}} = 0.1 \implies \mathbf{\text{GM} = 10 = +20\text{ dB} > 0\text{ dB}}$, and $\text{PM} > 0^\circ \implies$ **Stable**.
- **(iii) $k$ for just oscillating:** $\mathbf{k = 10}$; auxiliary eq. $\frac{340}{17}s^2 + 20 = 20s^2 + 20 = 0 \implies \mathbf{\omega = 1\text{ rad/s}}$.

#### 44. **Page 67, Q.2 (CT-2/EEE/19-A (20 B CT 3)):** The closed-loop transfer function of a control system is $\frac{C(s)}{R(s)} = \frac{k}{s(s+3)(s+4)}$ (i) What is the Type and Order of this system? (ii) Draw the complete root locus. (iii) Find the value of k for the system just oscillates (iv) Find $\xi$ at $k = 84$.

- *(Note: In the exam question, $\frac{k}{s(s+3)(s+4)}$ is the open-loop TF $G(s)$ with unity feedback.)*
- **(i) Type and Order:**
  - **Type:** **1** (one pole at $s = 0$ in open-loop TF).
  - **Order:** **3** (highest power of $s$ in denominator is $s^3$).
- **(ii), (iii), (iv):** → *Exact same as Q.32 above ($K_{\text{osc}} = 84$, $\zeta = 0$ at $k = 84$) — see answer to Q.32.*

#### 45. **Page 68, CT-3 (Faruk Sir CT-3):** Draw a complete Root Locus for Any Transfer function which have at least one zeros and predict the stability.

- **Example:** $G(s)H(s) = \frac{K(s+2)}{s(s+3)(s+4)}$ (1 zero at $-2$, 3 poles at $0, -3, -4$).
- **Steps:**
  1. Real-axis locus: $[-2, 0]$ and $[-4, -3]$.
  2. Asymptotes: $n - m = 2$, $\sigma_a = -2.5$, $\theta_a = \pm 90^\circ$.
  3. Breakaway: $s = -3.451$ in $[-4, -3]$.
  4. Pole at $0$ terminates at zero $-2$; poles at $-3, -4$ break away and go to $\infty$ along $\sigma = -2.5 \pm j\omega$.
- **Stability Prediction:** All branches remain strictly in the LHP for **all $K > 0$**, so the system is **unconditionally stable** for $K > 0$.
