# EEE 3109 — Systems of Linear Equations (QnA)

**Syllabus:** Matrix theory, Vectorization, Gauss elimination method, Jacobi methods, LU decomposition and matrix inversion and Gauss Seidel method, Ill conditioning, Pivoting, Error analysis.

> **Questions:** [[Q Systems of Linear Equations]]

---

### **Matrix Theory, Vectorization, Pivoting, Ill-Conditioning & Error Analysis**

> [!abstract]- Core Concepts: Matrix Theory, Pivoting & Ill-Conditioning
> - **Direct vs. Iterative Methods:** Direct (Gauss, Gauss-Jordan, LU) finish in fixed $O(n^3)$ steps (exact up to round-off); Iterative (Jacobi, Gauss-Seidel, SOR) start from a guess and converge in $O(k n^2)$ steps (ideal for large sparse systems).
> - **Pivoting:** Swapping rows (**partial pivoting**) or both rows and columns (**complete pivoting**) to place the largest magnitude element on the diagonal, preventing division by zero and reducing round-off error.
> - **Condition Number:** $\kappa(A) = \|A\|\|A^{-1}\|$. Small $\kappa(A) \approx 1 \implies$ **well-conditioned**; large $\kappa(A) \gg 1$ (near-singular, $\det(A) \approx 0$) $\implies$ **ill-conditioned** (tiny input errors cause huge solution errors).

#### 1. **(p. 5, (33) — Theory Questions EEE 3109)** Discuss the difference in calculations of the 4 method to solve a system of linear algebric equations.

| Method | Type | Elimination / Update Strategy | Operation Count | Best Use Case |
| :--- | :--- | :--- | :--- | :--- |
| **Gauss Elimination** | Direct | Forward elimination to upper triangular $U$, then back substitution | $\sim \frac{n^3}{3}$ | General dense systems (single $\mathbf{b}$) |
| **Gauss-Jordan** | Direct | Eliminates both above & below diagonal to form identity $I$ (no back sub) | $\sim \frac{n^3}{2}$ | Small systems, finding $A^{-1}$ |
| **LU Decomposition** | Direct | Factors $A = LU$ once, then forward ($L\mathbf{d}=\mathbf{b}$) & back ($U\mathbf{x}=\mathbf{d}$) sub | $\sim \frac{n^3}{3}$ (factor) + $O(n^2)$ | Multiple right-hand sides $\mathbf{b}$ |
| **Gauss-Seidel** | Iterative | Updates $x_i$ sequentially using latest values until $|\epsilon_a| < \epsilon_s$ | $O(kn^2)$ | Large, sparse, diagonally dominant systems |

#### 2. **(p. 7, (41) — Theory Questions EEE 3109)** Relative advantages and disadvantages of iterative and direct in numerical methods.

- **Direct Methods (Gauss, LU):**
  - *Advantages:* Guaranteed solution in a finite, predictable number of steps (if non-singular); no convergence criteria needed.
  - *Disadvantages:* High cost $O(n^3)$ for large $n$; destroys sparsity (fill-in); accumulates round-off error on large systems.
- **Iterative Methods (Jacobi, Gauss-Seidel):**
  - *Advantages:* Very fast and memory-efficient $O(kn^2)$ for large sparse systems; **self-correcting** against round-off error.
  - *Disadvantages:* May **diverge** if not diagonally dominant; number of iterations depends on initial guess and tolerance.

#### 3. **(p. 7, (43) — Theory Questions EEE 3109)** What is partial pivoting and complete pivoting? Why is complete pivoting rarely used?

- **Partial Pivoting:** Before eliminating column $k$, swap row $k$ with the row $p \ge k$ having the largest $|a_{pk}|$ in that column.
- **Complete Pivoting:** Search the entire remaining $(n-k+1) \times (n-k+1)$ submatrix for the largest $|a_{pq}|$ and swap **both rows and columns** to bring it to $(k, k)$.
- **Why Complete Pivoting is Rarely Used:**
  1. Searching the full submatrix adds significant overhead ($O(n^3)$ comparisons).
  2. Swapping columns scrambles the **unknown variable order** ($\mathbf{x}$), requiring extra bookkeeping to unpermute.
  3. Partial pivoting is already numerically stable enough for nearly all practical problems.

#### 4. **(p. 14, (b) — Topic 4: Systems of Linear Algebraic Equations (Series 18))** Establish whether the following matrices are singular, ill conditioned or well conditioned:
(i) $x + y = 2$, $x + 1.001y = 2$
(ii) $x + y = 0$, $0.1x + 1.001y = 0$

- **(i)** $A = \begin{bmatrix} 1 & 1 \\ 1 & 1.001 \end{bmatrix}$: $\det(A) = 1.001 - 1 = 0.001 \ne 0$ (non-singular). $\|A\|_\infty = 1 + 1.001 = 2.001$; $A^{-1} = \frac{1}{0.001}\begin{bmatrix} 1.001 & -1 \\ -1 & 1 \end{bmatrix} = \begin{bmatrix} 1001 & -1000 \\ -1000 & 1000 \end{bmatrix}$, so $\|A^{-1}\|_\infty = 2001$.
  $$\kappa_\infty(A) = \|A\|_\infty \|A^{-1}\|_\infty = 2.001 \times 2001 = \mathbf{4004} \gg 1 \implies \textbf{Ill-conditioned (non-singular)}.$$
- **(ii)** $A = \begin{bmatrix} 1 & 1 \\ 0.1 & 1.001 \end{bmatrix}$: $\det(A) = 1.001 - 0.1 = 0.901 \ne 0$. $\|A\|_\infty = 2.0$; $A^{-1} = \begin{bmatrix} 1.1110 & -1.1099 \\ -0.1110 & 1.1099 \end{bmatrix}$, so $\|A^{-1}\|_\infty = 2.2209$.
  $$\kappa_\infty(A) = \|A\|_\infty \|A^{-1}\|_\infty = 2.0 \times 2.2209 = \mathbf{4.44} \quad (\text{small, close to } 1) \implies \textbf{Well-conditioned}.$$

#### 5. **(p. 26, Q. 3(a) — 2023 Odd Semester (EEE 3109))** Define ill conditioning of a matrix. How can ill-conditioned systems affect the accuracy of numerical solutions?
*(Exact duplicate also on: p. 13, Q. 3(a) (Topic 4: Systems of Linear Algebraic Equations (Series 20)))*

- **Ill-Conditioning:** A matrix $A$ is **ill-conditioned** if its condition number $\kappa(A) = \|A\|\|A^{-1}\|$ is very large (equivalently, rows/columns are nearly linearly dependent and $\det(A)$ is small relative to matrix norms).
- **Effect on Accuracy:** Small perturbations in coefficients or $\mathbf{b}$ (from measurements or round-off) are amplified by up to $\kappa(A)$, causing **large errors** in $\mathbf{x}$ even when the residual $\|A\mathbf{x} - \mathbf{b}\|$ looks small.

#### 6. **(p. 33, Q. 3(a) — 2018 Odd Semester (EEE 3109))** Discuss the difference in calculations of the four methods to solve a system of linear algebraic equations.
*(Exact duplicate also on: p. 15, (a) (Topic 4: Systems of Linear Algebraic Equations (Series 15)))*

→ *Exact duplicate of Q.1 above — see answer to Q.1.*

#### 7. **(p. 34, Q. 1(a) — 2017 Odd Semester (EEE 3109))** Write down the relative advantages and disadvantages of iterative & direct numerical methods.

→ *Exact duplicate of Q.2 above — see answer to Q.2.*

#### 8. **(p. 35, (b) — 2017 Odd Semester (EEE 3109))** What is partial pivoting and complete pivoting? Why complete pivoting is rarely used?

→ *Exact duplicate of Q.3 above — see answer to Q.3.*

#### 9. **(p. 42, Q. 3(a) — 2008 Semester Exam (EEE 251))** What are the differences between well-conditioned system and ill-conditioned system?

| Property | Well-Conditioned System | Ill-Conditioned System |
| :--- | :--- | :--- |
| **Condition Number $\kappa(A)$** | Small (close to $1$) | Very large ($\kappa(A) \gg 1$) |
| **Sensitivity to Input Error** | Small input changes $\to$ small output changes | Small input/round-off changes $\to$ huge output changes |
| **Geometry** | Planes/lines intersect at clear angles | Planes/lines are nearly parallel |

---

### **Gauss Elimination & Gauss-Jordan Methods**

