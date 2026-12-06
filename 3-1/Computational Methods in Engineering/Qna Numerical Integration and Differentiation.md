# EEE 3109 — Numerical Integration and Differentiation (QnA)

**Syllabus:** Newton methods, Trapezoidal method, Simpson's methods, Romberg integration, Double integration, Boole's method.

> **Questions:** [[Q Numerical Integration and Differentiation]]

---

### **Numerical Differentiation (Finite Differences & Richardson Extrapolation)**

> [!abstract]- Core Concepts: Numerical Differentiation (Finite Differences & Richardson Extrapolation)
> - **Finite Difference Approximations (1st Derivative):**
>   - **Forward ($O(h)$):** $f'(x_i) \approx \frac{f(x_{i+1}) - f(x_i)}{h}$
>   - **Backward ($O(h)$):** $f'(x_i) \approx \frac{f(x_i) - f(x_{i-1})}{h}$
>   - **Centered ($O(h^2)$):** $f'(x_i) \approx \frac{f(x_{i+1}) - f(x_{i-1})}{2h}$ (most accurate for same $h$)
> - **2nd Derivative (Centered, $O(h^2)$):** $f''(x_i) \approx \frac{f(x_{i+1}) - 2f(x_i) + f(x_{i-1})}{h^2}$
> - **Newton's Forward Difference Differentiation ($u = \frac{x - x_0}{h}$):**
>   - $f'(x) = \frac{1}{h}\left[\Delta y_0 + \frac{2u-1}{2}\Delta^2 y_0 + \frac{3u^2-6u+2}{6}\Delta^3 y_0 + \dots\right]$
>   - $f''(x) = \frac{1}{h^2}\left[\Delta^2 y_0 + (u-1)\Delta^3 y_0 + \frac{6u^2-18u+11}{12}\Delta^4 y_0 + \dots\right]$
> - **Limitations:** Numerical differentiation **amplifies measurement/round-off noise** (because dividing small noisy differences by small $h$ magnifies error).

#### 1. **(p. 20, (c) — Topic 7: Numerical Integration & Differentiation (Series 18))** The distance travelled by an electron inside a conductor in different times are given below. Find out the acceleration of the electron at $t = 0.25\text{ s}$ using a suitable Newton difference method.

| $t$ | 0.00 | 0.10 | 0.20 | 0.30 | 0.40 | 0.50 | 0.60 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $x$ | 2.01 | 2.19 | 2.29 | 2.39 | 2.45 | 3.38 | 3.31 |

- **Step size:** $h = 0.10\text{ s}$. Choose $t_0 = 0.20\text{ s}$ so $u = \frac{0.25 - 0.20}{0.10} = 0.5$.
- **Forward difference table starting at $t_0 = 0.20$:**

| $t$ | $x$ | $\Delta x$ | $\Delta^2 x$ | $\Delta^3 x$ | $\Delta^4 x$ |
| --- | --- | --- | --- | --- | --- |
| $0.20$ | $2.29$ | $0.10$ | $-0.04$ | $0.91$ | $-2.78$ |
| $0.30$ | $2.39$ | $0.06$ | $0.87$ | $-1.87$ | |
| $0.40$ | $2.45$ | $0.93$ | $-1.00$ | | |
| $0.50$ | $3.38$ | $-0.07$ | | | |
| $0.60$ | $3.31$ | | | | |

- **Newton's forward difference formula for $2^{\text{nd}}$ derivative:**
  $$a(t) = \frac{d^2x}{dt^2} \approx \frac{1}{h^2}\left[\Delta^2 x_0 + (u - 1)\Delta^3 x_0 + \frac{6u^2 - 18u + 11}{12}\Delta^4 x_0\right]$$
- **Substituting $u = 0.5$, $h = 0.10$:**
  - Using up to $\Delta^3 x_0$:
    $$a(0.25) = \frac{1}{0.10^2}\big[-0.04 + (0.5 - 1)(0.91)\big] = \frac{-0.04 - 0.455}{0.01} = \mathbf{-49.5\text{ units/s}^2}$$
  - *(Note: Including $\Delta^4 x_0$ with $\frac{6(0.5)^2 - 18(0.5) + 11}{12} = \frac{3.5}{12} = 0.2917$ gives $\frac{1}{0.01}[-0.495 + 0.2917(-2.78)] = -130.58\text{ units/s}^2$ due to the sharp jump at $t=0.50$, which amplifies high-order differences.)*

#### 2. **(p. 21, (c) — Topic 7: Numerical Integration & Differentiation (Series 18))** Why are numerical differentiation and integration used for solving electrical engineering problem?

- **Experimental / Discrete Data:** Sensor measurements (e.g., $v(t)$, $i(t)$ from oscilloscopes or data loggers) are available only as discrete tables, not closed-form equations.
- **Non-integrable / Complex Functions:** Many EEE integrals (e.g., RMS of non-sinusoidal waveforms, nonlinear magnetic flux linkage $\int L(i)\,di$, Gaussian error functions) have no analytical antiderivative.
- **Real-time & Circuit Modeling:** Differentiating capacitor voltage ($i = C\frac{dv}{dt}$) or inductor current ($v = L\frac{di}{dt}$), and integrating power ($E = \int p(t)\,dt$) or charge ($q = \int i\,dt$) in DSPs/microcontrollers requires discrete numerical formulas.

#### 3. **(p. 26, (b) — 2023 Odd Semester (EEE 3109))** State the formulas for forward, backward, and centered divided differences for the first derivative and analyze which one of them offers the least amount of error for the same step size.

- **Formulas:**
  1. **Forward difference:** $f'(x_i) = \frac{f(x_{i+1}) - f(x_i)}{h} - \frac{h}{2}f''(\xi) \implies \text{Error } O(h)$
  2. **Backward difference:** $f'(x_i) = \frac{f(x_i) - f(x_{i-1})}{h} + \frac{h}{2}f''(\xi) \implies \text{Error } O(h)$
  3. **Centered difference:** $f'(x_i) = \frac{f(x_{i+1}) - f(x_{i-1})}{2h} - \frac{h^2}{6}f'''(\xi) \implies \text{Error } O(h^2)$
- **Error Analysis (via Taylor Series):**
  - Subtracting $f(x_i - h) = f(x_i) - hf'(x_i) + \frac{h^2}{2}f''(x_i) - \frac{h^3}{6}f'''(x_i) + \dots$ from $f(x_i + h) = f(x_i) + hf'(x_i) + \frac{h^2}{2}f''(x_i) + \frac{h^3}{6}f'''(x_i) + \dots$ cancels the even-order $h^2 f''(x_i)$ term.
  - Therefore, **centered divided difference** offers the **least truncation error** ($O(h^2)$ vs. $O(h)$) for the same step size $h$.

#### 4. **(p. 29, (c) — 2022 Odd Semester (EEE 3109))** **[figure Involved]** The switch of the following circuit is closed at $t = 0$. After closing the switch, recorded voltages across the capacitor for different times are tabulated as follows. Find the source voltage at $t = 10\text{ sec}$.

| $t$: sec | 0 | 2 | 4 | 6 | 8 | 10 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $v_c(t)$: volt | 0 | 10 | 20 | 35 | 50 | 65 | 50 |

![[attachments/fig_p29_c.png]]

- **From the circuit:** $R = 10\ \Omega$, $C = \frac{1}{20}\text{ F} = 0.05\text{ F}$. By KVL:
  $$v_s = iR + v_c(t) = RC\frac{dv_c}{dt} + v_c(t) = 0.5\frac{dv_c}{dt} + v_c(t)$$
- **At $t = 10\text{ s}$ ($h = 2\text{ s}$, $v_c(10) = 65\text{ V}$):**
  - Using **Centered Difference:** $\frac{dv_c}{dt}\big|_{10} \approx \frac{v_c(12) - v_c(8)}{2(2)} = \frac{50 - 50}{4} = 0\text{ V/s} \implies v_s = 0.5(0) + 65 = \mathbf{65\text{ V}}$
  - *(Note: Using Backward Difference $\frac{65 - 50}{2} = 7.5\text{ V/s}$ gives $v_s = 0.5(7.5) + 65 = 68.75\text{ V}$, which avoids the anomalous drop at $t=12$.)*

#### 5. **(p. 31, (b) — 2020 Odd Semester (EEE 3109))** **[figure Involved]** The switch in the following circuit is closed at $t = 0$. After closing the switch, recorder currents for different times are tabulated as follows. Obtain the source voltage at time $t = 2\text{ sec}$ using suitable numerical method.

| $t\text{(sec)}$ | 0 | 2 | 4 | 6 | 8 |
| --- | --- | --- | --- | --- | --- |
| $I\text{(Amp)}$ | 0 | 0.632 | 0.864 | 0.992 | 0.174 |

![[attachments/fig_p31_b.png]]

- **From the circuit:** $R = 5\ \Omega$, $L = 15\text{ H}$. By KVL:
  $$V = I R + L\frac{dI}{dt} = 5I + 15\frac{dI}{dt}$$
- **Centered difference at $t = 2\text{ s}$ ($h = 2\text{ s}$, $I(2) = 0.632\text{ A}$):**
  $$\frac{dI}{dt}\bigg|_{t=2} \approx \frac{I(4) - I(0)}{2(2)} = \frac{0.864 - 0}{4} = 0.216\text{ A/s}$$
- **Source voltage:**
  $$V = 5(0.632) + 15(0.216) = 3.16 + 3.24 = \mathbf{6.4\text{ V}}$$

#### 6. **(p. 31, (c) — 2020 Odd Semester (EEE 3109))** The input of a differentiator circuit is given by $g(x) = x^3 + 3x$. Calculate the output at $x = 2$ for $h = 0.1$ by using forward and central difference quotient and compare the results.

- **Function values:** $g(1.9) = 12.559$, $g(2.0) = 14.0$, $g(2.1) = 15.561$.
- **Exact derivative:** $g'(x) = 3x^2 + 3 \implies g'(2) = \mathbf{15}$.
- **Forward difference:**
  $$g'(2) \approx \frac{g(2.1) - g(2.0)}{0.1} = \frac{15.561 - 14.0}{0.1} = \mathbf{15.61} \quad (\text{Error} = 0.61,\ 4.07\%)$$
- **Central difference:**
  $$g'(2) \approx \frac{g(2.1) - g(1.9)}{2(0.1)} = \frac{15.561 - 12.559}{0.2} = \mathbf{15.01} \quad (\text{Error} = 0.01,\ 0.067\%)$$
- **Comparison:** Central difference ($O(h^2)$) is **61 times more accurate** than forward difference ($O(h)$).

#### 7. **(p. 31, (d) — 2020 Odd Semester (EEE 3109))** Current $i_L$ through an inductor is tabulated as follows. Find the voltage across the inductor using a numerical Simpson's 1/3 technique. Assume $1\text{ mH}$ inductance.

| $\omega t$ | 0.25 | 0.26 | 0.27 | 0.28 | 0.29 |
| --- | --- | --- | --- | --- | --- |
| $i_L$ | 0.2474 | 0.2571 | 0.2667 | 0.2764 | 0.2860 |

- **Note on problem statement:** Inductor voltage is $v_L = L\frac{di_L}{dt}$ (differentiation, not integration). Since the question explicitly asks for Simpson's 1/3 technique, we show both the numerical derivative (physical voltage) and the Simpson's 1/3 integral (in case $i_L$ vs $\omega t$ was intended to be integrated as $\int i_L\,d(\omega t)$):
  - **Physical Inductor Voltage (via Centered Difference at midpoint $\omega t = 0.27$, $h = 0.01$):**
    $$\frac{di_L}{d(\omega t)}\bigg|_{0.27} \approx \frac{0.2764 - 0.2571}{2(0.01)} = 0.965\text{ A/rad} \implies v_L = L\omega\frac{di_L}{d(\omega t)} = (10^{-3})(0.965)\omega = \mathbf{0.965\ \omega\text{ mV}}$$
  - **Simpson's 1/3 Integral (if evaluating $L \int_{0.25}^{0.29} i_L\,d(\omega t)$):**
    $$I = \frac{0.01}{3}\big[0.2474 + 4(0.2571) + 2(0.2667) + 4(0.2764) + 0.2860\big] = 0.0106693$$
    $$\implies L \cdot I = 10^{-3} \times 0.0106693 = \mathbf{1.067 \times 10^{-5}\text{ V}\cdot\text{rad}}$$

#### 8. **(p. 31, Q. 6(a) — 2020 Odd Semester (EEE 3109))** How to obtain the numerical differentiation from interpolation formula?

