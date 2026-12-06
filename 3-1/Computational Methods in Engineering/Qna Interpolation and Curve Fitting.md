# EEE 3109 — Interpolation and Curve Fitting (QnA)

**Syllabus:** Least Square Regression, Polynomial, Spline interpolation, Double interpolation.

> **Questions:** [[Q Interpolation and Curve Fitting]]

---

### **Least Squares Regression (Linear, Polynomial & Non-Linear)**

> [!abstract]- Core Concepts: Least Squares Regression
> - **Curve Fitting Approaches:**
>   1. **Least Squares Regression:** Used for **noisy/experimental** data; derives a single smooth curve minimizing the sum of squared residuals $S_r = \sum_{i=1}^n (y_i - \hat{y}_i)^2$ (does *not* pass through every point).
>   2. **Interpolation:** Used for **exact/precise** tabulated data; passes *exactly* through every data point.
> - **Linear Regression ($y = a_0 + a_1 x$):**
>   $$a_1 = \frac{n\sum x_i y_i - \sum x_i \sum y_i}{n\sum x_i^2 - (\sum x_i)^2}, \qquad a_0 = \bar{y} - a_1\bar{x}$$
> - **Polynomial Regression ($y = a_0 + a_1 x + \dots + a_m x^m$):** Solve $(m+1) \times (m+1)$ normal equations $\left(\sum x_i^{j+k}\right) a_k = \sum x_i^j y_i$.
> - **Linearization of Non-Linear Models:**
>   - **Exponential** $y = ae^{bx} \implies \ln y = \ln a + bx$
>   - **Power** $y = ax^b \implies \ln y = \ln a + b\ln x$
>   - **Sinusoidal** $y = A_0 + C_1\cos(\omega_0 t) + C_2\sin(\omega_0 t)$ (linear in $A_0, C_1, C_2$).
> - **Weighted Least Squares:** Minimizes $S_r = \sum w_i (y_i - \hat{y}_i)^2$ to give more weight to reliable points.

#### 1. **(p. 4, (21) — Theory Questions EEE 3109)** Mention the different type non-linear approaches which are used for fitting exponential and trignometric functions. Explain at least one approach for them. How is it fitted a curve?

- **Approaches:**
  1. **Data Linearization (Transformation):** Transform $y = ae^{bx} \to \ln y = \ln a + bx$, then apply linear least squares.
  2. **Linear Least Squares with Basis Functions (Trigonometric):** Fit $y = a_0 + a_1\cos(\omega_0 t) + b_1\sin(\omega_0 t)$ directly using normal equations (for known $\omega_0$).
  3. **Nonlinear Regression (Gauss-Newton / Levenberg-Marquardt):** Iteratively linearizes $f(x; \mathbf{a})$ via Taylor series when parameters cannot be linearized.
- **Fitting Process (Exponential):** Take $\ln$ of $y_i$ ($Y_i = \ln y_i$), compute $a_1 = b$ and $a_0 = \ln a$ via linear regression on $(x_i, Y_i)$, then recover $a = e^{a_0}$.

#### 2. **(p. 4, (22) — Theory Questions EEE 3109)** Computational algorithm of polynomial regression to fit a quadratic curve.

1. Input $n$ data points $(x_i, y_i)$.
2. Compute sums: $\sum x_i, \sum x_i^2, \sum x_i^3, \sum x_i^4, \sum y_i, \sum x_i y_i, \sum x_i^2 y_i$.
3. Form the $3 \times 3$ normal equation system for $y = a_0 + a_1 x + a_2 x^2$:
   $$\begin{bmatrix} n & \sum x_i & \sum x_i^2 \\ \sum x_i & \sum x_i^2 & \sum x_i^3 \\ \sum x_i^2 & \sum x_i^3 & \sum x_i^4 \end{bmatrix} \begin{bmatrix} a_0 \\ a_1 \\ a_2 \end{bmatrix} = \begin{bmatrix} \sum y_i \\ \sum x_i y_i \\ \sum x_i^2 y_i \end{bmatrix}$$
4. Solve for $a_0, a_1, a_2$ using Gauss elimination.

#### 3. **(p. 7, (44) — Theory Questions EEE 3109)** Discuss least square curve fitting technique. Why is this technique best for curve fitting?

- **Technique:** Minimizes the sum of squared residuals $S_r = \sum_{i=1}^n (y_i - \hat{y}_i)^2$ to find model parameters.
- **Why it is the best:**
  1. Squaring prevents positive and negative errors from canceling out.
  2. Penalizes large outliers more heavily than small noise.
  3. Differentiating $S_r$ yields a **unique, closed-form linear system** (normal equations) with a guaranteed global minimum.

#### 4. **(p. 16, (b) — Topic 5: Curve Fitting (Series 18))** Write the algorithm of linear regression method.
*(Exact duplicate also on: p. 2, (6) (Theory Questions EEE 3109))*

1. Input $(x_i, y_i)$ for $i = 1, \dots, n$.
2. Compute $S_x = \sum x_i$, $S_y = \sum y_i$, $S_{xx} = \sum x_i^2$, $S_{xy} = \sum x_i y_i$.
3. Compute slope $a_1 = \frac{n S_{xy} - S_x S_y}{n S_{xx} - S_x^2}$ and intercept $a_0 = \frac{S_y - a_1 S_x}{n}$.
4. Output $y = a_0 + a_1 x$.

#### 5. **(p. 16, (b) — Topic 5: Curve Fitting (Series 17))** From an experiment... *(Rest of question cut off in Topic-Wise scan on p. 16; complete question appears in 2020 Odd Semester Exam Q.5(b), p. 31.)*

→ *See complete question and solution in Q.14 below.*

#### 6. **(p. 16, (c) — Topic 5: Curve Fitting (Series 17))** **[figure Involved]** Consider the RC circuit, when the switch S is ON at $t = 0$, the voltage across the resistance is determined by the experimental setup are given below:

| $t\text{(s)}$ | 0 | 0.3 | 0.6 | 0.9 | 1.2 | 1.5 | 1.8 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $V_R(t)$ | 20 | 10 | 5 | 2.5 | 1.25 | 0.625 | 0.375 |

Determine the input voltage and time constant of this circuit.

![[attachments/fig_p16_c.png]]

Model: $V_R(t) = V_i e^{-t/\tau} \implies \ln V_R = \ln V_i - \frac{1}{\tau} t$. Let $x_i = t_i$ and $Y_i = \ln V_R(t_i)$ ($n = 7$):
- $\sum x_i = 6.3$, $\sum Y_i = 6.59636$, $\sum x_i^2 = 8.19$, $\sum x_i Y_i = 0.278374$.
- Slope: $b_1 = -\frac{1}{\tau} = \frac{n\sum x_i Y_i - \sum x_i \sum Y_i}{n\sum x_i^2 - (\sum x_i)^2} = \frac{7(0.278374) - (6.3)(6.59636)}{7(8.19) - 6.3^2} = -2.2454 \implies \tau = \frac{1}{2.2454} = \mathbf{0.4454\text{ s}}$
- Intercept: $b_0 = \ln V_i = \frac{\sum Y_i - b_1\sum x_i}{n} = \frac{6.59636 - (-2.2454)(6.3)}{7} = 2.9632 \implies V_i = e^{2.9632} = \mathbf{19.36\text{ V}}$.

#### 7. **(p. 16, Q. 5(a) — Topic 5: Curve Fitting (Series 18))** The resonant wavelength in a fibre optic sensing system for the change in the sample refractive index is given below. Fit a second order (quadratic) polynomial to the data points.

| Refractive index | 1.33 | 1.34 | 1.35 | 1.36 | 1.37 | 1.38 |
| --- | --- | --- | --- | --- | --- | --- |
| Resonant wavelength (nm) | 600 | 610 | 630 | 650 | 730 | 780 |

For $\lambda = a_0 + a_1 n + a_2 n^2$ ($N = 6$):
- Summations: $\sum n_i = 8.13$, $\sum n_i^2 = 11.0179$, $\sum n_i^3 = 14.9340$, $\sum n_i^4 = 20.2452$, $\sum \lambda_i = 4000$, $\sum n_i\lambda_i = 5426.4$, $\sum n_i^2\lambda_i = 7362.64$.
- Normal equations:
  $$\begin{bmatrix} 6 & 8.13 & 11.0179 \\ 8.13 & 11.0179 & 14.9340 \\ 11.0179 & 14.9340 & 20.2452 \end{bmatrix} \begin{bmatrix} a_0 \\ a_1 \\ a_2 \end{bmatrix} = \begin{bmatrix} 4000 \\ 5426.4 \\ 7362.64 \end{bmatrix}$$
- Solving via Gauss elimination gives:
  $$\lambda(n) = \mathbf{139947.43 - 209271.43\,n + 78571.43\,n^2}$$

#### 8. **(p. 17, Q.6 (clipped fragment) — Topic 5: Curve Fitting (Series 15))** *[Partially clipped right-hand fragment in Topic-Wise scan:]* ...points? Briefly [04] / ...technique. [04] / [table tail:] `6 | 299.5` *(Full 2018 Odd Semester questions appear on p. 33.)*

→ *See complete questions and solutions in Q.17 and Q.18 below.*

#### 9. **(p. 27, (b) — 2023 Odd Semester (EEE 3109))** In a power system, the relationship between the load demand (in MW) and the generation cost (in \$/h) is nonlinear. The following data represents the load demand and the corresponding generation cost:

| Load demand (MW) | 50 | 100 | 150 | 200 | 250 |
| --- | --- | --- | --- | --- | --- |
| Generation Cost (\$/h) | 1200 | 2400 | 4300 | 7000 | 10500 |

Develop a second order polynomial regression model to fit the given data and determine the coefficients of the polynomial that best describes the load demand-generation cost relationship.
*(Exact duplicate also on: p. 16, (b) (Topic 5: Curve Fitting (Series 20)))*

For $C(P) = a_0 + a_1 P + a_2 P^2$ ($n = 5$):
- Summations: $\sum P_i = 750$, $\sum P_i^2 = 137500$, $\sum P_i^3 = 2.8125\times 10^7$, $\sum P_i^4 = 6.11875\times 10^9$, $\sum C_i = 25400$, $\sum P_i C_i = 4.97\times 10^6$, $\sum P_i^2 C_i = 1.06\times 10^9$.
- Normal equations:
  $$\begin{bmatrix} 5 & 750 & 137500 \\ 750 & 137500 & 2.8125\times 10^7 \\ 137500 & 2.8125\times 10^7 & 6.11875\times 10^9 \end{bmatrix} \begin{bmatrix} a_0 \\ a_1 \\ a_2 \end{bmatrix} = \begin{bmatrix} 25400 \\ 4.97\times 10^6 \\ 1.06\times 10^9 \end{bmatrix}$$
- Solving gives $a_0 = 820$, $a_1 = 0.1143$, $a_2 = 0.1543$:
  $$C(P) = \mathbf{820 + 0.1143\,P + 0.1543\,P^2}$$

#### 10. **(p. 27, (b) — 2023 Odd Semester (EEE 3109))** Write down a computational algorithm of polynomial regression to fit a quadratic curve.

→ *Exact duplicate of Q.2 above — see answer to Q.2.*

