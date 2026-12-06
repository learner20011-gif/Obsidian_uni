### EEE 3105 — Introductory Concepts (QnA)

**Syllabus:** Control goals, Classification of dynamic systems, Basic components of a control system, Open-loop and closed-loop system, Effects of feedback on overall gain, Stability and external disturbance or noise.

> **Questions:** [[Q Introductory Concepts]]

---

### **Control Goals & Basic Components of a Control System**

> [!abstract]- Core Concepts: Control Goals & Basic Components of a Control System
> - **Control System:** An interconnection of components forming a system configuration that provides a desired system response (output) for a given input.
> - **Control Goals:** Transient response shaping (speed, overshoot), steady-state accuracy (minimizing error), disturbance rejection, and robustness to parameter variations.
> - **Basic Elements of a Feedback Control Loop:**
>   1. **Reference Input / Setpoint ($r$):** Desired output value.
>   2. **Error Detector (Comparator):** Computes $e(t) = r(t) - b(t)$.
>   3. **Controller:** Processes error $e(t)$ to generate a control signal $u(t)$.
>   4. **Actuator:** Converts low-power control signal into high-power actuating action (e.g., motor, valve).
>   5. **Plant / Process ($G$):** The physical system being controlled.
>   6. **Sensor / Transducer ($H$):** Measures output $c(t)$ and converts it to a feedback signal $b(t)$.
> - **Classical (Conventional) vs. Modern Control Theory:**
>   - *Classical:* Frequency/Laplace domain ($s$-plane), transfer functions, SISO, LTI systems.
>   - *Modern:* Time domain, state-space ($\dot{x} = Ax + Bu$, $y = Cx + Du$), handles MIMO, time-varying, and nonlinear systems.

#### 1. **Page 4, Q.(16) (Handwritten Theory Questions List):** What is meant by control system?

A **control system** is an arrangement of physical components connected or related in such a manner as to command, direct, or regulate itself or another system to achieve a desired output (response) for a given input.

- **Key components:** Input (excitation), system/process (plant), and output (response).
- **Example:** A room air conditioner regulating room temperature to a set value.

#### 2. **Page 7, Q.(39) (Handwritten Theory Questions List):** What is sensor? Explain the function of each part of a feedback control system with a suitable block diagram and example.

- **Sensor (Transducer):** A device that measures the physical output variable (e.g., temperature, speed, position) and converts it into an equivalent, usable signal (usually electrical) for feedback comparison.

- **Block Diagram of a Feedback Control System:**
  $$\text{Reference } R(s) \longrightarrow (+) \xrightarrow{E(s)} \boxed{\text{Controller}} \longrightarrow \boxed{\text{Actuator}} \longrightarrow \boxed{\text{Plant } G(s)} \longrightarrow C(s) \text{ (Output)}$$
  $$\hspace{1.8cm} \uparrow (-) \hspace{7.5cm} \downarrow$$
  $$\hspace{1.8cm} \longleftarrow\!\!\longleftarrow\!\!\longleftarrow\!\!\longleftarrow\!\!\longleftarrow \boxed{\text{Sensor } H(s)} \longleftarrow\!\!\longleftarrow\!\!\longleftarrow\!\!\longleftarrow$$

- **Function of Each Part:**
  1. **Reference Input ($R$):** Represents the desired value of the controlled variable.
  2. **Error Detector (Summing Junction):** Compares the reference input with the feedback signal to produce the actuating error $E(s) = R(s) - B(s)$.
  3. **Controller:** Determines the corrective action required based on the error signal.
  4. **Actuator:** Amplifies/converts the controller's low-power signal into a high-power physical action to drive the plant.
  5. **Plant (Process):** The physical system whose output is being controlled.
  6. **Sensor (Feedback Element):** Measures the actual output and feeds it back to the error detector.

- **Example (Home Heating System):**
  - *Reference:* Thermostat dial setting ($22^\circ\text{C}$).
  - *Sensor:* Thermistor/bimetallic strip measuring room temperature.
  - *Error Detector & Controller:* Thermostat compares set temperature vs. measured temperature and switches the furnace ON/OFF.
  - *Actuator & Plant:* Gas valve/burner & room air volume.

