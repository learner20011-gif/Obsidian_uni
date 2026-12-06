# EEE 3109 — Optimization, Clustering and EEE Applications (QnA)

**Syllabus:** Introduction to numerical optimization, Clustering and pattern recognition. Application of the numerical techniques in solving Electrical and Electronic Engineering problems.

> **Questions:** [[Q Optimization, Clustering and EEE Applications]]

---

### **Numerical Optimization**

> [!abstract]- Core Concepts: Numerical Optimization
> - **Goal:** Find $\mathbf{x}^*$ that minimizes or maximizes an objective function $f(\mathbf{x})$ subject to equality/inequality constraints.
> - **1D Unconstrained Methods:** Golden-section search (bracketing), Parabolic interpolation, Newton's method ($x_{k+1} = x_k - \frac{f'(x_k)}{f''(x_k)}$).
> - **Multidimensional Methods:** Steepest descent ($\mathbf{x}_{k+1} = \mathbf{x}_k - \alpha\nabla f$), Newton's method, Conjugate gradient.
> - **Linear Programming (LP):** Optimizing a linear objective over linear constraints (Simplex method).

_No questions found for this subtopic in the provided PYQ PDF._

---

### **Clustering & Pattern Recognition**

> [!abstract]- Core Concepts: Clustering & Pattern Recognition
> - **Clustering (Unsupervised):** Grouping unlabeled data into clusters by maximizing intra-cluster similarity and inter-cluster separation.
>   - **K-Means:** Iteratively assigns points to the nearest centroid and updates centroids $\mu_k = \frac{1}{|C_k|}\sum_{\mathbf{x}\in C_k}\mathbf{x}$.
>   - **Hierarchical Clustering:** Builds a dendrogram (agglomerative bottom-up or divisive top-down).
> - **Pattern Recognition (Supervised):** Classifying feature vectors into known classes (e.g., $k$-Nearest Neighbors, Linear Discriminant Analysis, Neural Networks).

_No questions found for this subtopic in the provided PYQ PDF._

---

### **Applications of Numerical Techniques in Electrical & Electronic Engineering**

> [!abstract]- Core Concepts: Applications of Numerical Techniques in Electrical & Electronic Engineering
> - **Fundamental Modeling Laws:** **KVL** ($\sum v = 0$), **KCL** ($\sum i = 0$), **Ohm's Law** ($v = iR$), **Faraday's Law** ($v_L = L\frac{di}{dt}$), **Capacitor Law** ($i_C = C\frac{dv}{dt}$), and **Newton's 2nd Law** ($J\frac{d\omega}{dt} = T_e - T_L - D\omega$).
> - **DC Generator Modeling:**
>   - Field: $e_f = R_f i_f + L_f \frac{di_f}{dt}$
>   - Induced EMF: $e_g = K_f i_f$ (or nonlinear magnetization curve $e_g = f(i_f)$)
>   - Armature: $e_g = v_t + i_a R_a + L_a \frac{di_a}{dt}$
> - **DC Motor Modeling:**
>   - Armature: $V_a = i_a R_a + L_a \frac{di_a}{dt} + K_m \omega_r$
>   - Mechanical: $J\frac{d\omega_r}{dt} = K_m i_a - T_L - D\omega_r$, with **mechanical time constant** $\tau_m = \frac{J R_a}{K_m^2}$.

#### 1. **(p. 8, (50) — Theory Questions EEE 3109)** Name at least 3 electrical engineering problems from where we can get integral equation.

1. **Capacitor Voltage from Current:** $v_c(t) = v_c(0) + \frac{1}{C}\int_0^t i(t)\,dt$
2. **Inductor Flux / Current from Voltage:** $i_L(t) = i_L(0) + \frac{1}{L}\int_0^t v_L(t)\,dt$
3. **RMS Value & Average Power of Periodic Waveforms:** $V_{\text{rms}} = \sqrt{\frac{1}{T}\int_0^T v^2(t)\,dt}$, $E = \int_0^T v(t)i(t)\,dt$
4. **Total Charge on a Surface/Line:** $Q = \iint_S \rho_s(x,y)\,dx\,dy$ (or Antenna Pocklington/Hallen integral equations).

