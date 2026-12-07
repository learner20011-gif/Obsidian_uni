

### EEE 3105 — System Modeling (QnA)

**Syllabus:** Transfer function, Signal flow graph, State-space, Transfer function to state variable and state variable to transfer function, Mathematical modeling of mechanical, electrical and electro-mechanical systems.

> **Questions:** [[Q System Modeling]]

  1, 2, 3, 5, 7, 9, 10, 12, 17, 57, 60, 61, 63, 65, 70, 72, 73, 75, 77, 78, 80, 81, 83, 84, 85, 86, 88, 89, 90, 91, 94, 95


---

### **Transfer Function & Block Diagram Reduction**

> [!abstract]- Core Concepts: Transfer Function & Block Diagram Reduction
> - **Transfer Function:** Ratio of Laplace transform of output to input with **all initial conditions set to zero**:
>   $$G(s) = \frac{C(s)}{R(s)}\Bigg|_{\text{IC}=0}$$
> - **Closed-Loop Transfer Function (Negative Feedback):**
>   $$T(s) = \frac{G(s)}{1 + G(s)H(s)}$$
>   When $H(s) = 1$ (unity feedback), the open-loop transfer function $G(s)H(s)$ equals the feedforward transfer function $G(s)$.
> - **Block Diagram Reduction Rules:**
>   - *Cascade:* $G_1, G_2 \to G_1 G_2$
>   - *Parallel:* $G_1 \pm G_2 \to G_1 \pm G_2$
>   - *Feedback loop:* $\frac{G}{1 \mp GH}$ ($-$ for positive feedback, $+$ for negative feedback)
>   - *Moving summing junction / pickoff point:* Multiply or divide by the bypassed block $G$ to preserve signal equivalence.

#### 1. **Page 2, Q.(02) (Handwritten Theory Questions List):** Derive the transfer function of a closed-loop system when the open loop transfer function is equal to the feedforward transfer function.

When the **open-loop transfer function** $G(s)H(s)$ equals the **feedforward transfer function** $G(s)$, the system has **unity feedback**, i.e., $H(s) = 1$.

- **Derivation:**
  1. Error signal: $E(s) = R(s) - B(s)$
  2. Feedback signal: $B(s) = H(s)C(s) = C(s)$ (since $H(s) = 1$)
  3. Output: $C(s) = G(s)E(s) = G(s)[R(s) - C(s)]$
  4. Rearranging: $C(s)[1 + G(s)] = G(s)R(s)$
  5. **Closed-loop transfer function:**
     $$T(s) = \frac{C(s)}{R(s)} = \frac{G(s)}{1 + G(s)}$$

#### 2. **Page 4, Q.(20) (Handwritten Theory Questions List):** What is transfer function?

The **transfer function** of a linear time-invariant (LTI) system is defined as the ratio of the Laplace transform of the output variable to the Laplace transform of the input variable, assuming **all initial conditions are zero**:
$$G(s) = \frac{\mathcal{L}[\text{Output}]}{\mathcal{L}[\text{Input}]}\Bigg|_{\text{IC}=0} = \frac{C(s)}{R(s)}$$

#### 3. **Page 5, Q.(29) (Handwritten Theory Questions List):** What assumption is made concerning initial conditions when dealing with transfer functions.

All **initial conditions are assumed to be zero** (i.e., the system is initially at rest: $y(0) = \dot{y}(0) = \dots = 0$ and $u(0) = \dot{u}(0) = \dots = 0$). This ensures the Laplace transform of derivatives $\mathcal{L}\{f^{(n)}(t)\} = s^n F(s)$ has no initial-condition offset terms, making $G(s)$ solely a property of the system.

#### 4. **Page 17, Row 2 (Question Analysis Table (Year 21)):** Determine the ratio $C(s)/R(s)$ for the following system using block diagram reduction method. **[figure Involved]**

![[attachments/fig_p17_row_2.png]]
#####  **Step-by-Step Block Diagram Reduction**

- **Step 1: Shift the takeoff point of $H_2$ after block $G_4$**
    
    - **Reasoning:** The $H_1$ and $H_2$ loops overlap. Moving the takeoff point of $H_2$ ahead of $G_4$ (to $C(s)$) separates the loops so they can be reduced one by one.
        
    - **Rule:** Moving a takeoff point past a block divides the branch gain by that block's transfer function.
        
    - **Result:** The feedback block $H_2$ becomes $\frac{H_2}{G_4}$.
        
- **Step 2: Reduce the inner feedback loop ($G_3, G_4, H_1$)**
    
    - **Cascade $G_3$ and $G_4$:**
        

$$G_{forward1} = G_3 G_4$$

- **Apply negative feedback formula** $\left(\frac{G}{1 + GH}\right)$:
    

$$G_{eq1} = \frac{G_3 G_4}{1 + G_3 G_4 H_1}$$

- **Step 3: Reduce the middle feedback loop ($G_2, G_{eq1}, \frac{H_2}{G_4}$)**
    
    - **Cascade $G_2$ and $G_{eq1}$:**
        

$$G_{forward2} = G_2 \cdot \frac{G_3 G_4}{1 + G_3 G_4 H_1} = \frac{G_2 G_3 G_4}{1 + G_3 G_4 H_1}$$

- **Apply negative feedback formula:**
    

$$G_{eq2} = \frac{\frac{G_2 G_3 G_4}{1 + G_3 G_4 H_1}}{1 + \left(\frac{G_2 G_3 G_4}{1 + G_3 G_4 H_1}\right)\left(\frac{H_2}{G_4}\right)}$$

- **Simplify by canceling $G_4$ in the denominator:**
    

$$G_{eq2} = \frac{\frac{G_2 G_3 G_4}{1 + G_3 G_4 H_1}}{1 + \frac{G_2 G_3 H_2}{1 + G_3 G_4 H_1}}$$

- **Multiply numerator and denominator by $(1 + G_3 G_4 H_1)$:**
    

$$G_{eq2} = \frac{G_2 G_3 G_4}{1 + G_3 G_4 H_1 + G_2 G_3 H_2}$$

- **Step 4: Reduce the outer feedback loop ($G_1, G_{eq2}, H_3$)**
    
    - **Cascade $G_1$ and $G_{eq2}$:**
        

$$G_{forward3} = G_1 \cdot \frac{G_2 G_3 G_4}{1 + G_3 G_4 H_1 + G_2 G_3 H_2} = \frac{G_1 G_2 G_3 G_4}{1 + G_3 G_4 H_1 + G_2 G_3 H_2}$$

- **Apply negative feedback formula for the overall transfer function:**
    

$$\frac{C(s)}{R(s)} = \frac{\frac{G_1 G_2 G_3 G_4}{1 + G_3 G_4 H_1 + G_2 G_3 H_2}}{1 + \left(\frac{G_1 G_2 G_3 G_4}{1 + G_3 G_4 H_1 + G_2 G_3 H_2}\right) H_3}$$

- **Multiply numerator and denominator by $(1 + G_3 G_4 H_1 + G_2 G_3 H_2)$:**
    

$$\frac{C(s)}{R(s)} = \frac{G_1 G_2 G_3 G_4}{1 + G_3 G_4 H_1 + G_2 G_3 H_2 + G_1 G_2 G_3 G_4 H_3}$$

##### **3. Final Transfer Function**

$$\frac{C(s)}{R(s)} = \frac{G_1 G_2 G_3 G_4}{1 + G_3 G_4 H_1 + G_2 G_3 H_2 + G_1 G_2 G_3 G_4 H_3}$$