#### 11. **(p. 27, (c) — 2023 Odd Semester (EEE 3109))** The following data was taken from an experiment that measured current in a wire for various imposed voltage on the basis of a linear regression of these data. Determine current of a voltage of $3.5\text{ V}$. Plot the line and data, and then evaluate the fit.

| $V$ (V) | 2 | 3 | 4 | 5 | 7 | 10 |
| --- | --- | --- | --- | --- | --- | --- |
| $I$ (A) | 5.2 | 7.8 | 10.7 | 13 | 19.3 | 2.5 |
*(Exact duplicate also on: p. 15, (c) (Topic 5: Curve Fitting (Series 20)))*

- **Summations ($n = 6$):** $\sum V_i = 31$, $\sum I_i = 58.5$, $\sum V_i^2 = 203$, $\sum V_i I_i = 301.7$.
- **Linear Regression:**
  $$a_1 = \frac{6(301.7) - (31)(58.5)}{6(203) - 31^2} = \frac{-3.3}{257} = -0.01284, \qquad a_0 = \frac{58.5 - (-0.01284)(31)}{6} = 9.81634$$
  $$\implies I = \mathbf{9.8163 - 0.01284\,V}$$
- **Prediction at $V = 3.5\text{ V}$:** $I(3.5) = 9.8163 - 0.01284(3.5) = \mathbf{9.771\text{ A}}$.
- **Fit Evaluation:** Very poor fit ($R^2 \approx 0$) because the point $(10, 2.5)$ is a severe outlier (compare with $(10, 27.5)$ in Q.25).

#### 12. **(p. 27, Q. 5(a) — 2023 Odd Semester (EEE 3109))** Mention different non-linear approaches which are used for fitting exponential and trigonometric functions. Explain at least one approach for them. How is it fitted a curve?

→ *Exact duplicate of Q.1 above — see answer to Q.1.*

#### 13. **(p. 29, (b) — 2022 Odd Semester (EEE 3109))** The data below represents the bacterial growth in a liquid culture over a number of days.

| Day | 0 | 4 | 8 | 12 | 16 | 20 |
| --- | --- | --- | --- | --- | --- | --- |
| Amount $\times 10^6$ | 67 | 84 | 98 | 125 | 149 | 185 |

Find a best-fit equation to the data trend. Try several possibilities-(i) linear, (ii) parabolic, and (iii) exponential. Also predict the amount of bacteria after $40$ days.
*(Exact duplicate also on: p. 16, (b) (Topic 5: Curve Fitting (Series 19)))*

Here $n = 6$, $\sum t_i = 60$, $\sum t_i^2 = 880$, $\sum t_i^3 = 14400$, $\sum t_i^4 = 250624$, $\sum y_i = 708$, $\sum t_i y_i = 8704$, $\sum t_i^2 y_i = 137760$:
- **(i) Linear ($y = a_0 + a_1 t$):** $a_1 = \frac{6(8704)-60(708)}{6(880)-60^2} = 5.8$, $a_0 = \frac{708-5.8(60)}{6} = 60.0 \implies y = \mathbf{60.0 + 5.8\,t}$ ($R^2 = 0.9755$) $\implies y(40) = 60 + 5.8(40) = \mathbf{292.0 \times 10^6}$
- **(ii) Parabolic ($y = a_0 + a_1 t + a_2 t^2$):** Solving $\begin{bmatrix} 6 & 60 & 880 \\ 60 & 880 & 14400 \\ 880 & 14400 & 250624 \end{bmatrix}\begin{bmatrix} a_0 \\ a_1 \\ a_2 \end{bmatrix} = \begin{bmatrix} 708 \\ 8704 \\ 137760 \end{bmatrix}$ gives $y = \mathbf{68.036 + 2.787\,t + 0.1507\,t^2}$ ($R^2 = 0.9979$) $\implies y(40) = 68.036 + 2.787(40) + 0.1507(1600) = \mathbf{420.57 \times 10^6}$
- **(iii) Exponential ($y = ae^{bt} \implies \ln y = \ln a + bt$):** $\sum \ln y_i = 28.2731$, $\sum t_i \ln y_i = 296.813 \implies b = \frac{6(296.813)-60(28.2731)}{6(880)-60^2} = 0.05029$, $\ln a = 4.20925 \implies a = 67.306 \implies y = \mathbf{67.306\,e^{0.05029\,t}} \implies y(40) = \mathbf{503.20 \times 10^6}$
- **Best fit:** Parabolic ($R^2 = 0.9979$) or Exponential (physically natural for bacterial growth).

#### 14. **(p. 31, (b) — 2020 Odd Semester (EEE 3109))** From an experimental setup the data of terminal voltage versus speed of a dc motor is recorded below. From those data, $(210, 1190)$ is more reliable than others, so prescribe a weight of $10$ to this point and all other weight are taken as unity.

| Terminal voltage (v) | 180 | 190 | 200 | 205 | 210 | 220 | 230 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Speed (rpm) | 1050 | 1120 | 1150 | 1180 | 1190 | 1197 | 1201 |

Estimate the speed when terminal voltage is $202\text{ V}$ using linear weighted least-square curve fitting.

Weighted normal equations ($\sum w_i = 16$, $\sum w_i x_i = 3325$, $\sum w_i y_i = 18798$, $\sum w_i x_i^2 = 692825$, $\sum w_i x_i y_i = 3912270$):
- $a_1 = \frac{(\sum w_i)(\sum w_i x_i y_i) - (\sum w_i x_i)(\sum w_i y_i)}{(\sum w_i)(\sum w_i x_i^2) - (\sum w_i x_i)^2} = \frac{16(3912270) - (3325)(18798)}{16(692825) - 3325^2} = \mathbf{3.1435}$
- $a_0 = \frac{\sum w_i y_i - a_1\sum w_i x_i}{\sum w_i} = \frac{18798 - 3.1435(3325)}{16} = \mathbf{521.61}$
$$N(V) = \mathbf{521.61 + 3.1435\,V}$$
At $V = 202\text{ V}$: $N(202) = 521.61 + 3.1435(202) = \mathbf{1156.60\text{ rpm}}$.

#### 15. **(p. 31, (c) — 2020 Odd Semester (EEE 3109))** **[figure Involved]** Consider the RC circuit, when the switch S is ON at $t = 0$, the voltage across the resistance is determined by the experimental setup are given below:

| $t\text{(s)}$ | 0 | 0.3 | 0.6 | 0.9 | 1.2 | 1.5 | 1.8 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $V_R(t)$ | 20 | 10 | 5 | 2.5 | 1.25 | 0.625 | 0.375 |

Determine the input voltage and time constant of this circuit.
Hint: Use curve fitting technique.

![[attachments/fig_p31_c_2.png]]

→ *Exact duplicate of Q.6 above — see answer to Q.6 ($V_i = \mathbf{19.36\text{ V}}$, $\tau = \mathbf{0.4454\text{ s}}$).*

#### 16. **(p. 31, Q. 5(a) — 2020 Odd Semester (EEE 3109))** What are the differences between least-square curve fitting and weighted least-square curve fitting? Which one gives better results and why?
*(Exact duplicate also on: p. 16, Q.5 (a) (Topic 5: Curve Fitting (Series 17)))*

- **Ordinary Least Squares (OLS):** Assigns equal weight ($w_i = 1$) to all data points: $S_r = \sum (y_i - \hat{y}_i)^2$.
- **Weighted Least Squares (WLS):** Assigns custom weights $w_i$ ($S_r = \sum w_i(y_i - \hat{y}_i)^2$), pulling the curve closer to high-confidence points.
- **Which is better?** **WLS** gives better results when data points have **unequal measurement precision/variance** (setting $w_i \propto 1/\sigma_i^2$), because noisy outliers have less influence.

#### 17. **(p. 33, (c) — 2018 Odd Semester (EEE 3109))** *[Prompt line above table clipped by page seam in scan:]*

| $x$ | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| $y$ | 1.5 | 4.6 | 13.9 | 40.1 | 125.1 | 299.5 |

Find the best values of '$a$' and '$b$'.

Data grows exponentially ($y$ roughly triples per unit $x$). Fitting $y = a e^{bx}$ via $Y = \ln y = \ln a + bx$ ($n = 6$):
- $\sum x_i = 21$, $\sum Y_i = 18.7860$, $\sum x_i^2 = 91$, $\sum x_i Y_i = 84.4770$.
- $b = \frac{6(84.4770) - 21(18.7860)}{6(91) - 21^2} = \mathbf{1.0701}$, $\ \ln a = \frac{18.7860 - 1.0701(21)}{6} = -0.6142 \implies a = e^{-0.6142} = \mathbf{0.5411}$.
$$y = \mathbf{0.5411\,e^{1.0701x}}$$

#### 18. **(p. 33, Q. 6(a) — 2018 Odd Semester (EEE 3109))** What are the approaches used for fitting a curve to a given set of data points? Briefly explain at least one approaches.

- **Two Approaches:** (1) **Least Squares Regression** (noisy data, single trend curve), (2) **Interpolation** (exact data, passes through every point).
- *Explanation of Least Squares:* → *See Q.3.*

#### 19. **(p. 35, Q. 4(a) — 2017 Odd Semester (EEE 3109))** Discuss least square curve fitting technique. Why this technique is the best for curve fitting?

→ *Exact duplicate of Q.3 above — see answer to Q.3.*

#### 20. **(p. 37, Q. 3(a) — 2016 Odd Semester (EEE 3109))** What are the approaches for fitting a curve to a given set of data points? Give a short description about them.

→ *Exact duplicate of Q.18 above — see answer to Q.18.*

#### 21. **(p. 41, (b) — Semester Exam (EEE 3109, Pre-2016))** What is meant by curve fitting? Develop algorithm to fit
(i) an exponential curve
(ii) a trigonometric function.

- **Curve Fitting:** Constructing a mathematical function $y = f(x)$ that best represents the relationship of a given set of data points.
- **(i) Exponential ($y = ae^{bx}$):** Transform $Y_i = \ln y_i$, run linear regression on $(x_i, Y_i)$ to get $b = a_1$ and $a = e^{a_0}$.
- **(ii) Trigonometric ($y = A_0 + C_1\cos(\omega_0 t) + C_2\sin(\omega_0 t)$):** Form the $3 \times 3$ normal equations with basis functions $\{1, \cos(\omega_0 t), \sin(\omega_0 t)\}$ and solve for $A_0, C_1, C_2$.

#### 22. **(p. 41, Q. 5(a) — Semester Exam (EEE 3109, Pre-2016))** An experiment is performed to determine the percentage (%) elongation of electrical conducting material as function of temperature. The resulting data is:

| Temp $^{\circ}\text{C}$ | 200 | 250 | 300 | 375 | 425 | 475 | 525 | 600 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| % elongation | 11 | 13 | 13 | 15 | 17 | 19 | 20 | 23 |

Predict the % elongation for a temperature of $400^{\circ}\text{C}$ (Use Linear Regression).