#### 3. **Page 8, Q.(51) (Handwritten Theory Questions List):** Basic elements of a control loop?

→ *Very similar to Q.2 above — see the "Function of Each Part" list in Q.2 (Reference Input, Error Detector, Controller, Actuator, Plant/Process, and Sensor/Feedback Element).*

#### 4. **Page 9, Row 1 (Question Analysis Table (Year 21)):** What is meant by automation? Explain the basic components of a feedback control system.

- **Automation:** The use of control systems, sensors, computers, and information technologies to operate equipment, industrial processes, or systems with minimal or zero human intervention.
- **Basic components of a feedback control system:** → *See Q.2 above.*

#### 5. **Page 31, Q.1(a) (RUET 2023 Odd Semester (SECTION-A)):** What is meant by control? What are the basic elements of a control system? *(Exact duplicate also on: Page 9, Row 5 (Question Analysis Table (Year 20)))*

- **Control:** The process of measuring, comparing, and adjusting the behavior of a system so that its output follows a desired reference value despite disturbances.
- **Basic elements of a control system:** → *See Q.2 above (for open-loop: Input, Controller/Actuator, Plant, Output; for closed-loop: add Error Detector and Sensor).*

#### 6. **Page 42, Q.1(a) (RUET 2017 Odd Semester (SECTION-A)):** Differentiate between modern control theory and conventional control theory. *(Exact duplicate also on: Page 7, Q.(38) (Handwritten Theory Questions List))*

| Feature | Conventional (Classical) Control Theory | Modern Control Theory |
| :--- | :--- | :--- |
| **Domain** | Frequency / Laplace domain ($s$-plane) | Time domain (state-space) |
| **Mathematical Model** | Transfer function (input–output) | First-order matrix differential equations ($\dot{x} = Ax + Bu$) |
| **System Type** | Primarily SISO, LTI systems | Handles MIMO, time-varying, and nonlinear systems |
| **Initial Conditions** | Assumed zero | Explicitly accounted for via initial state $x(0)$ |
| **Internal Behavior** | Ignores internal states (black-box) | Reveals internal state variables |
| **Design Tools** | Root locus, Bode, Nyquist, Routh-Hurwitz | Pole placement, LQR, Kalman filter, Lyapunov |

#### 7. **Page 42, Q.1(b) (RUET 2017 Odd Semester (SECTION-A)):** What is sensor? Explain the function of each parts of a feedback control system with a suitable block diagram and example.

→ *Very similar to Q.2 above — see answer to Q.2.*

#### 8. **Page 45, Q.1(a) (RUET 2016 Odd Semester (SECTION-A)):** What is meant by modern control theory?

**Modern control theory** is a time-domain approach to analyzing and designing control systems using **state-space representation** ($\dot{x} = Ax + Bu,\; y = Cx + Du$). Unlike classical control theory, it models internal system states, handles **multi-input multi-output (MIMO)**, nonlinear, and time-varying systems, and incorporates non-zero initial conditions and optimal control techniques.

#### 9. **Page 47, Q.1(a) (RUET 2015 3rd Year 5th Semester (SECTION-A)):** Define control. What are the basic elements of a control loop?

→ *Very similar to Q.5 above — see answers to Q.5 and Q.2.*

#### 10. **Page 52, Q.1(a) (RUET 2013 3rd Year 6th Semester (SECTION A)):** Write a technical note on classical versus modern control theory.

→ *Very similar to Q.6 above — see comparison table in Q.6.*

#### 11. **Page 52, Q.2(a) (RUET 2013 3rd Year 6th Semester (SECTION A)):** Define System, dynamic characteristic, transfer function, modeling of a system.

- **System:** A collection of interacting physical components or processes arranged to perform a specific function, producing outputs in response to inputs.
- **Dynamic Characteristic:** The time-dependent behavior of a system (how its output evolves over time, including transient response, settling time, oscillation, and stability) governed by energy-storage elements (mass, spring, $L$, $C$).
- **Transfer Function:** The ratio of the Laplace transform of the output $C(s)$ to the Laplace transform of the input $R(s)$, assuming **all initial conditions are zero**:
  $$G(s) = \frac{C(s)}{R(s)}\Bigg|_{\text{IC}=0}$$
