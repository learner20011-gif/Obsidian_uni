# EEE 3109 — Introduction and Errors (QnA)

**Syllabus:** Numerical method, Mathematical modeling and engineering problem solving, Difficulties of numerical modeling, Basic concepts of errors in numerical computation: Approximation and round-off errors, Truncation errors and the Taylor series, Error propagation.

> **Questions:** [[Q Introduction and Errors]]

---

### **Numerical Methods, Mathematical Modeling & Difficulties**

> [!abstract]- Core Concepts: Numerical Methods, Mathematical Modeling & Difficulties
> - **Numerical (Computational) Method:** Technique to formulate mathematical problems so they can be solved using arithmetic operations (typically on a computer).
> - **Engineering Problem-Solving Process:** Problem Statement $\rightarrow$ Mathematical Model (laws/conservation) $\rightarrow$ Numerical Solution (algorithm/program) $\rightarrow$ Implementation & Verification.
> - **Why Numerical Methods:** Analytical (closed-form) solutions fail for nonlinear, complex-geometry, or large-scale systems (e.g., coupled circuits, PDEs, transcendental equations).
> - **Algorithm vs. Flowchart vs. Program:**
>   - **Algorithm:** Finite, step-by-step logical procedure to solve a problem.
>   - **Flowchart:** Graphical representation of an algorithm's control flow.
>   - **Program:** Implementation of an algorithm in a specific programming language.
> - **Rate of Convergence & Stability:** Convergence rate measures how fast errors shrink per iteration; **numerical stability** ensures small input/round-off errors do not blow up during computation.

#### 1. **(p. 5, (28) — Theory Questions EEE 3109)** Why is numerical method called computational method?

- A **numerical method** reformulates complex mathematical problems (integrals, differential equations, nonlinear equations) into a sequence of basic **arithmetic operations** ($+, -, \times, \div$) and logical comparisons.
- Because these repetitive arithmetic steps are executed systematically by computers (computation), numerical methods are commonly called **computational methods**.

#### 2. **(p. 7, (45) — Theory Questions EEE 3109)** Diagram of engineering problem solving process.

```
[ Physical Problem / Real-World System ]
                  │
                  ▼
[ Mathematical Model ] (Idealizations, Physical Laws, Differential/Algebraic Eqns)
                  │
                  ▼
[ Numerical Method & Algorithm ] (Discretization, Iterative/Direct Solvers)
                  │
                  ▼
[ Computer Program & Computation ] (Coding, Execution, Data Processing)
                  │
                  ▼
[ Verification & Engineering Decision ] (Error Check, Validation, Design Action)
```

#### 3. **(p. 10, Q. 1(a) — Topic 1: Introduction & Error Analysis (Series 18))** Define numerical method. Why are numerical methods important in electrical engineering?
*(Exact duplicate also on: p. 2, (1) (Theory Questions EEE 3109))*

- **Definition:** A **numerical method** is a mathematical technique that solves problems approximately using finite sequences of arithmetic and logical operations.
- **Importance in Electrical Engineering:**
  - **Nonlinear components:** Solving circuits with diodes, BJTs, MOSFETs, or saturable magnetic cores where analytical solutions do not exist.
  - **Large-scale networks:** Power flow (load flow) analysis, fault studies, and nodal/mesh analysis of large grids ($1000+$ buses).
  - **Electromagnetics & Control:** Solving Maxwell's PDEs (FEM/FDTD), transient stability, and transfer-function root finding.
  - **Experimental data:** Curve fitting, regression, and interpolation of measured sensor/oscilloscope data.

#### 4. **(p. 28, Q. 1(a) — 2022 Odd Semester (EEE 3109))** Why do we need to use numerical methods to solve engineering problems? Briefly explain.
*(Exact duplicate also on: p. 10, Q.1. (a) (Topic 1: Introduction & Error Analysis (Series 19)))*

→ *Very similar to Q.3 above — see answer to Q.3.* In brief: analytical methods only work for simplified, linear, low-dimensional problems; real engineering systems involve **nonlinearity**, **complex geometries**, **large matrices**, and **discrete experimental data**, making numerical methods essential.

#### 5. **(p. 33, (b) — 2018 Odd Semester (EEE 3109))** Explain computational analysis using a mathematical model of a physical system.
*(Exact duplicate also on: p. 10, (b) (Topic 1: Introduction & Error Analysis (Series 15)); p. 5, (29) (Theory Questions EEE 3109))*

- **Mathematical Modeling:** Translating a physical system into mathematical equations using fundamental laws (e.g., KVL/KCL, Ohm's law, Faraday's law).
- **Computational Analysis Steps:**
  1. **Formulate model:** Express system behavior as algebraic, differential, or integral equations (e.g., $L\frac{di}{dt} + Ri + \frac{1}{C}\int i\,dt = v(t)$).
  2. **Discretize / Linearize:** Convert continuous equations into discrete algebraic form suitable for a computer.
  3. **Solve numerically:** Apply an algorithm (e.g., Newton-Raphson, Gauss-Seidel, Runge-Kutta) to compute state variables.
  4. **Interpret & Validate:** Compare computed outputs with physical measurements or limiting analytical cases to refine the model.

#### 6. **(p. 33, Q. 1(a) — 2018 Odd Semester (EEE 3109))** Why is numerical method called computational method? What are the possible errors in computational methods?
*(Exact duplicate also on: p. 10, Q.1 (a) (Topic 1: Introduction & Error Analysis (Series 15)))*