Summations ($n = 8$): $\sum T_i = 3150$, $\sum E_i = 131$, $\sum T_i^2 = 1.375\times 10^6$, $\sum T_i E_i = 55525$.
- $a_1 = \frac{8(55525) - 3150(131)}{8(1.375\times 10^6) - 3150^2} = 0.02928$, $\ a_0 = \frac{131 - 0.02928(3150)}{8} = 4.8457 \implies E(T) = \mathbf{4.8457 + 0.02928\,T}$.
- At $T = 400^\circ\text{C}$: $E(400) = 4.8457 + 0.02928(400) = \mathbf{16.56\%}$.

#### 23. **(p. 43, (b) — 2008 Semester Exam (EEE 251))** You are working as an engineer for a utility company. Your job responsibility is to forecast the population $5$ years into the future in order to anticipate the demand for power. Employ an exponential model and linear regression to make this prediction. The population is given over a $20$ year period.

| $t$ | 0 | 5 | 10 | 15 | 20 |
| --- | --- | --- | --- | --- | --- |
| $P$ | 100 | 212 | 448 | 949 | 2009 |

Fitting $P = a e^{bt}$ via $Y = \ln P = \ln a + bt$ ($n = 5$):
- $\sum t_i = 50$, $\sum Y_i = 30.5274$, $\sum t_i^2 = 750$, $\sum t_i Y_i = 342.770$.
- $b = \frac{5(342.770) - 50(30.5274)}{5(750) - 50^2} = \mathbf{0.1500}$, $\ \ln a = \frac{30.5274 - 0.1500(50)}{5} = 4.6056 \implies a = e^{4.6056} = \mathbf{100.045}$.
- Model: $P(t) = 100.045\,e^{0.1500\,t}$.
- **Forecast $5$ years into future ($t = 25$):** $P(25) = 100.045\,e^{0.1500(25)} = \mathbf{4252.45}$.

#### 24. **(p. 43, Q. 7(a) — 2008 Semester Exam (EEE 251))** What is the criterion for a best fit for a curve? Fit a $2^{\text{nd}}$ order polynomial to the data given in the following table:

| $i$ (Amp) | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| $v = f(i)$ Volts | 2.1 | 7.7 | 13.6 | 27.2 | 40.9 | 61.1 |

- **Criterion:** Minimize the sum of squared residuals $S_r = \sum (v_i - \hat{v}_i)^2$.
- **Normal Equations ($n = 6$):** $\sum i = 15$, $\sum i^2 = 55$, $\sum i^3 = 225$, $\sum i^4 = 979$, $\sum v = 152.6$, $\sum iv = 585.6$, $\sum i^2 v = 2488.8$:
  $$\begin{bmatrix} 6 & 15 & 55 \\ 15 & 55 & 225 \\ 55 & 225 & 979 \end{bmatrix} \begin{bmatrix} a_0 \\ a_1 \\ a_2 \end{bmatrix} = \begin{bmatrix} 152.6 \\ 585.6 \\ 2488.8 \end{bmatrix} \implies v(i) = \mathbf{2.4786 + 2.3593\,i + 1.8607\,i^2}.$$

#### 25. **(p. 45, (b) — 2007 Regular Exam (EEE-251))** The following data was taken from an experiment that measured the current in a wire for various imposed voltages :

| $V$ (volts) | 2 | 3 | 4 | 5 | 7 | 10 |
| --- | --- | --- | --- | --- | --- | --- |
| $I$ (amps) | 5.2 | 7.8 | 10.7 | 13 | 19.3 | 27.5 |

On the basis of a linear regression of this data, determine current for a voltage of $6\text{ v}$. Plot the line and the data and evaluate the fit.

- **Summations ($n = 6$):** $\sum V_i = 31$, $\sum I_i = 83.5$, $\sum V_i^2 = 203$, $\sum V_i I_i = 551.7$.
- **Linear Regression:** $a_1 = \frac{6(551.7) - 31(83.5)}{6(203) - 31^2} = \mathbf{2.8082}$, $a_0 = \frac{83.5 - 2.8082(31)}{6} = \mathbf{-0.5922} \implies I(V) = \mathbf{-0.5922 + 2.8082\,V}$.
- **At $V = 6\text{ V}$:** $I(6) = -0.5922 + 2.8082(6) = \mathbf{16.26\text{ A}}$.
- **Evaluation:** Excellent linear fit ($R^2 \approx 0.9994$), confirming Ohm's law ($R \approx \frac{1}{2.808} \approx 0.356\ \Omega$).

#### 26. **(p. 45, Q. 4(a) — 2007 Regular Exam (EEE-251))** (i) What are the two general approaches of curve fitting ? Distinguish them.
(ii) What is spline ? In which cases the spline method of interpolation is preferable to other techniques ?
(iii) Derive normal equation for quadratic regression.
(iv) Write down the condition for cubic spline.

