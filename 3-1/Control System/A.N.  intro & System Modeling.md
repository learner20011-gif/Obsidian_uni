![[Pasted image 20261206005459.png|383]]
![[Screenshot_20261207-082355_WPS Office.png]]


![[Pasted image 20261207005955.png]]
![[CloverInk-2026-12-06T21-50-25.svg]]
![[CloverInk-2026-12-06T22-01-54.svg]]

![[CloverInk-2026-12-06T22-04-22.svg]]

![[Pasted image 20261206014213.png|421]]

![[Pasted image 20261206230701-annotated.png]]
![[Pasted image 20261206232757.png|392]]
![[Pasted image 20261207005115.png]]

### - **How Equation (1) works (Open-loop TF):** Imagine cutting the wire right before $B(s)$ enters the summing circle (opening the loop). Starting at $E(s)$, the signal multiplies through $G(s)$ to make $C(s)$, and then through $H(s)$ to make $B(s)$:
    

$$B(s) = H(s)C(s) = H(s)[G(s)E(s)] \implies \frac{B(s)}{E(s)} = G(s)H(s)$$

**Easy Step-by-Step Derivation (Equations 3–5)**

The goal is to find the **Closed-loop Transfer Function** $\frac{C(s)}{R(s)}$ (Overall Output divided by Overall Input) by eliminating $E(s)$ and $B(s)$:

1. **Write the output (Eq. 3):** From the forward block $G(s)$:
    

$$C(s) = G(s)E(s)$$

2. **Write the error signal (Eq. 4):** At the summing circle, feedback $B(s)$ is subtracted from input $R(s)$. Since $B(s) = H(s)C(s)$:
    

$$E(s) = R(s) - B(s) = R(s) - H(s)C(s)$$

3. **Substitute and solve (Eq. 5):** Plug $E(s)$ from Step 2 into Step 1:
    

$$C(s) = G(s)[R(s) - H(s)C(s)]$$

Expand the right side and move all $C(s)$ terms to the left:

$$C(s) + G(s)H(s)C(s) = G(s)R(s)$$

Factor out $C(s)$ and divide to get the final ratio:

$$C(s)[1 + G(s)H(s)] = G(s)R(s) \implies \frac{C(s)}{R(s)} = \frac{G(s)}{1 + G(s)H(s)}$$


### **1. Effect of Feedback on Stability (Slide 1)**

- A system has a main path ($G(s)$) and feedback loops ($H_1(s), H_2(s)$) that send output information back to the input.
    
- The overall behavior is written as:
    

$$\frac{C(s)}{R(s)} = \frac{G(s)}{1 + G(s)H_1(s) + G(s)H_2(s)}$$

- **Why it matters:** Adding feedback changes the bottom part (denominator) of the equation, which lets engineers tune the system so it doesn't go out of control or become unstable.
    
- **The Core Rule:** Engineers set the denominator equal to zero to find its roots (called **poles**).
    
    - **Negative roots** = **Stable** (vibrations die out over time).
        
    - **Positive roots** = **Unstable** (output explodes to infinity).
        

**Simple Math Example (Balancing a Stick):**

- **1. Without Feedback (Unstable):**
    
    Suppose a raw motor or robot has the equation $G(s) = \frac{1}{s - 2}$.
    
    - Denominator: $s - 2 = 0 \rightarrow$ Root is **$s = +2$** (Positive).
        
    - **Result:** Because the root is positive, the slightest nudge causes the robot to tip over and crash. You cannot change the $-2$ inside the hardware.
        
- **2. Adding Feedback (Stable):**
    
    Now we add a sensor feedback loop with a tunable dial $H(s) = K$. Using the formula $1 + G(s)H(s)$ in the denominator:
    
    - New Denominator: $(s - 2) + K = 0 \rightarrow$ Root is **$s = 2 - K$**.
        
    - **Result:** If the engineer turns the feedback dial to **$K = 5$**, the root becomes $2 - 5 =$ **$s = -3$** (Negative).
        

By simply adjusting $K$ in the feedback loop, the engineer flips a positive (unstable) root into a negative (stable) one without rebuilding the hardware.

### **2. Handling Disturbances (Slides 2, 3, & 4)**

Imagine driving a car with cruise control: your target speed is the **Reference Input $R(s)$**, and a sudden hill or wind gust is a **Disturbance $D(s)$**. To see how the system handles both, we test them one by one (Superposition):