#### 2. **(p. 29, Q. 5(a) — 2022 Odd Semester (EEE 3109))** Name four Lab experiments that you have done in previous EEE courses where curve fitting would be really helpful. Also explain those experiments with synthetic data to explain the effectiveness of curve fitting.

1. **Diode $I\text{–}V$ Characteristic (Electronics Lab):**
   - *Synthetic data:* $V = [0.5, 0.6, 0.65, 0.7, 0.75]\text{ V}$, $I = [0.2, 1.5, 4.1, 11.2, 30.5]\text{ mA}$.
   - *Curve fitting:* Exponential fit $I = I_s e^{V/nV_T}$ (via linear regression on $\ln I$ vs $V$) extracts ideality factor $n$ and saturation current $I_s$ despite measurement noise.
2. **BJT Output Characteristics / Transconductance (Electronics Lab):**
   - *Synthetic data:* $V_{BE} = [0.60, 0.65, 0.70, 0.75]\text{ V}$, $I_C = [0.5, 2.0, 7.5, 28.0]\text{ mA}$.
   - *Curve fitting:* Polynomial/exponential regression smooths noise and allows accurate numerical differentiation ($g_m = dI_C/dV_{BE}$).
3. **DC Generator Open-Circuit Magnetization Curve (Machines Lab):**
   - *Synthetic data:* $I_f = [0.2, 0.4, 0.6, 0.8, 1.0]\text{ A}$, $E_g = [45, 85, 115, 132, 140]\text{ V}$.
   - *Curve fitting:* A nonlinear rational/polynomial fit models magnetic saturation so $E_g(I_f)$ can be used in transient ODE simulations.
4. **RC/RL Transient Charging Curve (Circuits Lab):**
   - *Synthetic data:* $t = [0, 1, 2, 3, 4]\text{ ms}$, $v_c = [0, 3.9, 6.3, 7.8, 8.6]\text{ V}$ (for $10\text{ V}$ step).
   - *Curve fitting:* Fitting $\ln(10 - v_c) = \ln 10 - t/\tau$ yields the exact time constant $\tau = RC$ from noisy oscilloscope samples.

#### 3. **(p. 31, (c) — 2020 Odd Semester (EEE 3109))** Name three electrical engineering problems that provide the integral equation.

→ *Exact duplicate of Q.1 above — see answer to Q.1.*

#### 4. **(p. 38, Q. 6(a) — 2016 Odd Semester (EEE 3109))** Name at least three electrical engineering problems from where we can get integral equation.

→ *Exact duplicate of Q.1 above — see answer to Q.1.*

#### 5. **(p. 52, (b) — 2003 Semester Exam (EEE-251C))** **[figure Involved]** Consider the following separately excited DC generator. Write down the modeling equations of this generator. Simulate the generator and show the following characteristic through a computer program: (i) No load magnetization curve (ii) Load characteristics.

![[attachments/fig_p52_b.png]]

- **From circuit:** $e_f = 3\text{ V}$, $R_f = 2\ \Omega$, $L_f = 5\text{ H}$, $K_f = 115\text{ V/A}$, $R_a = 0.5\ \Omega$, $L_a = 3\text{ H}$.
- **Modeling Equations:**
  1. Field circuit: $\frac{di_f}{dt} = \frac{e_f - R_f i_f}{L_f} = \frac{3 - 2i_f}{5}$
  2. Generated EMF: $e_g = K_f i_f = 115 i_f$ (or saturated $e_g = \frac{a i_f}{1 + b i_f}$)
  3. Armature circuit (with resistive load $R_L$): $\frac{di_a}{dt} = \frac{e_g - (R_a + R_L)i_a}{L_a}$, terminal voltage $v_t = i_a R_L$.
- **Python Simulation Program (RK4 / Euler):**
```python
def sim_dc_gen(e_f=3.0, R_L=10.0, h=0.05, t_end=15.0):
    i_f, i_a, t = 0.0, 0.0, 0.0
    Rf, Lf, Kf, Ra, La = 2.0, 5.0, 115.0, 0.5, 3.0
    # (i) No-load magnetization: vary e_f or plot e_g vs i_f
    # (ii) Transient & load characteristic: v_t vs i_a
    while t < t_end:
        e_g = Kf * i_f
        di_f = (e_f - Rf * i_f) / Lf
        di_a = (e_g - (Ra + R_L) * i_a) / La
        i_f += h * di_f
        i_a += h * di_a
        t += h
    return i_f, Kf * i_f, i_a, i_a * R_L
```

