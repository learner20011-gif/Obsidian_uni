# EEE 3109 — Roots of Equations (QnA)

**Syllabus:** Bracketing method- Bisection method and false-position method; Open method- Fixed point iteration, the Newton-Raphson method, Secant method, Brent's method, Finding multiple roots, Systems of non-linear equations. Roots of polynomials: Muller's method and Baristow's Method.

> **Questions:** [[Q Roots of Equations]]

---

### **Bracketing Methods (Bisection & False-Position)**

> [!abstract]- Core Concepts: Bracketing Methods
> - **Bracketing Principle:** Requires two initial guesses $x_l, x_u$ such that $f(x_l)\cdot f(x_u) < 0$ (Intermediate Value Theorem guarantees at least one root in $[x_l, x_u]$).
> - **Bisection (Bolzano's) Method:** $x_r = \frac{x_l + x_u}{2}$. Error halves each step: $E_a^{(n)} = \frac{|b - a|}{2^n}$. Minimum iterations for tolerance $\epsilon$: $n > \frac{\ln(|b-a|/\epsilon)}{\ln 2}$.
> - **False-Position (Regula-Falsi) Method:** Linearly interpolates between $(x_l, f(x_l))$ and $(x_u, f(x_u))$:
>   $$x_r = x_u - \frac{f(x_u)(x_l - x_u)}{f(x_l) - f(x_u)}$$
> - **Bracket Update:** If $f(x_l)f(x_r) < 0$, set $x_u = x_r$; else if $f(x_l)f(x_r) > 0$, set $x_l = x_r$; else root is $x_r$.
> - **Pitfall of False-Position:** One-sided convergence (one endpoint stays fixed) on strongly convex/concave functions, making $|\epsilon_a|$ deceptively small or convergence slower than bisection.

#### 1. **(p. 2, (3) — Theory Questions EEE 3109)** What is transcendental equation?

- A **transcendental equation** is a non-algebraic equation containing transcendental functions such as $\sin x$, $\cos x$, $e^x$, $\ln x$, or $\tanh x$ (e.g., $x\sin x - 1 = 0$, $e^{-x} - x = 0$).
- Unlike polynomial equations, transcendental equations generally **cannot be solved analytically** in closed form and require numerical root-finding methods.

#### 2. **(p. 3, (16) — Theory Questions EEE 3109)** Classify the iterative method.

Iterative root-finding methods for $f(x) = 0$ are classified into two main categories:
1. **Bracketing (Closed) Methods:** Start with an interval $[x_l, x_u]$ that brackets the root ($f(x_l)f(x_u) < 0$); guaranteed to converge.
   - *Examples:* Bisection (Bolzano's) method, False-Position (Regula-Falsi) method.
2. **Open Methods:** Start with one or two initial guesses that do not necessarily bracket the root; faster convergence, but may diverge.
   - *Examples:* Fixed-Point Iteration, Newton-Raphson method, Secant method, Modified Secant method.
3. **Hybrid / Polynomial Methods:** Brent's method (combines bracketing + open), Müller's method, Bairstow's method.

#### 3. **(p. 3, (17) — Theory Questions EEE 3109)** Algorithm of bisection method.

1. Choose lower $x_l$ and upper $x_u$ such that $f(x_l)f(x_u) < 0$.
2. Compute midpoint: $x_r = \frac{x_l + x_u}{2}$.
3. Evaluate $f(x_l)f(x_r)$:
   - If $f(x_l)f(x_r) < 0$, set $x_u = x_r$.
   - If $f(x_l)f(x_r) > 0$, set $x_l = x_r$.
   - If $f(x_l)f(x_r) = 0$, stop ($x_r$ is the exact root).
4. Compute approximate relative error $|\epsilon_a| = \left|\frac{x_r^{\text{new}} - x_r^{\text{old}}}{x_r^{\text{new}}}\right| \times 100\%$.
5. Repeat steps 2–4 until $|\epsilon_a| < \epsilon_s$ or $|x_u - x_l| < \text{tol}$.

#### 4. **(p. 7, (46) — Theory Questions EEE 3109)** What are bracketing methods?

- **Bracketing methods** are numerical root-finding techniques that exploit the sign change of a continuous function $f(x)$ over an interval $[x_l, x_u]$ where $f(x_l)f(x_u) < 0$.
- By repeatedly shrinking the interval while preserving the opposite-sign condition, they **always converge** to a root (though slower than open methods). Examples: **Bisection** and **False-Position**.

#### 5. **(p. 10, (b) — Topic 2: Bracketing Methods (Series 21))** A power amplifier is driving a load through an RLC circuit. The input impedance seen by the amplifier is
$$z(\omega) = \sqrt{R^2 + \left(\omega L - \frac{1}{\omega C}\right)^2}$$
To match impedance, $z(\omega) = 50\ \Omega$ is needed. Given, $R = 10\ \Omega$, $L = 1\text{ mH}$, $C = 1\ \mu\text{F}$. Compute the frequency using false position method. Assume the initial interval $\omega \in [5000, 10000]\text{ rad/s}$. Perform three iteration.

Let $f(\omega) = \sqrt{10^2 + \left(10^{-3}\omega - \frac{10^6}{\omega}\right)^2} - 50 = 0$.
- **Note on given interval $[5000, 10000]$:** $f(5000) = +145.26\ \Omega > 0$ and $f(10000) = +40.55\ \Omega > 0$. There is **no sign change** in $[5000, 10000]$ (resonance is at $\omega_0 = \frac{1}{\sqrt{LC}} = 31622.8\text{ rad/s}$, so $z=50\ \Omega$ occurs near $\omega \approx 15540$ and $\omega \approx 64350\text{ rad/s}$).
- Using a valid bracketing interval $[10000, 20000]\text{ rad/s}$ ($f(10000) = +40.5539$, $f(20000) = -18.3772$), apply $\omega_r = \omega_u - \frac{f(\omega_u)(\omega_l - \omega_u)}{f(\omega_l) - f(\omega_u)}$:
  - **Iter 1:** $\omega_r = 20000 - \frac{(-18.3772)(10000 - 20000)}{40.5539 - (-18.3772)} = \mathbf{16881.57\text{ rad/s}}$, $f(\omega_r) = -6.4809 < 0 \implies [10000, 16881.57]$
  - **Iter 2:** $\omega_r = 16881.57 - \frac{(-6.4809)(10000 - 16881.57)}{40.5539 - (-6.4809)} = \mathbf{15933.37\text{ rad/s}}$, $f(\omega_r) = -2.1162 < 0 \implies [10000, 15933.37]$
  - **Iter 3:** $\omega_r = 15933.37 - \frac{(-2.1162)(10000 - 15933.37)}{40.5539 - (-2.1162)} = \mathbf{15639.11\text{ rad/s}}$, $f(\omega_r) = -0.6726$

#### 6. **(p. 11, (c) — Topic 2: Bracketing Methods (Series 18))** What is transcendental equation? Use bisection method to find a real root of the equation $x \sin x - 1 = 0$.

- **Transcendental equation:** → *See Q.1.*
- Let $f(x) = x\sin x - 1$ (in radians). Choose $[1, 2]$ ($f(1) = -0.1585 < 0$, $f(2) = +0.8186 > 0$) and apply $x_r = \frac{x_l + x_u}{2}$:
  - **Iter 1:** $x_r = \frac{1 + 2}{2} = 1.5$, $f(1.5) = +0.4962 > 0$; $f(1)f(1.5) < 0 \implies [1, 1.5]$
  - **Iter 2:** $x_r = \frac{1 + 1.5}{2} = 1.25$, $f(1.25) = +0.1862 > 0$; $f(1)f(1.25) < 0 \implies [1, 1.25]$
  - **Iter 3:** $x_r = \frac{1 + 1.25}{2} = 1.125$, $f(1.125) = +0.0151 > 0$; $f(1)f(1.125) < 0 \implies [1, 1.125]$
  - **Iter 4:** $x_r = \frac{1 + 1.125}{2} = 1.0625$, $f(1.0625) = -0.0718 < 0$; $f(1)f(1.0625) > 0 \implies [1.0625, 1.125]$
  - **Iter 5:** $x_r = \frac{1.0625 + 1.125}{2} = \mathbf{1.09375}$, $f(1.09375) = -0.0284 < 0 \implies \text{Root} \approx \mathbf{1.114}$ (converges to $1.11416$).

#### 7. **(p. 11, (c) [2nd] — Topic 2: Bracketing Methods (Series 18))** Determine the two smallest roots of the following equation: $f(x) = x \sin x + \cos x = 0$ to $3$ significant digits using false position method.

Using $x_r = x_u - \frac{f(x_u)(x_l - x_u)}{f(x_l) - f(x_u)}$ (in radians):
- **First positive root:** Bracket $[2, 3]$ ($f(2) = +1.40245$, $f(3) = -0.56663$):
  - **Iter 1:** $x_r = 3 - \frac{(-0.56663)(2 - 3)}{1.40245 - (-0.56663)} = 2.71224$, $f(x_r) = +0.21983 > 0 \implies [2.71224, 3]$
  - **Iter 2:** $x_r = 3 - \frac{(-0.56663)(2.71224 - 3)}{0.21983 - (-0.56663)} = 2.79267$, $f(x_r) = +0.01503 > 0 \implies [2.79267, 3]$
  - **Iter 3:** $x_r = 3 - \frac{(-0.56663)(2.79267 - 3)}{0.01503 - (-0.56663)} = 2.79803$, $f(x_r) = +0.00094 > 0 \implies [2.79803, 3]$
  - **Iter 4:** $x_r = 3 - \frac{(-0.56663)(2.79803 - 3)}{0.00094 - (-0.56663)} = \mathbf{2.79836} \approx \mathbf{2.80}$ (3 sig. figs, $|\epsilon_a| = 0.012\%$).
- **Second positive root:** Bracket $[6, 6.5]$ ($f(6) = -0.71632$, $f(6.5) = +2.37487$):
  - **Iter 1:** $x_r = 6.5 - \frac{2.37487(6 - 6.5)}{-0.71632 - 2.37487} = 6.11587$, $f(x_r) = -0.03250 < 0 \implies [6.11587, 6.5]$
  - **Iter 2:** $x_r = 6.5 - \frac{2.37487(6.11587 - 6.5)}{-0.03250 - 2.37487} = 6.12105$, $f(x_r) = -0.00120 < 0 \implies [6.12105, 6.5]$
  - **Iter 3:** $x_r = 6.5 - \frac{2.37487(6.12105 - 6.5)}{-0.00120 - 2.37487} = \mathbf{6.12124} \approx \mathbf{6.12}$ (3 sig. figs, $|\epsilon_a| = 0.0031\%$).
  - *(Note: The negative root symmetric to $2.80$ is $-2.80$; the two smallest positive roots are **$2.80$** and **$6.12$**.)*

#### 8. **(p. 26, (b) — 2023 Odd Semester (EEE 3109))** Both the Secant and False Position methods use two points as initial guesses. How are they methodologically different?
*(Exact duplicate also on: p. 11, (b) (Topic 2: Bracketing Methods (Series 20)))*

| Feature | False-Position (Regula-Falsi) | Secant Method |
| :--- | :--- | :--- |
| **Type** | **Bracketing** method | **Open** method |
| **Initial Guesses** | Must bracket root: $f(x_l)f(x_u) < 0$ | Any two guesses $x_{i-1}, x_i$ (no bracket needed) |
| **Point Replacement** | Replaces the endpoint with the **same sign** as $f(x_r)$ | Always drops the **oldest** point ($x_{i-1} \leftarrow x_i, x_i \leftarrow x_{i+1}$) |
| **Convergence** | Guaranteed, but can be slow (one-sided) | Superlinear ($p \approx 1.618$), but may **diverge** |

#### 9. **(p. 26, (c) — 2023 Odd Semester (EEE 3109))** Find a root of the following equation using bisection method.
$$\log x - \cos x = 0$$
*(Exact duplicate also on: p. 11, (c) (Topic 2: Bracketing Methods (Series 20)))*

Using common logarithm $\log_{10} x - \cos x = 0$ on $[1, 2]$ ($f(1) = -0.5403 < 0$, $f(2) = +0.7172 > 0$) with $x_r = \frac{x_l + x_u}{2}$:
- **Iter 1:** $x_r = \frac{1 + 2}{2} = 1.5$, $f(1.5) = +0.1054 > 0$; $f(1)f(1.5) < 0 \implies [1, 1.5]$
- **Iter 2:** $x_r = \frac{1 + 1.5}{2} = 1.25$, $f(1.25) = -0.2184 < 0$; $f(1)f(1.25) > 0 \implies [1.25, 1.5]$
- **Iter 3:** $x_r = \frac{1.25 + 1.5}{2} = 1.375$, $f(1.375) = -0.0562 < 0$; $f(1.25)f(1.375) > 0 \implies [1.375, 1.5]$
- **Iter 4:** $x_r = \frac{1.375 + 1.5}{2} = 1.4375$, $f(1.4375) = +0.0249 > 0$; $f(1.375)f(1.4375) < 0 \implies [1.375, 1.4375]$
- **Iter 5:** $x_r = \frac{1.375 + 1.4375}{2} = \mathbf{1.40625}$ (Root $\approx 1.418$).
*(If natural log $\ln x - \cos x = 0$ is intended: root on $[1, 2]$ is $\approx \mathbf{1.303}$.)*

#### 10. **(p. 28, (c) — 2022 Odd Semester (EEE 3109))** Consider the following equation:
$$f(x) = 3x + \sin x - e^x = 0$$
Find the root of the above equation using False-position method with initial guesses of $0$ and $1$. Perform $4$ iterations.
*(Exact duplicate also on: p. 11, (c) (Topic 2: Bracketing Methods (Series 19)))*

$f(0) = -1 < 0$, $f(1) = 3 + 0.84147 - 2.71828 = +1.12319 > 0$. Using $x_r = x_u - \frac{f(x_u)(x_l - x_u)}{f(x_l) - f(x_u)}$:
- **Iter 1:** $x_r = 1 - \frac{1.12319(0 - 1)}{-1 - 1.12319} = \mathbf{0.47099}$, $f(0.47099) = +0.26516 > 0 \implies [0, 0.47099]$
- **Iter 2:** $x_r = 0.47099 - \frac{0.26516(0 - 0.47099)}{-1 - 0.26516} = \mathbf{0.37228}$, $f(0.37228) = +0.02953 > 0 \implies [0, 0.37228]$
- **Iter 3:** $x_r = 0.37228 - \frac{0.02953(0 - 0.37228)}{-1 - 0.02953} = \mathbf{0.36160}$, $f(0.36160) = +0.00294 > 0 \implies [0, 0.36160]$
- **Iter 4:** $x_r = 0.36160 - \frac{0.00294(0 - 0.36160)}{-1 - 0.00294} = \mathbf{0.36054}$, $f(0.36054) = +0.00029$ (True root $\approx 0.36042$).

#### 11. **(p. 35, (b) — 2017 Odd Semester (EEE 3109))** For 10k 3A Betatherm thermistor, the relationship between the resistor R of the thermistor and the temperature is given by
$$\frac{1}{T} = 1.129241 \times 10^{-3} + 2.341077 \times 10^{-4}\ln(R) + 8.775468 \times 10^{-8}[\ln(R)]^3$$
where $T$ is in Kelvin and $R$ is in ohm.
Use False position method to find the resistance, $R$, at $18.99^{\circ}\text{C}$. Conduct three iterations to estimate $R$. Also find the relative approximate error at the end of each iteration.

$T = 18.99 + 273.15 = 292.14\text{ K} \implies \frac{1}{T} = 3.423016 \times 10^{-3}\text{ K}^{-1}$.
Let $f(R) = 1.129241\times 10^{-3} + 2.341077\times 10^{-4}\ln(R) + 8.775468\times 10^{-8}[\ln(R)]^3 - 3.423016\times 10^{-3} = 0$.
Choose $[10000, 15000]\ \Omega$ ($f(10000) = -6.900 \times 10^{-5}$, $f(15000) = +3.538 \times 10^{-5}$) and apply $R_r = R_u - \frac{f(R_u)(R_l - R_u)}{f(R_l) - f(R_u)}$:
- **Iter 1:** $R_1 = 15000 - \frac{3.538\times 10^{-5}(10000 - 15000)}{-6.900\times 10^{-5} - 3.538\times 10^{-5}} = \mathbf{13305.14\ \Omega}$, $f(R_1) = +4.431 \times 10^{-6} > 0 \implies [10000, 13305.14]$ (no $|\epsilon_a|$ yet)
- **Iter 2:** $R_2 = 13305.14 - \frac{4.431\times 10^{-6}(10000 - 13305.14)}{-6.900\times 10^{-5} - 4.431\times 10^{-6}} = \mathbf{13105.71\ \Omega}$, $f(R_2) = +5.372 \times 10^{-7} > 0$, $|\epsilon_a| = \left|\frac{13105.71 - 13305.14}{13105.71}\right| \times 100\% = \mathbf{1.522\%} \implies [10000, 13105.71]$
- **Iter 3:** $R_3 = 13105.71 - \frac{5.372\times 10^{-7}(10000 - 13105.71)}{-6.900\times 10^{-5} - 5.372\times 10^{-7}} = \mathbf{13081.72\ \Omega}$, $f(R_3) = +6.487 \times 10^{-8}$, $|\epsilon_a| = \left|\frac{13081.72 - 13105.71}{13081.72}\right| \times 100\% = \mathbf{0.183\%}$.

#### 12. **(p. 35, Q. 2(a) — 2017 Odd Semester (EEE 3109))** For Bisection method, if $|b - a| = 1$ and $\epsilon = 0.0005$, then show that $n > 10$, where symbols have their usual meanings.

After $n$ iterations of Bisection, the maximum error bound is $\frac{|b - a|}{2^n} < \epsilon$:
$$\frac{1}{2^n} < 0.0005 \implies 2^n > \frac{1}{0.0005} = 2000$$
Taking $\log_2$ (or $\ln$) on both sides:
$$n > \frac{\ln(2000)}{\ln(2)} \approx 10.966 \implies \mathbf{n > 10}\quad (\text{specifically } n \ge 11).$$

#### 13. **(p. 37, (b) — 2016 Odd Semester (EEE 3109))** What are bracketing methods? You are designing a spherical tank to hold water. The volume of liquid it can hold can be computed as,
$$V = \pi h^2 \frac{[3R - h]}{3}$$
$V =$ volume $[\text{ft}^3]$, $h =$ depth of water in tank $[\text{ft}]$ and $R =$ tank radius $[\text{ft}]$. If $R = 3\text{ m}$, what depth must the tank be filled to so that it holds $30\text{ m}^3$? Use a bracketing method to get an answer correct to three significant figures.

- **Bracketing methods:** → *See Q.4.*
- $f(h) = \pi h^2 \frac{9 - h}{3} - 30 = 0$. Using False-Position $h_r = h_u - \frac{f(h_u)(h_l - h_u)}{f(h_l) - f(h_u)}$ on $[0, 3]$ ($f(0) = -30$, $f(3) = +26.5487$):
  - **Iter 1:** $h_1 = 3 - \frac{26.5487(0 - 3)}{-30 - 26.5487} = 1.59155$, $f(h_1) = -10.3485 < 0 \implies [1.59155, 3]$
  - **Iter 2:** $h_2 = 3 - \frac{26.5487(1.59155 - 3)}{-10.3485 - 26.5487} = 1.98658$, $f(h_2) = -1.0153 < 0 \implies [1.98658, 3]$
  - **Iter 3:** $h_3 = 3 - \frac{26.5487(1.98658 - 3)}{-1.0153 - 26.5487} = 2.02390$, $f(h_3) = -0.0759 < 0 \implies [2.02390, 3]$
  - **Iter 4:** $h_4 = 3 - \frac{26.5487(2.02390 - 3)}{-0.0759 - 26.5487} = 2.02669$, $f(h_4) = -0.0055 < 0 \implies [2.02669, 3]$
  - **Iter 5:** $h_5 = 3 - \frac{26.5487(2.02669 - 3)}{-0.0055 - 26.5487} = \mathbf{2.02689\text{ m}} \approx \mathbf{2.03\text{ m}}$ ($|\epsilon_a| = 0.010\%$, correct to 3 sig. figs).

#### 14. **(p. 37, Q. 2(a) — 2016 Odd Semester (EEE 3109))** Why do we use bisection method? Is it iterative? Discuss the answer.
*(Exact duplicate also on: p. 7, (48) (Theory Questions EEE 3109))*

- **Why used:** It is simple, requires no derivatives, and is **guaranteed to converge** whenever $f(x)$ is continuous with $f(x_l)f(x_u) < 0$. It is often used as a reliable fallback or to narrow an interval before switching to Newton-Raphson.
- **Is it iterative?** **Yes**—it repeats the same interval-halving steps ($x_r = \frac{x_l + x_u}{2}$) over multiple iterations until the desired tolerance is met.

#### 15. **(p. 40, Q. 2(a) — Semester Exam (EEE 3109, Pre-2016))** The power pattern ($U$) of an antenna is given by the following equation
$$U(\theta) = \cos^2(\theta)\cos^2(3\theta);\text{ where } 0^{\circ} \le \theta \le 90^{\circ}.$$
The Half-Power Beam Width ($\text{HPBW}$) is given by $\text{HPBW} = 2\theta_h$ where $\theta_h$ is the value of $\theta$ when $U$ is half of the maximum value. Use bisection method to find HPBW of the antenna. Show three iterations.

Maximum of $U(\theta)$ is $U(0^\circ) = 1$, so half-power occurs at $U(\theta_h) = 0.5$:
$$f(\theta) = \cos^2(\theta)\cos^2(3\theta) - 0.5 = 0$$
Bracket $[0^\circ, 30^\circ]$ ($f(0^\circ) = +0.5 > 0$, $f(30^\circ) = -0.5 < 0$) and apply $\theta_r = \frac{\theta_l + \theta_u}{2}$:
- **Iter 1:** $\theta_1 = \frac{0^\circ + 30^\circ}{2} = 15^\circ$, $f(15^\circ) = -0.03349 < 0$; $f(0^\circ)f(15^\circ) < 0 \implies [0^\circ, 15^\circ]$
- **Iter 2:** $\theta_2 = \frac{0^\circ + 15^\circ}{2} = 7.5^\circ$, $f(7.5^\circ) = +0.33901 > 0$; $f(0^\circ)f(7.5^\circ) > 0 \implies [7.5^\circ, 15^\circ]$
- **Iter 3:** $\theta_3 = \frac{7.5^\circ + 15^\circ}{2} = \mathbf{11.25^\circ}$, $f(11.25^\circ) = +0.16503 > 0 \implies [11.25^\circ, 15^\circ]$
- **Result after 3 iterations:** $\text{HPBW} = 2\theta_3 = 2(11.25^\circ) = \mathbf{22.5^\circ}$ (true $\theta_h \approx 14.40^\circ \implies \text{HPBW} \approx 28.8^\circ$).

#### 16. **(p. 43, Q. 5(a) — 2008 Semester Exam (EEE 251))** Discuss the pitfalls of false position method.

1. **One-sided convergence:** If $f(x)$ is strongly convex or concave on $[x_l, x_u]$, one endpoint stays fixed while the other moves slowly toward the root, making convergence **slower than Bisection**.
2. **Misleading $|\epsilon_a|$:** Because the moving endpoint shifts by tiny steps, $|\epsilon_a|$ can fall below $\epsilon_s$ while the true error $|x_{\text{true}} - x_r|$ is still large.
3. **Requires sign change:** Cannot find even-multiplicity roots (where $f(x)$ touches the axis without crossing).

#### 17. **(p. 45, (c) — 2007 Regular Exam (EEE-251))** **[figure Involved]** The impedance ($z$) of the following circuit satisfies the equation
$$\frac{1}{z} = \sqrt{\frac{1}{R^2} + \left(\omega C - \frac{1}{\omega L}\right)^2}$$
*(Handwritten values on figure: $R = 225\ \Omega,\ C = 0.6 \times 10^{-6}\text{ F},\ L = 0.5\text{ H}$)*
Find the angular frequency ($\omega$) that results in an impedance of $100\ \Omega$ using bisection method.

![[attachments/fig_p45_c.png]]

Let $f(\omega) = \sqrt{\frac{1}{225^2} + \left(0.6\times 10^{-6}\omega - \frac{1}{0.5\omega}\right)^2} - 0.01 = 0$.
Choose $[1, 1000]\text{ rad/s}$ ($f(1) = +1.99 > 0$, $f(1000) = -0.00442 < 0$):
- **Iter 1:** $\omega = 500.5$ ($f = -0.00422$) $\implies [1, 500.5]$
- **Iter 2:** $\omega = 250.75$ ($f = -0.00100$) $\implies [1, 250.75]$
- **Iter 3:** $\omega = 125.875$ ($f = +0.00643$) $\implies [125.875, 250.75]$
- **Iter 4:** $\omega = 188.313$ ($f = +0.00141$) $\implies [188.313, 250.75]$
- **Iter 5:** $\omega = \mathbf{219.53\text{ rad/s}}$ ($f = +0.000018 \approx 0$). Root $\approx \mathbf{220\text{ rad/s}}$.

#### 18. **(p. 47, (b) — 2006 Semester Exam (EEE 251))** What is meant by iterative method? Describe the method of false position graphically to find the roots of equations.

- **Iterative Method:** A method that starts with an initial guess and repeatedly applies a formula to produce a sequence of approximations $x_1, x_2, \dots$ converging to the true root.
- **False-Position (Graphical):** Connect $(x_l, f(x_l))$ and $(x_u, f(x_u))$ with a straight secant line. Its $x$-intercept is $x_r$:
  $$\frac{f(x_l) - 0}{x_l - x_r} = \frac{f(x_u) - 0}{x_u - x_r} \implies x_r = x_u - \frac{f(x_u)(x_l - x_u)}{f(x_l) - f(x_u)}$$
  Then replace whichever endpoint has the same sign of $f$ as $x_r$, and repeat.

#### 19. **(p. 51, (b) — 2003 Semester Exam (EEE-251C))** What do you mean by Trial and error method?

- **Trial and Error Method:** Guessing a value of $x$, substituting it into $f(x)$ to see how close $f(x)$ is to $0$, and manually adjusting the next guess based on the sign/magnitude of the residual until $f(x) \approx 0$. Systematic bracketing methods (like Bisection) formalize this idea.

#### 20. **(p. 56, (c) — 2001 Regular Exam (EEE-251C))** Write a computer program to solve the following equations using the method of false position.
$$f(x) = \cos x - xe^x$$

```python
import math
def f(x): return math.cos(x) - x * math.exp(x)

xl, xu = 0.0, 1.0
for i in range(1, 50):
    xr = xu - f(xu)*(xl - xu)/(f(xl) - f(xu))
    if abs(f(xr)) < 1e-6:
        break
    if f(xl)*f(xr) < 0: xu = xr
    else: xl = xr
print(f"Root = {xr:.6f}")  # ~0.517757
```

#### 21. **(p. 59, (c) — 2000 Regular Exam (EEE-251C, 98 Series))** Write the initialization program for the bisection method to solve numerical problems.

```python
def init_bisection(f, start, end, step):
    xl = start
    while xl < end:
        xu = xl + step
        if f(xl) * f(xu) < 0:
            return xl, xu
        xl = xu
    raise ValueError("No sign change found in interval.")
```

#### 22. **(p. 70, 1. — Class Test (Blue Sheet, EEE 3109))** An oscillating phenomenon in an electric circuit is given by $i(t) = 4e^{-t}\sin t - 1 = 0$. Find a root of the equation by Bolzano's method given that the root lies between $0$ and $0.5$.

Bolzano's method = Bisection method. $f(0) = -1 < 0$, $f(0.5) = 4e^{-0.5}\sin(0.5) - 1 = +0.163 > 0$.
- **Iter 1:** $t = 0.25$, $f(0.25) = -0.230 < 0 \implies [0.25, 0.5]$
- **Iter 2:** $t = 0.375$, $f(0.375) = +0.008 > 0 \implies [0.25, 0.375]$
- **Iter 3:** $t = 0.3125$, $f(0.3125) = -0.105 < 0 \implies [0.3125, 0.375]$
- **Iter 4:** $t = 0.34375$, $f(0.34375) = -0.047 < 0 \implies [0.34375, 0.375]$
- **Iter 5:** $t = \mathbf{0.35938}$ (True root $\approx 0.3706$).

---

### **Open Methods (Fixed-Point Iteration, Newton-Raphson, Secant, Brent's Method)**

> [!abstract]- Core Concepts: Open Methods
> - **Fixed-Point Iteration:** Rewrite $f(x)=0$ as $x = g(x)$; iterate $x_{i+1} = g(x_i)$. Converges linearly if $|g'(x)| < 1$ near the root.
> - **Newton-Raphson (NR) Formula:** $x_{i+1} = x_i - \frac{f(x_i)}{f'(x_i)}$ (quadratic convergence: $\epsilon_{i+1} \approx -\frac{f''(\xi)}{2f'(\xi)}\epsilon_i^2$).
> - **Secant Method:** Approximates $f'(x_i)$ with a backward finite difference:
>   $$x_{i+1} = x_i - \frac{f(x_i)(x_{i-1} - x_i)}{f(x_{i-1}) - f(x_i)}$$
>   Superlinear convergence ($p \approx 1.618$).
> - **Modified Secant Method:** Uses perturbation $\delta$: $x_{i+1} = x_i - \frac{\delta x_i f(x_i)}{f(x_i + \delta x_i) - f(x_i)}$.
> - **Brent's Method:** Hybrid combining bisection, secant, and inverse quadratic interpolation for guaranteed + fast convergence.

#### 23. **(p. 5, (32) — Theory Questions EEE 3109)** Algorithm of secant method to solve a nonlinear transcendental eqn.

1. Choose two initial guesses $x_0, x_1$ and tolerance $\epsilon_s$.
2. For $i = 1, 2, \dots, N_{\max}$:
   - Compute $x_{i+1} = x_i - \frac{f(x_i)(x_{i-1} - x_i)}{f(x_{i-1}) - f(x_i)}$.
   - Compute $|\epsilon_a| = \left|\frac{x_{i+1} - x_i}{x_{i+1}}\right| \times 100\%$.
   - If $|\epsilon_a| < \epsilon_s$, stop and return $x_{i+1}$.
   - Update $x_{i-1} \leftarrow x_i$, $x_i \leftarrow x_{i+1}$.

#### 24. **(p. 7, (42) — Theory Questions EEE 3109)** Prove that N-R method has a quadratic convergence.

Let $x_r$ be a simple root ($f(x_r) = 0, f'(x_r) \ne 0$) and $\epsilon_i = x_r - x_i$. Expanding $f(x_r)$ by Taylor series about $x_i$:
$$0 = f(x_r) = f(x_i) + f'(x_i)(x_r - x_i) + \frac{f''(\xi)}{2}(x_r - x_i)^2$$
Divide by $f'(x_i)$:
$$\frac{f(x_i)}{f'(x_i)} + (x_r - x_i) + \frac{f''(\xi)}{2f'(x_i)}\epsilon_i^2 = 0$$
Since $x_{i+1} = x_i - \frac{f(x_i)}{f'(x_i)}$, we have $x_r - x_{i+1} = \epsilon_{i+1} = -\frac{f''(\xi)}{2f'(x_i)}\epsilon_i^2$. Taking magnitudes:
$$|\epsilon_{i+1}| \propto |\epsilon_i|^2 \quad (\text{Quadratic convergence, order } p = 2).$$

#### 25. **(p. 8, (54) — Theory Questions EEE 3109)** Using Taylor series expansion obtain the Newton-Raphson formula.

First-order Taylor expansion of $f(x_{i+1})$ about $x_i$:
$$f(x_{i+1}) \approx f(x_i) + f'(x_i)(x_{i+1} - x_i)$$
Setting $f(x_{i+1}) = 0$ to find the root estimate $x_{i+1}$:
$$0 = f(x_i) + f'(x_i)(x_{i+1} - x_i) \implies \mathbf{x_{i+1} = x_i - \frac{f(x_i)}{f'(x_i)}}$$