- **Steps:**
  1. Fit an interpolating polynomial $P_n(x)$ (such as **Newton's Forward Difference** formula) through the tabulated data points $(x_0, y_0), (x_1, y_1), \dots, (x_n, y_n)$:
     $$y(x) \approx y_0 + u\Delta y_0 + \frac{u(u-1)}{2!}\Delta^2 y_0 + \frac{u(u-1)(u-2)}{3!}\Delta^3 y_0 + \dots, \quad u = \frac{x - x_0}{h}$$
  2. Differentiate $P_n(x)$ with respect to $x$ using the chain rule $\frac{dy}{dx} = \frac{dy}{du}\cdot\frac{du}{dx} = \frac{1}{h}\frac{dy}{du}$:
     $$y'(x) \approx \frac{1}{h}\left[\Delta y_0 + \frac{2u-1}{2}\Delta^2 y_0 + \frac{3u^2-6u+2}{6}\Delta^3 y_0 + \dots\right]$$
  3. Differentiate again for higher-order derivatives:
     $$y''(x) \approx \frac{1}{h^2}\left[\Delta^2 y_0 + (u-1)\Delta^3 y_0 + \frac{6u^2-18u+11}{12}\Delta^4 y_0 + \dots\right]$$

#### 9. **(p. 33, Q. 7(a) — 2018 Odd Semester (EEE 3109))** How does the numerical differentiation obtain from interpolation formula? Explain.

→ *Very similar to Q.8 above — see answer to Q.8.*

#### 10. **(p. 35, (b) — 2017 Odd Semester (EEE 3109))** Write down six numerical differentiation formula.

1. **Forward difference (1st derivative, $O(h)$):** $f'(x_i) \approx \frac{f(x_{i+1}) - f(x_i)}{h}$
2. **Backward difference (1st derivative, $O(h)$):** $f'(x_i) \approx \frac{f(x_i) - f(x_{i-1})}{h}$
3. **Centered difference (1st derivative, $O(h^2)$):** $f'(x_i) \approx \frac{f(x_{i+1}) - f(x_{i-1})}{2h}$
4. **3-point Forward difference (1st derivative, $O(h^2)$):** $f'(x_i) \approx \frac{-f(x_{i+2}) + 4f(x_{i+1}) - 3f(x_i)}{2h}$
5. **Centered difference (2nd derivative, $O(h^2)$):** $f''(x_i) \approx \frac{f(x_{i+1}) - 2f(x_i) + f(x_{i-1})}{h^2}$
6. **Centered difference (3rd derivative, $O(h^2)$):** $f'''(x_i) \approx \frac{f(x_{i+2}) - 2f(x_{i+1}) + 2f(x_{i-1}) - f(x_{i-2})}{2h^3}$

#### 11. **(p. 35, (c) — 2017 Odd Semester (EEE 3109))** **[figure Involved]** The switch in the following circuit is closed at $t = 0$. After closing the switch, recorded currents for different times are tabulated as follows. Obtain the source voltage at time $t = 2$ second using numerical method.

| $t\text{(sec)}$ | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| $I\text{(amp)}$ | 0 | 0.391 | 0.632 | 0.776 | 0.864 |

![[attachments/fig_p35_c_4.png]]

- **From the circuit:** $R = 10\ \Omega$, $L = 20\text{ H}$. By KVL: $V_s = IR + L\frac{dI}{dt} = 10I + 20\frac{dI}{dt}$.
- **Centered difference at $t = 2\text{ s}$ ($h = 1\text{ s}$, $I(2) = 0.632\text{ A}$):**
  $$\frac{dI}{dt}\bigg|_{t=2} \approx \frac{I(3) - I(1)}{2(1)} = \frac{0.776 - 0.391}{2} = 0.1925\text{ A/s}$$
- **Source voltage:**
  $$V_s = 10(0.632) + 20(0.1925) = 6.32 + 3.85 = \mathbf{10.17\text{ V}}$$

#### 12. **(p. 35, Q. 5(a) — 2017 Odd Semester (EEE 3109))** Derive a second derivative formula for numerical differentiation.

- **Taylor series expansions about $x_i$:**
  $$f(x_{i+1}) = f(x_i) + hf'(x_i) + \frac{h^2}{2!}f''(x_i) + \frac{h^3}{3!}f'''(x_i) + \frac{h^4}{4!}f^{(4)}(x_i) + \dots$$
  $$f(x_{i-1}) = f(x_i) - hf'(x_i) + \frac{h^2}{2!}f''(x_i) - \frac{h^3}{3!}f'''(x_i) + \frac{h^4}{4!}f^{(4)}(x_i) - \dots$$
- **Adding the two equations:** The odd-order terms ($hf', \frac{h^3}{6}f'''$) cancel out:
  $$f(x_{i+1}) + f(x_{i-1}) = 2f(x_i) + h^2 f''(x_i) + O(h^4)$$
- **Solving for $f''(x_i)$:**
  $$f''(x_i) = \frac{f(x_{i+1}) - 2f(x_i) + f(x_{i-1})}{h^2} + O(h^2)$$

#### 13. **(p. 35, Q. 7(a) — 2017 Odd Semester (EEE 3109))** Prove that, central difference approach to approximate the first derivative of a function has better result than both forward and backward difference approaches.

→ *Very similar to Q.3 above — see answer to Q.3.*

#### 14. **(p. 38, (b) — 2016 Odd Semester (EEE 3109))** How to obtain numerical differentiation from interpolation formula? The distances travelled by a rocket at different times are given below. Estimate the rocket's velocity and acceleration at $t = 3\text{ sec}$.

| $t$ | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| $s$ | 0 | 3 | 7 | 15 | 38 | 50 |

- **First part (interpolation differentiation):** → *See Q.8 above.*
- **At $t = 3\text{ s}$ ($h = 1\text{ s}$) using centered difference:**
  - **Velocity:** $v(3) = \frac{ds}{dt}\big|_3 \approx \frac{s(4) - s(2)}{2(1)} = \frac{38 - 7}{2} = \mathbf{15.5\text{ units/s}}$
  - **Acceleration:** $a(3) = \frac{d^2s}{dt^2}\big|_3 \approx \frac{s(4) - 2s(3) + s(2)}{1^2} = \frac{38 - 2(15) + 7}{1} = \mathbf{15\text{ units/s}^2}$

#### 15. **(p. 40, Q. 4(a) — Semester Exam (EEE 3109, Pre-2016))** A jet fighter's position on an aircraft carrier's runway was timed during landing, where $x$ is the distance from the end of the carrier. Estimate velocity and acceleration using numerical differentiation.

| $t$, sec | 0 | 0.52 | 1.04 | 1.75 | 2.37 | 3.25 | 3.83 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $x$, meter | 153 | 185 | 210 | 249 | 261 | 271 | 273 |

- Since the time intervals $\Delta t_i = t_{i+1} - t_i$ are **unequally spaced**, we use **divided differences** (or 2nd-order Lagrange interpolation differentiation for interior points):
  - **Velocity $v_i \approx \frac{x_{i+1} - x_{i-1}}{t_{i+1} - t_{i-1}}$ (or forward/backward at endpoints):**
    - $t = 0$: $v \approx \frac{185 - 153}{0.52 - 0} = \mathbf{61.54\text{ m/s}}$
    - $t = 0.52$: $v \approx \frac{210 - 153}{1.04 - 0} = \mathbf{54.81\text{ m/s}}$
    - $t = 1.04$: $v \approx \frac{249 - 185}{1.75 - 0.52} = \mathbf{52.03\text{ m/s}}$
    - $t = 1.75$: $v \approx \frac{261 - 210}{2.37 - 1.04} = \mathbf{38.35\text{ m/s}}$
    - $t = 2.37$: $v \approx \frac{271 - 249}{3.25 - 1.75} = \mathbf{14.67\text{ m/s}}$
    - $t = 3.25$: $v \approx \frac{273 - 261}{3.83 - 2.37} = \mathbf{8.22\text{ m/s}}$
    - $t = 3.83$: $v \approx \frac{273 - 271}{3.83 - 3.25} = \mathbf{3.45\text{ m/s}}$
  - **Acceleration $a_i = 2 \cdot f[t_{i-1}, t_i, t_{i+1}]$ (2nd divided difference $\times 2$):**
    - At $t = 0.52$: $a \approx 2\frac{\frac{210-185}{1.04-0.52} - \frac{185-153}{0.52-0}}{1.04 - 0} = \mathbf{-25.89\text{ m/s}^2}$
    - At $t = 1.04$: $a \approx 2\frac{\frac{249-210}{1.75-1.04} - \frac{210-185}{1.04-0.52}}{1.75 - 0.52} = \mathbf{11.14\text{ m/s}^2}$
    - At $t = 1.75$: $a \approx 2\frac{\frac{261-249}{2.37-1.75} - \frac{249-210}{1.75-1.04}}{2.37 - 1.04} = \mathbf{-53.50\text{ m/s}^2}$
    - At $t = 2.37$: $a \approx 2\frac{\frac{271-261}{3.25-2.37} - \frac{261-249}{2.37-1.75}}{3.25 - 1.75} = \mathbf{-10.65\text{ m/s}^2}$
    - At $t = 3.25$: $a \approx 2\frac{\frac{273-271}{3.83-3.25} - \frac{271-261}{3.25-2.37}}{3.83 - 2.37} = \mathbf{-10.84\text{ m/s}^2}$

#### 16. **(p. 42, Q. 4(a) — 2008 Semester Exam (EEE 251))** A plane is being tracked by a radar and data is taken every second in polar co-ordinates $\theta$ and $r$. At $103$ seconds, use the centered finite difference to find $v$ and $a$ given by $\vec{v} = \dot{r}\hat{a}_r + r\dot{\theta}\hat{a}_\theta$ and $a = (\ddot{r} - r\dot{\theta}^2)\hat{a}_r + (r\ddot{\theta} + 2\dot{r}\dot{\theta})\hat{a}_\theta$.

| $t\text{(sec)}$ | 101 | 102 | 103 | 104 | 105 | 106 |
| --- | --- | --- | --- | --- | --- | --- |
| $\theta\text{(rad)}$ | 0.72 | 0.70 | 0.68 | 0.67 | 0.66 | 0.65 |
| $r\text{(ft)}$ | 5370 | 5560 | 5800 | 6030 | 6240 | 6350 |

- **At $t = 103\text{ s}$ ($h = 1\text{ s}$, $r = 5800\text{ ft}$):**
  - $\dot{r} \approx \frac{6030 - 5560}{2} = \mathbf{235\text{ ft/s}}$
  - $\ddot{r} \approx \frac{6030 - 2(5800) + 5560}{1^2} = \mathbf{-10\text{ ft/s}^2}$
  - $\dot{\theta} \approx \frac{0.67 - 0.70}{2} = \mathbf{-0.015\text{ rad/s}}$
  - $\ddot{\theta} \approx \frac{0.67 - 2(0.68) + 0.70}{1^2} = \mathbf{0.01\text{ rad/s}^2}$
- **Velocity & Acceleration:**
  - $\vec{v} = 235\hat{a}_r + 5800(-0.015)\hat{a}_\theta = \mathbf{235\hat{a}_r - 87\hat{a}_\theta\text{ ft/s}}$
  - $\vec{a} = [-10 - 5800(-0.015)^2]\hat{a}_r + [5800(0.01) + 2(235)(-0.015)]\hat{a}_\theta = \mathbf{-11.305\hat{a}_r + 50.95\hat{a}_\theta\text{ ft/s}^2}$

#### 17. **(p. 43, (b) — 2008 Semester Exam (EEE 251))** Use forward and backward different approximations of $O(h)$ and a centered difference method of $O(h^2)$ to estimate the first derivative of $f(x) = -0.1x^4 - 0.1x^3 - 0.5x^2 - 0.2x + 1.2$ at $x = 0.5$ using $h = 0.5$. Repeat computation using $h = 0.25$. Comment on the result. Compare the result with true derivative.

- **True derivative:** $f'(x) = -0.4x^3 - 0.3x^2 - x - 0.2 \implies f'(0.5) = -0.4(0.125) - 0.3(0.25) - 0.5 - 0.2 = \mathbf{-0.825}$.
- **Function values:** $f(0) = 1.200000$, $f(0.25) = 1.116797$, $f(0.5) = 0.956250$, $f(0.75) = 0.694922$, $f(1.0) = 0.300000$.
- **For $h = 0.5$:**
  - Forward: $\frac{f(1.0) - f(0.5)}{0.5} = \frac{0.300000 - 0.956250}{0.5} = \mathbf{-1.3125}$ (Error $= |-0.825 - (-1.3125)| = 0.4875$)
  - Backward: $\frac{f(0.5) - f(0.0)}{0.5} = \frac{0.956250 - 1.200000}{0.5} = \mathbf{-0.4875}$ (Error $= |-0.825 - (-0.4875)| = 0.3375$)
  - Centered: $\frac{f(1.0) - f(0.0)}{2(0.5)} = \frac{0.300000 - 1.200000}{1.0} = \mathbf{-0.9000}$ (Error $= |-0.825 - (-0.9000)| = 0.0750$)
- **For $h = 0.25$:**
  - Forward: $\frac{f(0.75) - f(0.5)}{0.25} = \frac{0.694922 - 0.956250}{0.25} = \mathbf{-1.0453}$ (Error $= 0.2203$)
  - Backward: $\frac{f(0.5) - f(0.25)}{0.25} = \frac{0.956250 - 1.116797}{0.25} = \mathbf{-0.6422}$ (Error $= 0.1828$)
  - Centered: $\frac{f(0.75) - f(0.25)}{2(0.25)} = \frac{0.694922 - 1.116797}{0.5} = \mathbf{-0.8438}$ (Error $= 0.0188$)
- **Comment:** Halving $h$ halves the error of $O(h)$ methods ($\approx 2\times$ reduction) and quarters the error of the $O(h^2)$ centered method ($4\times$ reduction: $0.0750 \to 0.01875$).

#### 18. **(p. 46, (b) — 2007 Regular Exam (EEE-251))** Estimate the first derivative of $f(x) = -0.1x^4 - 0.15x^3 - 0.5x^2 - 0.25x + 1.2$ at $x = 0.5$ using a step size of $h = 0.5$. Use forward, backward, and centered approximations of order $O(h)$, $O(h)$ and $O(h^2)$ respectively. Calculate true error and show how this error can be minimized when we halve the step size.

- **True derivative:** $f'(x) = -0.4x^3 - 0.45x^2 - x - 0.25 \implies f'(0.5) = \mathbf{-0.9125}$.
- **Function values:** $f(0) = 1.200000$, $f(0.25) = 1.103516$, $f(0.5) = 0.925000$, $f(0.75) = 0.636328$, $f(1.0) = 0.200000$.
- **For $h = 0.5$:**
  - Forward: $\frac{0.200000 - 0.925000}{0.5} = \mathbf{-1.4500}$ ($\epsilon_t = -0.9125 - (-1.4500) = 0.5375$)
  - Backward: $\frac{0.925000 - 1.200000}{0.5} = \mathbf{-0.5500}$ ($\epsilon_t = -0.3625$)
  - Centered: $\frac{0.200000 - 1.200000}{1.0} = \mathbf{-1.0000}$ ($\epsilon_t = 0.0875$)
- **Halving step size ($h = 0.25$):**
  - Forward: $\frac{0.636328 - 0.925000}{0.25} = \mathbf{-1.1547}$ ($\epsilon_t = 0.2422$, reduced by $\sim 2\times$)
  - Backward: $\frac{0.925000 - 1.103516}{0.25} = \mathbf{-0.7141}$ ($\epsilon_t = -0.1984$, reduced by $\sim 2\times$)
  - Centered: $\frac{0.636328 - 1.103516}{0.5} = \mathbf{-0.9344}$ ($\epsilon_t = 0.0219$, reduced by $4\times$)
- **Richardson Extrapolation** combines $h$ and $h/2$ centered estimates to eliminate the $O(h^2)$ error:
  $$D = \frac{4}{3}D(0.25) - \frac{1}{3}D(0.5) = \frac{4}{3}(-0.934375) - \frac{1}{3}(-1.0000) = \mathbf{-0.9125}$$

#### 19. **(p. 46, (c) — 2007 Regular Exam (EEE-251))** Faradays law characterizes the voltage drop across an inductor as $V_L = L\frac{di}{dt}$. Determine the voltage drop as a function of time from the following data for an inductance of $4\text{ H}$.

| $T$ (sec) | 0 | 0.1 | 0.2 | 0.3 | 0.5 | 0.7 |
| --- | --- | --- | --- | --- | --- | --- |
| $I$ (am0) | 0 | 0.15 | 0.3 | 0.55 | 0.8 | 1.9 |

- **Note:** $h = 0.1\text{ s}$ for $t \in [0, 0.3]$ and $h = 0.2\text{ s}$ for $t \in [0.3, 0.7]$. Using forward/centered/backward differences and $V_L = 4\frac{di}{dt}$:
  - $t = 0.0$: $\frac{di}{dt} \approx \frac{0.15 - 0}{0.1} = 1.5\text{ A/s} \implies V_L = \mathbf{6.0\text{ V}}$
  - $t = 0.1$: $\frac{di}{dt} \approx \frac{0.30 - 0}{0.2} = 1.5\text{ A/s} \implies V_L = \mathbf{6.0\text{ V}}$
  - $t = 0.2$: $\frac{di}{dt} \approx \frac{0.55 - 0.15}{0.2} = 2.0\text{ A/s} \implies V_L = \mathbf{8.0\text{ V}}$
  - $t = 0.3$: $\frac{di}{dt} \approx \frac{0.80 - 0.30}{0.5 - 0.2} = 1.667\text{ A/s} \implies V_L = \mathbf{6.67\text{ V}}$
  - $t = 0.5$: $\frac{di}{dt} \approx \frac{1.90 - 0.55}{0.4} = 3.375\text{ A/s} \implies V_L = \mathbf{13.5\text{ V}}$
  - $t = 0.7$: $\frac{di}{dt} \approx \frac{1.90 - 0.80}{0.2} = 5.5\text{ A/s} \implies V_L = \mathbf{22.0\text{ V}}$

#### 20. **(p. 46, Q. 6(a) — 2007 Regular Exam (EEE-251))** Use Taylors series to develop forward, backward and centered divided difference approaches to approximate the first derivative of a function. Among them which one is the best and why ?

→ *Very similar to Q.3 above — see answer to Q.3.*

#### 21. **(p. 47, (b) — 2006 Semester Exam (EEE 251))** Discuss the forward, backward and central difference method approximating the derivative. Use the most accurate method among these to estimate $f'(1.2)$ where $f(x) = \sin(\sqrt{x}) - x$, using step size of $h = 0.2$.

- **Comparison:** Forward and backward differences have $O(h)$ truncation error, whereas **central difference** has $O(h^2)$ truncation error, making it the most accurate.
- **Central difference at $x = 1.2$, $h = 0.2$:**
  - $f(1.4) = \sin(\sqrt{1.4}) - 1.4 = 0.92586 - 1.4 = -0.47414$
  - $f(1.0) = \sin(\sqrt{1.0}) - 1.0 = 0.84147 - 1.0 = -0.15853$
  $$f'(1.2) \approx \frac{f(1.4) - f(1.0)}{2(0.2)} = \frac{-0.47414 - (-0.15853)}{0.4} = \mathbf{-0.7891}$$

#### 22. **(p. 48, (b) — 2005 Regular Exam (EEE-251C))** From the following table of values, obtain $dV/dt$ for $t = 2.3$, using a numerical method.

| $t$ | 1.0 | 1.2 | 1.4 | 1.6 | 1.8 | 2.0 | 2.2 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $V$ | 2.7183 | 3.3201 | 4.0552 | 4.9530 | 6.0496 | 7.3891 | 9.0250 |

- Since $t = 2.3$ is near/beyond the end of the table ($t_n = 2.2$, $h = 0.2$), use **Newton's Backward Difference** formula with $u = \frac{2.3 - 2.2}{0.2} = 0.5$:
  - **Backward difference table (last 5 points):**
    - $\nabla V_n = 9.0250 - 7.3891 = 1.6359$ ($\nabla V_{n-1} = 1.3395$, $\nabla V_{n-2} = 1.0966$, $\nabla V_{n-3} = 0.8978$)
    - $\nabla^2 V_n = 1.6359 - 1.3395 = 0.2964$ ($\nabla^2 V_{n-1} = 0.2429$, $\nabla^2 V_{n-2} = 0.1988$)
    - $\nabla^3 V_n = 0.2964 - 0.2429 = 0.0535$ ($\nabla^3 V_{n-1} = 0.0441$)
    - $\nabla^4 V_n = 0.0535 - 0.0441 = 0.0094$
  - **Evaluate $u$-coefficients at $u = 0.5$:**
    - $\frac{2u+1}{2} = \frac{2(0.5)+1}{2} = 1.0$, $\quad \frac{3u^2+6u+2}{6} = \frac{0.75+3+2}{6} = 0.9583$, $\quad \frac{4u^3+18u^2+22u+6}{24} = \frac{0.5+4.5+11+6}{24} = 0.9167$
  $$\frac{dV}{dt}\bigg|_{2.3} \approx \frac{1}{h}\left[\nabla V_n + \frac{2u+1}{2}\nabla^2 V_n + \frac{3u^2+6u+2}{6}\nabla^3 V_n + \frac{4u^3+18u^2+22u+6}{24}\nabla^4 V_n\right]$$
  $$= \frac{1}{0.2}\left[1.6359 + 1.0(0.2964) + 0.9583(0.0535) + 0.9167(0.0094)\right] = \frac{1.9922}{0.2} = \mathbf{9.9610}$$
  *(Exact value for $V = e^t$: $e^{2.3} = 9.9742$.)*

#### 23. **(p. 52, (b) — 2003 Semester Exam (EEE-251C))** From the following experimental data's determine $\frac{d^2i}{dt^2}$, and $\frac{di}{dt}$, $t$ for $t = 1.2$.

| $t$ | 1 | 1.2 | 1.4 | 1.6 | 1.8 | 2.0 | 2.2 | 2.4 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $i(t)$ | 2.5 | 3.3 | 4.2 | 5.3 | 6.2 | 7.3 | 8.6 | 9.5 |

- **At $t = 1.2$ ($h = 0.2$) using centered differences:**
  - $\frac{di}{dt}\big|_{1.2} \approx \frac{i(1.4) - i(1.0)}{2(0.2)} = \frac{4.2 - 2.5}{0.4} = \mathbf{4.25\text{ A/s}}$
  - $\frac{d^2i}{dt^2}\big|_{1.2} \approx \frac{i(1.4) - 2i(1.2) + i(1.0)}{0.2^2} = \frac{4.2 - 2(3.3) + 2.5}{0.04} = \mathbf{2.5\text{ A/s}^2}$

#### 24. **(p. 52, Q. 7(a) — 2003 Semester Exam (EEE-251C))** What are the limitations of numerical differentiation?

- **Noise Amplification:** Experimental data always contains measurement noise. Subtracting two nearly equal noisy values and dividing by a small $h$ drastically magnifies errors.
- **Step-size Trade-off:** Decreasing $h$ reduces truncation error ($O(h)$ or $O(h^2)$) but increases round-off/noise error ($\propto 1/h$).
- **Higher Derivatives Degrade Rapidly:** Errors grow exponentially with derivative order ($1/h^2, 1/h^3, \dots$).
- **Boundary Constraints:** Centered formulas cannot be applied at endpoints without extra points or one-sided formulas.

#### 25. **(p. 58, (c) — 2001 Regular Exam (EEE-251C))** Differentiate the following function over a range of $x = 0$ to $x = 10$ by applying any numerical technique. Choose an appropriate step length $h$. $y = 4x^3 - 2x^2 + 5x + 9$

- Choose **$h = 2$** ($x = 0, 2, 4, 6, 8, 10$), giving $y(0)=9,\ y(2)=43,\ y(4)=253,\ y(6)=831,\ y(8)=1969,\ y(10)=3859$.
- Apply **3-point forward/backward** at endpoints and **Centered Difference** $y'(x_i) \approx \frac{y(x_{i+1}) - y(x_{i-1})}{2h}$ at interior nodes (exact: $y'(x) = 12x^2 - 4x + 5$):
  - $x = 0$: $y' \approx \frac{-y(4) + 4y(2) - 3y(0)}{2(2)} = \frac{-253 + 4(43) - 3(9)}{4} = \mathbf{-27}$ *(Exact: $5$; error due to $h=2$ on a cubic)*
  - $x = 2$: $y' \approx \frac{y(4) - y(0)}{4} = \frac{253 - 9}{4} = \mathbf{61}$ *(Exact: $45$)*
  - $x = 4$: $y' \approx \frac{y(6) - y(2)}{4} = \frac{831 - 43}{4} = \mathbf{197}$ *(Exact: $181$)*
  - $x = 6$: $y' \approx \frac{y(8) - y(4)}{4} = \frac{1969 - 253}{4} = \mathbf{429}$ *(Exact: $413$)*
  - $x = 8$: $y' \approx \frac{y(10) - y(6)}{4} = \frac{3859 - 831}{4} = \mathbf{757}$ *(Exact: $741$)*
  - $x = 10$: $y' \approx \frac{3y(10) - 4y(8) + y(6)}{4} = \frac{3(3859) - 4(1969) + 831}{4} = \mathbf{1133}$ *(Exact: $1165$)*