- **Modeling of a System:** The process of deriving mathematical equations (differential equations, transfer functions, or state-space equations) that accurately describe the dynamic relationship between a system's inputs, internal states, and outputs.

#### 12. **Page 55, Q.1 (Class Test-01):** Explain the basic elements of control systems. Classify the control system for different categories.

- **Basic elements:** → *See Q.2 above.*
- **Classification of Control Systems:**
  1. **Based on Feedback:** Open-loop (no feedback) vs. Closed-loop (with feedback).
  2. **Based on Linearity:** Linear (obeys superposition) vs. Nonlinear.
  3. **Based on Time Variance:** Time-invariant (parameters constant) vs. Time-varying.
  4. **Based on Signal Type:** Continuous-time vs. Discrete-time (sampled-data / digital).
  5. **Based on Number of Inputs/Outputs:** SISO (Single-Input Single-Output) vs. MIMO (Multi-Input Multi-Output).
  6. **Based on Determinism:** Deterministic vs. Stochastic (random noise/inputs).

#### 13. **Page 56, Q.1 (CT-03/21-Series/B-Section):** Write down the necessity of modern control systems over conventional control systems.

Modern control systems became necessary because conventional (classical) control theory cannot effectively handle:
1. **MIMO systems:** Aerospace, robotics, and chemical plants have multiple coupled inputs and outputs.
2. **Nonlinear and time-varying dynamics:** Classical transfer functions only apply to LTI systems.
3. **Non-zero initial conditions:** Classical methods assume zero initial conditions.
4. **Optimal performance:** Modern control enables optimal control (minimizing fuel, energy, or time, e.g., LQR) and optimal estimation (Kalman filtering).
5. **Internal state observability:** Ensures internal variables do not blow up even if the output looks stable.

---

### **Classification of Dynamic Systems**

> [!abstract]- Core Concepts: Classification of Dynamic Systems
> - **Continuous-Time System:** Signals are defined at every instant of time $t \in \mathbb{R}$; modeled by differential equations and Laplace transforms ($s$-domain).
> - **Discrete-Time System:** Signals are defined only at discrete sampling instants $t = kT$; modeled by difference equations and $Z$-transforms ($z$-domain).
> - Other key classifications: Linear vs. Nonlinear, Time-Invariant vs. Time-Varying, Causal vs. Non-causal, SISO vs. MIMO.

#### 14. **Page 7, Q.(44) (Handwritten Theory Questions List):** What is continuous and discrete time systems?

- **Continuous-Time System:** A system in which all signals (inputs, states, and outputs) are continuous functions of time $t$ (defined for all $t$).
  - *Modeling:* Differential equations / Laplace transform ($s$-domain).
  - *Example:* Analog $RC$ filter, DC motor speed control.
- **Discrete-Time System:** A system in which one or more signals are defined only at discrete instants of time $t = kT$ (where $T$ is the sampling period and $k = 0, 1, 2, \dots$).
  - *Modeling:* Difference equations / $Z$-transform ($z$-domain).
  - *Example:* Microcontroller-based digital control system using ADC/DAC.

---

### **Open-Loop and Closed-Loop Control Systems**

> [!abstract]- Core Concepts: Open-Loop and Closed-Loop Control Systems
> - **Open-Loop System:** Output has **no effect** on the control action ($C(s) = G(s)R(s)$). Simple, cheap, inherently stable (if $G(s)$ is stable), but sensitive to disturbances and parameter changes.
> - **Closed-Loop (Feedback) System:** Output is measured and fed back to compare with input ($C(s) = \frac{G(s)}{1+G(s)H(s)}R(s)$). Accurate, rejects disturbances, reduces sensitivity, but more complex, costly, and can become unstable.
> - **Actuator:** The power-converting device that executes the controller's command on the plant.

#### 15. **Page 4, Q.(18) (Handwritten Theory Questions List):** What is actuator? What are the differences between open-loop and close-loop control system.

- **Actuator:** A device that converts a low-power control signal (electrical, pneumatic, or hydraulic) into a physical mechanical force, torque, or motion to drive the plant (e.g., DC motor, solenoid valve, hydraulic cylinder).
- **Differences between Open-Loop and Closed-Loop Control Systems:**

