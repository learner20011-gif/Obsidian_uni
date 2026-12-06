# EEE 3105 — Design of Controller (QnA)

**Syllabus:** Introduction of controller, Controllability, Observability, PID controller design, PID tuning, Lead-lag compensator, Pole placement technique, and Introduction to non-linear control system.

> **Questions:** [[Q Design of Controller]]

---

### **Introduction to Controllers, Controllability, and Observability**

> [!abstract]- Core Concepts: Introduction to Controllers, Controllability, and Observability
> - **Controller / Actuator / Observer:**
>   - **Controller:** Generates a control signal $u(t)$ from the error $e(t) = r(t) - y(t)$ to achieve desired transient and steady-state performance.
>   - **Actuator:** Converts the controller's low-power signal into physical action (force, torque, voltage, valve opening) on the plant.
>   - **Observer (State Estimator):** Reconstructs unmeasured internal state variables $\hat{x}(t)$ from measurable inputs $u(t)$ and outputs $y(t)$.
> - **State-Space Model:** $\dot{x} = Ax + Bu$, $y = Cx + Du$, where $x \in \mathbb{R}^n$, $u \in \mathbb{R}^m$, $y \in \mathbb{R}^p$.
> - **Kalman Controllability Test:**
>   - Controllability matrix: $\mathcal{C} = \begin{bmatrix} B & AB & A^2B & \cdots & A^{n-1}B \end{bmatrix}$
>   - System is **completely state controllable** iff $\text{rank}(\mathcal{C}) = n$ (for SISO, $\det(\mathcal{C}) \neq 0$).
> - **Kalman Observability Test:**
>   - Observability matrix: $\mathcal{O} = \begin{bmatrix} C \\ CA \\ CA^2 \\ \vdots \\ CA^{n-1} \end{bmatrix}$
>   - System is **completely observable** iff $\text{rank}(\mathcal{O}) = n$ (for SISO, $\det(\mathcal{O}) \neq 0$).

#### 1. **Page 4, Q.(21) (Handwritten Theory Questions List):** What is observer?

- An **observer** (or **state estimator**) is a dynamic subsystem that estimates the internal state vector $\hat{x}(t)$ of a plant using only its **measured input $u(t)$** and **measured output $y(t)$**, when all states are not directly measurable by sensors.
- **Luenberger Observer equation:**
  $$\dot{\hat{x}} = A\hat{x} + Bu + L(y - C\hat{x})$$
  where $L$ is the **observer gain matrix** chosen so that the estimation error $e(t) = x(t) - \hat{x}(t)$ decays rapidly to zero (i.e., eigenvalues of $A - LC$ lie deep in the LHP).

#### 2. **Page 29, Row 7 (Question Analysis Table (Year 21)):** For control system design purpose check the controllability and observability of the following system. $\begin{bmatrix} \dot{x}_1 \\ \dot{x}_2 \\ \dot{x}_3 \end{bmatrix} = \begin{bmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 3 & 1 \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix} + \begin{bmatrix} 0 & 1 \\ 1 & 0 \\ 0 & 1 \end{bmatrix} \begin{bmatrix} u_1 \\ u_2 \end{bmatrix}$, $\begin{bmatrix} y_1 \\ y_2 \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix}$

- **System order:** $n = 3$. Here $A = \begin{bmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 3 & 1 \end{bmatrix}$, $B = \begin{bmatrix} 0 & 1 \\ 1 & 0 \\ 0 & 1 \end{bmatrix}$, $C = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}$.
- **Controllability:**
  - $AB = \begin{bmatrix} 0 & 2 \\ 2 & 0 \\ 3 & 1 \end{bmatrix}$, $A^2B = \begin{bmatrix} 0 & 4 \\ 4 & 0 \\ 9 & 1 \end{bmatrix}$.
  - Taking the first 3 columns of $\mathcal{C} = [B \mid AB \mid A^2B]$:
    $$\det \begin{bmatrix} 0 & 1 & 0 \\ 1 & 0 & 2 \\ 0 & 1 & 3 \end{bmatrix} = -1(3 - 0) = -3 \neq 0$$
  - $\text{rank}(\mathcal{C}) = 3 = n \implies$ **Completely controllable**.