#### 6. **(p. 55, (b) — 2002 Semester Exam (EEE251C, 2000 Series))** What fundamental laws are involved in modeling an Electrical system. Explain.

1. **Kirchhoff's Voltage Law (KVL):** Algebraic sum of voltages around any closed loop is zero ($\sum v_k = 0$), forming loop/mesh differential equations.
2. **Kirchhoff's Current Law (KCL):** Algebraic sum of currents at any node is zero ($\sum i_k = 0$), forming nodal equations.
3. **Elemental Laws:**
   - **Ohm's Law:** $v = iR$ (energy dissipation in resistors)
   - **Faraday's Law:** $v_L = L\frac{di}{dt}$ (magnetic energy storage in inductors)
   - **Capacitor Law:** $i_C = C\frac{dv}{dt}$ (electric energy storage in capacitors)
4. **Electromechanical Laws (for machines):** Lorentz force / Torque $T_e = K_m i_a$ and Newton's 2nd law for rotation $J\frac{d\omega}{dt} = T_e - T_L - D\omega$.

#### 7. **(p. 55, (c) — 2002 Semester Exam (EEE251C, 2000 Series))** Write the differential equations that characterize the performance of an inductively loaded separately excited DC generator. Enumerate the steps of solving these equations numerically. Write a generalized computer program to implement these steps.

- **Differential Equations (Load $R_L + L_L$):**
  $$\frac{di_f}{dt} = \frac{v_f - R_f i_f}{L_f}, \qquad \frac{di_a}{dt} = \frac{K_f i_f - (R_a + R_L)i_a}{L_a + L_L}$$
- **Steps to Solve Numerically:**
  1. Set initial conditions $i_f(0) = 0, i_a(0) = 0$, step size $h$, and parameters.
  2. At each time step $t_n$, compute $k_1, k_2, k_3, k_4$ for both $i_f$ and $i_a$ using RK4.
  3. Update $i_f, i_a$, compute terminal voltage $v_t = R_L i_a + L_L\frac{di_a}{dt}$, and repeat until $t_{\text{end}}$.
- **Generalized Python Program:**
```python
def sim_inductive_gen(vf, Rf, Lf, Kf, Ra, La, RL, LL, h=0.01, t_end=10.0):
    i_f, i_a, t = 0.0, 0.0, 0.0
    def f(inf, ina):
        return (vf - Rf*inf)/Lf, (Kf*inf - (Ra + RL)*ina)/(La + LL)
    while t < t_end:
        k1 = f(i_f, i_a)
        k2 = f(i_f + h/2*k1[0], i_a + h/2*k1[1])
        k3 = f(i_f + h/2*k2[0], i_a + h/2*k2[1])
        k4 = f(i_f + h*k3[0], i_a + h*k3[1])
        i_f += (h/6)*(k1[0] + 2*k2[0] + 2*k3[0] + k4[0])
        i_a += (h/6)*(k1[1] + 2*k2[1] + 2*k3[1] + k4[1])
        t += h
    return i_f, i_a
```

#### 8. **(p. 57, (b) — 2001 Regular Exam (EEE-251C))** Simulate a separately excited dc generator and show the following performance by writing appropriate computer program(s): (i) No load characteristics (ii) Armature voltage has attained steady state value in part (i). Now the armature is suddenly connected to a load R-L. Plot armature current and armature terminal voltage as functions of time.