- **Alternative Verification (Mason's Gain Formula):**
  - Forward path: $P_1 = G_1 G_2 G_3 G_4$ (touches all loops $\implies \Delta_1 = 1$).
  - Three negative feedback loops (all touching): $L_1 = -G_2 G_3 H_2$, $L_2 = -G_3 G_4 H_1$, $L_3 = -G_1 G_2 G_3 G_4 H_3$.
  - $\Delta = 1 - (L_1 + L_2 + L_3) = 1 + G_2 G_3 H_2 + G_3 G_4 H_1 + G_1 G_2 G_3 G_4 H_3$.
  - **Result:**
    $$\frac{C(s)}{R(s)} = \frac{P_1 \Delta_1}{\Delta} = \frac{G_1 G_2 G_3 G_4}{1 + G_2 G_3 H_2 + G_3 G_4 H_1 + G_1 G_2 G_3 G_4 H_3}$$

#### 5. **Page 33, Q.1(b) (RUET 2022 Odd Semester (SECTION-A)):** Prove that the output of the closed loop system clearly depends on both the closed-loop transfer function and the nature of the input. *(Exact duplicate also on: Page 9, Row 7b (Question Analysis Table (Year 19, SECTION-A)))*

For a closed-loop system with forward gain $G(s)$ and feedback $H(s)$, the closed-loop transfer function is:
$$T(s) = \frac{C(s)}{R(s)} = \frac{G(s)}{1 + G(s)H(s)}$$

Therefore, the Laplace transform of the output is:
$$C(s) = T(s) \cdot R(s) = \frac{G(s)}{1 + G(s)H(s)} R(s)$$

Taking the inverse Laplace transform:
$$c(t) = \mathcal{L}^{-1}\big\{T(s) \cdot R(s)\big\}$$

- **Dependence on $T(s)$:** The poles of $T(s)$ (roots of $1 + G(s)H(s) = 0$) determine the **transient/natural response** (stability, damping, speed).
- **Dependence on $R(s)$:** The poles of $R(s)$ (e.g., $1/s$ for step, $1/s^2$ for ramp) determine the **forced/steady-state response**.
Hence, $c(t)$ clearly depends on both the closed-loop transfer function and the nature of the input.

#### 6. **Page 33, Q.2(b) (RUET 2022 Odd Semester (SECTION-A)):** Determine the ratio $\frac{C(s)}{R(s)}$ for the following system using block diagram reduction method. **[figure Involved]** *(Exact duplicate also on: Page 14, Row 5 (Question Analysis Table (Year 19)))*

![[attachments/fig_p33_q_2_b.png]]

1. **Move the pickoff point of $H_1$ past $G_3$** (to the right of $G_3$, before the unity feedback pickoff):
   - Moving a pickoff point ahead of a block divides its branch gain by that block, so $H_1$ becomes $\frac{H_1}{G_3}$.
2. **Reduce the inner negative feedback loop ($G_2, G_3, H_2$):**
   - Cascade $G_2$ and $G_3$: $G_{23} = G_2 G_3$.
   - Apply negative feedback formula $\frac{G}{1 + GH}$:
     $$G_a = \frac{G_2 G_3}{1 + G_2 G_3 H_2}$$
3. **Reduce the positive feedback loop ($G_1, G_a, \frac{H_1}{G_3}$):**
   - Cascade $G_1$ and $G_a$: $G_1 G_a = \frac{G_1 G_2 G_3}{1 + G_2 G_3 H_2}$.
   - Apply positive feedback formula $\frac{G}{1 - GH}$:
     $$G_b = \frac{\frac{G_1 G_2 G_3}{1 + G_2 G_3 H_2}}{1 - \left(\frac{G_1 G_2 G_3}{1 + G_2 G_3 H_2}\right)\left(\frac{H_1}{G_3}\right)} = \frac{\frac{G_1 G_2 G_3}{1 + G_2 G_3 H_2}}{1 - \frac{G_1 G_2 H_1}{1 + G_2 G_3 H_2}} = \frac{G_1 G_2 G_3}{1 + G_2 G_3 H_2 - G_1 G_2 H_1}$$
4. **Reduce the outer unity negative feedback loop ($H = 1$):**
   $$\frac{C(s)}{R(s)} = \frac{G_b}{1 + G_b} = \frac{\frac{G_1 G_2 G_3}{1 + G_2 G_3 H_2 - G_1 G_2 H_1}}{1 + \frac{G_1 G_2 G_3}{1 + G_2 G_3 H_2 - G_1 G_2 H_1}} = \frac{G_1 G_2 G_3}{1 - G_1 G_2 H_1 + G_2 G_3 H_2 + G_1 G_2 G_3}$$

#### 7. **Page 36, Q.1(b) (RUET 2021 Odd Semester (SECTION-A)):** Derive the transfer function of a closed-loop system when the open-loop transfer function is equal to the feedforward transfer function. *(Exact duplicate also on: Page 12, Row 3 (b) (Question Analysis Table (Year 18)))*

→ *Very similar to Q.1 above — see answer to Q.1.*

#### 8. **Page 36, Q.2(b) (RUET 2021 Odd Semester (SECTION-A)):** Determine the ratio $C(s)/R(s)$ for the following system using block diagram reduction method. **[figure Involved]** *(Exact duplicate also on: Page 17, Row 4 (b) (p.17-18) (Question Analysis Table (Year 19)))*

![[attachments/fig_p36_q_2_b.png]]

1. **Reduce inner loop ($G_3, H_3$) and parallel/feedback paths via Mason's Gain Formula:**
   - Inner loop ($G_3, H_3$) gives $G_a = \frac{G_3}{1 + G_3 H_3}$. Because $H_4$ picks off after $G_2$ and $G_5$ picks off before $G_2$, identifying all paths and loops directly ensures no branch coupling is missed:
2. **Forward Paths:**
   - $P_1 = G_1 G_2 G_3$ (touches all loops $\implies \Delta_1 = 1$)
   - $P_2 = G_1 G_5$ (does not touch $L_1 = -G_3 H_3 \implies \Delta_2 = 1 - L_1 = 1 + G_3 H_3$)
   - $P_3 = G_6$ (does not touch $L_1 = -G_3 H_3 \implies \Delta_3 = 1 - L_1 = 1 + G_3 H_3$)
3. **Individual Loops:**
   - $L_1 = -G_3 H_3$, $\quad L_2 = -G_2 G_3 H_1$, $\quad L_3 = -G_1 G_2 H_4$
   - $L_4 = -G_1 G_2 G_3 H_2$, $\quad L_5 = -G_1 G_5 H_2$, $\quad L_6 = -G_6 H_2$
4. **Non-Touching Loop Pairs** ($L_1$ only involves $G_3, H_3$, so it does not touch $L_3, L_5, L_6$; no non-touching triples):
   - $(L_1, L_3) = G_1 G_2 G_3 H_3 H_4$
   - $(L_1, L_5) = G_1 G_3 G_5 H_2 H_3$
   - $(L_1, L_6) = G_3 G_6 H_2 H_3$
5. **Graph Determinant $\Delta$:**
   $$\Delta = 1 - \sum_{i=1}^6 L_i + (L_1 L_3 + L_1 L_5 + L_1 L_6)$$
   $$= 1 + G_3 H_3 + G_2 G_3 H_1 + G_1 G_2 H_4 + (G_1 G_2 G_3 + G_1 G_5 + G_6)H_2 + G_3 H_3(G_1 G_2 H_4 + G_1 G_5 H_2 + G_6 H_2)$$
6. **Transfer Function** ($T = \frac{P_1\Delta_1 + P_2\Delta_2 + P_3\Delta_3}{\Delta}$):
   $$\frac{C(s)}{R(s)} = \frac{G_1 G_2 G_3 + (G_1 G_5 + G_6)(1 + G_3 H_3)}{1 + G_3 H_3 + G_2 G_3 H_1 + G_1 G_2 H_4 + (G_1 G_2 G_3 + G_1 G_5 + G_6)H_2 + G_3 H_3(G_1 G_2 H_4 + G_1 G_5 H_2 + G_6 H_2)}$$

#### 9. **Page 38, Q.1(b) (RUET 2020 Odd Examination (SECTION-A)):** What is meant by automatic control? Prove that the output of the closed-loop system clearly depends on both the closed-loop transfer function and the nature of the input. *(Exact duplicate also on: Page 12, Row 5 (b) (Question Analysis Table (Year 17)))*

- **Automatic Control:** A control system that operates without continuous human intervention, using sensors and feedback to automatically compare the actual output with the desired reference and apply corrective action.
- **Proof:** → *See Q.5 above.*

#### 10. **Page 40, Q.2(a) (RUET 2018 Odd Semester (SECTION-A)):** Define transfer function. What assumption is made concerning initial conditions when dealing with transfer functions? *(Exact duplicate also on: Page 13, Row 2 (a) (Question Analysis Table (Year 15)))*

→ *Very similar to Q.2 and Q.3 above — see answers to Q.2 and Q.3.*

#### 11. **Page 43, Q.5(c) (RUET 2017 Odd Semester (SECTION-B)):** Reduce the following system to a single transfer function, $T(s) = C(s)/R(s)$. **[figure Involved]**

![[attachments/fig_p43_q_5_c.png]]

1. **Write the intermediate signal equations** (let $U_1(s)$ be the output of the first summer, and $U_2(s)$ be the output of the second summer before $G_2$):
   - $U_1(s) = R(s) - H(s)C(s)$
   - $U_2(s) = G_1(s)U_1(s) - G_4(s)C(s)$
   - $C(s) = G_2(s)U_2(s) + G_3(s)U_1(s)$
2. **Substitute $U_2(s)$ into $C(s)$:**
   $$C(s) = G_2(s)\big[G_1(s)U_1(s) - G_4(s)C(s)\big] + G_3(s)U_1(s) = \big[G_1(s)G_2(s) + G_3(s)\big]U_1(s) - G_2(s)G_4(s)C(s)$$
3. **Substitute $U_1(s) = R(s) - H(s)C(s)$:**
   $$C(s) = \big[G_1(s)G_2(s) + G_3(s)\big]\big[R(s) - H(s)C(s)\big] - G_2(s)G_4(s)C(s)$$
4. **Collect $C(s)$ terms on the left:**
   $$C(s)\big[1 + G_2(s)G_4(s) + G_1(s)G_2(s)H(s) + G_3(s)H(s)\big] = \big[G_1(s)G_2(s) + G_3(s)\big]R(s)$$
5. **Result:**
   $$T(s) = \frac{C(s)}{R(s)} = \frac{G_1(s)G_2(s) + G_3(s)}{1 + G_2(s)G_4(s) + G_1(s)G_2(s)H(s) + G_3(s)H(s)}$$

#### 12. **Page 45, Q.2(a) (RUET 2016 Odd Semester (SECTION-A)):** Prove that the output of the closed-loop system clearly depends on both the closed-loop transfer function and the nature of input. *(Exact duplicate also on: Page 8, Q.(45) (Handwritten Theory Questions List))*

→ *Very similar to Q.5 above — see answer to Q.5.*

#### 13. **Page 45, Q.4(b) (RUET 2016 Odd Semester (SECTION-A)):** Find the equivalent transfer function, $T(s) = \frac{C(s)}{R(s)}$, for the following system. **[figure Involved]**

![[attachments/fig_p45_q_4_b.png]]

*(Note: The bottom feedback block is partially clipped in the scan; let it be $H(s)$, or $H(s)=1$ if unity feedback.)*

1. **Inner parallel paths:**
   - Top branch: $s \cdot s = s^2$
   - Bottom branch (subtracted at summing junction): $-\frac{1}{s}$
   - Combined forward block: $G_{\text{inner}}(s) = s^2 - \frac{1}{s} = \frac{s^3 - 1}{s}$
2. **Inner negative feedback loop** (gain $1$ back to input summing junction):
   $$G_a(s) = \frac{G_{\text{inner}}(s)}{1 + G_{\text{inner}}(s)} = \frac{\frac{s^3 - 1}{s}}{1 + \frac{s^3 - 1}{s}} = \frac{s^3 - 1}{s + s^3 - 1} = \frac{s^3 - 1}{s^3 + s - 1}$$
3. **Cascade with $\frac{1}{s}$:**
   $$G_{\text{eq}}(s) = G_a(s)\cdot\frac{1}{s} = \frac{s^3 - 1}{s(s^3 + s - 1)} = \frac{s^3 - 1}{s^4 + s^2 - s}$$
4. **Outer negative feedback with $H(s)$:**
   $$T(s) = \frac{C(s)}{R(s)} = \frac{G_{\text{eq}}(s)}{1 + G_{\text{eq}}(s)H(s)} = \frac{\frac{s^3 - 1}{s^4 + s^2 - s}}{1 + \frac{s^3 - 1}{s^4 + s^2 - s}H(s)} = \frac{s^3 - 1}{s^4 + s^2 - s + (s^3 - 1)H(s)}$$
   *(If unity feedback $H(s) = 1$: $T(s) = \frac{s^3 - 1}{s^4 + s^3 + s^2 - s - 1}$.)*

#### 14. **Page 47, Q.2(c) (RUET 2015 3rd Year 5th Semester (SECTION-A)):** Obtain transfer functions $C(s)/R(s)$ and $C(s)/D(s)$ of the system shown in the following figure. **[figure Involved]**

![[attachments/fig_p47_q_2_c.png]]

1. **Finding $C(s)/R(s)$ (set $D(s) = 0$):**
   - From the diagram: $U(s) = G_f R(s) + G_c E(s)$, where $E(s) = R(s) - H C(s)$.
   - Substituting $E(s)$ into $U(s)$: $U(s) = (G_f + G_c)R(s) - G_c H C(s)$.
   - Output: $C(s) = G_1 G_p U(s) = G_1 G_p \big[(G_f + G_c)R(s) - G_c H C(s)\big]$.
   - Collecting $C(s)$ terms: $C(s)\big[1 + G_c G_1 G_p H\big] = (G_f + G_c) G_1 G_p R(s)$, which gives:
     $$\frac{C(s)}{R(s)} = \frac{(G_f + G_c) G_1 G_p}{1 + G_c G_1 G_p H}$$

2. **Finding $C(s)/D(s)$ (set $R(s) = 0$):**
   - With $R(s) = 0$, $E(s) = -H C(s)$, so $U(s) = G_c E(s) = -G_c H C(s)$.
   - Output: $C(s) = G_p \big[D(s) + G_1 U(s)\big] = G_p D(s) - G_c G_1 G_p H C(s)$.
   - Collecting $C(s)$ terms: $C(s)\big[1 + G_c G_1 G_p H\big] = G_p D(s)$, which gives:
     $$\frac{C(s)}{D(s)} = \frac{G_p}{1 + G_c G_1 G_p H}$$

#### 15. **Page 50, Q.2(b) (RUET 2014 3rd Year 6th Semester (SECTION-A)):** Find out the transfer function by using block diagram representation method. **[figure Involved]**

![[attachments/fig_p50_q_2_b.png]]

Setting disturbance $N(s) = 0$:
1. **Identify Forward Paths and Feedback Loops** (since $G_4$ feeds forward around $G_1 G_2 G_3$ and the outer unity negative feedback encloses $C(s)$, all loops touch both forward paths):
   - **Forward paths:** $P_1 = G_1 G_2 G_3$ ($\Delta_1 = 1$), $\quad P_2 = G_4$ ($\Delta_2 = 1$).
   - **Individual loops:**
     - $L_1 = -G_1 G_2 H_1$ (feedback from after $G_2$ to input summer)
     - $L_2 = -G_2 G_3 H_2$ (feedback from $C(s)$ to summer after $G_1$)
     - $L_3 = -G_1 G_2 G_3$ (outer unity negative feedback through $P_1$)
     - $L_4 = -G_4$ (outer unity negative feedback through $P_2$)
2. **Compute $\Delta$** (all loops touch at the $G_1$–$G_2$–$C(s)$ nodes, so no non-touching pairs):
   $$\Delta = 1 - (L_1 + L_2 + L_3 + L_4) = 1 + G_1 G_2 H_1 + G_2 G_3 H_2 + G_1 G_2 G_3 + G_4$$
3. **Transfer Function** ($T = \frac{P_1\Delta_1 + P_2\Delta_2}{\Delta}$):
   $$\frac{C(s)}{R(s)} = \frac{G_1 G_2 G_3 + G_4}{1 + G_1 G_2 H_1 + G_2 G_3 H_2 + G_1 G_2 G_3 + G_4}$$

#### 16. **Page 52, Q.3(a) (RUET 2013 3rd Year 6th Semester (SECTION A)):** Find out the transfer function $Y(s) = \frac{V(s)}{R(s)}$ by using block diagram simplification method **[figure Involved]**

![[attachments/fig_p52_q_3_a.png]]

→ *Exact same block diagram as Q.15 above (with $Y(s)$ as output and $N(s)=0$) — see answer to Q.15:*
$$\frac{Y(s)}{R(s)} = \frac{G_1 G_2 G_3 + G_4}{1 + G_1 G_2 H_1 + G_2 G_3 H_2 + G_1 G_2 G_3 + G_4}$$

#### 17. **Page 58, Q1 (CT#01 on EEE 3105):** Prove that the output of the closed-loop system clearly depends on both the closed-loop transfer function and the nature of the input.

→ *Very similar to Q.5 above — see answer to Q.5.*

#### 18. **Page 65, Q.1 (CT-02 (20 Series, C-Section)):** Findout Transfer function $Y/R$ by block diagram representation method **[figure Involved]**

![[attachments/fig_p65_q_1.png]]

→ *Exact same block diagram as Q.15 above — see answer to Q.15:*
$$\frac{Y(s)}{R(s)} = \frac{G_1 G_2 G_3 + G_4}{1 + G_1 G_2 H_1 + G_2 G_3 H_2 + G_1 G_2 G_3 + G_4}$$

---

### **Signal Flow Graph & Mason's Gain Formula**

> [!abstract]- Core Concepts: Signal Flow Graph & Mason's Gain Formula
> - **Signal Flow Graph (SFG):** A graphical representation of a set of linear algebraic equations using **nodes** (variables) and **directed branches** (gains).
> - **Key Definitions:**
>   - *Forward Path:* A path from input node to output node without visiting any node twice.
>   - *Feedback Loop:* A closed path starting and ending at the same node without repeating any other node.
>   - *Self-Loop:* A feedback loop consisting of a single branch starting and ending at the same node.
>   - *Non-Touching Loops:* Loops that share no common nodes.
>   - *Mixed Node:* A node having both incoming and outgoing branches.
> - **Mason's Gain Formula:**
>   $$T = \frac{C(s)}{R(s)} = \frac{1}{\Delta} \sum_{k} P_k \Delta_k$$
>   where:
>   - $P_k$ = gain of the $k^{\text{th}}$ forward path.
>   - $\Delta = 1 - \sum L_i + \sum L_i L_j - \sum L_i L_j L_k + \dots$ (alternating sums of products of non-touching loop gains).
>   - $\Delta_k$ = value of $\Delta$ after removing all loops touching the $k^{\text{th}}$ forward path.

#### 19. **Page 8, Q.(47) (Handwritten Theory Questions List):** State Mason's rule.

**Mason's Gain Formula (Rule)** states that the overall transfer function $T = \frac{C(s)}{R(s)}$ of a signal flow graph is:
$$T = \frac{1}{\Delta} \sum_{k=1}^{N} P_k \Delta_k$$
where:
- $N$ = total number of forward paths from input to output.
- $P_k$ = path gain of the $k^{\text{th}}$ forward path.
- $\Delta = 1 - (\text{sum of all individual loop gains}) + (\text{sum of gain products of all pairs of non-touching loops}) - (\text{sum of gain products of all triples of non-touching loops}) + \dots$
- $\Delta_k$ = cofactor of the $k^{\text{th}}$ forward path (same as $\Delta$, but with all loops that touch the $k^{\text{th}}$ forward path set to zero).

#### 20. **Page 18, Row 2 (Question Analysis Table (Year 21)):** For the given signal flow graph find $C(S)/R(S)$. **[figure Involved]**

![[attachments/fig_p18_row_2.png]]

1. **Forward Paths:**
   - $P_1 = G_1 G_2 G_3 G_4 G_5$ (touches all loops $\implies \Delta_1 = 1$)
2. **Individual Loops:**
   - $L_1 = G_2 H_1$
   - $L_2 = G_4 H_2$
   - $L_3 = G_7 H_3$
   - $L_4 = G_2 G_3 G_4 G_5 G_6 G_7 G_8$
3. **Non-Touching Loops:**
   - **Pairs:** $(L_1, L_2)$, $(L_1, L_3)$, $(L_2, L_3)$
   - **Triples:** $(L_1, L_2, L_3)$
4. **Graph Determinant $\Delta$:**
   $$\Delta = 1 - (L_1 + L_2 + L_3 + L_4) + (L_1 L_2 + L_1 L_3 + L_2 L_3) - L_1 L_2 L_3$$
   $$= 1 - (G_2 H_1 + G_4 H_2 + G_7 H_3 + G_2 G_3 G_4 G_5 G_6 G_7 G_8) + (G_2 G_4 H_1 H_2 + G_2 G_7 H_1 H_3 + G_4 G_7 H_2 H_3) - G_2 G_4 G_7 H_1 H_2 H_3$$
5. **Transfer Function:**
   $$\frac{C(s)}{R(s)} = \frac{G_1 G_2 G_3 G_4 G_5}{\Delta}$$

#### 21. **Page 31, Q.3(a) (RUET 2023 Odd Semester (SECTION-A)):** What is the importance of signal flow graph? *(Exact duplicate also on: Page 18, Row 3 (a) (Question Analysis Table (Year 20)))*

1. **Simpler Representation:** Represents complex multi-loop systems more compactly than block diagrams (no summing junctions or pickoff points needed).
2. **Direct Transfer Function Calculation:** Enables immediate computation of $C(s)/R(s)$ using **Mason's Gain Formula** without step-by-step algebraic reduction.
3. **Reveals System Structure:** Clearly shows forward paths, feedback loops, and non-touching loops.
4. **State-Space Bridge:** Directly converts between differential/state-space equations and transfer functions (via state diagrams).

#### 22. **Page 31, Q.3(b) (RUET 2023 Odd Semester (SECTION-A)):** For the given signal flow graph find the ration $C(s)/R(s)$. **[figure Involved]** *(Exact duplicate also on: Page 18, Row 3 (b) (Question Analysis Table (Year 20)))*

![[attachments/fig_p31_q_3_b.png]]

1. **Forward Paths:**
   - $P_1 = G_1 G_2 G_3 G_4$ (touches all loops $\implies \Delta_1 = 1$)
   - $P_2 = G_1 G_5$ (does not touch $L_2 = -G_3 H_2 \implies \Delta_2 = 1 + G_3 H_2$)
2. **Individual Loops:**
   - $L_1 = -G_1 H_1$
   - $L_2 = -G_3 H_2$
   - $L_3 = -G_1 G_2 G_3 H_3$
   - $L_4 = -H_4$ (self-loop)
3. **Non-Touching Loop Pairs:**
   - $(L_1, L_2) = G_1 G_3 H_1 H_2$
   - $(L_1, L_4) = G_1 H_1 H_4$
   - $(L_2, L_4) = G_3 H_2 H_4$
   - $(L_3, L_4) = G_1 G_2 G_3 H_3 H_4$
   - **Non-touching triples:** $(L_1, L_2, L_4) = -G_1 G_3 H_1 H_2 H_4$
4. **Graph Determinant $\Delta$:**
   $$\Delta = 1 - (L_1 + L_2 + L_3 + L_4) + (L_1 L_2 + L_1 L_4 + L_2 L_4 + L_3 L_4) - L_1 L_2 L_4$$
   $$= 1 + G_1 H_1 + G_3 H_2 + G_1 G_2 G_3 H_3 + H_4 + G_1 G_3 H_1 H_2 + G_1 H_1 H_4 + G_3 H_2 H_4 + G_1 G_2 G_3 H_3 H_4 + G_1 G_3 H_1 H_2 H_4$$
5. **Transfer Function** ($T = \frac{P_1\Delta_1 + P_2\Delta_2}{\Delta}$):
   $$\frac{C(s)}{R(s)} = \frac{G_1 G_2 G_3 G_4 + G_1 G_5(1 + G_3 H_2)}{\Delta}$$

#### 23. **Page 33, Q.2(c) (RUET 2022 Odd Semester (SECTION-A)):** For the given signal flow graph find $\frac{C(s)}{R(s)}$. **[figure Involved]** *(Exact duplicate also on: Page 18, Row 4 (Fig. 2c, p.18-19) (Question Analysis Table (Year 19)))*

![[attachments/fig_p33_q_2_c.png]]

→ *Exact same SFG as Q.20 above (with $H_4$ in place of $H_3$) — see Q.20, replacing $H_3$ with $H_4$:*
$$\frac{C(s)}{R(s)} = \frac{G_1 G_2 G_3 G_4 G_5}{1 - (G_2 H_1 + G_4 H_2 + G_7 H_4 + G_2 G_3 G_4 G_5 G_6 G_7 G_8) + (G_2 G_4 H_1 H_2 + G_2 G_7 H_1 H_4 + G_4 G_7 H_2 H_4) - G_2 G_4 G_7 H_1 H_2 H_4}$$

#### 24. **Page 36, Q.2(a) (RUET 2021 Odd Semester (SECTION-A)):** What is signal flow graph? Describe the importance of signal flow graph in control system. *(Exact duplicate also on: Page 19, Row 2 (a) (Question Analysis Table (Year 18)); Page 2, Q.(05) (Handwritten Theory Questions List))*

- **Signal Flow Graph (SFG):** A directed graph representing a system of linear algebraic equations, where **nodes** denote system variables and **directed branches** denote functional relationships (gains) between variables.
- **Importance:** → *See Q.21 above.*

#### 25. **Page 36, Q.2(c) (RUET 2021 Odd Semester (SECTION-A)):** For the given signal flow graph find $C(s)/R(s)$. **[figure Involved]** *(Exact duplicate also on: Page 19, Row 3 (c) (Question Analysis Table (Year 18)))*

![[attachments/fig_p36_q_2_c.png]]

→ *Exact same SFG as Q.22 above — see answer to Q.22.*

#### 26. **Page 38, Q.3(b) (RUET 2020 Odd Examination (SECTION-A)):** Determine $C(s)/R(s)$ of the following system by using Mason's rule. **[figure Involved]** *(Exact duplicate also on: Page 19, Row 4 (b) (Question Analysis Table (Year 17)))*

![[attachments/fig_p38_q_3_b.png]]

1. **Forward Paths (all touch every loop $\implies \Delta_1 = \Delta_2 = 1$):**
   - $P_1 = G_1 G_2 G_3 G_5$
   - $P_2 = G_1 G_2 G_4 G_5$ *(since $G_4$ is directed left-to-right in parallel with $G_3$, and $-H_2$ is directed right-to-left as feedback across $G_5$)*
2. **Individual Loops:**
   - $L_1 = -G_2 H_1$
   - $L_2 = -G_5 H_2$
   - $L_3 = -G_1 G_2 G_3 G_5$
   - $L_4 = -G_1 G_2 G_4 G_5$
3. **Non-Touching Loop Pairs** ($L_1$ and $L_2$ share no common nodes):
   - $(L_1, L_2) = (-G_2 H_1)(-G_5 H_2) = G_2 G_5 H_1 H_2$
4. **Graph Determinant $\Delta$:**
   $$\Delta = 1 - (L_1 + L_2 + L_3 + L_4) + L_1 L_2 = 1 + G_2 H_1 + G_5 H_2 + G_1 G_2 G_3 G_5 + G_1 G_2 G_4 G_5 + G_2 G_5 H_1 H_2$$
5. **Transfer Function** ($T = \frac{P_1\Delta_1 + P_2\Delta_2}{\Delta}$):
   $$\frac{C(s)}{R(s)} = \frac{G_1 G_2 (G_3 + G_4) G_5}{1 + G_2 H_1 + G_5 H_2 + G_1 G_2 (G_3 + G_4) G_5 + G_2 G_5 H_1 H_2}$$

#### 27. **Page 40, Q.3(b) (RUET 2018 Odd Semester (SECTION-A)):** State how type and order of a control system is determined? Obtain the transfer function $C/R$ from the signal flow graph shown in the following figure. **[figure Involved]** *(Exact duplicate also on: Page 19, Row 5 (b) (Question Analysis Table (Year 15)))*

![[attachments/fig_p40_q_3_b.png]]

- **Type and Order:**
  - **Order:** The highest power of $s$ in the denominator of the closed-loop transfer function $T(s)$ (or open-loop transfer function $G(s)H(s)$).
  - **Type:** The number of pure integrators (poles at the origin, $s = 0$) in the **open-loop** transfer function $G(s)H(s)$.

- **Transfer Function $C/R$:**
  1. **Individual Loops:** $L_1 = -G_4 H_1$, $\quad L_2 = -G_5 H_2$ ($L_1$ and $L_2$ are non-touching, with $L_1 L_2 = G_4 G_5 H_1 H_2$).
  2. **Graph Determinant $\Delta$:**
     $$\Delta = 1 - (L_1 + L_2) + L_1 L_2 = 1 + G_4 H_1 + G_5 H_2 + G_4 G_5 H_1 H_2 = (1 + G_4 H_1)(1 + G_5 H_2)$$
  3. **Forward Paths & Cofactors:**
     - $P_1 = G_2 G_4 G_6$ (does not touch $L_2 \implies \Delta_1 = 1 - L_2 = 1 + G_5 H_2$)
     - $P_2 = G_3 G_5 G_7$ (does not touch $L_1 \implies \Delta_2 = 1 - L_1 = 1 + G_4 H_1$)
     - $P_3 = G_2 G_1 G_7$ (touches both $L_1$ and $L_2 \implies \Delta_3 = 1$)
     - $P_4 = G_3 G_8 G_6$ (touches both $L_1$ and $L_2 \implies \Delta_4 = 1$)
  4. **Result** ($T = \frac{\sum_{k=1}^4 P_k \Delta_k}{\Delta}$):
     $$\frac{C(s)}{R(s)} = \frac{G_2 G_4 G_6(1 + G_5 H_2) + G_3 G_5 G_7(1 + G_4 H_1) + G_2 G_1 G_7 + G_3 G_8 G_6}{(1 + G_4 H_1)(1 + G_5 H_2)}$$

#### 28. **Page 42, Q.2(b) (RUET 2017 Odd Semester (SECTION-A)):** Draw an SFG for the following state equation. $$\dot{x} = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 3 & 1 \\ -2 & -4 & -4 \end{bmatrix} x + \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix} r; \quad y = \begin{bmatrix} 1 & 1 & 0 \end{bmatrix} x$$ [Note: B vector and some matrix entries are partially faded in the original photocopy.]

Write out the scalar equations:
- $\dot{x}_1 = x_2 \implies X_1(s) = \frac{1}{s} X_2(s)$
- $\dot{x}_2 = 3x_2 + x_3 \implies X_2(s) = \frac{1}{s}[3X_2(s) + X_3(s)]$
- $\dot{x}_3 = -2x_1 - 4x_2 - 4x_3 + r \implies X_3(s) = \frac{1}{s}[-2X_1(s) - 4X_2(s) - 4X_3(s) + R(s)]$
- $y = x_1 + x_2 \implies Y(s) = X_1(s) + X_2(s)$

**SFG Construction:**
- Place nodes from left to right: $R \xrightarrow{1} \dot{X}_3 \xrightarrow{1/s} X_3 \xrightarrow{1} \dot{X}_2 \xrightarrow{1/s} X_2 \xrightarrow{1} \dot{X}_1 \xrightarrow{1/s} X_1 \xrightarrow{1} Y$.
- Add feedforward branch $X_2 \xrightarrow{1} Y$.
- Add feedback branches:
  - $X_3 \xrightarrow{-4} \dot{X}_3$
  - $X_2 \xrightarrow{-4} \dot{X}_3$ and $X_2 \xrightarrow{3} \dot{X}_2$
  - $X_1 \xrightarrow{-2} \dot{X}_3$

#### 29. **Page 42, Q.3(b) (RUET 2017 Odd Semester (SECTION-A)):** State Mason's rule. Determine $C(s)/R(s)$ of the following system by using Mason's rule. **[figure Involved]**

![[attachments/fig_p42_q_3_b.png]]

- **Mason's rule:** → *See Q.19 above.*
- **$C(s)/R(s)$:** → *Exact same SFG as Q.20 above — see answer to Q.20.*

#### 30. **Page 45, Q.3(a) (RUET 2016 Odd Semester (SECTION-A)):** State Mason's rule. Determine $C(s)/R(s)$ of the following system by using Mason's rule. **[figure Involved]**

![[attachments/fig_p45_q_3_a.png]]

- **Mason's rule:** → *See Q.19 above.*
- **$C(s)/R(s)$:** → *Exact same SFG as Q.26 above — see answer to Q.26.*

#### 31. **Page 47, Q.2(b) (RUET 2015 3rd Year 5th Semester (SECTION-A)):** Write down Mason's gain formula. Find the transfer function, $C(s)/R(s)$, for signal flow graph in Fig. 2(b) using Mason's gain formula. **[figure Involved]**

![[attachments/fig_p47_q_2_b.png]]

- **Mason's gain formula:** → *See Q.19 above.*
- **$C(s)/R(s)$:** → *Exact same SFG as Q.23 above — see answer to Q.23.*

#### 32. **Page 47, Q.3(a) (RUET 2015 3rd Year 5th Semester (SECTION-A)):** Draw the block diagram and find out the transfer function $C(s)/R(s)$ of the following system by using block diagram representation method. **[figure Involved]**

![[attachments/fig_p47_q_3_a.png]]

1. **Block Diagram Conversion:**
   - Replace each node ($E, E_1, E_2$) with summing junctions and each branch ($G_1, G_2, G_3, G_4, G_5, -H_1, -H_2, -1$) with blocks.
2. **$C(s)/R(s)$:**
   → *Exact same topology as Q.26 above — see answer to Q.26:*
   $$\frac{C(s)}{R(s)} = \frac{G_1 G_2 (G_3 + G_4) G_5}{1 + G_2 H_1 + G_5 H_2 + G_1 G_2 (G_3 + G_4) G_5 + G_2 G_5 H_1 H_2}$$

#### 33. **Page 50, Q.2(c) (RUET 2014 3rd Year 6th Semester (SECTION-A)):** Define forward path & nontouching loop. State the Mason's rule.

- **Forward Path:** A path of directed branches from the input (source) node to the output (sink) node that does not pass through any node more than once.
- **Non-Touching Loops:** Two or more feedback loops in a signal flow graph that do not share any common nodes.
- **Mason's Rule:** → *See Q.19 above.*

#### 34. **Page 50, Q.3(a) (RUET 2014 3rd Year 6th Semester (SECTION-A)):** Consider the following system. Determine the $\frac{Y_6}{Y_1}$, $\frac{Y_4}{Y_1}$, & $\frac{Y_3}{Y_1}$ by using Mason's rule. **[figure Involved]**

![[attachments/fig_p50_q_3_a.png]]

*(Note: Some branch labels in the scan are faint; reading standard nodes $Y_1 \xrightarrow{G_1} Y_2 \xrightarrow{G_2} Y_3 \xrightarrow{G_3} Y_4 \xrightarrow{G_4} Y_5 \xrightarrow{G_5} Y_6$, feedforward $G_6$ ($Y_3 \to Y_5$) and $G_7$ ($Y_3 \to Y_4$), self-loop $-H_1$ at $Y_3$, and feedback loops $-H_2$ ($Y_3 \to Y_2$), $-H_3$ ($Y_5 \to Y_2$), $-H_4$ ($Y_5 \to Y_4$):)*

- **Loops:**
  - $L_1 = -H_1$ (at $Y_3$)
  - $L_2 = -G_2 H_2$ ($Y_2 \leftrightarrow Y_3$)
  - $L_3 = -G_4 H_4$ ($Y_4 \leftrightarrow Y_5$)
  - $L_4 = -G_2 G_3 G_4 H_3$
  - $L_5 = -G_2 G_6 H_3$
  - $L_6 = -G_2 G_7 G_4 H_3$
- **Non-touching pairs:** $(L_1, L_3)$ and $(L_2, L_3)$.
- **$\Delta = 1 - (L_1 + L_2 + L_3 + L_4 + L_5 + L_6) + L_3(L_1 + L_2)$.**
- **Transfer Functions:**
  1. **$\frac{Y_6}{Y_1}$:** Forward paths $P_1 = G_1 G_2 G_3 G_4 G_5$, $P_2 = G_1 G_2 G_6 G_5$, $P_3 = G_1 G_2 G_7 G_4 G_5$ (all $\Delta_k = 1$):
     $$\frac{Y_6}{Y_1} = \frac{G_1 G_2 G_5 (G_3 G_4 + G_6 + G_7 G_4)}{\Delta}$$
  2. **$\frac{Y_4}{Y_1}$:** Forward paths $P_1 = G_1 G_2 G_3$, $P_2 = G_1 G_2 G_7$ (both $\Delta_k = 1$ since $L_3$ touches $Y_4$):
     $$\frac{Y_4}{Y_1} = \frac{G_1 G_2 (G_3 + G_7)}{\Delta}$$
  3. **$\frac{Y_3}{Y_1}$:** Forward path $P_1 = G_1 G_2$ (does not touch $L_3 \implies \Delta_1 = 1 - L_3 = 1 + G_4 H_4$):
     $$\frac{Y_3}{Y_1} = \frac{G_1 G_2 (1 + G_4 H_4)}{\Delta}$$

#### 35. **Page 53, Q.4(b) (RUET 2013 3rd Year 6th Semester (Page 2)):** In connection to signal flow graph (SFG) define Non-touching loops, self loop, mixed node.

- **Non-Touching Loops:** Loops that have no nodes in common.
- **Self-Loop:** A feedback loop consisting of a single branch that starts and ends at the exact same node.
- **Mixed Node:** A node that has both incoming and outgoing branches.

#### 36. **Page 53, Q.4(c) (RUET 2013 3rd Year 6th Semester (Page 2)):** Draw the signal flow graph and determine transfer function by using Mason's gain formula for the following block diagram. **[figure Involved]**

![[attachments/fig_p53_q_4_c.png]]

1. **Forward Paths:**
   - $P_1 = G_1 G_2 G_3$ (touches both $L_1$ and $L_2 \implies \Delta_1 = 1$)
   - $P_2 = 1$ (bottom feedforward path with gain $1$ from $R$ directly to output summer; since its pickoff is *before* the input summer, it does not touch $L_1$ or $L_2 \implies \Delta_2 = 1 - (L_1 + L_2) = 1 + G_2 G_3 H_2 - G_1 G_2 H_1$)
2. **Individual Loops:**
   - $L_1 = -G_2 G_3 H_2$ (feeds back from after $G_3$ to summer before $G_2$ with $-$)
   - $L_2 = +G_1 G_2 H_1$ (feeds back from after $G_2$ to input summer with $+$)
   - Both touch the $G_2$ node, so there are no non-touching loop pairs.
3. **Graph Determinant $\Delta$:**
   $$\Delta = 1 - (L_1 + L_2) = 1 + G_2 G_3 H_2 - G_1 G_2 H_1$$
4. **Transfer Function** ($T = \frac{P_1\Delta_1 + P_2\Delta_2}{\Delta}$):
   $$\frac{C(s)}{R(s)} = \frac{G_1 G_2 G_3 + (1 + G_2 G_3 H_2 - G_1 G_2 H_1)}{1 + G_2 G_3 H_2 - G_1 G_2 H_1}$$

#### 37. **Page 55, Q.2 (CT-02/21-Series/B-Section):** Draw the signal flow graph, find out the transfer function using Mason's Rule. **[figure Involved]**

![[attachments/fig_p55_q_2.png]]

→ *Exact same block diagram as Q.15 and Q.18 above (with $N(s)=0$).*
- **Forward Paths:** $P_1 = G_1 G_2 G_3$ ($\Delta_1 = 1$), $P_2 = G_4$ ($\Delta_2 = 1$).
- **Loops:** $L_1 = -G_1 G_2 H_1$, $L_2 = -G_2 G_3 H_2$, $L_3 = -G_1 G_2 G_3$, $L_4 = -G_4$.
- **Transfer Function:**
  $$\frac{Y(s)}{R(s)} = \frac{G_1 G_2 G_3 + G_4}{1 + G_1 G_2 H_1 + G_2 G_3 H_2 + G_1 G_2 G_3 + G_4}$$

#### 38. **Page 65, Q.2 (CT-02 (20 Series, C-Section)):** Draw the signal Flow graph. Find out transfer function by Mason's Rule. **[figure Involved]**

![[attachments/fig_p65_q_2.png]]

→ *Exact same question as Q.37 above — see answer to Q.37.*

---

### **State-Space Representation & State Transition Matrix**

> [!abstract]- Core Concepts: State-Space Representation & State Transition Matrix
> - **State-Space Model:**
>   $$\dot{x}(t) = Ax(t) + Bu(t), \qquad y(t) = Cx(t) + Du(t)$$
> - **State Transition Matrix:** $\Phi(t) = e^{At} = \mathcal{L}^{-1}\{(sI - A)^{-1}\}$ (satisfies $x(t) = \Phi(t)x(0)$ when $u(t)=0$).
> - **Eigenvalues ($\lambda$):** Roots of $\det(\lambda I - A) = 0$ (identical to the poles of the transfer function if no pole-zero cancellation).
> - **Eigenvectors ($v$):** Non-zero vectors satisfying $(\lambda I - A)v = 0$.
> - **Controllability (Kalman Test):** System is controllable iff $\text{rank}(\mathcal{C}) = n$, where $\mathcal{C} = \begin{bmatrix} B & AB & A^2B & \dots & A^{n-1}B \end{bmatrix}$.
> - **Observability (Kalman Test):** System is observable iff $\text{rank}(\mathcal{O}) = n$, where $\mathcal{O} = \begin{bmatrix} C \\ CA \\ \vdots \\ CA^{n-1} \end{bmatrix}$.

#### 39. **Page 4, Q.(23) (Handwritten Theory Questions List):** Define state and state vector.

- **State:** The smallest set of variables (called *state variables*) such that knowing their values at $t = t_0$ along with the input $u(t)$ for $t \ge t_0$ completely determines the behavior of the system for all $t \ge t_0$.
- **State Vector:** An $n \times 1$ column vector $x(t) = [x_1(t),\, x_2(t),\, \dots,\, x_n(t)]^T$ whose components are the $n$ state variables of the system.

#### 40. **Page 4, Q.(24) (Handwritten Theory Questions List):** Define eigen values and eigen vectors.

- **Eigenvalues:** The scalar values $\lambda$ that satisfy the characteristic equation $\det(\lambda I - A) = 0$ (or $\det(A - \lambda I) = 0$). They represent the natural modes (poles) of the system.
- **Eigenvectors:** The non-zero vectors $v$ associated with each eigenvalue $\lambda$ that satisfy $Av = \lambda v$ (i.e., $(\lambda I - A)v = 0$).

#### 41. **Page 8, Q.(46) (Handwritten Theory Questions List):** Differentiate between transfer function and state-space.

| Feature | Transfer Function | State-Space Representation |
| :--- | :--- | :--- |
| **Domain** | Frequency / $s$-domain | Time domain |
| **System Type** | SISO, LTI only | MIMO, LTI, LTV, and Nonlinear |
| **Initial Conditions** | Assumed zero | Explicitly included via $x(t_0)$ |
| **Internal States** | Hidden (input–output only) | Explicitly modeled |
| **Uniqueness** | Unique for a given I/O pair | Non-unique (depends on choice of state variables) |

#### 42. **Page 34, Q.4(b) (RUET 2022 Odd Semester (Page 2 of 3)):** Define state transition matrix. Prove that, $\varphi(t) = \mathcal{L}^{-1}[(sI - A)^{-1}]$, where symbols have their usual meanings. *(Exact duplicate also on: Page 14, Row 7 (b) (p.14-15) (Question Analysis Table (Year 19)))*

- **State Transition Matrix ($\Phi(t)$):** The $n \times n$ matrix that maps the initial state $x(0)$ to the state $x(t)$ at any time $t \ge 0$ in a homogeneous (unforced, $u(t)=0$) linear system: $x(t) = \Phi(t)x(0)$.

- **Proof:**
  1. Consider the homogeneous state equation: $\dot{x}(t) = Ax(t)$ with initial state $x(0)$.
  2. Take the Laplace transform of both sides:
     $$sX(s) - x(0) = AX(s)$$
  3. Rearrange:
     $$(sI - A)X(s) = x(0) \implies X(s) = (sI - A)^{-1}x(0)$$
  4. Take the inverse Laplace transform:
     $$x(t) = \mathcal{L}^{-1}\big\{(sI - A)^{-1}\big\}\, x(0)$$
  5. Comparing with $x(t) = \varphi(t)x(0)$, we obtain:
     $$\varphi(t) = \mathcal{L}^{-1}\big\{(sI - A)^{-1}\big\} = e^{At}$$

#### 43. **Page 34, Q.5(b) (RUET 2022 Odd Semester (SECTION-B)):** Define state vector. Find out the eigen values and eigen vector of the following system. $$A = \begin{bmatrix} 0.5 & 1 \\ 0 & 2 \end{bmatrix}, \quad B = \begin{bmatrix} 1 \\ 0 \end{bmatrix}, \quad C = \begin{bmatrix} 1 & 0 \end{bmatrix}, \quad D = [0]$$ Is this system controllable or not? *(Exact duplicate also on: Page 15, Row 3 (Question Analysis Table (Year 19)); Page 30, Row 2 (Question Analysis Table (Year 19)))*

- **State Vector:** → *See Q.39 above.*
- **Eigenvalues:**
  $$\det(\lambda I - A) = \det\begin{bmatrix} \lambda - 0.5 & -1 \\ 0 & \lambda - 2 \end{bmatrix} = (\lambda - 0.5)(\lambda - 2) = 0 \implies \mathbf{\lambda_1 = 0.5,\; \lambda_2 = 2}$$
- **Eigenvectors** (from $(\lambda_i I - A)v_i = 0$):
  - For $\lambda_1 = 0.5$: $\begin{bmatrix} 0 & -1 \\ 0 & -1.5 \end{bmatrix}\begin{bmatrix} v_{11} \\ v_{12} \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix} \implies -v_{12} = 0 \implies v_{12} = 0$ ($v_{11}$ free $= 1$) $\implies \mathbf{v_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}}$.
  - For $\lambda_2 = 2$: $\begin{bmatrix} 1.5 & -1 \\ 0 & 0 \end{bmatrix}\begin{bmatrix} v_{21} \\ v_{22} \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix} \implies 1.5 v_{21} - v_{22} = 0 \implies v_{22} = 1.5 v_{21} \implies \mathbf{v_2 = \begin{bmatrix} 1 \\ 1.5 \end{bmatrix}}$ (or $\begin{bmatrix} 2 \\ 3 \end{bmatrix}$).