#### 26. **(p. 11, (c) [2nd] — Topic 3: Open Methods (Series 21))** Use the modified secant method to estimate the root of $f(x) = e^{-x} - x$. Use a value of $0.01$ for $\delta$ and start with $x_0 = 1.0$. The true root is $0.56714329$. Continue iterations until $|\epsilon_a| = 2.365 \times 10^{-5}\%$.

Formula: $x_{i+1} = x_i - \frac{\delta x_i f(x_i)}{f(x_i + \delta x_i) - f(x_i)}$ with $\delta = 0.01$:
- **Iter 1 ($x_0 = 1.0$):** $f(1.0) = -0.63212056$, $f(1.01) = -0.64578102$:
  $$x_1 = 1.0 - \frac{0.01(1.0)(-0.63212056)}{-0.64578102 - (-0.63212056)} = \mathbf{0.53726267}, \quad |\epsilon_a| = \left|\frac{0.53726267 - 1.0}{0.53726267}\right|\times 100\% = 86.13\%$$
- **Iter 2 ($x_1 = 0.53726267$):** $f(x_1) = 0.04708295$, $f(1.01 x_1) = 0.03857927$:
  $$x_2 = 0.53726267 - \frac{0.01(0.53726267)(0.04708295)}{0.03857927 - 0.04708295} = \mathbf{0.56700969}, \quad |\epsilon_a| = 5.246\%$$