- **Why called computational method:** → *See answer to Q.1.*
- **Possible errors in computational methods:**
  1. **Modeling Error:** Simplifying assumptions made when representing a real system mathematically.
  2. **Data / Measurement Error (Blunders):** Inaccuracy in input parameters or experimental measurements.
  3. **Truncation Error:** Error from approximating an infinite mathematical process (e.g., Taylor series, derivatives) with a finite one.
  4. **Round-off Error:** Error due to finite-precision representation of real numbers in a computer.
  5. **Conversion / Algorithmic Error:** Error from base conversion (decimal $\leftrightarrow$ binary) or stopping an iterative algorithm early.

#### 7. **(p. 37, Q. 1(a) — 2016 Odd Semester (EEE 3109))** Why numerical methods are important? Draw the diagram of engineering problem solving process.

→ *Very similar to Q.2 and Q.3 above — see answers to Q.2 (diagram) and Q.3 (importance).*

#### 8. **(p. 42, (b) — 2008 Semester Exam (EEE 251))** 'Numerical methods are scientific, however, there is a certain degree of art'- Justify.

- **Scientific aspect:** Grounded in rigorous mathematics—Taylor series, linear algebra, convergence theorems, and formal error bounds.
- **Artistic (engineering judgment) aspect:**
  - Choosing the **best method** among alternatives (e.g., Newton-Raphson vs. Bisection vs. Secant).
  - Selecting **initial guesses**, **step sizes ($h$)**, **relaxation factors ($\omega$)**, and **stopping tolerances** to balance speed, stability, and accuracy.
  - Interpreting results to detect non-physical oscillations, ill-conditioning, or divergence.

#### 9. **(p. 42, Q. 1(a) — 2008 Semester Exam (EEE 251))** Why the study of numerical methods is necessary in Electrical Engineering?

→ *Very similar to Q.3 above — see answer to Q.3.*

#### 10. **(p. 47, Q. 1(a) — 2006 Semester Exam (EEE 251))** Define (i) algorithm (ii) flowchart, and (iii) program.

- **(i) Algorithm:** A finite, unambiguous, step-by-step set of rules or instructions designed to solve a specific problem.
- **(ii) Flowchart:** A visual diagram using standardized symbols (ovals, rectangles, diamonds, arrows) to represent the logical flow and decision branches of an algorithm.
- **(iii) Program:** A concrete implementation of an algorithm written in a computer programming language (e.g., C, Python, MATLAB) that a machine can execute.

#### 11. **(p. 49, Q. 5(a) — 2005 Regular Exam (EEE-251C))** What does numerical computing mean? Explain the usefulness of numerical techniques in solving engineering problems.

- **Numerical Computing:** Performing mathematical modeling, simulation, and problem-solving on digital computers using finite-precision arithmetic and numerical algorithms.
- **Usefulness:** → *See answer to Q.3 and Q.4.* Enables solving intractable nonlinear/coupled equations, simulating transients before hardware prototyping, and handling large datasets.

#### 12. **(p. 52, (c) — 2003 Semester Exam (EEE-251C))** What do you men by modeling and simulation? Why is it so important in electrical engineering?

- **Modeling:** Creating a mathematical or logical representation of a physical system (e.g., circuit equations, state-space models).
- **Simulation:** Running experiments on the mathematical model over time or varying parameters using a computer to predict system behavior.
- **Importance in EE:** Reduces cost/risk of hardware prototyping, allows testing extreme fault conditions (short circuits, lightning surges), and enables design optimization (e.g., SPICE, Simulink, ETAP).

#### 13. **(p. 54, (b) — 2002 Semester Exam (EEE251C, 2000 Series))** Classify the mathematical equations and give an example of each type that are used in Electrical Engineering.

1. **Linear Algebraic Equations:** $A\mathbf{x} = \mathbf{b}$ — e.g., DC nodal/mesh equations ($3I_1 - 0.1I_2 = 7.85$).
2. **Nonlinear Algebraic / Transcendental Equations:** $f(x) = 0$ — e.g., diode circuit equation $I_s(e^{V_D/nV_T} - 1) - \frac{V_S - V_D}{R} = 0$.
3. **Ordinary Differential Equations (ODEs):** Involve derivatives w.r.t. one variable — e.g., RLC transient $L\frac{d^2q}{dt^2} + R\frac{dq}{dt} + \frac{q}{C} = v(t)$.
4. **Partial Differential Equations (PDEs):** Involve partial derivatives w.r.t. multiple variables — e.g., Maxwell's equations, Laplace's equation $\nabla^2 V = 0$ for electric potential.
5. **Integral Equations:** Unknown appears inside an integral — e.g., antenna current distribution (Pocklington's/Hallén's equation).

#### 14. **(p. 54, (c) — 2002 Semester Exam (EEE251C, 2000 Series))** Explain the usefulness of numerical techniques in solving Engineering problems.

→ *Very similar to Q.3 and Q.4 above — see answers to Q.3 and Q.4.*

#### 15. **(p. 54, Q. 1(a) — 2002 Semester Exam (EEE251C, 2000 Series))** What does numerical computing mean? Describe with the help of block diagram the process of numerical computation.

→ *Very similar to Q.2 and Q.11 above — see answer to Q.11 (definition) and Q.2 (block diagram).*

#### 16. **(p. 54, Q. 3(a) — 2002 Semester Exam (EEE251C, 2000 Series))** Define algorithm, flowchart, and rate of convergence and numerical stability.

- **Algorithm & Flowchart:** → *See answer to Q.10.*
- **Rate of Convergence:** The speed at which an iterative sequence $\{x_k\}$ approaches the true solution $x^*$, characterized by order $p$ where $|\epsilon_{k+1}| \le C|\epsilon_k|^p$ (e.g., $p=1$ linear, $p=2$ quadratic).
- **Numerical Stability:** A property of an algorithm where small perturbations (round-off or input errors) remain bounded and do not grow uncontrollably during computation.