- **(i) No-load:** Solve $\frac{di_f}{dt} = \frac{v_f - R_f i_f}{L_f}$ until steady state $i_{f,\text{ss}} = v_f/R_f$ ($E_g = K_f i_{f,\text{ss}}$).
- **(ii) Sudden R-L load connection:** With $i_a(0) = 0$ and constant $E_g$, solve $\frac{di_a}{dt} = \frac{E_g - (R_a + R_L)i_a}{L_a + L_L}$, and compute $v_t(t) = E_g - i_a R_a - L_a\frac{di_a}{dt}$.
```python
def sim_two_stage(vf=10, Rf=2, Lf=1, Kf=50, Ra=0.5, La=0.2, RL=10, LL=0.5, h=0.01):
    # Stage (i): No-load field build-up
    i_f = 0.0
    for _ in range(500): i_f += h * (vf - Rf*i_f)/Lf
    Eg = Kf * i_f
    # Stage (ii): Sudden R-L load
    i_a, t = 0.0, 0.0
    history = []
    for _ in range(500):
        di_a = (Eg - (Ra + RL)*i_a) / (La + LL)
        vt = Eg - i_a*Ra - La*di_a
        history.append((t, i_a, vt))
        i_a += h * di_a
        t += h
    return history
```

#### 9. **(p. 57, (b) — 2001 Regular Exam (EEE-251C))** A $220$-V, separately excited dc motor has the following data: $r_a = 0.2\ \Omega$, $L_a = 0.009\text{ H}$, $r_f = 110\ \Omega$. Motor constant $K_m = M_d I_f = 2\text{ N.m/armature amp}$. Friction and windage constant $= 0$. Load torque $T_L = 0$ and the motor is at rest. With constant field current the armature voltage is suddenly applied to the armature. Using numerical techniques, find $\omega_r(t)$ and hence find the steady state value $(\omega)_{ss}$.

- **State Equations** (assuming a standard rotor inertia $J = 0.05\text{ kg}\cdot\text{m}^2$, since $J$ is not stated):
  $$\frac{di_a}{dt} = \frac{220 - 0.2i_a - 2\omega_r}{0.009}, \qquad \frac{d\omega_r}{dt} = \frac{2i_a}{J} = 40i_a$$
  with $i_a(0) = 0$, $\omega_r(0) = 0$.
- **Numerical Step (Euler / RK4 with $h = 0.001\text{ s}$):**
  - At $t = 0$: $\frac{di_a}{dt}\big|_0 = \frac{220}{0.009} = 24,444.4\text{ A/s}$, $\frac{d\omega_r}{dt}\big|_0 = 0 \implies i_a(0.001) \approx 24.44\text{ A}$, $\omega_r(0.001) \approx 0$; at $t = 0.002\text{ s}$: $\omega_r(0.002) \approx 0 + 0.001(40 \times 24.44) = 0.978\text{ rad/s}$, iterating until $\frac{d\omega_r}{dt} \to 0$.
- **Steady-State Speed ($\frac{d\omega_r}{dt} = 0 \implies i_a = 0$ since $T_L = 0, D = 0$, and $\frac{di_a}{dt} = 0$):**
  $$V_a = i_a r_a + K_m \omega_{\text{ss}} \implies 220 = 0 + 2\omega_{\text{ss}} \implies \omega_{\text{ss}} = \frac{220}{2} = \mathbf{110\text{ rad/s}} \quad (\approx \mathbf{1050.4\text{ RPM}})$$

#### 10. **(p. 57, Q. 6(a) — 2001 Regular Exam (EEE-251C))** What do you mean by mechanical time constant of motor?

- **Definition:** The **mechanical time constant** ($\tau_m$) of a DC motor is the time required for the rotor speed $\omega_r(t)$ to reach **$63.2\%$ ($1 - e^{-1}$)** of its final steady-state value after a step change in armature voltage (assuming negligible armature inductance $L_a \approx 0$ and zero friction):
  $$\tau_m = \frac{J R_a}{K_m^2}$$
  where $J$ is rotor moment of inertia, $R_a$ is armature resistance, and $K_m$ is the torque/back-EMF constant.

#### 11. **(p. 59, (b) — 2000 Regular Exam (EEE-251C, 98 Series))** Model a dc shunt generator and plot the no load magnetization curve by using a suitable computer program.

