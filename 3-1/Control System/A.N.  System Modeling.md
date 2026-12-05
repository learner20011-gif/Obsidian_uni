![[Pasted image 20261206005459.png|638]]

![[Pasted image 20261206014213.png|575]]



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