#### 17. **(p. 55, Q. 5(a) — 2002 Semester Exam (EEE251C, 2000 Series))** What do you mean by mathematical modeling of physical systems?

→ *Very similar to Q.5 and Q.12 above — see answer to Q.5.*

#### 18. **(p. 56, Q. 1(a) — 2001 Regular Exam (EEE-251C))** Explain the usefulness of using numerical techniques in solving engineering problems.
*(Exact duplicate also on: p. 59, Q. 1(a) (2000 Regular Exam (EEE-251C, 98 Series)))*

→ *Very similar to Q.3 and Q.4 above — see answers to Q.3 and Q.4.*

#### 19. **(p. 57, Q. 5(a) — 2001 Regular Exam (EEE-251C))** What do you mean by modeling and simulation

→ *Very similar to Q.12 above — see answer to Q.12.*

#### 20. **(p. 59, Q. 5(a) — 2000 Regular Exam (EEE-251C, 98 Series))** What do you mean by modeling and simulation? Why is it so important in Electrical Engineering?

→ *Very similar to Q.12 above — see answer to Q.12.*

#### 21. **(p. 60, (b) — 1999 Semester Exam (EEE-251C, 97 Series))** Distinguish among flow chart, computer algorithm and computer program

- **Algorithm:** Abstract, language-independent step-by-step logic (written in pseudocode/plain steps).
- **Flowchart:** Visual/graphical diagram of the algorithm showing sequence, loops, and branches.
- **Computer Program:** Executable source code written in a specific language syntax (C/Python/MATLAB) implementing the algorithm.

#### 22. **(p. 60, Q. 1(a) — 1999 Semester Exam (EEE-251C, 97 Series))** What are the advantages of using numerical techniques in solving engineering problems instead of using conventional mathematical methods.

- **Handles nonlinearity & complexity:** Works where closed-form analytical formulas do not exist.
- **Scales to large systems:** Easily solves $n \times n$ systems with thousands of variables.
- **Handles discrete/tabular data:** Directly processes experimental measurements without needing an exact formula.
- **Automation & Speed:** Easily programmed on computers for fast parametric sweeps and optimization.

#### 23. **(p. 61, Q. 5(a) — 1999 Semester Exam (EEE-251C, 97 Series))** What is mathematical modeling ? How is it useful to Engineers ?

→ *Very similar to Q.5 and Q.12 above — see answers to Q.5 and Q.12.*

#### 24. **(p. 62, Q. 1(a) — 1998 Semester Exam (EEE 251C, 96... Series))** What are the advantages of using numerical techniques in solving engineering problems instead of using conventional mathematical models?

→ *Very similar to Q.22 above — see answer to Q.22.*

---

### **Basic Concepts of Errors (Approximation, Round-Off, Significant Figures)**