- **Modeling Equations (No-load self-excitation):**
  - Field loop: $e_g(i_f) = i_f R_f + L_f \frac{di_f}{dt}$
  - Nonlinear magnetization curve (Frohlich's equation): $e_g(i_f) = \frac{a i_f}{b + i_f} + e_{\text{res}}$ (where $e_{\text{res}}$ is residual magnetism).
- **Python Program:**
```python
import numpy as np
# Frohlich magnetization model: eg = a*if/(b + if)
a, b = 150.0, 0.5
i_f = np.linspace(0, 3.0, 50)
e_g = (a * i_f) / (b + i_f) + 2.0  # +2V residual EMF
# Plot i_f vs e_g for no-load magnetization curve
```

#### 12. **(p. 59, Q. 6 — 2000 Regular Exam (EEE-251C, 98 Series))** A $230\text{ V}$ separately excited dc motor is driving a constant load torque with the following data: $r_a = 0.4\ \Omega,\ L_a = 0.01\text{ H},\ r_f = 115\ \Omega$. Motor torque constant $K_m = M_d I_f = 2\text{ N-m/armature ampere}$, Friction and windage constant $D = 0$. The armature current is $50\text{ A}$, with rated voltage across the armature and field. Determine: (i) the magnitude of constant load torque. (ii) If the load torque is suddenly increased by $10\%$, write a computer program to simulate the above change & hence plot speed of the motor with respect to time.

- **(i) Constant Load Torque (steady state, $\frac{d\omega}{dt} = 0 \implies T_e = T_L$):**
  $$T_L = T_e = K_m I_a = 2 \times 50 = \mathbf{100\text{ N}\cdot\text{m}}$$
  Initial steady-state speed (from $V_a = I_a r_a + K_m \omega_0$):
  $$\omega_0 = \frac{V_a - I_a r_a}{K_m} = \frac{230 - 50(0.4)}{2} = \frac{210}{2} = \mathbf{105\text{ rad/s}}$$
- **(ii) $10\%$ Load Torque Increase ($T_L' = 1.10 \times 100 = 110\text{ N}\cdot\text{m}$):**
  - New steady state: $I_{a,\text{ss}} = \frac{T_L'}{K_m} = \frac{110}{2} = 55\text{ A}$, $\quad \omega_{\text{ss}} = \frac{230 - 55(0.4)}{2} = \frac{208}{2} = \mathbf{104\text{ rad/s}}$.
```python
def sim_motor_load_step(J=0.5, h=0.001, t_end=2.0):
    ia, w, t = 50.0, 105.0, 0.0
    Va, ra, La, Km, TL = 230.0, 0.4, 0.01, 2.0, 110.0
    ts, ws = [], []
    while t <= t_end:
        ts.append(t); ws.append(w)
        dia = (Va - ra * ia - Km * w) / La
        dw  = (Km * ia - TL) / J
        ia += h * dia; w += h * dw; t += h
    return ts, ws
```

#### 13. **(p. 61, (b) — 1999 Semester Exam (EEE-251C, 97 Series))** Write down the modeling equations of a DC generator. Simulate the generator and show the following performances through a computer program: (i) No load magnetization characteristic (ii) Load characteristic.

→ *Very similar to Q.5 above — see modeling equations and program in Q.5.*

#### 14. **(p. 62, Q. 8 — 1999 Semester Exam (EEE-251C, 97 Series))** Simulate any TWO of the following: (a) a table fan (b) an incandescent Lamp (c) a three phase induction motor (d) an electric heater. Show the expected computer simulation results.

- **(b) Incandescent Lamp (Thermal-Electrical Model):**
  - Resistance varies with filament temperature $T$: $R(T) = R_0\big[1 + \alpha(T - T_a)\big]$.
  - Power balance: $C_{\text{th}}\frac{dT}{dt} = \frac{V^2}{R(T)} - k(T - T_a) - \sigma\varepsilon A(T^4 - T_a^4)$.
  - *Expected result:* High initial **inrush current** ($I_0 = V/R_0$) that decays exponentially to steady-state rated current within $\sim 0.1\text{ s}$ as filament heats up and $R(T)$ rises.
- **(d) Electric Heater (First-Order Thermal Model):**
  - $C_{\text{th}}\frac{dT}{dt} = P_{\text{in}} - \frac{T - T_a}{R_{\text{th}}}$, where $P_{\text{in}} = \frac{V^2}{R}$.
  - *Expected result:* Temperature $T(t) = T_a + P_{\text{in}}R_{\text{th}}\big(1 - e^{-t/(R_{\text{th}}C_{\text{th}})}\big)$ rises exponentially and saturates at steady-state $T_{\text{ss}} = T_a + P_{\text{in}}R_{\text{th}}$.