| Criteria | Open-Loop Control System | Closed-Loop Control System |
| :--- | :--- | :--- |
| **Feedback** | No feedback path | Has feedback path from output to input |
| **Accuracy** | Low; depends on calibration | High; errors are continuously corrected |
| **Disturbance Rejection** | Poor; cannot compensate for external loads | Good; automatically compensates for disturbances |
| **Sensitivity** | Highly sensitive to parameter variations | Low sensitivity to plant parameter changes |
| **Stability** | Generally stable (no feedback oscillation) | Can become unstable if gain/phase is improper |
| **Cost & Complexity** | Simple, inexpensive, easy to maintain | Complex, expensive (requires sensors & comparators) |
| **Bandwidth** | Narrower | Wider (faster response) |

#### 16. **Page 7, Q.(42) (Handwritten Theory Questions List):** Name 3 applications of feedback control system.

1. **Thermostatic temperature control** in air conditioners, refrigerators, and ovens.
2. **Cruise control** in automobiles (maintains constant vehicle speed despite road grade changes).
3. **Robotic arm position control** and CNC machine tool servo systems.

#### 17. **Page 8, Q.(50) (Handwritten Theory Questions List):** Give 3 reasons for using feedback control system and 1 reason for not using them.

- **3 Reasons for Using Feedback Control:**
  1. **Higher Accuracy:** Continuously minimizes steady-state error.
  2. **Disturbance Rejection:** Automatically compensates for external load disturbances and noise.
  3. **Reduced Sensitivity:** Makes system performance less sensitive to internal component aging or parameter variations.
- **1 Reason for Not Using Feedback Control:**
  - **Higher Cost, Complexity, and Instability Risk:** Requires expensive sensors and error-processing hardware, and improper loop gain can cause oscillations or instability (unnecessary when disturbances are negligible, e.g., a simple toaster).

#### 18. **Page 8, Q.(52) (Handwritten Theory Questions List):** Advantages of open-loop over closed-loop control?

1. **Simpler construction and design** (no feedback sensors or error detectors needed).
2. **Lower cost** and easier maintenance.
3. **Greater stability** (no risk of feedback-induced oscillation/instability).
4. **Convenient when output is difficult or expensive to measure** (e.g., washing machine cycles, traffic lights).

#### 19. **Page 31, Q.2(a) (RUET 2023 Odd Semester (SECTION-A)):** If a load is suddenly applied to an open-loop and closed-loop control system, what happens in stability? *(Exact duplicate also on: Page 9, Row 6 (Question Analysis Table (Year 20)))*

- **Open-Loop System:**
  - Since there is no feedback, the controller is unaware of the sudden load disturbance.
  - The output **permanently deviates** from the desired value (large steady-state error).
  - However, its **stability is unaffected** (it does not oscillate unless the plant itself is unstable).
- **Closed-Loop System:**
  - The sensor detects the output drop caused by the sudden load, generating an error signal.
  - The controller increases the actuating signal to **restore the output** back to the desired value.
  - During this correction, the system experiences a **transient oscillation**; if the loop gain is too high or phase margin is insufficient, the closed-loop system may **oscillate excessively or become unstable**.

#### 20. **Page 33, Q.1(a) (RUET 2022 Odd Semester (SECTION-A)):** Define open loop and close loop with their suitable example. If a load is suddenly applied to an open loop and closed loop control system, what happens in stability? *(Exact duplicate also on: Page 9, Row 7a (Question Analysis Table (Year 19, SECTION-A)))*

- **Open-Loop Control System:** A system where the control action is completely independent of the output (no feedback).
  - *Example:* Automatic toaster, washing machine timer, traffic light controller.
- **Closed-Loop Control System:** A system where the control action depends on the output via a feedback path that compares actual output with the desired input.
  - *Example:* Air conditioner with thermostat, cruise control, voltage regulator.
- **Effect of sudden load on stability:** → *See Q.19 above.*

#### 21. **Page 36, Q.1(d) (RUET 2021 Odd Semester (SECTION-A)):** What happens when a load is applied to an open-loop and closed-loop system? *(Exact duplicate also on: Page 9, Row 9 (d) (Question Analysis Table (Year 18)); Page 2, Q.(04) (Handwritten Theory Questions List))*

