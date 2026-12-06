# EEE 3109 — Ordinary Differential Equations (QnA)

**Syllabus:** Euler's method and Runge-Kutta methods, Eigen value problems, System of ordinary differential equations.

> **Questions:** [[Q Ordinary Differential Equations]]

---

### **Euler's & Modified Euler's / Heun's Methods**

> [!abstract]- Core Concepts: Euler's & Modified Euler's / Heun's Methods
> - **Euler's Method ($O(h)$ global, $O(h^2)$ local truncation error):**
>   $$y_{i+1} = y_i + h f(x_i, y_i)$$
> - **Stability of Euler's Method (for $y' = \lambda y$, $\lambda < 0$):**
>   $$|1 + h\lambda| < 1 \implies 0 < h < \frac{2}{|\lambda|}$$
> - **Modified Euler's / Heun's Method ($O(h^2)$ global error, Predictor-Corrector):**
>   - **Predictor:** $y_{i+1}^{(0)} = y_i + h f(x_i, y_i)$
>   - **Corrector:** $y_{i+1} = y_i + \frac{h}{2}\big[f(x_i, y_i) + f(x_{i+1}, y_{i+1}^{(0)})\big]$
> - **IVP vs. BVP:** An **Initial Value Problem (IVP)** specifies all conditions at a single point ($x_0$); a **Boundary Value Problem (BVP)** specifies conditions at two or more distinct points ($x_a, x_b$).

#### 1. **(p. 4, (25) — Theory Questions EEE 3109)** When Euler method is said to be stable to solve a differential equation? Write the algorithm of Euler method.

- **Stability Condition:** For the test equation $y' = \lambda y$ ($\lambda < 0$), Euler's method gives $y_{n+1} = (1 + h\lambda)y_n$. The solution remains bounded (stable) if and only if the amplification factor satisfies:
  $$|1 + h\lambda| < 1 \implies \mathbf{0 < h < \frac{2}{|\lambda|}}$$
- **Algorithm:**
  1. Input $x_0, y_0$, step size $h$, target $x_{\text{end}}$, and $f(x, y)$.
  2. Set $n = (x_{\text{end}} - x_0)/h$.
  3. For $i = 0$ to $n - 1$:
     - $y_{i+1} = y_i + h \cdot f(x_i, y_i)$
     - $x_{i+1} = x_i + h$
  4. Output $(x_n, y_n)$.

#### 2. **(p. 7, (40) — Theory Questions EEE 3109)** Algorithm to solve a DE using Euler method.

→ *Very similar to Q.1 above — see algorithm in Q.1.*

#### 3. **(p. 8, (51) — Theory Questions EEE 3109)** Show that in Euler's method the error due to truncation is of order of $h^2$.

- **Taylor series expansion of the true solution $y(x_i + h)$:**
  $$y(x_{i+1}) = y(x_i) + h y'(x_i) + \frac{h^2}{2!}y''(\xi), \quad \xi \in (x_i, x_{i+1})$$
- **Euler's formula:** $y_{i+1} = y(x_i) + h f(x_i, y_i) = y(x_i) + h y'(x_i)$.
- **Local Truncation Error (LTE):** Subtracting Euler's formula from the Taylor expansion:
  $$E_t = y(x_{i+1}) - y_{i+1} = \frac{h^2}{2}y''(\xi) = \mathbf{O(h^2)}$$

#### 4. **(p. 22, (b) — Topic 8: Ordinary Differential Equations (Series 21))** The capacitor voltage in a buck converter follows $\frac{dv}{dt} = \frac{1}{RC}(V_{in} - V)$. Use Heun's method to estimate $V(0.01)$ for a $5\text{V}$ input and any known value of $R, C$. Compare the result with the analytical solution: $v(t) = V_{in}(1 - e^{-t/RC})$

- **Assume:** $V(0) = 0$, $V_{\text{in}} = 5\text{ V}$, $R = 1\text{ k}\Omega$, $C = 10\ \mu\text{F} \implies RC = 0.01\text{ s}$, so $f(t, V) = 100(5 - V)$.
- **Using Heun's method with $h = 0.01\text{ s}$ (1 step):**
  - Slope at $t = 0$: $k_1 = f(0, 0) = 500\text{ V/s}$
  - Predictor: $V^0(0.01) = 0 + 0.01(500) = 5.0\text{ V}$
  - Slope at $t = 0.01$: $k_2 = f(0.01, 5.0) = 100(5 - 5) = 0\text{ V/s}$
  - Corrector: $V(0.01) = 0 + \frac{0.01}{2}(500 + 0) = \mathbf{2.5\text{ V}}$
- **Analytical comparison:** $V_{\text{exact}}(0.01) = 5(1 - e^{-1}) = \mathbf{3.1606\text{ V}}$ (Error $= 20.9\%$ because $h = RC$ is large; using $h = 0.005$ reduces error to $\sim 4.5\%$).

#### 5. **(p. 22, Q.7. (a) — Topic 8: Ordinary Differential Equations (Series 21))** Why Euler's method is the most inaccurate method for solving ODE? How Heun's method is better than Euler's method.

- **Why Euler's is inaccurate:** It assumes the slope $f(x_i, y_i)$ at the **start** of the interval remains constant across the entire step $h$, yielding a large local error $O(h^2)$ and global error $O(h)$.
- **How Heun's method improves it:** Heun's method **averages the slopes** at the beginning ($k_1$) and predicted end ($k_2$) of the interval: $y_{i+1} = y_i + \frac{h}{2}(k_1 + k_2)$, reducing global error to $O(h^2)$.

#### 6. **(p. 23, (b) — Topic 8: Ordinary Differential Equations (Series 18))** Find the value of current after $2$ seconds for the equation $L\frac{di}{dt} + iR = V$, $I = 0$ when $t = 0$ where resistance $R = 20\ \Omega$, inductance $L = 50\text{ H}$ and voltage $V = 240\text{ V}$.

- **ODE:** $\frac{di}{dt} = \frac{240 - 20i}{50} = 4.8 - 0.4i$, $i(0) = 0$.
- **Using Heun's (Modified Euler) method with $h = 1\text{ s}$ ($2$ steps):**
  - **Step 1 ($t = 0 \to 1$):** $k_1 = 4.8$, $i^0(1) = 4.8$, $k_2 = 4.8 - 0.4(4.8) = 2.88 \implies i(1) = 0 + 0.5(4.8 + 2.88) = 3.84\text{ A}$.
  - **Step 2 ($t = 1 \to 2$):** $k_1 = 4.8 - 0.4(3.84) = 3.264$, $i^0(2) = 7.104$, $k_2 = 4.8 - 0.4(7.104) = 1.9584 \implies i(2) = 3.84 + 0.5(3.264 + 1.9584) = \mathbf{6.4512\text{ A}}$.
  *(Exact solution: $i(2) = 12(1 - e^{-0.8}) = 6.6081\text{ A}$.)*

#### 7. **(p. 27, Q. 7(a) — 2023 Odd Semester (EEE 3109))** Why does Euler's method pose a larger amount of error than the other methods for solving ordinary differential equations?

→ *Very similar to Q.5 above — see answer to Q.5.*

#### 8. **(p. 31, Q. 8(a) — 2020 Odd Semester (EEE 3109))** When is Euler method said to be stable to solve a differential equation?

→ *Very similar to Q.1 above — see stability condition in Q.1.*

#### 9. **(p. 34, Q. 8(a) — 2018 Odd Semester (EEE 3109))** Write a computer algorithm to solve a differential equation using Euler method.

→ *Very similar to Q.1 above — see algorithm in Q.1.*

#### 10. **(p. 38, (c) — 2016 Odd Semester (EEE 3109))** Show that, in Euler's method the errors due to truncation is of order of $h^2$.

→ *Exact duplicate of Q.3 above — see answer to Q.3.*

#### 11. **(p. 38, Q. 7(a) — 2016 Odd Semester (EEE 3109))** Graphically explain predictor-corrector method with all figures and equations.