- *(Using smaller **$h = 1$** reduces the centered-difference error $4h^2$ from $16$ down to $4$.)*

#### 26. **(p. 64, Q. 6(a) — 1998 Semester Exam (EEE 251C, 96... Series))** Derive Newton's forward difference formula of numerical differentiation. What are the limitations of numerical differentiation?

→ *Very similar to Q.8 and Q.24 above — see answers to Q.8 (derivation) and Q.24 (limitations).*

---

### **Trapezoidal, Simpson's & Boole's Rules (Newton-Cotes)**

> [!abstract]- Core Concepts: Trapezoidal, Simpson's & Boole's Rules (Newton-Cotes)
> - **Composite Trapezoidal Rule ($n$ segments, $h = \frac{b-a}{n}$):**
>   $$I \approx \frac{h}{2}\left[y_0 + 2\sum_{i=1}^{n-1} y_i + y_n\right], \quad E_t = -\frac{b-a}{12}h^2 f''(\xi) \quad [O(h^2)]$$
> - **Composite Simpson's $1/3$ Rule ($n$ even):**
>   $$I \approx \frac{h}{3}\left[y_0 + 4\sum_{\text{odd } i} y_i + 2\sum_{\text{even } i} y_i + y_n\right], \quad E_t = -\frac{b-a}{180}h^4 f^{(4)}(\xi) \quad [O(h^4)]$$
>   *(Exact for polynomials up to degree 3!)*
> - **Simpson's $3/8$ Rule ($n$ multiple of 3):**
>   $$I \approx \frac{3h}{8}\left[y_0 + 3y_1 + 3y_2 + 2y_3 + \dots + y_n\right], \quad O(h^4)$$
> - **Boole's Rule ($n=4$):** $I \approx \frac{2h}{45}(7y_0 + 32y_1 + 12y_2 + 32y_3 + 7y_4)$, $O(h^6)$
> - **Weddle's Rule ($n=6$):** $I \approx \frac{3h}{10}(y_0 + 5y_1 + y_2 + 6y_3 + y_4 + 5y_5 + y_6)$, $O(h^6)$