- **Iter 3 ($x_2 = 0.56700969$):** $f(x_2) = 0.00020938$, $f(1.01 x_2) = -0.00866780$:
  $$x_3 = 0.56700969 - \frac{0.01(0.56700969)(0.00020938)}{-0.00866780 - 0.00020938} = \mathbf{0.56714342}, \quad |\epsilon_a| = 2.358 \times 10^{-2}\%$$
- **Iter 4 ($x_3 = 0.56714342$):** $f(x_3) = -2.1\times 10^{-7}$, $f(1.01 x_3) = -0.00887906$:
  $$x_4 = 0.56714342 - \frac{0.01(0.56714342)(-2.1\times 10^{-7})}{-0.00887906 - (-2.1\times 10^{-7})} = \mathbf{0.56714329}, \quad |\epsilon_a| = \mathbf{2.361 \times 10^{-5}\%} \le 2.365 \times 10^{-5}\%\text{ (Stops!)}.$$

#### 27. **(p. 11, Q.2. (a) — Topic 3: Open Methods (Series 21))** Starting from the Taylor series expansion, explain with necessary mathematical derivation that the Newton-Raphson method exhibits quadratic convergence.

→ *Very similar to Q.24 above — see answer to Q.24.*

#### 28. **(p. 12, (b) — Topic 3: Open Methods (Series 18))** Make a table of performance comparison among iterative methods considering formulae, order of convergence, evaluation of functions per iteration and reliability of convergence
*(Exact duplicate also on: p. 2, (4) (Theory Questions EEE 3109))*

