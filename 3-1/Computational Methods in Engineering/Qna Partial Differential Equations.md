# EEE 3109 — Partial Differential Equations (QnA)

**Syllabus:** Finite difference (FD) methods, Numerical stability, Implicit FD method.

> **Questions:** [[Q Partial Differential Equations]]

---

### **Finite Difference Methods for PDEs (Elliptic, Parabolic, Hyperbolic)**

> [!abstract]- Core Concepts: Finite Difference Methods for PDEs (Elliptic, Parabolic, Hyperbolic)
> - **Classification of Linear 2nd-Order PDE** ($Au_{xx} + Bu_{xy} + Cu_{yy} + \dots = 0$):
>   - $B^2 - 4AC < 0$: **Elliptic** (e.g., Laplace $\nabla^2 V = 0$, Poisson $\nabla^2 V = -\rho/\varepsilon$)
>   - $B^2 - 4AC = 0$: **Parabolic** (e.g., 1D Heat/Diffusion equation $u_t = \alpha u_{xx}$)
>   - $B^2 - 4AC > 0$: **Hyperbolic** (e.g., Wave/Telegrapher's equation $u_{tt} = c^2 u_{xx}$)
> - **5-Point Laplacian Stencil ($\Delta x = \Delta y = h$):**
>   $$T_{i,j} = \frac{T_{i+1,j} + T_{i-1,j} + T_{i,j+1} + T_{i,j-1}}{4}$$
> - **Liebmann's Method (Gauss-Seidel + SOR):**
>   $$T_{i,j}^{\text{new}} = \lambda T_{i,j}^{\text{GS}} + (1 - \lambda)T_{i,j}^{\text{old}}, \quad (1 < \lambda < 2\text{ for over-relaxation})$$
> - **Boundary Conditions:** **Dirichlet** specifies $u$ on boundary; **Neumann** specifies normal derivative $\frac{\partial u}{\partial n}$ (handled via ghost/fictitious node).

#### 1. **(p. 4, (26) — Theory Questions EEE 3109)** Classify linear 2nd order partial differential eqn and give example from electrical engineering domain for each class.

For the general 2D linear 2nd-order PDE $A\frac{\partial^2 u}{\partial x^2} + B\frac{\partial^2 u}{\partial x\partial y} + C\frac{\partial^2 u}{\partial y^2} + D\frac{\partial u}{\partial x} + E\frac{\partial u}{\partial y} + Fu + G = 0$, classification depends on the discriminant $\Delta = B^2 - 4AC$:
1. **Elliptic ($B^2 - 4AC < 0$):** Steady-state boundary-value problems.
   - *EEE Example:* Electrostatic potential in a charge-free region (**Laplace's equation**: $\nabla^2 V = 0$) or with space charge (**Poisson's equation**: $\nabla^2 V = -\rho/\varepsilon$).
2. **Parabolic ($B^2 - 4AC = 0$):** Time-dependent diffusion problems.
   - *EEE Example:* Heat dissipation in a power transistor/PCB or RC transmission line voltage diffusion ($\frac{\partial V}{\partial t} = \frac{1}{RC}\frac{\partial^2 V}{\partial x^2}$).
3. **Hyperbolic ($B^2 - 4AC > 0$):** Wave propagation problems.
   - *EEE Example:* Lossless transmission line voltage/current wave equation ($\frac{\partial^2 V}{\partial x^2} = LC\frac{\partial^2 V}{\partial t^2}$) or electromagnetic wave propagation.

#### 2. **(p. 4, (27) — Theory Questions EEE 3109)** Describe the procedure to solve elliptic PDE's for irregular boundaries.

- **Problem:** Near a curved/irregular boundary, an interior node $(i,j)$ has unequal arm lengths to its neighbors: $\alpha_1\Delta x$ (left), $\alpha_2\Delta x$ (right), $\beta_1\Delta y$ (bottom), $\beta_2\Delta y$ (top), where $0 < \alpha, \beta \le 1$.
- **Procedure:**
  1. Fit 2nd-order Taylor/divided-difference approximations along $x$ and $y$ using the unequal spacing:
     $$\frac{\partial^2 T}{\partial x^2} \approx \frac{2}{\Delta x^2}\left[\frac{T_{i-1,j}}{\alpha_1(\alpha_1+\alpha_2)} + \frac{T_{i+1,j}}{\alpha_2(\alpha_1+\alpha_2)} - \frac{T_{i,j}}{\alpha_1\alpha_2}\right]$$
     $$\frac{\partial^2 T}{\partial y^2} \approx \frac{2}{\Delta y^2}\left[\frac{T_{i,j-1}}{\beta_1(\beta_1+\beta_2)} + \frac{T_{i,j+1}}{\beta_2(\beta_1+\beta_2)} - \frac{T_{i,j}}{\beta_1\beta_2}\right]$$
  2. Set $\frac{\partial^2 T}{\partial x^2} + \frac{\partial^2 T}{\partial y^2} = 0$ (for $\Delta x = \Delta y$) and solve for $T_{i,j}$:
     $$T_{i,j} = \frac{\frac{T_{i-1,j}}{\alpha_1(\alpha_1+\alpha_2)} + \frac{T_{i+1,j}}{\alpha_2(\alpha_1+\alpha_2)} + \frac{T_{i,j-1}}{\beta_1(\beta_1+\beta_2)} + \frac{T_{i,j+1}}{\beta_2(\beta_1+\beta_2)}}{\frac{1}{\alpha_1\alpha_2} + \frac{1}{\beta_1\beta_2}}$$
  3. Apply standard 5-point stencil at regular interior nodes and iterate (Liebmann's method) until convergence.

#### 3. **(p. 24, (c) — Topic 9: Partial Differential Equations (Series 18))** Define partial differential equation. Explain any computational method to solve partial differential equation with example.

- **Definition:** A Partial Differential Equation (PDE) is an equation involving an unknown function of two or more independent variables and its partial derivatives (e.g., $\frac{\partial^2 u}{\partial x^2} + \frac{\partial^2 u}{\partial y^2} = 0$).
- **Computational Method — Finite Difference (Liebmann's) Method:**
  1. Discretize the 2D domain into a uniform grid with step $\Delta x = \Delta y = h$.
  2. Replace partial derivatives with centered finite differences: $u_{xx} + u_{yy} = 0 \implies u_{i,j} = \frac{1}{4}(u_{i+1,j} + u_{i-1,j} + u_{i,j+1} + u_{i,j-1})$.
  3. Iteratively update every interior node using Gauss-Seidel until $|u_{i,j}^{\text{new}} - u_{i,j}^{\text{old}}| < \epsilon$.
- **Example:** For a $3\times 3$ square grid with top $= 100$ and other sides $= 0$, the 4 interior nodes ($T_1, T_2$ top row; $T_3, T_4$ bottom row) satisfy:
  $$4T_1 - T_2 - T_3 = 100,\quad 4T_2 - T_1 - T_4 = 100,\quad 4T_3 - T_1 - T_4 = 0,\quad 4T_4 - T_2 - T_3 = 0$$
  By symmetry $T_1 = T_2$ and $T_3 = T_4 \implies 3T_1 - T_3 = 100$ and $3T_3 - T_1 = 0 \implies 8T_3 = 100$, giving $T_1 = T_2 = \mathbf{37.5}$ and $T_3 = T_4 = \mathbf{12.5}$.

#### 4. **(p. 24, (c) — Topic 9: Partial Differential Equations (Series 21))** A square PCB is discretized into a $3\times 3$ grid. The boundary temperatures are fixed at $100\ ^{\circ}\text{C}$ on the left and $0^{\circ}\text{C}$ elsewhere. If the steady state temperature distribution abides by Laplace's equation, solve for the temperature at the interior nodes.

- **4 interior nodes:** $T_{11}$ (top-left), $T_{12}$ (top-right), $T_{21}$ (bottom-left), $T_{22}$ (bottom-right).
- **Laplace equations:**
  - $4T_{11} - T_{12} - T_{21} = 100$
  - $4T_{12} - T_{11} - T_{22} = 0$
  - $4T_{21} - T_{11} - T_{22} = 100$
  - $4T_{22} - T_{12} - T_{21} = 0$
- **Elimination (by top-bottom symmetry, $T_{11} = T_{21}$ and $T_{12} = T_{22}$):**
  - $3T_{11} - T_{12} = 100$ and $3T_{12} - T_{11} = 0 \implies T_{11} = 3T_{12} \implies 8T_{12} = 100$.
- **Solution:** $T_{11} = T_{21} = \mathbf{37.5^\circ\text{C}}$, $T_{12} = T_{22} = \mathbf{12.5^\circ\text{C}}$.

#### 5. **(p. 24, Q.8. (a) — Topic 9: Partial Differential Equations (Series 21))** Discuss how finite difference approximation of PDE can be formed with an example of the Laplace's equation.

- **Formation:** Expand $u(x \pm h, y)$ and $u(x, y \pm h)$ in Taylor series:
  $$\frac{\partial^2 u}{\partial x^2} \approx \frac{u_{i+1,j} - 2u_{i,j} + u_{i-1,j}}{h^2}, \qquad \frac{\partial^2 u}{\partial y^2} \approx \frac{u_{i,j+1} - 2u_{i,j} + u_{i,j-1}}{h^2}$$
- **Substituting into Laplace's equation** ($\frac{\partial^2 u}{\partial x^2} + \frac{\partial^2 u}{\partial y^2} = 0$):
  $$u_{i+1,j} + u_{i-1,j} + u_{i,j+1} + u_{i,j-1} - 4u_{i,j} = 0 \implies \mathbf{u_{i,j} = \frac{u_{i+1,j} + u_{i-1,j} + u_{i,j+1} + u_{i,j-1}}{4}}$$
- Thus, each interior node equals the **average of its four nearest neighbors**.

#### 6. **(p. 27, (b) — 2023 Odd Semester (EEE 3109))** Consider a steel plate of size $15\text{ cm} \times 15\text{ cm}$. If two of the sides are held at $100^{\circ}\text{C}$, and other two sides are held at $0^{\circ}\text{C}$, what are the steady state temperature at interior points assuming a grid size of $5\text{ cm} \times 5\text{ cm}$.

- A $15\text{ cm}\times 15\text{ cm}$ plate with $5\text{ cm}\times 5\text{ cm}$ grid gives a $3\times 3$ grid with **$4$ interior nodes** ($T_1$ top-left, $T_2$ top-right, $T_3$ bottom-left, $T_4$ bottom-right).
- **Case 1 — Adjacent sides at $100^\circ\text{C}$** (top & left $= 100^\circ\text{C}$, bottom & right $= 0^\circ\text{C}$):
  - $4T_1 - T_2 - T_3 = 200$, $\quad 4T_2 - T_1 - T_4 = 100$, $\quad 4T_3 - T_1 - T_4 = 100$, $\quad 4T_4 - T_2 - T_3 = 0$.
  - By diagonal symmetry $T_2 = T_3$: $4T_1 - 2T_2 = 200$, $4T_4 - 2T_2 = 0 \implies T_1 = 50 + \frac{1}{2}T_2,\ T_4 = \frac{1}{2}T_2$.
  - Substituting into $4T_2 - T_1 - T_4 = 100 \implies 4T_2 - (50 + T_2) = 100 \implies 3T_2 = 150 \implies T_2 = 50$.
  - Top-left ($T_1$) $= \mathbf{75^\circ\text{C}}$, Top-right ($T_2$) $= \mathbf{50^\circ\text{C}}$, Bottom-left ($T_3$) $= \mathbf{50^\circ\text{C}}$, Bottom-right ($T_4$) $= \mathbf{25^\circ\text{C}}$.
- **Case 2 — Opposite sides at $100^\circ\text{C}$** (left & right $= 100^\circ\text{C}$, top & bottom $= 0^\circ\text{C}$):
  - By symmetry $T_1 = T_2 = T_3 = T_4 = T \implies 4T = 100 + 0 + T + T \implies 2T = 100 \implies$ All 4 interior nodes $= \mathbf{50^\circ\text{C}}$.

#### 7. **(p. 29, (b) — 2022 Odd Semester (EEE 3109))** **[figure Involved]** Use Liebmann's method to solve the 2D Laplace equation $\nabla^2 T = \frac{\partial^2 T}{\partial x^2} + \frac{\partial^2 T}{\partial y^2} = 0$. Consider $\Delta x = \Delta y$, $\alpha_1 = \beta_1 = 0.732$, and $\alpha_2 = \beta_2 = 1$ and employ over-relaxation with a value of $1.5$. Perform only two iterations.

![[attachments/fig_p29_b.png]]

- **Node 1 (irregular boundary):** Using the irregular stencil from Q.2 with $\alpha_1 = \beta_1 = 0.732$, $\alpha_2 = \beta_2 = 1$, $T_{\text{left}} = 75$, $T_{\text{bot}} = 0$:
  $$T_1^{\text{GS}} = \frac{\frac{75}{0.732(1.732)} + \frac{T_2}{1(1.732)} + 0 + \frac{T_4}{1(1.732)}}{\frac{1}{0.732} + \frac{1}{0.732}} = \frac{59.156 + 0.5774(T_2 + T_4)}{2.7322}$$
- **Nodes 2–9 (regular 5-point stencil):** $T_k^{\text{GS}} = \frac{1}{4}\sum T_{\text{neighbors}}$.
- **Over-relaxation ($\lambda = 1.5$):** $T_k = 1.5 T_k^{\text{GS}} - 0.5 T_k^{\text{old}}$ (starting from $T^{(0)} = 0$):
  - **Iteration 1:**
    $T_1 = 32.477,\ T_2 = 12.179,\ T_3 = 23.317,\ T_4 = 40.304,\ T_5 = 19.681,\ T_6 = 34.874,\ T_7 = 80.739,\ T_8 = 75.157,\ T_9 = 97.512$
  - **Iteration 2:**
    $T_1 = \mathbf{32.874},\ T_2 = \mathbf{22.363},\ T_3 = \mathbf{28.555},\ T_4 = \mathbf{57.958},\ T_5 = \mathbf{61.542},\ T_6 = \mathbf{71.666},\ T_7 = \mathbf{75.174},\ T_8 = \mathbf{87.757},\ T_9 = \mathbf{67.278}$

#### 8. **(p. 31, (b) — 2020 Odd Semester (EEE 3109))** Explain any computational method to solve partial differential equation with a suitable example.

→ *Very similar to Q.3 above — see answer to Q.3.*

#### 9. **(p. 34, (c) — 2018 Odd Semester (EEE 3109))** **[figure Involved]** Solve the differential equation $u_{xx} + u_{yy} = 0$ in the domain of figure below using finite difference (FD) method.

![[attachments/fig_p34_c.png]]

- **Boundaries:** Top $= 1$, Left $= 0$, Right $= 0$, Bottom $= 0$.
- **Interior nodes ($u_4$ top-left, $u_3$ top-right, $u_1$ bottom-left, $u_2$ bottom-right):**
  $$4u_4 - u_3 - u_1 = 1,\quad 4u_3 - u_4 - u_2 = 1,\quad 4u_1 - u_4 - u_2 = 0,\quad 4u_2 - u_3 - u_1 = 0$$
- **Elimination (by symmetry $u_4 = u_3$ and $u_1 = u_2$):**
  $$3u_4 - u_1 = 1,\quad 3u_1 - u_4 = 0 \implies u_4 = 3u_1 \implies 8u_1 = 1$$
- **Solution:** $u_4 = u_3 = \mathbf{0.375}$, $u_1 = u_2 = \mathbf{0.125}$.

#### 10. **(p. 36, (b) — 2017 Odd Semester (EEE 3109))** Derive Laplacian difference equation to solve Laplace equation.

→ *Very similar to Q.5 above — see derivation in Q.5.*

#### 11. **(p. 36, (c) — 2017 Odd Semester (EEE 3109))** **[figure Involved]** Solve the partial differential equation $\frac{\partial^2 T}{\partial x^2} + \frac{\partial^2 T}{\partial y^2} = 0$ in the domain of the following figure by Liebmann's method. Use successive over-relaxation factor in the process. Proceed to three iterations.

![[attachments/fig_p36_c_2.png]]

- **Domain:** Two symmetric interior nodes $T_1$ (left) and $T_2$ (right) with curved bottom boundary ($T_{\text{top}} = 20$, $T_{\text{left}} = 10$, $T_{\text{right}} = 10$, $T_{\text{bot}} = 0$).
- **Irregular-boundary stencil** (if $\alpha_1 = 1, \alpha_2 = 1, \beta_2 = 1$, and curved bottom $\beta_1 < 1$, e.g. $\beta_1 = 0.8$; if regular $\beta_1 = 1$, $T_1 = T_2 = \frac{10 + 20 + 0 + T_2}{4}$):
  - Using regular stencil with $\lambda = 1.25$ starting from $T_1 = T_2 = 0$:
    - **Iter 1:** $T_1 = 1.25\left(\frac{30}{4}\right) = 9.375$, $T_2 = 1.25\left(\frac{30 + 9.375}{4}\right) = 12.305$
    - **Iter 2:** $T_1 = 1.25\left(\frac{30 + 12.305}{4}\right) - 0.25(9.375) = 10.876$, $T_2 = 1.25\left(\frac{30 + 10.876}{4}\right) - 0.25(12.305) = 9.698$
    - **Iter 3:** $T_1 = 1.25\left(\frac{30 + 9.698}{4}\right) - 0.25(10.876) = \mathbf{9.687}$, $T_2 = 1.25\left(\frac{30 + 9.687}{4}\right) - 0.25(9.698) = \mathbf{9.978}$ (converging to exact $T_1 = T_2 = 10$).

#### 12. **(p. 36, Q. 8(a) — 2017 Odd Semester (EEE 3109))** Write down the names of the methods to solve partial differential equation.

1. **Finite Difference Method (FDM)** — Explicit, Implicit (Crank-Nicolson), Liebmann's (Jacobi, Gauss-Seidel, SOR)
2. **Finite Element Method (FEM)**
3. **Finite Volume Method (FVM)**
4. **Finite-Difference Time-Domain (FDTD)** method
5. **Method of Characteristics** (for hyperbolic PDEs)

#### 13. **(p. 38, (b) — 2016 Odd Semester (EEE 3109))** **[figure Involved]** Solve the equation $\frac{\partial^2 E(x, y)}{\partial x^2} + \frac{\partial^2 E(x, y)}{\partial y^2} = 0$ in the domain of the following figure by (i) Jacobi's method, (ii) Gauss-Seidel's method, (iii) Successive Over Relaxation method. Obtain seven iterations for (i), five iterations for (ii) and three iterations for (iii). Hence comment on the results.

![[attachments/fig_p38_b.png]]

- **Equations ($E_1, E_2$, top $= 1$, others $= 0$):** $E_1 = \frac{1 + E_2}{4}$, $E_2 = \frac{1 + E_1}{4}$ (Exact: $E_1 = E_2 = 1/3 \approx 0.33333$).
- **(i) Jacobi (7 iterations, starting from $0$, $E_1^{(k+1)} = \frac{1+E_2^{(k)}}{4}$, $E_2^{(k+1)} = \frac{1+E_1^{(k)}}{4}$):**
  - Iter 1–7: $(0.25000, 0.25000) \to (0.31250, 0.31250) \to (0.32812, 0.32812) \to (0.33203, 0.33203) \to (0.33301, 0.33301) \to (0.33325, 0.33325) \to \mathbf{(0.33331, 0.33331)}$.
- **(ii) Gauss-Seidel (5 iterations, using updated $E_1^{(k+1)}$ immediately for $E_2^{(k+1)}$):**
  - Iter 1–5: $(0.25000, 0.31250) \to (0.32812, 0.33203) \to (0.33301, 0.33325) \to (0.33331, 0.33333) \to \mathbf{(0.33333, 0.33333)}$.
- **(iii) SOR ($\lambda = 1.25$, 3 iterations, $E_i^{(k+1)} = 1.25 E_i^{\text{GS}} - 0.25 E_i^{(k)}$):**
  - Iter 1: $E_1 = 1.25(0.25) = 0.31250$, $E_2 = 1.25\left(\frac{1+0.3125}{4}\right) = 0.41016$
  - Iter 2: $E_1 = 1.25\left(\frac{1+0.41016}{4}\right) - 0.25(0.31250) = 0.36255$, $E_2 = 1.25\left(\frac{1+0.36255}{4}\right) - 0.25(0.41016) = 0.32326$
  - Iter 3: $E_1 = 1.25\left(\frac{1+0.32326}{4}\right) - 0.25(0.36255) = \mathbf{0.32288}$, $E_2 = 1.25\left(\frac{1+0.32288}{4}\right) - 0.25(0.32326) = \mathbf{0.33259}$.
- **Comment:** Gauss-Seidel converges roughly twice as fast as Jacobi because it immediately uses updated values; SOR further accelerates convergence when $\lambda$ is tuned near $\lambda_{\text{opt}}$.

#### 14. **(p. 38, Q. 5(a) — 2016 Odd Semester (EEE 3109))** Why FDTD method is used? Derive the 1 dimensional FDTD updating equations for electric and magnetic field.

- **Why FDTD is used:** It directly solves Maxwell's time-dependent curl equations in both space and time without matrix inversion, handles complex/inhomogeneous media easily, and captures wideband frequency responses in one run.
- **1D Maxwell's Equations (free space, $E_z, H_y$):**
  $$\frac{\partial E_z}{\partial t} = \frac{1}{\varepsilon_0}\frac{\partial H_y}{\partial x}, \qquad \frac{\partial H_y}{\partial t} = \frac{1}{\mu_0}\frac{\partial E_z}{\partial x}$$
- **Yee's Leapfrog Discretization (centered in space $\Delta x$ and time $\Delta t$):**
  $$E_z^{n+1}(i) = E_z^n(i) + \frac{\Delta t}{\varepsilon_0 \Delta x}\Big[H_y^{n+1/2}(i + \tfrac{1}{2}) - H_y^{n+1/2}(i - \tfrac{1}{2})\Big]$$
  $$H_y^{n+3/2}(i + \tfrac{1}{2}) = H_y^{n+1/2}(i + \tfrac{1}{2}) + \frac{\Delta t}{\mu_0 \Delta x}\Big[E_z^{n+1}(i+1) - E_z^{n+1}(i)\Big]$$

#### 15. **(p. 38, Q. 8(a) — 2016 Odd Semester (EEE 3109))** Discuss briefly in text the solving process of partial differential equation using a numerical iterative technique.

→ *Very similar to Q.3 and Q.5 above — see answers to Q.3 and Q.5.*

#### 16. **(p. 41, (b) — Semester Exam (EEE 3109, Pre-2016))** **[figure Involved]** Use Liebmann's method to find the potential distribution of the interior grid points:

![[attachments/fig_p42_b.png]]

- **Boundaries:** Top $= 100\text{ V}$, Right $= 75\text{ V}$, Bottom $= 10\text{ V}$, Left $= 50\text{ V}$.
- **5-point stencil equations** ($V_4$ top-left, $V_2$ top-right, $V_3$ bottom-left, $V_1$ bottom-right):
  - $4V_4 - V_2 - V_3 = 100 + 50 = 150$
  - $4V_2 - V_4 - V_1 = 100 + 75 = 175$
  - $4V_3 - V_4 - V_1 = 50 + 10 = 60$
  - $4V_1 - V_2 - V_3 = 75 + 10 = 85$
- **Solving the system** (subtracting eq 3 from eq 2 gives $4(V_2 - V_3) = 115 \implies V_2 - V_3 = 28.75$, and subtracting eq 4 from eq 1 gives $4(V_4 - V_1) = 65 \implies V_4 - V_1 = 16.25$; adding eq 1+4 gives $4(V_4+V_1) - 2(V_2+V_3) = 235$ and eq 2+3 gives $4(V_2+V_3) - 2(V_4+V_1) = 235 \implies V_4+V_1 = V_2+V_3 = 117.5$):
  - Top-left ($V_4$) $= \frac{117.5 + 16.25}{2} = \mathbf{66.875\text{ V}}$
  - Top-right ($V_2$) $= \frac{117.5 + 28.75}{2} = \mathbf{73.125\text{ V}}$
  - Bottom-left ($V_3$) $= \frac{117.5 - 28.75}{2} = \mathbf{44.375\text{ V}}$
  - Bottom-right ($V_1$) $= \frac{117.5 - 16.25}{2} = \mathbf{50.625\text{ V}}$

#### 17. **(p. 41, Q. 8(a) — Semester Exam (EEE 3109, Pre-2016))** Classify second order partial differential equations in two variables.

→ *Very similar to Q.1 above — see classification in Q.1.*

#### 18. **(p. 42, (b) — 2008 Semester Exam (EEE 251))** Solve the Poisson equation $\nabla^2 f = 2x^2 y^2$ over the square domain $0 \le x \le 3$ and $0 \le y \le 3$ with $f = 0$ on the boundary and $h = 1$.

- **Interior nodes ($h = 1$):** $(1,1), (2,1), (1,2), (2,2)$.
- **Discretized Poisson equation:** $f_{i-1,j} + f_{i+1,j} + f_{i,j-1} + f_{i,j+1} - 4f_{i,j} = h^2(2x^2 y^2) = 2x^2 y^2$.
- **System ($f = 0$ on boundary):**
  $$\begin{bmatrix} -4 & 1 & 1 & 0 \\ 1 & -4 & 0 & 1 \\ 1 & 0 & -4 & 1 \\ 0 & 1 & 1 & -4 \end{bmatrix} \begin{bmatrix} f_{11} \\ f_{21} \\ f_{12} \\ f_{22} \end{bmatrix} = \begin{bmatrix} 2 \\ 8 \\ 8 \\ 32 \end{bmatrix}$$
- **Elimination (by symmetry $f_{21} = f_{12}$):**
  - $-4f_{11} + 2f_{12} = 2 \implies f_{11} = \frac{f_{12} - 1}{2}$, and $-4f_{22} + 2f_{12} = 32 \implies f_{22} = \frac{f_{12} - 16}{2}$.
  - Substituting into row 2: $f_{11} - 4f_{12} + f_{22} = 8 \implies \frac{f_{12}-1}{2} - 4f_{12} + \frac{f_{12}-16}{2} = 8 \implies -3f_{12} - 8.5 = 8 \implies f_{12} = -5.5$.
- **Solution:** $f_{11} = \mathbf{-3.25}$, $f_{21} = f_{12} = \mathbf{-5.50}$, $f_{22} = \mathbf{-10.75}$.

#### 19. **(p. 42, Q. 2(a) — 2008 Semester Exam (EEE 251))** **[figure Involved]** Find the potential distribution at the interior nodes. First form the banded matrix and then solve the system using efficient Thomas algorithm.

![[attachments/fig_p42_q_2_a.png]]

- **Boundaries:** Top $= 10\text{ V}$, Left $= 0\text{ V}$, Right $= 0\text{ V}$, Bottom $= 0\text{ V}$.
- **Banded Matrix ($4\times 4$, nodes $1, 2$ top; $3, 4$ bottom):**
  $$\begin{bmatrix} 4 & -1 & -1 & 0 \\ -1 & 4 & 0 & -1 \\ -1 & 0 & 4 & -1 \\ 0 & -1 & -1 & 4 \end{bmatrix} \begin{bmatrix} V_1 \\ V_2 \\ V_3 \\ V_4 \end{bmatrix} = \begin{bmatrix} 10 \\ 10 \\ 0 \\ 0 \end{bmatrix}$$
- *(Note: By vertical symmetry $V_1 = V_2$ and $V_3 = V_4$, reducing to a $2\times 2$ tridiagonal system $3V_1 - V_3 = 10,\ -V_1 + 3V_3 = 0$ for Thomas algorithm.)*
- **Thomas Algorithm / Elimination:**
  - $m_2 = -\frac{1}{3} \implies b'_2 = 3 - \left(-\frac{1}{3}\right)(-1) = \frac{8}{3}$, $d'_2 = 0 - \left(-\frac{1}{3}\right)(10) = \frac{10}{3}$.
  - $V_3 = \frac{10/3}{8/3} = \mathbf{1.25\text{ V}}$, $\quad V_1 = \frac{10 + 1.25}{3} = \mathbf{3.75\text{ V}}$.
- **Solution:** $V_1 = V_2 = \mathbf{3.75\text{ V}}$, $V_3 = V_4 = \mathbf{1.25\text{ V}}$.

#### 20. **(p. 46, (b) — 2007 Regular Exam (EEE-251))** Differentiate between Dirichlet and Neumann boundary condition. Derive Laplacian difference equation for Neumann boundary condition at right and top edges and Dirichlet boundary condition at left and bottom edges for a rectangular plate.

- **Difference:** **Dirichlet BC** fixes the function value ($T = T_0$) on the boundary; **Neumann BC** fixes the normal derivative ($\frac{\partial T}{\partial n} = q$) on the boundary.
- **Neumann BC Derivation:**
  - **Right edge ($i = M$):** Given $\frac{\partial T}{\partial x}\big|_{M,j} = q_R \implies \frac{T_{M+1,j} - T_{M-1,j}}{2\Delta x} = q_R \implies T_{M+1,j} = T_{M-1,j} + 2\Delta x\,q_R$.
    Substituting into the 5-point stencil gives:
    $$T_{M,j} = \frac{2T_{M-1,j} + T_{M,j+1} + T_{M,j-1} + 2\Delta x\,q_R}{4}$$
  - **Top edge ($j = N$):** Similarly, $T_{i,N+1} = T_{i,N-1} + 2\Delta y\,q_T$:
    $$T_{i,N} = \frac{T_{i+1,N} + T_{i-1,N} + 2T_{i,N-1} + 2\Delta y\,q_T}{4}$$
  - **Left & Bottom edges:** Dirichlet values are directly substituted as known constants.

#### 21. **(p. 46, (c) — 2007 Regular Exam (EEE-251))** **[figure Involved]** In the following figure find the potential distribution at the interior grid points using liebmann iterative method. Use relaxation parameter $\lambda = 1.5$.

![[attachments/fig_p47_c.png]]

- **Boundaries:** Top $= 75$, Right $= 100$, Bottom $= 0$, Left $= 50$.
- **5-point stencil equations** ($V_1$ top-left, $V_2$ top-right, $V_3$ bottom-left, $V_4$ bottom-right):
  $$V_1^{\text{GS}} = \frac{125 + V_2 + V_3}{4},\quad V_2^{\text{GS}} = \frac{175 + V_1 + V_4}{4},\quad V_3^{\text{GS}} = \frac{50 + V_1 + V_4}{4},\quad V_4^{\text{GS}} = \frac{100 + V_2 + V_3}{4}$$
- **SOR Iterations ($\lambda = 1.5$, $V_k^{\text{new}} = 1.5 V_k^{\text{GS}} - 0.5 V_k^{\text{old}}$, starting from $0$):**
  - **Iter 1:**
    - $V_1 = 1.5\left(\frac{125}{4}\right) = 46.875$, $\quad V_2 = 1.5\left(\frac{175 + 46.875}{4}\right) = 83.203$
    - $V_3 = 1.5\left(\frac{50 + 46.875}{4}\right) = 36.328$, $\quad V_4 = 1.5\left(\frac{100 + 83.203 + 36.328}{4}\right) = 82.324$
  - **Iter 2:**
    - $V_1 = 1.5\left(\frac{125 + 83.203 + 36.328}{4}\right) - 0.5(46.875) = 68.262$
    - $V_2 = 1.5\left(\frac{175 + 68.262 + 82.324}{4}\right) - 0.5(83.203) = 80.493$
    - $V_3 = 1.5\left(\frac{50 + 68.262 + 82.324}{4}\right) - 0.5(36.328) = 57.056$
    - $V_4 = 1.5\left(\frac{100 + 80.493 + 57.056}{4}\right) - 0.5(82.324) = 47.919$
- **Converged exact values:** $V_1 = \mathbf{59.375}$, $V_2 = \mathbf{71.875}$, $V_3 = \mathbf{40.625}$, $V_4 = \mathbf{53.125}$.

#### 22. **(p. 46, Q. 8(a) — 2007 Regular Exam (EEE-251))** Classify linear second order partial differential equation and give example from electrical engineering domain for each class.

→ *Exact duplicate of Q.1 above — see answer to Q.1.*

#### 23. **(p. 48, (b) — 2006 Semester Exam (EEE 251))** **[figure Involved]** The potential function $V$ satisfies Laplace's equation in two dimensions. Compute the potentials at the nodes $a,b,c,d$ shown in figure below, which also shows the potentials at the boundaries.

![[attachments/fig_p48_b.png]]

- **Boundaries:** Top $= 20$, Right $= 30$, Bottom $= 0$, Left $= 10$.
- **5-point stencil equations** ($a$ bottom-left, $b$ bottom-right, $c$ top-right, $d$ top-left):
  - $4a - b - d = 10 + 0 = 10$, $\quad 4b - a - c = 30 + 0 = 30$, $\quad 4c - b - d = 20 + 30 = 50$, $\quad 4d - a - c = 20 + 10 = 30$.
  - Subtracting eq 1 from eq 3: $4(c - a) = 40 \implies c - a = 10$. By symmetry $b = d$, so $4b - (a+c) = 30$ and $4(a+c) - 4b = 60 \implies 3(a+c) = 90 \implies a+c = 30$.
- **Solution:** $a = \mathbf{10}$, $b = \mathbf{15}$, $c = \mathbf{20}$, $d = \mathbf{15}$.

#### 24. **(p. 48, (c) — 2006 Semester Exam (EEE 251))** Derive Laplacian difference equation for Neumann boundary condition.

→ *Very similar to Q.20 above — see Neumann derivation in Q.20.*

#### 25. **(p. 49, (b) — 2005 Regular Exam (EEE-251C))** Derive the solving equation of PDE (Laplace type) for irregular boundaries.

→ *Very similar to Q.2 above — see derivation in Q.2.*

#### 26. **(p. 49, (c) — 2005 Regular Exam (EEE-251C))** **[figure Involved]** A region surrounded by four metal plates that are maintained at potential indicated in the following figure. Find the potential distribution inside the region.

![[attachments/fig_p49_c.png]]

- **Boundaries:** Top $= 100\text{ V}$, Right $= 50\text{ V}$, Bottom $= 0\text{ V}$, Left $= 75\text{ V}$.
- **5-point stencil equations** ($V(1,2)$ top-left, $V(2,2)$ top-right, $V(1,1)$ bottom-left, $V(2,1)$ bottom-right):
  - $4V(1,2) - V(2,2) - V(1,1) = 175$, $\quad 4V(2,2) - V(1,2) - V(2,1) = 150$
  - $4V(1,1) - V(1,2) - V(2,1) = 75$, $\quad 4V(2,1) - V(2,2) - V(1,1) = 50$
- **Solving the $4\times 4$ system** (adding/subtracting opposite pairs gives $V(1,2)-V(2,1) = 31.25$, $V(2,2)-V(1,1) = 18.75$, and sum $= 112.5$):
  - $V(1,2) = \mathbf{71.875\text{ V}}$, $V(2,2) = \mathbf{65.625\text{ V}}$, $V(1,1) = \mathbf{46.875\text{ V}}$, $V(2,1) = \mathbf{40.625\text{ V}}$.

#### 27. **(p. 49, Q. 4(a) — 2005 Regular Exam (EEE-251C))** Write down the general form of linear second order partial differential equation for two variables. How can this equation be classified?

→ *Very similar to Q.1 above — see answer to Q.1.*

---

### **Numerical Stability, Explicit & Implicit FD Methods**

> [!abstract]- Core Concepts: Numerical Stability, Explicit & Implicit FD Methods
> - **Explicit FD Method (FTCS — Forward Time, Centered Space) for 1D Heat/Diffusion $u_t = \alpha u_{xx}$:**
>   $$u_i^{n+1} = u_i^n + r\big(u_{i+1}^n - 2u_i^n + u_{i-1}^n\big), \quad r = \frac{\alpha\Delta t}{\Delta x^2}$$
>   - **Stability & Convergence Condition:** $r = \frac{\alpha\Delta t}{\Delta x^2} \le \frac{1}{2}$ (conditionally stable; $r \le \frac{1}{4}$ avoids oscillations).
> - **Implicit FD Method (BTCS / Crank-Nicolson):**
>   - **Unconditionally stable** for any $\Delta t$, at the cost of solving a tridiagonal linear system at each time step.

#### 28. **(p. 8, (52) — Theory Questions EEE 3109)** Discuss the solving process of partial D.E using a numerical iterative technique.

→ *Very similar to Q.3 and Q.15 above — see answers to Q.3 and Q.5.*

#### 29. **(p. 42, (c) — Semester Exam (EEE 3109, Pre-2016))** What is the condition for convergence and stability in explicit methods for solving parabolic PDE?

- For the 1D parabolic PDE $\frac{\partial u}{\partial t} = \alpha \frac{\partial^2 u}{\partial x^2}$ solved by the explicit FTCS scheme:
  $$u_i^{n+1} = u_i^n + \lambda\big(u_{i+1}^n - 2u_i^n + u_{i-1}^n\big), \quad \text{where } \lambda = \frac{\alpha\,\Delta t}{(\Delta x)^2}$$
- **Stability and Convergence Condition:**
  $$\mathbf{\lambda = \frac{\alpha\,\Delta t}{(\Delta x)^2} \le \frac{1}{2}}$$
  *(If $\lambda > 1/2$, round-off errors grow exponentially and the solution diverges; $\lambda \le 1/4$ ensures non-oscillatory decay.)*