#### 27. **(p. 4, (23) — Theory Questions EEE 3109)** Prove that total error of the trapezoidal integration formula is $E = \frac{-(b-a)}{12} h^2 y''(\bar{x})$.

- **Single-segment error ($[x_0, x_1]$, $h = x_1 - x_0$):**
  - Expanding $y(x)$ in Taylor series around $x_0$ and integrating:
    $$\int_{x_0}^{x_0+h} y(x)\,dx = hy_0 + \frac{h^2}{2}y'_0 + \frac{h^3}{6}y''_0 + \dots$$
  - Trapezoidal approximation:
    $$I_{\text{trap}} = \frac{h}{2}\big[y_0 + y(x_0+h)\big] = hy_0 + \frac{h^2}{2}y'_0 + \frac{h^3}{4}y''_0 + \dots$$
  - Single-segment error: $E_1 = I_{\text{exact}} - I_{\text{trap}} = \left(\frac{1}{6} - \frac{1}{4}\right)h^3 y''(\xi_1) = -\frac{h^3}{12}y''(\xi_1)$.
- **Total error over $n = \frac{b-a}{h}$ segments:**
  $$E = \sum_{i=1}^{n} \left(-\frac{h^3}{12}y''(\xi_i)\right) = -\frac{n h^3}{12} y''(\bar{x}) = \mathbf{-\frac{b-a}{12}h^2 y''(\bar{x})}$$

#### 28. **(p. 7, (39) — Theory Questions EEE 3109)** Deduce Weddle's rule $\int_{x_0}^{x_6} y\,dx = \frac{3h}{10}(y_0 + 5y_1 + y_2 + 6y_3 + y_4 + 5y_5 + y_6)$.