| Method | Formula | Order of Convergence | Func. Evals / Iter | Reliability |
| :--- | :--- | :--- | :--- | :--- |
| **Bisection** | $x_r = \frac{x_l + x_u}{2}$ | Linear ($1$) | $1$ ($f$) | Always converges |
| **False-Position** | $x_r = x_u - \frac{f(x_u)(x_l - x_u)}{f(x_l) - f(x_u)}$ | Linear ($1$) | $1$ ($f$) | Always converges (can be slow) |
| **Fixed-Point** | $x_{i+1} = g(x_i)$ | Linear ($1$) | $1$ ($g$) | Converges only if $|g'(x)| < 1$ |
| **Secant** | $x_{i+1} = x_i - \frac{f(x_i)(x_{i-1}-x_i)}{f(x_{i-1})-f(x_i)}$ | Superlinear ($\approx 1.618$) | $1$ ($f$) | May diverge |
| **Newton-Raphson** | $x_{i+1} = x_i - \frac{f(x_i)}{f'(x_i)}$ | Quadratic ($2$) | $2$ ($f, f'$) | May diverge ($f' \approx 0$) |

#### 29. **(p. 12, Q. 2(a) — Topic 3: Open Methods (Series 18))** An oscillating current in an electric circuit is described by $i = 9e^{-t}\sin(2\pi t)$, where $t$ is in seconds. Determine the lowest value of a Secant method using $t$ such that $i = 3.6\text{ A}$.

Let $f(t) = 9e^{-t}\sin(2\pi t) - 3.6 = 0$. Start near the lowest positive root with $t_0 = 0$ ($f(0) = -3.60000$), $t_1 = 0.1$ ($f(0.1) = +1.18665$), using $t_{i+1} = t_i - \frac{f(t_i)(t_{i-1} - t_i)}{f(t_{i-1}) - f(t_i)}$:
- **Iter 1:** $t_2 = 0.1 - \frac{1.18665(0 - 0.1)}{-3.60000 - 1.18665} = \mathbf{0.07521}$, $f(0.07521) = +0.19966$
- **Iter 2:** $t_3 = 0.07521 - \frac{0.19966(0.1 - 0.07521)}{1.18665 - 0.19966} = \mathbf{0.07019}$, $f(0.07019) = -0.01849$
- **Iter 3:** $t_4 = 0.07019 - \frac{(-0.01849)(0.07521 - 0.07019)}{0.19966 - (-0.01849)} = \mathbf{0.07062}$, $f(0.07062) = +0.00023$
- **Iter 4:** $t_5 = 0.07062 - \frac{0.00023(0.07019 - 0.07062)}{-0.01849 - 0.00023} = \mathbf{0.07061\text{ s}}$.

#### 30. **(p. 28, (b) — 2022 Odd Semester (EEE 3109))** Show that fixed point iteration method is linearly convergent. From the analysis, comment on the condition of convergence and divergence using a graphical illustration.
*(Exact duplicate also on: p. 12, (b) (Topic 3: Open Methods (Series 19)))*

- **Linear Convergence:** Let $x_r = g(x_r)$ and $x_{i+1} = g(x_i)$. Subtracting and applying Mean Value Theorem:
  $$E_{i+1} = x_r - x_{i+1} = g(x_r) - g(x_i) = g'(\xi)(x_r - x_i) = g'(\xi) E_i$$
  Thus $|E_{i+1}| \propto |E_i|^1$ (**linear convergence**).
- **Condition:**
  - **Converges** if $|g'(x)| < 1$ near $x_r$ (monotonic if $0 < g' < 1$; oscillatory if $-1 < g' < 0$).
  - **Diverges** if $|g'(x)| > 1$ near $x_r$ (cobweb spirals outward).

#### 31. **(p. 28, Q. 2(a) — 2022 Odd Semester (EEE 3109))** Derive the expression for the next approximation of a root of the non-linear equation $f(x) = 0$ at a particular iteration stage by Newton-Raphson method. Briefly describe the limitations of this method to find the root.
*(Exact duplicate also on: p. 12, Q.2. (a) (Topic 3: Open Methods (Series 19)))*

- **Derivation:** → *See Q.25.*
- **Limitations:**
  1. Requires analytical derivative $f'(x)$.
  2. Fails / divides by zero if $f'(x_i) \approx 0$ (local extremum).
  3. May diverge or oscillate near inflection points or if initial guess is poor.
  4. Slows to linear convergence at multiple roots.

#### 32. **(p. 30, (b) — 2020 Odd Semester (EEE 3109))** For Newton-Raphson method, prove that $\epsilon_{n+1} \cong \frac{1}{2} \epsilon_n^2 \frac{f''(\xi)}{f'(\xi)}$ ; where symbols have their usual meaning.
*(Exact duplicate also on: p. 12, (b) (Topic 3: Open Methods (Series 17)))*

→ *Very similar to Q.24 above — see answer to Q.24.*

#### 33. **(p. 30, (c) — 2020 Odd Semester (EEE 3109))** **[figure Involved]** Following figures shows a separately excited dc generator under load condition.
After calculation, transfer function of this circuit is
$$T(s) = \frac{V_t(s)}{E_f(s)} = \frac{Kg}{(1 + s\tau_f)(1 + s\tau_a)}\text{ ; where } \tau_f = \frac{L_f}{R_f};\ \tau_a = \frac{L_a}{R_a + Z_L(s)};\ g = \frac{Z_L(s)}{R_a + Z_L(s)};\ k = \frac{k_f}{R_f};$$
$E_g = K_f I_f(s)$. Find the root of the characteristic equation of this system by using Secant method and comment that the system is stable or not. Let, $k = 3$, $g = 2$, $\tau_f = 2$ and, $\tau_a = 0.5$.
*(Exact duplicate also on: p. 12, (c) (Topic 3: Open Methods (Series 17)))*

![[attachments/fig_p30_c.png]]

- **Characteristic Equation:** Denominator of $T(s)$ set to zero:
  $$(1 + s\tau_f)(1 + s\tau_a) = (1 + 2s)(1 + 0.5s) = s^2 + 2.5s + 1 = 0$$
- Using Secant method $s_{i+1} = s_i - \frac{f(s_i)(s_{i-1} - s_i)}{f(s_{i-1}) - f(s_i)}$ with $s_0 = 0$ ($f(0)=1$), $s_1 = -1$ ($f(-1)=-0.5$):
  - **Iter 1:** $s_2 = -1 - \frac{-0.5(0 - (-1))}{1 - (-0.5)} = -0.66667$, $f(s_2) = -0.22222$
  - **Iter 2:** $s_3 = -0.66667 - \frac{-0.22222(-1 - (-0.66667))}{-0.5 - (-0.22222)} = -0.40000$, $f(s_3) = +0.16000$
  - **Iter 3:** $s_4 = -0.40000 - \frac{0.16000(-0.66667 - (-0.40000))}{-0.22222 - 0.16000} = -0.51163$, $f(s_4) = -0.01731$
  - **Iter 4:** $s_5 = -0.51163 - \frac{-0.01731(-0.40000 - (-0.51163))}{0.16000 - (-0.01731)} = \mathbf{-0.50073}$ (converges to $s = \mathbf{-0.5}$; second root is $s = -2.0$).
- **Stability:** Both roots ($s = -0.5, -2.0$) lie in the **left-half $s$-plane** ($\text{Re}(s) < 0$), so the system is **stable**.

#### 34. **(p. 33, (b) — 2018 Odd Semester (EEE 3109))** Write down the computational algorithm of secant method to solve a nonlinear transcendental equation.
*(Exact duplicate also on: p. 12, (b) (Topic 3: Open Methods (Series 15)))*

→ *Exact duplicate of Q.23 above — see answer to Q.23.*

#### 35. **(p. 33, (c) — 2018 Odd Semester (EEE 3109))** A total charge $Q$ is uniformly distributed around a ring shaped conductor with radius '$a$'. A charge $q$ is located at a distance '$x$' from the center of the ring. The force exerted on the charge by the ring is given by
$$F = \frac{qQx}{4\pi\varepsilon_0\left(x^2 + a^2\right)^{3/2}}$$
where, $\varepsilon_0 = 8.854 \times 10^{-12}\ \text{C}^2/\text{N}\cdot\text{m}^2$. Find the distance '$x$' where the force is $1\text{ N}$ if $q$ and $Q$ are $2 \times 10^{-5}\text{ C}$ for a ring with a radius of $0.9\text{ m}$. Use Newton-Raphson method.
*(Exact duplicate also on: p. 12, (c) (Topic 3: Open Methods (Series 15)))*

Constant $C = \frac{qQ}{4\pi\varepsilon_0} = \frac{(2\times 10^{-5})^2}{4\pi(8.854\times 10^{-12})} = 3.59516\text{ N}\cdot\text{m}^2$.
$$f(x) = \frac{3.59516\, x}{(x^2 + 0.81)^{3/2}} - 1 = 0, \qquad f'(x) = 3.59516 \frac{0.81 - 2x^2}{(x^2 + 0.81)^{5/2}}$$
Using Newton-Raphson $x_{i+1} = x_i - \frac{f(x_i)}{f'(x_i)}$:
- **Root 1 ($x_0 = 0.2\text{ m}$):**
  - **Iter 1:** $f(0.2) = -0.08247$, $f'(0.2) = 3.93998 \implies x_1 = 0.2 - \frac{-0.08247}{3.93998} = 0.22093\text{ m}$
  - **Iter 2:** $f(0.22093) = -0.00200$, $f'(0.22093) = 3.74701 \implies x_2 = 0.22093 - \frac{-0.00200}{3.74701} = \mathbf{0.22147\text{ m}}$.
- **Root 2 ($x_0 = 1.5\text{ m}$):**
  - **Iter 1:** $f(1.5) = +0.007459$, $f'(1.5) = -0.80992 \implies x_1 = 1.5 - \frac{0.007459}{-0.80992} = 1.50921\text{ m}$
  - **Iter 2:** $f(1.50921) = +2.834\times 10^{-5}$, $f'(1.50921) = -0.80376 \implies x_2 = 1.50921 - \frac{2.834\times 10^{-5}}{-0.80376} = \mathbf{1.50924\text{ m}}$.

#### 36. **(p. 33, Q. 2(a) — 2018 Odd Semester (EEE 3109))** Compare the iterative methods and hence write the steps of a good practical way to solve nonlinear equation.
*(Exact duplicate also on: p. 10, Q.2 (a) (Topic 1: Introduction & Error Analysis (Series 15)); p. 5, (31) (Theory Questions EEE 3109))*

- **Comparison:** → *See Q.28.*
- **Practical Strategy:**
  1. Plot $f(x)$ to locate root brackets and avoid extrema.
  2. Run a few **Bisection** steps to guarantee a tight bracket.
  3. Switch to **Newton-Raphson** (or **Secant** if $f'$ is hard) for rapid quadratic/superlinear convergence.
  4. Verify $f(x_r) \approx 0$ and $|\epsilon_a| < \epsilon_s$.

#### 37. **(p. 35, (c) — 2017 Odd Semester (EEE 3109))** **[figure Involved]** An unity feedback control system is given below. Find a root of the characteristics equations by using Secant method.

![[attachments/fig_p35_c.png]]

From the diagram, $G(s) = \frac{1}{s^2 + 8s + 3}$, unity feedback $\implies$ characteristic equation:
$$1 + G(s) = 0 \implies f(s) = s^2 + 8s + 4 = 0$$
Using Secant method $s_{i+1} = s_i - \frac{f(s_i)(s_{i-1} - s_i)}{f(s_{i-1}) - f(s_i)}$ with $s_0 = 0$ ($f(0)=4$), $s_1 = -1$ ($f(-1)=-3$):
- **Iter 1:** $s_2 = -1 - \frac{-3(0 - (-1))}{4 - (-3)} = \mathbf{-0.57143}$, $f(s_2) = -0.24490$
- **Iter 2:** $s_3 = -0.57143 - \frac{-0.24490(-1 - (-0.57143))}{-3 - (-0.24490)} = \mathbf{-0.53333}$, $f(s_3) = +0.01778$
- **Iter 3:** $s_4 = -0.53333 - \frac{0.01778(-0.57143 - (-0.53333))}{-0.24490 - 0.01778} = \mathbf{-0.53591}$, $f(s_4) = -0.00009$
- **Iter 4:** $s_5 = -0.53591 - \frac{-0.00009(-0.53333 - (-0.53591))}{0.01778 - (-0.00009)} = \mathbf{-0.53590}$ (Exact: $-4 + 2\sqrt{3} \approx -0.53590$).

#### 38. **(p. 35, Q. 3(a) — 2017 Odd Semester (EEE 3109))** Prove that, Newton-Raphson method has a quadratic convergence.

→ *Exact duplicate of Q.24 above — see answer to Q.24.*

#### 39. **(p. 37, (c) — 2016 Odd Semester (EEE 3109))** **[figure Involved]** Find a real root of the current in the equation obtained from the figure below using Regula-Falsi and Newton-Raphson methods. Hence decide which one is better.

![[attachments/fig_p37_c.png]]

- From the loop: $V_S = 6\text{ V}$ battery, top element has voltmeter reading $5\text{ V}$ across it, right resistor is $1\ \Omega$, loop current $i$.
- By KVL: $6 - 5 - i(1) = 0 \implies f(i) = 1 - i = 0$, giving $i = 1\text{ A}$ directly in $1$ iteration for both methods.
- *(For general nonlinear equations, **Newton-Raphson** is faster with quadratic convergence $O(\epsilon^2)$, whereas **Regula-Falsi** is safer because it guarantees convergence by bracketing.)*

#### 40. **(p. 40, (b) — Semester Exam (EEE 3109, Pre-2016))** What is meant by numerical method? Describe the method of secant graphically to find roots of equations.

- **Numerical method:** → *See Q.3 in [[Qna Introduction and Errors]].*
- **Secant Method (Graphical):** Starting from two points $(x_{i-1}, f(x_{i-1}))$ and $(x_i, f(x_i))$, draw a straight secant line through them. Its intersection with the $x$-axis gives $x_{i+1}$:
  $$x_{i+1} = x_i - \frac{f(x_i)(x_{i-1} - x_i)}{f(x_{i-1}) - f(x_i)}$$
  Unlike False-Position, it always keeps the two most recent points $(x_i, x_{i+1})$.

#### 41. **(p. 42, (c) — 2008 Semester Exam (EEE 251))** What is meant by open method? Explain the viability of bracketing and open methods to find roots of polynomials. Graphically depict and describe three cases where Newton Raphson method exhibits poor convergence.

- **Open Method:** Uses formulas requiring only one or two starting guesses (no root bracket needed); fast when near a root, but may diverge.
- **Bracketing vs Open for Polynomials:** Bracketing finds real roots reliably but **cannot find complex or even-multiplicity roots**; open methods (like Müller's/Bairstow's/NR) can find both real and complex roots.
- **Three Cases of Poor NR Convergence:**
  1. **Inflection point near root** ($f''(x_r) = 0$): Tangent overshoots and oscillates outward.
  2. **Local extremum** ($f'(x_i) \approx 0$): Tangent is nearly horizontal, shooting $x_{i+1}$ far away.
  3. **Cycling / Oscillation** (e.g., near local min/max or $f(x) = x^3 - 2x + 2$): Iterates jump back and forth endlessly.

#### 42. **(p. 43, (b) — 2008 Semester Exam (EEE 251))** Use the Secant method to estimate the root of $f(x) = e^{-x} - x$. Start with initial estimate of $x_{-1} = 0$ and $x_0 = 1$.

$f(0) = 1$, $f(1) = -0.632121$. Using $x_{i+1} = x_i - \frac{f(x_i)(x_{i-1} - x_i)}{f(x_{i-1}) - f(x_i)}$:
- **Iter 1:** $x_1 = 1 - \frac{-0.632121(0 - 1)}{1 - (-0.632121)} = \mathbf{0.612700}$, $f(x_1) = -0.070814$
- **Iter 2:** $x_2 = 0.612700 - \frac{-0.070814(1 - 0.612700)}{-0.632121 - (-0.070814)} = \mathbf{0.563838}$, $f(x_2) = +0.005182$
- **Iter 3:** $x_3 = 0.563838 - \frac{0.005182(0.612700 - 0.563838)}{-0.070814 - 0.005182} = \mathbf{0.567170}$, $f(x_3) = -0.000042$
- **Iter 4:** $x_4 = 0.567170 - \frac{-0.000042(0.563838 - 0.567170)}{0.005182 - (-0.000042)} = \mathbf{0.567143}$ (Converged).

#### 43. **(p. 43, (c) — 2008 Semester Exam (EEE 251))** An oscillating current in an electric circuit is described by $I = 9e^{-t}\sin(2\pi t)\text{ Amp}$, where $t$ is in seconds. Determine all values of $t$ such that $I = 3.5\text{ Amp}$.

Let $f(t) = 9e^{-t}\sin(2\pi t) - 3.5 = 0$, $f'(t) = 9e^{-t}(2\pi\cos(2\pi t) - \sin(2\pi t))$. Since $9e^{-t} < 3.5$ for $t > \ln(9/3.5) = 0.9445\text{ s}$, all roots lie in $t \in [0, 0.5]$ (first positive half-cycle). Applying Newton-Raphson $t_{i+1} = t_i - \frac{f(t_i)}{f'(t_i)}$:
- **Root 1 ($t_0 = 0.05\text{ s}$):**
  - **Iter 1:** $f(0.05) = -0.85449$, $f'(0.05) = 48.5125 \implies t_1 = 0.05 - \frac{-0.85449}{48.5125} = 0.06761\text{ s}$
  - **Iter 2:** $f(0.06761) = -0.03303$, $f'(0.06761) = 44.6866 \implies t_2 = 0.06761 - \frac{-0.03303}{44.6866} = 0.06835\text{ s}$
  - **Iter 3:** $f(0.06835) = -6.29\times 10^{-5} \implies t_3 = \mathbf{0.06835\text{ s}}$.
- **Root 2 ($t_0 = 0.40\text{ s}$):**
  - **Iter 1:** $f(0.40) = +0.04604$, $f'(0.40) = -34.2124 \implies t_1 = 0.40 - \frac{0.04604}{-34.2124} = 0.40135\text{ s}$
  - **Iter 2:** $f(0.40135) = -6.74\times 10^{-5} \implies t_2 = \mathbf{0.40134\text{ s}}$.

#### 44. **(p. 45, Q. 2(a) — 2007 Regular Exam (EEE-251))** Write a computer algorithm to implement Newton-Raphson (NR) method for finding roots of an equation. Discuss some pitfalls of NR method. Upon which factors the convergence of NR method depend ?

- **Algorithm:**
  1. Input $x_0$, tolerance $\epsilon_s$, max iterations $N$.
  2. For $i = 0$ to $N-1$: if $|f'(x_i)| < 10^{-12}$ stop (zero derivative); compute $x_{i+1} = x_i - f(x_i)/f'(x_i)$; if $|(x_{i+1}-x_i)/x_{i+1}| < \epsilon_s$ return $x_{i+1}$.
- **Pitfalls:** → *See Q.31 & Q.41.*
- **Factors affecting convergence:** Closeness of initial guess $x_0$ to root, magnitude of $f'(x)$ vs $f''(x)$ (ratio $\frac{f''}{2f'}$), and multiplicity of the root.

#### 45. **(p. 47, (c) — 2006 Semester Exam (EEE 251))** Compare the following methods (i) Bisection (ii) False position (iii) Secant, and (iv) Newton-Raphson.

→ *Exact duplicate of Q.28 above — see answer to Q.28.*

#### 46. **(p. 49, (b) — 2005 Regular Exam (EEE-251C))** Write down a program to solve the following equation by secant method.
$$\cos x - xe^x = 0$$

```python
import math
def f(x): return math.cos(x) - x * math.exp(x)

x0, x1 = 0.0, 1.0
for _ in range(50):
    x2 = x1 - f(x1)*(x0 - x1)/(f(x0) - f(x1))
    if abs(x2 - x1) < 1e-6:
        break
    x0, x1 = x1, x2
print(f"Root = {x2:.6f}")  # ~0.517757
```

#### 47. **(p. 49, Q. 6(a) — 2005 Regular Exam (EEE-251C))** Using graphical representation, obtain the equation
$$x_{k+1} = x_k - \frac{f_k}{f'_k}$$ for Newton-Raphson method.

Draw the tangent line to $y = f(x)$ at $(x_k, f_k)$. Its slope is $f'_k = \tan\theta = \frac{f_k - 0}{x_k - x_{k+1}}$, where $x_{k+1}$ is the $x$-intercept of the tangent:
$$x_k - x_{k+1} = \frac{f_k}{f'_k} \implies \mathbf{x_{k+1} = x_k - \frac{f_k}{f'_k}}$$

#### 48. **(p. 51, (c) — 2003 Semester Exam (EEE-251C))** **[figure Involved]** Consider the following system:
Find the roots of the characteristic equation of the system by using Secant method.

![[attachments/fig_p51_c.png]]

From the block diagram: $G(s) = \frac{s+2}{s(s^3 + 2s^2 + 3s + 2)}$ and $H(s) = 2s$.
Characteristic equation: $1 + G(s)H(s) = 0 \implies s^3 + 2s^2 + 3s + 2 + 2(s + 2) = 0 \implies \mathbf{s^3 + 2s^2 + 5s + 6 = 0}$.
- Using Secant method $s_{i+1} = s_i - \frac{f(s_i)(s_{i-1} - s_i)}{f(s_{i-1}) - f(s_i)}$ from $s_0 = -1$ ($f(-1)=2$), $s_1 = -2$ ($f(-2)=-4$):
  - **Iter 1:** $s_2 = -2 - \frac{-4(-1 - (-2))}{2 - (-4)} = -1.33333$, $f(s_2) = +0.51852$
  - **Iter 2:** $s_3 = -1.33333 - \frac{0.51852(-2 - (-1.33333))}{-4 - 0.51852} = -1.40984$, $f(s_3) = +0.12385$
  - **Iter 3:** $s_4 = -1.40984 - \frac{0.12385(-1.33333 - (-1.40984))}{0.51852 - 0.12385} = -1.43384$, $f(s_4) = -0.00525$
  - **Iter 4:** $s_5 = -1.43384 - \frac{-0.00525(-1.40984 - (-1.43384))}{0.12385 - (-0.00525)} = \mathbf{-1.43287}$ (converges to real root **$s \approx -1.4329$**; the other two roots are complex conjugates $-0.2836 \pm j2.0273$).

#### 49. **(p. 51, Q. 1(a) — 2003 Semester Exam (EEE-251C))** Write down the advantages and disadvantages of Newton-Raphson method over other methods.

- **Advantages:** Fastest convergence (**quadratic**, $O(\epsilon^2)$), requires only **one** initial guess, extends easily to systems of equations and complex roots.
- **Disadvantages:** Requires analytical derivative $f'(x)$, may diverge if $f'(x) \approx 0$ or $x_0$ is poor, no guaranteed bracket.

#### 50. **(p. 51, Q. 2(a) — 2003 Semester Exam (EEE-251C))** Given the equation: $x - e^{-x} = 0$. Determine the initial approximations. Use these to find the roots correct to two decimal places with the Secant method.

$f(0) = -1 < 0$, $f(1) = 1 - e^{-1} = +0.63212 > 0 \implies$ initial approximations $x_0 = 0, x_1 = 1$. Using $x_{i+1} = x_i - \frac{f(x_i)(x_{i-1} - x_i)}{f(x_{i-1}) - f(x_i)}$:
- **Iter 1:** $x_2 = 1 - \frac{0.63212(0 - 1)}{-1 - 0.63212} = \mathbf{0.61270}$, $f(x_2) = +0.07081$
- **Iter 2:** $x_3 = 0.61270 - \frac{0.07081(1 - 0.61270)}{0.63212 - 0.07081} = \mathbf{0.56384}$, $f(x_3) = -0.00518$
- **Iter 3:** $x_4 = 0.56384 - \frac{-0.00518(0.61270 - 0.56384)}{0.07081 - (-0.00518)} = \mathbf{0.56717} \approx \mathbf{0.57}$ (correct to 2 decimal places).

#### 51. **(p. 54, (b) — 2002 Semester Exam (EEE251C, 2000 Series))** **[figure Involved]** An unity feedback control system is given below, find the roots of the characteristics equation by Newton-Raphson method and comments about the state system (i, e', stable, unstable or marginally stable).

![[attachments/fig_p54_b.png]]

Characteristic equation: $1 + \frac{1}{s^2 + 8s + 3} = 0 \implies f(s) = s^2 + 8s + 4 = 0$, $f'(s) = 2s + 8$. Using $s_{i+1} = s_i - \frac{f(s_i)}{f'(s_i)}$ from $s_0 = 0$:
- **Iter 1:** $f(0) = 4$, $f'(0) = 8 \implies s_1 = 0 - \frac{4}{8} = -0.50000$
- **Iter 2:** $f(-0.5) = 0.25$, $f'(-0.5) = 7 \implies s_2 = -0.5 - \frac{0.25}{7} = -0.53571$
- **Iter 3:** $f(-0.53571) = 0.001276$, $f'(-0.53571) = 6.92857 \implies s_3 = -0.53571 - \frac{0.001276}{6.92857} = \mathbf{-0.53590}$.
- By symmetry/factoring, the second root is $s = \mathbf{-7.46410}$.
- **Stability:** Both roots are negative real ($\text{Re}(s) < 0$), so the system is **stable**.