- **(i)** Least Squares Regression (noisy data, minimizes $S_r$) vs. Interpolation (exact data, passes through all points).
- **(ii)** A **spline** is a piecewise polynomial connected smoothly at knots. Preferable when $n$ is large (avoids high-degree Runge's oscillation).
- **(iii)** Set $\frac{\partial S_r}{\partial a_0} = \frac{\partial S_r}{\partial a_1} = \frac{\partial S_r}{\partial a_2} = 0$ for $S_r = \sum (y_i - a_0 - a_1 x_i - a_2 x_i^2)^2$ to obtain the $3 \times 3$ system in Q.2.
- **(iv)** → *See Q.93.*

#### 27. **(p. 47, Q. 2(a) — 2006 Semester Exam (EEE 251))** What is the 'criteria of best fit' used in least square regression? Use the least squares method and determines the exponential fit $y = ce^{Ax}$ for five data points $(0, 1.5), (1, 2.5), (2, 3.5), (3, 5.0)$ and $(4, 7.5)$.

- **Criteria:** Minimize $S_r = \sum (y_i - \hat{y}_i)^2$.
- **Exponential Fit:** Linearizing $Y = \ln y = \ln c + Ax$ ($n = 5$): $\sum x_i = 10$, $\sum Y_i = 6.1989$, $\sum x_i^2 = 30$, $\sum x_i Y_i = 16.3097$.
  $$A = \frac{5(16.3097) - 10(6.1989)}{5(30) - 10^2} = \mathbf{0.3912}, \qquad \ln c = \frac{6.1989 - 0.3912(10)}{5} = 0.4574 \implies c = e^{0.4574} = \mathbf{1.5799}$$
  $$\implies y = \mathbf{1.5799\,e^{0.3912x}}$$

#### 28. **(p. 48, (c) — 2005 Regular Exam (EEE-251C))** Fit a curve of the type $ae^{bx}$ for the data given in the following table.

| $x$ | 0.25 | 0.50 | 0.75 | 1.00 | 1.25 | 1.50 | 1.75 | 2.00 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $y$ | 3.1 | 1.7 | 1.0 | 0.68 | 0.42 | 0.26 | 0.14 | 0.09 |

Linearizing $Y = \ln y = \ln a + bx$ ($n = 8$):
- $\sum x_i = 9$, $\sum Y_i = -5.3123$, $\sum x_i^2 = 12.75$, $\sum x_i Y_i = -11.1991$.
- $b = \frac{8(-11.1991) - 9(-5.3123)}{8(12.75) - 9^2} = \mathbf{-1.9896}$, $\ \ln a = \frac{-5.3123 - (-1.9896)(9)}{8} = 1.5743 \implies a = e^{1.5743} = \mathbf{4.8274}$.
$$\implies y = \mathbf{4.8274\,e^{-1.9896x}}$$

#### 29. **(p. 48, Q. 1(a) — 2005 Regular Exam (EEE-251C))** What do you mean by curve fitting? What is meant by best fitting? How is curve fitting useful to engineers?

- **Curve Fitting & Best Fit:** → *See Q.21 & Q.27.*
- **Usefulness:** Extracts physical parameters (e.g., resistance, time constant $\tau$), smooths noisy lab data, and enables interpolation/forecasting.

#### 30. **(p. 51, (b) — 2003 Semester Exam (EEE-251C))** **[figure Involved]** Consider a R-L circuit, when the switch 'S' is on at $t = 0$, the voltage across the inductor is determined by the experimental set-up are given below:

| $t$ | 0 | 0.3 | 0.6 | 0.9 | 1.2 | 1.5 | 1.8 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $V_L(t)$ | 20 | 10 | 5 | 2.5 | 1.25 | 0.625 | 0.375 |

![[attachments/fig_p51_b.png]]

→ *Same data as Q.6 ($V_L(t) = V_i e^{-t/\tau}$): $V_i = \mathbf{19.36\text{ V}}$, $\tau = \mathbf{0.4454\text{ s}}$.*

#### 31. **(p. 51, Q. 4(a) — 2003 Semester Exam (EEE-251C))** Write a computer program to fit the voltage across the inductance of a R-L circuit. Data's are given below:

| $t\text{(s)}$ | 0 | 0.4 | 0.8 | 1.2 | 1.6 | 2.0 | 2.4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $V(t)$ | 10 | 6 | 3 | 2 | 1 | 0.5 | 0.1 |

```python
import numpy as np
t = np.array([0, 0.4, 0.8, 1.2, 1.6, 2.0, 2.4])
V = np.array([10, 6, 3, 2, 1, 0.5, 0.1])
b, ln_a = np.polyfit(t, np.log(V), 1)
print(f"V(t) = {np.exp(ln_a):.4f} * exp({b:.4f} * t)")
```

#### 32. **(p. 52, Q. 6(a) — 2003 Semester Exam (EEE-251C))** Find the least square approximation of second degree for the discrete data:

| $x$ | -2 | -1 | 0 | 1 | 2 |
| --- | --- | --- | --- | --- | --- |
| $f(x)$ | 15 | 1 | 1 | 3 | 19 |

Summations ($n = 5$): $\sum x_i = 0$, $\sum x_i^2 = 10$, $\sum x_i^3 = 0$, $\sum x_i^4 = 34$, $\sum f_i = 39$, $\sum x_i f_i = 10$, $\sum x_i^2 f_i = 140$.
- Normal equations: $\begin{bmatrix} 5 & 0 & 10 \\ 0 & 10 & 0 \\ 10 & 0 & 34 \end{bmatrix} \begin{bmatrix} a_0 \\ a_1 \\ a_2 \end{bmatrix} = \begin{bmatrix} 39 \\ 10 \\ 140 \end{bmatrix} \implies a_1 = \frac{10}{10} = 1.0$, and solving $5a_0 + 10a_2 = 39$, $10a_0 + 34a_2 = 140$ gives $a_2 = \frac{62}{14} = 4.4286$, $a_0 = -1.0571$:
  $$f(x) = \mathbf{-1.0571 + 1.0000\,x + 4.4286\,x^2}$$

#### 33. **(p. 58, (b) — 2001 Regular Exam (EEE-251C))** Obtain the best fit equation of a second degree polynomial for the following set of data

| $X$ | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| $Y$ | 2 | 5 | 6 | 7 |

Summations ($n = 4$): $\sum X = 10$, $\sum X^2 = 30$, $\sum X^3 = 100$, $\sum X^4 = 354$, $\sum Y = 20$, $\sum XY = 58$, $\sum X^2 Y = 188$.
- Normal equations: $\begin{bmatrix} 4 & 10 & 30 \\ 10 & 30 & 100 \\ 30 & 100 & 354 \end{bmatrix} \begin{bmatrix} a_0 \\ a_1 \\ a_2 \end{bmatrix} = \begin{bmatrix} 20 \\ 58 \\ 188 \end{bmatrix} \implies Y = \mathbf{-1.5 + 4.1\,X - 0.5\,X^2}$.

#### 34. **(p. 58, Q. 7(a) — 2001 Regular Exam (EEE-251C))** Write a suitable computer program for the least square quadratic fits for discrete data
$$(x_i, f_i),\quad i = 0, 1, 2, \dots, N.$$

```python
import numpy as np
def quad_fit(x, f):
    A = np.array([
        [len(x), np.sum(x), np.sum(x**2)],
        [np.sum(x), np.sum(x**2), np.sum(x**3)],
        [np.sum(x**2), np.sum(x**3), np.sum(x**4)]
    ])
    b = np.array([np.sum(f), np.sum(x*f), np.sum((x**2)*f)])
    return np.linalg.solve(A, b)  # [a0, a1, a2]
```

#### 35. **(p. 59, (b) — 2000 Regular Exam (EEE-251C, 98 Series))** Derive the least square quadratic fits for a discrete data $(x_i, f_i),\ i = 0, 1, 2, \dots, N.$

Minimize $S_r = \sum_{i=0}^N (f_i - a_0 - a_1 x_i - a_2 x_i^2)^2$ by setting $\frac{\partial S_r}{\partial a_0} = \frac{\partial S_r}{\partial a_1} = \frac{\partial S_r}{\partial a_2} = 0$, which yields the $3 \times 3$ normal equations shown in Q.2.

#### 36. **(p. 59, (c) — 2000 Regular Exam (EEE-251C, 98 Series))** Find the least square approximation of second degree for the discrete data

| $X$ | -2 | -1 | 0 | 1 | 2 |
| --- | --- | --- | --- | --- | --- |
| $f(x)$ | 15 | 1 | 1 | 3 | 19 |

→ *Exact duplicate of Q.32 above — see answer to Q.32.*

#### 37. **(p. 61, (b) — 1999 Semester Exam (EEE-251C, 97 Series))** Find the least square approximation of the second order for the descrete data

| $x$ | -2 | -1 | 0 | 1 | 2 |
| --- | --- | --- | --- | --- | --- |
| $f(x)$ | 15 | 1 | 1 | 3 | 19 |

using a computer program.

→ *Combine Q.34 (program) and Q.32 (result: $f(x) = -1.0571 + x + 4.4286x^2$).*

#### 38. **(p. 63, (b) — 1998 Semester Exam (EEE 251C, 96... Series))** Explain how a set of given data can be fitted to a sinusoidal curve.

Fit $y(t) = A_0 + A_1\cos(\omega_0 t) + B_1\sin(\omega_0 t)$ by minimizing $S_r = \sum [y_i - A_0 - A_1\cos(\omega_0 t_i) - B_1\sin(\omega_0 t_i)]^2$, yielding a $3 \times 3$ linear normal-equation system for $A_0, A_1, B_1$. (Amplitude $C_1 = \sqrt{A_1^2 + B_1^2}$, phase $\theta = \tan^{-1}(B_1/A_1)$.)

#### 39. **(p. 63, (c) — 1998 Semester Exam (EEE 251C, 96... Series))** Plot $y$ versus $x$ for the following set of experimental data. Guess the nature of the curve from the plot. Use least square method to fit the curve

| $x$ | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $y$ | 7.6 | 13.2 | 27.4 | 43.0 | 62.5 | 86.4 | 115.1 | 147.0 | 182.2 |

The plot is parabolic (second differences $\Delta^2 y$ are nearly constant). Fitting $y = a_0 + a_1 x + a_2 x^2$ ($n = 9$):
- Summations: $\sum x = 81$, $\sum x^2 = 969$, $\sum x^3 = 13041$, $\sum x^4 = 187017$, $\sum y = 684.4$, $\sum xy = 8796.8$, $\sum x^2 y = 123618$.
- Normal equations: $\begin{bmatrix} 9 & 81 & 969 \\ 81 & 969 & 13041 \\ 969 & 13041 & 187017 \end{bmatrix} \begin{bmatrix} a_0 \\ a_1 \\ a_2 \end{bmatrix} = \begin{bmatrix} 684.4 \\ 8796.8 \\ 123618 \end{bmatrix} \implies y = \mathbf{4.2867 + 1.9981\,x + 0.4995\,x^2}$.

#### 40. **(p. 63, Q. 4(a) — 1998 Semester Exam (EEE 251C, 96... Series))** What is curve fitting? How is it useful to engineers?

→ *Exact duplicate of Q.29 above — see answer to Q.29.*

#### 41. **(p. 67, 3. — Class test #2, EEE' 20 (A) (02/09/2024))** Fit the following data with the power model ($y = ax^b$). Use the resulting power equation to predict $y$ at $x = 9$.

| $x$ | 2.5 | 3.5 | 5 | 6 | 7.5 | 10 | 12.5 | 15 | 17.5 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $y$ | 13 | 11 | 8.5 | 8.2 | 7.2 | 6.2 | 5.2 | 4.8 | 4.6 | 4.3 |

Linearize $Y = \ln y = \ln a + b X$ where $X = \ln x$ ($n = 10$):
- $\sum X_i = 20.9795$, $\sum Y_i = 19.2076$, $\sum X_i^2 = 48.4509$, $\sum X_i Y_i = 37.8969$.
- $b = \frac{10(37.8969) - (20.9795)(19.2076)}{10(48.4509) - 20.9795^2} = \mathbf{-0.5408}$, $\ \ln a = \frac{19.2076 - (-0.5408)(20.9795)}{10} = 3.0554 \implies a = e^{3.0554} = \mathbf{21.2290}$.
- Model: $y = \mathbf{21.2290\,x^{-0.5408}}$.
- **At $x = 9$:** $y(9) = 21.2290(9)^{-0.5408} = \mathbf{6.4693}$.

#### 42. **(p. 67, 4. — Class test #2, EEE' 20 (A) (02/09/2024))** Use multiple linear regression to fit

| $x_1$ | 0 | 0 | 1 | 2 | 0 | 1 | 2 | 2 | 1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $x_2$ | 0 | 2 | 2 | 4 | 4 | 6 | 6 | 2 | 1 |
| $y$ | 14 | 21 | 11 | 12 | 23 | 23 | 14 | 6 | 11 |

Normal equations ($n = 9$, $\sum x_1 = 9$, $\sum x_2 = 27$, $\sum x_1^2 = 15$, $\sum x_1 x_2 = 33$, $\sum x_2^2 = 117$, $\sum y = 135$, $\sum x_1 y = 109$, $\sum x_2 y = 449$):
$$\begin{bmatrix} 9 & 9 & 27 \\ 9 & 15 & 33 \\ 27 & 33 & 117 \end{bmatrix} \begin{bmatrix} a_0 \\ a_1 \\ a_2 \end{bmatrix} = \begin{bmatrix} 135 \\ 109 \\ 449 \end{bmatrix} \implies y = \mathbf{14.6667 - 6.6667\,x_1 + 2.3333\,x_2}$$

#### 43. **(p. 69, 1, 2 & 3 — Class test #3, EEE' 20 (B) (03/08/2024))** In a power system, the relationship between the load demand (in MW) and the generation cost (in \$/h) is nonlinear. The following data represents the load demand and the corresponding generation cost:

| Load Demand (MW) | 50 | 100 | 150 | 200 | 250 |
| --- | --- | --- | --- | --- | --- |
| Generation Cost (\$/h) | 1200 | 2400 | 4300 | 7000 | 10500 |

1. Develop a third-order (cubic) polynomial regression model to fit the given data and determine the coefficients of the polynomial that best describes the load demand-generation cost relationship.
2. Use linear regression to solve the above problem.
3. Compare the effectiveness of third order polynomial regression model and linear regression model based on the sum of squared error at the given data points.

- **1. Cubic Regression:** Solving $(X^T X)\mathbf{a} = X^T \mathbf{C}$ for $C(P) = a_0 + a_1 P + a_2 P^2 + a_3 P^3$:
  $$C(P) = \mathbf{680 + 4.0476\,P + 0.1243\,P^2 + 6.667\times 10^{-5}\,P^3}$$
  Predicted values $[1198.1, 2407.6, 4288.6, 7007.6, 10498.1]$ give $\text{SSE} = \sum (C_i - \hat{C}_i)^2 = \mathbf{142.86}$.
- **2. Linear Regression ($n=5$, $\sum P = 750$, $\sum P^2 = 137500$, $\sum C = 25400$, $\sum PC = 4.97\times 10^6$):**
  $a_1 = \frac{5(4.97\times 10^6) - 750(25400)}{5(137500) - 750^2} = 46.4$, $a_0 = \frac{25400 - 46.4(750)}{5} = -1880 \implies C(P) = \mathbf{-1880 + 46.4\,P}$.
  Predicted values $[440, 2760, 5080, 7400, 9720]$ give $\text{SSE} = (1200-440)^2 + \dots + (10500-9720)^2 = \mathbf{2,084,000}$.
- **3. Comparison:** The cubic model captures the nonlinear curvature with $\text{SSE} = 142.86$, whereas linear regression has a massive $\text{SSE} = 2.084 \times 10^6$ ($> 14,500\times$ larger).

#### 44. **(p. 76, 1. — Class test #3, EEE' 21 (C) (13/05/2025))** Outline the steps to perform multiple linear regression with mathematical explanations.

1. Model: $y = a_0 + a_1 x_1 + \dots + a_m x_m + e$.
2. Objective: Minimize $S_r = \sum_{i=1}^n \left(y_i - a_0 - \sum_{j=1}^m a_j x_{ij}\right)^2$.
3. Differentiate w.r.t. each $a_k$ and set to $0$ to obtain $(X^T X)\mathbf{a} = X^T \mathbf{y}$.
4. Solve for $\mathbf{a} = (X^T X)^{-1} X^T \mathbf{y}$ using Gauss elimination/LU.

#### 45. **(p. 76, 2. — Class test #3, EEE' 21 (C) (13/05/2025))** In a power system, the relationship between the load demand (in MW) and the generation cost (in \$/h) is nonlinear. The following data represents the load demand and the corresponding generation cost:

| Load Demand (MW) | 50 | 100 | 150 | 200 | 250 |
| --- | --- | --- | --- | --- | --- |
| Generation Cost (\$/h) | 1200 | 2400 | 4300 | 7000 | 10500 |

Develop a second-order polynomial regression model to fit the given data and determine the coefficients of the polynomial that best describes the load demand-generation cost relationship..

→ *Exact duplicate of Q.9 above — $C(P) = \mathbf{820 + 0.1143\,P + 0.1543\,P^2}$.*

---

### **Polynomial Interpolation (Newton's Divided-Difference, Lagrange, Forward/Backward)**

> [!abstract]- Core Concepts: Polynomial Interpolation
> - **Newton-Gregory Forward ($u = \frac{x - x_0}{h}$, equally spaced, near start):**
>   $$P_n(x) = y_0 + u\Delta y_0 + \frac{u(u-1)}{2!}\Delta^2 y_0 + \frac{u(u-1)(u-2)}{3!}\Delta^3 y_0 + \dots$$
> - **Newton-Gregory Backward ($v = \frac{x - x_n}{h}$, equally spaced, near end):**
>   $$P_n(x) = y_n + v\nabla y_n + \frac{v(v+1)}{2!}\nabla^2 y_n + \frac{v(v+1)(v+2)}{3!}\nabla^3 y_n + \dots$$
> - **Newton's Divided-Difference (unequally spaced):**
>   $$P_n(x) = f[x_0] + f[x_0,x_1](x-x_0) + f[x_0,x_1,x_2](x-x_0)(x-x_1) + \dots$$
> - **Lagrange Formula (unequally spaced):**
>   $$L_n(x) = \sum_{i=0}^n y_i \prod_{j \ne i} \frac{x - x_j}{x_i - x_j}$$

#### 46. **(p. 4, (20) — Theory Questions EEE 3109)** Define extrapolation. What type difference table is used in extrapolation? Discuss the selection criteria of forward, backward and central interpolation.

- **Extrapolation:** Estimating $f(x)$ at a point $x$ **outside** the range $[x_0, x_n]$ of tabulated data. Uses **Forward** difference table for $x < x_0$ and **Backward** difference table for $x > x_n$.
- **Selection Criteria:**
  - **Newton Forward:** $x$ is near the **beginning** of the table.
  - **Newton Backward:** $x$ is near the **end** of the table.
  - **Central (Stirling/Bessel):** $x$ is near the **middle** of the table.

#### 47. **(p. 5, (35) — Theory Questions EEE 3109)** Algorithm of Lagrange's interpolation formula for unevenly spaced data points.

1. Input $(x_i, y_i)$ for $i = 0, \dots, n$ and target $x$.
2. Initialize $\text{sum} = 0$.
3. For $i = 0$ to $n$: set $\text{term} = y_i$; for $j = 0$ to $n$ ($j \ne i$): $\text{term} \leftarrow \text{term} \times \frac{x - x_j}{x_i - x_j}$; $\text{sum} \leftarrow \text{sum} + \text{term}$.
4. Output $\text{sum}$.

#### 48. **(p. 8, (49) — Theory Questions EEE 3109)** Deduce Newton's forward difference interpolation formula.

Write $P_n(x) = a_0 + a_1(x-x_0) + a_2(x-x_0)(x-x_1) + \dots$ for equally spaced $x_k = x_0 + kh$.
- $P_n(x_0) = y_0 \implies a_0 = y_0$.
- $P_n(x_1) = y_1 \implies a_1 = \frac{\Delta y_0}{h}$.
- In general, $a_k = \frac{\Delta^k y_0}{k! h^k}$. Substituting $u = \frac{x - x_0}{h}$ gives:
  $$P_n(x) = y_0 + u\Delta y_0 + \frac{u(u-1)}{2!}\Delta^2 y_0 + \dots + \frac{u(u-1)\cdots(u-n+1)}{n!}\Delta^n y_0$$

#### 49. **(p. 8, (55) — Theory Questions EEE 3109)** Basic concept of numerical interpolation with suitable example.

- **Concept:** Estimating $f(x)$ at an intermediate untabulated point $x \in [x_0, x_n]$ by passing a unique polynomial through the known data points.
- **Example:** Given $\ln(2)=0.69315$ and $\ln(3)=1.09861$, linear interpolation at $x=2.5$ gives $0.69315 + \frac{1.09861-0.69315}{3-2}(0.5) = 0.89588$.

#### 50. **(p. 8, (56) — Theory Questions EEE 3109)** Difference between divided difference table and difference table of interpolation technique.

- **Forward/Backward Difference Table:** Requires **equally spaced** $x_i$ ($h = \text{const}$); stores $\Delta y_i = y_{i+1} - y_i$.
- **Divided Difference Table:** Works for **unequally spaced** $x_i$; stores $f[x_i, x_{i+1}] = \frac{y_{i+1}-y_i}{x_{i+1}-x_i}$.

#### 51. **(p. 17, (b) — Topic 6: Interpolation (Series 21))** A resistor's temperature coefficient causes its resistance to vary with temperature. The resistance R (in $\Omega$) of a certain thermistor is measured at different temperatures T (in $^{\circ}\text{C}$) as shown in the following table:

| Temperature, $T$ ($^{\circ}\text{C}$) | Resistance, $R$ ($\Omega$) |
| --- | --- |
| 20 | 120 |
| 40 | 100 |
| 60 | 80 |

Use a second-order Lagrange-interpolating polynomial, estimate the resistance at $T = 50\ ^{\circ}\text{C}$.

$$R(50) = 120\frac{(50-40)(50-60)}{(20-40)(20-60)} + 100\frac{(50-20)(50-60)}{(40-20)(40-60)} + 80\frac{(50-20)(50-40)}{(60-20)(60-40)} = -15 + 75 + 30 = \mathbf{90.0\ \Omega}$$

#### 52. **(p. 17, Q. 4(a) — Topic 6: Interpolation (Series 18))** Find the Lagrange interpolation polynomial which agrees with the following data

| $x$ | 1.0 | 1.1 | 1.2 |
| --- | --- | --- | --- |
| $\cos(x)$ | 0.5403 | 0.4536 | 0.3624 |

Use it to estimate $\cos(1.15)$

At $x = 1.15$:
- $L_0(1.15) = \frac{(1.15-1.1)(1.15-1.2)}{(1.0-1.1)(1.0-1.2)} = \frac{(0.05)(-0.05)}{(-0.1)(-0.2)} = -0.125$
- $L_1(1.15) = \frac{(1.15-1.0)(1.15-1.2)}{(1.1-1.0)(1.1-1.2)} = \frac{(0.15)(-0.05)}{(0.1)(-0.1)} = 0.75$
- $L_2(1.15) = \frac{(1.15-1.0)(1.15-1.1)}{(1.2-1.0)(1.2-1.1)} = \frac{(0.15)(0.05)}{(0.2)(0.1)} = 0.375$
$$\cos(1.15) \approx 0.5403(-0.125) + 0.4536(0.75) + 0.3624(0.375) = -0.06754 + 0.34020 + 0.13590 = \mathbf{0.40856}$$

#### 53. **(p. 18, (b) — Topic 6: Interpolation (Series 18))** Estimate the value of $\ln(3.5)$ using Newton-Gregory forward difference formula from the following data.

| $x$ | 1.0 | 2.0 | 3.0 | 4.0 |
| --- | --- | --- | --- | --- |
| $\ln(x)$ | 0.0 | 0.6931 | 1.0986 | 1.3863 |

$h = 1$, $u = \frac{3.5 - 1}{1} = 2.5$. Forward difference table:
| $x$ | $y$ | $\Delta y$ | $\Delta^2 y$ | $\Delta^3 y$ |
| --- | --- | --- | --- | --- |
| 1 | 0.0000 | **0.6931** | **-0.2876** | **0.1698** |
| 2 | 0.6931 | 0.4055 | -0.1178 | |
| 3 | 1.0986 | 0.2877 | | |
| 4 | 1.3863 | | | |

$$\ln(3.5) \approx 0 + 2.5(0.6931) + \frac{2.5(1.5)}{2}(-0.2876) + \frac{2.5(1.5)(0.5)}{6}(0.1698) = 1.73275 - 0.53925 + 0.05306 = \mathbf{1.24656}$$

#### 54. **(p. 18, (c) — Topic 6: Interpolation (Series 18))** Deduce the expression of Newton-Gregory forward interpolation formula. Why is it better than Lagrange formula?
*(Exact duplicate also on: p. 2, (5) (Theory Questions EEE 3109))*

- **Derivation:** → *See Q.48.*
- **Why better than Lagrange (for equally spaced data):** Adding a new data point only requires adding one more difference term without recomputing the entire polynomial, and it requires fewer arithmetic operations.

#### 55. **(p. 18, (c) — Topic 6: Interpolation (Series 17))** **[figure Involved]** Consider a RL circuit, when the switch 'S' is on at $t = 0$ the voltage across the inductor is determined by the following network setup. Determine the voltage across the inductor when $t = 1.75\text{ s}$ using any numerical interpolation technique.

| $t\text{(s)}$ | 0 | 0.30 | 0.60 | 0.90 | 1.20 | 1.50 | 1.80 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $v_L(s)$ | 20 | 10 | 5 | 2.5 | 1.25 | 0.625 | 0.375 |

![[attachments/fig_p18_c.png]]

Using Newton's Backward Difference on the last 4 points ($t_n = 1.80, h = 0.30, v = \frac{1.75 - 1.80}{0.30} = -\frac{1}{6}$):
- Backward differences at $t_n = 1.80$: $\nabla y_n = 0.375 - 0.625 = -0.25$, $\nabla^2 y_n = -0.25 - (-0.625) = 0.375$, $\nabla^3 y_n = 0.375 - 0.625 = -0.25$.
$$v_L(1.75) = 0.375 + \left(-\frac{1}{6}\right)(-0.25) + \frac{(-\frac{1}{6})(\frac{5}{6})}{2}(0.375) + \frac{(-\frac{1}{6})(\frac{5}{6})(\frac{11}{6})}{6}(-0.25) = \mathbf{0.4012\text{ V}}$$
*(or $0.3888\text{ V}$ using all $7$ points).*

#### 56. **(p. 27, (c) — 2023 Odd Semester (EEE 3109))** For the same relationship between the load demand and the generation cost as mentioned in the data table of Question 6(b), develop the Newton's divided-difference interpolating polynomial. Also, compare the effectiveness of the second-order polynomial regression model and the fourth order Newton's divided difference interpolating polynomial model based on the sum of squared error at the given data points. *(Refers to the Load demand vs. Generation Cost table in Q.6(b), p. 27.)*

- **Divided-Difference Table:**
  | $P_i$ | $C(P_i)$ | $1^{\text{st}}$ DD | $2^{\text{nd}}$ DD | $3^{\text{rd}}$ DD | $4^{\text{th}}$ DD |
  | --- | --- | --- | --- | --- | --- |
  | 50 | **1200** | **24** | **0.14** | **$1.333\times 10^{-4}$** | **$-6.667\times 10^{-7}$** |
  | 100 | 2400 | 38 | 0.16 | 0 | |
  | 150 | 4300 | 54 | 0.16 | | |
  | 200 | 7000 | 70 | | | |
  | 250 | 10500 | | | | |
- **Newton's Divided-Difference Polynomial ($4^{\text{th}}$ order):**
  $$P_4(P) = 1200 + 24(P-50) + 0.14(P-50)(P-100) + 1.333\times 10^{-4}(P-50)(P-100)(P-150) - 6.667\times 10^{-7}(P-50)(P-100)(P-150)(P-200)$$
- **Comparison:** $P_4(P)$ passes through all 5 points ($\text{SSE} = \mathbf{0}$), whereas the $2^{\text{nd}}$-order regression model has $\text{SSE} = \mathbf{1142.86}$ (though regression is smoother and better if data has noise).

#### 57. **(p. 28, (b) — 2022 Odd Semester (EEE 3109))** If $y(1) = 3, y(3) = 9, y(4) = 30$ and $y(6) = 32$, find the four point Lagrange interpolation polynomial that takes the same values as the function of $y$ at those given points.
*(Exact duplicate also on: p. 17, (b) (Topic 6: Interpolation (Series 19)))*

Constructing $L_3(x) = \sum_{i=0}^3 y_i l_i(x)$ for $(1,3), (3,9), (4,30), (6,32)$:
- $l_0(x) = \frac{(x-3)(x-4)(x-6)}{(1-3)(1-4)(1-6)} = -\frac{1}{30}(x^3 - 13x^2 + 54x - 72)$
- $l_1(x) = \frac{(x-1)(x-4)(x-6)}{(3-1)(3-4)(3-6)} = \frac{1}{6}(x^3 - 11x^2 + 34x - 24)$
- $l_2(x) = \frac{(x-1)(x-3)(x-6)}{(4-1)(4-3)(4-6)} = -\frac{1}{6}(x^3 - 10x^2 + 27x - 18)$
- $l_3(x) = \frac{(x-1)(x-3)(x-4)}{(6-1)(6-3)(6-4)} = \frac{1}{30}(x^3 - 8x^2 + 19x - 12)$
Summing $3l_0(x) + 9l_1(x) + 30l_2(x) + 32l_3(x)$ and simplifying:
$$L_3(x) = \mathbf{-2.5333\,x^3 + 26.2667\,x^2 - 69.1333\,x + 48.4}$$

#### 58. **(p. 28, (c) — 2022 Odd Semester (EEE 3109))** The following set of data is obtained in an experiment that shows the variation of voltage at different instant of time of a R-C circuit. Estimate the voltage at $t = 1.22\text{ s}$ by an interpolation technique using Newton's backward formula.

| $t$: sec | 0 | 0.3 | 0.6 | 0.9 | 1.2 | 1.5 |
| --- | --- | --- | --- | --- | --- | --- |
| $v(t)$: volt | 0.2 | 0.6 | 0.8 | 1.2 | 1.3 | 1.4 |
*(Exact duplicate also on: p. 17, (c) (Topic 6: Interpolation (Series 19)))*

$h = 0.3$, $t_n = 1.5$, $v = \frac{1.22 - 1.5}{0.3} = -0.93333$.
- Backward differences on the last 4 points ($0.6, 0.9, 1.2, 1.5$): $\nabla y_n = 1.4 - 1.3 = 0.1$, $\nabla^2 y_n = 0.1 - 0.1 = 0$, $\nabla^3 y_n = 0 - (-0.3) = 0.3$.
- Substituting into Newton's backward formula:
  $$v(1.22) = 1.4 + (-0.93333)(0.1) + \frac{(-0.93333)(0.06667)}{2}(0) + \frac{(-0.93333)(0.06667)(1.06667)}{6}(0.3) = \mathbf{1.3033\text{ V}}$$
  *(or $\mathbf{1.2928\text{ V}}$ using all 6 points).*

#### 59. **(p. 31, (b) — 2020 Odd Semester (EEE 3109))** Prove that, Lagrange's interpolation formula for $n^{\text{th}}$ order is $L_n(x) = \sum_{i=0}^{n} \frac{\pi_{n+1}(x)}{(x - x_i)\pi'_{n+1}(x_i)} y_i$ ; where symbols have their usual meaning.
*(Exact duplicate also on: p. 18, (b) (Topic 6: Interpolation (Series 17)))*

Let $\pi_{n+1}(x) = \prod_{j=0}^n (x - x_j)$. Differentiating by product rule and evaluating at $x = x_i$ (all terms with $(x - x_i)$ vanish except one):
$$\pi'_{n+1}(x_i) = \prod_{j=0, j \ne i}^n (x_i - x_j)$$
Since $\frac{\pi_{n+1}(x)}{x - x_i} = \prod_{j \ne i} (x - x_j)$, we get $l_i(x) = \frac{\pi_{n+1}(x)}{(x - x_i)\pi'_{n+1}(x_i)}$, hence $L_n(x) = \sum_{i=0}^n \frac{\pi_{n+1}(x)}{(x-x_i)\pi'_{n+1}(x_i)}y_i$.

#### 60. **(p. 31, (c) — 2020 Odd Semester (EEE 3109))** **[figure Involved]** Consider a RL circuit, when the switch 'S' is on at $t = 0$ the voltage across the inductor is determined by the following network setup. Determine the voltage across the inductor when $t = 1.75\text{ s}$ using any numerical interpolation technique.

| $t\text{(s)}$ | 0 | 0.30 | 0.60 | 0.90 | 1.20 | 1.50 | 1.80 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $v_L(t)$ | 20 | 10 | 5 | 2.5 | 1.25 | 0.625 | 0.375 |

![[attachments/fig_p31_c.png]]

→ *Exact duplicate of Q.55 above — see answer to Q.55 ($\mathbf{0.4012\text{ V}}$).*

#### 61. **(p. 31, Q. 4(a) — 2020 Odd Semester (EEE 3109))** Prove that, the error in polynomial interpolation is $y(x) - \varphi_n(x) = \frac{\pi_{n+1}(x)}{(n+1)!} y^{(n+1)}(\xi)$, $x_0 < \xi < x_n$ where symbols have their usual meaning.

Define $g(t) = y(t) - \varphi_n(t) - K\pi_{n+1}(t)$, choosing $K = \frac{y(x)-\varphi_n(x)}{\pi_{n+1}(x)}$ so $g(x) = 0$.
Since $g(t)$ vanishes at $n+2$ distinct points ($x_0, \dots, x_n, x$), applying Rolle's theorem $(n+1)$ times guarantees $\xi \in (x_0, x_n)$ such that $g^{(n+1)}(\xi) = 0$. Since $\varphi_n^{(n+1)} = 0$ and $\pi_{n+1}^{(n+1)} = (n+1)!$:
$$y^{(n+1)}(\xi) - K(n+1)! = 0 \implies y(x) - \varphi_n(x) = \frac{\pi_{n+1}(x)}{(n+1)!} y^{(n+1)}(\xi).$$

#### 62. **(p. 33, (b) — 2018 Odd Semester (EEE 3109))** Write down the algorithm of Lagrange's interpolation formula for unevenly spaced data points.
*(Exact duplicate also on: p. 18, (b) (Topic 6: Interpolation (Series 15)))*

→ *Exact duplicate of Q.47 above — see answer to Q.47.*

#### 63. **(p. 33, (c) — 2018 Odd Semester (EEE 3109))** The upward velocity of a rocket is given as a function of time in the following table. Find the velocity at $t = 16\text{s}$ using Newton divided difference method for linear interpolation.

Table: Velocity as a function of time

| $t\text{(s)}$ | 0 | 10 | 15 | 20 | 22.5 | 30 |
| --- | --- | --- | --- | --- | --- | --- |
| $v(t)\ (\text{m/s})$ | 0 | 227.04 | 362.78 | 517.35 | 602.97 | 901.67 |
*(Exact duplicate also on: p. 18, (c) (Topic 6: Interpolation (Series 15)))*

Using $t_0 = 15$, $t_1 = 20$:
$$v(16) = 362.78 + \frac{517.35 - 362.78}{20 - 15}(16 - 15) = \mathbf{393.694\text{ m/s}}$$

#### 64. **(p. 33, (c) [Q.5(c)] — 2018 Odd Semester (EEE 3109))** What are the difference tables used in interpolation? Briefly discuss the choosing criteria of using them.
*(Exact duplicate also on: p. 18, (b) [difference tables] (Topic 6: Interpolation (Series 15)))*

→ *Very similar to Q.46 and Q.50 above — Forward/Backward/Central for equally spaced data (beginning/end/middle); Divided difference for unequally spaced data.*

#### 65. **(p. 33, Q. 4(a) — 2018 Odd Semester (EEE 3109))** Starting from a polynomial approximation, derive the Newton-Gregory forward interpolation formula.
*(Exact duplicate also on: p. 18, Q.4. (a) (Topic 6: Interpolation (Series 15)))*

→ *Exact duplicate of Q.48 above — see answer to Q.48.*

#### 66. **(p. 35, (b) — 2017 Odd Semester (EEE 3109))** Derive the Newton-Gregory Forward difference interpolation formula.

→ *Exact duplicate of Q.48 above — see answer to Q.48.*

#### 67. **(p. 35, (c) — 2017 Odd Semester (EEE 3109))** **[figure Involved]** From the following circuit arrangement construct a table of voltage versus current. Hence obtain the current for any unknown voltage (not tabulated) using a numerical method.

![[attachments/fig_p35_c_3.png]]

Vary $R$ from $0$ to $50\ \Omega$ in steps of $10\ \Omega$ (e.g., for $V_S = 10\text{ V}$ and internal $R_i$, record $(V_i, I_i)$), then apply **Lagrange** or **Newton's Divided-Difference** interpolation to estimate $I(V)$ at an untabulated voltage.

#### 68. **(p. 37, (b) — 2016 Odd Semester (EEE 3109))** The following values are taken from the table of cubes. Find $(6.36)^3$ and $(6.61)^3$.

| $x$ | 6.1 | 6.2 | 6.3 | 6.4 | 6.5 | 6.6 | 6.7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $y = x^3$ | 226.981 | 238.328 | 250.047 | 262.144 | 274.625 | 287.496 | 300.763 |

Since $y = x^3$, $\Delta^3 y = 0.006$ (constant) and $\Delta^4 y = 0$:
- **$(6.36)^3$** (Newton Forward from $x_0 = 6.3, h = 0.1, u = \frac{6.36 - 6.3}{0.1} = 0.6$; $\Delta y_0 = 12.097$, $\Delta^2 y_0 = 0.384$, $\Delta^3 y_0 = 0.006$):
  $$y(6.36) = 250.047 + 0.6(12.097) + \frac{0.6(-0.4)}{2}(0.384) + \frac{0.6(-0.4)(-1.4)}{6}(0.006) = \mathbf{257.259456}$$
- **$(6.61)^3$** (Newton Backward from $x_n = 6.7, h = 0.1, v = \frac{6.61 - 6.7}{0.1} = -0.9$; $\nabla y_n = 13.267$, $\nabla^2 y_n = 0.396$, $\nabla^3 y_n = 0.006$):
  $$y(6.61) = 300.763 + (-0.9)(13.267) + \frac{(-0.9)(0.1)}{2}(0.396) + \frac{(-0.9)(0.1)(1.1)}{6}(0.006) = \mathbf{288.804781}.$$

#### 69. **(p. 37, (b) — 2016 Odd Semester (EEE 3109))** What are the difference tables used in interpolation? Discuss the choosing criteria of using them.

→ *Exact duplicate of Q.64 above — see answer to Q.64.*

#### 70. **(p. 37, (c) — 2016 Odd Semester (EEE 3109))** What is the difference between divided difference table and difference table for interpolation? Derive Newton's forward difference interpolation formula.

→ *Combine Q.50 and Q.48 above.*

#### 71. **(p. 37, (c) — 2016 Odd Semester (EEE 3109))** A voltage is measured as in the table below:

| $\omega t$ | 0.15 | 0.17 | 0.19 | 0.21 | 0.23 |
| --- | --- | --- | --- | --- | --- |
| $V_m\sin(\omega t)$ | 0.14944 | 0.16918 | 0.18886 | 0.20846 | 0.22789 |

Obtain the voltage at $\omega t = 0.24$ using a Newton-Gregory interpolation formula.

Extrapolating near the end using Newton's Backward formula ($x_n = 0.23, h = 0.02, v = \frac{0.24-0.23}{0.02} = 0.5$):
- Backward differences at $x_n = 0.23$: $\nabla y_n = 0.01943$, $\nabla^2 y_n = -0.00017$, $\nabla^3 y_n = -0.00009$, $\nabla^4 y_n = -0.00007$.
$$V(0.24) = 0.22789 + 0.5(0.01943) + \frac{0.5(1.5)}{2}(-0.00017) + \frac{0.5(1.5)(2.5)}{6}(-0.00009) + \frac{0.5(1.5)(2.5)(3.5)}{24}(-0.00007) = \mathbf{0.23749\text{ V}}$$

#### 72. **(p. 37, Q. 4(a) — 2016 Odd Semester (EEE 3109))** Deduce the expression of Newton-Gregory forward interpolation formula.

→ *Exact duplicate of Q.48 above — see answer to Q.48.*

#### 73. **(p. 40, (b) — Semester Exam (EEE 3109, Pre-2016))** Find the Lagrange interpolating polynomial of degree $2$ approximating the function $y = \ln(x)$ defined by the following table values. Hence determine the value of $\ln(2.7)$

| $x$ | 2 | 2.5 | 3.0 |
| --- | --- | --- | --- |
| $y = \ln(x)$ | 0.69315 | 0.91629 | 1.09861 |

$$L_2(2.7) = 0.69315\frac{(0.2)(-0.3)}{(-0.5)(-1)} + 0.91629\frac{(0.7)(-0.3)}{(0.5)(-0.5)} + 1.09861\frac{(0.7)(0.2)}{(1.0)(0.5)} = \mathbf{0.99412}$$

#### 74. **(p. 47, (b) — 2006 Semester Exam (EEE 251))** The current in a wire is measured with great precision as function of time:

| $t$ (sec) | 0 | 0.125 | 0.250 | 0.375 | 0.500 |
| --- | --- | --- | --- | --- | --- |
| $i$ (amp) | 0 | 6.2402 | 7.7880 | 4.8599 | 0.0000 |

Estimate $i$ at $t = 0.22$ using Lagranges polynomial of third order. Write a computer program to solve the problem.

Using the first 4 points ($t = 0, 0.125, 0.250, 0.375$) at $t = 0.22$:
- $l_0(0.22) = \frac{(0.22-0.125)(0.22-0.25)(0.22-0.375)}{(0-0.125)(0-0.25)(0-0.375)} = -0.037696$
- $l_1(0.22) = \frac{(0.22-0)(0.22-0.25)(0.22-0.375)}{(0.125-0)(0.125-0.25)(0.125-0.375)} = 0.261888$
- $l_2(0.22) = \frac{(0.22-0)(0.22-0.125)(0.22-0.375)}{(0.25-0)(0.25-0.125)(0.25-0.375)} = 0.829312$
- $l_3(0.22) = \frac{(0.22-0)(0.22-0.125)(0.22-0.25)}{(0.375-0)(0.375-0.125)(0.375-0.25)} = -0.053504$
$$i(0.22) = 0(-0.037696) + 6.2402(0.261888) + 7.7880(0.829312) + 4.8599(-0.053504) = \mathbf{7.8329\text{ A}}$$
*(Program: apply the loop from Q.47 with `xs = [0, 0.125, 0.25, 0.375]` and `ys = [0, 6.2402, 7.7880, 4.8599]`.)*

#### 75. **(p. 48, Q. 2(a) — 2005 Regular Exam (EEE-251C))** Deduce Newton's formula for forward interpolation. Express the formula in a form where the co-efficients $\Delta$'s are the binomial co-efficients.

→ *Same derivation as Q.48, written in binomial form: $P_n(x) = \sum_{k=0}^n \binom{u}{k}\Delta^k y_0$.*

#### 76. **(p. 51, (b) — 2003 Semester Exam (EEE-251C))** The following set of data is obtained in an experiment that shows the variation of voltage at different instant of time of a R-C circuit. Estimate the voltage at $t = 1.24\text{ s}$ by an interpolation technique using Newton's backward formula.

| $t$ | 0 | 0.3 | 0.6 | 0.9 | 1.2 | 1.5 |
| --- | --- | --- | --- | --- | --- | --- |
| $V(t)$ | 0.2 | 0.6 | 0.8 | 1.2 | 1.3 | 1.4 |

Using last 4 points ($t_n = 1.5, h = 0.3, v = \frac{1.24 - 1.5}{0.3} = -0.86667$; $\nabla V_n = 0.1$, $\nabla^2 V_n = 0$, $\nabla^3 V_n = 0.3$):
$$V(1.24) = 1.4 + (-0.86667)(0.1) + \frac{(-0.86667)(0.13333)}{2}(0) + \frac{(-0.86667)(0.13333)(1.13333)}{6}(0.3) = \mathbf{1.3068\text{ V}}$$

#### 77. **(p. 52, (c) — 2003 Semester Exam (EEE-251C))** For the following data, calculate the differences and obtain forward and backward difference polynomials interpolate at $x = 0.25$

| $x$ | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 |
| --- | --- | --- | --- | --- | --- |
| $f(x)$ | 1.4 | 1.56 | 1.76 | 2.0 | 2.28 |

$\Delta y = [0.16, 0.20, 0.24, 0.28]$, $\Delta^2 y = [0.04, 0.04, 0.04]$ (exact quadratic: $f(x) = 2x^2 + x + 1.28$).
- **Forward ($x_0 = 0.1, h = 0.1, u = \frac{0.25 - 0.1}{0.1} = 1.5$):**
  $$f(0.25) = 1.4 + 1.5(0.16) + \frac{1.5(0.5)}{2}(0.04) = 1.4 + 0.24 + 0.015 = \mathbf{1.655}$$
- **Backward ($x_n = 0.5, h = 0.1, v = \frac{0.25 - 0.5}{0.1} = -2.5$):**
  $$f(0.25) = 2.28 + (-2.5)(0.28) + \frac{(-2.5)(-1.5)}{2}(0.04) = 2.28 - 0.70 + 0.075 = \mathbf{1.655}.$$

#### 78. **(p. 55, (b) — 2002 Semester Exam (EEE251C, 2000 Series))** Derive Lagrange's interpolation formula of the $n$th order.

Write $L_n(x) = \sum_{i=0}^n y_i l_i(x)$ where $l_i(x)$ is an $n^{\text{th}}$-degree polynomial with $l_i(x_j) = \delta_{ij}$ ($1$ at $x_i$, $0$ at $x_j \ne x_i$). Thus $l_i(x) = C_i \prod_{j\ne i}(x-x_j)$, and $l_i(x_i) = 1 \implies C_i = \frac{1}{\prod_{j\ne i}(x_i-x_j)}$.

#### 79. **(p. 55, (c) — 2002 Semester Exam (EEE251C, 2000 Series))** The following set of data is obtained in an experimental which shows the variation of voltage at different instants of time. Estimate the voltage at $t = 12$ seconds by an interpolation method.

| $t$ | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 90 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $v$ | 19 | 37 | 61 | 75 | 85 | 92 | 98 | 102 | 105 |

Using Newton's forward formula on the first 4 points ($t_0=10, h=10, u=\frac{12-10}{10}=0.2$; $\Delta v_0 = 18$, $\Delta^2 v_0 = 6$, $\Delta^3 v_0 = -16$):
$$v(12) = 19 + 0.2(18) + \frac{0.2(-0.8)}{2}(6) + \frac{0.2(-0.8)(-1.8)}{6}(-16) = 19 + 3.6 - 0.48 - 0.768 = \mathbf{21.352\text{ V}}$$

#### 80. **(p. 55, Q. 7(a) — 2002 Semester Exam (EEE251C, 2000 Series))** What is interpolation? What is extrapolation? What assumption is made during interpolation and extrapolation?
*(Exact duplicate also on: p. 63, Q. 5(a) (1998 Semester Exam (EEE 251C, 96... Series)))*

- **Interpolation / Extrapolation:** → *See Q.46 & Q.49.*
- **Assumption:** The underlying function is **smooth** (continuous and differentiable) and follows the same polynomial/functional trend between (and slightly beyond) the tabulated points.

#### 81. **(p. 59, (c) — 2000 Regular Exam (EEE-251C, 98 Series))** What is interpolation? How does it differ from curve fitting?

→ *See Core Concepts & Q.18 (Interpolation passes through every point for exact data; Curve fitting/regression minimizes overall error for noisy data).*

#### 82. **(p. 61, Q. 7(a) — 1999 Semester Exam (EEE-251C, 97 Series))** Using the following data, calculate the differences and obtain the forward difference polynomial and interpolate at $x = 0.25$

| $x$ | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 |
| --- | --- | --- | --- | --- | --- |
| $f(x)$ | 1.4 | 1.56 | 1.76 | 2.00 | 2.28 |

→ *Exact duplicate of Q.77 above — $f(0.25) = \mathbf{1.655}$.*

#### 83. **(p. 63, (b) — 1998 Semester Exam (EEE 251C, 96... Series))** If $y(1) = -3$, $y(3) = 9$, $y(4) = 30$ and $y(6) = 132$, find the four point Lagrange interpolation polynomial that takes the same values as the function of $y$ at the given points.

Constructing $L_3(x) = -3 l_0(x) + 9 l_1(x) + 30 l_2(x) + 132 l_3(x)$ with the same $l_i(x)$ basis polynomials as Q.57:
- $-3\left(-\frac{1}{30}(x^3 - 13x^2 + 54x - 72)\right) + 9\left(\frac{1}{6}(x^3 - 11x^2 + 34x - 24)\right) + 30\left(-\frac{1}{6}(x^3 - 10x^2 + 27x - 18)\right) + 132\left(\frac{1}{30}(x^3 - 8x^2 + 19x - 12)\right)$
$$L_3(x) = \mathbf{x^3 - 3x^2 + 5x - 6}$$

#### 84. **(p. 63, (c) — 1998 Semester Exam (EEE 251C, 96... Series))** The following set of data is obtained in an experiment which shows the variation of voltage at different instants of time. (i) Estimate the voltage at $t = 12$ second by using Newton's difference formula (ii) Can you guess at what instant of time the voltage attained at $100$ volt?

| $t$ in sec | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 90 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $v$ in volt | 19 | 37 | 61 | 75 | 85 | 92 | 98 | 102 | 105 |

- **(i) At $t = 12\text{ s}$:** → *Same as Q.79 ($v(12) = \mathbf{21.352\text{ V}}$).*
- **(ii) When $v = 100\text{ V}$:** Inverse linear interpolation between $(70, 98)$ and $(80, 102)$ gives $t \approx 70 + 10\frac{100-98}{102-98} = \mathbf{75\text{ s}}$.

#### 85. **(p. 65, Q. 1 — CT#3 (C) (EEE 3109))** Suppose, the third year students under the Department of Electrical and Electronic Engineering, Rajshahi University of Engineering & Technology sat for the class test of Computational Methods in Engineering course. The marks distribution with respect the students are given below.

Table 1: Relation between mark obtained and no. of students.

| Marks Obtained | 0 | 4 | 8 | 12 | 16 | 20 |
| --- | --- | --- | --- | --- | --- | --- |
| No. of Students | 5 | 3 | 7 | 14 | 18 | 6 |

Problem: Find the no. of students those who will get 15.
Criteria 1: Use any interpolation technique to solve the problem. (Use Table 1)
Criteria 2: Carefully follow the each elements of the table. Prepare the table by replacing the element 8 by 9 & 16 by 17. Now, solve the problem using any interpolation technique.

- **Criteria 1 (Equally spaced $[8, 12, 16, 20]$ via Lagrange):**
  $l_0(15) = -0.03906$, $l_1(15) = 0.27344$, $l_2(15) = 0.82031$, $l_3(15) = -0.05469$:
  $$N(15) = 7(-0.03906) + 14(0.27344) + 18(0.82031) + 6(-0.05469) = \mathbf{17.992} \approx \mathbf{18\text{ students}}.$$
- **Criteria 2 (Unequally spaced $[9, 12, 17, 20]$ via Lagrange):**
  $l_0(15) = -0.11364$, $l_1(15) = 0.50000$, $l_2(15) = 0.75000$, $l_3(15) = -0.13636$:
  $$N(15) = 7(-0.11364) + 14(0.50000) + 18(0.75000) + 6(-0.13636) = \mathbf{18.886} \approx \mathbf{19\text{ students}}.$$

#### 86. **(p. 69, 1. — Class test #4, EEE' 20 (B) (18/09/2024))** The power output of a solar panel is measured at different irradiance levels (solar intensity), as shown below:

| Irradiance, $I$ ($\text{Watt/m}^2$) | 200 | 400 | 600 | 800 | 1000 |
| --- | --- | --- | --- | --- | --- |
| Power, $P$ (Watts) | 34 | 75 | 105 | 130 | 150 |

Use Newton's divided difference method to find the interpolation polynomial that models the power output $P$ as a function of irradiance $I$.

Divided-difference table:
| $I_i$ | $P(I_i)$ | $1^{\text{st}}$ DD | $2^{\text{nd}}$ DD | $3^{\text{rd}}$ DD | $4^{\text{th}}$ DD |
| --- | --- | --- | --- | --- | --- |
| 200 | **34** | **0.205** | **$-1.375\times 10^{-4}$** | **$1.25\times 10^{-7}$** | **$-1.5625\times 10^{-10}$** |
| 400 | 75 | 0.150 | $-6.25\times 10^{-5}$ | 0 | |
| 600 | 105 | 0.125 | $-6.25\times 10^{-5}$ | | |
| 800 | 130 | 0.100 | | | |
| 1000 | 150 | | | | |

$$P(I) = 34 + 0.205(I-200) - 1.375\times 10^{-4}(I-200)(I-400) + 1.25\times 10^{-7}(I-200)(I-400)(I-600) - 1.5625\times 10^{-10}(I-200)(I-400)(I-600)(I-800)$$

#### 87. **(p. 69, 2. — Class test #4, EEE' 20 (B) (18/09/2024))** **[figure Involved]** The daily electrical load (in kW) of a restaurant is recorded in an hourly basis which is illustrated in the figure and table below. Select a set of suitable data points from the table considering the load curve and prepare a load forecasting model using Lagrange interpolating polynomial.

| Hour | Load | Hour | Load | Hour | Load |
| --- | --- | --- | --- | --- | --- |
| 1 | 2 | 9 | 4 | 17 | 6 |
| 2 | 1.5 | 10 | 5 | 18 | 8 |
| 3 | 1 | 11 | 6 | 19 | 12 |
| 4 | 1 | 12 | 7 | 20 | 15 |
| 5 | 1.5 | 13 | 8 | 21 | 18 |
| 6 | 2 | 14 | 9 | 22 | 16 |
| 7 | 2.5 | 15 | 8 | 23 | 12 |
| 8 | 3 | 16 | 7 | 24 | 6 |

![[attachments/fig_p69_2.png]]

Select 4–5 key inflection/peak/trough points from the curve (e.g., $(3, 1)$, $(14, 9)$, $(17, 6)$, $(21, 18)$, $(24, 6)$) and construct $L_4(t) = \sum_{i=0}^4 y_i \prod_{j\ne i}\frac{t-t_j}{t_i-t_j}$ (or fit piecewise on the evening peak $[17, 21, 24]$ to avoid Runge's oscillation).

---

### **Spline Interpolation & Double Interpolation**

> [!abstract]- Core Concepts: Spline & Double Interpolation
> - **Cubic Spline:** Connects $n+1$ points with $n$ piecewise cubic polynomials $S_i(x)$ satisfying:
>   1. **Interpolation:** $S_i(x_i) = y_i$, $S_i(x_{i+1}) = y_{i+1}$
>   2. **Continuity of $S'$ and $S''$** at interior knots $x_1, \dots, x_{n-1}$
>   3. **Natural Boundary Conditions:** $S''(x_0) = S''(x_n) = 0$.
> - **Double (Bilinear) Interpolation:** Interpolates $f(x, y)$ on a 2D grid by first interpolating along $x$ at two fixed $y$-rows, then interpolating along $y$ between those two results.

#### 88. **(p. 7, (37) — Theory Questions EEE 3109)** What is B-splines curve fitting?

- **B-Splines (Basis Splines):** Piecewise polynomial curves formed as linear combinations of local, non-negative basis functions $B_{i,k}(x)$ with **compact support** (moving one control point only affects a local segment of the curve, ideal for CAD and smooth curve design).

#### 89. **(p. 17, Q.6. (a) — Topic 6: Interpolation (Series 21))** Briefly explain the procedure with necessary conditions those are required to evaluate the unknowns while fitting quadratic splines to a set of data.

For $n$ intervals ($3n$ unknowns in $f_i(x) = a_i x^2 + b_i x + c_i$):
1. Function values match at interior knots ($2n - 2$ eqs).
2. Function values match at endpoints ($2$ eqs).
3. First derivatives $f'_i(x_i) = f'_{i+1}(x_i)$ match at interior knots ($n - 1$ eqs).
4. Assume $a_1 = 0$ (first segment is linear) to get the final $1$ equation ($3n$ total).

#### 90. **(p. 27, Q. 6(a) — 2023 Odd Semester (EEE 3109))** Illustrate the necessity of spline interpolation through an example.

- Fitting a single high-degree polynomial (e.g., degree $10$–$20$) to many points causes severe **Runge's phenomenon** (wild oscillations near the edges), as seen in functions like $f(x) = \frac{1}{1+25x^2}$ or step-like load curves.
- **Cubic splines** use low-degree ($3^{\text{rd}}$-order) piecewise polynomials, completely eliminating high-order oscillations while remaining smooth ($C^2$).

#### 91. **(p. 28, Q. 4(a) — 2022 Odd Semester (EEE 3109))** Discuss about double interpolation.
*(Exact duplicate also on: p. 17, Q.4. (a) (Topic 6: Interpolation (Series 19)))*

- **Double (Bilinear) Interpolation:** Used to find $f(x, y)$ from a 2D table of $(x_i, y_j)$:
  1. Fix $y = y_1$ and interpolate along $x$ to get $f(x, y_1)$.
  2. Fix $y = y_2$ and interpolate along $x$ to get $f(x, y_2)$.
  3. Interpolate along $y$ between $(y_1, f(x,y_1))$ and $(y_2, f(x,y_2))$ to get $f(x, y)$.

#### 92. **(p. 33, (b) — 2018 Odd Semester (EEE 3109))** What is B-Splines curve fitting? Write a computational algorithm of linear regression technique.

→ *Combine Q.88 (B-Splines) and Q.4 (linear regression algorithm).*

#### 93. **(p. 47, Q. 4(a) — 2006 Semester Exam (EEE 251))** What are the conditions satisfied for cubic spline interpolation?

For $n$ cubic segments ($4n$ unknowns):
1. Passes through all knots ($2n$ eqs).
2. First derivatives continuous at $n-1$ interior knots ($n-1$ eqs).
3. Second derivatives continuous at $n-1$ interior knots ($n-1$ eqs).
4. Two boundary conditions at endpoints, typically **natural spline**: $S''(x_0) = S''(x_n) = 0$ ($2$ eqs).

#### 94. **(p. 59, Q. 7(a) — 2000 Regular Exam (EEE-251C, 98 Series))** What is Spline interpolation? Discuss it's advantages over other methods.

→ *Very similar to Q.90 above — piecewise smooth polynomials; advantages: no Runge's oscillation, local control, smooth $C^2$ derivatives, numerically stable.*

#### 95. **(p. 61, (b) — 1999 Semester Exam (EEE-251C, 97 Series))** For the given set of data, derive the cubic spline equations and determine the value of $y$ at $x = 3.8$

| $x$ | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| $y$ | 6 | -4 | 0 | 2 | -6 |

With $h = 1$ and natural boundary conditions $M_0 = M_4 = 0$, the tridiagonal system $M_{i-1} + 4M_i + M_{i+1} = 6(y_{i+1} - 2y_i + y_{i-1})$ gives:
- $i=1$: $6(0 - 2(-4) + 6) = 84$; $\ i=2$: $6(2 - 2(0) + (-4)) = -12$; $\ i=3$: $6(-6 - 2(2) + 0) = -60$:
$$\begin{bmatrix} 4 & 1 & 0 \\ 1 & 4 & 1 \\ 0 & 1 & 4 \end{bmatrix} \begin{bmatrix} M_1 \\ M_2 \\ M_3 \end{bmatrix} = \begin{bmatrix} 84 \\ -12 \\ -60 \end{bmatrix} \implies M_1 = \mathbf{22.2857},\ M_2 = \mathbf{-5.1429},\ M_3 = \mathbf{-13.7143}$$
On $[3, 4]$ ($x_2 = 3, x_3 = 4, y_2 = 0, y_3 = 2$):
- Coefficients: $y_2 - \frac{M_2}{6} = 0 - \frac{-5.1429}{6} = 0.8571$, $\ y_3 - \frac{M_3}{6} = 2 - \frac{-13.7143}{6} = 4.2857$.
$$S_3(x) = \frac{-5.1429}{6}(4-x)^3 + \frac{-13.7143}{6}(x-3)^3 + 0.8571(4-x) + 4.2857(x-3)$$
At $x = 3.8$: $S_3(3.8) = -0.8571(0.2)^3 - 2.2857(0.8)^3 + 0.8571(0.2) + 4.2857(0.8) = \mathbf{2.4229}$.

#### 96. **(p. 61, Q. 6(a) — 1999 Semester Exam (EEE-251C, 97 Series))** What is spline interpolation ? Derive the necessary equations for spline interpolation. Compare spline interpolation with other interpolation methods.

→ *Combine Q.90, Q.93, and the tridiagonal second-derivative formulation from Q.95 ($h_i M_{i-1} + 2(h_i+h_{i+1})M_i + h_{i+1}M_{i+1} = 6\left(\frac{y_{i+1}-y_i}{h_{i+1}} - \frac{y_i-y_{i-1}}{h_i}\right)$).*