- **Step A — Only Disturbance ($R(s) = 0$):** We ignore the target input and look only at how the disturbance affects the output $C_D(s)$:
    

$$\frac{C_D(s)}{D(s)} = \frac{G_2(s)}{1 + G_1(s)G_2(s)H(s)}$$

- **Step B — Only Target Input ($D(s) = 0$):** We ignore the disturbance and look only at how the target input affects the output $C_R(s)$:
    

$$\frac{C_R(s)}{R(s)} = \frac{G_1(s)G_2(s)}{1 + G_1(s)G_2(s)H(s)}$$

- **Step C — Total Output:** Adding both effects together gives the real-world output:
    

$$C(s) = C_R(s) + C_D(s) = \frac{G_2(s)}{1 + G_1(s)G_2(s)H(s)} \big[ G_1(s)R(s) + D(s) \big]$$

**3. Two Big Advantages of Feedback (Slides 5 & 6)**

If we make the controller gain $G_1(s)$ very large (so $G_1(s)G_2(s)H(s) \gg 1$):

- **Advantage 1: Disturbances are blocked (Slide 5)**
    
    - Because $G_1(s)$ is huge, the bottom of the disturbance equation becomes huge, making the whole fraction approach **zero** ($\frac{C_D(s)}{D(s)} \approx 0$).
        
    - **Takeaway:** External noise (like wind hitting a car) barely affects the output.
        
- **Advantage 2: Component changes don't ruin the output (Slide 6)**
    
    - In the target input equation, the huge $G_1(s)G_2(s)$ on top and bottom cancel out, leaving:
        

$$\frac{C_R(s)}{R(s)} \approx \frac{1}{H(s)}$$

- **Takeaway:** Even if the motor or main parts ($G_1, G_2$) wear out or change over time, the system stays accurate because the output depends only on the feedback sensor $H(s)$.

### Part 1: Mass–Spring–Damper System (Car Suspension)

Think of a car wheel hitting a bump: the car body is the **Mass ($M$)**, the coil spring is **$K$**, and the shock absorber is the **Damper ($B$)**.

- **1. The Physics Equation (Slide 1):**
    
    When you pull the mass with a force $u(t)$, three things resist that movement ($y$):
    

$$\underbrace{M\frac{d^2y}{dt^2}}_{\text{Inertia}} + \underbrace{B\frac{dy}{dt}}_{\text{Friction}} + \underbrace{Ky}_{\text{Spring pull}} = u(t)$$

Converting this to the $s$-domain gives the **Transfer Function** (Output movement divided by Input force):

$$G(s) = \frac{Y(s)}{U(s)} = \frac{1}{Ms^2 + Bs + K}$$

- **2. Simulink Computer Model (Slide 2):**
    
    To simulate this on a computer, we isolate acceleration ($\frac{d^2y}{dt^2}$) on the left side:
    

$$\frac{d^2y}{dt^2} = \frac{1}{M}u(t) - \frac{B}{M}\frac{dy}{dt} - \frac{K}{M}y$$

- **How the blocks work:** The diagram takes acceleration, passes it through a $\frac{1}{s}$ block (**Integrator**) to get speed ($\frac{dy}{dt}$), and passes it through a second $\frac{1}{s}$ block to get position ($y$). Speed and position are looped back to subtract from the input force.
    
- **3. The Graph Result (Slide 3):** When a constant push is applied at $t = 1\text{ second}$ (with $M=2\text{ kg}, B=4, K=16$), the mass jumps up to $0.65\text{ m}$, bounces slightly, and settles smoothly at $0.5\text{ m}$.
    

### Part 2: DC Motor System

A DC motor converts **electrical voltage ($V_a$)** into **spinning motion ($\theta$ or $\omega$)** through two linked parts:

- **1. Electrical Side (The Wires):**
    
    Input voltage $v_a$ pushes current $i_a$ through wire resistance ($R$) and coil inductance ($L$). As the motor spins, it acts like a mini-generator creating reverse voltage (**Back EMF**, $v_b = K_b\omega$) that pushes back:
    

$$L\frac{di_a}{dt} + Ri_a + K_b\omega = v_a$$

- **2. Mechanical Side (The Spinning Shaft):**
    
    Current creates twisting force (**Torque**, $\tau = K_t i_a$) that spins the heavy rotor ($J$) against shaft friction ($B$):
    