#### 52. **(p. 54, Q. 2(a) — 2002 Semester Exam (EEE251C, 2000 Series))** What is an iterative method? Describe the procedure of Newton-Raphson method to find the roots of a polynomial.

- **Iterative Method:** → *See Q.18.*
- **NR for Polynomials:** Given $P_n(x)$, compute $P_n(x_i)$ and $P'_n(x_i)$ (efficiently via Horner's/synthetic division), update $x_{i+1} = x_i - \frac{P_n(x_i)}{P'_n(x_i)}$ until $|x_{i+1} - x_i| < \epsilon$, then deflate $P_n(x)$ by $(x - x_r)$ to find remaining roots.

#### 53. **(p. 54, Q. 4(a) — 2002 Semester Exam (EEE251C, 2000 Series))** Compare the rate of convergence and computational effort required in the following methods.
(i) Bisection, (ii) False position, (iii) Secant and (iv) Newton-Raphson

→ *Exact duplicate of Q.28 above — see answer to Q.28.*

#### 54. **(p. 56, (b) — 2001 Regular Exam (EEE-251C))** Find the root of the following transcendental equation using Newton-Raphson method.
$$x^2 + 4\cos x = 1$$

Let $f(x) = x^2 + 4\cos x - 1$, $f'(x) = 2x - 4\sin x$.
- **Important check:** At $x = 0$, $f(0) = 3 > 0$; the minimum of $f(x)$ occurs at $2x - 4\sin x = 0 \implies x \approx \pm 1.8955$, where $f_{\min} = 1.8955^2 + 4\cos(1.8955) - 1 \approx +1.316 > 0$.
- Because $f(x) > 0$ for all real $x$, this equation has **no real roots** (NR diverges/oscillates; likely a sign typo in the original exam for $x^2 - 4\cos x = 1$ or $x^2 + 4\cos x = 5$).

#### 55. **(p. 56, (b) — 2001 Regular Exam (EEE-251C))** Write a computer program to solve the following equation using secant method.
$$\cos x = 3x - 1$$

→ *Very similar to Q.46 above — replace `f(x)` with `math.cos(x) - 3*x + 1` (converges to $x \approx 0.607102$).*

#### 56. **(p. 57, (b) — 2001 Regular Exam (EEE-251C))** Write a computer program to solve the following equation using Newton's method
$$e^{-x} - x = 0$$

```python
import math
x = 0.5
for _ in range(20):
    fx = math.exp(-x) - x
    dfx = -math.exp(-x) - 1
    x_new = x - fx / dfx
    if abs(x_new - x) < 1e-6:
        break
    x = x_new
print(f"Root = {x_new:.6f}")  # 0.567143
```

#### 57. **(p. 57, Q. 4(a) — 2001 Regular Exam (EEE-251C))** Compare the rate of convergence and computational effort required in the following methods.
i. Bisection
ii. False-Position
iii. Secant and
iv. Newton-Raphson.

→ *Exact duplicate of Q.28 above — see answer to Q.28.*

#### 58. **(p. 59, (b) — 2000 Regular Exam (EEE-251C, 98 Series))** Find a real root of the equation $\cos x = 3x - 1$
Correct to $4$ decimal places using secant method

Let $f(x) = \cos x - 3x + 1 = 0$. Start $x_0 = 0$ ($f(0)=2$), $x_1 = 1$ ($f(1)=-1.459698$), using $x_{i+1} = x_i - \frac{f(x_i)(x_{i-1} - x_i)}{f(x_{i-1}) - f(x_i)}$:
- **Iter 1:** $x_2 = 1 - \frac{-1.459698(0 - 1)}{2 - (-1.459698)} = \mathbf{0.578085}$, $f(x_2) = +0.103255$
- **Iter 2:** $x_3 = 0.578085 - \frac{0.103255(1 - 0.578085)}{-1.459698 - 0.103255} = \mathbf{0.605959}$, $f(x_3) = +0.004081$
- **Iter 3:** $x_4 = 0.605959 - \frac{0.004081(0.578085 - 0.605959)}{0.103255 - 0.004081} = \mathbf{0.607106}$, $f(x_4) = -0.000014$
- **Iter 4:** $x_5 = 0.607106 - \frac{-0.000014(0.605959 - 0.607106)}{0.004081 - (-0.000014)} = \mathbf{0.607102} \approx \mathbf{0.6071}$.

#### 59. **(p. 59, Q. 2(a) — 2000 Regular Exam (EEE-251C, 98 Series))** Find the root of the following transcendental equation using Newton-Raphson method
$$2x^2 + 3\sin x = 0$$

Trivial root: $x = 0$. For the non-zero root, $f(x) = 2x^2 + 3\sin x$, $f'(x) = 4x + 3\cos x$. Using $x_{i+1} = x_i - \frac{f(x_i)}{f'(x_i)}$ from $x_0 = -1$:
- **Iter 1:** $f(-1) = -0.52441$, $f'(-1) = -2.37909 \implies x_1 = -1 - \frac{-0.52441}{-2.37909} = \mathbf{-1.22043}$
- **Iter 2:** $f(-1.22043) = +0.16114$, $f'(-1.22043) = -3.85196 \implies x_2 = -1.22043 - \frac{0.16114}{-3.85196} = \mathbf{-1.17859}$
- **Iter 3:** $f(-1.17859) = +0.00595$, $f'(-1.17859) = -3.56769 \implies x_3 = -1.17859 - \frac{0.00595}{-3.56769} = \mathbf{-1.17692}$ (Converged).