→ *Very similar to Q.19 above — see answer to Q.19.*

#### 22. **Page 38, Q.2(a) (RUET 2020 Odd Examination (SECTION-A)):** Functionally, what are the differences between open-loop and closed-loop control system? *(Exact duplicate also on: Page 9, Row 12 (a) (Question Analysis Table (Year 17)))*

→ *Very similar to Q.15 above — see comparison table in Q.15.*

#### 23. **Page 42, Q.1(d) (RUET 2017 Odd Semester (SECTION-A)):** Differentiate between open-loop and closed-loop control.

→ *Very similar to Q.15 above — see comparison table in Q.15.*

#### 24. **Page 44, Q.8(b) (RUET 2017 Odd Semester (Page 3)):** Name three applications of feedback control systems.

→ *Very similar to Q.16 above — see answer to Q.16.*

#### 25. **Page 45, Q.4(a) (RUET 2016 Odd Semester (SECTION-A)):** Write three reasons for using feedback control systems and at least one reason for not using them.

→ *Very similar to Q.17 above — see answer to Q.17.*

#### 26. **Page 47, Q.2(a) (RUET 2015 3rd Year 5th Semester (SECTION-A)):** What are the advantages of open-loop control over closed-loop control?

→ *Very similar to Q.18 above — see answer to Q.18.*

#### 27. **Page 50, Q.1(a) (RUET 2014 3rd Year 6th Semester (SECTION-A)):** Define open loop and close loop control system with suitable example.

→ *Very similar to Q.20 above — see the definitions and examples in Q.20.*

#### 28. **Page 50, Q.1(b) (RUET 2014 3rd Year 6th Semester (SECTION-A)):** List the major advantages and disadvantages of closed loop control system over open loop control system.

- **Advantages of Closed-Loop over Open-Loop:**
  1. High accuracy and low steady-state error.
  2. Strong disturbance and noise rejection.
  3. Reduced sensitivity to plant parameter variations.
  4. Faster transient response (wider bandwidth).
- **Disadvantages of Closed-Loop over Open-Loop:**
  1. Higher cost and hardware complexity (sensors, comparators).
  2. Risk of instability/oscillation if loop gain is too high.
  3. Reduction in overall forward gain by a factor of $(1 + G(s)H(s))$.

#### 29. **Page 55, Q.2 (Class Test-01):** Discuss the advantages and disadvantages of a closed-loop control system over an open-loop control system.

→ *Very similar to Q.28 above — see answer to Q.28.*

#### 30. **Page 55, Q.3 (Class Test-01):** What happens when a load applies to closed and open-loop control systems?

→ *Very similar to Q.19 above — see answer to Q.19.*

#### 31. **Page 56, Q.1 (CT-01 (20 Series, C-Section)):** Define open loop and closed loop control system with a suitable example.

→ *Very similar to Q.20 above — see the definitions and examples in Q.20.*

#### 32. **Page 56, Q.2 (CT-01 (20 Series, C-Section)):** Write down some advantages of closed loop control system over open loop control system.

→ *Very similar to Q.28 above — see Advantages list in Q.28.*

#### 33. **Page 56, Q.3 (CT-01 (20 Series, C-Section)):** What happens when a sudden load is applied to closed and open loop control system?

→ *Very similar to Q.19 above — see answer to Q.19.*

---

### **Effects of Feedback on Overall Gain, Stability, and External Disturbance or Noise**

> [!abstract]- Core Concepts: Effects of Feedback on Gain, Sensitivity, Stability & Noise
> - **Overall Gain:** Negative feedback reduces forward gain by $(1 + G(s)H(s))$:
>   $$T(s) = \frac{C(s)}{R(s)} = \frac{G(s)}{1 + G(s)H(s)}$$
> - **Sensitivity to Parameter Variations:**
>   $$S_G^T = \frac{\partial T / T}{\partial G / G} = \frac{1}{1 + G(s)H(s)}$$
>   Large loop gain $|G(s)H(s)| \gg 1$ makes $T(s) \approx 1/H(s)$, insensitive to plant $G(s)$ changes.
> - **Time Constant Reduction:** For a first-order plant $G(s) = \frac{K}{\tau s + 1}$ with unity feedback, closed-loop time constant becomes $\tau_{cl} = \frac{\tau}{1 + K}$ (faster response).
> - **Disturbance Rejection:** Output due to disturbance $D(s)$ injected between $G_1(s)$ and $G_2(s)$:
>   $$C_D(s) = \frac{G_2(s)}{1 + G_1(s)G_2(s)H(s)} D(s) \xrightarrow{|G_1 H| \gg 1} \approx \frac{1}{G_1(s)H(s)} D(s)$$
> - **Stability:** Closed-loop poles are roots of $1 + G(s)H(s) = 0$. Excessive gain or phase lag can push poles into the Right-Half Plane (RHP), causing instability.