$$J\frac{d\omega}{dt} + B\omega = K_t i_a$$

- **3. Final Motor Equations (Combining Both):**
    
    By converting both equations using the Laplace transform and substituting current $I_a(s)$ into the mechanical equation, we get two final formulas:
    
    - **For Shaft Angle ($\theta$):**
        

$$\frac{\theta(s)}{V_a(s)} = \frac{K_t}{s\big[(Js + B)(Ls + R) + K_t K_b\big]}$$

- **For Spinning Speed ($\omega$):** Since speed is the rate of change of angle ($\omega(s) = s\theta(s)$), the extra $s$ in the bottom simply cancels out:
    

$$\frac{\omega(s)}{V_a(s)} = \frac{K_t}{(Js + B)(Ls + R) + K_t K_b}$$

Here is the step-by-step math breakdown showing how the two DC motor equations combine into the final transfer functions:

  

- **1. What are our two starting equations? (Time Domain)**
    
    - **Substitute $\omega = \frac{d\theta}{dt}$** into both the electrical and mechanical equations so everything uses angle ($\theta$) and current ($i_a$):
        
        - **Electrical:** $L\frac{di_a}{dt} + Ri_a + K_b\frac{d\theta}{dt} = v_a$
            
        - **Mechanical:** $J\frac{d^2\theta}{dt^2} + B\frac{d\theta}{dt} = K_t i_a$
            
- **2. How do we convert them to algebra? (Laplace Transform)**
    
    - **Why?** Replacing derivatives with $s$ ($\frac{d}{dt} \rightarrow s$ and $\frac{d^2}{dt^2} \rightarrow s^2$, assuming zero initial conditions) turns calculus into simple multiplication:
        
        - **Electrical ($s$-domain):** $LsI_a(s) + RI_a(s) + K_b s\theta(s) = V_a(s)$
            
        - **Mechanical ($s$-domain):** $Js^2\theta(s) + Bs\theta(s) = K_t I_a(s)$
            
- **3. How do we eliminate current $I_a(s)$? (Substitution)**
    
    - **Step A — Solve for $I_a(s)$ in the electrical equation:**
        
        - Factor out $I_a(s)$: $(Ls + R)I_a(s) = V_a(s) - K_b s\theta(s)$
            
        - Divide by $(Ls + R)$:
            

$$I_a(s) = \frac{V_a(s) - K_b s\theta(s)}{Ls + R}$$

- **Step B — Plug $I_a(s)$ into the mechanical equation:**
    
    - Factor out $s\theta(s)$ on the left side first:
        

$$s(Js + B)\theta(s) = K_t \left[ \frac{V_a(s) - K_b s\theta(s)}{Ls + R} \right]$$

- **4. How do we get the final Angle formula $\frac{\theta(s)}{V_a(s)}$? (Rearranging)**
    
    - **Clear the fraction:** Multiply both sides by $(Ls + R)$:
        

$$s(Js + B)(Ls + R)\theta(s) = K_t V_a(s) - K_t K_b s\theta(s)$$

- **Group all $\theta(s)$ terms on the left:**
    

$$s(Js + B)(Ls + R)\theta(s) + K_t K_b s\theta(s) = K_t V_a(s)$$

- **Factor out $s\theta(s)$:**
    

$$s\big[(Js + B)(Ls + R) + K_t K_b\big]\theta(s) = K_t V_a(s)$$

- **Divide to get Output over Input:**
    

$$\frac{\theta(s)}{V_a(s)} = \frac{K_t}{s\big[(Js + B)(Ls + R) + K_t K_b\big]}$$

- **5. How do we switch from Angle ($\theta$) to Speed ($\omega$)?**
    
    - **What is the link?** Speed is the derivative of angle ($\omega = \frac{d\theta}{dt}$), which in Laplace means $\omega(s) = s\theta(s)$ (or $\theta(s) = \frac{\omega(s)}{s}$).
        
    - **Cancel the $s$:** Multiply both sides by $s$ to cancel the $s$ in the denominator:
        

$$\frac{\omega(s)}{V_a(s)} = \frac{K_t}{(Js + B)(Ls + R) + K_t K_b}$$
* for drawing block diagramEvery equation you write in the $s$-domain must be rearranged into the standard form:

$$\text{Output} = \big[\text{Block}\big] \times \big(\text{Input}_1 - \text{Input}_2\big)$$