#### 60. **(p. 60, (b) — 1999 Semester Exam (EEE-251C, 97 Series))** Find the root which lies between $1.4$ and $1.5$ of the following polynomial using Newton-Raphson method.
$$x^6 - x^4 - x^3 - 1 = 0$$

$f(x) = x^6 - x^4 - x^3 - 1$, $f'(x) = 6x^5 - 4x^3 - 3x^2$. Using $x_{i+1} = x_i - \frac{f(x_i)}{f'(x_i)}$ from $x_0 = 1.45$:
- **Iter 1:** $f(1.45) = 0.824983$, $f'(1.45) = 19.9564 \implies x_1 = 1.45 - \frac{0.824983}{19.9564} = \mathbf{1.408661}$
- **Iter 2:** $f(1.408661) = 0.080584$, $f'(1.408661) = 16.1461 \implies x_2 = 1.408661 - \frac{0.080584}{16.1461} = \mathbf{1.403670}$
- **Iter 3:** $f(1.403670) = 0.001063$, $f'(1.403670) = 15.7212 \implies x_3 = 1.403670 - \frac{0.001063}{15.7212} = \mathbf{1.403602}$ (Converged).

#### 61. **(p. 60, (c) — 1999 Semester Exam (EEE-251C, 97 Series))** Write a computer program to determine the roots of the equation $x^3 - x - 4 = 0$, correct to four decimal places using secant method

→ *Very similar to Q.46 above — replace `f(x)` with `x**3 - x - 4` and initial guesses `x0 = 1.0, x1 = 2.0` (converges to $x \approx 1.7963$).*

#### 62. **(p. 62, (c) — 1998 Semester Exam (EEE 251C, 96... Series))** Find the real root of the following transcendental equation using Newton-Raphson method, correct to four decimal places.
$$x^2 + 4\sin x = 0$$

Trivial root $x = 0$. For the non-zero root, $f(x) = x^2 + 4\sin x$, $f'(x) = 2x + 4\cos x$. Using $x_{i+1} = x_i - \frac{f(x_i)}{f'(x_i)}$ from $x_0 = -1.5$:
- **Iter 1:** $f(-1.5) = -1.73998$, $f'(-1.5) = -2.71705 \implies x_1 = -1.5 - \frac{-1.73998}{-2.71705} = \mathbf{-2.140393}$
- **Iter 2:** $f(-2.140393) = +1.21281$, $f'(-2.140393) = -6.43795 \implies x_2 = -2.140393 - \frac{1.21281}{-6.43795} = \mathbf{-1.952009}$
- **Iter 3:** $f(-1.952009) = +0.09748$, $f'(-1.952009) = -5.39220 \implies x_3 = -1.952009 - \frac{0.09748}{-5.39220} = \mathbf{-1.933931}$
- **Iter 4:** $f(-1.933931) = +0.000935$, $f'(-1.933931) = -5.28868 \implies x_4 = -1.933931 - \frac{0.000935}{-5.28868} = \mathbf{-1.933754} \approx \mathbf{-1.9338}$.

#### 63. **(p. 62, Q. 2(a) — 1998 Semester Exam (EEE 251C, 96... Series))** Derive Newton-Raphson formula for single equation

→ *Exact duplicate of Q.25 above — see answer to Q.25.*

#### 64. **(p. 67, 1. — Class test #1, EEE' 20 (A) (12/05/2024))** You are designing a spherical tank to hold water for a small village in a developing country. The volume of liquid it can hold can be computed as
$$V = \pi h^2\left(\frac{3R - h}{3}\right)$$
where $V =$ volume $[\text{m}^3]$, $h =$ depth of water in tank $[\text{m}]$, and $R =$ the tank radius $[\text{m}]$.
(a) If $R = 3\text{ m}$, to what depth must the tank be filled so that it holds $30\text{ m}^3$? Use three iterations of the Newton-Raphson method to determine your answer. Determine the approximate relative error after each iteration.
(b) Determine the approximate number of iterations if the problem above is to be sloved by bisection method, when the boundary is required to be narrowed from $5$ to $0.001$.

- **(a)** $f(h) = \pi h^2(3 - h/3) - 30$, $f'(h) = \pi h(6 - h)$. Using $h_{i+1} = h_i - \frac{f(h_i)}{f'(h_i)}$ from $h_0 = 3\text{ m}$:
  - **Iter 1:** $f(3) = 26.5487$, $f'(3) = 28.2743 \implies h_1 = 3 - \frac{26.5487}{28.2743} = \mathbf{2.06103\text{ m}}$, $|\epsilon_a| = \left|\frac{2.06103 - 3}{2.06103}\right|\times 100\% = \mathbf{45.558\%}$
  - **Iter 2:** $f(2.06103) = 0.86692$, $f'(2.06103) = 25.5045 \implies h_2 = 2.06103 - \frac{0.86692}{25.5045} = \mathbf{2.02704\text{ m}}$, $|\epsilon_a| = \left|\frac{2.02704 - 2.06103}{2.02704}\right|\times 100\% = \mathbf{1.677\%}$
  - **Iter 3:** $f(2.02704) = 0.003449$, $f'(2.02704) = 25.3004 \implies h_3 = 2.02704 - \frac{0.003449}{25.3004} = \mathbf{2.02691\text{ m}}$, $|\epsilon_a| = \left|\frac{2.02691 - 2.02704}{2.02691}\right|\times 100\% = \mathbf{0.0067\%}$.
- **(b)** $n \ge \frac{\ln(5 / 0.001)}{\ln 2} = \frac{\ln(5000)}{\ln 2} \approx 12.29 \implies \mathbf{13\text{ iterations}}$.

#### 65. **(p. 67, 2. — Class test #1, EEE' 20 (A) (12/05/2024))** Comment under which conditions the Newton-Raphson may fail. How the Secant method is advantageous over Newton-Raphson method?

- **NR Failure Conditions:** → *See Q.31 & Q.41.*
- **Secant Advantage:** Does **not require computing the analytical derivative $f'(x)$**, making it usable when $f'(x)$ is unavailable or expensive to evaluate, while still achieving superlinear convergence ($p \approx 1.618$) with only $1$ function evaluation per iteration.