#### 34. **Page 4, Q.(17) (Handwritten Theory Questions List):** "Stability is a major concern in closed-loop control system"—Explain it.

In a **closed-loop control system**, the output is continuously fed back to the input through $H(s)$. The closed-loop transfer function is:
$$T(s) = \frac{G(s)}{1 + G(s)H(s)}$$
- The system's stability depends on the roots of the characteristic equation **$1 + G(s)H(s) = 0$**.
- If the loop gain $G(s)H(s)$ approaches $-1$ (i.e., magnitude $= 1$ and phase shift $= -180^\circ$), the denominator becomes zero, causing **sustained oscillations or unbounded output**.
- While open-loop systems with stable components cannot go unstable, closed-loop feedback can amplify phase lags at high frequencies and push poles into the Right-Half $s$-Plane (RHP). Therefore, careful stability analysis and compensation are mandatory in closed-loop design.

#### 35. **Page 10, Row 1 (a) (clipped bottom) (Question Analysis Table (Year 15)):** What is the effect of feedback on time constant of a control system? [Partially clipped in table scan]

Negative feedback **reduces the time constant** of a control system, making the transient response faster.
- Consider an open-loop first-order system: $G(s) = \frac{K}{\tau s + 1}$, which has time constant $\tau$.
- With unity negative feedback ($H(s) = 1$):
  $$T(s) = \frac{G(s)}{1 + G(s)H(s)} = \frac{\frac{K}{\tau s + 1}}{1 + \frac{K}{\tau s + 1}} = \frac{K}{\tau s + 1 + K}$$
  Dividing numerator and denominator by $(1 + K)$:
  $$T(s) = \frac{K/(1+K)}{\left(\frac{\tau}{1+K}\right)s + 1}$$
- The closed-loop time constant is **$\tau_{cl} = \frac{\tau}{1+K} < \tau$**, meaning the system responds $(1+K)$ times faster.

#### 36. **Page 11, Row 1 (Question Analysis Table (Year 21)):** Show mathematically how a feedback control system attenuates disturbances compared to an open-loop system.

Let a disturbance $D(s)$ enter after a pre-amplifier/controller $G_1(s)$ and before the plant $G_2(s)$:

1. **Open-Loop System** (no feedback, forward gain $G_1 G_2$):
   $$C_{\text{OL}}(s) = G_2(s)\big[G_1(s)R(s) + D(s)\big] = G_1(s)G_2(s)R(s) + G_2(s)D(s)$$
   For $R(s) = 0$, $C_D^{\text{OL}}(s) = G_2(s)D(s)$ — the disturbance passes directly through $G_2(s)$ unattenuated.

2. **Closed-Loop System** (negative feedback $H(s)$):
   - Error signal: $E(s) = R(s) - H(s)C_{\text{CL}}(s)$.
   - Output equation:
     $$C_{\text{CL}}(s) = G_2(s)\big[G_1(s)E(s) + D(s)\big] = G_2(s)\Big[G_1(s)\big(R(s) - H(s)C_{\text{CL}}(s)\big) + D(s)\Big]$$
   - Collecting $C_{\text{CL}}(s)$ terms on the left:
     $$C_{\text{CL}}(s)\big[1 + G_1(s)G_2(s)H(s)\big] = G_1(s)G_2(s)R(s) + G_2(s)D(s)$$
     $$C_{\text{CL}}(s) = \frac{G_1(s)G_2(s)}{1 + G_1(s)G_2(s)H(s)}R(s) + \frac{G_2(s)}{1 + G_1(s)G_2(s)H(s)}D(s)$$
   - The output due to disturbance alone ($R(s)=0$) is:
     $$C_D^{\text{CL}}(s) = \frac{G_2(s)}{1 + G_1(s)G_2(s)H(s)}D(s)$$