- **Controllability:**
  $$AB = \begin{bmatrix} 0.5 & 1 \\ 0 & 2 \end{bmatrix}\begin{bmatrix} 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 0.5 \\ 0 \end{bmatrix} \implies \mathcal{C} = \begin{bmatrix} B & AB \end{bmatrix} = \begin{bmatrix} 1 & 0.5 \\ 0 & 0 \end{bmatrix}$$
  Since $\det(\mathcal{C}) = (1)(0) - (0.5)(0) = 0$ ($\text{rank}(\mathcal{C}) = 1 < 2$), the system is **not controllable**.

#### 44. **Page 48, Q.5(a) (RUET 2015 3rd Year 5th Semester (Section-B)):** Consider the following system: $$A = \begin{bmatrix} -1 & 1 \\ 2 & 1 \end{bmatrix}; \quad B = \begin{bmatrix} 1 \\ 0 \end{bmatrix}; \quad C = \begin{bmatrix} 1 & 1 \end{bmatrix}; \quad D = [0]$$ (i) Find out Eigen values and Eigen vectors. (ii) Is this system controllable?

1. **(i) Eigenvalues & Eigenvectors:**
   - $\det(\lambda I - A) = \det\begin{bmatrix} \lambda + 1 & -1 \\ -2 & \lambda - 1 \end{bmatrix} = (\lambda + 1)(\lambda - 1) - 2 = \lambda^2 - 3 = 0 \implies \mathbf{\lambda_1 = \sqrt{3},\; \lambda_2 = -\sqrt{3}}$.
   - For $\lambda_1 = \sqrt{3}$: $\begin{bmatrix} \sqrt{3}+1 & -1 \\ -2 & \sqrt{3}-1 \end{bmatrix}\begin{bmatrix} v_{11} \\ v_{12} \end{bmatrix} = 0 \implies (\sqrt{3}+1)v_{11} - v_{12} = 0 \implies \mathbf{v_1 = \begin{bmatrix} 1 \\ \sqrt{3}+1 \end{bmatrix}}$.
   - For $\lambda_2 = -\sqrt{3}$: $\begin{bmatrix} -\sqrt{3}+1 & -1 \\ -2 & -\sqrt{3}-1 \end{bmatrix}\begin{bmatrix} v_{21} \\ v_{22} \end{bmatrix} = 0 \implies (1-\sqrt{3})v_{21} - v_{22} = 0 \implies \mathbf{v_2 = \begin{bmatrix} 1 \\ 1-\sqrt{3} \end{bmatrix}}$.