> [!abstract]- Core Concepts: Gauss Elimination & Gauss-Jordan
> - **Gauss Elimination:**
>   1. **Forward Elimination:** Use row operations $R_i \leftarrow R_i - \frac{a_{ik}}{a_{kk}} R_k$ to zero out entries below the diagonal, forming $[U \mid \mathbf{b}']$.
>   2. **Back Substitution:** Solve from $x_n = \frac{b_n^{(n-1)}}{a_{nn}^{(n-1)}}$ upward: $x_i = \frac{b_i' - \sum_{j=i+1}^n a_{ij}' x_j}{a_{ii}'}$.
> - **Gauss-Jordan:** Normalizes each pivot row ($a_{kk} \leftarrow 1$) and eliminates both **above and below** the pivot to obtain $[I \mid \mathbf{x}]$ directly (no back substitution).

#### 10. **(p. 3, (18) — Theory Questions EEE 3109)** To solve the linear systems, list some direct methods to perform this task and explain one of them.

- **Direct Methods:** (1) Gauss Elimination, (2) Gauss-Jordan Elimination, (3) LU Decomposition, (4) Matrix Inversion ($A^{-1}\mathbf{b}$), (5) Cramer's Rule.
- **Gauss Elimination:** Consists of **forward elimination** (reducing $[A\mid \mathbf{b}]$ to upper-triangular $[U\mid \mathbf{b}']$ using row operations) followed by **back substitution** (computing $x_n, x_{n-1}, \dots, x_1$).

#### 11. **(p. 13, (c) — Topic 4: Systems of Linear Algebraic Equations (Series 21))** The following system of equations was generated by applying the mesh current method to a circuit:
$$3I_1 - 0.1I_2 - 0.2I_3 = 7.85$$
$$0.1I_1 + 7I_2 - 0.3I_3 = -19.3$$
$$0.3I_1 - 0.2I_2 + 10I_3 = 71.4$$
Use the Gauss-Jordan method to obtain the solution of the currents.

Augmented matrix $\left[\begin{array}{ccc|c} 3 & -0.1 & -0.2 & 7.85 \\ 0.1 & 7 & -0.3 & -19.3 \\ 0.3 & -0.2 & 10 & 71.4 \end{array}\right]$:
- **Col 1** ($R_1/3$, eliminate $R_2, R_3$): $\left[\begin{array}{ccc|c} 1 & -0.03333 & -0.06667 & 2.61667 \\ 0 & 7.00333 & -0.29333 & -19.56167 \\ 0 & -0.19 & 10.02 & 70.615 \end{array}\right]$
- **Col 2** ($R_2/7.00333$, eliminate $R_1, R_3$): $\left[\begin{array}{ccc|c} 1 & 0 & -0.06806 & 2.52356 \\ 0 & 1 & -0.04188 & -2.79319 \\ 0 & 0 & 10.01204 & 70.08429 \end{array}\right]$
- **Col 3** ($R_3/10.01204$, eliminate $R_1, R_2$): $\left[\begin{array}{ccc|c} 1 & 0 & 0 & 3 \\ 0 & 1 & 0 & -2.5 \\ 0 & 0 & 1 & 7 \end{array}\right]$
- **Solution:** $I_1 = \mathbf{3\text{ A}}$, $I_2 = \mathbf{-2.5\text{ A}}$, $I_3 = \mathbf{7\text{ A}}$.

#### 12. **(p. 14, Q. 3(a) — Topic 4: Systems of Linear Algebraic Equations (Series 18))** Write an algorithm to solve the system of equations obtained from an electrical network using Gauss Elimination method
$$v_1 - 2v_2 + v_3 = -4;\ -2v_1 + 3v_2 + v_3 = 9;\ 3v_1 + 4v_2 - 5v_3 = 0$$

- **Algorithm:**
  1. Form augmented matrix $[A \mid \mathbf{b}]$.
  2. For $k = 1$ to $n-1$: (Partial pivot if $|a_{kk}|$ small) For $i = k+1$ to $n$: factor $m = a_{ik}/a_{kk}$; $R_i \leftarrow R_i - m R_k$.
  3. Back substitute: $x_n = b_n/a_{nn}$; for $i = n-1$ down to $1$, $x_i = (b_i - \sum_{j=i+1}^n a_{ij}x_j)/a_{ii}$.
- **Forward Elimination** on $\left[\begin{array}{ccc|c} 1 & -2 & 1 & -4 \\ -2 & 3 & 1 & 9 \\ 3 & 4 & -5 & 0 \end{array}\right]$:
  - $R_2 \leftarrow R_2 - (-2)R_1$: $[0,\ -1,\ 3 \mid 1]$; $\quad R_3 \leftarrow R_3 - 3R_1$: $[0,\ 10,\ -8 \mid 12]$
  - $R_3 \leftarrow R_3 - (-10)R_2$: $[0,\ 0,\ 22 \mid 22]$
- **Back Substitution:**
  - $22v_3 = 22 \implies v_3 = \mathbf{1\text{ V}}$
  - $-v_2 + 3(1) = 1 \implies v_2 = \mathbf{2\text{ V}}$
  - $v_1 - 2(2) + 1 = -4 \implies v_1 = \mathbf{-1\text{ V}}$.

#### 13. **(p. 15, (c) — Topic 4: Systems of Linear Algebraic Equations (Series 15))** Suppose the following simultaneous equations are obtained from an electrical network.
$$5i_1 + 15(i_1 - i_3) = 220\text{V}$$
$$R(i_2 - i_3) + 5i_2 + 10i_2 = 0$$
$$20i_3 + R(i_3 - i_2) + 15(i_3 - i_1) = 0$$
Determine the three loop currents $i_1$, $i_2$ and $i_3$ using Gauss elimination method for $R = 10\Omega$.

Substitute $R = 10\ \Omega$ and simplify:
$$20i_1 - 15i_3 = 220$$
$$25i_2 - 10i_3 = 0$$
$$-15i_1 - 10i_2 + 45i_3 = 0$$
- **Forward Elimination** on $\left[\begin{array}{ccc|c} 20 & 0 & -15 & 220 \\ 0 & 25 & -10 & 0 \\ -15 & -10 & 45 & 0 \end{array}\right]$:
  - $R_2$ already has $0$ in col 1. $R_3 \leftarrow R_3 - (-0.75)R_1$: $[0,\ -10,\ 33.75 \mid 165]$
  - $R_3 \leftarrow R_3 - (-0.4)R_2$: $[0,\ 0,\ 29.75 \mid 165]$
- **Back Substitution:**
  - $i_3 = \frac{165}{29.75} = \mathbf{5.5462\text{ A}}$
  - $25i_2 - 10(5.5462) = 0 \implies i_2 = \frac{55.4622}{25} = \mathbf{2.2185\text{ A}}$
  - $20i_1 - 15(5.5462) = 220 \implies i_1 = \frac{220 + 83.1933}{20} = \mathbf{15.1597\text{ A}}$.

#### 14. **(p. 26, (b) — 2023 Odd Semester (EEE 3109))** **[figure Involved]** Consider the following electrical network connecting six resistors and two batteries.
Assuming $R_1 = R_2 = R_3 = 2\ \Omega;\ R_4 = R_5 = R_6 = 3\ \Omega;\ V_1 = V_2 = 5\text{ V}$. Solve the system of equations for currents $I_1$, $I_2$ & $I_3$ using Gauss-elimination method.
*(Exact duplicate also on: p. 13, (b) (Topic 4: Systems of Linear Algebraic Equations (Series 20)))*

![[attachments/fig_p26_b.png]]

Applying KVL to the three clockwise mesh currents $I_1, I_2, I_3$:
- Mesh 1 (bottom): $(R_2 + R_5 + R_6)I_1 - R_5 I_2 - R_2 I_3 = V_1 \implies 8I_1 - 3I_2 - 2I_3 = 5$
- Mesh 2 (top-right): $-R_5 I_1 + (R_3 + R_4 + R_5)I_2 - R_3 I_3 = V_2 \implies -3I_1 + 8I_2 - 2I_3 = 5$
- Mesh 3 (top-left): $-R_2 I_1 - R_3 I_2 + (R_1 + R_2 + R_3)I_3 = 0 \implies -2I_1 - 2I_2 + 6I_3 = 0$
- **Forward Elimination** on $\left[\begin{array}{ccc|c} 8 & -3 & -2 & 5 \\ -3 & 8 & -2 & 5 \\ -2 & -2 & 6 & 0 \end{array}\right]$:
  - $R_2 \leftarrow R_2 - (-0.375)R_1$: $[0,\ 6.875,\ -2.75 \mid 6.875]$
  - $R_3 \leftarrow R_3 - (-0.25)R_1$: $[0,\ -2.75,\ 5.5 \mid 1.25]$
  - $R_3 \leftarrow R_3 - (-0.4)R_2$: $[0,\ 0,\ 4.4 \mid 4.0]$
- **Back Substitution:**
  - $I_3 = \frac{4.0}{4.4} = \mathbf{0.9091\text{ A}}$
  - $6.875I_2 - 2.75(0.9091) = 6.875 \implies I_2 = \frac{9.375}{6.875} = \mathbf{1.3636\text{ A}}$
  - $8I_1 - 3(1.3636) - 2(0.9091) = 5 \implies I_1 = \frac{10.9091}{8} = \mathbf{1.3636\text{ A}}$.

#### 15. **(p. 30, Q. 3(a) — 2020 Odd Semester (EEE 3109))** For Gauss-elimination method, prove that $x_n = \frac{b_n^{(n-1)}}{a_{nn}^{(n-1)}}$; where symbols have their usual meaning.
*(Exact duplicate also on: p. 15, Q.3 (a) (Topic 4: Systems of Linear Algebraic Equations (Series 17)))*

In $n \times n$ Gauss elimination:
- Step $k=1$ eliminates $x_1$ from rows $2, \dots, n$, leaving $a_{i1}^{(1)} = 0$ for $i \ge 2$.
- Repeating for $k = 1, 2, \dots, n-1$ eliminates $x_1, \dots, x_{n-1}$ from row $n$.
- After $(n-1)$ elimination steps, the $n^{\text{th}}$ equation becomes:
  $$0\cdot x_1 + \dots + 0\cdot x_{n-1} + a_{nn}^{(n-1)} x_n = b_n^{(n-1)}$$
- Dividing by $a_{nn}^{(n-1)} \ne 0$ gives $\mathbf{x_n = \frac{b_n^{(n-1)}}{a_{nn}^{(n-1)}}}$.

#### 16. **(p. 33, (c) — 2018 Odd Semester (EEE 3109))** Suppose the following simultaneous equations are obtained from an electrical network.
$$5i_1 + 15(i_1 - i_3) = 220\text{V}$$
$$R(i_2 - i_3) + 5i_2 + 10i_2 = 0$$
$$20i_3 + R(i_3 - i_2) + 15(i_3 - i_1) = 0$$
Compute the three loop currents $i_1, i_2$ and $i_3$ using Gauss elimination method for $R = 10\Omega$.

→ *Exact duplicate of Q.13 above — see answer to Q.13.*

#### 17. **(p. 45, (b) — 2007 Regular Exam (EEE-251))** Solve the following equation by Gauss elimination method *(Note: equations cut off by horizontal fold seam in source PDF on p. 45.)*

*(Equations are missing in the source scan; apply the standard Gauss Elimination steps from Q.10/Q.12 once the coefficients are known.)*

#### 18. **(p. 45, (c) — 2007 Regular Exam (EEE-251))** **[figure Involved]** For the following circuit write the nodal equations . Solve the nodal voltages using Gauss-Jordan method.

![[attachments/fig_p45_c_2.png]]

Let bottom wire be reference ($0\text{ V}$), and $V_1$ (left), $V_2$ (center), $V_3$ (right) be the three node voltages:
- **Node 1:** $\left(\frac{1}{9} + \frac{1}{20} + \frac{1}{20}\right)V_1 - \frac{1}{20}V_2 - \frac{1}{20}V_3 = -2 \implies 0.2111 V_1 - 0.05 V_2 - 0.05 V_3 = -2$
- **Node 2:** $-0.05 V_1 + \left(\frac{1}{20} + \frac{1}{18} + \frac{1}{20}\right)V_2 - 0.05 V_3 = 0 \implies -0.05 V_1 + 0.1556 V_2 - 0.05 V_3 = 0$
- **Node 3:** $-0.05 V_1 - 0.05 V_2 + \left(\frac{1}{20} + \frac{1}{20} + \frac{1}{4}\right)V_3 = \frac{16}{4} \implies -0.05 V_1 - 0.05 V_2 + 0.35 V_3 = 4$
Augmented matrix $\left[\begin{array}{ccc|c} 0.21111 & -0.05 & -0.05 & -2 \\ -0.05 & 0.15556 & -0.05 & 0 \\ -0.05 & -0.05 & 0.35 & 4 \end{array}\right]$:
- **Col 1** ($R_1/0.21111$, eliminate $R_2, R_3$): $\left[\begin{array}{ccc|c} 1 & -0.23684 & -0.23684 & -9.47368 \\ 0 & 0.14371 & -0.06184 & -0.47368 \\ 0 & -0.06184 & 0.33816 & 3.52632 \end{array}\right]$
- **Col 2** ($R_2/0.14371$, eliminate $R_1, R_3$): $\left[\begin{array}{ccc|c} 1 & 0 & -0.33876 & -10.25432 \\ 0 & 1 & -0.43032 & -3.29603 \\ 0 & 0 & 0.31155 & 3.32248 \end{array}\right]$
- **Col 3** ($R_3/0.31155$, eliminate $R_1, R_2$): $\left[\begin{array}{ccc|c} 1 & 0 & 0 & -6.64163 \\ 0 & 1 & 0 & 1.29306 \\ 0 & 0 & 1 & 10.66449 \end{array}\right]$
- **Solution:** $V_1 = \mathbf{-6.642\text{ V}}$, $V_2 = \mathbf{1.293\text{ V}}$, $V_3 = \mathbf{10.664\text{ V}}$.

#### 19. **(p. 50, Q. 8(a) — 2005 Regular Exam (EEE-251C))** Use the Gauss-Jordan elimination method (with pivoting) to solve the following system working to 4 decimal places.
$$0.737 x_1 - 5.424 x_2 + 1.013 x_3 = -4.256$$
$$3.494 x_1 + 2.203 x_2 + 0.785 x_3 = \text{[faded] } 443$$
$$0.954 x_1 - 1.523 x_2 + 4.\text{[faded]} x_3 = \text{[faded]}$$
*(Note: several middle-right digits in rows 2 and 3 are faded in the original scan.)*

- **Procedure with Partial Pivoting:**
  1. Swap Row 1 and Row 2 since $|3.494| > |0.954| > |0.737|$.
  2. Divide new Row 1 by $3.494$ and eliminate $x_1$ from Rows 2 and 3.
  3. Pivot on largest $|a_{22}|, |a_{32}|$, normalize Row 2, eliminate $x_2$ from Rows 1 and 3.
  4. Normalize Row 3 and eliminate $x_3$ from Rows 1 and 2 to read $[I \mid \mathbf{x}]$ directly.
  *(Exact numerical values depend on the faded digits in rows 2–3.)*

#### 20. **(p. 51, (b) — 2003 Semester Exam (EEE-251C))** Solve the equations using the Gauss elimination method.
$$x_1 + x_2 + x_3 = 6$$
$$3x_1 + 2x_2 + 4x_3 = 20$$
$$2x_1 + x_2 + 3x_3 = 13$$

Forward elimination:
- $R_2 \leftarrow R_2 - 3R_1 \implies -x_2 + x_3 = 2$
- $R_3 \leftarrow R_3 - 2R_1 \implies -x_2 + x_3 = 1$
- $R_3 \leftarrow R_3 - R_2 \implies \mathbf{0 = -1}$ (**contradiction!**).
- **Conclusion:** $\det(A) = 0$; the system is **singular and inconsistent** (no solution exists).

#### 21. **(p. 62, Q. 3(a) — 1998 Semester Exam (EEE 251C, 96... Series))** Explain Gauss elimination method of solving simultaneous equations. What are its limitations? How could the limitations be overcome?

- **Method:** → *See Q.10.*
- **Limitations:** (1) Division by zero when pivot $a_{kk} = 0$, (2) Round-off error amplification when $|a_{kk}|$ is very small, (3) Poor accuracy for ill-conditioned systems.
- **Remedies:** Use **partial pivoting** (swap rows for largest $|a_{pk}|$), **scaling**, and **double-precision** arithmetic.

---

### **LU Decomposition & Matrix Inversion**

> [!abstract]- Core Concepts: LU Decomposition & Matrix Inversion
> - **LU Decomposition:** Factor $A = LU$ where $L$ is unit lower triangular ($l_{ii}=1$) and $U$ is upper triangular (from Gauss elimination, with multipliers $l_{ik} = m_{ik}$).
> - **Solving $A\mathbf{x} = \mathbf{b}$:**
>   1. Forward substitution: $L\mathbf{d} = \mathbf{b}$
>   2. Back substitution: $U\mathbf{x} = \mathbf{d}$
> - **Matrix Inversion $A^{-1}$:** Solve $A\mathbf{x}_j = \mathbf{e}_j$ for each unit basis vector $\mathbf{e}_j$ ($j = 1, \dots, n$) using the same $L$ and $U$.

#### 22. **(p. 13, (b) — Topic 4: Systems of Linear Algebraic Equations (Series 21))** The following system of equations is designed to determine concentrations (the $C$'s in $\text{g/m}^3$) in a series of coupled reactors as a function of the amount of mass input to each reator (the right-hand sides in $\text{g/day}$).
$$15C_1 - 3C_2 - C_3 = 3300$$
$$-3C_1 + 18C_2 - 6C_3 = 1200$$
$$-4C_1 - C_2 + 12C_3 = 2400$$
Using LU decomposition with Gauss elimination determine the matrix inverse.

Factor $A = LU$ via Gauss elimination multipliers ($m_{21} = \frac{-3}{15} = -0.2$, $m_{31} = \frac{-4}{15} = -0.26667$, $m_{32} = \frac{-1.8}{17.4} = -0.10345$):
$$L = \begin{bmatrix} 1 & 0 & 0 \\ -0.2 & 1 & 0 \\ -0.26667 & -0.10345 & 1 \end{bmatrix}, \qquad U = \begin{bmatrix} 15 & -3 & -1 \\ 0 & 17.4 & -6.2 \\ 0 & 0 & 11.09195 \end{bmatrix}$$
Solve $L\mathbf{d}_j = \mathbf{e}_j$ (forward sub) and $U\mathbf{x}_j = \mathbf{d}_j$ (back sub) for each column $j = 1, 2, 3$:
- **Col 1 ($\mathbf{e}_1 = [1,0,0]^T$):** $\mathbf{d}_1 = [1,\ 0.2,\ 0.28736]^T \implies \mathbf{x}_1 = [0.07254,\ 0.02073,\ 0.02591]^T$
- **Col 2 ($\mathbf{e}_2 = [0,1,0]^T$):** $\mathbf{d}_2 = [0,\ 1,\ 0.10345]^T \implies \mathbf{x}_2 = [0.01278,\ 0.06079,\ 0.00933]^T$
- **Col 3 ($\mathbf{e}_3 = [0,0,1]^T$):** $\mathbf{d}_3 = [0,\ 0,\ 1]^T \implies \mathbf{x}_3 = [0.01244,\ 0.03212,\ 0.09016]^T$
$$A^{-1} = \begin{bmatrix} 0.07254 & 0.01278 & 0.01244 \\ 0.02073 & 0.06079 & 0.03212 \\ 0.02591 & 0.00933 & 0.09016 \end{bmatrix}$$

#### 23. **(p. 28, (b) — 2022 Odd Semester (EEE 3109))** Explain LU decomposition technique to solve linear systems of equations.
*(Exact duplicate also on: p. 14, (b) (Topic 4: Systems of Linear Algebraic Equations (Series 19)))*

1. Decompose $A = LU$, where $L$ stores the Gauss elimination multipliers below the diagonal (with $1$'s on the diagonal) and $U$ is the resulting upper-triangular matrix.
2. Substitute $A\mathbf{x} = LU\mathbf{x} = \mathbf{b}$. Let $U\mathbf{x} = \mathbf{d}$.
3. Solve $L\mathbf{d} = \mathbf{b}$ by **forward substitution**, then solve $U\mathbf{x} = \mathbf{d}$ by **back substitution**.
4. *Advantage:* Once $L, U$ are found, any new $\mathbf{b}$ is solved in $O(n^2)$ time.

#### 24. **(p. 48, (b) [Q.7(b)] — 2006 Semester Exam (EEE 251))** Solve the equations,
$$2x + 3y + z = 9,\ x + 2y + 3z = 6,\ 3x + y + 2z = 8\text{ by the LU decomposition method.}$$

Factor $A = LU$ with multipliers $m_{21} = \frac{1}{2} = 0.5$, $m_{31} = \frac{3}{2} = 1.5$, $m_{32} = \frac{-3.5}{0.5} = -7$:
$$L = \begin{bmatrix} 1 & 0 & 0 \\ 0.5 & 1 & 0 \\ 1.5 & -7 & 1 \end{bmatrix}, \qquad U = \begin{bmatrix} 2 & 3 & 1 \\ 0 & 0.5 & 2.5 \\ 0 & 0 & 18 \end{bmatrix}$$
- **Forward sub ($L\mathbf{d} = [9, 6, 8]^T$):** $d_1 = 9$; $\ 0.5(9) + d_2 = 6 \implies d_2 = 1.5$; $\ 1.5(9) - 7(1.5) + d_3 = 8 \implies d_3 = 5$.
- **Back sub ($U\mathbf{x} = [9, 1.5, 5]^T$):** $18z = 5 \implies z = \frac{5}{18} = \mathbf{0.2778}$; $\ 0.5y + 2.5(\frac{5}{18}) = 1.5 \implies y = \frac{29}{18} = \mathbf{1.6111}$; $\ 2x + 3(\frac{29}{18}) + \frac{5}{18} = 9 \implies x = \frac{35}{18} = \mathbf{1.9444}$.

#### 25. **(p. 69, 2 & 3 — Class test #2, EEE' 20 (B) (05/06/2024))** The node voltage equations for a linear circuit are given as follows:
$$9x + 3y + z = 13$$
$$-6x + 8z = 2$$
$$2x + 5y - z = 6$$
2. Form $L$ & $U$ matrices for the system matrix of the above set of equations.
3. Find the inverse of the system matrix $A$ of the above set of equations by LU decomposition and verify your result using $A^{-1}A = I$.

- **2. $L$ and $U$ matrices** (multipliers $m_{21} = \frac{-6}{9} = -\frac{2}{3}$, $m_{31} = \frac{2}{9}$, $m_{32} = \frac{13/3}{2} = \frac{13}{6}$):
  $$L = \begin{bmatrix} 1 & 0 & 0 \\ -2/3 & 1 & 0 \\ 2/9 & 13/6 & 1 \end{bmatrix}, \qquad U = \begin{bmatrix} 9 & 3 & 1 \\ 0 & 2 & 26/3 \\ 0 & 0 & -20 \end{bmatrix}$$
- **3. Inverse $A^{-1}$** (solving $L\mathbf{d}_j = \mathbf{e}_j$ and $U\mathbf{x}_j = \mathbf{d}_j$):
  - Col 1: $\mathbf{d}_1 = [1,\ 0.66667,\ -1.66667]^T \implies \mathbf{x}_1 = [0.11111,\ -0.02778,\ 0.08333]^T$
  - Col 2: $\mathbf{d}_2 = [0,\ 1,\ -2.16667]^T \implies \mathbf{x}_2 = [-0.02222,\ 0.03056,\ 0.10833]^T$
  - Col 3: $\mathbf{d}_3 = [0,\ 0,\ 1]^T \implies \mathbf{x}_3 = [-0.06667,\ 0.21667,\ -0.05000]^T$
  $$A^{-1} = \begin{bmatrix} 0.11111 & -0.02222 & -0.06667 \\ -0.02778 & 0.03056 & 0.21667 \\ 0.08333 & 0.10833 & -0.05000 \end{bmatrix}$$
  Multiplying $A^{-1}A$ yields $\begin{bmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix} = I$ (verified).

---

### **Iterative Methods (Jacobi & Gauss-Seidel)**

> [!abstract]- Core Concepts: Iterative Methods (Jacobi, Gauss-Seidel, SOR)
> - **Jacobi Method:** Uses **old** values from iteration $k$ for all updates:
>   $$x_i^{(k+1)} = \frac{1}{a_{ii}}\left(b_i - \sum_{j \ne i} a_{ij}x_j^{(k)}\right)$$
> - **Gauss-Seidel (GS) Method:** Uses **latest** updated values immediately within the same iteration:
>   $$x_i^{(k+1)} = \frac{1}{a_{ii}}\left(b_i - \sum_{j < i} a_{ij}x_j^{(k+1)} - \sum_{j > i} a_{ij}x_j^{(k)}\right)$$
> - **Successive Over-Relaxation (SOR):** $x_i^{(k+1)} = \omega x_{i,\text{GS}}^{(k+1)} + (1-\omega)x_i^{(k)}$ ($1 < \omega < 2$ for over-relaxation).
> - **Sufficient Convergence Criterion (Strict Diagonal Dominance):**
>   $$|a_{ii}| > \sum_{j \ne i} |a_{ij}| \quad \forall\, i$$

#### 26. **(p. 3, (19) — Theory Questions EEE 3109)** What is the condition to coverage [converge] the Jacobi and Gauss-Seidal methods to solve linear system of equations.

- **Sufficient Condition (Diagonal Dominance):** A system is guaranteed to converge if the coefficient matrix $A$ is **strictly diagonally dominant**:
  $$|a_{ii}| > \sum_{j=1, j \ne i}^{n} |a_{ij}| \quad \text{for every row } i$$
- **Necessary & Sufficient Condition:** The spectral radius $\rho(T) < 1$ (all eigenvalues of the iteration matrix $T$ have magnitude $< 1$).

#### 27. **(p. 5, (34) — Theory Questions EEE 3109)** Algorithm of gauss-seidel method to solve system of linear eqns.

1. Reorder rows (if needed) so $A$ is diagonally dominant ($|a_{ii}| > \sum_{j\ne i}|a_{ij}|$).
2. Choose initial guess $\mathbf{x}^{(0)} = [0, 0, \dots, 0]^T$ and tolerance $\epsilon_s$.
3. For each iteration $k = 1, 2, \dots$:
   - For $i = 1$ to $n$:
     $$x_i^{\text{new}} = \frac{1}{a_{ii}}\left(b_i - \sum_{j < i} a_{ij} x_j^{\text{new}} - \sum_{j > i} a_{ij} x_j^{\text{old}}\right)$$
   - Compute max relative approximate error $\epsilon_{\max} = \max_i \left|\frac{x_i^{\text{new}} - x_i^{\text{old}}}{x_i^{\text{new}}}\right| \times 100\%$.
   - If $\epsilon_{\max} < \epsilon_s$, stop.

#### 28. **(p. 13, Q.3. (a) — Topic 4: Systems of Linear Algebraic Equations (Series 21))** Derive necessary convergence criterion for the Gauss-Seidel method of solving linear algebraic equations. *(Note: preceded in original by struck-through text: "Briefly explain the necessity of pivoting in the naive Gauss elimination method.")*

For a $2 \times 2$ system $a_{11}x_1 + a_{12}x_2 = b_1$, $a_{21}x_1 + a_{22}x_2 = b_2$, the error $\epsilon^{(k)} = x - x^{(k)}$ satisfies:
$$\epsilon_1^{(k+1)} = -\frac{a_{12}}{a_{11}}\epsilon_2^{(k)}, \qquad \epsilon_2^{(k+1)} = -\frac{a_{21}}{a_{22}}\epsilon_1^{(k+1)} = \frac{a_{12}a_{21}}{a_{11}a_{22}}\epsilon_2^{(k)}$$
For errors to decay ($\lim_{k\to\infty} \epsilon^{(k)} = 0$), we need $\left|\frac{a_{12}a_{21}}{a_{11}a_{22}}\right| < 1$. In general, writing $A = D - L - U$, the GS iteration matrix is $T_{\text{GS}} = (D-L)^{-1}U$, which converges iff $\rho(T_{\text{GS}}) < 1$ (guaranteed by strict diagonal dominance $|a_{ii}| > \sum_{j\ne i}|a_{ij}|$).

#### 29. **(p. 14, (c) — Topic 4: Systems of Linear Algebraic Equations (Series 20))** Solve the system of equations for currents $I_1$, $I_2$ & $I_3$ using Successive over-relaxation method having relaxation factor $1.4$. Consider the problem stated in Question 3(b). *(Refers to the circuit and parameters in Q.3(b) on p. 13.)*

Using the system from Q.14 ($8I_1 - 3I_2 - 2I_3 = 5$, $-3I_1 + 8I_2 - 2I_3 = 5$, $-2I_1 - 2I_2 + 6I_3 = 0$) with $\omega = 1.4$, $1-\omega = -0.4$, and $\mathbf{I}^{(0)} = [0, 0, 0]^T$:
- Update formulas: $I_1^{(k+1)} = 1.4\left(\frac{5+3I_2^{(k)}+2I_3^{(k)}}{8}\right) - 0.4 I_1^{(k)}$, $\ I_2^{(k+1)} = 1.4\left(\frac{5+3I_1^{(k+1)}+2I_3^{(k)}}{8}\right) - 0.4 I_2^{(k)}$, $\ I_3^{(k+1)} = 1.4\left(\frac{2I_1^{(k+1)}+2I_2^{(k+1)}}{6}\right) - 0.4 I_3^{(k)}$.
- **Iter 1:** $I_1 = 1.4(\frac{5}{8}) = 0.8750$, $\ I_2 = 1.4(\frac{5+3(0.8750)}{8}) = 1.3344$, $\ I_3 = 1.4(\frac{2(0.8750)+2(1.3344)}{6}) = 1.0310\text{ A}$
- **Iter 2:** $I_1 = 1.4(\frac{5+3(1.3344)+2(1.0310)}{8}) - 0.4(0.8750) = 1.5864$, $\ I_2 = 1.5350$, $\ I_3 = 1.0442\text{ A}$
- **Iter 3:** $I_1 = 1.4118,\ I_2 = 1.3677,\ I_3 = 0.8794\text{ A}$
- **Iter 4:** $I_1 = \mathbf{1.3361},\ I_2 = \mathbf{1.3372},\ I_3 = \mathbf{0.8958\text{ A}}$ (converges to $[1.3636, 1.3636, 0.9091]\text{ A}$).

#### 30. **(p. 15, (c) — Topic 4: Systems of Linear Algebraic Equations (Series 18))** Solve the following system of equations using Gauss-Seidal method.
$$9x_1 + 2x_2 + 4x_3 = 20$$
$$x_1 + 10x_2 + 4x_3 = 6$$
$$2x_1 - 4x_2 + 10x_3 = -15$$
Conduct three iterations. Calculate the maximum absolute relative approximate error at the end of each iteration.

Update formulas ($x_1 = \frac{20 - 2x_2 - 4x_3}{9}$, $x_2 = \frac{6 - x_1 - 4x_3}{10}$, $x_3 = \frac{-15 - 2x_1 + 4x_2}{10}$), starting $\mathbf{x}^{(0)} = [0, 0, 0]^T$:
- **Iter 1:** $x_1 = \frac{20}{9} = 2.2222$, $x_2 = \frac{6 - 2.2222}{10} = 0.3778$, $x_3 = \frac{-15 - 2(2.2222) + 4(0.3778)}{10} = -1.7933$ $\rightarrow \max|\epsilon_a| = \mathbf{100\%}$
- **Iter 2:** $x_1 = \frac{20 - 2(0.3778) - 4(-1.7933)}{9} = 2.9353$, $x_2 = \frac{6 - 2.9353 - 4(-1.7933)}{10} = 1.0238$, $x_3 = \frac{-15 - 2(2.9353) + 4(1.0238)}{10} = -1.6775$ $\rightarrow \max|\epsilon_a| = \left|\frac{1.0238 - 0.3778}{1.0238}\right|\times 100\% = \mathbf{63.10\%}$
- **Iter 3:** $x_1 = \frac{20 - 2(1.0238) - 4(-1.6775)}{9} = \mathbf{2.7403}$, $x_2 = \frac{6 - 2.7403 - 4(-1.6775)}{10} = \mathbf{0.9970}$, $x_3 = \frac{-15 - 2(2.7403) + 4(0.9970)}{10} = \mathbf{-1.6493}$ $\rightarrow \max|\epsilon_a| = \left|\frac{2.7403 - 2.9353}{2.7403}\right|\times 100\% = \mathbf{7.12\%}$.

#### 31. **(p. 26, (c) — 2023 Odd Semester (EEE 3109))** Solve the system of equations for currents $I_1$, $I_2$ & $I_3$ using Successive over-relaxation method having relaxation factor $1.4$. Consider the problem stated in Question 3(b). *(Refers to the circuit and parameters in Q.3(b) on p. 26.)*

→ *Exact duplicate of Q.29 above — see answer to Q.29.*

#### 32. **(p. 26, Q. 2(a) — 2023 Odd Semester (EEE 3109))** The node voltage equations of a four node resistive circuit are given as:
$$-4v_1 + v_2 + v_3 + v_4 = -2$$
$$v_1 - 3v_2 + v_3 = 3$$
$$v_1 + v_2 - 4v_3 + v_4 = -1$$
$$v_1 + v_3 - 2v_4 = 1$$
Is the system's solution guaranteed by the Gauss-Seidel method? If yes then solve for the node voltages using the Gauss-Seidel method; Otherwise, solve using the Gauss elimination method.
*(Exact duplicate also on: p. 13, Q. 2(a) / Q.3(a) (Topic 4: Systems of Linear Algebraic Equations (Series 20)))*

- **Diagonal Dominance Check:**
  - Row 1: $|-4| = 4 > 1+1+1 = 3$ (✓)
  - Row 2: $|-3| = 3 > 1+1 = 2$ (✓)
  - Row 3: $|-4| = 4 > 1+1+1 = 3$ (✓)
  - Row 4: $|-2| = 2 = 1+1 = 2$ (weakly diagonally dominant; all rows $\ge$ and 3 rows strictly $>$, irreducible $\implies$ **Yes, convergence is guaranteed!**).
- **Gauss-Seidel Iterations** ($v_1 = \frac{2 + v_2 + v_3 + v_4}{4}$, $v_2 = \frac{v_1 + v_3 - 3}{3}$, $v_3 = \frac{1 + v_1 + v_2 + v_4}{4}$, $v_4 = \frac{v_1 + v_3 - 1}{2}$, start $\mathbf{v}^{(0)} = [0,0,0,0]^T$):
  - **Iter 1:** $v_1 = 0.5000,\ v_2 = -0.8333,\ v_3 = 0.1667,\ v_4 = -0.1667$
  - **Iter 2:** $v_1 = 0.2917,\ v_2 = -0.8472,\ v_3 = 0.0694,\ v_4 = -0.3194$
  - **Iter 3:** $v_1 = 0.2257,\ v_2 = -0.9016,\ v_3 = 0.0012,\ v_4 = -0.3866$
  - **Iter 4:** $v_1 = 0.1782,\ v_2 = -0.9402,\ v_3 = -0.0371,\ v_4 = -0.4294$
  - **Converged Solution:** $v_1 = \mathbf{0.1\text{ V}}$, $v_2 = \mathbf{-1.0\text{ V}}$, $v_3 = \mathbf{-0.1\text{ V}}$, $v_4 = \mathbf{-0.5\text{ V}}$.

#### 33. **(p. 28, (c) — 2022 Odd Semester (EEE 3109))** **[figure Involved]** Obtain the node voltage equations from the following circuit and solve them by using Gauss-Seidel method.
*(Exact duplicate also on: p. 14, (c) (Topic 4: Systems of Linear Algebraic Equations (Series 19)))*

![[attachments/fig_p28_c.png]]

From the bridge circuit, all resistors are $10\ \Omega$, left source is $200\text{ V}$, right source is $100\text{ V}$.
Let $V_1 = 200\text{ V}$ (top-left), $V_4 = 100\text{ V}$ (top-right), with unknown center node $V_a$ and bottom node $V_b$:
- **KCL at $V_a$:** $\frac{V_a - 200}{10} + \frac{V_a - 100}{10} + \frac{V_a - V_b}{10} = 0 \implies 3V_a - V_b = 300$
- **KCL at $V_b$:** $\frac{V_b - 0}{10} + \frac{V_b - 0}{10} + \frac{V_b - V_a}{10} = 0 \implies -V_a + 3V_b = 0$
- **Gauss-Seidel Iterations** ($V_a = \frac{300 + V_b}{3}$, $V_b = \frac{V_a}{3}$, start $V_a^{(0)}=0, V_b^{(0)}=0$):
  - **Iter 1:** $V_a = \frac{300 + 0}{3} = 100.0000$, $V_b = \frac{100}{3} = 33.3333\text{ V}$
  - **Iter 2:** $V_a = \frac{300 + 33.3333}{3} = 111.1111$, $V_b = \frac{111.1111}{3} = 37.0370\text{ V}$
  - **Iter 3:** $V_a = 112.3457$, $V_b = 37.4486\text{ V}$
  - **Iter 4:** $V_a = 112.4829$, $V_b = 37.4943\text{ V}$ $\implies$ converges to $V_a = \mathbf{112.5\text{ V}}$, $V_b = \mathbf{37.5\text{ V}}$.

#### 34. **(p. 28, Q. 3(a) — 2022 Odd Semester (EEE 3109))** Show how the diagonal dominance of a system assures convergence of Jacobi and Gauss-Seidel method.
*(Exact duplicate also on: p. 14, Q.3. (a) (Topic 4: Systems of Linear Algebraic Equations (Series 19)))*

→ *Very similar to Q.26 and Q.28 above — see answer to Q.28.*

#### 35. **(p. 30, (b) — 2020 Odd Semester (EEE 3109))** Explain why Gauss-Seidel method converges faster than the Jacobi method?
*(Exact duplicate also on: p. 15, (b) (Topic 4: Systems of Linear Algebraic Equations (Series 17)))*

- **Jacobi** uses only values from the *previous* iteration $\mathbf{x}^{(k)}$ to compute every component of $\mathbf{x}^{(k+1)}$.
- **Gauss-Seidel** immediately uses the **newly updated** values $x_1^{(k+1)}, \dots, x_{i-1}^{(k+1)}$ within the same iteration, propagating corrections faster and typically cutting the required iterations roughly in half.

#### 36. **(p. 30, (c) — 2020 Odd Semester (EEE 3109))** **[figure Involved]** Solve for $i_1$, $i_2$ and $i_3$ by using Gauss - Seidel method.
*(Exact duplicate also on: p. 15, (c) (Topic 4: Systems of Linear Algebraic Equations (Series 17)))*

![[attachments/fig_p30_c_2.png]]

From the circuit: $20\text{ V}$ source (left), $4\ \Omega$ (mid-left), $6\ \Omega$ (top), $2\ \Omega$ (mid-bottom), $8\ \Omega$ (mid-right), and $10\,i_1$ dependent source (right):
- Mesh 1 (top, CW): $6i_1 + 8(i_1 - i_2) + 4(i_1 - i_3) = 0 \implies 18i_1 - 8i_2 - 4i_3 = 0$
- Mesh 2 (bottom-right, CW): $2(i_2 - i_3) + 8(i_2 - i_1) + 10i_1 = 0 \implies 2i_1 + 10i_2 - 2i_3 = 0$
- Mesh 3 (bottom-left, CW): $4(i_3 - i_1) + 2(i_3 - i_2) = 20 \implies -4i_1 - 2i_2 + 6i_3 = 20$
Gauss-Seidel update equations ($i_1 = \frac{8i_2 + 4i_3}{18}$, $i_2 = \frac{-2i_1 + 2i_3}{10}$, $i_3 = \frac{20 + 4i_1 + 2i_2}{6}$, start $\mathbf{i}^{(0)} = [0,0,0]^T$):
- **Iter 1:** $i_1 = 0$, $i_2 = 0$, $i_3 = \frac{20}{6} = 3.3333\text{ A}$
- **Iter 2:** $i_1 = \frac{4(3.3333)}{18} = 0.7407$, $i_2 = \frac{-2(0.7407)+2(3.3333)}{10} = 0.5185$, $i_3 = \frac{20+4(0.7407)+2(0.5185)}{6} = 4.0000\text{ A}$
- **Iter 3:** $i_1 = 1.1193$, $i_2 = 0.5761$, $i_3 = 4.2716\text{ A}$
- **Iter 4:** $i_1 = 1.2053$, $i_2 = 0.6133$, $i_3 = 4.3413\text{ A}$
- **Converged Solution:** $i_1 = \mathbf{1.2500\text{ A}}$, $i_2 = \mathbf{0.6250\text{ A}}$, $i_3 = \mathbf{4.3750\text{ A}}$.

#### 37. **(p. 33, (b) — 2018 Odd Semester (EEE 3109))** Write the computational algorithm of Gauss-Seidal method to solve a system of linear algebraic equations.
*(Exact duplicate also on: p. 15, (b) (Topic 4: Systems of Linear Algebraic Equations (Series 15)))*

→ *Exact duplicate of Q.27 above — see answer to Q.27.*

#### 38. **(p. 35, (c) — 2017 Odd Semester (EEE 3109))** **[figure Involved]** Find $i_1, i_2$, and $i_3$ for the following circuit by using Gauss-Seidel method.

![[attachments/fig_p35_c_2.png]]

From the 3-mesh circuit:
- Mesh 1 (top, CW): $10i_1 + 2(i_1 - i_2) = 6 \implies 12i_1 - 2i_2 = 6$
- Mesh 2 (bottom-left, CW): $4i_2 + 2(i_2 - i_1) + 1(i_2 - i_3) = -8 \implies -2i_1 + 7i_2 - i_3 = -8$
- Mesh 3 (bottom-right, CW): $5i_3 + 1(i_3 - i_2) = 8 - 6 \implies -i_2 + 6i_3 = 2$
Gauss-Seidel update equations ($i_1 = \frac{6 + 2i_2}{12}$, $i_2 = \frac{-8 + 2i_1 + i_3}{7}$, $i_3 = \frac{2 + i_2}{6}$, start $\mathbf{i}^{(0)} = [0,0,0]^T$):
- **Iter 1:** $i_1 = \frac{6}{12} = 0.5000$, $i_2 = \frac{-8 + 2(0.5)}{7} = -1.0000$, $i_3 = \frac{2 - 1}{6} = 0.1667\text{ A}$
- **Iter 2:** $i_1 = \frac{6 + 2(-1)}{12} = 0.3333$, $i_2 = \frac{-8 + 2(0.3333) + 0.1667}{7} = -1.0238$, $i_3 = \frac{2 - 1.0238}{6} = 0.1627\text{ A}$
- **Iter 3:** $i_1 = \mathbf{0.3294\text{ A}}$, $i_2 = \mathbf{-1.0255\text{ A}}$, $i_3 = \mathbf{0.1624\text{ A}}$ (exact: $[0.3291, -1.0256, 0.1624]\text{ A}$).

#### 39. **(p. 37, (b) — 2016 Odd Semester (EEE 3109))** **[figure Involved]** Determine the currents for the circuit using iterative method.

![[attachments/fig_p37_b.png]]

From the 3-mesh circuit ($20\text{ V}$ left source, $6\ \Omega$ top, $4\ \Omega$ & $8\ \Omega$ middle, $2\ \Omega$ & $5\ \Omega$ bottom):
- Mesh 1 (top): $18I_1 - 4I_2 - 8I_3 = 0$
- Mesh 2 (bottom-left): $-4I_1 + 6I_2 - 2I_3 = 20$
- Mesh 3 (bottom-right): $-8I_1 - 2I_2 + 15I_3 = 0$
Gauss-Seidel update equations ($I_1 = \frac{4I_2 + 8I_3}{18}$, $I_2 = \frac{20 + 4I_1 + 2I_3}{6}$, $I_3 = \frac{8I_1 + 2I_2}{15}$, start $\mathbf{I}^{(0)} = [0,0,0]^T$):
- **Iter 1:** $I_1 = 0$, $I_2 = \frac{20}{6} = 3.3333$, $I_3 = \frac{2(3.3333)}{15} = 0.4444\text{ A}$
- **Iter 2:** $I_1 = \frac{4(3.3333)+8(0.4444)}{18} = 0.9383$, $I_2 = \frac{20+4(0.9383)+2(0.4444)}{6} = 4.1070$, $I_3 = 1.0480\text{ A}$
- **Iter 3:** $I_1 = 1.3784$, $I_2 = 4.6016$, $I_3 = 1.3487\text{ A}$
- **Iter 4:** $I_1 = 1.6220$, $I_2 = 4.8643$, $I_3 = 1.5136\text{ A}$
- **Converged Solution:** $I_1 = \mathbf{1.8519\text{ A}}$, $I_2 = \mathbf{5.1852\text{ A}}$, $I_3 = \mathbf{1.6790\text{ A}}$.

#### 40. **(p. 45, Q. 3(a) — 2007 Regular Exam (EEE-251))** Show how the diagonal dominance of a system assures convergence of Gauss-Seidal method. Discuss LU decomposition technique.

→ *Very similar to Q.23 and Q.28 above — see answers to Q.28 (diagonal dominance) and Q.23 (LU decomposition).*

#### 41. **(p. 47, (c) — 2006 Semester Exam (EEE 251))** How will you accelerate the Gauss-Seidal method?

- Use **Successive Over-Relaxation (SOR)**:
  $$x_i^{(k+1)} = \omega\, x_{i,\text{GS}}^{(k+1)} + (1 - \omega)x_i^{(k)}$$
  with relaxation factor **$1 < \omega < 2$** (typically $1.2 \le \omega \le 1.6$), which extrapolates the Gauss-Seidel step to accelerate convergence.

#### 42. **(p. 50, (b) — 2005 Regular Exam (EEE-251C))** Use the Gauss-Seidal method to solve the following system of equation.
$$20x_1 + 2x_2 + 6x_3 = 28$$
$$x_1 + 20x_2 + 9x_3 = -23$$
$$2x_1 - 7x_2 - 20x_3 = -57$$

System is strictly diagonally dominant ($20 > 8$, $20 > 10$, $20 > 9$). Update formulas: $x_1 = \frac{28 - 2x_2 - 6x_3}{20}$, $x_2 = \frac{-23 - x_1 - 9x_3}{20}$, $x_3 = \frac{57 + 2x_1 - 7x_2}{20}$. Starting from $[0,0,0]^T$:
- **Iter 1:** $x_1 = \frac{28}{20} = 1.4000$, $x_2 = \frac{-23 - 1.4}{20} = -1.2200$, $x_3 = \frac{57 + 2(1.4) - 7(-1.22)}{20} = 3.4170$
- **Iter 2:** $x_1 = \frac{28 - 2(-1.22) - 6(3.417)}{20} = 0.4969$, $x_2 = \frac{-23 - 0.4969 - 9(3.417)}{20} = -2.7125$, $x_3 = \frac{57 + 2(0.4969) - 7(-2.7125)}{20} = 3.8491$
- **Iter 3:** $x_1 = 0.5165$, $x_2 = -2.9079$, $x_3 = 3.9194$
- **Converged Solution:** $x_1 = \mathbf{0.5148}$, $x_2 = \mathbf{-2.9453}$, $x_3 = \mathbf{3.9323}$.

#### 43. **(p. 50, (b) — 2005 Regular Exam (EEE-251C))** **[figure Involved]** Determine the currents $I_1$, $I_2$ and $I_3$ of the following circuit by using any suitable numerical technique.

![[attachments/fig_p50_b.png]]

From the ladder network ($10\text{ V}$ left, $5\text{ A}$ right, all resistors $10\ \Omega$):
- Using nodal/mesh analysis with $I_1, I_2, I_3$ as labeled in the diagram, write KCL/KVL at the 3 meshes/nodes and solve via Gauss-Seidel or Gauss elimination.

#### 44. **(p. 51, Q. 3(a) — 2003 Semester Exam (EEE-251C))** **[figure Involved]** A resistive load is being supplied from four different generators as shown in the following figure. Write down the voltage equations in terms of source currents and other given parameters. Solve the equations to determine the source currents by using Gauss-Seidel method upto three decimal places.

![[attachments/fig_p51_q_3_a.png]]

Let load node voltage be $V_L$, with generators $E_4=20\text{ V}, R_4=2\ \Omega$; $E_3=15\text{ V}, R_3=3\ \Omega$; $E_2=12\text{ V}, R_2=2\ \Omega$; $E_1=10\text{ V}, R_1=1\ \Omega$; and load $R_L = 10\ \Omega$:
- Load current $I_L = I_1 + I_2 + I_3 + I_4$, $V_L = I_L R_L = 10(I_1 + I_2 + I_3 + I_4)$.
- Branch equations:
  - $10 I_1 + 10 I_2 + 10 I_3 + 12 I_4 = 20$
  - $10 I_1 + 10 I_2 + 13 I_3 + 10 I_4 = 15$
  - $10 I_1 + 12 I_2 + 10 I_3 + 10 I_4 = 12$
  - $11 I_1 + 10 I_2 + 10 I_3 + 10 I_4 = 10$
- **Gauss-Seidel Iterations** ($I_1 = \frac{10-10(I_2+I_3+I_4)}{11}$, $I_2 = \frac{12-10(I_1+I_3+I_4)}{12}$, $I_3 = \frac{15-10(I_1+I_2+I_4)}{13}$, $I_4 = \frac{20-10(I_1+I_2+I_3)}{12}$, start $\mathbf{I}^{(0)} = [0,0,0,0]^T$):
  - **Iter 1:** $I_1 = 0.9091,\ I_2 = 0.2424,\ I_3 = 0.2681,\ I_4 = 0.4837\text{ A}$
  - **Iter 2:** $I_1 = 0.0053,\ I_2 = 0.3691,\ I_3 = 0.4938,\ I_4 = 0.9432\text{ A}$
  - **Iter 3:** $I_1 = -0.7328,\ I_2 = 0.4132,\ I_3 = 0.6742,\ I_4 = 1.3712\text{ A}$
  - **Converged Solution** ($V_L = \frac{20/2 + 15/3 + 12/2 + 10/1}{1/2 + 1/3 + 1/2 + 1/1 + 1/10} = 12.7397\text{ V}$):
    $I_4 = \mathbf{3.630\text{ A}}$, $I_3 = \mathbf{0.753\text{ A}}$, $I_2 = \mathbf{-0.370\text{ A}}$, $I_1 = \mathbf{-2.740\text{ A}}$.

#### 45. **(p. 54, (b) — 2002 Semester Exam (EEE251C, 2000 Series))** **[figure Involved]** A resistive load is being supplied from four batteries as shown in figure below. Write down the voltage equations in terms of source currents and other given parameters. Draw the flowchart that depicts the steps to solve the equations by a digital computer. Write a computer program to solve these equations for currents by using Gauss-Seidal method.

![[attachments/fig_p54_b_2.png]]

- **Equations & Currents:** → *Same circuit values as Q.44 above ($E_4=20, E_3=15, E_2=12, E_1=10\text{ V}$; $R_4=2, R_3=3, R_2=2, R_1=1, R_L=10\ \Omega$).*
- **Program:**
```python
I = [0.0, 0.0, 0.0, 0.0]  # I1, I2, I3, I4
for _ in range(100):
    I[0] = (10 - 10*(I[1] + I[2] + I[3])) / 11
    I[1] = (12 - 10*(I[0] + I[2] + I[3])) / 12
    I[2] = (15 - 10*(I[0] + I[1] + I[3])) / 13
    I[3] = (20 - 10*(I[0] + I[1] + I[2])) / 12
```

#### 46. **(p. 59, (b) — 2000 Regular Exam (EEE-251C, 98 Series))** Solve the following set of equations using Gauss-Seidal method. Show the result upto $6^{\text{th}}$ iterations.
$$6x_1 - 2x_2 + x_3 = 11$$
$$x_1 + 2x_2\ [\text{sign faded}]\ 5x_3 = [\text{sign faded}]\ 1$$
$$2x_1 + 7x_2 + 2x_3 = 5$$

- **Important Step:** Reorder rows so the matrix is **diagonally dominant**:
  1. Row 1: $6x_1 - 2x_2 + x_3 = 11$ ($|6| > 3$)
  2. Row 3 becomes Row 2: $2x_1 + 7x_2 + 2x_3 = 5$ ($|7| > 4$)
  3. Row 2 becomes Row 3: $x_1 + 2x_2 \pm 5x_3 = \pm 1$ ($|5| > 3$)
- Then iterate $x_1 = \frac{11+2x_2-x_3}{6}$, $x_2 = \frac{5-2x_1-2x_3}{7}$, $x_3 = \frac{\pm 1 - x_1 - 2x_2}{\pm 5}$ for 6 iterations.

#### 47. **(p. 60, Q. 3(a) — 1999 Semester Exam (EEE-251C, 97 Series))** **[figure Involved]** A three phase Y-connected induction motor is supplied from an unbalanced three phase source as shown in the figure. The equivalent circuit of each phase of the motor may be represented by a series combination of $R = 3\ \Omega$ and inductive reactance $X_L = 4\ \Omega$. Calculate the line currents by using any suitable numerical technique

![[attachments/fig_p60_q_3_a.png]]

- Phase impedance $Z = 3 + j4 = 5\angle 53.13^\circ\ \Omega$.
- Write KVL for the two independent loops using the unbalanced line-to-line voltages ($V_{ab}, V_{bc}, V_{ca}$) and $I_{L1} + I_{L2} + I_{L3} = 0$ (if 3-wire) or $V_{an}/Z, V_{bn}/Z, V_{cn}/Z$ (if 4-wire with neutral $N$ connected), then solve the resulting $2\times 2$ or $3\times 3$ complex linear system via Gauss elimination.

#### 48. **(p. 63, (b) — 1998 Semester Exam (EEE 251C, 96... Series))** **[figure Involved]** A resistive load is being supplied from four different generators as shown in the figure. Write down the voltage equations in terms of source currents and other given parameters. Solve the equations to determine the source currents by using (i) Gauss elimination method (ii) Gauss iterative method with accuracy upto three places after decimal. Comment on the difference in the results for the two different methods

![[attachments/fig_p63_b.png]]

→ *Same circuit topology and parameters as Q.44 above ($E_1=20, E_2=15, E_3=12, E_4=10\text{ V}$; $R_1=2, R_2=3, R_3=2, R_4=1, R_L=10\ \Omega$).*
- **Difference:** Gauss elimination gives the **exact** solution (up to round-off) in fixed steps; Gauss-Seidel/Gauss iterative approaches the same solution asymptotically and stops within the chosen decimal tolerance ($\pm 0.001\text{ A}$).

#### 49. **(p. 65, Q. 1 — CT#2 (A) (EEE 3109))** **[figure Involved]** Determine the currents of each loop for the circuit shown below.
Use successive over relaxation method having relaxation parameter as over relaxation. Stop computation when percentage error is less than $2\%$

![[attachments/fig_p65_q_1.png]]

From the bridge circuit ($100\text{ V}$ bottom source; resistors $15, 2, 8, 10, 5\ \Omega$):
- Top-left loop $I_1$: $(15 + 8 + 10)I_1 - 8I_2 - 10I_3 = 0 \implies 33I_1 - 8I_2 - 10I_3 = 0$
- Top-right loop $I_2$: $-8I_1 + (2 + 5 + 8)I_2 - 5I_3 = 0 \implies -8I_1 + 15I_2 - 5I_3 = 0$
- Bottom loop $I_3$: $-10I_1 - 5I_2 + (10 + 5)I_3 = 100 \implies -10I_1 - 5I_2 + 15I_3 = 100$
Using SOR with $\omega = 1.2$ ($I_1^{(k+1)} = 1.2\frac{8I_2+10I_3}{33} - 0.2I_1^{(k)}$, $I_2^{(k+1)} = 1.2\frac{8I_1+5I_3}{15} - 0.2I_2^{(k)}$, $I_3^{(k+1)} = 1.2\frac{100+10I_1+5I_2}{15} - 0.2I_3^{(k)}$, start $\mathbf{I}^{(0)} = [0,0,0]^T$):
- **Iter 1:** $I_1 = 0,\ I_2 = 0,\ I_3 = 1.2(\frac{100}{15}) = 8.0000\text{ A}$ ($\max|\epsilon_a| = 100\%$)
- **Iter 2:** $I_1 = 2.9091,\ I_2 = 5.0618,\ I_3 = 10.7520\text{ A}$ ($\max|\epsilon_a| = 100\%$)
- **Iter 3:** $I_1 = 4.8005,\ I_2 = 6.3608,\ I_3 = 12.2343\text{ A}$ ($\max|\epsilon_a| = 39.40\%$)
- **Iter 4:** $I_1 = 5.3391,\ I_2 = 7.0386,\ I_3 = 12.6399\text{ A}$ ($\max|\epsilon_a| = 10.09\%$)
- **Iter 5:** $I_1 = 5.5761,\ I_2 = 7.2169,\ I_3 = 12.8197\text{ A}$ ($\max|\epsilon_a| = 4.25\%$)
- **Iter 6:** $I_1 = \mathbf{5.6460\text{ A}},\ I_2 = \mathbf{7.2979\text{ A}},\ I_3 = \mathbf{12.8720\text{ A}}$ ($\max|\epsilon_a| = \mathbf{1.24\%} < 2\%$, Stops!).

#### 50. **(p. 66, Q. 1 — CT#2 (C) (EEE 3109))** **[figure Involved]** Solve the circuit for the currents in each wire using Successive over relaxation method. NB. $r = 1.4$

![[attachments/fig_p66_q_1.png]]

Set up mesh/nodal equations for the $110\text{ V}$ and $60\text{ V}$ sources and resistor grid ($5, 20, 5, 10, 5, 20, 60, 15, 60\ \Omega$), then apply SOR with $\omega = 1.4$: $x_i^{(k+1)} = 1.4 x_{i,\text{GS}}^{(k+1)} - 0.4 x_i^{(k)}$.

#### 51. **(p. 66, Q. 1 — CT#2 (A) (EEE 3109))** **[figure Involved]** Solve the circuit for the currents in each wire using Gauss-Seidel Method.

![[attachments/fig_p66_q_1_2.png]]

→ *Same circuit as Q.50 above — solve the mesh/nodal equations using standard Gauss-Seidel ($\omega = 1.0$).*

#### 52. **(p. 69, 1. — Class test #2, EEE' 20 (B) (05/06/2024))** The node voltage equations for a linear circuit are given as follows:
$$9x + 3y + z = 13$$
$$-6x + 8z = 2$$
$$2x + 5y - z = 6$$
1. Will the solution of the system of linear equations converge using the Gauss-Seidel Method? How do you know if it will converge or not?

- **Check Diagonal Dominance:** In the given order, Row 2 has $|a_{22}| = 0 < |-6| + |8| = 14$, so it would divide by zero!
- **Swap Row 2 and Row 3:**
  - Row 1: $9x + 3y + z = 13 \implies |9| > |3| + |1| = 4$ (✓)
  - Row 2: $2x + 5y - z = 6 \implies |5| > |2| + |-1| = 3$ (✓)
  - Row 3: $-6x + 0y + 8z = 2 \implies |8| > |-6| + |0| = 6$ (✓)
- **Conclusion:** **Yes, it will converge** after swapping Row 2 and Row 3, because the reordered matrix is **strictly diagonally dominant** (solution: $x = 1, y = 1, z = 1$).