- **Comparison:** Feedback reduces the disturbance effect by a factor of **$1 + G_1(s)G_2(s)H(s)$**. If $|G_1(s)G_2(s)H(s)| \gg 1$ and $|G_1(s)H(s)| \gg 1$, then $C_D^{\text{CL}}(s) \approx \frac{1}{G_1(s)H(s)}D(s) \to 0$.

#### 37. **Page 11, Row 2 (Question Analysis Table (Year 21)):** Stability is major concern in the design of a closed-loop control system. Justify this statement.

→ *Very similar to Q.34 above — see answer to Q.34.*

#### 38. **Page 31, Q.1(b) (RUET 2023 Odd Semester (SECTION-A)):** "Closed-loop control system is better than open-loop control system for noise reduction"-Justify. *(Exact duplicate also on: Page 11, Row 3 (Question Analysis Table (Year 20)))*

→ *Very similar to Q.36 above — see the mathematical proof in Q.36 showing that internal disturbance/noise is attenuated by $(1 + G_1 G_2 H)$ in a closed-loop system compared to an open-loop system. (Note: sensor noise in the feedback path $H(s)$ is not attenuated in the same way, so low-noise sensors are required.)*

#### 39. **Page 36, Q.1(a) (RUET 2021 Odd Semester (SECTION-A)):** "Feedback improves disturbance rejection"- Prove it mathematically. *(Exact duplicate also on: Page 57, Q1 (CT#01 on EEE 3105); Page 12, Row 2 (a) (Question Analysis Table (Year 18)); Page 2, Q.(01) (Handwritten Theory Questions List))*

→ *Very similar to Q.36 above — see mathematical proof in Q.36.*

#### 40. **Page 38, Q.1(a) (RUET 2020 Odd Examination (SECTION-A)):** "Stability is a major concern in closed-loop control system". -Explain it. *(Exact duplicate also on: Page 12, Row 5 (a) (Question Analysis Table (Year 17)))*

→ *Very similar to Q.34 above — see answer to Q.34.*

#### 41. **Page 40, Q.1(a) (RUET 2018 Odd Semester (SECTION-A)):** "Stability is a major problem in closed-loop control system design" - Explain this statement. *(Exact duplicate also on: Page 12, Row 8 (a) (Question Analysis Table (Year 15, SECTION-A)))*

→ *Very similar to Q.34 above — see answer to Q.34.*

#### 42. **Page 47, Q.1(b) (RUET 2015 3rd Year 5th Semester (SECTION-A)):** "Closed loop control system is better than open loop control system for noise reduction"- Justify.

→ *Very similar to Q.36 and Q.38 above — see mathematical proof in Q.36.*

#### 43. **Page 52, Q.1(b) (RUET 2013 3rd Year 6th Semester (SECTION A)):** "Feedback can improve stability or be harmful to stability if it is not applied properly"- Justify the statement.

- **How Feedback Improves Stability:**
  - An open-loop unstable plant (e.g., pole at $s = +a$) can be stabilized using negative feedback.
  - For example, if $G(s) = \frac{1}{s - a}$ and $H(s) = K$ (negative feedback), the closed-loop transfer function is:
    $$T(s) = \frac{G(s)}{1 + G(s)H(s)} = \frac{\frac{1}{s-a}}{1 + \frac{K}{s-a}} = \frac{1}{s - a + K}$$
    Setting the characteristic equation $s - a + K = 0$ gives the pole at $s = -(K - a)$. Choosing $K > a$ moves the pole to the LHP ($s < 0$), making the system **stable**.
- **How Feedback Harms Stability:**
  - If negative feedback gain $K$ is made too large in a higher-order system, or if positive feedback/excessive phase lag occurs, the roots of $1 + G(s)H(s) = 0$ can cross into the **Right-Half Plane (RHP)**, turning a stable open-loop system into an **unstable** closed-loop system.