2. **(ii) Controllability:**
   $$AB = \begin{bmatrix} -1 & 1 \\ 2 & 1 \end{bmatrix}\begin{bmatrix} 1 \\ 0 \end{bmatrix} = \begin{bmatrix} -1 \\ 2 \end{bmatrix} \implies \mathcal{C} = \begin{bmatrix} B & AB \end{bmatrix} = \begin{bmatrix} 1 & -1 \\ 0 & 2 \end{bmatrix}$$
   Since $\det(\mathcal{C}) = (1)(2) - (-1)(0) = 2 \neq 0$ ($\text{rank}(\mathcal{C}) = 2$), the system **is controllable**.

#### 45. **Page 51, Q.4(b) (RUET 2014 3rd Year 6th Semester (Page 2 of 2)):** Define state vector and state transition matrix.

→ *Very similar to Q.39 and Q.42 above — see definitions in Q.39 and Q.42.*

#### 46. **Page 51, Q.5(b) (RUET 2014 3rd Year 6th Semester (SECTION-B)):** Consider a linear control system $$\dot{x}_1 = -x_1 + 2u$$ $$\dot{x}_2 = -2x_2 + u$$ $$y_1 = -3x_1$$ $$y_2 = x_1 + x_2$$ [Note: signs/coefficients on y1, y2 are partially faded in the scan] (i) Determine Eigen values and Eigen vectors. (ii) Determine state transition matrix.

Here $A = \begin{bmatrix} -1 & 0 \\ 0 & -2 \end{bmatrix}$.
1. **(i) Eigenvalues & Eigenvectors:**
   - Since $A$ is diagonal, **$\lambda_1 = -1,\; \lambda_2 = -2$**.
   - **Eigenvectors:** $\mathbf{v_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}}$, $\mathbf{v_2 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}}$.
2. **(ii) State Transition Matrix:**
   $$\Phi(t) = e^{At} = \mathcal{L}^{-1}\{(sI - A)^{-1}\} = \mathcal{L}^{-1}\begin{bmatrix} \frac{1}{s+1} & 0 \\ 0 & \frac{1}{s+2} \end{bmatrix} = \begin{bmatrix} e^{-t} & 0 \\ 0 & e^{-2t} \end{bmatrix}$$

#### 47. **Page 53, Q.5(b) (RUET 2013 3rd Year 6th Semester (SECTION B)):** Consider a linear control system given by the following state space model. $$\dot{x} = \begin{bmatrix} -1 & 0 & 0 \\ 0 & -2 & 0 \\ 0 & 0 & -3 \end{bmatrix} x + \begin{bmatrix} 2 \\ 1 \\ 0 \end{bmatrix} u \qquad y = \begin{bmatrix} 1 & -1 & 1 \end{bmatrix} x$$ (i) Determine the characteristic values (eigen values) of the system. (ii) Determine the controllability of the system.

1. **(i) Eigenvalues:** Since $A$ is diagonal, $\det(\lambda I - A) = (\lambda + 1)(\lambda + 2)(\lambda + 3) = 0 \implies \mathbf{\lambda_1 = -1,\; \lambda_2 = -2,\; \lambda_3 = -3}$.
2. **(ii) Controllability:**
   $$AB = \begin{bmatrix} -1 & 0 & 0 \\ 0 & -2 & 0 \\ 0 & 0 & -3 \end{bmatrix}\begin{bmatrix} 2 \\ 1 \\ 0 \end{bmatrix} = \begin{bmatrix} -2 \\ -2 \\ 0 \end{bmatrix}, \qquad A^2B = A(AB) = \begin{bmatrix} 2 \\ 4 \\ 0 \end{bmatrix}$$
   $$\mathcal{C} = \begin{bmatrix} B & AB & A^2B \end{bmatrix} = \begin{bmatrix} 2 & -2 & 2 \\ 1 & -2 & 4 \\ 0 & 0 & 0 \end{bmatrix}$$
   The third row is all zeros, so $\det(\mathcal{C}) = 0$ ($\text{rank}(\mathcal{C}) = 2 < 3$). Thus, the system is **not controllable** (state $x_3$ cannot be influenced by $u$).

#### 48. **Page 56, Q.2 (CT-03/21-Series/B-Section):** For the following systems $$A = \begin{bmatrix} -1 & 0 \\ 3 & 2 \end{bmatrix}; \quad B = \begin{bmatrix} 0 \\ 2 \end{bmatrix}; \quad C = \begin{bmatrix} 4 & 0 \end{bmatrix}; \quad D = [0]$$ i) Draw a state diagram. ii) Find the transfer function. iii) Find the eigen values and eigen vectors. iv) Determine the state transition matrix. v) Is this system controllable or not?

1. **i) State Diagram:**
   - Equations: $\dot{x}_1 = -x_1$, $\dot{x}_2 = 3x_1 + 2x_2 + 2u$, $y = 4x_1$.
   - Draw two integrator chains: $U \xrightarrow{2} \dot{X}_2 \xrightarrow{1/s} X_2$ (with self-loop $+2$ from $X_2$ to $\dot{X}_2$), and $\dot{X}_1 \xrightarrow{1/s} X_1 \xrightarrow{4} Y$ (with self-loop $-1$ from $X_1$ to $\dot{X}_1$, and branch $X_1 \xrightarrow{3} \dot{X}_2$).
2. **ii) Transfer Function:**
   - $(sI - A) = \begin{bmatrix} s+1 & 0 \\ -3 & s-2 \end{bmatrix}$, $\quad \det(sI - A) = (s+1)(s-2)$.
   - Inverting the $2\times 2$ matrix:
     $$(sI - A)^{-1} = \frac{1}{(s+1)(s-2)}\begin{bmatrix} s-2 & 0 \\ 3 & s+1 \end{bmatrix}$$
   - Computing $G(s) = C(sI - A)^{-1}B$:
     $$G(s) = \begin{bmatrix} 4 & 0 \end{bmatrix}\frac{1}{(s+1)(s-2)}\begin{bmatrix} s-2 & 0 \\ 3 & s+1 \end{bmatrix}\begin{bmatrix} 0 \\ 2 \end{bmatrix} = \frac{1}{(s+1)(s-2)}\begin{bmatrix} 4 & 0 \end{bmatrix}\begin{bmatrix} 0 \\ 2(s+1) \end{bmatrix} = \mathbf{0}$$
   *(Since $x_1$ is decoupled from $u$, the input cannot reach the output $y = 4x_1$.)*
3. **iii) Eigenvalues & Eigenvectors:**
   - $\det(\lambda I - A) = (\lambda + 1)(\lambda - 2) = 0 \implies \mathbf{\lambda_1 = -1,\; \lambda_2 = 2}$.
   - For $\lambda_1 = -1$: $\begin{bmatrix} 0 & 0 \\ -3 & -3 \end{bmatrix}\begin{bmatrix} v_{11} \\ v_{12} \end{bmatrix} = 0 \implies -3v_{11} - 3v_{12} = 0 \implies \mathbf{v_1 = \begin{bmatrix} 1 \\ -1 \end{bmatrix}}$.
   - For $\lambda_2 = 2$: $\begin{bmatrix} 3 & 0 \\ -3 & 0 \end{bmatrix}\begin{bmatrix} v_{21} \\ v_{22} \end{bmatrix} = 0 \implies 3v_{21} = 0 \implies \mathbf{v_2 = \begin{bmatrix} 0 \\ 1 \end{bmatrix}}$.
4. **iv) State Transition Matrix:**
   - Using partial fractions for the $(2,1)$ entry:
     $$\frac{3}{(s+1)(s-2)} = \frac{A}{s+1} + \frac{B}{s-2} \implies A = \left.\frac{3}{s-2}\right|_{s=-1} = -1,\quad B = \left.\frac{3}{s+1}\right|_{s=2} = 1$$
   - Taking the element-wise inverse Laplace transform:
     $$\Phi(t) = \mathcal{L}^{-1}\begin{bmatrix} \frac{1}{s+1} & 0 \\ \frac{1}{s-2} - \frac{1}{s+1} & \frac{1}{s-2} \end{bmatrix} = \begin{bmatrix} e^{-t} & 0 \\ e^{2t} - e^{-t} & e^{2t} \end{bmatrix}$$