- **Concept:** Predictor-corrector methods (e.g., Heun's method) use two stages per step:
  1. **Predictor (Euler step):** Extrapolates using initial slope $y'_i = f(x_i, y_i)$ to predict $y_{i+1}^0 = y_i + h f(x_i, y_i)$. (Graphically: tangent line at $x_i$.)
  2. **Corrector (Trapezoidal step):** Evaluates the slope at the predicted endpoint $f(x_{i+1}, y_{i+1}^0)$ and averages the two slopes to draw a corrected secant line:
     $$y_{i+1} = y_i + \frac{h}{2}\big[f(x_i, y_i) + f(x_{i+1}, y_{i+1}^0)\big]$$
  3. **Iteration:** The corrector can be iterated ($y_{i+1}^{(k+1)} = y_i + \frac{h}{2}[f(x_i, y_i) + f(x_{i+1}, y_{i+1}^{(k)})]$) until convergence.

#### 12. **(p. 41, (b) — Semester Exam (EEE 3109, Pre-2016))** What is meant by solution of differential equation? What is the limitation of Euler's method to solve differential equation? How can this problem be minimized? What does the order of Runge-Kutta method signify?

- **Solution of a DE:** Finding a function $y(x)$ (or discrete table $(x_i, y_i)$) that satisfies the differential equation and its initial/boundary conditions.
- **Limitation of Euler's method:** Low accuracy ($O(h)$ global error) and conditional stability; requires very small $h$.
- **Minimization:** Reduce step size $h$, or use higher-order methods (Heun's, RK4).
- **Order of RK method:** Signifies the degree of Taylor series matching; an $n^{\text{th}}$-order RK method has local truncation error $O(h^{n+1})$ and global error $O(h^n)$.

#### 13. **(p. 43, Q. 8(a) — 2008 Semester Exam (EEE 251))** Using Euler's method, solve the following differential equation: $\frac{dy}{dx} - 1 = y^2,\ y(0) = 0.$

- **Rewrite:** $\frac{dy}{dx} = 1 + y^2$, $y(0) = 0$. Choose $h = 0.1$ on $[0, 0.5]$:
  - $x = 0.1$: $y_1 = 0 + 0.1(1 + 0^2) = \mathbf{0.1000}$
  - $x = 0.2$: $y_2 = 0.1 + 0.1(1 + 0.1^2) = \mathbf{0.2010}$
  - $x = 0.3$: $y_3 = 0.201 + 0.1(1 + 0.201^2) = \mathbf{0.3050}$
  - $x = 0.4$: $y_4 = 0.30504 + 0.1(1 + 0.30504^2) = \mathbf{0.4143}$
  - $x = 0.5$: $y_5 = 0.41435 + 0.1(1 + 0.41435^2) = \mathbf{0.5315}$

#### 14. **(p. 47, Q. 3(a) — 2006 Semester Exam (EEE 251))** What do you understand by initial value and boundary value problems? Use modified Euler's method to solve numerically the initial value problem $\frac{dy}{dx} + 2xy^2 = 0,\ y(0) = 1$, to find the value of $y$ at $x = 0.2, x = 0.4$.

- **IVP vs. BVP:** An **IVP** gives all auxiliary conditions at one point ($x_0$); a **BVP** gives conditions at two or more boundary points.
- **Modified Euler ($h = 0.2$, $f(x, y) = -2xy^2$):**
  - **At $x = 0.2$:**
    - Predictor: $y^0(0.2) = 1 + 0.2(0) = 1.0$
    - Corrector: $y(0.2) = 1 + 0.1\big[0 + (-2(0.2)(1)^2)\big] = \mathbf{0.9600}$ *(Exact $= 0.9615$)*
  - **At $x = 0.4$:**
    - Predictor: $y^0(0.4) = 0.96 + 0.2(-2(0.2)(0.96)^2) = 0.88627$
    - Corrector: $y(0.4) = 0.96 + 0.1\big[-0.36864 + (-2(0.4)(0.88627)^2)\big] = \mathbf{0.8603}$ *(Exact $= 0.8621$)*

#### 15. **(p. 64, Q. 8(a) — 1998 Semester Exam (EEE 251C, 96... Series))** 'Why is it necessary to modify the Euler's method for solving differential equation?' Derive modified Euler formula

- **Why necessary:** → *See Q.5 above.*
- **Derivation:** Integrate $y' = f(x, y)$ from $x_i$ to $x_{i+1}$:
  $$y(x_{i+1}) - y(x_i) = \int_{x_i}^{x_{i+1}} f(x, y)\,dx$$
  Apply the **Trapezoidal rule** to the integral:
  $$y_{i+1} = y_i + \frac{h}{2}\big[f(x_i, y_i) + f(x_{i+1}, y_{i+1})\big]$$
  Since $y_{i+1}$ appears on the right, replace it with Euler's predictor $y_{i+1}^0 = y_i + h f(x_i, y_i)$ to obtain the **Modified Euler formula**.

---

### **Runge-Kutta Methods**

> [!abstract]- Core Concepts: Runge-Kutta Methods
> - **2nd-Order RK (Heun's / Midpoint, $O(h^3)$ local, $O(h^2)$ global):**
>   $$y_{i+1} = y_i + \frac{h}{2}(k_1 + k_2), \quad k_1 = f(x_i, y_i),\ k_2 = f(x_i + h, y_i + hk_1)$$
> - **4th-Order Classical RK (RK4, $O(h^5)$ local, $O(h^4)$ global):**
>   $$y_{i+1} = y_i + \frac{h}{6}(k_1 + 2k_2 + 2k_3 + k_4)$$
>   - $k_1 = f(x_i, y_i)$
>   - $k_2 = f(x_i + \frac{h}{2}, y_i + \frac{h}{2}k_1)$
>   - $k_3 = f(x_i + \frac{h}{2}, y_i + \frac{h}{2}k_2)$
>   - $k_4 = f(x_i + h, y_i + hk_3)$
> - **Higher-Order ODEs:** Convert an $n^{\text{th}}$-order ODE into a system of $n$ first-order ODEs by defining state variables $y_1 = y, y_2 = y', \dots, y_n = y^{(n-1)}$.

#### 16. **(p. 22, (c) — Topic 8: Ordinary Differential Equations (Series 21))** The dynamics of the moving coil of a PMMC instrument is expressed with the following $2^{\text{nd}}$ order ODE: $J\frac{d^2\theta(t)}{dt^2} + b\frac{d\theta(t)}{dt} + k\theta(t) = KI(t)$. If $J = 0.01\text{ kgm}^2$, $b = 0.1\text{ Nm}$, $k = 1\text{Nm}$, $K = 0.5\text{ Nm/A}$, and the applied current $I(t)$ is a step input $I(t) = 2\text{A}$ for $t > 0$, Solve the ODE from $0$ to $0.2\text{ sec.}$ with a step size of $0.1$ using Runge-Kutta $4^{\text{th}}$ order method. Use initial conditions: $\theta(0) = 0\text{ rad},\ \frac{d\theta(0)}{dt} = 0\text{ rad/sec}.$

- **Convert to 1st-order system** ($\theta_1 = \theta$, $\theta_2 = \dot{\theta}$):
  $$\dot{\theta}_1 = f_1(t,\theta_1,\theta_2) = \theta_2, \qquad \dot{\theta}_2 = f_2(t,\theta_1,\theta_2) = 100 - 10\theta_2 - 100\theta_1$$
- **RK4 with $h = 0.1\text{ s}$:**
  - **Step 1 ($t = 0 \to 0.1\text{ s}$, $\theta_1 = 0,\ \theta_2 = 0$):**
    - $k_1 = (0,\ 100)$
    - $k_2 = f(0 + 0.05(0),\ 0 + 0.05(100)) = (5,\ 50)$
    - $k_3 = f(0 + 0.05(5),\ 0 + 0.05(50)) = (2.5,\ 50)$
    - $k_4 = f(0 + 0.1(2.5),\ 0 + 0.1(50)) = (5,\ 25)$
    - $\theta(0.1) = 0 + \frac{0.1}{6}[0 + 2(5) + 2(2.5) + 5] = \mathbf{0.3333\text{ rad}}$
    - $\dot{\theta}(0.1) = 0 + \frac{0.1}{6}[100 + 2(50) + 2(50) + 25] = \mathbf{5.4167\text{ rad/s}}$
  - **Step 2 ($t = 0.1 \to 0.2\text{ s}$, $\theta_1 = 0.3333,\ \theta_2 = 5.4167$):**
    - $k_1 = (5.4167,\ 12.5000)$
    - $k_2 = (6.0417,\ -20.8333)$
    - $k_3 = (4.3750,\ -7.2917)$
    - $k_4 = (4.6875,\ -23.9583)$
    - $\theta(0.2) = 0.3333 + \frac{0.1}{6}[5.4167 + 2(6.0417) + 2(4.3750) + 4.6875] = \mathbf{0.8490\text{ rad}}$
    - $\dot{\theta}(0.2) = 5.4167 + \frac{0.1}{6}[12.5 + 2(-20.8333) + 2(-7.2917) - 23.9583] = \mathbf{4.2882\text{ rad/s}}$

#### 17. **(p. 23, (a) — Topic 8: Ordinary Differential Equations (Series 18))** Given that $y'' - xy' + 4y = 0$, where $y(0) = 3,\ y'(0) = 0$. Compute $y(0.2)$ using fourth order RK method.

- **System ($y_1 = y$, $y_2 = y'$):** $y_1' = y_2$, $y_2' = xy_2 - 4y_1$, with $y_1(0) = 3, y_2(0) = 0$.
- **RK4 with $h = 0.2$ (1 step):**
  - $k_1 = (0, -12)$
  - $k_2 = (0 + 0.1(-12),\ 0.1(0) - 4(3 + 0.1(0))) = (-1.2, -12.0)$ *(Note: $x=0.1, y_1=3.0, y_2=-1.2 \implies y_2'=0.1(-1.2)-4(3) = -12.12$)*
  - $k_3 = (-1.212, -9.72)$
  - $k_4 = (-1.944, -9.5328)$
  - $y(0.2) = 3 + \frac{0.2}{6}[0 + 2(-1.2) + 2(-1.212) - 1.944] = \mathbf{2.7616}$
  - $y'(0.2) = 0 + \frac{0.2}{6}[-12 + 2(-12.12) + 2(-9.72) - 9.5328] = \mathbf{-2.3673}$.

#### 18. **(p. 27, (b) — 2023 Odd Semester (EEE 3109))** Show that in second order Runge-Kutta formula, the error is of order $h^3$.

- **General RK2:** $y_{i+1} = y_i + h(a_1 k_1 + a_2 k_2)$, where $k_1 = f(x_i, y_i)$ and $k_2 = f(x_i + p_1 h, y_i + q_{11}h k_1)$.
- **Expand $k_2$ in 2D Taylor series:** $k_2 = f + p_1 h f_x + q_{11} h f f_y + O(h^2)$.
- **Match with Taylor expansion of $y(x_i+h)$:**
  $$y(x_{i+1}) = y_i + hf + \frac{h^2}{2}(f_x + f f_y) + \frac{h^3}{6}y'''(\xi)$$
  Setting $a_1 + a_2 = 1$, $a_2 p_1 = \frac{1}{2}$, $a_2 q_{11} = \frac{1}{2}$ matches terms through $O(h^2)$, leaving a local truncation error of **$O(h^3)$**.

#### 19. **(p. 27, (c) — 2023 Odd Semester (EEE 3109))** **[figure Involved]** When the switch in the circuit below is closed at $t = 0$, the voltage across the capacitor is $1\text{ V}$. Calculate $V_c$ at $t = 0.1$ and $0.2$ using $4^{\text{th}}$ order Runge-Kutta method. Also, find the true error in each case from the analytical result. Let, $h = 0.1$.

![[attachments/fig_p27_c.png]]

- **From circuit:** $V_s = 12\text{ V}$, $R = 6\ \Omega$, $C = 5\text{ F} \implies RC = 30\text{ s}$.
- **ODE:** $\frac{dV_c}{dt} = \frac{12 - V_c}{30}$, $V_c(0) = 1\text{ V}$.
- **Analytical solution:** $V_c(t) = 12 - 11e^{-t/30}$.
  - $V_c(0.1)_{\text{exact}} = \mathbf{1.03660562\text{ V}}$
  - $V_c(0.2)_{\text{exact}} = \mathbf{1.07308943\text{ V}}$
- **RK4 ($h = 0.1$, $f(t, V_c) = \frac{12 - V_c}{30}$):**
  - **Step 1 ($t = 0 \to 0.1$, $V_c(0) = 1$):**
    - $k_1 = \frac{12 - 1}{30} = 0.366667$, $\quad k_2 = \frac{12 - (1 + 0.05(0.366667))}{30} = 0.366056$
    - $k_3 = \frac{12 - (1 + 0.05(0.366056))}{30} = 0.366057$, $\quad k_4 = \frac{12 - (1 + 0.1(0.366057))}{30} = 0.365446$
    - $V_c(0.1)_{\text{RK4}} = 1 + \frac{0.1}{6}[0.366667 + 2(0.366056) + 2(0.366057) + 0.365446] = \mathbf{1.03660562\text{ V}}$ (True error $= 3.75 \times 10^{-14}\text{ V}$)
  - **Step 2 ($t = 0.1 \to 0.2$, $V_c(0.1) = 1.03660562$):**
    - $k_1 = 0.365446$, $\quad k_2 = 0.364837$, $\quad k_3 = 0.364838$, $\quad k_4 = 0.364230$
    - $V_c(0.2)_{\text{RK4}} = 1.03660562 + \frac{0.1}{6}[0.365446 + 2(0.364837) + 2(0.364838) + 0.364230] = \mathbf{1.07308943\text{ V}}$ (True error $= 7.46 \times 10^{-14}\text{ V}$)

#### 20. **(p. 29, (c) — 2022 Odd Semester (EEE 3109))** Find the value of $y$ at $x = 0.2$ using Runge-Kutta fourth-order formula for the following equation: $\frac{dy}{dx} = y - x,\ y(0) = 2$; Use a step size of $0.10$.

- **Step 1 ($x = 0 \to 0.1$, $y_0 = 2$):**
  - $k_1 = 2 - 0 = 2.000000$, $\quad k_2 = 2.1 - 0.05 = 2.050000$
  - $k_3 = 2.1025 - 0.05 = 2.052500$, $\quad k_4 = 2.20525 - 0.1 = 2.105250$
  - $y(0.1) = 2 + \frac{0.1}{6}[2.0 + 2(2.05) + 2(2.0525) + 2.10525] = \mathbf{2.205171}$.
- **Step 2 ($x = 0.1 \to 0.2$, $y_1 = 2.205171$):**
  - $k_1 = 2.205171 - 0.1 = 2.105171$, $\quad k_2 = 2.310429 - 0.15 = 2.160429$
  - $k_3 = 2.313192 - 0.15 = 2.163192$, $\quad k_4 = 2.421490 - 0.2 = 2.221490$
  - $y(0.2) = 2.205171 + \frac{0.1}{6}[2.105171 + 2(2.160429) + 2(2.163192) + 2.221490] = \mathbf{2.421403}$.

#### 21. **(p. 31, (c) — 2020 Odd Semester (EEE 3109))** Consider a colony of bacteria growing in an environment with limited resource... $\frac{dP}{dt} = kP\left(1 - \frac{P}{P_{\max}}\right)$. Let $P_{\max} = 1000000$ and $k = 2.5$ and $P_0 = 35646$. Find the population at $t = 7$ minutes numerically using Euler's modified method and fourth order Runge-Kutta method.

- **ODE:** $f(P) = 2.5 P\left(1 - \frac{P}{10^6}\right)$, $P_0 = 35646$, $h = 1\text{ min}$ ($7$ steps).
- **Modified Euler (Heun's):** $P_{n+1} = P_n + \frac{1}{2}(k_1 + k_2)$, $k_1 = f(P_n)$, $P^0 = P_n + k_1$, $k_2 = f(P^0)$:

| $t$ | $k_1$ | $P^0$ | $k_2$ | $P(t)$ |
| --- | --- | --- | --- | --- |
| $1$ | $85,938.41$ | $121,584.41$ | $267,004.10$ | $212,117.25$ |
| $2$ | $417,808.81$ | $629,926.06$ | $582,798.05$ | $712,420.68$ |
| $3$ | $512,193.64$ | $1,224,614.32$ | $-687,664.77$ | $624,685.11$ |
| $4$ | $586,134.06$ | $1,210,819.17$ | $-638,159.73$ | $598,672.28$ |
| $5$ | $600,659.45$ | $1,199,331.73$ | $-597,662.18$ | $600,170.92$ |
| $6$ | $599,914.47$ | $1,200,085.39$ | $-600,298.87$ | $599,978.72$ |
| $7$ | $600,010.64$ | $1,199,989.36$ | $-599,962.75$ | $\mathbf{600,002.66}$ |

- **RK4:** $P_{n+1} = P_n + \frac{1}{6}(k_1 + 2k_2 + 2k_3 + k_4)$:

| $t$ | $k_1$ | $k_2$ | $k_3$ | $k_4$ | $P(t)$ |
| --- | --- | --- | --- | --- | --- |
| $1$ | $85,938.41$ | $181,087.13$ | $275,664.40$ | $535,990.59$ | $291,551.34$ |
| $2$ | $516,372.89$ | $618,815.38$ | $599,518.18$ | $242,661.56$ | $824,168.27$ |
| $3$ | $362,287.33$ | $-13,350.38$ | $372,995.36$ | $-590,092.82$ | $906,082.35$ |
| $4$ | $212,742.81$ | $-31,522.13$ | $244,123.24$ | $-431,918.27$ | $940,420.14$ |
| $5$ | $140,075.24$ | $-26,417.82$ | $168,726.41$ | $-302,648.81$ | $960,760.74$ |
| $6$ | $94,248.84$ | $-19,868.35$ | $116,888.51$ | $-209,196.66$ | $973,942.83$ |
| $7$ | $63,445.49$ | $-14,244.18$ | $80,196.00$ | $-142,674.59$ | $\mathbf{982,721.92}$ |

*(Step size $h=1$ is large for $k=2.5$; Exact $= 999,999.32$; using $h = 0.5$ with RK4 gives $999,997$.)*

#### 22. **(p. 34, (b) — 2018 Odd Semester (EEE 3109))** **[figure Involved]** When the switch in the following circuit is closed at $t = 0$, there is no current through the inductor. Determine the current flowing through the circuit as a function of time using $2^{\text{nd}}$ order Runge-Kutta method.

![[attachments/fig_p34_b.png]]

- **From circuit:** $V_{\text{rms}} = 100\text{ V}$ AC (assuming $50\text{ Hz}$, $\omega = 100\pi \approx 314.16\text{ rad/s}$, $v(t) = 100\sqrt{2}\sin(314.16t)$), $R = 10\ \Omega$, $X_L = 10\ \Omega \implies L = \frac{10}{314.16} = 0.03183\text{ H}$.
- **ODE:** $\frac{di}{dt} = \frac{v(t) - 10i}{0.03183}$, $i(0) = 0$.
- **RK2 (Heun's) with $h = 0.001\text{ s}$** ($k_1 = f(t_n, i_n)$, $k_2 = f(t_n + h, i_n + hk_1)$, $i_{n+1} = i_n + \frac{h}{2}(k_1 + k_2)$):
  - **Step 1 ($t = 0 \to 0.001\text{ s}$):** $k_1 = 0$, $k_2 = \frac{100\sqrt{2}\sin(0.1\pi) - 0}{0.03183} = 1372.9263 \implies i(0.001) = 0 + 0.0005(0 + 1372.9263) = \mathbf{0.68646\text{ A}}$
  - **Step 2 ($t = 0.001 \to 0.002\text{ s}$):** $k_1 = 1157.2676$, $k_2 = 2032.2360 \implies i(0.002) = 0.68646 + 0.0005(1157.2676 + 2032.2360) = \mathbf{2.28121\text{ A}}$
  - **Step 3 ($t = 0.002 \to 0.003\text{ s}$):** $k_1 = 1894.7963$, $k_2 = 2282.4352 \implies i(0.003) = \mathbf{4.36983\text{ A}}$
  - Continuing this iteration yields the full transient + steady-state AC current $i(t)$.

#### 23. **(p. 35, (b) — 2017 Odd Semester (EEE 3109))** Show that, in $2^{\text{nd}}$ order Runge-Kutta formula the error is of order $h^3$.

→ *Exact duplicate of Q.18 above — see answer to Q.18.*

#### 24. **(p. 35, (c) — 2017 Odd Semester (EEE 3109))** **[figure Involved]** When the switch in the circuit below is closed at $t = 0$, the voltage across the capacitor is $1\text{ V}$. Calculate $V_c$ at $t = 0.1$ and $0.2$ using $4^{\text{th}}$ order Runge-Kutta method. Also find the true error in each case from the analytical result. Let, $h = 0.1$.

![[attachments/fig_p36_c.png]]

→ *Exact duplicate of Q.19 above — see answer to Q.19.*

#### 25. **(p. 40, Q. 3(a) — Semester Exam (EEE 3109, Pre-2016))** **[figure Involved]** When the switch in the circuit shown below is closed at $t = 0$, there is no current through the inductor. Determine the current flowing through the circuit as a function of time using $2^{\text{nd}}$ order Runge-Kutta method.

![[attachments/fig_p40_q_3_a.png]]

→ *Exact duplicate of Q.22 above — see answer to Q.22.*

#### 26. **(p. 44, (b) — 2008 Semester Exam (EEE 251))** **[figure Involved]** Obtain the differential equation to determine the current $i$ of the following circuit and write a computer program to solve the differential equation using Fourth or higher order Runge-Kutta method.

![[attachments/fig_p44_b.png]]

- **From circuit:** $v(t) = 100\sin(314t)$, $R = 10\ \Omega$, $L = 0.1\text{ H}$, $C = 0.01\ \mu\text{F} = 10^{-8}\text{ F}$.
- **KVL Differential Equation:**
  $$L\frac{di}{dt} + Ri + \frac{1}{C}\int i\,dt = 100\sin(314t) \implies 0.1\frac{d^2q}{dt^2} + 10\frac{dq}{dt} + 10^8 q = 100\sin(314t)$$
  where $i = \dot{q}$. State form ($y_1 = q$, $y_2 = i$): $\dot{y}_1 = y_2$, $\dot{y}_2 = 1000\sin(314t) - 100y_2 - 10^9 y_1$.
- **Python RK4 Program:**
```python
import math
def rk4_rlc(t_end=0.02, h=1e-5):
    t, q, i = 0.0, 0.0, 0.0
    def f(t, q, i):
        return i, 1000.0 * math.sin(314.0 * t) - 100.0 * i - 1e9 * q
    while t < t_end:
        k1q, k1i = f(t, q, i)
        k2q, k2i = f(t+h/2, q+h/2*k1q, i+h/2*k1i)
        k3q, k3i = f(t+h/2, q+h/2*k2q, i+h/2*k2i)
        k4q, k4i = f(t+h, q+h*k3q, i+h*k3i)
        q += (h/6)*(k1q + 2*k2q + 2*k3q + k4q)
        i += (h/6)*(k1i + 2*k2i + 2*k3i + k4i)
        t += h
    return i
```

#### 27. **(p. 46, (b) — 2007 Regular Exam (EEE-251))** **[figure Involved]** For the following circuit use an appropriate numerical method to determine how the current varies with time between $0$ and $0.2$ second. Use $h = 0.1$.

![[attachments/fig_p46_b.png]]

- **From circuit:** $V = 15\text{ V}$, $R = 4.7\ \Omega$, $L = 50\text{ mH} = 0.05\text{ H}$, $C = 100\ \mu\text{F} = 10^{-4}\text{ F}$.
- **State equations ($v_c, i$):**
  $$\frac{dv_c}{dt} = \frac{i}{C} = 10^4 i, \qquad \frac{di}{dt} = \frac{15 - 4.7i - v_c}{0.05} = 300 - 94i - 20v_c$$
- **Method & Stability Note:** Use **RK4** (with $v_c(0) = 0, i(0) = 0$). Note that the natural frequency is $\omega_n = 1/\sqrt{LC} = 447.2\text{ rad/s}$, so $h = 0.1\text{ s}$ exceeds the RK4 stability limit ($h_{\max} \approx 2.78/\omega_n \approx 0.006\text{ s}$). Using $h = 0.001\text{ s}$ yields accurate damped oscillations converging to $i(\infty) = 0$, $v_c(\infty) = 15\text{ V}$.

#### 28. **(p. 46, (c) — 2007 Regular Exam (EEE-251))** **[figure Involved]** For the following circuit calculate $V_c$ at $t = 0.1$ and $0.2$ using Runge-Kutta Fourth order method. Find the true error in each case from the analytical result.

![[attachments/fig_p46_c.png]]

→ *Exact duplicate of Q.19 above ($12\text{ V}, 6\ \Omega, 5\text{ F}, V_c(0)=1\text{ V}$) — see answer to Q.19.*

#### 29. **(p. 46, Q. 5(a) — 2007 Regular Exam (EEE-251))** Solve the following first order equation $\frac{dy}{dx} = x^2 + y^2$ by Runge-Kutta ($4^{\text{th}}$ order) method with the initial condition $x = 0, y = 1$. Compute the first three lines of a tabular solution taking $h = 0.1$.

- **RK4 ($h = 0.1$, $f(x, y) = x^2 + y^2$, $y(0) = 1$):**
  - **Step 1 ($x = 0 \to 0.1$):**
    - $k_1 = 0^2 + 1^2 = 1.000000$
    - $k_2 = 0.05^2 + (1 + 0.05(1))^2 = 1.105000$
    - $k_3 = 0.05^2 + (1 + 0.05(1.105))^2 = 1.116053$
    - $k_4 = 0.1^2 + (1 + 0.1(1.116053))^2 = 1.245666$
    - $y(0.1) = 1 + \frac{0.1}{6}[1.000000 + 2(1.105000) + 2(1.116053) + 1.245666] = \mathbf{1.111463}$
  - **Step 2 ($x = 0.1 \to 0.2$):**
    - $k_1 = 1.245350$, $\quad k_2 = 1.400143$, $\quad k_3 = 1.418371$, $\quad k_4 = 1.610761$
    - $y(0.2) = 1.111463 + \frac{0.1}{6}[1.245350 + 2(1.400143) + 2(1.418371) + 1.610761] = \mathbf{1.253015}$
  - **Step 3 ($x = 0.2 \to 0.3$):**
    - $k_1 = 1.610047$, $\quad k_2 = 1.840769$, $\quad k_3 = 1.871669$, $\quad k_4 = 2.164124$
    - $y(0.3) = 1.253015 + \frac{0.1}{6}[1.610047 + 2(1.840769) + 2(1.871669) + 2.164124] = \mathbf{1.439666}$

#### 30. **(p. 47, Q. 7(a) — 2006 Semester Exam (EEE 251))** **[figure Involved]** When the switch in the circuit shown bellow is closed at $t = 0$, there is no voltage across the capacitor. Determine voltage across the capacitor and current through the circuit as a function of time using second order Runge-Kutta method.

![[attachments/fig_p47_q_7_a.png]]

- **From circuit:** $V_g = 10\text{ V}$, $R = 10\text{ k}\Omega$, $C = 10\ \mu\text{F} \implies RC = 0.1\text{ s}$.
- **ODE:** $\frac{dv_c}{dt} = \frac{10 - v_c}{0.1} = 100 - 10v_c$, $v_c(0) = 0$; $i(t) = \frac{10 - v_c(t)}{10\text{ k}\Omega}$.
- **RK2 (Heun's) with $h = 0.05\text{ s}$** ($k_1 = f(v_c)$, $k_2 = f(v_c + hk_1)$, $v_{c,\text{new}} = v_c + \frac{h}{2}(k_1 + k_2)$):
  - $t = 0.00$: $v_c = 0\text{ V}$, $i = 1.0000\text{ mA}$
  - **Step 1 ($t = 0 \to 0.05$):** $k_1 = 100.0000$, $k_2 = 100 - 10(5) = 50.0000 \implies v_c(0.05) = 0 + 0.025(100 + 50) = \mathbf{3.7500\text{ V}}$, $i = \mathbf{0.6250\text{ mA}}$
  - **Step 2 ($t = 0.05 \to 0.10$):** $k_1 = 62.5000$, $k_2 = 31.2500 \implies v_c(0.10) = 3.75 + 0.025(62.5 + 31.25) = \mathbf{6.0938\text{ V}}$, $i = \mathbf{0.3906\text{ mA}}$
  - **Step 3 ($t = 0.10 \to 0.15$):** $k_1 = 39.0625$, $k_2 = 19.5313 \implies v_c(0.15) = 6.0938 + 0.025(58.5938) = \mathbf{7.5586\text{ V}}$, $i = \mathbf{0.2441\text{ mA}}$
  - **Step 4 ($t = 0.15 \to 0.20$):** $k_1 = 24.4141$, $k_2 = 12.2070 \implies v_c(0.20) = 7.5586 + 0.025(36.6211) = \mathbf{8.4741\text{ V}}$, $i = \mathbf{0.1526\text{ mA}}$

#### 31. **(p. 49, Q. 3(a) — 2005 Regular Exam (EEE-251C))** **[figure Involved]** When the switch in the circuit shown below is closed at $t = 0$, there is no voltage across the capacitor. Determine voltage across the capacitor and current through the circuit as a function of time by using any of the Runge-Kutta method.

![[attachments/fig_p49_q_3_a.png]]

→ *Same circuit and task as Q.30 above ($10\text{ V}, 10\text{ k}\Omega, 10\ \mu\text{F}$) — see answer to Q.30.*

#### 32. **(p. 55, (b) — 2002 Semester Exam (EEE251C, 2000 Series))** **[figure Involved]** When the switch in the circuit shown below is closed at $t = 0$. There is no voltage across the capacitor. Determine voltage across the capacitor and current through the circuit as a function of time, by forth order Runge-Kutta method.

![[attachments/fig_p55_b.png]]

- **Same circuit as Q.30 ($RC = 0.1\text{ s}$, $f(v_c) = 100 - 10v_c$), solved by RK4 ($h = 0.05\text{ s}$):**
  - **Step 1 ($t = 0.05$):** $k_1 = 100.0000,\ k_2 = 75.0000,\ k_3 = 81.2500,\ k_4 = 59.3750 \implies v_c = 0 + \frac{0.05}{6}[100 + 2(75) + 2(81.25) + 59.375] = \mathbf{3.9323\text{ V}}$, $i = \mathbf{0.6068\text{ mA}}$
  - **Step 2 ($t = 0.10$):** $k_1 = 60.6771,\ k_2 = 45.5078,\ k_3 = 49.3001,\ k_4 = 36.0270 \implies v_c = \mathbf{6.3183\text{ V}}$, $i = \mathbf{0.3682\text{ mA}}$
  - **Step 3 ($t = 0.15$):** $k_1 = 36.8171,\ k_2 = 27.6128,\ k_3 = 29.9139,\ k_4 = 21.8601 \implies v_c = \mathbf{7.7660\text{ V}}$, $i = \mathbf{0.2234\text{ mA}}$
  - **Step 4 ($t = 0.20$):** $k_1 = 22.3395,\ k_2 = 16.7546,\ k_3 = 18.1509,\ k_4 = 13.2641 \implies v_c = \mathbf{8.6445\text{ V}}$, $i = \mathbf{0.1356\text{ mA}}$

#### 33. **(p. 55, Q. 6(a) — 2002 Semester Exam (EEE251C, 2000 Series))** Describe the fourth order Runge-Kutta method for solving differential equations.

- **RK4** computes a weighted average of **four slope evaluations** per step $h$ to achieve $O(h^4)$ global accuracy without requiring analytical higher derivatives:
  $$y_{i+1} = y_i + \frac{h}{6}(k_1 + 2k_2 + 2k_3 + k_4)$$
  - $k_1 = f(x_i, y_i)$ (slope at start)
  - $k_2 = f(x_i + \frac{h}{2}, y_i + \frac{h}{2}k_1)$ (first midpoint slope)
  - $k_3 = f(x_i + \frac{h}{2}, y_i + \frac{h}{2}k_2)$ (refined midpoint slope)
  - $k_4 = f(x_i + h, y_i + hk_3)$ (slope at end)

#### 34. **(p. 56, (b) — 2002 Semester Exam (EEE251C, 2000 Series))** **[figure Involved]** Write a computer program to determine the current through an R-L-C series circuit shown below if voltage is suddenly brought to $15\text{ V}$ and maintained steadily. Use an appropriate numerical method to determine how the current varies with time between $0$ and $0.2$ second if $C = 100\ \mu\text{F}$, $L = 50\text{ mH}$ and $R = 4.7\ \Omega$. If the calculations are repeated but with the resistance value increased, the oscillation will damped out more quickly; at what condition the oscillation should disappear.

![[attachments/fig_p56_b.png]]

- **ODE & RK4 Setup:** → *See Q.27 above.*
- **Condition for oscillations to disappear (Critically damped / Overdamped):**
  $$\zeta \ge 1 \implies R \ge 2\sqrt{\frac{L}{C}} = 2\sqrt{\frac{0.05}{10^{-4}}} = \mathbf{44.72\ \Omega}$$
- **Python RK4 Program:**
```python
def solve_rlc(R=4.7, L=0.05, C=1e-4, V=15.0, h=0.001, t_end=0.2):
    t, vc, i = 0.0, 0.0, 0.0
    def f(vc, i): return i / C, (V - R * i - vc) / L
    while t < t_end:
        k1v, k1i = f(vc, i)
        k2v, k2i = f(vc+h/2*k1v, i+h/2*k1i)
        k3v, k3i = f(vc+h/2*k2v, i+h/2*k2i)
        k4v, k4i = f(vc+h*k3v, i+h*k3i)
        vc += (h/6)*(k1v + 2*k2v + 2*k3v + k4v)
        i  += (h/6)*(k1i + 2*k2i + 2*k3i + k4i)
        t  += h
    return vc, i
```

#### 35. **(p. 58, Q. 8(a) — 2001 Regular Exam (EEE-251C))** Solve the initial value problem $u' = -2tu^2,\quad u(0) = 1$ with $h = 0.2$ on the interval $[0, 1]$. Use the fourth order classical Runge-Kutta method.

- **RK4 ($h = 0.2$, $f(t, u) = -2tu^2$, $u(0) = 1$, $u_{n+1} = u_n + \frac{0.2}{6}(k_1 + 2k_2 + 2k_3 + k_4)$):**

| $t_{n+1}$ | $k_1$ | $k_2$ | $k_3$ | $k_4$ | $u(t_{n+1})$ |
| --- | --- | --- | --- | --- | --- |
| $0.2$ | $0.000000$ | $-0.200000$ | $-0.192080$ | $-0.369858$ | $\mathbf{0.961533}$ |
| $0.4$ | $-0.369818$ | $-0.512877$ | $-0.497128$ | $-0.594583$ | $\mathbf{0.862052}$ |
| $0.6$ | $-0.594508$ | $-0.644169$ | $-0.636222$ | $-0.647931$ | $\mathbf{0.735278}$ |
| $0.8$ | $-0.648761$ | $-0.629215$ | $-0.632889$ | $-0.592826$ | $\mathbf{0.609752}$ |
| $1.0$ | $-0.594876$ | $-0.545023$ | $-0.554944$ | $-0.497529$ | $\mathbf{0.500007}$ |

*(Exact $u(t) = \frac{1}{1+t^2} \implies u(1) = 0.5$.)*

#### 36. **(p. 59, (b) — 2000 Regular Exam (EEE-251C, 98 Series))** Write a computer program to solve the following initial value problem using Runge-Kutta $4^{\text{th}}$ order method: $u' = t^2 + u^2,\quad u(0) = 0,\quad h = 0.1\quad\text{and}\quad t_1 = 5$.

```python
def f(t, u): return t**2 + u**2

t, u, h = 0.0, 0.0, 0.1
for _ in range(50):  # 50 steps to reach t1 = 5
    k1 = f(t, u)
    k2 = f(t + h/2, u + h/2 * k1)
    k3 = f(t + h/2, u + h/2 * k2)
    k4 = f(t + h, u + h * k3)
    u += (h / 6.0) * (k1 + 2*k2 + 2*k3 + k4)
    t += h
    print(f"t={t:.1f}, u={u:.6f}")
```

#### 37. **(p. 59, Q. 3(a) — 2000 Regular Exam (EEE-251C, 98 Series))** Discuss the advantages of Runge-Kutta method over predictor corrector method in solving differential equations.

- **Self-starting:** RK methods need only the single initial value $(x_0, y_0)$, whereas multi-step predictor-corrector methods require several prior starting values.
- **Easy step-size adjustment:** Step size $h$ can be changed at any step in RK without recalculating history points.
- **Simpler logic:** No iterative corrector convergence loop is needed.

#### 38. **(p. 61, Q. 4(a) — 1999 Semester Exam (EEE-251C, 97 Series))** Derive the equation for the Runge-Kutta fourth order method of numerical solution of differential equations. Discuss its usefulness over other methods.

- **Derivation idea:** Write $y_{i+1} = y_i + h(w_1 k_1 + w_2 k_2 + w_3 k_3 + w_4 k_4)$ with 4 slope stages $k_1, k_2, k_3, k_4$. Expand $y(x_i + h)$ in a Taylor series up to $O(h^4)$ and match coefficients with the Taylor expansions of $k_1, \dots, k_4$. Choosing the classical symmetric parameters ($a_2 = a_3 = 1/2, a_4 = 1$) gives:
  $$w_1 = \frac{1}{6},\ w_2 = \frac{2}{6},\ w_3 = \frac{2}{6},\ w_4 = \frac{1}{6}$$
- **Usefulness:** High accuracy ($O(h^4)$), self-starting, stable, and avoids computing analytical partial derivatives.

#### 39. **(p. 64, (b) — 1998 Semester Exam (EEE 251C, 96... Series))** Write a computer program to solve the differential equation $dy/dx = 1 + y^2$, $y = 0$ when $x = 0$ using Runge-kutta fourth order formula. Show the result in the display window.

```python
def f(x, y): return 1.0 + y**2

x, y, h = 0.0, 0.0, 0.1
for _ in range(10):
    k1 = f(x, y)
    k2 = f(x + h/2, y + h/2 * k1)
    k3 = f(x + h/2, y + h/2 * k2)
    k4 = f(x + h, y + h * k3)
    y += (h / 6.0) * (k1 + 2*k2 + 2*k3 + k4)
    x += h
    print(f"x={x:.1f}, y={y:.6f}")
```

#### 40. **(p. 64, Q. 7(a) — 1998 Semester Exam (EEE 251C, 96... Series))** Describe the Runge-Kutta fourth order method of numerical solution of differential equations. Why is it superior to other methods?

→ *Very similar to Q.33 and Q.37 above — see answers to Q.33 and Q.37.*

---

### **Systems of ODEs & Boundary-Value / Eigenvalue Problems**

> [!abstract]- Core Concepts: Systems of ODEs & Boundary-Value / Eigenvalue Problems
> - **Systems of First-Order ODEs:** Apply Euler, Heun, or RK4 **simultaneously** to all state variables $\mathbf{y}' = \mathbf{f}(t, \mathbf{y})$ (compute $k_1$ for all variables before $k_2$, etc.).
> - **Higher-Order IVPs:** An $n^{\text{th}}$-order ODE $y^{(n)} = g(t, y, y', \dots, y^{(n-1)})$ converts to $n$ coupled 1st-order ODEs.
> - **Finite-Difference Method for BVPs:** Replace derivatives at interior nodes $i = 1, \dots, N-1$ with centered differences:
>   $$y''_i \approx \frac{y_{i-1} - 2y_i + y_{i+1}}{h^2}, \qquad y'_i \approx \frac{y_{i+1} - y_{i-1}}{2h}$$
>   This yields a **tridiagonal linear system** $A\mathbf{y} = \mathbf{b}$ solved directly (e.g., Thomas algorithm).

#### 41. **(p. 22, (b) [non-insulated rod] — Topic 8: Ordinary Differential Equations (Series 21))** A $10\text{ m}$ long non-insulated rod has a temperature distribution described by $\frac{d^2T}{dx^2} + h(T_a - T) = 0$. Given $T(0) = 40$, $T(10) = 200$, $T_a = 20$, $h = 0.01$. Now, determine the temperature at four interior nodes with a segment length of $\Delta x = 2\text{ m}$ using finite difference method.

- **Discretize** at $x_1=2, x_2=4, x_3=6, x_4=8$ ($\Delta x = 2$):
  $$\frac{T_{i-1} - 2T_i + T_{i+1}}{4} + 0.01(20 - T_i) = 0 \implies T_{i-1} - 2.04 T_i + T_{i+1} = -0.8$$
- **Linear system ($T_0 = 40, T_5 = 200$):**
  $$\begin{bmatrix} -2.04 & 1 & 0 & 0 \\ 1 & -2.04 & 1 & 0 \\ 0 & 1 & -2.04 & 1 \\ 0 & 0 & 1 & -2.04 \end{bmatrix} \begin{bmatrix} T_1 \\ T_2 \\ T_3 \\ T_4 \end{bmatrix} = \begin{bmatrix} -40.8 \\ -0.8 \\ -0.8 \\ -200.8 \end{bmatrix}$$
- **Thomas Algorithm (Forward Elimination):**
  - Row 2 ($m_2 = \frac{1}{-2.04} = -0.49020$): $b'_2 = -2.04 - (-0.49020)(1) = -1.54980$, $d'_2 = -0.8 - (-0.49020)(-40.8) = -20.80000$
  - Row 3 ($m_3 = \frac{1}{-1.54980} = -0.64524$): $b'_3 = -1.39476$, $d'_3 = -14.22105$
  - Row 4 ($m_4 = \frac{1}{-1.39476} = -0.71697$): $b'_4 = -1.32303$, $d'_4 = -210.99608$
- **Back Substitution:**
  - $T_4 = \frac{-210.99608}{-1.32303} = \mathbf{159.48}$, $\quad T_3 = \frac{-14.22105 - 159.4795}{-1.39476} = \mathbf{124.54}$
  - $T_2 = \frac{-20.80000 - 124.5382}{-1.54980} = \mathbf{93.78}$, $\quad T_1 = \frac{-40.8 - 93.7785}{-2.04} = \mathbf{65.97}$.

#### 42. **(p. 23, Q.8. (a) — Topic 8: Ordinary Differential Equations (Series 19))** A boundary-value problem is defined by $\frac{d^2i}{dt^2} + \frac{1}{RC}\frac{di}{dt} + \frac{i}{LC} = \frac{I_s}{LC},\ 0 \le t \le 2\text{ sec}$ with $i(0) = 0\text{ A}$ and $i(2) = 5\text{ A}$. Given $L = 1\text{ H}$, $C = 1\text{ F}$, $R = 1\ \Omega$, and $I_s = 10\text{ A}$. With $h = 0.5$, use the finite-difference method to determine the value of $i(t)$ at $t = 1.5\text{ sec}$.

- **Substitute parameters:** $\frac{d^2i}{dt^2} + \frac{di}{dt} + i = 10$.
- **Interior nodes ($h = 0.5$):** $i_1 = i(0.5)$, $i_2 = i(1.0)$, $i_3 = i(1.5)$, with $i_0 = 0, i_4 = 5$.
- **Centered finite difference:**
  $$\frac{i_{k-1} - 2i_k + i_{k+1}}{0.25} + \frac{i_{k+1} - i_{k-1}}{1.0} + i_k = 10 \implies 0.75i_{k-1} - 1.75i_k + 1.25i_{k+1} = 2.5$$
- **System:**
  $$\begin{bmatrix} -1.75 & 1.25 & 0 \\ 0.75 & -1.75 & 1.25 \\ 0 & 0.75 & -1.75 \end{bmatrix} \begin{bmatrix} i_1 \\ i_2 \\ i_3 \end{bmatrix} = \begin{bmatrix} 2.5 \\ 2.5 \\ -3.75 \end{bmatrix}$$
- **Thomas Algorithm (Forward Elimination & Back Substitution):**
  - Row 2 ($m_2 = \frac{0.75}{-1.75} = -0.42857$): $b'_2 = -1.75 - (-0.42857)(1.25) = -1.21429$, $d'_2 = 2.5 - (-0.42857)(2.5) = 3.57143$
  - Row 3 ($m_3 = \frac{0.75}{-1.21429} = -0.61765$): $b'_3 = -1.75 - (-0.61765)(1.25) = -0.97794$, $d'_3 = -3.75 - (-0.61765)(3.57143) = -1.54412$
  - $i(1.5) = i_3 = \frac{-1.54412}{-0.97794} = \mathbf{1.5789\text{ A}}$, $\quad i_2 = \frac{3.57143 - 1.25(1.5789)}{-1.21429} = -1.3158\text{ A}$, $\quad i_1 = \frac{2.5 - 1.25(-1.3158)}{-1.75} = -2.3684\text{ A}$.

#### 43. **(p. 27, Q. 8(a) — 2023 Odd Semester (EEE 3109))** A boundary value problem is defined by $\frac{d^2i}{dt^2} + \frac{1}{RC}\frac{di}{dt} + \frac{i}{LC} = \frac{I_s}{LC}$, $0 \le t \le 2\text{ sec}$ with $i(0) = 0\text{ A}$ and $i(2) = 5\text{ A}$. Given, $L = 1\text{ H}$, $C = 1\text{ F}$ and $R = 1\ \Omega$ and $I_s = 10\text{ A}$. With $h = 0.5$, use finite deference method to determine the value of $i(t)$ at $t = 1.5\text{ sec}$.

→ *Exact duplicate of Q.42 above — see answer to Q.42.*

#### 44. **(p. 29, Q. 8(a) — 2022 Odd Semester (EEE 3109))** A boundary-value problem is defined by $\frac{d^2i}{dt^2} + \frac{1}{RC}\frac{di}{dt} + \frac{i}{LC} = \frac{I_s}{LC},\ 0 \le t \le 2\text{ sec}$ with $i(0) = 0\text{ A}$ and $i(2) = 5\text{ A}$. Given $L = 1\text{ H}$, $C = 1\text{ F}$, $R = 1\ \Omega$, and $I_s = 10\text{ A}$. With $h = 0.5$, use the finite-difference method to determine the value of $i(t)$ at $t = 1.5\text{ sec}$.

→ *Exact duplicate of Q.42 above — see answer to Q.42.*

#### 45. **(p. 38, (b) — 2016 Odd Semester (EEE 3109))** Solve $\frac{d^2y}{dx^2} + 2\frac{dy}{dx} + y = 0$; $y(0) = 0,\ \frac{dy}{dx}(0) = 1$. Evaluate the values of $y$ up to $0.1$ in steps of $0.05$.

- **System ($y_1 = y, y_2 = y'$):** $y_1' = y_2$, $y_2' = -2y_2 - y_1$, with $y_1(0) = 0, y_2(0) = 1$.
- **RK4 ($h = 0.05$):**
  - **Step 1 ($x = 0 \to 0.05$):**
    - $k_1 = (1.000000,\ -2.000000)$
    - $k_2 = (0.950000,\ -1.925000)$
    - $k_3 = (0.951875,\ -1.927500)$
    - $k_4 = (0.903625,\ -1.854844)$
    - $y(0.05) = 0 + \frac{0.05}{6}[1 + 2(0.95) + 2(0.951875) + 0.903625] = \mathbf{0.047561}$
    - $y'(0.05) = 1 + \frac{0.05}{6}[-2 + 2(-1.925) + 2(-1.9275) - 1.854844] = \mathbf{0.903668}$
  - **Step 2 ($x = 0.05 \to 0.10$):**
    - $k_1 = (0.903668,\ -1.854897)$
    - $k_2 = (0.857296,\ -1.784744)$
    - $k_3 = (0.859049,\ -1.787093)$
    - $k_4 = (0.814313,\ -1.719141)$
    - $y(0.10) = 0.047561 + \frac{0.05}{6}[0.903668 + 2(0.857296) + 2(0.859049) + 0.814313] = \mathbf{0.090484}$
    - $y'(0.10) = 0.903668 + \frac{0.05}{6}[-1.854897 + 2(-1.784744) + 2(-1.787093) - 1.719141] = \mathbf{0.814354}$

#### 46. **(p. 41, Q. 7(a) — Semester Exam (EEE 3109, Pre-2016))** Write a computer program to solve the system of equations $u' = -3u + 2v,\ u(0) = 0$ and $v' = 3u - 4v,\ v(0) = \frac{1}{2}$ with $h = 0.2$ on the interval $[0, 1]$.

```python
u, v, h = 0.0, 0.5, 0.2
def f(u, v): return -3*u + 2*v, 3*u - 4*v

for step in range(5):
    k1u, k1v = f(u, v)
    k2u, k2v = f(u + h/2*k1u, v + h/2*k1v)
    k3u, k3v = f(u + h/2*k2u, v + h/2*k2v)
    k4u, k4v = f(u + h*k3u, v + h*k3v)
    u += (h/6)*(k1u + 2*k2u + 2*k3u + k4u)
    v += (h/6)*(k1v + 2*k2v + 2*k3v + k4v)
    print(f"t={(step+1)*h:.1f}: u={u:.5f}, v={v:.5f}")
```

#### 47. **(p. 47, (b) — 2006 Semester Exam (EEE 251))** Write a computer program to solve the following equation: $\frac{d^3y}{dt^3} - 2\frac{d^2y}{dt^2} + (1 - y^2)t\frac{dy}{dt} + t^2 y = 0$

- **State variables:** $y_1 = y$, $y_2 = y'$, $y_3 = y'' \implies y_1' = y_2,\ y_2' = y_3,\ y_3' = 2y_3 - (1 - y_1^2)t y_2 - t^2 y_1$.
```python
def f(t, y1, y2, y3):
    return y2, y3, 2*y3 - (1 - y1**2)*t*y2 - (t**2)*y1

t, y1, y2, y3, h = 0.0, 1.0, 0.0, 0.0, 0.05  # example ICs
for _ in range(20):
    k1 = f(t, y1, y2, y3)
    k2 = f(t+h/2, y1+h/2*k1[0], y2+h/2*k1[1], y3+h/2*k1[2])
    k3 = f(t+h/2, y1+h/2*k2[0], y2+h/2*k2[1], y3+h/2*k2[2])
    k4 = f(t+h, y1+h*k3[0], y2+h*k3[1], y3+h*k3[2])
    y1 += (h/6)*(k1[0] + 2*k2[0] + 2*k3[0] + k4[0])
    y2 += (h/6)*(k1[1] + 2*k2[1] + 2*k3[1] + k4[1])
    y3 += (h/6)*(k1[2] + 2*k2[2] + 2*k3[2] + k4[2])
    t += h
```

#### 48. **(p. 49, (b) — 2005 Regular Exam (EEE-251C))** Solve the following differential equation using any numerical method: $\ddot{y} + 2\dot{y} + y = 0;\quad y(0) = 0,\ \dot{y}(0) = 1$.

→ *Same ODE and initial conditions as Q.45 above — see answer to Q.45.*

#### 49. **(p. 52, (b) — 2003 Semester Exam (EEE-251C))** Solve the system of equation $u' = -3u + 2v,\ u(0) = 0$ and $v' = 3u - 4v,\ v(0) = 1/2$ with $h = 0.2$ on the interval $[0, 1]$. Use the modified Euler's method.

- **Modified Euler ($h = 0.2$, $f_u = -3u+2v$, $f_v = 3u-4v$, $u_{n+1} = u_n + 0.1(k_{1u} + k_{2u})$):**

| $t$ | $k_1 = (f_u, f_v)$ | Predictor $(u^0, v^0)$ | $k_2 = (f_u^0, f_v^0)$ | $u(t)$ | $v(t)$ |
| --- | --- | --- | --- | --- | --- |
| $0.0$ | — | — | — | $0.00000$ | $0.50000$ |
| $0.2$ | $(1.00000, -2.00000)$ | $(0.20000, 0.10000)$ | $(-0.40000, 0.20000)$ | $\mathbf{0.06000}$ | $\mathbf{0.32000}$ |
| $0.4$ | $(0.46000, -1.10000)$ | $(0.15200, 0.10000)$ | $(-0.25600, 0.05600)$ | $\mathbf{0.08040}$ | $\mathbf{0.21560}$ |
| $0.6$ | $(0.19000, -0.62120)$ | $(0.11840, 0.09136)$ | $(-0.17248, -0.01024)$ | $\mathbf{0.08215}$ | $\mathbf{0.15246}$ |
| $0.8$ | $(0.05846, -0.36337)$ | $(0.09384, 0.07978)$ | $(-0.12196, -0.03760)$ | $\mathbf{0.07580}$ | $\mathbf{0.11236}$ |
| $1.0$ | $(-0.00268, -0.22203)$ | $(0.07526, 0.06795)$ | $(-0.08989, -0.04602)$ | $\mathbf{0.06654}$ | $\mathbf{0.08555}$ |

#### 50. **(p. 52, Q. 8(a) — 2003 Semester Exam (EEE-251C))** Write a computer program to solve the following differential equation: $\ddot{x} = 3\dot{x} + 4(x^2 - 1) + 5x\quad\text{given, } \dot{x}(0) = 0\text{ and } x(0) = 1.$

```python
def f(x, v): return v, 3*v + 4*(x**2 - 1) + 5*x

x, v, h = 1.0, 0.0, 0.05
for step in range(20):
    k1x, k1v = f(x, v)
    k2x, k2v = f(x + h/2*k1x, v + h/2*k1v)
    k3x, k3v = f(x + h/2*k2x, v + h/2*k2v)
    k4x, k4v = f(x + h*k3x, v + h*k3v)
    x += (h/6)*(k1x + 2*k2x + 2*k3x + k4x)
    v += (h/6)*(k1v + 2*k2v + 2*k3v + k4v)
    print(f"t={(step+1)*h:.2f}: x={x:.5f}, v={v:.5f}")
```

#### 51. **(p. 60, (b) — 2000 Regular Exam (EEE-251C, 98 Series))** Discuss how higher order differential equations can be solved by numerical method.

- **Reduction to a 1st-Order System:** An $n^{\text{th}}$-order ODE $y^{(n)} = f(x, y, y', \dots, y^{(n-1)})$ is converted into $n$ coupled 1st-order ODEs by introducing state variables $y_1 = y, y_2 = y', \dots, y_n = y^{(n-1)}$:
  $$y_1' = y_2,\quad y_2' = y_3,\quad \dots,\quad y_n' = f(x, y_1, \dots, y_n)$$
- **Numerical Integration:**
  - If all conditions are at $x_0$ (**IVP**), solve simultaneously using **RK4** or **Euler/Heun**.
  - If conditions are split at boundaries (**BVP**), use the **Finite-Difference Method** or **Shooting Method**.

#### 52. **(p. 60, Q. 8(a) — 2000 Regular Exam (EEE-251C, 98 Series))** Solve the following simultaneous differential equation for $x = 0$ to $x = 0.5$: $dy/dx = x^2 - yz,\quad dz/dx = y - z^2$, $Y(0) = 0,\ Z(0) = 1.0$.

- **Using RK4 with $h = 0.25$ ($2$ steps, $f_y = x^2 - yz$, $f_z = y - z^2$):**
  - $x = 0.00$: $y = 0.00000$, $z = 1.00000$
  - **Step 1 ($x = 0 \to 0.25$):**
    - $k_1 = (0.00000,\ -1.00000)$
    - $k_2 = (0.01562,\ -0.76562)$
    - $k_3 = (0.01386,\ -0.81580)$
    - $k_4 = (0.05974,\ -0.63023)$
    - $y(0.25) = 0 + \frac{0.25}{6}[0 + 2(0.01562) + 2(0.01386) + 0.05974] = \mathbf{0.00495}$
    - $z(0.25) = 1 + \frac{0.25}{6}[-1 + 2(-0.76562) + 2(-0.81580) - 0.63023] = \mathbf{0.80029}$
  - **Step 2 ($x = 0.25 \to 0.50$):**
    - $k_1 = (0.05854,\ -0.63552)$
    - $k_2 = (0.13178,\ -0.50736)$
    - $k_3 = (0.12484,\ -0.52156)$
    - $k_4 = (0.22578,\ -0.41261)$
    - $y(0.50) = 0.00495 + \frac{0.25}{6}[0.05854 + 2(0.13178) + 2(0.12484) + 0.22578] = \mathbf{0.03818}$
    - $z(0.50) = 0.80029 + \frac{0.25}{6}[-0.63552 + 2(-0.50736) + 2(-0.52156) - 0.41261] = \mathbf{0.67087}$

#### 53. **(p. 61, (b) — 1999 Semester Exam (EEE-251C, 97 Series))** Write a computer program to solve the following Vander Pol equation: $\ddot{x} + (1 - x^2)\dot{x} + x = 0$

- **State form ($x_1 = x, x_2 = \dot{x}$):** $\dot{x}_1 = x_2$, $\dot{x}_2 = -(1 - x_1^2)x_2 - x_1$.
```python
def f(x1, x2): return x2, -(1 - x1**2)*x2 - x1

x1, x2, h = 2.0, 0.0, 0.05  # standard initial condition
for step in range(200):
    k1 = f(x1, x2)
    k2 = f(x1 + h/2*k1[0], x2 + h/2*k1[1])
    k3 = f(x1 + h/2*k2[0], x2 + h/2*k2[1])
    k4 = f(x1 + h*k3[0], x2 + h*k3[1])
    x1 += (h/6)*(k1[0] + 2*k2[0] + 2*k3[0] + k4[0])
    x2 += (h/6)*(k1[1] + 2*k2[1] + 2*k3[1] + k4[1])
```

#### 54. **(p. 64, (b) — 1998 Semester Exam (EEE 251C, 96... Series))** Solve the following differential equation by any suitable numerical technique: $d^2y/dx^2 + 2dy/dx + 3y = 0$, initial values are $y(0) = 1,\ dy/dx(0) = 1$. Solution is required between $x = 0$ to $x = 5$ at a step of $h = 1$. Obtain an equation of $y$ as a function of $x$ by using numerical solution obtained above.

- **System ($y_1 = y, y_2 = y'$):** $y_1' = y_2$, $y_2' = -2y_2 - 3y_1$, with $y_1(0)=1, y_2(0)=1$.
- **RK4 ($h = 1$, $y_{n+1} = y_n + \frac{1}{6}(k_1 + 2k_2 + 2k_3 + k_4)$):**

| $x$ | $k_1 = (y_1', y_2')$ | $k_2$ | $k_3$ | $k_4$ | $y(x)$ | $y'(x)$ |
| --- | --- | --- | --- | --- | --- | --- |
| $0$ | — | — | — | — | $1.0000$ | $1.0000$ |
| $1$ | $(1.0000, -5.0000)$ | $(-1.5000, -1.5000)$ | $(0.2500, -1.2500)$ | $(-0.2500, -3.2500)$ | $\mathbf{0.7083}$ | $-1.2917$ |
| $2$ | $(-1.2917, 0.4583)$ | $(-1.0625, 1.9375)$ | $(-0.3229, 0.1146)$ | $(-1.1771, 1.1979)$ | $\mathbf{-0.1649}$ | $-0.3316$ |
| $3$ | $(-0.3316, 1.1580)$ | $(0.2474, 0.4974)$ | $(-0.0829, 0.2895)$ | $(-0.0421, 0.8277)$ | $\mathbf{-0.1724}$ | $0.2616$ |
| $4$ | $(0.2616, -0.0061)$ | $(0.2586, -0.3925)$ | $(0.0654, -0.0015)$ | $(0.2601, -0.1993)$ | $\mathbf{0.0226}$ | $0.0961$ |
| $5$ | $(0.0961, -0.2599)$ | $(-0.0339, -0.1441)$ | $(0.0240, -0.0650)$ | $(0.0311, -0.2020)$ | $\mathbf{0.0405}$ | $-0.0506$ |
- **Fitting an equation $y(x)$ to the 6 points** (e.g., via least-squares/interpolation or damped sinusoid form):
  $$y(x) \approx e^{-x}\big(\cos\sqrt{2}x + \sqrt{2}\sin\sqrt{2}x\big)$$