#### 44. **Page 52, Q.1(c) (RUET 2013 3rd Year 6th Semester (SECTION A)):** For the following block diagram, express $C(s)$ in terms of $G_1(s)$, $G_2(s)$, $H(s)$, $D(s)$, $R(s)$ and discuss the effect of disturbance $D(s)$ if $|G_1(s)H(s)| >> 1$ and $|G_1(s)G_2(s)H(s)| >> 1$. **[figure Involved]**

![[attachments/fig_p52_q_1_c.png]]

1. **Expression for $C(s)$ (using Superposition):**
   - Setting $D(s) = 0$:
     $$C_R(s) = G_1(s)G_2(s)\big[R(s) - H(s)C_R(s)\big] \implies C_R(s)\big[1 + G_1(s)G_2(s)H(s)\big] = G_1(s)G_2(s)R(s)$$
     $$C_R(s) = \frac{G_1(s)G_2(s)}{1 + G_1(s)G_2(s)H(s)} R(s)$$
   - Setting $R(s) = 0$ (negative feedback gives $-H(s)C_D(s)$ into $G_1(s)$):
     $$C_D(s) = G_2(s)\big[D(s) - G_1(s)H(s)C_D(s)\big] \implies C_D(s)\big[1 + G_1(s)G_2(s)H(s)\big] = G_2(s)D(s)$$
     $$C_D(s) = \frac{G_2(s)}{1 + G_1(s)G_2(s)H(s)} D(s)$$
   - **Total Output** ($C(s) = C_R(s) + C_D(s)$):
     $$C(s) = \frac{G_1(s)G_2(s)}{1 + G_1(s)G_2(s)H(s)} R(s) + \frac{G_2(s)}{1 + G_1(s)G_2(s)H(s)} D(s)$$

2. **Effect of Disturbance when $|G_1(s)H(s)| \gg 1$ and $|G_1(s)G_2(s)H(s)| \gg 1$:**
   - Since $|G_1(s)G_2(s)H(s)| \gg 1$, $1 + G_1(s)G_2(s)H(s) \approx G_1(s)G_2(s)H(s)$:
     $$C_D(s) \approx \frac{G_2(s)}{G_1(s)G_2(s)H(s)} D(s) = \frac{1}{G_1(s)H(s)} D(s)$$
   - Because $|G_1(s)H(s)| \gg 1$, the disturbance contribution **$C_D(s) \to 0$** (effectively rejected), while $C_R(s) \approx \frac{1}{H(s)} R(s)$.

#### 45. **Page 60, Q1 (CT#01 on EEE 3105 (Section: B (21 Series))):** Mathematically analyze how feedback improves disturbance rejection in a dynamic system. *(Exact duplicate also on: Page 65, Q1 (CT#01 on EEE 3105 (Section: B, 21 Series)))*

→ *Very similar to Q.36 above — see mathematical analysis in Q.36.*

#### 46. **Page 63, Q1 (CT#01 on EEE 3105 (Section: A, 21 Series)):** Mathematically prove that the feedback system compensates internal parametric variations in the dynamic system.

Consider a closed-loop system with forward plant $G(s)$ and feedback $H(s)$:
$$T(s) = \frac{C(s)}{R(s)} = \frac{G(s)}{1 + G(s)H(s)}$$

Differentiating $T$ with respect to $G$:
$$\frac{\partial T}{\partial G} = \frac{(1 + GH)\cdot 1 - G \cdot H}{(1 + GH)^2} = \frac{1}{(1 + GH)^2}$$

The **sensitivity** of $T$ to variations in $G$ is defined as the ratio of percentage change in $T$ to percentage change in $G$:
$$S_G^T = \frac{\partial T / T}{\partial G / G} = \frac{G}{T}\frac{\partial T}{\partial G} = \frac{G}{\frac{G}{1+GH}} \cdot \frac{1}{(1+GH)^2} = \frac{1}{1 + G(s)H(s)}$$

- **Open-Loop System ($H = 0$):** $S_G^T = 1$, meaning a $10\%$ change in $G$ causes a $10\%$ change in $T$.
- **Closed-Loop System:** $S_G^T = \frac{1}{1 + G(s)H(s)}$. If the loop gain $|G(s)H(s)| \gg 1$, then $S_G^T \ll 1$, proving that negative feedback **strongly compensates for internal parametric variations** in $G(s)$.