5. **v) Controllability:**
   $$AB = \begin{bmatrix} -1 & 0 \\ 3 & 2 \end{bmatrix}\begin{bmatrix} 0 \\ 2 \end{bmatrix} = \begin{bmatrix} 0 \\ 4 \end{bmatrix} \implies \mathcal{C} = \begin{bmatrix} B & AB \end{bmatrix} = \begin{bmatrix} 0 & 0 \\ 2 & 4 \end{bmatrix} \implies \det(\mathcal{C}) = 0$$
   The system is **not controllable**.

---

### **Transfer Function to State Variable & State Variable to Transfer Function**

> [!abstract]- Core Concepts: Conversions Between Transfer Function & State-Space
> - **State-Space $\to$ Transfer Function:**
>   $$G(s) = C(sI - A)^{-1}B + D = \frac{C\,\text{adj}(sI - A)\,B}{\det(sI - A)} + D$$
> - **Transfer Function $\to$ State-Space (Controllable Canonical / Phase-Variable Form):**
>   For $G(s) = \frac{b_{n-1}s^{n-1} + \dots + b_1 s + b_0}{s^n + a_{n-1}s^{n-1} + \dots + a_1 s + a_0}$:
>   $$A = \begin{bmatrix} 0 & 1 & \dots & 0 \\ \vdots & \vdots & \ddots & \vdots \\ 0 & 0 & \dots & 1 \\ -a_0 & -a_1 & \dots & -a_{n-1} \end{bmatrix}, \quad B = \begin{bmatrix} 0 \\ \vdots \\ 0 \\ 1 \end{bmatrix}, \quad C = \begin{bmatrix} b_0 & b_1 & \dots & b_{n-1} \end{bmatrix}$$

#### 49. **Page 12, Row 4 Q.5(a) (Question Analysis Table (Year 18)):** Consider the following system: $$A = \begin{bmatrix} 1 & -1 \\ 0 & -1 \end{bmatrix}; \quad B = \begin{bmatrix} 1 \\ 1 \end{bmatrix}; \quad C = \begin{bmatrix} 1 & 0 \end{bmatrix}; \quad D = \begin{bmatrix} 0 \end{bmatrix}$$ (i) Find out the transfer function. (ii) Determine eigen values and eigen vectors.

1. **(i) Transfer Function:**
   - $(sI - A) = \begin{bmatrix} s-1 & 1 \\ 0 & s+1 \end{bmatrix}$, $\quad \det(sI - A) = (s-1)(s+1) = s^2 - 1$.
   $$(sI - A)^{-1} = \frac{1}{s^2 - 1}\begin{bmatrix} s+1 & -1 \\ 0 & s-1 \end{bmatrix}$$
   $$G(s) = C(sI - A)^{-1}B = \frac{1}{s^2 - 1}\begin{bmatrix} 1 & 0 \end{bmatrix}\begin{bmatrix} s+1 & -1 \\ 0 & s-1 \end{bmatrix}\begin{bmatrix} 1 \\ 1 \end{bmatrix} = \frac{1}{s^2 - 1}\begin{bmatrix} 1 & 0 \end{bmatrix}\begin{bmatrix} s \\ s-1 \end{bmatrix} = \frac{s}{s^2 - 1}$$
2. **(ii) Eigenvalues & Eigenvectors:**
   - $\det(\lambda I - A) = (\lambda - 1)(\lambda + 1) = 0 \implies \mathbf{\lambda_1 = 1,\; \lambda_2 = -1}$.
   - For $\lambda_1 = 1$: $\begin{bmatrix} 0 & 1 \\ 0 & 2 \end{bmatrix}\begin{bmatrix} v_{11} \\ v_{12} \end{bmatrix} = 0 \implies v_{12} = 0 \implies \mathbf{v_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}}$.
   - For $\lambda_2 = -1$: $\begin{bmatrix} -2 & 1 \\ 0 & 0 \end{bmatrix}\begin{bmatrix} v_{21} \\ v_{22} \end{bmatrix} = 0 \implies -2v_{21} + v_{22} = 0 \implies \mathbf{v_2 = \begin{bmatrix} 1 \\ 2 \end{bmatrix}}$.

#### 50. **Page 15, Row 6 Q.5(a) (Question Analysis Table (Year 18)):** Consider the following system: $$A = \begin{bmatrix} 1 & -1 \\ 0 & -1 \end{bmatrix}; \quad B = \begin{bmatrix} 1 \\ 1 \end{bmatrix}; \quad C = \begin{bmatrix} 1 & 0 \end{bmatrix}; \quad D = [0]$$ (i) Find out the transfer function. (ii) Determine eigen values and eigen vectors.

→ *Exact duplicate of Q.49 above — see answer to Q.49.*

#### 51. **Page 37, Q.5(a) (RUET 2021 Odd Semester (SECTION-B)):** Consider the following system: $$A = \begin{bmatrix} 1 & -1 \\ 0 & -1 \end{bmatrix}; \quad B = \begin{bmatrix} 1 \\ 1 \end{bmatrix}; \quad C = \begin{bmatrix} 1 & 0 \end{bmatrix} \quad D = [0]$$ (i) Find out the transfer function. (ii) Determine eigen values and eigen vectors.

→ *Exact duplicate of Q.49 above — see answer to Q.49.*

#### 52. **Page 38, Q.2(c) (RUET 2020 Odd Examination (SECTION-A)):** Obtain the transfer function of the system defined by the following state-space equations: $$\begin{bmatrix} \dot{x}_1 \\ \dot{x}_2 \\ \dot{x}_3 \end{bmatrix} = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ -5 & -25 & -5 \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix} + \begin{bmatrix} 0 \\ 25 \\ -120 \end{bmatrix} u; \quad y = \begin{bmatrix} 1 & 0 & 0 \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix} + [0]u;$$ *(Exact duplicate also on: Page 15, Row 7 (c) (Question Analysis Table (Year 17)))*

1. **Compute $sI - A$ and its determinant:**
   $$sI - A = \begin{bmatrix} s & -1 & 0 \\ 0 & s & -1 \\ 5 & 25 & s+5 \end{bmatrix}$$
   Expanding along the first column:
   $$\det(sI - A) = s\big[s(s+5) - (-1)(25)\big] + 5\big[(-1)(-1) - 0\big] = s(s^2 + 5s + 25) + 5 = s^3 + 5s^2 + 25s + 5$$
2. **Since $C = \begin{bmatrix} 1 & 0 & 0 \end{bmatrix}$, we only need the first row of $\text{adj}(sI - A)$** (cofactors $C_{11}, C_{21}, C_{31}$):
   - $C_{11} = s(s+5) + 25 = s^2 + 5s + 25$
   - $C_{21} = -\big[(-1)(s+5) - 0\big] = s + 5$
   - $C_{31} = (-1)(-1) - 0 = 1$
   $$\text{Row 1 of adj}(sI - A) = \begin{bmatrix} s^2+5s+25 & s+5 & 1 \end{bmatrix}$$
3. **Transfer Function:**
   $$G(s) = \frac{1}{\det(sI-A)}\begin{bmatrix} s^2+5s+25 & s+5 & 1 \end{bmatrix}\begin{bmatrix} 0 \\ 25 \\ -120 \end{bmatrix} = \frac{25(s+5) - 120}{s^3 + 5s^2 + 25s + 5} = \frac{25s + 5}{s^3 + 5s^2 + 25s + 5}$$

#### 53. **Page 51, Q.4(c) (RUET 2014 3rd Year 6th Semester (Page 2 of 2)):** Obtain the state space representation of the following system. **[figure Involved]**

![[attachments/fig_p51_q_4_c.png]]

1. **Closed-loop transfer function** (unity negative feedback):
   $$T(s) = \frac{C(s)}{R(s)} = \frac{\frac{2(s+2)}{s^3+3s^2+4s+2}}{1 + \frac{2(s+2)}{s^3+3s^2+4s+2}} = \frac{2(s+2)}{(s^3+3s^2+4s+2) + 2(s+2)} = \frac{2s + 4}{s^3 + 3s^2 + 6s + 6}$$
2. **Controllable Canonical (Phase-Variable) Form:**
   - Comparing with $\frac{b_2 s^2 + b_1 s + b_0}{s^3 + a_2 s^2 + a_1 s + a_0}$ gives $a_2 = 3,\, a_1 = 6,\, a_0 = 6$ and $b_2 = 0,\, b_1 = 2,\, b_0 = 4$:
   $$\begin{bmatrix} \dot{x}_1 \\ \dot{x}_2 \\ \dot{x}_3 \end{bmatrix} = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ -6 & -6 & -3 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix} + \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix} r(t), \qquad y(t) = \begin{bmatrix} 4 & 2 & 0 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix}$$

#### 54. **Page 68, Q.1 (Handwritten) (Faruk Sir CT):** $$A = \begin{bmatrix} -1 & 2 \\ 0 & 1 \end{bmatrix} \quad B = \begin{bmatrix} 1 \\ 0 \end{bmatrix} \quad C = \begin{bmatrix} 1 & 0 \end{bmatrix} \quad D = [0]$$ (i) Derive state Diagram & Transfer function (ii) Construct state transition Matrix. (iii) Find Eigen values and Eigen Vector (iv) Is the system observeable?

1. **(i) State Diagram & Transfer Function:**
   - $\dot{x}_1 = -x_1 + 2x_2 + u$, $\dot{x}_2 = x_2$, $y = x_1$.
   - State diagram: $U \xrightarrow{1} \dot{X}_1 \xrightarrow{1/s} X_1 \xrightarrow{1} Y$ (with feedback $-1$); $\dot{X}_2 \xrightarrow{1/s} X_2 \xrightarrow{2} \dot{X}_1$ (with feedback $+1$).
   - $(sI - A) = \begin{bmatrix} s+1 & -2 \\ 0 & s-1 \end{bmatrix} \implies (sI - A)^{-1} = \frac{1}{(s+1)(s-1)}\begin{bmatrix} s-1 & 2 \\ 0 & s+1 \end{bmatrix}$.
   - $G(s) = C(sI-A)^{-1}B = \begin{bmatrix} 1 & 0 \end{bmatrix}\frac{1}{(s+1)(s-1)}\begin{bmatrix} s-1 & 2 \\ 0 & s+1 \end{bmatrix}\begin{bmatrix} 1 \\ 0 \end{bmatrix} = \frac{s-1}{(s+1)(s-1)} = \frac{1}{s+1}$.
2. **(ii) State Transition Matrix:**
   - Using partial fractions for the $(1,2)$ entry: $\frac{2}{(s+1)(s-1)} = \frac{1}{s-1} - \frac{1}{s+1}$.
   $$\Phi(t) = \mathcal{L}^{-1}\begin{bmatrix} \frac{1}{s+1} & \frac{1}{s-1} - \frac{1}{s+1} \\ 0 & \frac{1}{s-1} \end{bmatrix} = \begin{bmatrix} e^{-t} & e^t - e^{-t} \\ 0 & e^t \end{bmatrix}$$
3. **(iii) Eigenvalues & Eigenvectors:**
   - $\det(\lambda I - A) = (\lambda + 1)(\lambda - 1) = 0 \implies \mathbf{\lambda_1 = -1,\; \lambda_2 = 1}$.
   - For $\lambda_1 = -1$: $\begin{bmatrix} 0 & -2 \\ 0 & -2 \end{bmatrix}v_1 = 0 \implies v_{12} = 0 \implies \mathbf{v_1 = \begin{bmatrix} 1 \\ 0 \end{bmatrix}}$.
   - For $\lambda_2 = 1$: $\begin{bmatrix} 2 & -2 \\ 0 & 0 \end{bmatrix}v_2 = 0 \implies 2v_{21} - 2v_{22} = 0 \implies \mathbf{v_2 = \begin{bmatrix} 1 \\ 1 \end{bmatrix}}$.
4. **(iv) Observability:**
   $$CA = \begin{bmatrix} 1 & 0 \end{bmatrix}\begin{bmatrix} -1 & 2 \\ 0 & 1 \end{bmatrix} = \begin{bmatrix} -1 & 2 \end{bmatrix} \implies \mathcal{O} = \begin{bmatrix} C \\ CA \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ -1 & 2 \end{bmatrix} \implies \det(\mathcal{O}) = 2 \neq 0$$
   Since $\text{rank}(\mathcal{O}) = 2$, the system **is observable**.

#### 55. **Page 69, Q3 (Class Test (Page 2)):** Write the expression of transfer function in terms of the state-space elements.

For the LTI state-space model $\dot{x} = Ax + Bu$ and $y = Cx + Du$, taking the Laplace transform with zero initial conditions gives:
$$sX(s) = AX(s) + BU(s) \implies X(s) = (sI - A)^{-1}BU(s)$$
Substituting into $Y(s) = CX(s) + DU(s)$:
$$G(s) = \frac{Y(s)}{U(s)} = C(sI - A)^{-1}B + D$$

---

### **Mathematical Modeling of Mechanical, Electrical, and Electro-Mechanical Systems**

> [!abstract]- Core Concepts: Physical System Modeling
> - **Translational Mechanical Elements:** Mass $M \to M\ddot{x}$, Damper $B \to B\dot{x}$, Spring $K \to Kx$.
> - **Electrical Elements:** Resistor $R \to Ri$, Inductor $L \to L\frac{di}{dt}$, Capacitor $C \to \frac{1}{C}\int i\,dt$ (or $i_C = C\dot{v}_C$).
> - **Force-Voltage Analogy:** Force $f \leftrightarrow v$, Velocity $\dot{x} \leftrightarrow i$, $M \leftrightarrow L$, $B \leftrightarrow R$, $K \leftrightarrow 1/C$.
> - **Armature-Controlled DC Motor (constant field):**
>   - $V_a(s) = (R_a + sL_a)I_a(s) + K_b s\theta(s)$, $\quad T_m(s) = K_t I_a(s) = (Js^2 + Bs)\theta(s)$
>   - $\frac{\theta(s)}{V_a(s)} = \frac{K_t}{s\big[(R_a + sL_a)(Js + B) + K_t K_b\big]}$

#### 56. **Page 2, Q.(03) (Handwritten Theory Questions List):** Express the dynamics of a mass-spring damper system in state space form. Also represent it in block diagram form.

1. **Equation of Motion** (mass $M$, damper $B$, spring $K$, applied force $u(t)$, displacement $x(t)$):
   $$M\ddot{x} + B\dot{x} + Kx = u(t)$$
2. **State-Space Form:** Let $x_1 = x$ (position) and $x_2 = \dot{x}$ (velocity):
   - $\dot{x}_1 = x_2$
   - $\dot{x}_2 = \ddot{x} = -\frac{K}{M}x_1 - \frac{B}{M}x_2 + \frac{1}{M}u(t)$
   - Writing in matrix form with output $y = x = x_1$:
   $$\begin{bmatrix} \dot{x}_1 \\ \dot{x}_2 \end{bmatrix} = \begin{bmatrix} 0 & 1 \\ -\frac{K}{M} & -\frac{B}{M} \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} + \begin{bmatrix} 0 \\ \frac{1}{M} \end{bmatrix} u(t), \qquad y = \begin{bmatrix} 1 & 0 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix}$$
3. **Block Diagram Form:**
   - Start with summing junction: $U(s) - B s X(s) - K X(s) = M s^2 X(s)$.
   - Pass through $\boxed{\frac{1}{M}}$ $\to$ $\ddot{X}(s)$ $\to$ $\boxed{\frac{1}{s}}$ $\to$ $\dot{X}(s)$ $\to$ $\boxed{\frac{1}{s}}$ $\to$ $X(s)$.
   - Feed back $\dot{X}(s)$ through $\boxed{B}$ and $X(s)$ through $\boxed{K}$ (both with $-$ signs) to the input summing junction.