> [!abstract]- Core Concepts: Basic Concepts of Errors
> - **True Error:** $E_t = \text{True Value} - \text{Approximation}$
> - **Absolute Error:** $|E_t| = |x - \tilde{x}|$
> - **True Relative Error:** $\epsilon_t = \frac{E_t}{\text{True Value}}$, **Percentage Relative Error:** $|\epsilon_t|\% = \left|\frac{x - \tilde{x}}{x}\right| \times 100\%$
> - **Approximate Relative Error (Iterative):** $\epsilon_a = \frac{x_{\text{new}} - x_{\text{old}}}{x_{\text{new}}} \times 100\%$
> - **Stopping Criterion:** $|\epsilon_a| < \epsilon_s$, where $\epsilon_s = (0.5 \times 10^{2-n})\%$ for $n$ significant figures.
> - **Accuracy vs. Precision:** **Accuracy** = closeness to true value; **Precision** = closeness of repeated measurements to each other (or number of significant digits).
> - **Machine Epsilon ($\text{eps}$):** Smallest number $\epsilon$ such that $1 + \epsilon > 1$ in floating-point arithmetic.
> - **Condition Number:** $C = \left|\frac{\tilde{x} f'(\tilde{x})}{f(\tilde{x})}\right|$; large $C$ means ill-conditioned (sensitive to input error).
> - **Subtractive Cancellation:** Loss of significant digits when subtracting two nearly equal numbers.

#### 25. **(p. 2, (2) — Theory Questions EEE 3109)** Define (i) truncation error, (ii) round-off error, (iii) conversion error, (iv) modeling error.

- **(i) Truncation Error:** Error caused by approximating an exact infinite mathematical process (like a Taylor series or continuous derivative) by a finite number of terms/steps.
- **(ii) Round-off Error:** Error introduced because computers store real numbers with a finite number of digits (mantissa), requiring chopping or rounding.
- **(iii) Conversion Error:** Error occurring when converting numbers between decimal (base-10) and binary (base-2) representations (e.g., $0.1_{10}$ is non-terminating in binary).
- **(iv) Modeling Error:** Error arising from simplifying assumptions made when formulating a mathematical model of a real physical system (e.g., neglecting air resistance or wire resistance).

#### 26. **(p. 3, (12) — Theory Questions EEE 3109)** Define (i) significant figure, (ii) Data errors.

- **(i) Significant Figure:** The digits in a number that carry meaningful precision—all non-zero digits, zeros between non-zero digits, and trailing zeros after a decimal point. Leading zeros are *not* significant.
- **(ii) Data Errors (Input Errors):** Errors present in the input data before computation begins, due to imperfect measurements, instrument tolerances, or uncertain physical constants.

#### 27. **(p. 5, (30) — Theory Questions EEE 3109)** What are absolute and relative errors?

- **Absolute Error ($E_a$ or $|E_t|$):** Magnitude of the difference between the true value $x$ and approximate value $\tilde{x}$:
  $$E_a = |x - \tilde{x}|$$
- **Relative Error ($\epsilon_r$):** Ratio of absolute error to the magnitude of the true value (dimensionless, accounts for scale):
  $$\epsilon_r = \frac{|x - \tilde{x}|}{|x|}, \qquad \%\epsilon_r = \epsilon_r \times 100\%$$

#### 28. **(p. 7, (47) — Theory Questions EEE 3109)** Discuss accuracy and precision with suitable example.

- **Accuracy:** How close a measured or computed value is to the **true value**.
- **Precision:** How closely repeated measurements or calculations agree with **each other** (reproducibility / number of significant digits).
- **Example (Target analogy / Voltmeter):** Suppose true voltage is $10.00\text{ V}$:
  - Readings $\{9.99, 10.01, 10.00\}\text{ V}$ $\rightarrow$ **Accurate & Precise**.
  - Readings $\{8.50, 8.51, 8.49\}\text{ V}$ $\rightarrow$ **Precise but Inaccurate** (systematic bias).
  - Readings $\{9.2, 10.8, 9.9\}\text{ V}$ $\rightarrow$ **Inaccurate & Imprecise**.

#### 29. **(p. 8, (53) — Theory Questions EEE 3109)** What are the error representations usually used in practice? Give numerical example.

1. **True Error:** $E_t = x - \tilde{x}$
2. **Absolute Error:** $|E_t| = |x - \tilde{x}|$
3. **Relative Error:** $\epsilon_t = \frac{x - \tilde{x}}{x}$
4. **Percentage Relative Error:** $|\epsilon_t|\% = \left|\frac{x - \tilde{x}}{x}\right| \times 100\%$
5. **Approximate Relative Error:** $\epsilon_a\% = \left|\frac{x_{\text{new}} - x_{\text{old}}}{x_{\text{new}}}\right| \times 100\%$ (when true value is unknown).
- **Example:** If true $x = 100$ and $\tilde{x} = 98$: $E_t = 2$, $|E_t| = 2$, $\epsilon_t = 0.02$, $|\epsilon_t|\% = 2\%$.

#### 30. **(p. 10, (b) — Topic 1: Introduction & Error Analysis (Series 18))** Define (i) truncation error, (ii) round off error, (iii) conversion error, (iv) modeling error.

→ *Exact duplicate of Q.25 above — see answer to Q.25.*

#### 31. **(p. 10, Q.1. (a) — Topic 1: Introduction & Error Analysis (Series 21))** Briefly explain why numerical methods are often preferred in engineering problem solving process over analytical methods. Suppose that you have the task of measuring the lengths of a bridge and a rivet and come up with $9999\text{ cm}$ and $9\text{ cm}$ respectively. If the true values are $10,000\text{ cm}$ and $10\text{ cm}$, respectively, compute (i) the true error, and (ii) the true percentage relative error for each

- **Why numerical methods preferred:** → *See answer to Q.4 & Q.22.*
- **Bridge ($x = 10,000\text{ cm},\ \tilde{x} = 9,999\text{ cm}$):**
  - **(i) True error:** $E_t = 10,000 - 9,999 = \mathbf{1\text{ cm}}$
  - **(ii) True % relative error:** $\epsilon_t = \frac{1}{10,000} \times 100\% = \mathbf{0.01\%}$
- **Rivet ($x = 10\text{ cm},\ \tilde{x} = 9\text{ cm}$):**
  - **(i) True error:** $E_t = 10 - 9 = \mathbf{1\text{ cm}}$
  - **(ii) True % relative error:** $\epsilon_t = \frac{1}{10} \times 100\% = \mathbf{10\%}$
- *Takeaway:* Both have the same true error ($1\text{ cm}$), but the rivet measurement is far worse relatively ($10\%$ vs $0.01\%$).

#### 32. **(p. 26, (b) — 2023 Odd Semester (EEE 3109))** An approximate value of $\pi$ is given by $x_1 = 3.142851$ and its true value is $x_r = 3.1415926$, find the absolute and relative errors.
*(Exact duplicate also on: p. 10, (b) (Topic 1: Introduction & Error Analysis (Series 20)))*

- **Absolute Error:**
  $$E_a = |x_r - x_1| = |3.1415926 - 3.142851| = \mathbf{0.0012584}$$
- **Relative Error:**
  $$\epsilon_r = \frac{E_a}{|x_r|} = \frac{0.0012584}{3.1415926} = \mathbf{4.0056 \times 10^{-4}} \quad (\approx \mathbf{0.04006\%})$$

#### 33. **(p. 28, (b) — 2022 Odd Semester (EEE 3109))** Briefly discuss about truncation, rounding-off and algorithmic errors that may come into the computations of engineering problems.
*(Exact duplicate also on: p. 10, (b) (Topic 1: Introduction & Error Analysis (Series 19)))*

- **Truncation & Round-off Errors:** → *See Q.25(i) and Q.25(ii).*
- **Algorithmic Error:** Error arising from the structure or premature termination of a numerical algorithm—for example, stopping an iterative solver (Newton-Raphson, Gauss-Seidel) after a finite number of iterations before exact convergence, or using a coarse discretization grid.

#### 34. **(p. 28, (c) — 2022 Odd Semester (EEE 3109))** Define (i) absolute error, (ii) relative error, and (iii) percentage error in result of a numerical calculation.
*(Exact duplicate also on: p. 10, (c) (Topic 1: Introduction & Error Analysis (Series 19)))*

- **(i) Absolute Error & (ii) Relative Error:** → *See answer to Q.27.*
- **(iii) Percentage Error:** Relative error expressed as a percentage:
  $$\%\epsilon = \left|\frac{x - \tilde{x}}{x}\right| \times 100\%$$

#### 35. **(p. 30, (c) — 2020 Odd Semester (EEE 3109))** Define true error and relative error. What is the shortcoming of the definition of true error? An engineer has measured the height of a $10$ floor building as $2950\text{ cm}$ and working height of each beam as $35\text{ cm}$, while the true values are $2945\text{ cm}$ and $30\text{ cm}$, respectively. Calculate their true and relative errors.
*(Exact duplicate also on: p. 10, (c) (Topic 1: Introduction & Error Analysis (Series 17)))*

- **Definitions:** $E_t = \text{True} - \text{Approx}$; $\epsilon_r = \frac{|E_t|}{|\text{True}|}$.
- **Shortcoming of True Error:** It ignores the **order of magnitude** (scale) of the quantity being measured; a $5\text{ cm}$ error is negligible on a building but huge on a small beam.
- **Building ($x = 2945\text{ cm},\ \tilde{x} = 2950\text{ cm}$):**
  - $E_t = 2945 - 2950 = \mathbf{-5\text{ cm}}$
  - $|\epsilon_r| = \frac{5}{2945} = \mathbf{0.001698} \quad (\mathbf{0.170\%})$
- **Beam ($x = 30\text{ cm},\ \tilde{x} = 35\text{ cm}$):**
  - $E_t = 30 - 35 = \mathbf{-5\text{ cm}}$
  - $|\epsilon_r| = \frac{5}{30} = \mathbf{0.1667} \quad (\mathbf{16.67\%})$

#### 36. **(p. 30, Q. 1(a) — 2020 Odd Semester (EEE 3109))** What is input error? Classify this error and give suitable example(s) for each class.
*(Exact duplicate also on: p. 10, Q.1 (a) (Topic 1: Introduction & Error Analysis (Series 17)))*

- **Input Error:** Error present in the input data supplied to a numerical algorithm before computation starts.
- **Classification:**
  1. **Measurement / Experimental Error:** Inaccuracy of sensors/instruments (e.g., an ohmmeter reading $9.8\ \Omega$ for a $10\ \Omega$ resistor).
  2. **Conversion / Representation Error:** Error from converting decimal inputs to binary floating-point (e.g., $0.1_{10}$ cannot be represented exactly in binary).
  3. **Rounding / Truncation of Input Constants:** Using $\pi \approx 3.14$ instead of $3.14159265\dots$.
  4. **Blunders / Gross Errors:** Human transcription or unit-mismatch mistakes (e.g., entering $\text{mV}$ as $\text{V}$).

#### 37. **(p. 33, (c) — 2018 Odd Semester (EEE 3109))** What are meant by absolute and relative errors? An approximate value of $\pi$ is given by $X_1 = 3.1428571$ and its true value is $X = 3.1415926$. Find the absolute and relative errors.
*(Exact duplicate also on: p. 10, (c) (Topic 1: Introduction & Error Analysis (Series 15)))*

- **Definitions:** → *See answer to Q.27.*
- **Absolute Error:** $|3.1415926 - 3.1428571| = \mathbf{0.0012645}$
- **Relative Error:** $\frac{0.0012645}{3.1415926} = \mathbf{4.0250 \times 10^{-4}} \quad (\approx \mathbf{0.04025\%})$

#### 38. **(p. 34, (c) — 2017 Odd Semester (EEE 3109))** $10\ \Omega$ and $100\ \Omega$ resistances are measured by an ohmmeter as $9\ \Omega$ and $90\ \Omega$ respectively. Discuss the process to find the appropriate error strength and identify which case is more erroneous.

- **Process:** Absolute error alone ($1\ \Omega$ vs $10\ \Omega$) is misleading because the true values have different scales. We must compute the **relative (or percentage) error**: $\epsilon_t = \left|\frac{\text{True} - \text{Measured}}{\text{True}}\right| \times 100\%$.
- **Case 1 ($10\ \Omega \to 9\ \Omega$):** $E_t = 1\ \Omega$, $|\epsilon_t| = \frac{1}{10} \times 100\% = \mathbf{10\%}$.
- **Case 2 ($100\ \Omega \to 90\ \Omega$):** $E_t = 10\ \Omega$, $|\epsilon_t| = \frac{10}{100} \times 100\% = \mathbf{10\%}$.
- **Conclusion:** Both measurements are **equally erroneous** ($10\%$ relative error in both cases).

#### 39. **(p. 37, (c) — 2016 Odd Semester (EEE 3109))** Discuss accuracy and precision with suitable examples.

→ *Exact duplicate of Q.28 above — see answer to Q.28.*

#### 40. **(p. 40, (b) — Semester Exam (EEE 3109, Pre-2016))** Show that, the following equation for finding roots of a quadratic equation
$$x_1, x_2 = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$$
can be affected by numerical error. Propose a solution to this problem.

- **Numerical Error (Subtractive Cancellation):** When $b^2 \gg 4ac$, $\sqrt{b^2 - 4ac} \approx |b|$.
  - If $b > 0$, computing $x_1 = \frac{-b + \sqrt{b^2 - 4ac}}{2a}$ subtracts two nearly equal numbers, causing severe **loss of significant digits**.
  - Similarly, if $b < 0$, $x_2 = \frac{-b - \sqrt{b^2 - 4ac}}{2a}$ suffers subtractive cancellation.
- **Proposed Solution (Rationalizing the Numerator):**
  1. Compute the **non-canceling root** first (where the signs add):
     $$x_{\text{stable}} = \frac{-b - \text{sgn}(b)\sqrt{b^2 - 4ac}}{2a}$$
  2. Compute the **other root** using Vieta's relation ($x_1 x_2 = c/a$) or rationalized form:
     $$x_{\text{other}} = \frac{c}{a\, x_{\text{stable}}} = \frac{-2c}{b + \text{sgn}(b)\sqrt{b^2 - 4ac}}$$

#### 41. **(p. 42, (c) — 2008 Semester Exam (EEE 251))** What is subtractive cancellation? How can it affects assessment of roots of a quadratic equation? How can this problem be mitigated?

- **Subtractive Cancellation:** Loss of significant figures when two nearly equal floating-point numbers are subtracted, leaving mostly round-off noise in the result.
- **Effect on quadratic roots & Mitigation:** → *See answer to Q.40.*

#### 42. **(p. 45, (b) — 2007 Regular Exam (EEE-251))** What is machine epsilon ? What does it represent ? Show that machine epsilon (eps) is given by
$$\text{eps} = \begin{cases} 10^{-d+1} & \text{(chopping)} \\ \frac{1}{2} \times 10^{-d+1} & \text{(symmetrical roundoff)} \end{cases}$$
where $d$ is the length of mantissa

- **Definition & Meaning:** **Machine epsilon ($\text{eps}$)** is the smallest positive number that, when added to $1.0$, yields a result distinct from $1.0$ in floating-point arithmetic ($1 + \text{eps} > 1$). It represents the **upper bound on relative round-off error** of representing a real number.
- **Derivation (Base-10 normalized mantissa of length $d$):**
  A normalized number is $x = \pm (0.m_1 m_2 \dots m_d) \times 10^e$ with $m_1 \ge 1$, so $|x| \ge 0.1 \times 10^e = 10^{e-1}$.
  - **Chopping:** Truncating after $d$ digits leaves a remainder $|\Delta x| < 10^{-d} \times 10^e$. Thus,
    $$\left|\frac{\Delta x}{x}\right| < \frac{10^{e-d}}{10^{e-1}} = \mathbf{10^{-d+1}}$$
  - **Symmetrical Round-off:** Rounding to nearest $d$-digit mantissa gives $|\Delta x| \le \frac{1}{2} \times 10^{-d} \times 10^e$. Thus,
    $$\left|\frac{\Delta x}{x}\right| \le \frac{\frac{1}{2} \times 10^{e-d}}{10^{e-1}} = \mathbf{\frac{1}{2} \times 10^{-d+1}}$$

#### 43. **(p. 45, (c) — 2007 Regular Exam (EEE-251))** Evaluate and interpret the condition number for
$$F(x) = \tan x\text{ for } \tilde{x} = \frac{\pi}{2} + 0.1\left(\frac{\pi}{2}\right)\text{ and } F(x) = \tan x\text{ for } \tilde{x} = \frac{\pi}{2} + 0.01\left(\frac{\pi}{2}\right)$$
Give a rough plot of error versus step size and indicate the regions of dominance of the type of errors. Interpret the graph.

- **Condition Number Formula:** $C = \left|\frac{\tilde{x} f'(\tilde{x})}{f(\tilde{x})}\right| = \left|\frac{\tilde{x}\sec^2\tilde{x}}{\tan\tilde{x}}\right| = \left|\frac{\tilde{x}}{\sin\tilde{x}\cos\tilde{x}}\right|$
  - For $\tilde{x}_1 = \frac{\pi}{2}(1.1) = 1.727876\text{ rad}$: $f(\tilde{x}_1) = \tan(1.727876) = -6.313752$, $f'(\tilde{x}_1) = \sec^2(1.727876) = 40.863458$:
    $$C_1 = \left|\frac{1.727876 \times 40.863458}{-6.313752}\right| = \mathbf{11.183}$$
  - For $\tilde{x}_2 = \frac{\pi}{2}(1.01) = 1.586504\text{ rad}$: $f(\tilde{x}_2) = \tan(1.586504) = -63.656741$, $f'(\tilde{x}_2) = \sec^2(1.586504) = 4053.180695$:
    $$C_2 = \left|\frac{1.586504 \times 4053.180695}{-63.656741}\right| = \mathbf{101.017}$$
- **Interpretation:** Since $C \gg 1$ (and grows $10\times$ as $\tilde{x}$ gets $10\times$ closer to $\frac{\pi}{2}$), $\tan x$ is **ill-conditioned** near $\frac{\pi}{2}$—a tiny relative input error is amplified by factors of $11.2\times$ and $101\times$ in the output.
- **Error vs. Step Size Graph & Regions:** → *See Q.50 below for the error vs. step size trade-off plot and interpretation.*

#### 44. **(p. 49, (b) — 2005 Regular Exam (EEE-251C))** Discuss numerical errors.

→ *Very similar to Q.6, Q.25, and Q.33 above — see answers to Q.25 and Q.33.*

#### 45. **(p. 59, (c) — 2000 Regular Exam (EEE-251C, 98 Series))** Explain the following terminologies
Rounding off error; Overflow error; Underflow error; Truncation error

- **Rounding-off Error & Truncation Error:** → *See Q.25(i), (ii).*
- **Overflow Error:** Occurs when a computed number exceeds the **largest** representable floating-point magnitude in the computer (result becomes `Inf` or causes an error).
- **Underflow Error:** Occurs when a non-zero computed number is smaller in magnitude than the **smallest** representable positive normalized floating-point number (gets rounded to $0$).

#### 46. **(p. 62, (b) — 1998 Semester Exam (EEE 251C, 96... Series))** Explain normalized floating point mode of representing real numbers in a computer

- A real number is represented in the form:
  $$x = \pm m \times b^e$$
  where $m$ is the **mantissa** (significand), $b$ is the **base** ($2$ in binary, $10$ in decimal), and $e$ is the **exponent**.
- **Normalized Form:** The mantissa is shifted so its most significant digit is non-zero:
  - Decimal: $0.1 \le |m| < 1$ (or $1 \le |m| < 10$); e.g., $0.00456 = 0.456 \times 10^{-2}$.
  - Binary (IEEE 754): $1 \le |m| < 2$ (leading $1$ is implicit).
- **Purpose:** Eliminates leading zeros in the mantissa, maximizing the **precision** (number of significant digits) stored for a fixed word length.

#### 47. **(p. 62, (c) — 1998 Semester Exam (EEE 251C, 96... Series))** One of the roots of the polynomial $x^2 + 2x - 2 = 0$ is $.73205080$ when expressed in floating point with $5$ digit mantissa. Calculate the value of the polynomial using this root in the following two different ways and comment on the result.
(i) $x^2 + 2x - 2$ (ii) $2x - 2 + x^2$

Using $5$-digit mantissa (chopping): $x = 0.73205$.
- $x^2 = 0.5358972\dots \to 0.53589$ (5 digits)
- $2x = 1.46410 \to 1.4641$ (5 digits)

- **(i) $x^2 + 2x - 2$:**
  $(0.53589 + 1.4641) - 2 = 1.99999 \xrightarrow{\text{5-digit chop}} 1.9999 - 2 = \mathbf{-0.0001}$
- **(ii) $2x - 2 + x^2$:**
  $(1.4641 - 2) + 0.53589 = -0.5359 + 0.53589 = \mathbf{-0.00001}$
- **Comment:** Floating-point addition is **not associative**. Grouping `(ii)` gives $10\times$ smaller error because subtracting $2$ from $2x$ first reduces the magnitude before adding $x^2$, preserving an extra decimal digit of precision. (With symmetric rounding: $x^2 \to 0.53590$, giving $0$ in both.)

---

### **Truncation Errors, Taylor Series & Error Propagation**

> [!abstract]- Core Concepts: Truncation Errors, Taylor Series & Error Propagation
> - **Taylor Series:** $f(x_{i+1}) = f(x_i) + f'(x_i)h + \frac{f''(x_i)}{2!}h^2 + \dots + \frac{f^{(n)}(x_i)}{n!}h^n + R_n$
> - **Remainder / Truncation Error:** $R_n = \frac{f^{(n+1)}(\xi)}{(n+1)!}h^{n+1} = O(h^{n+1})$, where $h = x_{i+1} - x_i$.
> - **Big-$O$ Notation $O(h^n)$:** Truncation error is proportional to $h^n$ (halving $h$ reduces error by $2^n$).
> - **Error Trade-off & Point of Diminishing Returns:** Decreasing step size $h$ reduces **truncation error** ($\propto h^n$) but increases **round-off error** ($\propto 1/h$ due to more steps & subtractive cancellation). The optimal $h$ minimizing total error is the **point of diminishing returns**.
> - **Error Propagation:** For $y = f(x)$, $\Delta y \approx |f'(\tilde{x})|\Delta x$; for $f(x_1, x_2)$, $\Delta f \approx \left|\frac{\partial f}{\partial x_1}\right|\Delta x_1 + \left|\frac{\partial f}{\partial x_2}\right|\Delta x_2$.

#### 48. **(p. 3, (13) — Theory Questions EEE 3109)** How Taylor series can be utilized to estimate truncation error?

- By expanding $f(x_{i+1})$ about $x_i$ with step $h = x_{i+1} - x_i$:
  $$f(x_{i+1}) = \sum_{k=0}^{n} \frac{f^{(k)}(x_i)}{k!}h^k + R_n$$
- If we truncate after the $n^{\text{th}}$-order term, the **truncation error** is exactly the remainder $R_n$:
  $$R_n = \frac{f^{(n+1)}(\xi)}{(n+1)!}h^{n+1}, \qquad x_i \le \xi \le x_{i+1}$$
- Since $\xi$ is unknown, the first neglected term $\frac{f^{(n+1)}(x_i)}{(n+1)!}h^{n+1}$ gives a practical estimate of the truncation error.

#### 49. **(p. 3, (14) — Theory Questions EEE 3109)** What does the nomenclature $O(h^n)$ indicate?

- $O(h^n)$ ("order of $h^n$") indicates that the **truncation error** is asymptotically proportional to $h^n$ as step size $h \to 0$ (i.e., $|E_t| \le C h^n$).
- **Practical meaning:** If $n=1$ ($O(h)$), halving $h$ halves the error; if $n=2$ ($O(h^2)$), halving $h$ reduces the error by a factor of $2^2 = 4$.

#### 50. **(p. 3, (15) — Theory Questions EEE 3109)** What is point of diminishing returns? Draw the graph of error Vs step size and discuss the effect of step size on 2 major errors showing the trade-off point.

- **Point of Diminishing Returns:** The **optimal step size $h_{\text{opt}}$** where **total numerical error** (truncation + round-off) reaches its minimum. Decreasing $h$ beyond this point actually *increases* total error because round-off error dominates.
- **Effect of Step Size $h$:**
  - **Truncation Error:** Decreases as $h$ decreases ($\propto h^n$).
  - **Round-off Error:** Increases as $h$ decreases ($\propto 1/h$) due to more arithmetic operations and subtractive cancellation (e.g., $\frac{f(x+h)-f(x)}{h}$).
```
  Error
    ▲
    │ \  Total Error          /
    │  \      (Trade-off)    /  Round-off Error (∝ 1/h)
    │   \      *            /
    │    \   /   \         /
    │     \ /     \       /
    │      *       \     /  Truncation Error (∝ h^n)
    │     /         \   /
    └────┴───────────┴──────────► Step size (h)
        h_opt (Point of diminishing returns)
```

#### 51. **(p. 26, Q. 1(a) — 2023 Odd Semester (EEE 3109))** Define truncation and round-off errors. Explain how these errors propagate in numerical computations and provide an example from electrical engineering where these errors can affect results.
*(Exact duplicate also on: p. 10, Q.1 (a) (Topic 1: Introduction & Error Analysis (Series 20)))*

- **Definitions:** → *See Q.25(i) and Q.25(ii).*
- **Error Propagation:** In sequential computations ($y = f(x)$), an initial error $\Delta x$ propagates as $\Delta y \approx |f'(\tilde{x})|\Delta x$. In iterative loops (e.g., ODE solvers or Gauss-Seidel), step errors accumulate or amplify if the algorithm is unstable.
- **EE Example:** In **power-system transient stability** (Euler/RK integration of the swing equation) or **nodal analysis of an ill-conditioned circuit** with wildly different resistor values ($0.001\ \Omega$ alongside $10\text{ M}\Omega$), round-off and truncation errors propagate and can falsely predict instability or inaccurate bus voltages.

#### 52. **(p. 28, (d) — 2022 Odd Semester (EEE 3109))** Use $4^{\text{th}}$ order Taylor's series expression to approximate the function $f(x) = x^4 + \cos x$ from $x = 0$ and predict the function value at $h = \frac{\pi}{8}$. Also, calculate the percentage error in the predicted value.
*(Exact duplicate also on: p. 10, (d) (Topic 1: Introduction & Error Analysis (Series 19)))*

- **Derivatives at $x = 0$:**
  - $f(0) = 0 + \cos(0) = 1$
  - $f'(x) = 4x^3 - \sin x \implies f'(0) = 0$
  - $f''(x) = 12x^2 - \cos x \implies f''(0) = -1$
  - $f'''(x) = 24x + \sin x \implies f'''(0) = 0$
  - $f^{(4)}(x) = 24 + \cos x \implies f^{(4)}(0) = 25$
- **$4^{\text{th}}$-order Taylor approximation at $h = \frac{\pi}{8} \approx 0.392699$:**
  $$f(h) \approx f(0) + f'(0)h + \frac{f''(0)}{2!}h^2 + \frac{f'''(0)}{3!}h^3 + \frac{f^{(4)}(0)}{4!}h^4 = 1 - \frac{h^2}{2} + \frac{25}{24}h^4$$
  $$f\left(\frac{\pi}{8}\right)_{\text{approx}} = 1 - \frac{(0.392699)^2}{2} + \frac{25}{24}(0.392699)^4 = 1 - 0.077106 + 0.024772 = \mathbf{0.947666}$$
- **Exact value:** $f\left(\frac{\pi}{8}\right)_{\text{exact}} = \left(\frac{\pi}{8}\right)^4 + \cos\left(\frac{\pi}{8}\right) = \mathbf{0.947661}$
- **Percentage Error:**
  $$|\epsilon_t|\% = \left|\frac{0.947661 - 0.947666}{0.947661}\right| \times 100\% = \mathbf{0.000536\%}$$

#### 53. **(p. 30, (b) — 2020 Odd Semester (EEE 3109))** Discuss the effect of step size on two main errors of numerical analysis showing the trade-off point.
*(Exact duplicate also on: p. 10, (b) (Topic 1: Introduction & Error Analysis (Series 17)))*

→ *Exact duplicate of Q.50 above — see answer to Q.50.*

#### 54. **(p. 34, (b) — 2017 Odd Semester (EEE 3109))** What are possible errors in computational methods? Discuss the effects of step size on them. Why are they affected as you discussed?

- **Possible errors:** → *See Q.6.*
- **Effect of step size & why:** → *See Q.50.* Truncation error shrinks with smaller $h$ because higher-order powers $h^n \to 0$; round-off error grows because smaller $h$ requires more steps ($N \propto 1/h$) and causes subtractive cancellation in difference quotients.

#### 55. **(p. 40, Q. 1(a) — Semester Exam (EEE 3109, Pre-2016))** "The strategy for decreasing one component of the total numerical error leads to an increase of the other component." - discuss showing classification of numerical errors.

→ *Very similar to Q.25 and Q.50 above — see Q.25 (classification) and Q.50 (step-size trade-off between truncation and round-off errors).*

#### 56. **(p. 45, Q. 1(a) — 2007 Regular Exam (EEE-251))** (i) What do you mean by numerical methods ?
(ii) Classify numerical errors.
(iii) What is subtractive cancellation ? How can it affect assessment of roots of a quadratic equation ? How this problem be mitigated ?
(iv) How Taylor series can be utilized to estimate truncation error ? What does the nomenclature $O(h^n)$ indicate ?

- **(i)** → *See Q.3.*
- **(ii)** → *See Q.6 & Q.25.*
- **(iii)** → *See Q.40 & Q.41.*
- **(iv)** → *See Q.48 & Q.49.*