- **Observability:**
  - $CA = \begin{bmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \end{bmatrix}$, $CA^2 = \begin{bmatrix} 4 & 0 & 0 \\ 0 & 4 & 0 \end{bmatrix}$.
  - $\mathcal{O} = \begin{bmatrix} C \\ CA \\ CA^2 \end{bmatrix} = \begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 2 & 0 & 0 \\ 0 & 2 & 0 \\ 4 & 0 & 0 \\ 0 & 4 & 0 \end{bmatrix}$.
  - Every row of $\mathcal{O}$ has $0$ in the 3rd column (only the first two columns are linearly independent), so $\text{rank}(\mathcal{O}) = 2 < 3 \implies$ **Not completely observable** ($x_3$ is unobservable).

#### 3. **Page 31, Q.2(c) (RUET 2023 Odd Semester (SECTION-A)):** Consider the system defined by $\begin{bmatrix} \dot{x}_1(t) \\ \dot{x}_2(t) \\ \dot{x}_3(t) \end{bmatrix} = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ -6 & -11 & -6 \end{bmatrix} \begin{bmatrix} x_1(t) \\ x_2(t) \\ x_3(t) \end{bmatrix} + \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix} u(t); \quad y(t) = \begin{bmatrix} 4 & 5 & 1 \end{bmatrix} \begin{bmatrix} x_1(t) \\ x_2(t) \\ x_3(t) \end{bmatrix} + [0]u(t).$ Is the system completely observable? *(Exact duplicate also on: Page 29, Row 8 (c) (p.29-30) (Question Analysis Table (Year 20)))*

- **System order:** $n = 3$.
- Compute $CA$ and $CA^2$:
  - $C = \begin{bmatrix} 4 & 5 & 1 \end{bmatrix}$
  - $CA = \begin{bmatrix} 4 & 5 & 1 \end{bmatrix} \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ -6 & -11 & -6 \end{bmatrix} = \begin{bmatrix} -6 & -7 & -1 \end{bmatrix}$
  - $CA^2 = \begin{bmatrix} -6 & -7 & -1 \end{bmatrix} \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ -6 & -11 & -6 \end{bmatrix} = \begin{bmatrix} 6 & 5 & -1 \end{bmatrix}$
- **Observability matrix:**
  $$\mathcal{O} = \begin{bmatrix} 4 & 5 & 1 \\ -6 & -7 & -1 \\ 6 & 5 & -1 \end{bmatrix}$$
- **Determinant:**
  $$\det(\mathcal{O}) = 4(7 + 5) - 5(6 + 6) + 1(-30 + 42) = 48 - 60 + 12 = 0$$
- Since $\det(\mathcal{O}) = 0$ ($\text{rank}(\mathcal{O}) = 2 < 3$), the system is **not completely observable** (due to pole-zero cancellation of $(s+1)$ between numerator $s^2 + 5s + 4 = (s+1)(s+4)$ and denominator $s^3 + 6s^2 + 11s + 6 = (s+1)(s+2)(s+3)$).

#### 4. **Page 36, Q.3(a) (RUET 2021 Odd Semester (SECTION-A)):** A single input single output system is given as - $\dot{x}(t) = \begin{bmatrix} -1 & 0 & 0 \\ 0 & -2 & 0 \\ 0 & 0 & -3 \end{bmatrix} x(t) + \begin{bmatrix} 1 \\ 1 \\ 0 \end{bmatrix} u(t); \quad y(t) = \begin{bmatrix} 1 & 0 & 2 \end{bmatrix} x(t)$ Test for controllability and observability. *(Exact duplicate also on: Page 30, Row 3 (a) (Question Analysis Table (Year 18)))*

- Since $A$ is **diagonal** with distinct eigenvalues ($-1, -2, -3$), we can check via $\mathcal{C}$ and $\mathcal{O}$:
  - **Controllability:** $AB = \begin{bmatrix} -1 \\ -2 \\ 0 \end{bmatrix}$, $A^2B = \begin{bmatrix} 1 \\ 4 \\ 0 \end{bmatrix} \implies \mathcal{C} = \begin{bmatrix} 1 & -1 & 1 \\ 1 & -2 & 4 \\ 0 & 0 & 0 \end{bmatrix}$. The 3rd row is all zeros ($b_3 = 0$, so $x_3$ is decoupled from $u$), giving $\det(\mathcal{C}) = 0$ and $\text{rank}(\mathcal{C}) = 2 < 3$. **Not completely controllable.**
  - **Observability:** $CA = \begin{bmatrix} -1 & 0 & -6 \end{bmatrix}$, $CA^2 = \begin{bmatrix} 1 & 0 & 18 \end{bmatrix} \implies \mathcal{O} = \begin{bmatrix} 1 & 0 & 2 \\ -1 & 0 & -6 \\ 1 & 0 & 18 \end{bmatrix}$. The 2nd column is all zeros ($c_2 = 0$, so $x_2$ does not appear in $y$), giving $\det(\mathcal{O}) = 0$ and $\text{rank}(\mathcal{O}) = 2 < 3$. **Not completely observable.**

#### 5. **Page 38, Q.3(a) (RUET 2020 Odd Examination (SECTION-A)):** What is actuator? Find the value of $K$ for which the following system will be uncontrollable. $\begin{bmatrix} \dot{x}_1(t) \\ \dot{x}_2(t) \end{bmatrix} = \begin{bmatrix} -1 & 0.4 \\ K & -1.2 \end{bmatrix} \begin{bmatrix} x_1(t) \\ x_2(t) \end{bmatrix} + \begin{bmatrix} -1 \\ 2 \end{bmatrix} u; \quad y(t) = \begin{bmatrix} 1 & 3 \end{bmatrix} \begin{bmatrix} x_1(t) \\ x_2(t) \end{bmatrix} + [0]u$ *(Exact duplicate also on: Page 30, Row 4 Q.3(a) (Question Analysis Table (Year 17)))*

- **Actuator:** A device that converts a low-power control signal (electrical/pneumatic) into a physical action (torque, force, displacement, flow) to drive the plant (e.g., DC motor, solenoid valve, hydraulic cylinder).
- **Uncontrollability condition ($n = 2$):**
  - $AB = \begin{bmatrix} -1 & 0.4 \\ K & -1.2 \end{bmatrix} \begin{bmatrix} -1 \\ 2 \end{bmatrix} = \begin{bmatrix} 1.8 \\ -K - 2.4 \end{bmatrix}$
  - $\mathcal{C} = \begin{bmatrix} B & AB \end{bmatrix} = \begin{bmatrix} -1 & 1.8 \\ 2 & -K - 2.4 \end{bmatrix}$
  - Set $\det(\mathcal{C}) = 0$:
    $$(-1)(-K - 2.4) - (2)(1.8) = K + 2.4 - 3.6 = K - 1.2 = 0 \implies \mathbf{K = 1.2}$$

#### 6. **Page 43, Q.4(a) (RUET 2017 Odd Semester (Page 2)):** Find the controllability and observability of the following system where $v_i(t)$ is input and $v_o(t)$ is output. **[figure Involved]**

![[attachments/fig_p43_q_4_a.png]]

- **State variables:** From the T-network ($L_1 = \frac{1}{2}\text{ H}$, $C = 1\text{ F}$, $L_2 = \frac{1}{2}\text{ H}$, $R = 1\,\Omega$), choose $x_1 = i_{L_1}$, $x_2 = v_C$, $x_3 = i_{L_2}$, input $u = v_i(t)$, output $y = v_o(t) = R i_{L_2} = x_3$:
  $$\frac{1}{2}\dot{x}_1 = v_i - x_2 \implies \dot{x}_1 = -2x_2 + 2u$$
  $$1\cdot \dot{x}_2 = x_1 - x_3 \implies \dot{x}_2 = x_1 - x_3$$
  $$\frac{1}{2}\dot{x}_3 = x_2 - x_3 \implies \dot{x}_3 = 2x_2 - 2x_3$$
- **Matrices:**
  $$A = \begin{bmatrix} 0 & -2 & 0 \\ 1 & 0 & -1 \\ 0 & 2 & -2 \end{bmatrix}, \quad B = \begin{bmatrix} 2 \\ 0 \\ 0 \end{bmatrix}, \quad C = \begin{bmatrix} 0 & 0 & 1 \end{bmatrix}$$
- **Controllability:**
  - $AB = \begin{bmatrix} 0 \\ 2 \\ 0 \end{bmatrix}$, $A^2B = \begin{bmatrix} -4 \\ 0 \\ 4 \end{bmatrix}$
  - $\mathcal{C} = \begin{bmatrix} 2 & 0 & -4 \\ 0 & 2 & 0 \\ 0 & 0 & 4 \end{bmatrix} \implies \det(\mathcal{C}) = 2(2\cdot 4 - 0) = 16 \neq 0 \implies$ **Completely controllable**.
- **Observability:**
  - $CA = \begin{bmatrix} 0 & 2 & -2 \end{bmatrix}$, $CA^2 = \begin{bmatrix} 2 & -4 & 2 \end{bmatrix}$
  - $\mathcal{O} = \begin{bmatrix} 0 & 0 & 1 \\ 0 & 2 & -2 \\ 2 & -4 & 2 \end{bmatrix} \implies \det(\mathcal{O}) = 1(0 - 2\cdot 2) = -4 \neq 0 \implies$ **Completely observable**.

#### 7. **Page 48, Q.5(c) (RUET 2015 3rd Year 5th Semester (Section-B)):** What is asymptote? Consider the system shown in the following figure and investigate whether it is observable or not. **[figure Involved]**

![[attachments/fig_p48_q_5_c.png]]

- **Asymptote (in Root Locus):** A straight line that a root-locus branch approaches as the gain $K \to \infty$ (when $n > m$, there are $n - m$ asymptotes).
- **Observability check from block diagram:**
  - State equations: $\dot{x}_1 = -x_1 + f_1$, $\dot{x}_2 = -2x_2 + f_2$, and $y = x_1 + x_2$.
  - $A = \begin{bmatrix} -1 & 0 \\ 0 & -2 \end{bmatrix}$, $C = \begin{bmatrix} 1 & 1 \end{bmatrix}$.
  - $CA = \begin{bmatrix} -1 & -2 \end{bmatrix} \implies \mathcal{O} = \begin{bmatrix} 1 & 1 \\ -1 & -2 \end{bmatrix}$.
  - $\det(\mathcal{O}) = -2 - (-1) = -1 \neq 0 \implies \text{rank}(\mathcal{O}) = 2 = n$.
  - **Conclusion:** The system is **completely observable**.

#### 8. **Page 49, Q.6(c) (RUET 2015/Old Semester (Section-B cont.)):** Test the controllability and observability of a system when $A = \begin{bmatrix} -0.5 & 0 \\ 0 & -2 \end{bmatrix}; \quad B = \begin{bmatrix} 0 \\ 1 \end{bmatrix}; \quad C = \begin{bmatrix} 0 & 1 \end{bmatrix}; \quad D = [0]$

- **Controllability:**
  - $AB = \begin{bmatrix} 0 \\ -2 \end{bmatrix} \implies \mathcal{C} = \begin{bmatrix} 0 & 0 \\ 1 & -2 \end{bmatrix}$, $\det(\mathcal{C}) = 0$, $\text{rank}(\mathcal{C}) = 1 < 2$.
  - **Not controllable** (mode $x_1$ is decoupled from $u$).
- **Observability:**
  - $CA = \begin{bmatrix} 0 & -2 \end{bmatrix} \implies \mathcal{O} = \begin{bmatrix} 0 & 1 \\ 0 & -2 \end{bmatrix}$, $\det(\mathcal{O}) = 0$, $\text{rank}(\mathcal{O}) = 1 < 2$.
  - **Not observable** (mode $x_1$ is decoupled from $y$).

#### 9. **Page 62, Q.2 (CT#03 on EEE 3105 (Section: A)):** Consider the system defined by $\begin{bmatrix} \dot{x}_1 \\ \dot{x}_2 \\ \dot{x}_3 \end{bmatrix} = \begin{bmatrix} -1 & -2 & -2 \\ 0 & -1 & 1 \\ 1 & 0 & -1 \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix} + \begin{bmatrix} 2 \\ 0 \\ 1 \end{bmatrix} u; \quad y = \begin{bmatrix} 1 & 1 & 0 \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix} + [0]u;$ Is the system completely state controllable?

- Compute $AB$ and $A^2B$:
  - $AB = \begin{bmatrix} -1 & -2 & -2 \\ 0 & -1 & 1 \\ 1 & 0 & -1 \end{bmatrix} \begin{bmatrix} 2 \\ 0 \\ 1 \end{bmatrix} = \begin{bmatrix} -4 \\ 1 \\ 1 \end{bmatrix}$
  - $A^2B = \begin{bmatrix} -1 & -2 & -2 \\ 0 & -1 & 1 \\ 1 & 0 & -1 \end{bmatrix} \begin{bmatrix} -4 \\ 1 \\ 1 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \\ -5 \end{bmatrix}$
- **Controllability matrix:**
  $$\mathcal{C} = \begin{bmatrix} 2 & -4 & 0 \\ 0 & 1 & 0 \\ 1 & 1 & -5 \end{bmatrix}$$
- **Determinant:**
  $$\det(\mathcal{C}) = -5(2\cdot 1 - (-4)\cdot 0) = -10 \neq 0$$
- Since $\det(\mathcal{C}) \neq 0$ ($\text{rank}(\mathcal{C}) = 3 = n$), the system is **completely state controllable**.

---

### **PID Controller Design & PID Tuning**

> [!abstract]- Core Concepts: PID Controller Design & PID Tuning
> - **PID Control Law:**
>   $$u(t) = K_p e(t) + K_i \int_0^t e(\tau)\,d\tau + K_d \frac{de(t)}{dt}$$
>   $$G_c(s) = K_p + \frac{K_i}{s} + K_d s = K_p\left(1 + \frac{1}{T_i s} + T_d s\right)$$
> - **Individual Actions:**
>   - **P (Proportional):** Speeds up response, reduces (cannot eliminate) steady-state error; high $K_p$ increases overshoot/oscillation.
>   - **I (Integral):** Adds a pole at the origin (increases system Type by 1), **eliminates steady-state error** for step inputs, but reduces phase margin (less stable).
>   - **D (Derivative):** Adds a zero (adds phase lead), **increases damping**, reduces overshoot, improves transient stability, but amplifies high-frequency noise.
> - **Selection Guide:**
>   - **PI:** When steady-state accuracy is critical and transient response is already acceptable.
>   - **PD:** When faster transient response and higher damping/stability are needed, and steady-state error is acceptable.
>   - **PID:** When **both** zero steady-state error and fast, well-damped transient response are required.

#### 10. **Page 5, Q.(27) (Handwritten Theory Questions List):** What are the advantages of using PID controller over PI and PD controllers?

- **Over PI:** Adds **derivative (D) action**, which provides phase lead, increases damping, reduces maximum overshoot ($M_p$), and shortens settling time ($t_s$) — fixing PI's tendency to make the response sluggish or oscillatory.
- **Over PD:** Adds **integral (I) action**, which increases system Type by 1 and **eliminates steady-state error** ($e_{ss} = 0$ for step inputs), which PD alone cannot remove.
- **Overall:** Combines fast rise time (P), zero steady-state error (I), and reduced overshoot/improved stability (D).

#### 11. **Page 6, Q.(35) (Handwritten Theory Questions List):** Draw a PID controller and write down the controller expression. How will you select between PI, PD and PID controller when used as compensators?

- **Block Diagram (Parallel PID):**
  ```
           +---> [ Kp ] -----+
  e(t) --->+---> [ Ki / s ] ---> (+) ---> u(t)
           +---> [ Kd * s ] -+
  ```
- **Controller Expression:**
  - Time domain: $u(t) = K_p e(t) + K_i \int_0^t e(\tau)\,d\tau + K_d \frac{de(t)}{dt}$
  - Laplace domain: $G_c(s) = K_p + \frac{K_i}{s} + K_d s$
- **Selection Criteria:**
  - **Choose PI** when the transient response is satisfactory, but **steady-state error** needs to be eliminated (acts like a lag compensator).
  - **Choose PD** when steady-state error is acceptable, but **transient response** (overshoot, settling time, damping, stability margin) needs improvement (acts like a lead compensator).
  - **Choose PID** when **both** transient response and steady-state accuracy must be improved simultaneously (acts like a lead-lag compensator).

#### 12. **Page 32, Q.7(a) (RUET 2023 Odd Semester (SECTION-B)):** Draw the PI, PD and PID controller with op-amp and write down the controller expression. *(Exact duplicate also on: Page 25, Row 2 (Question Analysis Table (Year 20)))*

- Using an inverting op-amp configuration ($G_c(s) = -\frac{Z_f(s)}{Z_i(s)}$ followed by a unity-gain inverter if positive sign is needed):
  1. **PI Controller:** $Z_i = R_1$, $Z_f = R_2 + \frac{1}{sC_f}$ (series $R_2, C_f$ in feedback):
     $$G_{\text{PI}}(s) = -\left(\frac{R_2}{R_1} + \frac{1}{R_1 C_f s}\right), \quad K_p = \frac{R_2}{R_1},\; K_i = \frac{1}{R_1 C_f}$$
  2. **PD Controller:** $Z_i = R_1 \parallel \frac{1}{sC_i}$ (parallel $R_1, C_i$ at input), $Z_f = R_2$:
     $$G_{\text{PD}}(s) = -\left(\frac{R_2}{R_1} + R_2 C_i s\right), \quad K_p = \frac{R_2}{R_1},\; K_d = R_2 C_i$$
  3. **PID Controller:** $Z_i = R_1 \parallel \frac{1}{sC_i}$, $Z_f = R_2 + \frac{1}{sC_f}$:
     $$G_{\text{PID}}(s) = -\frac{R_2 + \frac{1}{sC_f}}{\frac{R_1}{1 + s R_1 C_i}} = -\left[\left(\frac{R_2}{R_1} + \frac{C_i}{C_f}\right) + \frac{1}{R_1 C_f s} + R_2 C_i s\right]$$
  - *(Note: In exam drawings, sketch the inverting op-amp with $R_1, C_i$ at the inverting input and $R_2, C_f$ in the feedback path, plus an inverting buffer stage $-1$ if non-inverting output is shown.)*

#### 13. **Page 35, Q.8(b) (RUET 2022 Odd Semester (Page 3 of 3)):** Draw an op-amp circuit which will ensure the PID controller. Also derive its transfer function. *(Exact duplicate also on: Page 37, Q.7(a) (RUET 2021 Odd Semester (SECTION-B)); Page 25, Row 1a (Question Analysis Table (Year 21)); Page 25, Row 3 (Question Analysis Table (Year 19)); Page 25, Row 6 Q.7(a) (Question Analysis Table (Year 18)); Page 3, Q.(12) (Handwritten Theory Questions List))*

- **Circuit:** Inverting op-amp with input impedance $Z_1(s) = R_1 \parallel \frac{1}{sC_1}$ and feedback impedance $Z_2(s) = R_2 + \frac{1}{sC_2}$ (followed by a unity-gain inverting stage $R_0, R_0$ to restore positive polarity).
- **Derivation:**
  1. $Z_1(s) = \frac{R_1 \cdot \frac{1}{sC_1}}{R_1 + \frac{1}{sC_1}} = \frac{R_1}{1 + R_1 C_1 s}$
  2. $Z_2(s) = R_2 + \frac{1}{sC_2} = \frac{1 + R_2 C_2 s}{sC_2}$
  3. First stage transfer function:
     $$\frac{V_1(s)}{V_i(s)} = -\frac{Z_2(s)}{Z_1(s)} = -\frac{(1 + R_2 C_2 s)(1 + R_1 C_1 s)}{R_1 C_2 s}$$
  4. With second unity-gain inverting stage ($V_o/V_1 = -1$):
     $$\frac{V_o(s)}{V_i(s)} = \frac{1 + (R_1 C_1 + R_2 C_2)s + R_1 R_2 C_1 C_2 s^2}{R_1 C_2 s} = \frac{1}{R_1 C_2 s} + \frac{R_1 C_1 + R_2 C_2}{R_1 C_2} + R_2 C_1 s = \left(\frac{R_2}{R_1} + \frac{C_1}{C_2}\right) + \frac{1}{R_1 C_2 s} + R_2 C_1 s$$
  - Thus $K_p = \frac{R_2}{R_1} + \frac{C_1}{C_2}$, $K_i = \frac{1}{R_1 C_2}$, and $K_d = R_2 C_1$.

#### 14. **Page 37, Q.7(c) (RUET 2021 Odd Semester (SECTION-B)):** Why derivative controller is never used alone? *(Exact duplicate also on: Page 25, Row 7 (c) (Question Analysis Table (Year 18)); Page 4, Q.(13) (Handwritten Theory Questions List))*

- **Zero output for constant error:** Since $u(t) = K_d \frac{de(t)}{dt}$, if the error $e(t)$ is constant (non-zero steady-state error), $\frac{de}{dt} = 0$, so the controller produces **zero corrective action**.
- **Noise amplification:** Derivative action amplifies high-frequency measurement noise, potentially saturating the actuator.
- **Not physically realizable alone:** Ideal differentiator $K_d s$ has infinite gain as $\omega \to \infty$. Hence, D-action is always combined with P (as PD or PID).

#### 15. **Page 39, Q.8(a) (RUET 2020 Odd Examination (SECTION-B)):** Draw an Op-Amp circuit which will ensure the PID control design and action. *(Exact duplicate also on: Page 25, Row 8 (a) (Question Analysis Table (Year 17)))*

→ *Very similar to Q.13 above — see answer to Q.13.*

#### 16. **Page 41, Q.7(a) (RUET 2018 Odd Semester (SECTION-B)):** Draw a PID controller and write down the controller expression. How will you select between PI, PD, and PID controller when used as compensators? *(Exact duplicate also on: Page 25, Row 9 (a) (Question Analysis Table (Year 15)))*

→ *Very similar to Q.11 above — see answer to Q.11.*

#### 17. **Page 46, Q.8(a) (RUET 2016 Odd Semester (SECTION-B)):** Write short notes on PID controller.

- A **PID (Proportional–Integral–Derivative)** controller is the most widely used feedback controller in industrial control systems.
- **Control law:** $u(t) = K_p e(t) + K_i \int_0^t e(\tau)\,d\tau + K_d \frac{de(t)}{dt}$, $G_c(s) = K_p + \frac{K_i}{s} + K_d s$.
- **Three actions:**
  - **P:** Proportional to present error; reduces rise time.
  - **I:** Proportional to accumulated past error; eliminates steady-state error.
  - **D:** Proportional to rate of change (predicted future error); reduces overshoot and improves stability.
- **Tuning:** Parameters $(K_p, K_i, K_d)$ are tuned via methods like **Ziegler–Nichols** (open-loop step response or closed-loop ultimate gain $K_u, T_u$).

#### 18. **Page 49, Q.8(a) (RUET 2015/Old Semester (Section-B cont.)):** What is PID controller? Write down the expression of a PID controller. What are the advantages of PID controller over PI or PD controller?

→ *Very similar to Q.10 & Q.11 above — see answers to Q.10 and Q.11.*

#### 19. **Page 51, Q.6(a) (RUET 2014 3rd Year 6th Semester (SECTION-B)):** Draw an Op-amp circuit which will ensure the PID control action. Write down the advantages of using PID controller.

→ *Very similar to Q.13 (circuit) and Q.10 (advantages) above — see answers to Q.13 and Q.10.*

#### 20. **Page 54, Q.8(b) (RUET 2013 3rd Year 6th Semester (Page 3)):** Mention the special features of PI, PD and PID controller.

- **PI Controller:**
  - Increases system **Type by 1** (adds a pole at $s = 0$ and a zero at $s = -K_i/K_p$).
  - **Eliminates steady-state error** ($e_{ss} = 0$ for step); acts as a low-pass filter (noise tolerant).
  - Trade-off: Decreases phase margin, can increase overshoot and settling time.
- **PD Controller:**
  - Adds a finite **left-half-plane zero** ($s = -K_p/K_d$).
  - **Improves transient response** (adds phase lead, increases damping, reduces overshoot, speeds up settling).
  - Trade-off: Does not eliminate steady-state error; amplifies high-frequency noise.
- **PID Controller:**
  - Combines **zero steady-state error** (from I) and **fast, well-damped transient response** (from P + D).
  - Adds one pole at origin and two zeros; provides both low-frequency gain boost and high-frequency phase lead.

---

### **Lead-Lag Compensator Design**

> [!abstract]- Core Concepts: Lead-Lag Compensator Design
> - **Lead Compensator:** $G_c(s) = K_c \frac{s + z}{s + p}$ with $z < p$ (zero closer to origin). Adds **positive phase** (phase lead), increases bandwidth, reduces overshoot and settling time.
> - **Lag Compensator:** $G_c(s) = K_c \frac{s + z}{s + p}$ with $p < z$ (pole closer to origin). Boosts **low-frequency gain** to reduce steady-state error without destabilizing high-frequency phase margin.
> - **Lead-Lag Compensator:** Combines lag (for steady-state accuracy) and lead (for transient stability/speed).

*(No explicit questions found in the provided PYQ PDF for this subtopic.)*

---

### **Pole Placement Technique & State Feedback**

> [!abstract]- Core Concepts: Pole Placement Technique & State Feedback
> - **State Feedback Control Law:** $u = -Kx + r$, where $K = [k_1 \; k_2 \; \cdots \; k_n]$ is the state-feedback gain vector.
> - **Closed-Loop System:** $\dot{x} = (A - BK)x + Br$.
> - **Condition:** Arbitrary closed-loop pole placement is possible **iff the system $(A, B)$ is completely state controllable**.
> - **Design Methods:**
>   1. **Direct Coefficient Matching:** Equate $\det(sI - (A - BK)) = \alpha_{\text{desired}}(s)$.
>   2. **Ackermann's Formula:** $K = \begin{bmatrix} 0 & \cdots & 0 & 1 \end{bmatrix} \mathcal{C}^{-1} \alpha_d(A)$.

#### 21. **Page 20, Row 2 (Question Analysis Table (Year 21)):** Derive the state-feedback gain Matrix $k$ for a given $2^{\text{nd}}$ order system to place closed-loop poles at desired locations.

- Consider a controllable 2nd-order SISO system:
  $$\dot{x} = Ax + Bu, \quad A = \begin{bmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{bmatrix}, \quad B = \begin{bmatrix} b_1 \\ b_2 \end{bmatrix}$$
- Apply **state feedback** $u = -Kx + r$, where $K = \begin{bmatrix} k_1 & k_2 \end{bmatrix}$:
  $$\dot{x} = (A - BK)x + Br, \quad A - BK = \begin{bmatrix} a_{11} - b_1 k_1 & a_{12} - b_1 k_2 \\ a_{21} - b_2 k_1 & a_{22} - b_2 k_2 \end{bmatrix}$$
- **Closed-loop characteristic polynomial:**
  $$\Delta_{\text{cl}}(s) = \det(sI - A + BK) = s^2 + c_1(k_1, k_2)s + c_0(k_1, k_2)$$
  where $c_1(k_1, k_2) = -(a_{11} + a_{22}) + b_1 k_1 + b_2 k_2$ and $c_0(k_1, k_2) = (a_{11} - b_1 k_1)(a_{22} - b_2 k_2) - (a_{12} - b_1 k_2)(a_{21} - b_2 k_1)$.
- **Desired characteristic polynomial** for desired poles $s = \mu_1, \mu_2$:
  $$\alpha_d(s) = (s - \mu_1)(s - \mu_2) = s^2 - (\mu_1 + \mu_2)s + \mu_1 \mu_2 = s^2 + \alpha_1 s + \alpha_0$$
- **Equating coefficients:**
  $$c_1(k_1, k_2) = \alpha_1, \quad c_0(k_1, k_2) = \alpha_0$$
  Solving these two linear equations yields $k_1$ and $k_2$, giving $K = \begin{bmatrix} k_1 & k_2 \end{bmatrix}$.
- *(Alternative — **Ackermann's Formula**):*
  $$K = \begin{bmatrix} 0 & 1 \end{bmatrix} \begin{bmatrix} B & AB \end{bmatrix}^{-1} \alpha_d(A), \quad \text{where } \alpha_d(A) = A^2 + \alpha_1 A + \alpha_0 I$$

#### 22. **Page 32, Q.6(c) (RUET 2023 Odd Semester (SECTION-B)):** How pole placement technique is used to design a state feedback controller? *(Exact duplicate also on: Page 22, Row 6 (Question Analysis Table (Year 20)))*

- **Step 1 (Check Controllability):** Form $\mathcal{C} = [B \mid AB \mid \cdots \mid A^{n-1}B]$ and verify $\text{rank}(\mathcal{C}) = n$.
- **Step 2 (Choose Desired Poles):** Translate time-domain specs ($M_p, t_s, \zeta, \omega_n$) into desired closed-loop poles $\mu_1, \dots, \mu_n$ and form $\alpha_d(s) = \prod_{i=1}^n (s - \mu_i)$.
- **Step 3 (Apply State Feedback):** Set $u = -Kx + r$ so closed-loop matrix is $A_{\text{cl}} = A - BK$.
- **Step 4 (Compute Gain $K$):** Use coefficient matching ($\det(sI - A + BK) = \alpha_d(s)$) or Ackermann's formula ($K = [0 \cdots 0 \; 1]\mathcal{C}^{-1}\alpha_d(A)$) to solve for $K$.

---

### **Introduction to Non-Linear Control Systems**

> [!abstract]- Core Concepts: Introduction to Non-Linear Control Systems
> - **Linearity:** A system is linear iff it obeys **superposition** (additivity + homogeneity). Otherwise it is **non-linear**.
> - **Common Physical Non-Linearities:** Saturation (amplifier/actuator limits), dead-zone (valve/motor stiction), backlash (gear play), hysteresis (relays/magnetics), Coulomb friction.
> - **Continuous vs. Discrete-Time:**
>   - **Continuous-time:** Signals defined for all $t \in \mathbb{R}$; modeled by differential equations and Laplace transform ($s$-domain).
>   - **Discrete-time:** Signals defined only at sampling instants $t = kT$; modeled by difference equations and $Z$-transform ($z$-domain).

#### 23. **Page 4, Q.(19) (Handwritten Theory Questions List):** Why most of the system are non-linear in nature? Explain with example.

- Real-world physical components **do not obey superposition** over their full operating range due to physical limits, friction, and geometry. Linear models are only approximations valid for **small perturbations** around an operating point.
- **Examples:**
  - **Amplifier/Motor Saturation:** Output voltage or motor torque cannot exceed supply/magnetic limits; beyond a threshold, output flattens out.
  - **Pendulum:** Restoring torque is proportional to $\sin\theta$ (non-linear), approximated as $\theta$ only for small angles.
  - **Gear Backlash & Dead-zone:** Small input changes produce zero output until play/static friction is overcome.

#### 24. **Page 35, Q.8(d) (RUET 2022 Odd Semester (Page 3 of 3)):** Why most of the systems are non-linear in nature? Explain with example. *(Exact duplicate also on: Page 38, Q.1(d) (RUET 2020 Odd Examination (SECTION-A)); Page 9, Row 2 (Question Analysis Table (Year 21)); Page 9, Row 8 (d) (Question Analysis Table (Year 19)); Page 9, Row 11 (d) (Question Analysis Table (Year 17)))*

→ *Very similar to Q.23 above — see answer to Q.23.*

#### 25. **Page 41, Q.3(c) (RUET 2018 Odd Semester (Page 2)):** Differentiate between linear and nonlinear control. *(Exact duplicate also on: Page 10, Row 1 (c) (Question Analysis Table (Year 15)); Page 6, Q.(31) (Handwritten Theory Questions List))*

| Feature | Linear Control | Nonlinear Control |
| :--- | :--- | :--- |
| **Superposition** | Obeys additivity and homogeneity | Does **not** obey superposition |
| **Stability** | Depends only on system parameters (poles), independent of input/initial state | Can depend on **input magnitude** and **initial conditions** |
| **Equilibrium** | Unique equilibrium point (for non-singular $A$) | May have **multiple** equilibrium points |
| **Oscillations** | Sustained oscillation only for marginal stability (exact $j\omega$ poles) | Can exhibit **limit cycles** (self-sustained oscillations) |
| **Analysis Tools** | Laplace transform, Bode, Root Locus, Routh-Hurwitz | Phase plane, Describing function, Lyapunov's method |

#### 26. **Page 42, Q.3(a) (RUET 2017 Odd Semester (SECTION-A)):** Why most of the systems are non-linear in nature? Explain.

→ *Very similar to Q.23 above — see answer to Q.23.*

#### 27. **Page 43, Q.6(c) (RUET 2017 Odd Semester (SECTION-B)):** Write short note about nonlinear control system.

- A **nonlinear control system** is a system in which at least one component (plant, sensor, or controller) does not satisfy the **principle of superposition**.
- **Characteristics:** Exhibits phenomena absent in linear systems—such as **limit cycles** (fixed-amplitude oscillations), **jump resonance**, **multiple equilibrium points**, and stability that depends on initial conditions/input amplitude.
- **Common nonlinearities:** Saturation, dead-zone, backlash, relay (on-off), hysteresis.
- **Analysis methods:** Linearization around an operating point (Taylor series), **Phase-Plane** method (2nd order), **Describing Function** (frequency domain), and **Lyapunov's direct method**.

#### 28. **Page 45, Q.1(c) (RUET 2016 Odd Semester (SECTION-A)):** Write short notes on nonlinear control. What is continuous time and discrete time system?

- **Nonlinear control:** → *See answer to Q.27 above.*
- **Continuous-time system:** Input, output, and internal signals are defined at **every instant of time** $t \in \mathbb{R}$. Modeled by differential equations and analyzed via **Laplace transform** ($s$-plane).
- **Discrete-time system:** Signals are defined only at **discrete sampling instants** $t = kT$ ($k = 0, 1, 2, \dots$), typically in digital/microcontroller-based control. Modeled by difference equations and analyzed via **$Z$-transform** ($z$-plane).