#### 57. **Page 5, Q.(28) (Handwritten Theory Questions List):** Derive the transfer function of a DC motor when $V_i(s)$ is input, $\theta(s)$ is output. Also express the transfer function in terms of the state-space elements.
![[Pasted image 20261207034114.png]]
1. **Motor Equations (Armature-Controlled):**
   - Armature KVL: $V_i(s) = (R_a + sL_a)I_a(s) + E_b(s) = (R_a + sL_a)I_a(s) + K_b s\theta(s)$
   - Torque balance: $T_m(s) = K_t I_a(s) = (Js^2 + Bs)\theta(s) \implies I_a(s) = \frac{Js^2 + Bs}{K_t}\theta(s)$
   - Substituting $I_a(s)$ into KVL and factoring out $\theta(s)$:
     $$V_i(s) = \left[\frac{(R_a + sL_a)(Js^2 + Bs)}{K_t} + K_b s\right]\theta(s) = \frac{s\big[(R_a + sL_a)(Js + B) + K_t K_b\big]}{K_t}\theta(s)$$
   - Rearranging gives the transfer function:
     $$\frac{\theta(s)}{V_i(s)} = \frac{K_t}{s\big[(R_a + sL_a)(Js + B) + K_t K_b\big]}$$
2. **In terms of State-Space Elements:**
   Choosing $x = [x_1,\; x_2,\; x_3]^T = [\theta,\; \dot{\theta},\; i_a]^T$:
   - $\dot{x}_1 = x_2$
   - $J\dot{x}_2 + B x_2 = K_t x_3 \implies \dot{x}_2 = -\frac{B}{J}x_2 + \frac{K_t}{J}x_3$
   - $L_a\dot{x}_3 + R_a x_3 + K_b x_2 = v_i \implies \dot{x}_3 = -\frac{K_b}{L_a}x_2 - \frac{R_a}{L_a}x_3 + \frac{1}{L_a}v_i$
   $$A = \begin{bmatrix} 0 & 1 & 0 \\ 0 & -\frac{B}{J} & \frac{K_t}{J} \\ 0 & -\frac{K_b}{L_a} & -\frac{R_a}{L_a} \end{bmatrix}, \quad B_m = \begin{bmatrix} 0 \\ 0 \\ \frac{1}{L_a} \end{bmatrix}, \quad C = \begin{bmatrix} 1 & 0 & 0 \end{bmatrix}, \quad D = [0]$$
   $$\frac{\theta(s)}{V_i(s)} = C(sI - A)^{-1}B_m + D$$

#### 58. **Page 14, Row 1 (Question Analysis Table (Year 21)):** What is state-space representation? Represent the dynamics of a DC motor in state-space form.

- **State-Space Representation:** A time-domain mathematical model of a dynamic system using first-order matrix differential equations: $\dot{x} = Ax + Bu,\; y = Cx + Du$.
- **DC Motor in State-Space Form:** → *See Part 2 of Q.57 above.*

#### 59. **Page 14, Row 2 (Question Analysis Table (Year 21)):** Find the state-space equations of the given circuit, where the outputs are the current through the resistor and the voltage across the inductor. **[figure Involved]**

![[attachments/fig_p14_row_2.png]]

1. **State Variables:** $x_1 = i_L(t)$ (inductor current), $x_2 = v_C(t)$ (capacitor voltage). Input: $u(t) = i(t)$.
2. **State Equations** (since $L_1, C_1, R_1$ are in parallel, $v_{L_1} = v_{C_1} = v_{R_1} = x_2$):
   - $\dot{x}_1 = \frac{1}{L_1} x_2$
   - KCL at top node: $i(t) = i_L + C_1 \dot{v}_C + \frac{v_C}{R_1} \implies \dot{x}_2 = -\frac{1}{C_1}x_1 - \frac{1}{R_1 C_1}x_2 + \frac{1}{C_1}i(t)$
   $$\begin{bmatrix} \dot{x}_1 \\ \dot{x}_2 \end{bmatrix} = \begin{bmatrix} 0 & \frac{1}{L_1} \\ -\frac{1}{C_1} & -\frac{1}{R_1 C_1} \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} + \begin{bmatrix} 0 \\ \frac{1}{C_1} \end{bmatrix} i(t)$$
3. **Output Equations** ($y_1 = i_R = \frac{x_2}{R_1}$, $y_2 = v_L = x_2$):
   $$\begin{bmatrix} y_1 \\ y_2 \end{bmatrix} = \begin{bmatrix} 0 & \frac{1}{R_1} \\ 0 & 1 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix}$$

#### 60. **Page 17, Row 1 (Question Analysis Table (Year 21)):** Draw the block diagram of the following network. Is this system an open loop or a closed loop control system? Explain why? **[figure Involved]**

![[Pasted image 20261207044420.png]]



1. **Circuit Equations** (inverting op-amp integrator):
   - Virtual ground at inverting terminal ($v_- \approx 0$):
    Every equation you write in the $s$-domain must be rearranged into the standard form:

$$\text{Output} = \big[\text{Block}\big] \times \big(\text{Input}_1 - \text{Input}_2\big)$$
   $$V_-(s) = \frac{1}{1 + sR_iC}V_i(s) + \frac{sR_iC}{1 + sR_iC}V_o(s)$$
 * With open-loop op-amp gain $A$ and $V_+(s) = 0$:
- **Step 1 (Branch Currents):**
    
    - Current through input resistor $R_i$:
        

$$I_i(s) = \frac{V_i(s) - V_-(s)}{R_i}$$

- Current through feedback capacitor $C$ (impedance $Z_C = \frac{1}{sC}$):
    

$$I_f(s) = \frac{V_o(s) - V_-(s)}{\frac{1}{sC}} = sC\big(V_o(s) - V_-(s)\big)$$

- **Step 2 (Apply KCL at Inverting Node):**
    

$$I_i(s) + I_f(s) = 0$$

$$\frac{V_i(s) - V_-(s)}{R_i} + sC\big(V_o(s) - V_-(s)\big) = 0$$

- **Step 3 (Solve for Inverting Terminal Voltage $V_-(s)$):**
    
    - Multiply the entire equation by $R_i$:
        

$$V_i(s) - V_-(s) + sR_iC\,V_o(s) - sR_iC\,V_-(s) = 0$$

- Group $V_-(s)$ terms on one side:
    

$$V_i(s) + sR_iC\,V_o(s) = V_-(s)(1 + sR_iC)$$
$$V_-(s) = \frac{1}{1 + sR_iC}V_i(s) + \frac{sR_iC}{1 + sR_iC}V_o(s)$$

* open loop 
$$V_o(s) = A\big(V_+(s) - V_-(s)\big) = -A\,V_-(s)$$
1. **Block Diagram:**
   - Input $V_i(s) \xrightarrow{\frac{1}{1+sR_iC}}$ Summing junction ($+$) $\xrightarrow{-A}$ $V_o(s)$, with feedback path from $V_o(s)$ through $\boxed{\frac{sR_iC}{1+sR_iC}}$ back to the summing junction ($+$ / inverting input).
3. **Open-Loop or Closed-Loop?**
   - It is a **closed-loop control system** because the capacitor $C$ provides a **negative feedback path** from the output $v_o$ back to the inverting input ($-$) of the op-amp, continuously forcing $v_- \to v_+ = 0$.

#### 61. **Page 31, Q.1(c) (RUET 2023 Odd Semester (SECTION-A)):** Draw the block diagram and determine the transfer function of the following circuit. **[figure Involved]** *(Exact duplicate also on: Page 17, Row 3 (Question Analysis Table (Year 20)))*


![[fig_p31_q_1_c-annotated.png]]
![[attachments/fig_p31_q_1_c.png]]

Let $Z_a = R_1 + R_2$, $Z_b = \frac{R_3}{1 + sR_3 C_2} + R_4$, $Z_{C1} = \frac{1}{sC_1}$, and $Z_{C3} = \frac{1}{sC_3}$. Writing KVL for the two meshes (currents $I_1(s)$ and $I_2(s)$):
- **Mesh 1 ($I_1$):** $(Z_a + Z_{C1})I_1(s) - Z_{C1}I_2(s) = V_{\text{in}}(s)$
- **Mesh 2 ($I_2$):** $-Z_{C1}I_1(s) + (Z_{C1} + Z_b + Z_{C3})I_2(s) = 0$
- **Solving for $I_2(s)$ using Cramer's rule:**
  $$\Delta = (Z_a + Z_{C1})(Z_{C1} + Z_b + Z_{C3}) - Z_{C1}^2, \qquad \Delta_2 = \det\begin{bmatrix} Z_a + Z_{C1} & V_{\text{in}}(s) \\ -Z_{C1} & 0 \end{bmatrix} = Z_{C1} V_{\text{in}}(s)$$
  $$I_2(s) = \frac{Z_{C1}}{\Delta} V_{\text{in}}(s)$$
- **Transfer Function** (with $V_o(s) = Z_{C3} I_2(s)$):
  $$\frac{V_o(s)}{V_{\text{in}}(s)} = \frac{Z_{C1} Z_{C3}}{(Z_a + Z_{C1})(Z_{C1} + Z_b + Z_{C3}) - Z_{C1}^2}$$
- **Block Diagram:** Draw cascading blocks for $I_1 = \frac{V_{\text{in}} - V_{C1}}{Z_a}$, $V_{C1} = Z_{C1}(I_1 - I_2)$, $I_2 = \frac{V_{C1} - V_o}{Z_b}$, and $V_o = Z_{C3} I_2$ with feedback loops.

#### 62. **Page 31, Q.2(b) (RUET 2023 Odd Semester (SECTION-A)):** Find the state-space equation of the following circuit when the outputs are the current through the resistor and voltage across the capacitor. **[figure Involved]** *(Exact duplicate also on: Page 14, Row 3 (Question Analysis Table (Year 20)))*

![[attachments/fig_p31_q_2_b.png]]

1. **State Variables:** $x_1 = i_L(t)$, $x_2 = v_C(t)$. Input: $u(t) = v(t)$.
2. **State Equations:**
   - KVL on left loop: $L\dot{i}_L + v_C = v(t) \implies \dot{x}_1 = -\frac{1}{L}x_2 + \frac{1}{L}v(t)$
   - KCL at right node: $i_L = C\dot{v}_C + \frac{v_C}{R} \implies \dot{x}_2 = \frac{1}{C}x_1 - \frac{1}{RC}x_2$
   $$\begin{bmatrix} \dot{x}_1 \\ \dot{x}_2 \end{bmatrix} = \begin{bmatrix} 0 & -\frac{1}{L} \\ \frac{1}{C} & -\frac{1}{RC} \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} + \begin{bmatrix} \frac{1}{L} \\ 0 \end{bmatrix} v(t)$$
3. **Output Equations** ($y_1 = i_R = \frac{x_2}{R}$, $y_2 = v_C = x_2$):
   $$\begin{bmatrix} y_1 \\ y_2 \end{bmatrix} = \begin{bmatrix} 0 & \frac{1}{R} \\ 0 & 1 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix}$$

#### 63. **Page 33, Q.1(c) (RUET 2022 Odd Semester (SECTION-A)):** Show the open loop transfer function for the DC servomotor is     $$\frac{\omega_o(s)}{V_i(s)} = \frac{k_t k_f}{R_f R_a (1+s\tau_a)(1+s\tau_f)\left[sJ + \frac{k_b k_t}{R_a(1+s\tau_a)}\right]}$$Where, $\tau_a = \frac{L_a}{R_a}$; $\tau_f = \frac{L_f}{R_f}$; $k_f =$ generator constant, volts/field amp; $k_t =$ motor torque constant, N-m/armature amp; $k_b =$ motor emf constant, volt/rad/sec, and $J =$ total inertia of the load & motor, kg-m$^2$. **[figure Involved]** *(Exact duplicate also on: Page 11, Row 4 (Fig. 1c) (Question Analysis Table (Year 19)))*

![[attachments/fig_p33_q_1_c.png]]

1. **Field Circuit:**
   $$V_i(s) = (R_f + sL_f)I_f(s) = R_f(1 + s\tau_f)I_f(s) \implies I_f(s) = \frac{V_i(s)}{R_f(1 + s\tau_f)}$$
2. **Generator EMF:**
   $$E_g(s) = k_f I_f(s) = \frac{k_f V_i(s)}{R_f(1 + s\tau_f)}$$
3. **Armature Circuit:**
   $$I_a(s) = \frac{E_g(s) - E_b(s)}{R_a + sL_a} = \frac{E_g(s) - k_b \omega_o(s)}{R_a(1 + s\tau_a)}$$
4. **Mechanical Load:**
   $$T(s) = k_t I_a(s) = sJ\,\omega_o(s)$$
5. **Combining (3) and (4):**
   $$sJ\,\omega_o(s) = \frac{k_t}{R_a(1+s\tau_a)}\big[E_g(s) - k_b\omega_o(s)\big] \implies \omega_o(s)\left[sJ + \frac{k_b k_t}{R_a(1+s\tau_a)}\right] = \frac{k_t E_g(s)}{R_a(1+s\tau_a)}$$
6. **Substitute $E_g(s)$ from (2):**
   $$\frac{\omega_o(s)}{V_i(s)} = \frac{k_t k_f}{R_f R_a (1+s\tau_a)(1+s\tau_f)\left[sJ + \frac{k_b k_t}{R_a(1+s\tau_a)}\right]}$$
   *(Note: The $J$ inside $[sJ + \dots]$ is standard; the printed question has a typo omitting $J$ next to $s$.)*

#### 64. **Page 33, Q.2(a) (RUET 2022 Odd Semester (SECTION-A)):** What is state-space? Represent the dynamics of mass-spring-damper system in state-space term. *(Exact duplicate also on: Page 14, Row 4 (Question Analysis Table (Year 19)))*

→ *Very similar to Q.58 and Q.56 above — see answers to Q.58 and Q.56.*

#### 65. **Page 34, Q.3(c) (RUET 2022 Odd Semester (Page 2 of 3)):** Determine the transfer function of the following system- **[figure Involved]** *(Exact duplicate also on: Page 11, Row 5 (Fig. 3c, p.11-12) (Question Analysis Table (Year 19)))*

![[attachments/fig_p34_q_3_c.png]]

This is a voltage divider with $Z_1(s) = R_2 \parallel \frac{1}{sC_2} = \frac{R_2}{1 + sR_2 C_2}$ and $Z_2(s) = R_1 + \frac{1}{sC_1} = \frac{1 + sR_1 C_1}{sC_1}$.
Multiplying numerator and denominator by $sC_1(1 + sR_2 C_2)$:
$$\frac{V_o(s)}{V_i(s)} = \frac{Z_2(s)}{Z_1(s) + Z_2(s)} = \frac{\frac{1+sR_1 C_1}{sC_1}}{\frac{R_2}{1+sR_2 C_2} + \frac{1+sR_1 C_1}{sC_1}} = \frac{(1 + sR_1 C_1)(1 + sR_2 C_2)}{sR_2 C_1 + (1 + sR_1 C_1)(1 + sR_2 C_2)}$$

#### 66. **Page 34, Q.5(a) (RUET 2022 Odd Semester (SECTION-B)):** For the following electrical network find a state-space representation if the output is the voltage across the capacitor and the resistor. **[figure Involved]** *(Exact duplicate also on: Page 15, Row 2 (a) (Question Analysis Table (Year 19, SECTION-B)))*

![[attachments/fig_p34_q_5_a.png]]

1. **State Variables:** $x_1 = v_C(t)$, $x_2 = i(t)$. Input: $u(t) = v_i(t)$.
2. **State Equations:**
   - $\dot{x}_1 = \frac{1}{C} x_2$
   - KVL: $v_i(t) = Ri + L\dot{i} + v_C \implies \dot{x}_2 = -\frac{1}{L}x_1 - \frac{R}{L}x_2 + \frac{1}{L}v_i(t)$
   $$\begin{bmatrix} \dot{x}_1 \\ \dot{x}_2 \end{bmatrix} = \begin{bmatrix} 0 & \frac{1}{C} \\ -\frac{1}{L} & -\frac{R}{L} \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} + \begin{bmatrix} 0 \\ \frac{1}{L} \end{bmatrix} v_i(t)$$
3. **Output Equations** ($y_1 = v_C = x_1$, $y_2 = v_R = Rx_2$):
   $$\begin{bmatrix} y_1 \\ y_2 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & R \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix}$$

#### 67. **Page 36, Q.1(c) (RUET 2021 Odd Semester (SECTION-A)):** Express the dynamics of a mass-spring-damper system in state-space form. Also represent it in block diagram form. *(Exact duplicate also on: Page 15, Row 4 (c) (Question Analysis Table (Year 18)))*