- **Start from Newton-Cotes quadrature formula** (integrating Newton's forward interpolation polynomial over $n = 6$ intervals from $u = 0$ to $6$, $dx = h\,du$):
  $$\int_{x_0}^{x_6} y\,dx = h\left[6y_0 + 18\Delta y_0 + 27\Delta^2 y_0 + 24\Delta^3 y_0 + \frac{123}{10}\Delta^4 y_0 + \frac{33}{10}\Delta^5 y_0 + \frac{41}{140}\Delta^6 y_0\right]$$
- **Weddle's approximation:** Replace $\frac{41}{140}\Delta^6 y_0 \approx \frac{42}{140}\Delta^6 y_0 = \frac{3}{10}\Delta^6 y_0$ (a tiny change of $\frac{1}{140}\Delta^6 y_0$).
- **Express $\Delta^k y_0$ in terms of $y_0, y_1, \dots, y_6$** using $\Delta^k y_0 = \sum_{j=0}^k (-1)^{k-j}\binom{k}{j}y_j$ and collect coefficients:
  $$\int_{x_0}^{x_6} y\,dx \approx \mathbf{\frac{3h}{10}\big(y_0 + 5y_1 + y_2 + 6y_3 + y_4 + 5y_5 + y_6\big)}$$

#### 29. **(p. 8, (57) — Theory Questions EEE 3109)** Deduce the expression of composite Simpson's $1/3$ rd rule for numerical integration.

- **Single 2-segment rule** (fitting a quadratic through $x_{i-1}, x_i, x_{i+1}$):
  $$\int_{x_{i-1}}^{x_{i+1}} y\,dx \approx \frac{h}{3}\big(y_{i-1} + 4y_i + y_{i+1}\big)$$
- **Summing over $n$ even segments ($n/2$ pairs):**
  $$I = \sum_{k=1}^{n/2} \int_{x_{2k-2}}^{x_{2k}} y\,dx \approx \frac{h}{3}\Big[(y_0 + 4y_1 + y_2) + (y_2 + 4y_3 + y_4) + \dots + (y_{n-2} + 4y_{n-1} + y_n)\Big]$$
- **Combining shared interior even nodes:**
  $$I \approx \mathbf{\frac{h}{3}\left[y_0 + 4\sum_{i=1,3,5}^{n-1} y_i + 2\sum_{i=2,4,6}^{n-2} y_i + y_n\right]}$$

#### 30. **(p. 18, Q.4. (a) — Topic 7: Numerical Integration & Differentiation (Series 21))** The function $f(x) = 2e^{-1.5x}$ can be used to generate the following table of data. Evaluate the integral from $a = 0$ to $b = 0.6$ using (i) the trapezoidal and (ii) Simpson's rules; employ Simpson's rule wherever possible to obtain the highest accuracy.

| $x$ | 0 | 0.05 | 0.15 | 0.25 | 0.35 | 0.475 | 0.6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $f(x)$ | 2 | 1.8555 | 1.5970 | 1.3746 | 1.1831 | 0.9808 | 0.8131 |

- **Exact value:** $\int_0^{0.6} 2e^{-1.5x}\,dx = \frac{2}{-1.5}(e^{-0.9} - 1) = \mathbf{0.791240}$.
- **(i) Trapezoidal Rule (unequal segments, $I_{\text{trap}} = \sum \frac{x_{i+1}-x_i}{2}(f_i + f_{i+1})$):**
  $$\begin{aligned}
  I_{\text{trap}} &= \frac{0.05}{2}(2 + 1.8555) + \frac{0.10}{2}(1.8555 + 1.5970) + \frac{0.10}{2}(1.5970 + 1.3746) \\
  &\quad + \frac{0.10}{2}(1.3746 + 1.1831) + \frac{0.125}{2}(1.1831 + 0.9808) + \frac{0.125}{2}(0.9808 + 0.8131) \\
  &= 0.096388 + 0.172625 + 0.148580 + 0.127885 + 0.135244 + 0.112119 = \mathbf{0.792840}
  \end{aligned}$$
- **(ii) Mixed Simpson's Rules (highest accuracy):**
  - $[0, 0.05]$ ($1$ segment, $h=0.05$) $\to$ Trapezoidal: $0.5(2 + 1.8555)(0.05) = 0.096388$
  - $[0.05, 0.35]$ ($3$ segments, $h=0.1$) $\to$ Simpson's $3/8$: $\frac{3(0.1)}{8}(1.8555 + 3(1.5970) + 3(1.3746) + 1.1831) = 0.448253$
  - $[0.35, 0.6]$ ($2$ segments, $h=0.125$) $\to$ Simpson's $1/3$: $\frac{0.125}{3}(1.1831 + 4(0.9808) + 0.8131) = 0.246642$
  - **Total:** $I = 0.096388 + 0.448253 + 0.246642 = \mathbf{0.791282}$ (very close to exact $0.791240$).

#### 31. **(p. 19, (c) — Topic 7: Numerical Integration & Differentiation (Series 21))** A control engineer applies Simpson's 1/3 rule on irregularly spaced data and gets incorrect results. Explain why this happens and how the integration should be handled.

- **Why it fails:** Simpson's $1/3$ rule weights $(1, 4, 1)$ assume **equal step size $h$** across every pair of subintervals. Applying it to unequal intervals distorts the quadratic fit.
- **How to handle it:**
  1. **Group consecutive equal-width segments:** Apply Simpson's $1/3$ on even groups of equal $h$, Simpson's $3/8$ on $3$-segment equal-$h$ groups, and Trapezoidal on single remaining segments.
  2. Or use **unequal-segment Trapezoidal rule** $\sum \frac{x_{i+1}-x_i}{2}(y_i + y_{i+1})$, or **spline/polynomial interpolation** onto a uniform grid first.

#### 32. **(p. 19, Q. 4(a) — Topic 7: Numerical Integration & Differentiation (Series 20))** Will the accuracy of numerical integration by the trapezoidal method keep increasing if the step size keeps decreasing? Provide reasoning in favor of your answer.

- **No.** Accuracy improves only up to an **optimal step size**, after which it **degrades**.
- **Reasoning:** Total error $= E_{\text{truncation}} + E_{\text{round-off}}$:
  - **Truncation error** $O(h^2)$ decreases as $h \to 0$.
  - **Round-off error** grows as $n = (b-a)/h$ increases, because floating-point rounding errors accumulate across $n$ additions ($\propto 1/\sqrt{h}$ or $1/h$).

#### 33. **(p. 20, (b) — Topic 7: Numerical Integration & Differentiation (Series 18))** Graphically explain the Simpson's $1/3$ rule. Also deduce its mathematical expression.

- **Graphical explanation:** Instead of connecting adjacent points with straight lines (Trapezoidal rule), Simpson's $1/3$ rule passes a **parabola (2nd-order polynomial)** through three equally spaced points $(x_0, y_0), (x_1, y_1), (x_2, y_2)$ and integrates the area under that parabola.
- **Deduction:** Let $x_0 = -h, x_1 = 0, x_2 = h$. Integrating $P_2(x) = ax^2 + bx + c$ from $-h$ to $h$:
  $$I = \int_{-h}^{h} (ax^2 + bx + c)\,dx = \frac{2ah^3}{3} + 2ch$$
  Using $y_0 = ah^2 - bh + c$, $y_1 = c$, $y_2 = ah^2 + bh + c$, we get $c = y_1$ and $2ah^2 = y_0 - 2y_1 + y_2$. Substituting:
  $$I = \frac{h}{3}\big(y_0 - 2y_1 + y_2 + 6y_1\big) = \mathbf{\frac{h}{3}(y_0 + 4y_1 + y_2)}$$

#### 34. **(p. 20, (c) [car speed] — Topic 7: Numerical Integration & Differentiation (Series 18))** The table below shows the speed of a car at various intervals of time. Find the distance travelled by the car at the end of 2 hours.

| Time (hr) | 0 | 0.5 | 1.0 | 1.5 | 2.0 | 2.5 |
| --- | --- | --- | --- | --- | --- | --- |
| Speed (kM/hr) | 0 | 40 | 60 | 50 | 45 | 65 |

- Using **Simpson's $1/3$ rule** on $t \in [0, 2.0]$ ($4$ segments, $h = 0.5\text{ hr}$):
  $$d = \int_0^2 v(t)\,dt \approx \frac{0.5}{3}\big[0 + 4(40) + 2(60) + 4(50) + 45\big] = \frac{0.5}{3}(525) = \mathbf{87.5\text{ km}}$$

#### 35. **(p. 21, (a) — Topic 7: Numerical Integration & Differentiation (Series 18))** Write the algorithm of trapezoidal rule for numerical integration.

1. **Input:** Function $f(x)$, limits $a, b$, number of segments $n$.
2. **Compute step size:** $h = (b - a)/n$.
3. **Initialize sum:** $\text{sum} = f(a) + f(b)$.
4. **Loop** for $i = 1$ to $n - 1$:
   $$\text{sum} = \text{sum} + 2 \cdot f(a + i \cdot h)$$
5. **Compute integral:** $I = \frac{h}{2} \cdot \text{sum}$.
6. **Output** $I$.

#### 36. **(p. 21, (b) — Topic 7: Numerical Integration & Differentiation (Series 18))** The outflow concentration from a reactor is measured at a number of time instants over 24 hr period. The flow rate of the outflow in $\text{m}^3/\text{s}$ can be computed with $Q(t) = 20t \times 10\sin\left\{\frac{2\pi}{24}(t - 10)\right\}$. Use the Simpson's $1/3$ method to determine the flow weighted average concentration leaving the reactor over the 24 hour period using $\bar{C} = \frac{\int_0^t Q(t)C(t)\,dt}{\int_0^t Q(t)\,dt}$.

| Time (h) | 0 | 4 | 8 | 12 | 16 | 20 | 24 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C (mg/L) | 1 | 2 | 2.3 | 4 | 5.5 | 3 | 1.2 |

- *(Note: The printed $Q(t)$ has a typo `$20t \times 10\sin...$` for `$20 + 10\sin...$` as seen in Q.60 below. Using the standard `$Q(t) = 20 + 10\sin\left\{\frac{2\pi}{24}(t-10)\right\}$`:)*
  → *See Q.60 for the complete calculation ($\bar{C} = \mathbf{3.3667\text{ mg/L}}$).*

#### 37. **(p. 26, (c) — 2023 Odd Semester (EEE 3109))** Analyze the validity of the statement that the numerical integral obtained by Simpson's $1/3$ rule is accurate if the function is a polynomial of order $3$ or less.

- **The statement is VALID (exact).**
- **Proof:** The truncation error of Simpson's $1/3$ rule is:
  $$E_t = -\frac{b - a}{180}h^4 f^{(4)}(\xi)$$
  For any polynomial $f(x)$ of degree $\le 3$, the fourth derivative is **identically zero** ($f^{(4)}(x) \equiv 0$). Hence $E_t = 0$, and Simpson's $1/3$ rule yields the **exact integral** even though it is derived from a 2nd-order (quadratic) polynomial.

#### 38. **(p. 26, Q. 4(a) — 2023 Odd Semester (EEE 3109))** Will the accuracy of numerical integration by the trapezoidal method keep increasing if the step-size keeps decreasing? Provide reasoning in favor of your answer.

→ *Exact duplicate of Q.32 above — see answer to Q.32.*

#### 39. **(p. 29, Q. 7(a) — 2022 Odd Semester (EEE 3109))** Why is Simpson's $1/3$ rule more accurate than trapezoidal rule? Explain graphically.

- **Graphical Reason:**
  - **Trapezoidal rule** approximates $f(x)$ with **straight lines** (1st-order polynomials), leaving noticeable area gaps whenever the curve has curvature ($f'' \neq 0$).
  - **Simpson's $1/3$ rule** fits **parabolas** (2nd-order polynomials) through 3 consecutive points, closely hugging curved functions and reducing error from $O(h^2)$ to $O(h^4)$.

#### 40. **(p. 31, (b) — 2020 Odd Semester (EEE 3109))** Why are the numerical differentiation and integration used? Write the algorithm of trapezoidal rule.

→ *Combines Q.2 and Q.35 above — see answers to Q.2 and Q.35.*

#### 41. **(p. 33, (b) — 2018 Odd Semester (EEE 3109))** Deduce Weddle's rule $\int_{x_0}^{x_6} y\,dx = \frac{3h}{10}(y_0 + 5y_1 + y_2 + 6y_3 + y_4 + 5y_5 + y_6)$ and use it to obtain an approximate value of $\pi$ from the formula $\frac{\pi}{4} = \int_0^1 \frac{1}{1+x^2}\,dx$ with $h = \frac{1}{6}$. Evaluate the above integral by using Simpson's $\left(\frac{1}{3}\right)\text{rd}$ rule with nine ordinates and compare the results.

- **Deduction of Weddle's rule:** → *See Q.28 above.*
- **Weddle's rule ($h = 1/6$, $y_k = \frac{1}{1 + (k/6)^2}$):**
  - $y = [1,\ 0.97297,\ 0.9,\ 0.8,\ 0.69231,\ 0.59016,\ 0.5]$
  - $\frac{\pi}{4} \approx \frac{3(1/6)}{10}[1 + 5(0.97297) + 0.9 + 6(0.8) + 0.69231 + 5(0.59016) + 0.5] = 0.7853996 \implies \pi \approx \mathbf{3.141598}$
- **Simpson's $1/3$ rule with $9$ ordinates ($n = 8, h = 1/8$):**
  - $y = [1.00000,\ 0.98462,\ 0.94118,\ 0.87671,\ 0.80000,\ 0.71910,\ 0.64000,\ 0.56637,\ 0.50000]$
  - $\frac{\pi}{4} \approx \frac{1/8}{3}\big[1 + 4(0.98462 + 0.87671 + 0.71910 + 0.56637) + 2(0.94118 + 0.80000 + 0.64000) + 0.5\big] = \frac{1}{24}(18.84955) = 0.7853981 \implies \pi \approx \mathbf{3.141593}$
- **Comparison:** Both match $\pi = 3.14159265\dots$ to 5 decimal places; Simpson's $1/3$ with $n=8$ is slightly closer here.

#### 42. **(p. 33, Q. 5(a) — 2018 Odd Semester (EEE 3109))** Why is numerical integration important for electrical engineers? Discuss the trapezoidal rule for integration.

→ *Very similar to Q.2 and Q.35 above — see answers to Q.2 and Q.35.*

#### 43. **(p. 34, (c) [Q.7(c)] — 2018 Odd Semester (EEE 3109))** The velocities of a car (running on a straight road) at intervals of $2$ minutes are given below. Apply Simpson's $\left(\frac{3}{8}\right)\text{th}$ rule to find the distance covered by the car.

| Time in minutes | 0 | 2 | 4 | 6 | 8 | 10 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Velocity in km/hr | 0 | 22 | 30 | 27 | 18 | 7 | 0 |

- **Convert step size to hours:** $h = 2\text{ min} = \frac{2}{60} = \frac{1}{30}\text{ hr}$ ($n = 6$ segments).
- **Simpson's $3/8$ rule:**
  $$d = \frac{3h}{8}\big[v_0 + 3v_1 + 3v_2 + 2v_3 + 3v_4 + 3v_5 + v_6\big]$$
  $$d = \frac{3(1/30)}{8}\big[0 + 3(22) + 3(30) + 2(27) + 3(18) + 3(7) + 0\big] = \frac{1}{80}(285) = \mathbf{3.5625\text{ km}}$$

#### 44. **(p. 35, (c) — 2017 Odd Semester (EEE 3109))** Integrate $\int_0^3 (x^2 - 3x + 2)\,dx$ using numerical technique.

- Using **Simpson's $1/3$ rule** with $n = 2$ ($h = 1.5$):
  - $f(0) = 2$, $f(1.5) = -0.25$, $f(3) = 2$
  $$I = \frac{1.5}{3}\big[2 + 4(-0.25) + 2\big] = 0.5(3) = \mathbf{1.5}$$
  *(Exact value $= 1.5$ because Simpson's $1/3$ is exact for polynomials of degree $\le 3$.)*

#### 45. **(p. 38, (b) — 2016 Odd Semester (EEE 3109))** A circuit is giving following output voltage equation: $v_o = -\frac{1}{RC}\int v_i(t)\,dt$, where $R = 10\text{ k}\Omega$, $C = 1\ \mu\text{F}$, and the value of input is tabulated as follows. Obtain the value of $v_o$ when $t = 1.25$. Simpson's 1/3 rule should be used for the integration unless other method is needed.

| $t$ | 0 | 0.25 | 0.50 | 0.75 | 1 | 1.25 |
| --- | --- | --- | --- | --- | --- | --- |
| $v_i(t)$ | 1 | 0.9793 | 0.9195 | 0.8261 | 0.7081 | 0.6201 |

- **Time constant:** $RC = (10 \times 10^3)(10^{-6}) = 0.01\text{ s} \implies -\frac{1}{RC} = -100$.
- Since $n = 5$ segments ($h = 0.25$), combine **Simpson's $1/3$** on $[0, 0.5]$ ($2$ segs) + **Simpson's $3/8$** on $[0.5, 1.25]$ ($3$ segs):
  - $I_{1/3} = \frac{0.25}{3}[1 + 4(0.9793) + 0.9195] = 0.48639$
  - $I_{3/8} = \frac{3(0.25)}{8}[0.9195 + 3(0.8261) + 3(0.7081) + 0.6201] = 0.57583$
  - $\int_0^{1.25} v_i\,dt = 0.48639 + 0.57583 = 1.06222\text{ V}\cdot\text{s}$
- **Output voltage:** $v_o(1.25) = -100(1.06222) = \mathbf{-106.22\text{ V}}$
  *(Using Simpson's $1/3$ on $[0, 1.0]$ + Trapezoidal on $[1.0, 1.25]$ gives $-106.34\text{ V}$.)*

#### 46. **(p. 41, (b) — Semester Exam (EEE 3109, Pre-2016))** Derive Simpson's $1/3$ rule. Apply trapezoidal and Simpson's rule to the integral $I = \int_0^1 \sqrt{1 - x^2}\,dx$ continually halving the interval $h$ for better accuracy.

- **Derivation:** → *See Q.33 above.*
- **Exact value:** $\frac{\pi}{4} = 0.785398$.
- **Halving $h$ ($n = 2, 4, 8$):**
  - **$n = 2$ ($h = 0.5$):** $y = [1.0,\ 0.86603,\ 0.0]$
    - Trapezoidal: $\frac{0.5}{2}[1.0 + 2(0.86603) + 0.0] = \mathbf{0.683013}$
    - Simpson's $1/3$: $\frac{0.5}{3}[1.0 + 4(0.86603) + 0.0] = \mathbf{0.744017}$
  - **$n = 4$ ($h = 0.25$):** $y = [1.0,\ 0.96825,\ 0.86603,\ 0.66144,\ 0.0]$
    - Trapezoidal: $\frac{0.25}{2}[1.0 + 2(0.96825 + 0.86603 + 0.66144) + 0.0] = \mathbf{0.748927}$
    - Simpson's $1/3$: $\frac{0.25}{3}[1.0 + 4(0.96825 + 0.66144) + 2(0.86603) + 0.0] = \mathbf{0.770899}$
  - **$n = 8$ ($h = 0.125$):** $y = [1.0,\ 0.99216,\ 0.96825,\ 0.92702,\ 0.86603,\ 0.78062,\ 0.66144,\ 0.48412,\ 0.0]$
    - Trapezoidal: $\frac{0.125}{2}[1.0 + 2(0.99216 + 0.96825 + 0.92702 + 0.86603 + 0.78062 + 0.66144 + 0.48412) + 0.0] = \mathbf{0.772455}$
    - Simpson's $1/3$: $\frac{0.125}{3}[1.0 + 4(0.99216 + 0.92702 + 0.78062 + 0.48412) + 2(0.96825 + 0.86603 + 0.66144) + 0.0] = \mathbf{0.780297}$

#### 47. **(p. 41, Q. 6(a) — Semester Exam (EEE 3109, Pre-2016))** Suppose that, the current through a resistor is described by the function $i(t) = (60 - t)^2 + (60 - t)\sin\sqrt{t}$ and the resistance is a function of the current $R = 12i + 2i^{2/3}$. Compute the average voltage over $t = 0$ to $60$ using the multiple-segment Simpson's $1/3$ rule.

- **Average voltage:** $V_{\text{avg}} = \frac{1}{60}\int_0^{60} v(t)\,dt$, where $v(t) = i(t)\cdot R(i(t)) = 12i^2 + 2i^{5/3}$.
- **Using $n = 4$ segments ($h = 15$, $t = 0, 15, 30, 45, 60$):**
  - Compute $i(t)$ and $v(t)$ at each node:
    - $t=0$: $i = 3600 \implies v = 12(3600)^2 + 2(3600)^{5/3} = 1.5691 \times 10^8\text{ V}$
    - $t=15$: $i = 2025 + 45\sin\sqrt{15} = 1994.75 \implies v = 4.8388 \times 10^7\text{ V}$
    - $t=30$: $i = 900 + 30\sin\sqrt{30} = 878.82 \implies v = 9.4301 \times 10^6\text{ V}$
    - $t=45$: $i = 225 + 15\sin\sqrt{45} = 231.34 \implies v = 6.5978 \times 10^5\text{ V}$
    - $t=60$: $i = 0 \implies v = 0\text{ V}$
  - **Simpson's $1/3$:** $\int_0^{60} v\,dt \approx \frac{15}{3}[v_0 + 4v_1 + 2v_2 + 4v_3 + v_4] \approx 1.8598 \times 10^9$
  - $V_{\text{avg}} = \frac{1.8598 \times 10^9}{60} \approx \mathbf{3.10 \times 10^7\text{ V}}$ *(accuracy improves further with larger $n$, e.g. $n=60$)*.

#### 48. **(p. 43, Q. 6(a) — 2008 Semester Exam (EEE 251))** The capacitor initially holds no charge. The voltage across it is computed as $v(t) = \frac{1}{C} \int_0^t i(t)\,dt,\ C = 10^{-5}\text{ F}$. Use the following current data to develop a plot of voltage versus time.

| $t\text{(s)}$ | 0 | 0.2 | 0.4 | 0.6 | 0.8 | 1.0 | 1.2 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $i\text{(mA)}$ | 0.2 | 0.3683 | 0.3819 | 0.2282 | 0.0486 | 0.0082 | 0.1441 |

- **Conversion:** $i$ is in $\text{mA}$ ($10^{-3}\text{ A}$) and $C = 10^{-5}\text{ F}$, so $\frac{1}{C}i(t) = 100 \cdot i_{\text{mA}}(t)$.
- **Cumulative Trapezoidal integration** $v(t_k) = v(t_{k-1}) + 100\cdot\frac{0.2}{2}(i_{k-1} + i_k) = v(t_{k-1}) + 10(i_{k-1} + i_k)$:
  - $v(0) = \mathbf{0\text{ V}}$
  - $v(0.2) = 0 + 10(0.2 + 0.3683) = \mathbf{5.683\text{ V}}$
  - $v(0.4) = 5.683 + 10(0.3683 + 0.3819) = \mathbf{13.185\text{ V}}$
  - $v(0.6) = 13.185 + 10(0.3819 + 0.2282) = \mathbf{19.286\text{ V}}$
  - $v(0.8) = 19.286 + 10(0.2282 + 0.0486) = \mathbf{22.054\text{ V}}$
  - $v(1.0) = 22.054 + 10(0.0486 + 0.0082) = \mathbf{22.622\text{ V}}$
  - $v(1.2) = 22.622 + 10(0.0082 + 0.1441) = \mathbf{24.145\text{ V}}$
  *(Plot $v(t)$ vs $t$ using these 7 points.)*

#### 49. **(p. 45, (b) — 2007 Regular Exam (EEE-251))** Estimate the value of the following integral by simpson's one third rule: $\int_0^{0.8} (0.2 + 25x - 200x^2 + 675x^3 - 900x^4 + 400x^5)\,dx$

- **Single application ($n = 2, h = 0.4$):**
  - $f(0) = 0.2$, $f(0.4) = 2.456$, $f(0.8) = 0.232$
  - $I = \frac{0.4}{3}[0.2 + 4(2.456) + 0.232] = \mathbf{1.3675}$
- **Composite ($n = 4, h = 0.2$):**
  - $f(0.2) = 1.288$, $f(0.6) = 3.464$
  - $I = \frac{0.2}{3}[0.2 + 4(1.288) + 2(2.456) + 4(3.464) + 0.232] = \mathbf{1.6235}$ *(Exact $= 1.6405$)*.

#### 50. **(p. 48, (b) — 2005 Regular Exam (EEE-251C))** Write down the computer program to solve the following integral by Simpson's $1/3$ rule: $\int_0^1 e^{-x^2}\,dx$

```python
import math

def f(x):
    return math.exp(-x**2)

a, b, n = 0.0, 1.0, 10  # n must be even
h = (b - a) / n
total = f(a) + f(b)
for i in range(1, n):
    total += (4 if i % 2 == 1 else 2) * f(a + i * h)

integral = (h / 3.0) * total
print(f"Integral = {integral:.6f}")  # ~0.746824
```

#### 51. **(p. 52, (b) — 2003 Semester Exam (EEE-251C))** Determine the voltage across the capacitor with respect to time. The experimental data's are given in the following table.

| $t$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $i(t)$ | 0 | 2 | 3 | 5 | 7 | 8 | 10 | 11 |

- **Formula:** $v(t) = \frac{1}{C}\int_0^t i(\tau)\,d\tau$ (assuming $v(0) = 0$). Using cumulative Trapezoidal rule ($h = 1$, $v(t_k) = v(t_{k-1}) + \frac{1}{C}\cdot\frac{1}{2}(i_{k-1} + i_k)$):
  - $v(0) = \mathbf{0}$
  - $v(1) = 0 + \frac{1}{C}\cdot\frac{0+2}{2} = \mathbf{\frac{1.0}{C}}$
  - $v(2) = \frac{1.0}{C} + \frac{1}{C}\cdot\frac{2+3}{2} = \mathbf{\frac{3.5}{C}}$
  - $v(3) = \frac{3.5}{C} + \frac{1}{C}\cdot\frac{3+5}{2} = \mathbf{\frac{7.5}{C}}$
  - $v(4) = \frac{7.5}{C} + \frac{1}{C}\cdot\frac{5+7}{2} = \mathbf{\frac{13.5}{C}}$
  - $v(5) = \frac{13.5}{C} + \frac{1}{C}\cdot\frac{7+8}{2} = \mathbf{\frac{21.0}{C}}$
  - $v(6) = \frac{21.0}{C} + \frac{1}{C}\cdot\frac{8+10}{2} = \mathbf{\frac{30.0}{C}}$
  - $v(7) = \frac{30.0}{C} + \frac{1}{C}\cdot\frac{10+11}{2} = \mathbf{\frac{40.5}{C}}$

#### 52. **(p. 52, (c) — 2003 Semester Exam (EEE-251C))** Write a computer program to evaluate the integral $I = \int_{-1}^{1} (1 - x^2)\cos x\,dx$ using Simpson's $1/3$ rule.

```python
import math

def f(x):
    return (1 - x**2) * math.cos(x)

a, b, n = -1.0, 1.0, 10  # n must be even
h = (b - a) / n
total = f(a) + f(b)
for i in range(1, n):
    total += (4 if i % 2 == 1 else 2) * f(a + i * h)

integral = (h / 3.0) * total
print(f"I = {integral:.6f}")
```

#### 53. **(p. 52, Q. 5(a) — 2003 Semester Exam (EEE-251C))** Starting from Newton's general formula, derive the Trapezoidal rule for numerical integration.

- **Newton-Cotes general quadrature formula** (integrating Newton's forward polynomial over $x_0$ to $x_n$):
  $$\int_{x_0}^{x_0+nh} y\,dx = h\left[ny_0 + \frac{n^2}{2}\Delta y_0 + \frac{n^2(2n-3)}{12}\Delta^2 y_0 + \dots\right]$$
- **For Trapezoidal rule, set $n = 1$** (neglecting $\Delta^2 y_0$ and higher):
  $$\int_{x_0}^{x_1} y\,dx \approx h\left[y_0 + \frac{1}{2}(y_1 - y_0)\right] = \mathbf{\frac{h}{2}(y_0 + y_1)}$$
- **Summing over $n$ subintervals** gives the composite Trapezoidal rule: $\frac{h}{2}[y_0 + 2(y_1 + \dots + y_{n-1}) + y_n]$.

#### 54. **(p. 55, Q. 8(a) — 2002 Semester Exam (EEE251C, 2000 Series))** A rocket is launched from the ground. Its acceleration measured every $5$-sec is tabulated below. Find the velocity and the position of the rocket at $t = 40$ sec. Use trapezoidal rule.

| $t$ | 0 | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $a(t)$ | 40 | 45.25 | 48.5 | 51.25 | 54.35 | 59.48 | 61.5 | 64.3 | 68.7 |

- **Velocity $v(t) = \int_0^t a(\tau)\,d\tau$ (cumulative Trapezoidal, $h = 5$):**
  - $v = [0,\ 213.125,\ 447.5,\ 696.875,\ 960.875,\ 1245.45,\ 1547.9,\ 1862.4,\ \mathbf{2194.9}]$
  - **Velocity at $t = 40\text{ s}$:** $\mathbf{2194.9\text{ m/s}}$ (or $\text{km/s}$ per units).
- **Position $s(40) = \int_0^{40} v(t)\,dt$ (Trapezoidal, $h = 5$):**
  $$s(40) = 5\left[\frac{0 + 2194.9}{2} + 213.125 + 447.5 + 696.875 + 960.875 + 1245.45 + 1547.9 + 1862.4\right] = \mathbf{40357.875}$$

#### 55. **(p. 58, (b) — 2001 Regular Exam (EEE-251C))** Integrate the following function over a range of $x = 1$ to $x = 9$. Use Simpson's $1/3^{\text{rd}}$ rule for (i) $h = 1$ and (ii) $h = 2$. Determine the value of the integration by analytical method also and compare the result with that obtained by numerical method: $\int(2x^2 + 3x + 10)\,dx$

- **Analytical value:** $\left[\frac{2}{3}x^3 + \frac{3}{2}x^2 + 10x\right]_1^9 = \left(486 + 121.5 + 90\right) - \left(\frac{2}{3} + 1.5 + 10\right) = 697.5 - 12.1667 = \mathbf{685.3333}$.
- **(i) $h = 1$ ($n = 8$, $y = [15,\ 24,\ 37,\ 54,\ 75,\ 100,\ 129,\ 162,\ 199]$):**
  $$I = \frac{1}{3}\big[15 + 4(24 + 54 + 100 + 162) + 2(37 + 75 + 129) + 199\big] = \frac{2056}{3} = \mathbf{685.3333}$$
- **(ii) $h = 2$ ($n = 4$, $y = [15,\ 37,\ 75,\ 129,\ 199]$):**
  $$I = \frac{2}{3}\big[15 + 4(37 + 129) + 2(75) + 199\big] = \frac{2}{3}(1028) = \mathbf{685.3333}$$
- **Comparison:** Both match the analytical result **exactly** because Simpson's $1/3$ rule has $O(h^4)$ error proportional to $f^{(4)}(x)$, which is $0$ for any quadratic/cubic polynomial.

#### 56. **(p. 59, (b) — 2000 Regular Exam (EEE-251C, 98 Series))** Evaluate $I = \int_0^1 \frac{1}{1 + x}\,dx$ correct to three decimal places. Use both simpsons and trapezoidal rules and compare their results with comments.

- **Exact value:** $\ln(2) = \mathbf{0.69315}$.
- **With $n = 6$ ($h = 1/6$):** $f(x_i) = [1.00000,\ 0.85714,\ 0.75000,\ 0.66667,\ 0.60000,\ 0.54545,\ 0.50000]$.
  - **Trapezoidal:**
    $$I_{\text{trap}} = \frac{1/6}{2}\big[1 + 2(0.85714 + 0.75 + 0.66667 + 0.6 + 0.54545) + 0.5\big] = \mathbf{0.69488} \quad (\approx 0.695,\ \text{error } 0.00173)$$
  - **Simpson's $1/3$:**
    $$I_{\text{simp}} = \frac{1/6}{3}\big[1 + 4(0.85714 + 0.66667 + 0.54545) + 2(0.75 + 0.6) + 0.5\big] = \mathbf{0.69317} \quad (\approx \mathbf{0.693},\ \text{error } 0.00002)$$
- **Comment:** Simpson's $1/3$ achieves exact 3-decimal-place accuracy ($0.693$) with $n=6$, whereas Trapezoidal still has error in the 3rd decimal place ($0.695$).

#### 57. **(p. 60, (b) — 1999 Semester Exam (EEE-251C, 97 Series))** Derive Simpson's rule for numerical integration. Write a computer program to evaluate the integral $I = \int_{x_0}^{x_n} y\,dx = \frac{h}{2}\left(y_0 + 2(y_1 + y_2 + \dots) + y_n\right)$ using trapezoidal rule.

- **Derivation of Simpson's rule:** → *See Q.33 above.*
- **Computer program (Trapezoidal rule):**
```python
def trapezoidal(f, a, b, n):
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        s += 2 * f(a + i * h)
    return (h / 2.0) * s
```

#### 58. **(p. 64, (b) — 1998 Semester Exam (EEE 251C, 96... Series))** Show that the error in Simpson's $1/3$ rule is given by $-\frac{(b - a)}{180} h^4 y^{\text{iv}}(\bar{x})$.

- **Single-pair error ($[-h, h]$ around $x_1$):**
  - Expand $y(x)$ in Taylor series around $x_1$:
    $$\int_{-h}^{h} y(x)\,dx = 2hy_1 + \frac{h^3}{3}y''_1 + \frac{h^5}{60}y^{(4)}_1 + \dots$$
  - Simpson's $1/3$ approximation:
    $$\frac{h}{3}\big[y(-h) + 4y_1 + y(h)\big] = 2hy_1 + \frac{h^3}{3}y''_1 + \frac{h^5}{36}y^{(4)}_1 + \dots$$
  - Subtracting: $E_1 = \left(\frac{1}{60} - \frac{1}{36}\right)h^5 y^{(4)}(\xi_1) = -\frac{h^5}{90}y^{(4)}(\xi_1)$.
- **Total error over $n/2$ pairs ($n = \frac{b-a}{h}$):**
  $$E = \frac{n}{2}\left(-\frac{h^5}{90}y^{(4)}(\bar{x})\right) = \mathbf{-\frac{b - a}{180}h^4 y^{(4)}(\bar{x})}$$

#### 59. **(p. 64, (c) — 1998 Semester Exam (EEE 251C, 96... Series))** A rocket is launched from the ground. Its acceleration is measured at every $5$ seconds as shown in the table below. Find the velocity and position of the rocket at $t = 35$ second. Use Trapezoidal as well as Simpson's rule and comment on the difference of the two results.

| $t$ in sec | 0 | 5 | 10 | 15 | 20 | 25 | 30 | 35 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $a(t)$ in km/sec | 40.00 | 45.25 | 48.5 | 51.25 | 54.35 | 59.48 | 61.5 | 64.3 |

- **Trapezoidal rule ($h = 5\text{ s}$):**
  - Velocity $v(35) = \mathbf{1862.4\text{ km/s}}$ (from Q.54 table: $v = [0,\ 213.125,\ 447.5,\ 696.875,\ 960.875,\ 1245.45,\ 1547.9,\ 1862.4]$).
  - Position $s(35) = \frac{5}{2}\big[0 + 2(213.125 + 447.5 + 696.875 + 960.875 + 1245.45 + 1547.9) + 1862.4\big] = \mathbf{30214.625\text{ km}}$.
- **Simpson's rule ($n = 7$, use Simpson's $1/3$ on $[0, 30]$ + Trapezoidal on $[30, 35]$, or Simpson's $1/3$ on $[0, 20]$ + $3/8$ on $[20, 35]$):**
  - $v(35) = \frac{5}{3}[40 + 4(45.25) + 2(48.5) + 4(51.25) + 54.35] + \frac{3(5)}{8}[54.35 + 3(59.48) + 3(61.5) + 64.3] = 962.25 + 902.981 = \mathbf{1865.23\text{ km/s}}$.
  - Integrating $v(t)$ similarly gives $s(35) \approx \mathbf{30225\text{ km}}$.
- **Comment:** The results differ slightly because $a(t)$ is nearly linear, so Trapezoidal ($O(h^2)$) is already very close to Simpson's ($O(h^4)$).

#### 60. **(p. 68, Example 5.3.1 — Handwritten Class Problem (ALL CT QUESTION))** The outflow concentration from a reactor is measured at a number of time instants over 24 hrs period. The flow rate of the outflow in $\text{m}^3/\text{s}$ can be computed with $Q(t) = 20 + 10\sin\left\{\frac{2\pi}{24}(t - 10)\right\}$. Using the Simpson's $1/3$ method, determine the flow weighted average concentration leaving the reactor over the $24$ hour period using $\bar{C} = \frac{\int_0^t Q(t)C(t)\,dt}{\int_0^t Q(t)\,dt}$.

| time (h) | 0 | 4 | 8 | 12 | 16 | 20 | 24 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $C$ (mg/L) | 1 | 2 | 2.3 | 4 | 5.5 | 3 | 1.2 |

- **Compute $Q(t)$ and $Q(t)C(t)$ at $h = 4\text{ hr}$:**
  - $t = 0$: $Q = 15.000$, $QC = 15.000$
  - $t = 4$: $Q = 10.000$, $QC = 20.000$
  - $t = 8$: $Q = 15.000$, $QC = 34.500$
  - $t = 12$: $Q = 25.000$, $QC = 100.000$
  - $t = 16$: $Q = 30.000$, $QC = 165.000$
  - $t = 20$: $Q = 25.000$, $QC = 75.000$
  - $t = 24$: $Q = 15.000$, $QC = 18.000$
- **Apply Simpson's $1/3$ ($n = 6, h = 4$):**
  - $\int_0^{24} Q(t)C(t)\,dt = \frac{4}{3}[15 + 4(20) + 2(34.5) + 4(100) + 2(165) + 4(75) + 18] = \mathbf{1616.0\text{ mg}\cdot\text{m}^3/\text{L}}$
  - $\int_0^{24} Q(t)\,dt = \frac{4}{3}[15 + 4(10) + 2(15) + 4(25) + 2(30) + 4(25) + 15] = \mathbf{480.0\text{ m}^3}$
- **Flow-weighted average concentration:** $\bar{C} = \frac{1616}{480} = \mathbf{3.3667\text{ mg/L}}$.

---

### **Romberg Integration, Gauss Quadrature & Double Integration**

> [!abstract]- Core Concepts: Romberg Integration, Gauss Quadrature & Double Integration
> - **Romberg Integration (Richardson Extrapolation on Trapezoidal Rule):**
>   $$R_{i, j} = R_{i, j-1} + \frac{R_{i, j-1} - R_{i-1, j-1}}{4^j - 1}, \quad \text{Error} = O(h^{2(j+1)})$$
>   - Level 1 ($j=0$): Trapezoidal $O(h^2)$
>   - Level 2 ($j=1$): $O(h^4)$ (equivalent to Simpson's $1/3$)
>   - Level 3 ($j=2$): $O(h^6)$ (equivalent to Boole's rule)
> - **2-Point Gauss-Legendre Quadrature:**
>   $$\int_{-1}^{1} f(t)\,dt \approx f\!\left(-\frac{1}{\sqrt{3}}\right) + f\!\left(\frac{1}{\sqrt{3}}\right)$$
>   For $[a, b]$: $x = \frac{b-a}{2}t + \frac{a+b}{2}$, $dx = \frac{b-a}{2}\,dt$.
> - **Double Integration:** Apply 1D Trapezoidal or Simpson's rule first along $y$ (holding $x$ fixed), then along $x$.

#### 61. **(p. 4, (24) — Theory Questions EEE 3109)** What is the basis of Romberg's integration? Why is this integration technique used?

- **Basis:** Romberg integration combines **composite Trapezoidal rule** estimates at successively halved step sizes ($h, h/2, h/4, \dots$) using **Richardson extrapolation** to systematically cancel higher-order error terms ($O(h^2), O(h^4), O(h^6), \dots$).
- **Why used:** It achieves **very high accuracy** ($O(h^{2k})$) with relatively few function evaluations, reuses previous Trapezoidal points, and provides built-in error estimation between levels.

#### 62. **(p. 19, (b) — Topic 7: Numerical Integration & Differentiation (Series 21))** A separately excited DC generator having a winding inductance of $1\text{ H}$ is feeding a $10\ \Omega$ resistive load. The current voltage relationship is given by $E(t) = L\frac{dI(t)}{dt} + RI(t)$. Solving the above equation, the inductor current is calculated for $6\text{ sec.}$ with an interval of $0.5\text{ sec.}$ Now, find the energy consumed by the resistor by performing Romberg integration up to level $3$, so that the order of error is $O(h^6)$.

| $t$ | 0 | 0.5 | 1 | 1.5 | 2 | 2.5 | 3 | 3.5 | 4 | 4.5 | 5 | 5.5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $I(t)$ | 0 | 3.93 | 6.32 | 7.77 | 8.65 | 9.18 | 9.50 | 9.70 | 9.82 | 9.89 | 9.93 | 9.96 | 9.98 |

- **Energy formula:** $E_R = \int_0^6 I^2(t)R\,dt = 10 \int_0^6 I^2(t)\,dt$.
- **Compute $I^2(t)$ at $t = 0, 0.5, \dots, 6.0$:**
  - $I^2 = [0,\ 15.4449,\ 39.9424,\ 60.3729,\ 74.8225,\ 84.2724,\ 90.2500,\ 94.0900,\ 96.4324,\ 97.8121,\ 98.6049,\ 99.2016,\ 99.6004]$
- **Trapezoidal levels ($h = 2.0, 1.0, 0.5\text{ s}$) on $\int_0^6 I^2\,dt$:**
  - $R_{0,0}$ ($h=2.0$): $\frac{2.0}{2}[0 + 2(74.8225 + 96.4324) + 99.6004] = 442.1102$
  - $R_{1,0}$ ($h=1.0$): $\frac{1.0}{2}[0 + 2(39.9424 + 74.8225 + 90.25 + 96.4324 + 98.6049) + 99.6004] = 449.8524$
  - $R_{2,0}$ ($h=0.5$): $\frac{0.5}{2}[0 + 2\sum_{k=1}^{11} I_k^2 + 99.6004] = 450.5232$
- **Richardson Extrapolation:**
  - Level 2 ($O(h^4)$): $R_{1,1} = \frac{4(449.8524) - 442.1102}{3} = 452.4331$, $\quad R_{2,1} = \frac{4(450.5232) - 449.8524}{3} = 450.7467$
  - Level 3 ($O(h^6)$): $R_{2,2} = \frac{16(450.7467) - 452.4331}{15} = 450.6343$
- **Total energy ($R = 10\ \Omega$):** $E_R = 10 \times 450.6343 = \mathbf{4506.34\text{ J}}$
  *(Note: Using $h = 6, 3, 1.5\text{ s}$ gives $R_{2,2} = 456.1415 \implies E_R = 4561.42\text{ J}$.)*

#### 63. **(p. 20, 6(a) — Topic 7: Numerical Integration & Differentiation (Series 18))** Deduce the expression of Romberg integration.

- The Trapezoidal rule error expansion is $I = I(h) + c_1 h^2 + c_2 h^4 + \dots$
- Halving the step size to $h/2$ gives: $I = I(h/2) + c_1\frac{h^2}{4} + c_2\frac{h^4}{16} + \dots$
- Multiply the second equation by $4$ and subtract the first to eliminate $c_1 h^2$:
  $$3I = 4I(h/2) - I(h) + O(h^4) \implies I_1 = \mathbf{\frac{4I(h/2) - I(h)}{3}}$$
- Repeating this recursively for level $k$ gives **Romberg's general formula**:
  $$R_{i,k} = \frac{4^k R_{i,k-1} - R_{i-1,k-1}}{4^k - 1}$$

#### 64. **(p. 27, (c) — 2023 Odd Semester (EEE 3109))** A series RL circuit consists of an inductor (L) of $1\text{ H}$, a resistor of $1\ \Omega$, and a DC voltage source (E) of $10\text{ V}$ has the following inductor current dynamics: $E(t) = L\frac{dT(t)}{dt} + RI(t)$. Solve the above equation, the inductor current is calculated for $6\text{ sec}$ with an interval of $0.5\text{ sec}$. Now, find the energy consumed by the resistor by performing Romberg integration upto level $3$, so the order of error is $O(h^6)$.

| $t$ | 0 | 0.5 | 1.0 | 1.5 | 2.0 | 2.5 | 3.0 | 3.5 | 4.0 | 4.5 | 5.0 | 5.5 | 6.0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $I(t)$ | 0 | 3.93 | 6.32 | 7.77 | 8.65 | 9.18 | 9.50 | 9.70 | 9.82 | 9.89 | 9.93 | 9.96 | 9.98 |

→ *Same table and Romberg steps as Q.62 above, except $R = 1\ \Omega$:*
- **Energy consumed:** $E_R = 1 \times 450.6343 = \mathbf{450.63\text{ J}}$ (with $h = 2, 1, 0.5\text{ s}$) or $\mathbf{456.14\text{ J}}$ (with $h = 6, 3, 1.5\text{ s}$).

#### 65. **(p. 29, (b) — 2022 Odd Semester (EEE 3109))** The finite sheet $0 \le x \le 1, 0 \le y \le 1$ on the $z = 0$ plane has a charge density $\rho_s = xy(x^2 + y^2 + 25)^{3/2}\ \text{nC/m}^2$. Find the total charge using both trapezoidal and Simpson's methods. Hint: Use surface integration technique.

- **Total charge:** $Q = \int_0^1 \int_0^1 xy(x^2 + y^2 + 25)^{3/2}\,dx\,dy$. Using $h = k = 0.5$ ($x, y \in \{0, 0.5, 1.0\}$):
  - $\rho_s(x, y) = 0$ whenever $x = 0$ or $y = 0$.
  - $\rho_s(0.5, 0.5) = 32.8178$, $\rho_s(0.5, 1.0) = \rho_s(1.0, 0.5) = 68.1803$, $\rho_s(1.0, 1.0) = 140.2961$.
- **Trapezoidal Rule:** $Q_{\text{trap}} = \frac{0.5}{2}\frac{0.5}{2}[4(32.8178) + 2(68.1803) + 2(68.1803) + 140.2961] = \mathbf{33.6280\text{ nC}}$.
- **Simpson's $1/3$ Rule:** $Q_{\text{simp}} = \frac{0.5}{3}\frac{0.5}{3}[16(32.8178) + 4(68.1803) + 4(68.1803) + 140.2961] = \mathbf{33.1482\text{ nC}}$.

#### 66. **(p. 29, Q. 6(a) — 2022 Odd Semester (EEE 3109))** For Romberg integration, show that, $I\left(h, \frac{h}{2}\right) = \frac{1}{3}\left[4I\left(\frac{h}{2}\right) - I(h)\right]$; where symbols have their usual meaning.

→ *Very similar to Q.63 above — see answer to Q.63.*

#### 67. **(p. 31, Q. 7(a) — 2020 Odd Semester (EEE 3109))** What is the basis of Romberg integration? Why is this integration technique used?

→ *Exact duplicate of Q.61 above — see answer to Q.61.*

#### 68. **(p. 33, (b) — 2018 Odd Semester (EEE 3109))** Integrate $\int_0^{\frac{\pi}{4}} \sqrt{\cos x}\,dx$ using Gauss quadrature method.

- **Transform $[0, \pi/4]$ to $[-1, 1]$:**
  $$x = \frac{\pi}{8}t + \frac{\pi}{8}, \quad dx = \frac{\pi}{8}\,dt$$
- **2-Point Gauss-Legendre nodes ($t = \pm 1/\sqrt{3} = \pm 0.57735$):**
  - $x_1 = \frac{\pi}{8}(1 - 0.57735) = 0.16597\text{ rad} \implies \sqrt{\cos x_1} = 0.99311$
  - $x_2 = \frac{\pi}{8}(1 + 0.57735) = 0.61942\text{ rad} \implies \sqrt{\cos x_2} = 0.90233$
- **Integral:**
  $$I \approx \frac{\pi}{8}\big(0.99311 + 0.90233\big) = \mathbf{0.74434}$$

#### 69. **(p. 35, (b) — 2017 Odd Semester (EEE 3109))** Deduce the expression of Two-point Gauss-Legendre formula for numerical integration.

- Let $\int_{-1}^{1} f(x)\,dx \approx c_1 f(x_1) + c_2 f(x_2)$ be **exact for polynomials up to degree 3** ($1, x, x^2, x^3$):
  1. $f(x) = 1 \implies c_1 + c_2 = 2$
  2. $f(x) = x \implies c_1 x_1 + c_2 x_2 = 0$
  3. $f(x) = x^2 \implies c_1 x_1^2 + c_2 x_2^2 = \frac{2}{3}$
  4. $f(x) = x^3 \implies c_1 x_1^3 + c_2 x_2^3 = 0$
- **Solving the 4 equations:**
  - $c_1 = c_2 = 1$, $x_1 = -\frac{1}{\sqrt{3}}$, $x_2 = \frac{1}{\sqrt{3}}$.
- **Formula:**
  $$\int_{-1}^{1} f(x)\,dx \approx \mathbf{f\!\left(-\frac{1}{\sqrt{3}}\right) + f\!\left(\frac{1}{\sqrt{3}}\right)}$$

#### 70. **(p. 35, Q. 6(a) — 2017 Odd Semester (EEE 3109))** Deduce the expression for error in trapezoidal rule. Hence deduce the expression of Romberg integration.

→ *Combines Q.27 and Q.63 above — see answers to Q.27 and Q.63.*

#### 71. **(p. 38, (d) — 2016 Odd Semester (EEE 3109))** **[figure Involved]** Derive the 2-point Gauss-Quadrature formula for numerical integration. Hence obtain the average value of the following waveform using the formula.

![[attachments/fig_p38_d.png]]

- **Derivation:** → *See Q.69 above.*
- **Waveform from figure:** Sawtooth wave with period $T = 2$, $i(t) = 5t$ for $0 \le t < 2$ (ramping from $0$ to $10$).
- **Map $[0, 2]$ to $[-1, 1]$:** $t = u + 1$, $dt = du \implies i(u) = 5(u + 1)$.
- **2-point Gauss Quadrature:**
  $$\int_0^2 i(t)\,dt \approx i\!\left(1 - \frac{1}{\sqrt{3}}\right) + i\!\left(1 + \frac{1}{\sqrt{3}}\right) = 5\left(1 - \frac{1}{\sqrt{3}}\right) + 5\left(1 + \frac{1}{\sqrt{3}}\right) = 10$$
- **Average value:** $I_{\text{avg}} = \frac{1}{T}\int_0^T i(t)\,dt = \frac{10}{2} = \mathbf{5}$.

#### 72. **(p. 43, (b) — 2008 Semester Exam (EEE 251))** Evaluate $I = \int_0^1 \int_0^1 e^{x+y}\,dx\,dy$ using trapezoidal rule and Simpson's rule. Consider $h = 0.5$. Make a comment on the results obtained by two methods.

- **Exact value:** $(e - 1)^2 = \mathbf{2.95249}$.
- **Grid values ($h = k = 0.5$, $x, y \in \{0, 0.5, 1.0\}$):**

| $x \backslash y$ | $0$ | $0.5$ | $1.0$ |
| --- | --- | --- | --- |
| $0$ | $1.00000$ | $1.64872$ | $2.71828$ |
| $0.5$ | $1.64872$ | $2.71828$ | $4.48169$ |
| $1.0$ | $2.71828$ | $4.48169$ | $7.38906$ |

- **Trapezoidal rule ($h = 0.5$):**
  - Integrate rows along $y$: $I_0 = 0.25[1 + 2(1.64872) + 2.71828] = 1.75393$, $I_{0.5} = 2.89174$, $I_{1.0} = 4.76768$.
  - Integrate along $x$: $I_{\text{trap}} = 0.25[1.75393 + 2(2.89174) + 4.76768] = \mathbf{3.07627}$ (Error $= 4.19\%$).
- **Simpson's $1/3$ rule ($h = 0.5$):**
  - Integrate rows along $y$: $I_0 = \frac{0.5}{3}[1 + 4(1.64872) + 2.71828] = 1.71886$, $I_{0.5} = 2.83393$, $I_{1.0} = 4.67235$.
  - Integrate along $x$: $I_{\text{simp}} = \frac{0.5}{3}[1.71886 + 4(2.83393) + 4.67235] = \mathbf{2.95448}$ (Error $= 0.067\%$).
- **Comment:** Simpson's $1/3$ is vastly more accurate ($O(h^4)$ vs $O(h^2)$) for the same grid size.

#### 73. **(p. 46, (b) — 2007 Regular Exam (EEE-251))** Evaluate the double integral $\int_{x=0}^{8}\int_{y=0}^{6}(2xy + 2x - x^2 - 2y^2 + 72)\,dx\,dy$.

- **Grid values ($h_x = 4, h_y = 3$, $x \in \{0, 4, 8\}$, $y \in \{0, 3, 6\}$):**
  - $y = 0$: $f(0,0) = 72,\ f(4,0) = 64,\ f(8,0) = 24$
  - $y = 3$: $f(0,3) = 54,\ f(4,3) = 70,\ f(8,3) = 54$
  - $y = 6$: $f(0,6) = 0,\ f(4,6) = 40,\ f(8,6) = 48$
- **1D Simpson's $1/3$ along $x$ ($h_x = 4$):**
  - $I(y=0) = \frac{4}{3}[72 + 4(64) + 24] = \frac{4}{3}(352) = 469.3333$
  - $I(y=3) = \frac{4}{3}[54 + 4(70) + 54] = \frac{4}{3}(388) = 517.3333$
  - $I(y=6) = \frac{4}{3}[0 + 4(40) + 48] = \frac{4}{3}(208) = 277.3333$
- **1D Simpson's $1/3$ along $y$ ($h_y = 3$):**
  $$I = \frac{3}{3}\big[469.3333 + 4(517.3333) + 277.3333\big] = \mathbf{2816} \quad (\text{exact, since integrand is quadratic})$$

#### 74. **(p. 46, (c) — 2007 Regular Exam (EEE-251))** Determine the rms value of the voltage $v = 10\sin(2\pi \times 50t)$ using Romberg integration formula. Check your result confirming $V_{\text{rms}} = V_m/\sqrt{2}$.

- **RMS definition over half-period $[0, 0.01\text{ s}]$ ($T/2 = 1/100\text{ s}$):**
  $$V_{\text{rms}} = \sqrt{\frac{1}{0.01}\int_0^{0.01} 100\sin^2(100\pi t)\,dt}$$
- **Romberg integration on $f(t) = 100\sin^2(100\pi t)$:**
  - $h = 0.01$ ($n=1$): $R_{0,0} = \frac{0.01}{2}[0 + 0] = 0$
  - $h = 0.005$ ($n=2$): $R_{1,0} = \frac{0.005}{2}[0 + 2(100) + 0] = 0.5 \implies R_{1,1} = \frac{4(0.5)-0}{3} = 0.6667$
  - $h = 0.0025$ ($n=4$): $R_{2,0} = \frac{0.0025}{2}[0 + 2(50 + 100 + 50) + 0] = 0.5 \implies R_{2,1} = \frac{4(0.5)-0.5}{3} = 0.5 \implies R_{2,2} = \frac{16(0.5)-0.6667}{15} = 0.4889$ (and $R_{3,0}=0.5 \implies R_{3,2} = 0.5000$)
- **Result:** $V_{\text{rms}} = \sqrt{\frac{0.5}{0.01}} = \sqrt{50} = \mathbf{7.071\text{ V}} = \frac{10}{\sqrt{2}}$.

#### 75. **(p. 47, (b) — 2006 Semester Exam (EEE 251))** Evaluate the integral of $f(x) = 0.2 + 25x - 200x^2$ from $a = 0$ to $b = 0.8$ using Romberg integration.

- **Function values:** $f(0) = 0.2$, $f(0.2) = -2.8$, $f(0.4) = -21.8$, $f(0.6) = -56.8$, $f(0.8) = -107.8$.
- **Trapezoidal values:**
  - $n = 1$ ($h=0.8$): $R_{0,0} = \frac{0.8}{2}(0.2 - 107.8) = -43.04$
  - $n = 2$ ($h=0.4$): $R_{1,0} = \frac{0.4}{2}[0.2 + 2(-21.8) - 107.8] = -30.24$
  - $n = 4$ ($h=0.2$): $R_{2,0} = \frac{0.2}{2}[0.2 + 2(-2.8 - 21.8 - 56.8) - 107.8] = -27.04$
- **Extrapolation:**
  - $R_{1,1} = \frac{4(-30.24) - (-43.04)}{3} = \mathbf{-25.9733}$
  - $R_{2,1} = \frac{4(-27.04) - (-30.24)}{3} = \mathbf{-25.9733}$
  - $R_{2,2} = \mathbf{-25.9733}$ (exact, since $f(x)$ is quadratic).

#### 76. **(p. 47, Q. 5(a) — 2006 Semester Exam (EEE 251))** Evaluate the integral $I = \int_1^2 \int_1^3 \frac{dx\,dy}{x + y}$ using the trapezoidal rule with $h = k = 0.5$, where $h$ and $k$ are intervals for variables of $x$ and $y$ respectively.

- **Grid:** $x \in \{1.0, 1.5, 2.0\}$, $y \in \{1.0, 1.5, 2.0, 2.5, 3.0\}$.
- **Integrating along $x$ first (Trapezoidal, $h=0.5$):**
  - $I(y=1.0) = 0.25(0.5 + 2(0.4) + 0.3333) = 0.40833$
  - $I(y=1.5) = 0.25(0.4 + 2(0.3333) + 0.2857) = 0.33810$
  - $I(y=2.0) = 0.25(0.3333 + 2(0.2857) + 0.25) = 0.28869$
  - $I(y=2.5) = 0.25(0.2857 + 2(0.25) + 0.2222) = 0.25198$
  - $I(y=3.0) = 0.25(0.25 + 2(0.2222) + 0.2) = 0.22361$
- **Integrating along $y$ (Trapezoidal, $k=0.5$):**
  $$I = \frac{0.5}{2}\big[0.40833 + 2(0.33810 + 0.28869 + 0.25198) + 0.22361\big] = \mathbf{0.59737}$$
