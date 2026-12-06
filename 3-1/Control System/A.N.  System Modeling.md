![[Pasted image 20261206005459.png|383]]

![[Pasted image 20261206014213.png|421]]

![[Pasted image 20261206230701-annotated.png]]
![[Pasted image 20261206232757.png|392]]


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