→ *Exact duplicate of Q.56 above — see answer to Q.56.*

#### 68. **Page 36, Q.3(b) (RUET 2021 Odd Semester (SECTION-A)):** Find the state-space of the following circuit when the outputs are the voltage across the capacitor and current through the inductor. **[figure Involved]** *(Exact duplicate also on: Page 15, Row 5 (b) (Question Analysis Table (Year 18)))*

![[attachments/fig_p36_q_3_b.png]]

1. **State Variables:** $x_1 = v_C(t)$, $x_2 = i_L(t)$. Input: $u(t) = v(t)$.
2. **State Equations:**
   - KCL at top-right node: $\frac{v(t) - v_C}{R} = C\dot{v}_C + i_L \implies \dot{x}_1 = -\frac{1}{RC}x_1 - \frac{1}{C}x_2 + \frac{1}{RC}v(t)$
   - Inductor: $L\dot{i}_L = v_C \implies \dot{x}_2 = \frac{1}{L}x_1$
   $$\begin{bmatrix} \dot{x}_1 \\ \dot{x}_2 \end{bmatrix} = \begin{bmatrix} -\frac{1}{RC} & -\frac{1}{C} \\ \frac{1}{L} & 0 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} + \begin{bmatrix} \frac{1}{RC} \\ 0 \end{bmatrix} v(t)$$
3. **Output Equations** ($y_1 = v_C = x_1$, $y_2 = i_L = x_2$):
   $$\begin{bmatrix} y_1 \\ y_2 \end{bmatrix} = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix}$$

#### 69. **Page 38, Q.1(c) (RUET 2020 Odd Examination (SECTION-A)):** Express the dynamics of a dc motor in state-space form. Also express it in transfer function form in terms of the state-space elements. *(Exact duplicate also on: Page 12, Row 5 (c) (Question Analysis Table (Year 17)))*

→ *Very similar to Q.57 above — see Part 2 of Q.57.*

#### 70. **Page 38, Q.2(b) (RUET 2020 Odd Examination (SECTION-A)):** Define transfer function. Find the transfer function, $I_1(s)/V(s)$ of the following circuit. **[figure Involved]** *(Exact duplicate also on: Page 12, Row 6 (b) (Question Analysis Table (Year 17)))*

![[attachments/fig_p38_q_2_b.png]]

- **Transfer Function:** → *See Q.2 above.*
- **Circuit Mesh Equations:**
  - Mesh 1: $(sL + R)I_1(s) - R I_2(s) = V(s)$
  - Mesh 2: $-R I_1(s) + \left(R + \frac{1}{sC}\right)I_2(s) = 0 \implies \left(\frac{sRC + 1}{sC}\right)I_2(s) = R I_1(s) \implies I_2(s) = \frac{sRC}{1 + sRC} I_1(s)$
- **Substitute $I_2(s)$ into Mesh 1:**
  $$\left(sL + R - \frac{sR^2 C}{1 + sRC}\right)I_1(s) = V(s) \implies \frac{(sL + R)(1 + sRC) - sR^2 C}{1 + sRC}I_1(s) = V(s)$$
  Expanding the numerator: $sL + s^2 RLC + R + sR^2 C - sR^2 C = s^2 RLC + sL + R$, so:
  $$\frac{s^2 RLC + sL + R}{1 + sRC} I_1(s) = V(s) \implies \frac{I_1(s)}{V(s)} = \frac{1 + sRC}{s^2 RLC + sL + R}$$

#### 71. **Page 39, Q.4(c) (RUET 2020 Odd Examination (Page 2/2)):** Find the state-space equation of the following circuit when the output current is taken through the resistor. **[figure Involved]** *(Exact duplicate also on: Page 15, Row 8 (c) (p.15-16) (Question Analysis Table (Year 17)))*

![[attachments/fig_p39_q_4_c.png]]

→ *Same circuit as Q.59 above, with single output $y = i_R = \frac{1}{R_1} x_2$:*
$$\begin{bmatrix} \dot{x}_1 \\ \dot{x}_2 \end{bmatrix} = \begin{bmatrix} 0 & \frac{1}{L_1} \\ -\frac{1}{C_1} & -\frac{1}{R_1 C_1} \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} + \begin{bmatrix} 0 \\ \frac{1}{C_1} \end{bmatrix} i(t), \qquad y = \begin{bmatrix} 0 & \frac{1}{R_1} \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix}$$

#### 72. **Page 40, Q.1(b) (RUET 2018 Odd Semester (SECTION-A)):** Derive the transfer function of a DC motor when $V_i(s)$ is the input, $\theta(s)$ is the output of the system. Also, express the transfer function in terms of the state-space elements. *(Exact duplicate also on: Page 12, Row 8 (b) (Question Analysis Table (Year 15, SECTION-A)))*

→ *Exact duplicate of Q.57 above — see answer to Q.57.*

#### 73. **Page 40, Q.2(b) (RUET 2018 Odd Semester (SECTION-A)):** Find the transfer function, $V_o(s)/V_i(s)$, for the following circuit. **[figure Involved]** *(Exact duplicate also on: Page 13, Row 2 (b) (Question Analysis Table (Year 15)))*

![[attachments/fig_p40_q_2_b.png]]

For an inverting op-amp, $\frac{V_o(s)}{V_i(s)} = -\frac{Z_2(s)}{Z_1(s)}$:
- $Z_1(s) = R_1 \parallel \frac{1}{sC_1} = \frac{R_1}{1 + sR_1 C_1}$
- $Z_2(s) = R_2 + \frac{1}{sC_2} = \frac{1 + sR_2 C_2}{sC_2}$
- **Transfer Function:**
  $$\frac{V_o(s)}{V_i(s)} = -\frac{Z_2(s)}{Z_1(s)} = -\frac{\frac{1 + sR_2 C_2}{sC_2}}{\frac{R_1}{1 + sR_1 C_1}} = -\frac{(1 + sR_1 C_1)(1 + sR_2 C_2)}{s R_1 C_2}$$
- Substituting $R_1 = 360\text{ k}\Omega$, $C_1 = 5.6\;\mu\text{F}$, $R_2 = 220\text{ k}\Omega$, $C_2 = 0.1\;\mu\text{F}$ ($R_1 C_1 = 2.016\text{ s}$, $R_2 C_2 = 0.022\text{ s}$, $R_1 C_2 = 0.036\text{ s}$):
  $$\frac{V_o(s)}{V_i(s)} = -\frac{(1 + 2.016s)(1 + 0.022s)}{0.036s} = -\frac{1 + (2.016 + 0.022)s + (2.016 \times 0.022)s^2}{0.036s} = -\frac{0.04435s^2 + 2.038s + 1}{0.036s}$$

#### 74. **Page 40, Q.2(c) (RUET 2018 Odd Semester (SECTION-A)):** Find the state-space model of the following circuit when the output is the current through the capacitor. **[figure Involved]** *(Exact duplicate also on: Page 16, Row 2 (c) (Question Analysis Table (Year 15)))*

![[attachments/fig_p40_q_2_c.png]]

1. **State Variables:** $x_1 = i_L(t)$, $x_2 = v_C(t)$. Input: $u(t) = v(t)$.
2. **State Equations:**
   - KVL on left loop: $v(t) = R_1 i_L + L\dot{i}_L + v_C \implies \dot{x}_1 = -\frac{R_1}{L}x_1 - \frac{1}{L}x_2 + \frac{1}{L}v(t)$
   - KCL at right node: $i_L = \frac{v_C}{R_2} + C\dot{v}_C \implies \dot{x}_2 = \frac{1}{C}x_1 - \frac{1}{R_2 C}x_2$
   $$\begin{bmatrix} \dot{x}_1 \\ \dot{x}_2 \end{bmatrix} = \begin{bmatrix} -\frac{R_1}{L} & -\frac{1}{L} \\ \frac{1}{C} & -\frac{1}{R_2 C} \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} + \begin{bmatrix} \frac{1}{L} \\ 0 \end{bmatrix} v(t)$$
3. **Output Equation** ($y = i_C = C\dot{v}_C = x_1 - \frac{x_2}{R_2}$):
   $$y = \begin{bmatrix} 1 & -\frac{1}{R_2} \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix}$$

#### 75. **Page 42, Q.1(c) (RUET 2017 Odd Semester (SECTION-A)):** Represent the dynamics of a DC motor in a block diagram form which is compatible in SIMULINK platform.
![[Pasted image 20261207052630.png]]
##### 1. SIMULINK-Compatible Equations (Step-by-Step)

- **Step 1: Electrical Loop (Solve for $\frac{di_a}{dt}$)**
    
    - Start with KVL:
        
        $$L\frac{di_a}{dt} + R i_a + K_b\omega = v_i$$
        
    - Isolate the derivative term:
        
        $$L\frac{di_a}{dt} = v_i - R i_a - K_b\omega$$
        
        $$\frac{di_a}{dt} = \frac{1}{L}\big(v_i - R i_a - K_b\omega\big)$$
        
    - Integrate once using $\frac{1}{s}$ to get armature current $i_a$:
        
        $$i_a = \int \frac{di_a}{dt}\,dt \implies I_a(s) = \frac{1}{s}\left[\frac{1}{L}\big(V_i(s) - R I_a(s) - K_b\Omega(s)\big)\right]$$
        
- **Step 2: Mechanical Loop (Solve for $\frac{d\omega}{dt}$)**
    
    - Start with torque balance ($T_m = K_t i_a$):
        
        $$J\frac{d\omega}{dt} + B\omega = K_t i_a$$
        
    - Isolate the derivative term:
        
        $$J\frac{d\omega}{dt} = K_t i_a - B\omega$$
        
        $$\frac{d\omega}{dt} = \frac{1}{J}\big(K_t i_a - B\omega\big)$$
        
    - Integrate once using $\frac{1}{s}$ to get angular velocity $\omega$:
        
        $$\omega = \int \frac{d\omega}{dt}\,dt \implies \Omega(s) = \frac{1}{s}\left[\frac{1}{J}\big(K_t I_a(s) - B\Omega(s)\big)\right]$$
        
- **Step 3: Angular Position (Optional Output $\theta$)**
    
    - Integrate angular velocity $\omega$ once using $\frac{1}{s}$:
        
        $$\frac{d\theta}{dt} = \omega \implies \Theta(s) = \frac{1}{s}\Omega(s)$$

#### 76. **Page 42, Q.3(c) (RUET 2017 Odd Semester (SECTION-A)):** Find the state-space representation of the electrical network shown in the figure below. The output is $v_o(t)$. **[figure Involved]**

![[attachments/fig_p42_q_3_c.png]]

*(Note: Two capacitors $C$ are in the top branches, inductor $L$ is in the shunt branch, and resistor $R$ is in series with the right capacitor $C$.)*
1. **State Variables:** $x_1 = v_{C_1}$ (left capacitor), $x_2 = v_{C_2} = v_o$ (right capacitor), $x_3 = i_L$ (inductor, downward).
2. **Node voltage at top of $L$:** $v_A = v_i - x_1$.
3. **State Equations:**
   - Right branch KVL: $v_A = R(C\dot{x}_2) + x_2 \implies \dot{x}_2 = \frac{1}{RC}(v_i - x_1 - x_2) = -\frac{1}{RC}x_1 - \frac{1}{RC}x_2 + \frac{1}{RC}v_i$
   - Inductor: $L\dot{x}_3 = v_A = v_i - x_1 \implies \dot{x}_3 = -\frac{1}{L}x_1 + \frac{1}{L}v_i$
   - KCL at node $A$: $C\dot{x}_1 = x_3 + C\dot{x}_2 \implies \dot{x}_1 = -\frac{1}{RC}x_1 - \frac{1}{RC}x_2 + \frac{1}{C}x_3 + \frac{1}{RC}v_i$
4. **Matrix Form & Output ($y = v_o = x_2$):**
   $$\begin{bmatrix} \dot{x}_1 \\ \dot{x}_2 \\ \dot{x}_3 \end{bmatrix} = \begin{bmatrix} -\frac{1}{RC} & -\frac{1}{RC} & \frac{1}{C} \\ -\frac{1}{RC} & -\frac{1}{RC} & 0 \\ -\frac{1}{L} & 0 & 0 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \\ x_3 \end{bmatrix} + \begin{bmatrix} \frac{1}{RC} \\ \frac{1}{RC} \\ \frac{1}{L} \end{bmatrix} v_i(t), \qquad y = \begin{bmatrix} 0 & 1 & 0 \end{bmatrix} x$$

#### 77. **Page 44, Q.8(a) (RUET 2017 Odd Semester (Page 3)):** Draw the block diagram representation of the following system. **[figure Involved]**

![[attachments/fig_p44_q_8_a.png]]

Let node voltage between $C_1, C_2, L_1$ be $V_1(s)$ and output across $L_2$ be $V_o(s)$:
1. $I_1(s) = sC_1[V_i(s) - V_1(s)]$
2. $I_2(s) = sC_2[V_1(s) - V_o(s)]$
3. $V_1(s) = sL_1[I_1(s) - I_2(s)]$
4. $V_o(s) = sL_2 I_2(s)$
Draw each equation as a cascade of summing junctions and gain blocks ($sC_1$, $sL_1$, $sC_2$, $sL_2$) with feedback loops.

#### 78. **Page 45, Q.1(b) (RUET 2016 Odd Semester (SECTION-A)):** Derive the transfer function of a DC motor when $V_i(s)$ is the input and $\omega(s)$ is the output of the system. Also, express the transfer function in terms of the state-space elements.

→ *Very similar to Q.57 above (with $\omega(s) = s\theta(s)$):*
$$\frac{\omega(s)}{V_i(s)} = \frac{K_t}{(R_a + sL_a)(Js + B) + K_t K_b}$$
In state-space form (using $x = [\omega,\; i_a]^T$):
$$A = \begin{bmatrix} -\frac{B}{J} & \frac{K_t}{J} \\ -\frac{K_b}{L_a} & -\frac{R_a}{L_a} \end{bmatrix}, \quad B_m = \begin{bmatrix} 0 \\ \frac{1}{L_a} \end{bmatrix}, \quad C = \begin{bmatrix} 1 & 0 \end{bmatrix}, \quad D = [0], \qquad \frac{\omega(s)}{V_i(s)} = C(sI - A)^{-1}B_m + D$$

#### 79. **Page 45, Q.2(b) (RUET 2016 Odd Semester (SECTION-A)):** Differentiate between transfer function and state-space. Find the state-space of the following circuit when the output is the current through the resistor. **[figure Involved]**

![[attachments/fig_p45_q_2_b.png]]

- **Difference:** → *See Q.41 above.*
- **State-Space of Circuit:** → *Same circuit as Q.62 above, with single output $y = i_R = \frac{1}{R}x_2$:*
  $$\begin{bmatrix} \dot{x}_1 \\ \dot{x}_2 \end{bmatrix} = \begin{bmatrix} 0 & -\frac{1}{L} \\ \frac{1}{C} & -\frac{1}{RC} \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix} + \begin{bmatrix} \frac{1}{L} \\ 0 \end{bmatrix} v(t), \qquad y = \begin{bmatrix} 0 & \frac{1}{R} \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \end{bmatrix}$$

#### 80. **Page 45, Q.2(c) (RUET 2016 Odd Semester (SECTION-A)):** Find the transfer function, $I_2(s)/V(s)$ of the following circuit. **[figure Involved]**

![[attachments/fig_p45_q_2_c.png]]

Using the mesh equations from Q.70 above:
- $I_2(s) = \frac{sRC}{1 + sRC} I_1(s)$ and $\frac{I_1(s)}{V(s)} = \frac{1 + sRC}{s^2 RLC + sL + R}$
- Multiplying them gives:
  $$\frac{I_2(s)}{V(s)} = \frac{sRC}{s^2 RLC + sL + R}$$

#### 81. **Page 47, Q.1(c) (RUET 2015 3rd Year 5th Semester (SECTION-A)):** Determine the transfer function and draw the block diagram of the following circuit. **[figure Involved]**
![[Pasted image 20261207061405.png]]