#### 66. **(p. 70, 2. — Class test #1, EEE' 21 (A) (22/04/2025))** A series DC circuit consists of a DC source having source voltage $V_S$, a diode, and a resistor $R$. As the diode current (found from the Shockley's equation) is equal to the current through the resistor, the following equation is satisfied,
$$f(V_D) = I_s\left(e^{\frac{V_D}{n V_T}} - 1\right) - \frac{V_S - V_D}{R} = 0$$
Now, solve for the diode voltage $V_D$ using two iterations of Newton-Raphson method.
Given, $I_s = 10^{-12}\text{ A},\ V_T = 25\text{ mV},\ n = 1,\ V_S = 5\text{ V},\ R = 5000\ \Omega$.
*(Exact duplicate also on: p. 70, 2. [copy 2] (Class test #1, EEE' 21 (A) (22/04/2025) [duplicate copy on p. 70]))*

$f'(V_D) = \frac{I_s}{nV_T}e^{V_D/(nV_T)} + \frac{1}{R}$. Using $V_{D,i+1} = V_{D,i} - \frac{f(V_{D,i})}{f'(V_{D,i})}$ from $V_{D,0} = 0.6\text{ V}$:
- **Iter 1:** $f(0.6) = 10^{-12}(e^{0.6/0.025}-1) - \frac{5-0.6}{5000} = 0.02561\text{ A}$, $f'(0.6) = \frac{10^{-12}}{0.025}e^{24} + \frac{1}{5000} = 1.0598\text{ S}$
  $$\implies V_{D,1} = 0.6 - \frac{0.02561}{1.0598} = \mathbf{0.57584\text{ V}}$$
- **Iter 2:** $f(0.57584) = 0.00919\text{ A}$, $f'(0.57584) = 0.4034\text{ S}$
  $$\implies V_{D,2} = 0.57584 - \frac{0.00919}{0.4034} = \mathbf{0.55304\text{ V}}\quad (\text{converges to } \approx 0.5153\text{ V}).$$

#### 67. **(p. 70, 2. — Class Test (Blue Sheet, EEE 3109))** Graphically illustrate the limitations of Newton Raphson method

→ *Very similar to Q.41 above — see Q.41 (inflection point, local extremum $f' \approx 0$, and oscillation/cycling).*

#### 68. **(p. 70, 3. — Class Test (Blue Sheet, EEE 3109))** (a) Apply the Newton-Raphson method to the function $f(x) = \tanh(x^2 - 9)$ to evaluate its known real root at $x = 3$. Use an initial guess of $x_0 = 3.2$ and take a minimum of four iterations..
(b) Did the method exhibit convergence onto its real root?

- **(a)** $f'(x) = 2x\,\text{sech}^2(x^2 - 9)$:
  - **Iter 1:** $x_1 = 3.2 - \frac{0.84546}{1.82531} = \mathbf{2.7368}$
  - **Iter 2:** $x_2 = 2.7368 - \frac{-0.90691}{0.97164} = \mathbf{3.6702}$
  - **Iter 3:** $x_3 = 3.6702 - \frac{0.99974}{0.003844} = \mathbf{-256.41}$
  - **Iter 4:** $\cosh((-256.41)^2 - 9)$ **overflows** ($f' \to 0$).
- **(b)** **No**—the method **diverges violently** because $\tanh(x^2-9)$ flattens out ($f'(x) \to 0$) away from $x = 3$, causing tangent lines to shoot exponentially further away.

---

### **Multiple Roots & Systems of Non-Linear Equations**

> [!abstract]- Core Concepts: Multiple Roots & Nonlinear Systems
> - **Multiple Roots:** $f(x_r) = f'(x_r) = 0$ (function is tangent to $x$-axis for even multiplicity). Standard NR drops to **linear** convergence; Modified NR restores quadratic convergence: $x_{i+1} = x_i - \frac{f(x_i)f'(x_i)}{[f'(x_i)]^2 - f(x_i)f''(x_i)}$.
> - **Multivariable Newton-Raphson:** For $\mathbf{F}(\mathbf{x}) = \mathbf{0}$, solve the linear system at each step:
>   $$\mathbf{J}(\mathbf{x}_k)\,\Delta\mathbf{x}_k = -\mathbf{F}(\mathbf{x}_k), \qquad \mathbf{x}_{k+1} = \mathbf{x}_k + \Delta\mathbf{x}_k$$
>   where $J_{ij} = \frac{\partial F_i}{\partial x_j}$ is the **Jacobian matrix**.

#### 69. **(p. 11, (b) — Topic 3: Open Methods (Series 21))** In a simple series circuit containing a DC voltage source $V_S$, a resistor $R$ and a diode with non-linear I-V characteristics, two modeling equations are found.
One is the Shockley's equation for diode current-
$$I = I_s\left(e^{\frac{V_D}{n V_T}} - 1\right)$$
Here, $I_s$ is the reverse saturation current of the diode, $V_D$ is the voltage across the diode, $V_T$ is the thermal voltage.
Another equation is the KVL for the circuit -
$$V_s = I R + V_D$$
Now develop a framework for solving this system of two equation using Newton-Rapson method.

Define $\mathbf{F}(V_D, I) = \begin{bmatrix} f_1(V_D, I) \\ f_2(V_D, I) \end{bmatrix} = \begin{bmatrix} I - I_s(e^{V_D/(nV_T)} - 1) \\ V_S - IR - V_D \end{bmatrix} = \mathbf{0}$.
Jacobian matrix:
$$\mathbf{J} = \begin{bmatrix} -\frac{I_s}{nV_T}e^{V_D/(nV_T)} & 1 \\ -1 & -R \end{bmatrix}$$
At each iteration $k$, solve $\mathbf{J}\begin{bmatrix}\Delta V_D \\ \Delta I\end{bmatrix} = -\begin{bmatrix} f_1 \\ f_2 \end{bmatrix}$ and update $V_D^{(k+1)} = V_D^{(k)} + \Delta V_D$, $I^{(k+1)} = I^{(k)} + \Delta I$.

#### 70. **(p. 11, (c) — Topic 3: Open Methods (Series 21))** Solve the system of two equations for $I$ and $V_D$ in Q.1(b) according to the developed frame-work of Newton-Raphson method. Show two iteration with a logically small step size. The parameters are given as - $V_S = 10\text{ V}$, $R = 1\text{ k}\Omega$, $I_S = 20\text{ nA}$, $n = 1$, and $V_T = 26\text{ mV}$. Use $V_D = 0.7\text{ V}$ and $I = 9.3\text{ mA}$ as the initial guess.

Using the framework from Q.69 with $V_D^{(0)} = 0.7\text{ V}$, $I^{(0)} = 9.3\text{ mA}$, $R = 1000\ \Omega$, $nV_T = 0.026\text{ V}$:
- **Iter 1:** $f_1 = -9.8531\times 10^3$, $f_2 = 0$, $\mathbf{J} = \begin{bmatrix} -3.7897\times 10^5 & 1 \\ -1 & -1000 \end{bmatrix}$. Solving $\mathbf{J}\Delta\mathbf{x} = -\mathbf{F}$ gives $\Delta V_D = -0.02600\text{ V}$, $\Delta I = +0.02600\text{ mA}$:
  $$\implies V_D^{(1)} = 0.7 - 0.0260 = \mathbf{0.6740\text{ V}}, \qquad I^{(1)} = 9.3 + 0.0260 = \mathbf{9.326\text{ mA}}$$
- **Iter 2:** $f_1 = -3.6248\times 10^3$, $f_2 = 0$, $\mathbf{J} = \begin{bmatrix} -1.3941\times 10^5 & 1 \\ -1 & -1000 \end{bmatrix} \implies \Delta V_D = -0.02600\text{ V}$, $\Delta I = +0.02600\text{ mA}$:
  $$\implies V_D^{(2)} = 0.6740 - 0.0260 = \mathbf{0.6480\text{ V}}, \qquad I^{(2)} = 9.326 + 0.0260 = \mathbf{9.352\text{ mA}}\quad (\text{converges to } V_D \approx 0.340\text{ V}, I \approx 9.66\text{ mA}).$$

#### 71. **(p. 12, (b) [2nd] — Topic 3: Open Methods (Series 19))** Solve the following systems of nonlinear equations using Newton-Raphson (NR) iterative method, with initial estimate $(0, 1, 1)$. Perform 3 iterations.
$$xy - \cos x + z^2 = 3.6$$
$$x^2 - 2y^2 + z = 2.8$$
$$3x + y \sin z = 2.8$$

$\mathbf{J}(x,y,z) = \begin{bmatrix} y+\sin x & x & 2z \\ 2x & -4y & 1 \\ 3 & \sin z & y\cos z \end{bmatrix}$. Solving $\mathbf{J}\Delta\mathbf{x} = -\mathbf{F}$ and updating $\mathbf{x}_{k+1} = \mathbf{x}_k + \Delta\mathbf{x}$ from $(0, 1, 1)$:
- **Iter 1:** $\mathbf{F} = [-3.6, -3.8, -1.95853]^T$, $\Delta\mathbf{x} = [0.53596, -0.56700, 1.53202]^T$
  $$\implies (x, y, z)_1 = \mathbf{(0.53596,\ 0.43300,\ 2.53202)}$$
- **Iter 2:** $\mathbf{F} = [2.18342, -0.35571, -0.94421]^T$, $\Delta\mathbf{x} = [0.31319, -0.27724, -0.46018]^T$
  $$\implies (x, y, z)_2 = \mathbf{(0.84915,\ 0.15577,\ 2.07184)}$$
- **Iter 3:** $\mathbf{F} = [0.16416, -0.05563, -0.11593]^T$, $\Delta\mathbf{x} = [0.04676, -0.03148, -0.04340]^T$
  $$\implies (x, y, z)_3 = \mathbf{(0.89591,\ 0.12429,\ 2.02844)}.$$

#### 72. **(p. 12, (c) [3rd] — Topic 3: Open Methods (Series 21))** Use the multiple-equation Newton-Raphson method to determine roots of the following system of nonlinear equations.
$$u(x, y) = x^2 + xy - 10 = 0$$
$$v(x, y) = y + 3xy^2 - 57 = 0$$
Note that, a correct pair of roots is $x = 2$ and $y = 3$. Initiate the computation with guesses of $x = 1.5$ and $y = 3.5$. Perform only one iteration.

At $(1.5, 3.5)$: $u = -2.5$, $v = 1.625$.
$\mathbf{J} = \begin{bmatrix} 2x+y & x \\ 3y^2 & 1+6xy \end{bmatrix} = \begin{bmatrix} 6.5 & 1.5 \\ 36.75 & 32.5 \end{bmatrix}$.
Solving $\mathbf{J}\begin{bmatrix}\Delta x \\ \Delta y\end{bmatrix} = \begin{bmatrix} 2.5 \\ -1.625 \end{bmatrix}$ gives $\Delta x = 0.53603, \Delta y = -0.65612$:
- **Iter 1:** $x_1 = \mathbf{2.03603}$, $y_1 = \mathbf{2.84388}$.

#### 73. **(p. 29, (b) — 2022 Odd Semester (EEE 3109))** Solve the following systems of nonlinear equations using Newton-Raphson (NR) iterative method, with initial estimate $(0, 1, 1)$. Perform $3$ iterations.
$$xy - \cos x + z^2 = 3.6$$
$$x^2 - 2y^2 + z = 2.8$$
$$3x + y\sin z = 2.8$$

→ *Exact duplicate of Q.71 above — see answer to Q.71.*

#### 74. **(p. 30, Q. 2(a) — 2020 Odd Semester (EEE 3109))** Discuss at least three difficulties for many numerical methods to find a root of a nonlinear function which contains multiple roots.
Hint: A multiple root corresponds to a point where a function is tangent to the x-axis.
*(Exact duplicate also on: p. 12, Q.2 (a) (Topic 3: Open Methods (Series 17)))*

1. **No sign change (even multiplicity):** Functions like $(x-2)^2$ do not cross the $x$-axis, so **bracketing methods fail** completely.
2. **Division by zero in NR/Secant:** Both $f(x_r) = 0$ and $f'(x_r) = 0$, causing $f(x)/f'(x)$ to approach $0/0$ and degrading NR from quadratic to **linear** convergence.
3. **Round-off sensitivity:** Near a flat tangent root, $f(x)$ stays near zero over a wide interval, amplifying floating-point round-off errors and reducing achievable accuracy.

#### 75. **(p. 40, (b) — Semester Exam (EEE 3109, Pre-2016))** Starting with the initial values $x_1 = 0.5$ and $x_2 = -1$, solve the following system of equations using Newton-Raphson method. Fill the following table for two iterations:
$$x_1^2 + x_2^2 = 4$$
$$e^{x_1} + x_2 = 1$$

| Iteration | $\Delta C$ | $J$ | $\Delta x$ | $x$ |
| --- | --- | --- | --- | --- |
| 01 | $[2.75,\ 0.3513]^T$ | $\begin{bmatrix} 1 & -2 \\ 1.6487 & 1 \end{bmatrix}$ | $[0.8034,\ -0.9733]^T$ | $[1.3034,\ -1.9733]^T$ |
| 02 | $[-1.5928,\ -0.7085]^T$ | $\begin{bmatrix} 2.6068 & -3.9466 \\ 3.6818 & 1 \end{bmatrix}$ | $[-0.2561,\ 0.2344]^T$ | $[1.0473,\ -1.7389]^T$ |

#### 76. **(p. 42, (b) — 2008 Semester Exam (EEE 251))** Determine the roots of the simultaneous nonlinear equations
$$y = x^2 + 1$$
$$y = 3\cos x$$

Eliminating $y$: $f(x) = x^2 + 1 - 3\cos x = 0$, $f'(x) = 2x + 3\sin x$. Applying Newton-Raphson $x_{i+1} = x_i - \frac{f(x_i)}{f'(x_i)}$ from $x_0 = 1$:
- **Iter 1:** $f(1) = 0.37909$, $f'(1) = 4.52441 \implies x_1 = 1 - \frac{0.37909}{4.52441} = 0.91621$
- **Iter 2:** $f(0.91621) = 0.01295$, $f'(0.91621) = 4.21233 \implies x_2 = 0.91621 - \frac{0.01295}{4.21233} = 0.91314$
- **Iter 3:** $f(0.91314) = 0.000018$, $f'(0.91314) = 4.20055 \implies x_3 = \mathbf{0.91313}$.
- By symmetry ($f(-x) = f(x)$), the roots are $x = \mathbf{\pm 0.91313}$, $y = x^2 + 1 = \mathbf{1.83381}$.

#### 77. **(p. 46, Q. 7(a) — 2007 Regular Exam (EEE-251))** Write a computer program to solve the following nonlinear set of equations using Gauss-Seidal method.
$$2x_1 + x_1 x_2 - 1 = 0\quad\text{and}\quad 2x_2 - x_1 x_2 + 1 = 0$$
Initial values are: $x_1 = 0$ and $x_2 = 0$

```python
x1, x2 = 0.0, 0.0
for k in range(1, 50):
    x1 = (1 - x1 * x2) / 2.0
    x2 = (x1 * x2 - 1) / 2.0
print(f"x1 = {x1:.4f}, x2 = {x2:.4f}")  # Converges to x1=1, x2=-1 (or ~0.99,-0.99)
```

#### 78. **(p. 47, (b) — 2006 Semester Exam (EEE 251))** Solve the following equations using Gauss-Seidal method. Consider $x_0 = 1$ and $y_0 = 1$.
$$y = \sin(x + y),\quad x = \cos(y - x).$$

Using $y_{k+1} = \sin(x_k + y_k)$ and $x_{k+1} = \cos(y_{k+1} - x_k)$ from $x_0 = 1, y_0 = 1$:
- **Iter 1:** $y_1 = \sin(1 + 1) = 0.90930$, $x_1 = \cos(0.90930 - 1) = 0.99589$
- **Iter 2:** $y_2 = \sin(0.99589 + 0.90930) = 0.94461$, $x_2 = \cos(0.94461 - 0.99589) = 0.99869$
- **Iter 3:** $y_3 = \sin(0.99869 + 0.94461) = 0.93142$, $x_3 = \cos(0.93142 - 0.99869) = 0.99774$
- **Iter 4:** $y_4 = \sin(0.99774 + 0.93142) = 0.93647$, $x_4 = \cos(0.93647 - 0.99774) = 0.99812$
- **Iter 5:** $y_5 = \sin(0.99812 + 0.93647) = \mathbf{0.93455}$, $x_5 = \cos(0.93455 - 0.99812) = \mathbf{0.99798}$ (converges to $(0.9980, 0.9351)$).

#### 79. **(p. 47, Q. 6(a) — 2006 Semester Exam (EEE 251))** Write a computer program to solve the following equations using Newton-Raphson method.
$$x^2 + y^2 = 4,\quad xy = 1.$$

```python
import numpy as np
x, y = 2.0, 0.0
for _ in range(10):
    F = np.array([x**2 + y**2 - 4, x*y - 1])
    J = np.array([[2*x, 2*y], [y, x]])
    dx, dy = np.linalg.solve(J, -F)
    x += dx; y += dy
print(f"x = {x:.5f}, y = {y:.5f}")  # 1.93185, 0.51764
```

#### 80. **(p. 50, Q. 7(a) — 2005 Regular Exam (EEE-251C))** Solve the following system of equations by any iterative method.
$$x^2 + y^2 = 1.12$$
$$xy = 0.23$$

Using Newton-Raphson with $\mathbf{F} = \begin{bmatrix} x^2+y^2-1.12 \\ xy-0.23 \end{bmatrix}$ and $\mathbf{J} = \begin{bmatrix} 2x & 2y \\ y & x \end{bmatrix}$ from $(x_0, y_0) = (1, 0.2)$:
- **Iter 1:** $\mathbf{F} = [-0.08, -0.03]^T$, $\mathbf{J} = \begin{bmatrix} 2 & 0.4 \\ 0.2 & 1 \end{bmatrix} \implies \Delta x = 0.03542,\ \Delta y = 0.02292 \implies (x_1, y_1) = (1.03542,\ 0.22292)$
- **Iter 2:** $\mathbf{F} = [0.00178, 0.00081]^T$, $\mathbf{J} = \begin{bmatrix} 2.07083 & 0.44583 \\ 0.22292 & 1.03542 \end{bmatrix} \implies \Delta x = -0.00072,\ \Delta y = -0.00063 \implies (x_2, y_2) = \mathbf{(1.03469,\ 0.22229)}$.
- By symmetry, all four solutions are $(\pm 1.0347, \pm 0.2223)$ and $(\pm 0.2223, \pm 1.0347)$.

#### 81. **(p. 55, (b) — 2002 Semester Exam (EEE251C, 2000 Series))** Solve the simultaneous non-linear equations
$$x^2 + y^2 = 4$$
$$xy = 1$$
Using Newton-Raphson method with initial values $x_0 = 2,\ y_0 = 0$.

$\mathbf{F} = \begin{bmatrix} x^2+y^2-4 \\ xy-1 \end{bmatrix}$, $\mathbf{J} = \begin{bmatrix} 2x & 2y \\ y & x \end{bmatrix}$, solving $\mathbf{J}\Delta\mathbf{x} = -\mathbf{F}$:
- **Iter 1:** $\mathbf{J}(2,0) = \begin{bmatrix} 4 & 0 \\ 0 & 2 \end{bmatrix}$, $-\mathbf{F} = \begin{bmatrix} 0 \\ 1 \end{bmatrix} \implies \Delta x = 0,\ \Delta y = 0.5 \implies (x_1, y_1) = \mathbf{(2.00000,\ 0.50000)}$
- **Iter 2:** $\mathbf{J} = \begin{bmatrix} 4 & 1 \\ 0.5 & 2 \end{bmatrix}$, $-\mathbf{F} = \begin{bmatrix} -0.25 \\ 0 \end{bmatrix} \implies \Delta x = -0.06667,\ \Delta y = 0.01667 \implies (x_2, y_2) = \mathbf{(1.93333,\ 0.51667)}$
- **Iter 3:** $\mathbf{J} = \begin{bmatrix} 3.86667 & 1.03333 \\ 0.51667 & 1.93333 \end{bmatrix}$, $-\mathbf{F} = \begin{bmatrix} -0.00472 \\ 0.00111 \end{bmatrix} \implies \Delta x = -0.00148,\ \Delta y = 0.00097 \implies (x_3, y_3) = \mathbf{(1.93185,\ 0.51764)}$ (Converged).

#### 82. **(p. 56, Q. 2(a) — 2001 Regular Exam (EEE-251C))** The system of equations
$$y\cos(xy) + 1 = 0$$
$$\sin(xy) + x - y = 0$$
Has one solution close to $x = 1,\ y = 2$. Calculate this solution correct to $2$ decimal places.
Use Gauss's method.

Using Newton-Raphson with $\mathbf{F} = \begin{bmatrix} y\cos(xy)+1 \\ \sin(xy)+x-y \end{bmatrix}$ and $\mathbf{J} = \begin{bmatrix} -y^2\sin(xy) & \cos(xy)-xy\sin(xy) \\ y\cos(xy)+1 & x\cos(xy)-1 \end{bmatrix}$ from $(1, 2)$:
- **Iter 1:** $\mathbf{F} = [0.16771, -0.09070]^T$, $\Delta\mathbf{x} = [0.07966, -0.05461]^T \implies (x_1, y_1) = (1.07966,\ 1.94539)$
- **Iter 2:** $\mathbf{F} = [0.01727, -0.00270]^T$, $\Delta\mathbf{x} = [0.00647, -0.00167]^T \implies (x_2, y_2) = \mathbf{(1.08614,\ 1.94371)}$
- **Iter 3:** $\mathbf{F} = [0.00009, -0.00004]^T \implies (x_3, y_3) = \mathbf{(1.08619,\ 1.94369)} \approx \mathbf{(1.09,\ 1.94)}$ (to 2 decimal places).

#### 83. **(p. 57, (b) — 2001 Regular Exam (EEE-251C))** Solve the simultaneous nonlinear equations:
$$x^2 + y^2 = 4$$
$$xy = 1$$
Using Newton-Raphson method. Use the starting values $X_0 = 2,\ Y_0 = 0$.

→ *Exact duplicate of Q.81 above — see answer to Q.81.*

#### 84. **(p. 57, Q. 3(a) — 2001 Regular Exam (EEE-251C))** Solve the following equations using Gauss-Seidal method. Show the result after $5^{\text{th}}$ iteration
$$2x_1 + x_1 x_2 - 1 = 0$$
$$2x_2 - x_1 x_2 + 1 = 0$$
Consider $X_1(1) = 0;\ X_2(1) = 0$

Update formulas: $x_1^{(k+1)} = \frac{1 - x_1^{(k)} x_2^{(k)}}{2}$, $x_2^{(k+1)} = \frac{x_1^{(k+1)} x_2^{(k)} - 1}{2}$ from $(0, 0)$:
- **Iter 1:** $x_1 = \frac{1 - 0}{2} = 0.50000$, $x_2 = \frac{0 - 1}{2} = -0.50000$
- **Iter 2:** $x_1 = \frac{1 - (0.5)(-0.5)}{2} = 0.62500$, $x_2 = \frac{(0.625)(-0.5) - 1}{2} = -0.65625$
- **Iter 3:** $x_1 = \frac{1 - (0.625)(-0.65625)}{2} = 0.70508$, $x_2 = \frac{(0.70508)(-0.65625) - 1}{2} = -0.73135$
- **Iter 4:** $x_1 = \frac{1 - (0.70508)(-0.73135)}{2} = 0.75783$, $x_2 = \frac{(0.75783)(-0.73135) - 1}{2} = -0.77712$
- **Iter 5:** $x_1 = \frac{1 - (0.75783)(-0.77712)}{2} = \mathbf{0.79446}$, $x_2 = \frac{(0.79446)(-0.77712) - 1}{2} = \mathbf{-0.80870}$.

#### 85. **(p. 60, Q. 2(a) — 1999 Semester Exam (EEE-251C, 97 Series))** Solve the following equations using Gauss-Seidal method.
$$2x_1 + x_1 x_2 - 1 = 0$$
$$2x_2 - x_1 x_2 + 1 = 0$$

→ *Exact duplicate of Q.84 above — see answer to Q.84.*

#### 86. **(p. 62, (b) — 1998 Semester Exam (EEE 251C, 96... Series))** Write a computer program to find the real roots of the equations $x^2 - y^2 = 4$ and $x^2 + y^2 = 16$, using Newton-Raphson method

→ *Very similar to Q.79 above — replace `F` with `[x**2 - y**2 - 4, x**2 + y**2 - 16]` and `J` with `[[2*x, -2*y], [2*x, 2*y]]` (converges to $x = \pm\sqrt{10} \approx \pm 3.1623$, $y = \pm\sqrt{6} \approx \pm 2.4495$).*

#### 87. **(p. 70, 1. — Class test #1, EEE' 21 (A) (22/04/2025))** Outline the steps to solve system of nonlinear equations using Newton-Raphson method.
*(Exact duplicate also on: p. 70, 1. [copy 2] (Class test #1, EEE' 21 (A) (22/04/2025) [duplicate copy on p. 70]))*

1. Write the system as $\mathbf{F}(\mathbf{x}) = \mathbf{0}$ and choose initial guess $\mathbf{x}_0$.
2. Compute the Jacobian matrix $\mathbf{J}(\mathbf{x}_k) = \left[\frac{\partial F_i}{\partial x_j}\right]$ and residual $-\mathbf{F}(\mathbf{x}_k)$.
3. Solve the linear system $\mathbf{J}(\mathbf{x}_k)\Delta\mathbf{x}_k = -\mathbf{F}(\mathbf{x}_k)$ (e.g., via Gauss elimination).
4. Update $\mathbf{x}_{k+1} = \mathbf{x}_k + \Delta\mathbf{x}_k$.
5. Repeat steps 2–4 until $\|\Delta\mathbf{x}_k\| < \epsilon$.

---

### **Roots of Polynomials (Muller's & Bairstow's Method)**

> [!abstract]- Core Concepts: Roots of Polynomials
> - **Bairstow's Method:** Divides polynomial $P_n(x) = \sum_{i=0}^n a_i x^i$ by a quadratic factor $(x^2 - rx - s)$ using synthetic division:
>   $$b_n = a_n, \quad b_{n-1} = a_{n-1} + r b_n, \quad b_i = a_i + r b_{i+1} + s b_{i+2}$$
>   $$c_n = b_n, \quad c_{n-1} = b_{n-1} + r c_n, \quad c_i = b_i + r c_{i+1} + s c_{i+2}$$
> - **Updates $(\Delta r, \Delta s)$:** Solve $c_2 \Delta r + c_3 \Delta s = -b_1$ and $c_1 \Delta r + c_2 \Delta s = -b_0$.
> - **Roots of Quadratic Factor:** $x = \frac{r \pm \sqrt{r^2 + 4s}}{2}$.

#### 88. **(p. 49, (c) — 2005 Regular Exam (EEE-251C))** How will you calculate $b_i$'s and $c_i$'s for Bairstow's method to find a quadratic factor from a polynomial equation, (where $b_i$'s and $c_i$'s indicate their usual meanings). Extract a quadratic factor from-
$$x^4 + x^3 + 2x^2 + x + 1 = 0$$

- **Recurrence for $b_i$ and $c_i$:**
  - $b_n = a_n$, $b_{n-1} = a_{n-1} + r b_n$, $b_i = a_i + r b_{i+1} + s b_{i+2}$ for $i = n-2, \dots, 0$.
  - $c_n = b_n$, $c_{n-1} = b_{n-1} + r c_n$, $c_i = b_i + r c_{i+1} + s c_{i+2}$ for $i = n-2, \dots, 1$.
- **Extraction for $x^4 + x^3 + 2x^2 + x + 1 = 0$** ($a_4=1, a_3=1, a_2=2, a_1=1, a_0=1$; start $r = -0.5, s = -0.5$, solving $c_2\Delta r + c_3\Delta s = -b_1$ and $c_1\Delta r + c_2\Delta s = -b_0$):
  - **Iter 1:** $b = [0.3125, 0.125, 1.25, 0.5, 1]$, $c_{[1..4]} = [-0.25, 0.75, 0, 1] \implies \Delta r = -0.1667, \Delta s = -0.4722 \implies r = -0.6667, s = -0.9722$
  - **Iter 2:** $b = [0.1242, 0.1389, 0.8056, 0.3333, 1]$, $c_{[1..4]} = [0.4259, 0.0556, -0.3333, 1] \implies \Delta r = -0.3387, \Delta s = 0.3602 \implies r = -1.0053, s = -0.6120$
  - **Iter 3:** $b = [0.5469, -0.3975, 1.3933, -0.0053, 1]$, $c_{[1..4]} = [-1.5859, 1.7974, -1.0106, 1] \implies \Delta r = 0.0994, \Delta s = -0.2166 \implies r = -0.9059, s = -0.8286$
  - **Iter 4:** $b = [0.1561, -0.0620, 1.0862, 0.0941, 1]$, $c_{[1..4]} = [-0.2890, 0.9931, -0.8119, 1] \implies \Delta r = -0.0867, \Delta s = -0.1824 \implies r = -0.9927, s = -1.0110$
  - **Iter 5:** $b = [-0.0105, 0.0181, 0.9817, 0.0073, 1]$, $c_{[1..4]} = [0.0724, 0.9489, -0.9854, 1] \implies \Delta r = -0.0070, \Delta s = 0.0116 \implies r = \mathbf{-0.9997} \approx -1$, $s = \mathbf{-0.9994} \approx -1$.
- **Quadratic Factor:** $x^2 - rx - s = \mathbf{x^2 + x + 1}$ (remaining factor is $x^2 + 1$).