1. **Circuit Equations** (node voltage $V_1(s)$ across $C_1$):
   - $I_1(s) = \frac{V_i(s) - V_1(s)}{R_1}$, $\quad I_2(s) = \frac{V_1(s) - V_o(s)}{R_2}$
   - $V_1(s) = \frac{1}{sC_1}[I_1(s) - I_2(s)]$, $\quad V_o(s) = \frac{1}{sC_2} I_2(s)$
2. **Transfer Function** (solving backward from $V_o(s)$):
   - $I_2(s) = sC_2 V_o(s)$
   - $V_1(s) = V_o(s) + R_2 I_2(s) = (1 + sR_2 C_2)V_o(s)$
   - $I_1(s) = I_2(s) + sC_1 V_1(s) = \big[sC_2 + sC_1(1 + sR_2 C_2)\big]V_o(s)$
   - $V_i(s) = V_1(s) + R_1 I_1(s) = \big[(1 + sR_2 C_2) + sR_1 C_2 + sR_1 C_1(1 + sR_2 C_2)\big]V_o(s)$
   - Expanding gives $V_i(s) = \big[R_1 R_2 C_1 C_2 s^2 + (R_1 C_1 + R_2 C_2 + R_1 C_2)s + 1\big]V_o(s)$, so:
     $$\frac{V_o(s)}{V_i(s)} = \frac{1}{R_1 R_2 C_1 C_2 s^2 + (R_1 C_1 + R_2 C_2 + R_1 C_2)s + 1}$$
3. **Block Diagram:** Cascade the four blocks $\frac{1}{R_1}$, $\frac{1}{sC_1}$, $\frac{1}{R_2}$, $\frac{1}{sC_2}$ with negative feedback paths from $V_1$ to the first summer, $I_2$ to the second summer, and $V_o$ to the third summer.

#### 82. **Page 48, Q.3(b) (RUET 2015 3rd Year 5th Semester (Page 2 of 2)):** Draw the electric analogous circuit and find $X_o(s)/X_i(s)$ for the following figure. **[figure Involved]**

![[attachments/fig_p48_q_3_b.png]]

1. **Force-Voltage Analogy** ($x \leftrightarrow q$, $\dot{x} \leftrightarrow i$, $B \leftrightarrow R$, $K \leftrightarrow 1/C$):
   - Mechanical equation at node $x_o$: $B_1(\dot{x}_i - \dot{x}_o) + K_1(x_i - x_o) = B_2 \dot{x}_o$.
   - Analogous electrical circuit: Input voltage/charge $x_i$ drives $(R_1 \parallel C_1)$ in series with $R_2$ (output $x_o$ across $R_2$), where $R_1 = B_1$, $C_1 = 1/K_1$, $R_2 = B_2$.
2. **Transfer Function** (taking Laplace transform with zero initial conditions):
   $$(B_1 s + K_1)[X_i(s) - X_o(s)] = B_2 s X_o(s) \implies (B_1 s + K_1)X_i(s) = \big[(B_1 + B_2)s + K_1\big]X_o(s)$$
   $$\frac{X_o(s)}{X_i(s)} = \frac{B_1 s + K_1}{(B_1 + B_2)s + K_1}$$

#### 83. **Page 50, Q.1(c) (RUET 2014 3rd Year 6th Semester (SECTION-A)):** Define the block diagram and transfer function. For the following system, show that the open loop transfer function $$\frac{\omega_o(s)}{V_i(s)} = \frac{k_t k_f}{R_f R_a (1+s\tau_f)(1+s\tau_a)\left[sJ + \frac{k_t k_b}{R_a(1+s\tau_a)}\right]}$$ Where, $\tau_a = \frac{L_a}{R_a}$, & $\tau_f = \frac{L_f}{R_f}$, $k_f =$ generator constant, $k_b =$ motor emf constant, $k_t =$ motor torque constant and $J =$ total inertia of the load and motor. **[figure Involved]**

![[attachments/fig_p50_q_1_c.png]]

- **Block Diagram:** A pictorial representation of the cause-and-effect relationship between input and output of a system using functional blocks, summing junctions, and pickoff points.
- **Transfer Function:** → *See Q.2 above.*
- **Derivation:** → *Exact same derivation as Q.63 above — see answer to Q.63.*

#### 84. **Page 50, Q.2(a) (RUET 2014 3rd Year 6th Semester (SECTION-A)):** Obtain the transfer function $\frac{X_1(s)}{U(s)}$ and $\frac{X_2(s)}{U(s)}$ of the mechanical system shown in following figure. **[figure Involved]**

![[attachments/fig_p50_q_2_a.png]]

1. **Equations of Motion** (input force $u(t)$ on $m_1$, springs $k_1, k_2, k_3$, damper $b_1$ between $m_1$ and $m_2$):
   - Mass $m_1$: $m_1\ddot{x}_1 + b_1(\dot{x}_1 - \dot{x}_2) + k_1 x_1 + k_2(x_1 - x_2) = u(t)$
   - Mass $m_2$: $m_2\ddot{x}_2 + b_1(\dot{x}_2 - \dot{x}_1) + k_2(x_2 - x_1) + k_3 x_2 = 0$
   - Taking Laplace transform (zero initial conditions) and grouping terms:
     - $(m_1 s^2 + b_1 s + k_1 + k_2)X_1(s) - (b_1 s + k_2)X_2(s) = U(s)$
     - $-(b_1 s + k_2)X_1(s) + (m_2 s^2 + b_1 s + k_2 + k_3)X_2(s) = 0$
2. **Determinant $\Delta(s)$:**
   $$\Delta(s) = (m_1 s^2 + b_1 s + k_1 + k_2)(m_2 s^2 + b_1 s + k_2 + k_3) - (b_1 s + k_2)^2$$
3. **Transfer Functions (by Cramer's Rule):**
   - $\Delta_1(s) = \det\begin{bmatrix} U(s) & -(b_1 s + k_2) \\ 0 & m_2 s^2 + b_1 s + k_2 + k_3 \end{bmatrix} = (m_2 s^2 + b_1 s + k_2 + k_3)U(s)$
   - $\Delta_2(s) = \det\begin{bmatrix} m_1 s^2 + b_1 s + k_1 + k_2 & U(s) \\ -(b_1 s + k_2) & 0 \end{bmatrix} = (b_1 s + k_2)U(s)$
   $$\frac{X_1(s)}{U(s)} = \frac{m_2 s^2 + b_1 s + k_2 + k_3}{\Delta(s)}, \qquad \frac{X_2(s)}{U(s)} = \frac{b_1 s + k_2}{\Delta(s)}$$

#### 85. **Page 52, Q.2(b) (RUET 2013 3rd Year 6th Semester (SECTION A)):** Find out the transfer function of a armature control d.c motor shown in figure below. **[figure Involved]**

![[attachments/fig_p52_q_2_b.png]]

→ *Very similar to Q.57 above (with $V_a = V$, $R_a$, $L_a$, $J$, $B$) — see Part 1 of Q.57:*
$$\frac{\theta(s)}{V(s)} = \frac{K_t}{s\big[(R_a + sL_a)(Js + B) + K_t K_b\big]}$$

#### 86. **Page 52, Q.3(b) (RUET 2013 3rd Year 6th Semester (SECTION A)):** Draw the block diagram of the circuit shown below **[figure Involved]**

![[attachments/fig_p52_q_3_b.png]]

→ *Same two-stage $RC$ circuit as Q.81 above ($V_2$ across $C_1$, $V_o$ across $C_2$) — see the block diagram description in Q.81.*

#### 87. **Page 53, Q.5(a) (RUET 2013 3rd Year 6th Semester (SECTION B)):** Draw the free body diagram of the following system and obtain a state-space representation of the system. **[figure Involved]**

![[attachments/fig_p53_q_5_a.png]]

1. **Free Body Diagrams** ($B_1 = 0$, $B_2 = 0$; damper $B$ between wall and $M_1$; spring $K$ between $M_1$ and $M_2$; input $u(t)$ on $M_2$):
   - $M_1$: $M_1\ddot{y}_1 + B\dot{y}_1 + K(y_1 - y_2) = 0 \implies \ddot{y}_1 = -\frac{K}{M_1}y_1 - \frac{B}{M_1}\dot{y}_1 + \frac{K}{M_1}y_2$
   - $M_2$: $M_2\ddot{y}_2 + K(y_2 - y_1) = u(t) \implies \ddot{y}_2 = \frac{K}{M_2}y_1 - \frac{K}{M_2}y_2 + \frac{1}{M_2}u(t)$
2. **State-Space Representation** ($x_1 = y_1, x_2 = \dot{y}_1, x_3 = y_2, x_4 = \dot{y}_2$):
   $$\begin{bmatrix} \dot{x}_1 \\ \dot{x}_2 \\ \dot{x}_3 \\ \dot{x}_4 \end{bmatrix} = \begin{bmatrix} 0 & 1 & 0 & 0 \\ -\frac{K}{M_1} & -\frac{B}{M_1} & \frac{K}{M_1} & 0 \\ 0 & 0 & 0 & 1 \\ \frac{K}{M_2} & 0 & -\frac{K}{M_2} & 0 \end{bmatrix}\begin{bmatrix} x_1 \\ x_2 \\ x_3 \\ x_4 \end{bmatrix} + \begin{bmatrix} 0 \\ 0 \\ 0 \\ \frac{1}{M_2} \end{bmatrix} u(t)$$

#### 88. **Page 55, Q.4 (Class Test-01):** Draw the block diagram and find out the transfer function $T(s) = \frac{\omega_0(s)}{V_f(s)}$. **[figure Involved]**

![[attachments/fig_p55_q_4.png]]

→ *Same Ward-Leonard generator–motor system as Q.63 above, with viscous friction $B$ included on the load ($Js + B$ instead of $Js$):*
1. **Block Diagram:** Cascade $\boxed{\frac{1}{R_f + sL_f}}$ $\to$ $\boxed{K_f}$ $\to$ Summer ($+E_g, -E_b$) $\to$ $\boxed{\frac{1}{R_a + sL_a}}$ $\to$ $\boxed{K_t}$ $\to$ $\boxed{\frac{1}{Js + B}}$ $\to \omega_0(s)$, with feedback $\omega_0(s) \xrightarrow{K_b} E_b(s)$ to the armature summer.
2. **Transfer Function:**
   $$T(s) = \frac{\omega_0(s)}{V_f(s)} = \frac{K_f K_t}{(R_f + sL_f)\big[(R_a + sL_a)(Js + B) + K_t K_b\big]}$$

#### 89. **Page 56, Q.2 (second) (CT-01 (20 Series, C-Section)):** Define Block diagram and Transfer function. Find the equivalent transfer function $\theta(s)/V_a(s)$ of the following system. **[figure Involved]**

![[attachments/fig_p56_q_2_second.png]]

- **Block Diagram & Transfer Function:** → *See Q.83 and Q.2 above.*
- **Transfer Function $\theta(s)/V_a(s)$:** → *See Part 1 of Q.57 above:*
  $$\frac{\theta(s)}{V_a(s)} = \frac{K_t}{s\big[(R_a + sL_a)(Js + B) + K_t K_b\big]}$$

#### 90. **Page 57, Q2 (CT#01 on EEE 3105):** Find the transfer function, $I_1(s)/V(s)$ of the following circuit. **[figure Involved]**

![[attachments/fig_p57_q2.png]]

→ *Exact same circuit as Q.70 above — see answer to Q.70:*
$$\frac{I_1(s)}{V(s)} = \frac{1 + sRC}{s^2 RLC + sL + R}$$

#### 91. **Page 58, Q2 (CT#01 on EEE 3105):** Define transfer function. Determine the transfer function of the following system **[figure Involved]**

![[attachments/fig_p58_q2.png]]

- **Transfer Function:** → *See Q.2 above.*
- **Circuit Transfer Function:** → *Exact same circuit as Q.65 above — see answer to Q.65:*
  $$\frac{V_o(s)}{V_i(s)} = \frac{(1 + sR_1 C_1)(1 + sR_2 C_2)}{sR_2 C_1 + (1 + sR_1 C_1)(1 + sR_2 C_2)}$$

#### 92. **Page 58, Q1 (CT#02 on EEE 3105 (Section: A)):** Find the state-space equation of the following circuit when the outputs are the voltages across the resistor and the capacitor. **[figure Involved]**

![[attachments/fig_p58_q1.png]]

→ *Exact same circuit and outputs as Q.66 above — see answer to Q.66.*

#### 93. **Page 58, Q2 (CT#02 on EEE 3105 (Section: A)):** Express the dynamic of a mass-spring-damper system in conventional technique using the elements of modern control technique.

*(Meaning: derive the transfer function $G(s) = \frac{X(s)}{U(s)}$ from the state-space matrices $A, B, C, D$ of the mass-spring-damper system.)*
1. **State-Space Matrices** (from Q.56):
   $$A = \begin{bmatrix} 0 & 1 \\ -\frac{K}{M} & -\frac{B}{M} \end{bmatrix}, \quad B_m = \begin{bmatrix} 0 \\ \frac{1}{M} \end{bmatrix}, \quad C = \begin{bmatrix} 1 & 0 \end{bmatrix}, \quad D = [0]$$
2. **Transfer Function via $G(s) = C(sI - A)^{-1}B_m + D$:**
   - $(sI - A) = \begin{bmatrix} s & -1 \\ \frac{K}{M} & s + \frac{B}{M} \end{bmatrix}$, $\quad \det(sI - A) = s\left(s + \frac{B}{M}\right) + \frac{K}{M} = s^2 + \frac{B}{M}s + \frac{K}{M}$.
   $$(sI - A)^{-1} = \frac{1}{s^2 + \frac{B}{M}s + \frac{K}{M}}\begin{bmatrix} s + \frac{B}{M} & 1 \\ -\frac{K}{M} & s \end{bmatrix}$$
   $$G(s) = \begin{bmatrix} 1 & 0 \end{bmatrix}\frac{1}{s^2 + \frac{B}{M}s + \frac{K}{M}}\begin{bmatrix} s + \frac{B}{M} & 1 \\ -\frac{K}{M} & s \end{bmatrix}\begin{bmatrix} 0 \\ \frac{1}{M} \end{bmatrix} = \frac{1/M}{s^2 + \frac{B}{M}s + \frac{K}{M}} = \frac{1}{Ms^2 + Bs + K}$$

#### 94. **Page 60, Q2 (CT#01 on EEE 3105 (Section: B (21 Series))):** Determine the transfer function of the following system when the output is the current through the resistor. **[figure Involved]** *(Exact duplicate also on: Page 65, Q2 (CT#01 on EEE 3105 (Section: B, 21 Series)))*

![[attachments/fig_p60_q2.png]]

From Q.62, parallel impedance $Z_p(s) = R \parallel \frac{1}{sC} = \frac{R\cdot\frac{1}{sC}}{R + \frac{1}{sC}} = \frac{R}{1 + sRC}$.
- Total impedance: $Z_{\text{total}}(s) = sL + \frac{R}{1 + sRC} = \frac{sL(1 + sRC) + R}{1 + sRC} = \frac{s^2 RLC + sL + R}{1 + sRC}$.
- Voltage across $R$ (by voltage division):
  $$V_R(s) = V(s)\frac{Z_p(s)}{Z_{\text{total}}(s)} = V(s)\frac{\frac{R}{1 + sRC}}{\frac{s^2 RLC + sL + R}{1 + sRC}} = \frac{R}{s^2 RLC + sL + R} V(s)$$
- **Current through $R$:**
  $$\frac{I_R(s)}{V(s)} = \frac{V_R(s)/R}{V(s)} = \frac{1}{s^2 RLC + sL + R}$$

#### 95. **Page 63, Q2 (CT#01 on EEE 3105 (Section: A, 21 Series)):** Determine the transfer function $\frac{V(s)}{I(s)}$ of the following system **[figure Involved]**

![[attachments/fig_p63_q2.png]]

Since $R$, $L$, and $C$ are all in parallel with current source $i(t)$ and voltage $v(t)$ across them, KCL at the top node gives:
$$I(s) = V(s)\left(\frac{1}{R} + \frac{1}{sL} + sC\right) = V(s)\left(\frac{sL + R + s^2 RLC}{sRL}\right) = V(s)\left(\frac{s^2 RLC + sL + R}{sRL}\right)$$
Therefore:
$$\frac{V(s)}{I(s)} = \frac{sRL}{s^2 RLC + sL + R}$$
