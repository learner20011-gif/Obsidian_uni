![[Pasted image 20261208193914.png|505]]

![[Pasted image 20261208222211.png]]



### 1. Internal Flux & Inductance ($0 \le x < r$)

* **Current Enclosed ($I_x$):** Inside a solid wire of radius $r$ carrying total current $I$, the current at distance $x$ from the center is proportional to the cross-sectional area ($\pi x^2$):

$$I_x = I \left( \frac{\pi x^2}{\pi r^2} \right) = I \frac{x^2}{r^2}$$

* **Magnetic Field Intensity ($H_{\text{int}}$) & Flux Density ($B_{\text{int}}$):** Using Ampere's Circuital Law ($\oint H \cdot dl = I_x$) around a circular path of circumference $2\pi x$:

$$H_{\text{int}} \cdot (2\pi x) = I \frac{x^2}{r^2} \implies H_{\text{int}} = \frac{I x}{2\pi r^2}$$

Multiply by permeability $\mu_0$ ($4\pi \times 10^{-7}\text{ H/m}$) to get flux density:

$$B_{\text{int}} = \mu_0 H_{\text{int}} = \frac{\mu_0 I x}{2\pi r^2}$$

*(Notice $B_{\text{int}} \propto x$: it increases linearly from $0$ at the center to a peak $B_{\max}$ at the surface $x = r$.)*

* **Differential Flux ($d\phi_{\text{int}}$) & Flux Linkage ($d\lambda_{\text{int}}$):** For a thin ring of thickness $dx$ and $1\text{ m}$ length, the flux is $d\phi_{\text{int}} = B_{\text{int}} \cdot (1 \cdot dx)$. Because this flux only links the fraction of current inside radius $x$ ($\frac{x^2}{r^2}$), the differential flux linkage is:

$$d\lambda_{\text{int}} = \left(\frac{x^2}{r^2}\right) d\phi_{\text{int}} = \left(\frac{x^2}{r^2}\right) \left(\frac{\mu_0 I x}{2\pi r^2}\right) dx = \frac{\mu_0 I x^3}{2\pi r^4} dx$$

* **Total Internal Flux Linkage ($\lambda_{\text{int}}$) & Inductance ($L_{\text{int}}$):** Integrate from the center ($x = 0$) to the surface ($x = r$):

$$\lambda_{\text{int}} = \int_0^r \frac{\mu_0 I x^3}{2\pi r^4} dx = \frac{\mu_0 I}{2\pi r^4} \left[ \frac{x^4}{4} \right]_0^r = \frac{\mu_0 I r^4}{8\pi r^4} = \frac{\mu_0 I}{8\pi}$$

Divide by $I$ and substitute $\mu_0 = 4\pi \times 10^{-7}$:

$$L_{\text{int}} = \frac{\lambda_{\text{int}}}{I} = \frac{\mu_0}{8\pi} = \frac{4\pi \times 10^{-7}}{8\pi} = \mathbf{0.5 \times 10^{-7}\text{ H/m}}$$

*(Note: Radius $r$ cancels out completely, meaning internal inductance is constant regardless of wire thickness.)*

---

### 2. External Flux & Inductance ($r \le x \le D$)

* **Magnetic Field Intensity ($H_{\text{ext}}$) & Flux Density ($B_{\text{ext}}$):** Outside the wire ($x > r$), the circular path encloses the entire current $I$:

$$H_{\text{ext}} \cdot (2\pi x) = I \implies H_{\text{ext}} = \frac{I}{2\pi x}$$

$$B_{\text{ext}} = \mu_0 H_{\text{ext}} = \frac{\mu_0 I}{2\pi x}$$

*(Notice $B_{\text{ext}} \propto \frac{1}{x}$: flux density drops hyperbolically as you move away from the wire.)*

* **Differential Flux Linkage ($d\lambda_{\text{ext}}$):** For a thin cylindrical shell of thickness $dx$ and $1\text{ m}$ length, the flux links $100\%$ of the wire's current $I$:

$$d\lambda_{\text{ext}} = d\phi_{\text{ext}} = B_{\text{ext}} \cdot (1 \cdot dx) = \frac{\mu_0 I}{2\pi x} dx$$


### 3. Combining Both: Total Inductance & GMR ($D_s$)

* **Adding Internal and External Inductance:**

$$L_{\text{total}} = L_{\text{int}} + L_{\text{ext}} = 0.5 \times 10^{-7} + 2 \times 10^{-7} \ln\left(\frac{D}{r}\right)$$

Factor out $10^{-7}$ (this gives the exact formula used in Example 9.3 from your first screenshot):

$$L_{\text{total}} = 10^{-7} \left[ 0.5 + 2 \ln\left(\frac{D}{r}\right) \right] \text{ H/m}$$

* **Deriving Geometric Mean Radius ($D_s$):** To combine the $0.5$ term into a single logarithm, factor out $2 \times 10^{-7}$ instead:

$$L_{\text{total}} = 2 \times 10^{-7} \left[ \frac{1}{4} + \ln\left(\frac{D}{r}\right) \right]$$

Rewrite $\frac{1}{4}$ as $\ln\left(e^{1/4}\right)$ and combine the logs ($\ln A + \ln B = \ln(AB)$):

$$L_{\text{total}} = 2 \times 10^{-7} \left[ \ln\left(e^{1/4}\right) + \ln\left(\frac{D}{r}\right) \right] = 2 \times 10^{-7} \ln\left( \frac{D}{r e^{-1/4}} \right)$$

Define $D_s = r e^{-1/4} \approx \mathbf{0.7788r}$ (the Geometric Mean Radius):

$$L_{\text{total}} = \mathbf{2 \times 10^{-7} \ln\left(\frac{D}{D_s}\right)\text{ H/m}}$$

*(This converts a solid wire with internal flux into an equivalent hollow, thin-walled tube of radius $D_s$ with zero internal flux, simplifying all three-phase line equations.)*

- **1. Skin Effect (Pages 2–4)**
    
    **Concept:** In AC, current tends to concentrate near the outer surface (skin) of a conductor rather than flowing uniformly across the whole cross-section (unlike DC).
        
    **Reasoning / Cause:** Varying AC creates changing magnetic flux inside the conductor. The inner core links with more flux than the outer surface, giving the core higher inductive reactance ($X_L$) and pushing current toward the surface.
        
    **Effects:** Increases effective resistance, creates non-uniform current density, and worsens at higher frequencies.
        
    **Factors:** Increases with higher frequency, larger wire diameter, higher magnetic permeability, and solid shapes (stranded wires reduce it).
        

- **2. Fundamentals of Line Inductance (Pages 5–9)**
    
    - **Induced EMF:** Changing current changes magnetic flux ($\varphi$), inducing an opposing EMF (Lenz's Law):
        

$$\vert{}e\vert{} = N \frac{d\varphi}{dt} = L \frac{di}{dt} \text{ Volts}$$

- **Self-Inductance ($L$):** Equating the two EMF formulas gives inductance as flux linkage ($\Phi = N\varphi$) per unit current:
    

$$L = N \frac{d\varphi}{di} = \frac{\Phi}{i} \text{ Henry}$$

- **Total Inductance ($L_t$):** Sum of internal and external inductance:
    

$$L_t = L_{in} + L_{ex}$$

- **3. Inductance Due to Internal Flux ($L_{in}$) (Pages 10–16)**
    
    - **Setup:** Consider a solid round conductor of radius $r$ carrying uniform current $I$ (current density $\sigma = \frac{I}{\pi r^2}$). Examine a thin cylindrical shell at distance $x$ from the center with thickness $dx$ and $1\text{ m}$ length.
        
    - **Step 1 — Enclosed Current ($I_x$):** Current inside radius $x$ is proportional to the enclosed area:
        

$$I_x = \sigma \cdot (\pi x^2) = \frac{I}{\pi r^2} \cdot \pi x^2 = \frac{x^2}{r^2} I$$

- **Step 2 — Magnetic Field Intensity ($H_x$) & Flux Density ($B_x$):** Using Ampere's Law around path length $2\pi x$:
    

$$H_x = \frac{I_x}{2\pi x} = \frac{xI}{2\pi r^2} \text{ AT/m} \implies B_x = \mu H_x = \frac{\mu I x}{2\pi r^2} \text{ Wb/m}^2$$

- **Step 3 — Elemental Flux ($d\varphi_x$):** Through elemental area ($dx \times 1\text{ m}$):
    

$$d\varphi_x = B_x \cdot dx = \frac{\mu I x}{2\pi r^2} dx \text{ Wb/m}$$

- **Step 4 — Elemental Flux Linkage ($d\lambda_x$):** This flux links only the fraction $\frac{x^2}{r^2}$ of the total current:
    

$$d\lambda_x = \frac{x^2}{r^2} d\varphi_x = \frac{\mu I x^3}{2\pi r^4} dx$$

- **Step 5 — Total Internal Flux Linkage ($\lambda_{in}$):** Integrate from the center ($x=0$) to the surface ($x=r$):
    

$$\lambda_{in} = \int_0^r \frac{\mu I x^3}{2\pi r^4} dx = \frac{\mu I}{2\pi r^4} \left[ \frac{x^4}{4} \right]_0^r = \frac{\mu I}{8\pi} \text{ Wb-T/m}$$

- **Step 6 — Internal Inductance ($L_{in}$):** Substitute $\mu = \mu_0 \mu_r = (4\pi \times 10^{-7})\mu_r$:
    

$$\lambda_{in} = \frac{4\pi \times 10^{-7} \mu_r I}{8\pi} = \frac{1}{2} \times 10^{-7} \mu_r I \implies L_{in} = \frac{\lambda_{in}}{I} = \frac{1}{2} \times 10^{-7} \mu_r \text{ H/m}$$

_(For non-magnetic conductors like copper/aluminum, $\mu_r = 1$, so $L_{in} = 0.5 \times 10^{-7}\text{ H/m}$)._

  

- **4. Inductance Due to External Flux ($L_{12}$) (Pages 17–21)**
    
    - **Setup:** Consider flux outside the conductor between two points at distances $D_1$ and $D_2$ from the center. Every external flux line encloses $100\%$ of the current $I$.
        
    - **Step 1 — Field & Flux in Shell ($dx$):**
        

$$H_x = \frac{I}{2\pi x} \implies B_x = \frac{\mu I}{2\pi x} \implies d\phi = \frac{\mu I}{2\pi x} dx \text{ Wb/m}$$

- **Step 2 — External Flux Linkage ($\lambda_{12}$):** Integrate from $D_1$ to $D_2$ (with $\mu_r = 1$):
    

$$\lambda_{12} = \int_{D_1}^{D_2} \frac{\mu_0 I}{2\pi x} dx = \frac{4\pi \times 10^{-7} I}{2\pi} \ln\frac{D_2}{D_1} = 2 \times 10^{-7} I \ln\frac{D_2}{D_1} \text{ Wb-T/m}$$

- **Step 3 — External Inductance ($L_{12}$):** Divide by $I$:
    

$$L_{12} = 2 \times 10^{-7} \ln\frac{D_2}{D_1} \text{ H/m}$$

- **5. Single-Phase Two-Wire Line Inductance (Pages 22–30)**
    
    - **Setup:** Two parallel conductors $A$ and $B$ of radius $r$, spaced distance $d$ apart, carrying equal and opposite currents ($I_A + I_B = 0 \implies I_B = -I_A$).
        
    - **Step 1 — Total Flux Linkage of Conductor A ($\Psi_A$):** Combine internal flux linkage of $A$, external flux linkage due to $I_A$ (from $r$ to $\infty$), and mutual flux linkage due to $I_B$ (from $d$ to $\infty$):
        

$$\Psi_A = \frac{\mu_0 I_A}{2\pi} \left[ \frac{1}{4} + \int_r^\infty \frac{dx}{x} \right] + \frac{\mu_0 I_B}{2\pi} \int_d^\infty \frac{dx}{x}$$

- **Step 2 — Evaluate Integrals & Cancel Infinity:**
    

$$\Psi_A = \frac{\mu_0}{2\pi} \left[ \frac{I_A}{4} + \ln(\infty)(I_A + I_B) - I_A \ln r - I_B \ln d \right]$$

Since $I_A + I_B = 0$, the $\ln(\infty)$ term vanishes, and substituting $-I_B = I_A$ gives:

  

$$\Psi_A = \frac{\mu_0 I_A}{2\pi} \left[ \frac{1}{4} + \ln\frac{d}{r} \right] \text{ Wb-T/m}$$

- **Step 3 — Inductance per Conductor ($L_A$) & Loop Inductance:**
    

$$L_A = \frac{\Psi_A}{I_A} = 10^{-7} \left( \frac{1}{2} + 2\ln\frac{d}{r} \right) \text{ H/m}$$

$$\text{Loop Inductance} = 2L_A = 10^{-7} \left( 1 + 4\ln\frac{d}{r} \right) \text{ H/m}$$

_(General form with relative permeability $\mu_r$: $\text{Loop Inductance} = 10^{-7}(\mu_r + 4\ln\frac{d}{r})\text{ H/m}$)._

  

- **Step 4 — Geometric Mean Radius ($r'$ or GMR) Simplification:** Rewrite $\frac{1}{4}$ as $\ln(e^{1/4})$ to combine internal and external terms:
    

$$L_A = 2 \times 10^{-7} \left( \ln e^{1/4} + \ln\frac{d}{r} \right) = 2 \times 10^{-7} \ln\frac{d}{r e^{-1/4}} = 2 \times 10^{-7} \ln\frac{d}{r'} \text{ H/m}$$

_Where $r' = r e^{-1/4} = 0.7788r$ is the fictitious radius (GMR) of a solid round wire with zero internal flux that gives the exact same total inductance._

### Flux Linkages of One Conductor in a Group
- **2. Flux Linkages of One Conductor in a Group**
    
    - **Setup & Current Condition**
        
        - Consider $n$ parallel conductors ($1, 2, 3, \dots, n$) carrying currents $I_1, I_2, I_3, \dots, I_n$.
            
        - Sum of all currents is zero: $I_1 + I_2 + I_3 + \dots + I_n = 0$.
            
        - Let $P$ be a remote point at distances $D_{1P}, D_{2P}, D_{3P}, \dots, D_{nP}$ from the conductors.
            
    - **Step-by-Step Derivation for Conductor 1**
        
        - **Flux linkage due to own current $I_1$ (up to point $P$):**
            
            - Includes internal flux ($\frac{I_1}{2}$) and external flux up to $D_{1P}$ ($2I_1 \ln\frac{D_{1P}}{r_1}$).
                
            - $\lambda_{1P1} = 10^{-7}\left(\frac{I_1}{2} + 2I_1 \ln\frac{D_{1P}}{r_1}\right) = 2 \times 10^{-7} I_1 \ln\frac{D_{1P}}{r_1'}\text{ Wb-turns/m}$ (where $r_1' = r_1 e^{-1/4}$).
                
        - **Flux linkage due to mutual currents ($I_2, I_3, \dots, I_n$) up to point $P$:**
            
            - $\lambda_{1P2} = 2 \times 10^{-7} I_2 \ln\frac{D_{2P}}{D_{12}}$
                
            - $\lambda_{1P3} = 2 \times 10^{-7} I_3 \ln\frac{D_{3P}}{D_{13}}$, and so on up to $n$.
                
        - **Total flux linkage up to point $P$ ($\lambda_{1P}$):**
            
            - Add all components together:
                

$$\lambda_{1P} = 2 \times 10^{-7} \left(I_1 \ln\frac{D_{1P}}{r_1'} + I_2 \ln\frac{D_{2P}}{D_{12}} + I_3 \ln\frac{D_{3P}}{D_{13}} + \dots + I_n \ln\frac{D_{nP}}{D_{1n}}\right)$$

- Expand logarithms using $\ln\left(\frac{A}{B}\right) = \ln(A) - \ln(B) = \ln\left(\frac{1}{B}\right) + \ln(A)$:
    

$$\lambda_{1P} = 2 \times 10^{-7} \left(I_1 \ln\frac{1}{r_1'} + I_2 \ln\frac{1}{D_{12}} + \dots + I_n \ln\frac{1}{D_{1n}} + I_1 \ln D_{1P} + I_2 \ln D_{2P} + \dots + I_n \ln D_{nP}\right)$$

- **Substitute $I_n = -(I_1 + I_2 + \dots + I_{n-1})$ into the $D_P$ terms:**
    
    - Group the $D_P$ terms: $I_1 \ln D_{1P} + I_2 \ln D_{2P} + \dots - (I_1 + I_2 + \dots + I_{n-1}) \ln D_{nP}$
        
    - Combine matching current terms: $I_1 \ln\frac{D_{1P}}{D_{nP}} + I_2 \ln\frac{D_{2P}}{D_{nP}} + \dots + I_{n-1} \ln\frac{D_{(n-1)P}}{D_{nP}}$
        
- **Move point $P$ infinitely far away ($P \to \infty$):**
    
    - As $P \to \infty$, all distances become nearly equal, so ratios $\frac{D_{1P}}{D_{nP}} \to 1$.
        
    - Since $\ln(1) = 0$, all $D_P$ ratio terms vanish.
        
- **Final Equation:**
    

$$\lambda_1 = 2 \times 10^{-7} \left(I_1 \ln\frac{1}{r_1'} + I_2 \ln\frac{1}{D_{12}} + I_3 \ln\frac{1}{D_{13}} + \dots + I_n \ln\frac{1}{D_{1n}}\right)\text{ Wb-turns/m}$$

- **3. Inductance of Composite Conductor Lines**
    
    - **Model Definition**
        
        - **Conductor X:** Composed of $n$ identical parallel filaments ($a, b, c, \dots, n$), each carrying current $\frac{I}{n}$.
            
        - **Conductor Y (Return):** Composed of $m$ identical parallel filaments ($a', b', c', \dots, m$), each carrying current $-\frac{I}{m}$.
            
    - **Step-by-Step Derivation for Conductor X**
        
        - **Flux linkage of filament $a$ ($\lambda_a$):**
            
            - Apply the conductor-in-a-group formula:
                

$$\lambda_a = 2 \times 10^{-7} \frac{I}{n} \left(\ln\frac{1}{r_a'} + \ln\frac{1}{D_{ab}} + \dots + \ln\frac{1}{D_{an}}\right) - 2 \times 10^{-7} \frac{I}{m} \left(\ln\frac{1}{D_{aa'}} + \ln\frac{1}{D_{ab'}} + \dots + \ln\frac{1}{D_{am}}\right)$$

- Combine logs using $\sum \ln(x) = \ln(\prod x)$ and $k \ln(x) = \ln(x^k)$:
    

$$\lambda_a = 2 \times 10^{-7} I \ln \frac{\sqrt[m]{D_{aa'} D_{ab'} D_{ac'} \dots D_{am}}}{\sqrt[n]{r_a' D_{ab} D_{ac} \dots D_{an}}}\text{ Wb-turns/m}$$

- **Inductance of filament $a$ ($L_a$):**
    
    - Divide flux linkage by filament current ($\frac{I}{n}$):
        

$$L_a = \frac{\lambda_a}{I/n} = 2n \times 10^{-7} \ln \frac{\sqrt[m]{D_{aa'} D_{ab'} \dots D_{am}}}{\sqrt[n]{r_a' D_{ab} \dots D_{an}}}\text{ H/m}$$

- **Average inductance of all $n$ filaments ($L_{av}$):**
    
    - $L_{av} = \frac{L_a + L_b + L_c + \dots + L_n}{n}$
        
- **Total inductance of Conductor X ($L_X$):**
    
    - Since $n$ filaments are in parallel, divide average inductance by $n$:
        

$$L_X = \frac{L_{av}}{n} = \frac{L_a + L_b + L_c + \dots + L_n}{n^2}$$

- Substitute $L_a, L_b, \dots, L_n$ (noting $r_a' = D_{aa}, r_b' = D_{bb}$):
    

$$L_X = 2 \times 10^{-7} \ln \frac{\sqrt[mn]{(D_{aa'} D_{ab'} \dots D_{am})(D_{ba'} D_{bb'} \dots D_{bm}) \dots (D_{na'} D_{nb'} \dots D_{nm})}}{\sqrt[n^2]{(D_{aa} D_{ab} \dots D_{an})(D_{ba} D_{bb} \dots D_{bn}) \dots (D_{na} D_{nb} \dots D_{nn})}}\text{ H/m}$$



### 1. Three-Phase Line: Symmetrical Spacing

- **Setup & Assumptions**
    
    - Three conductors ($a, b, c$) sit at the corners of an equilateral triangle with equal side distance $D$.
        
    - No neutral wire exists, and the system is balanced: $I_a + I_b + I_c = 0$.
        
- **Step-by-Step Derivation**
    
    - **Step 1:** Write the total flux linkage for conductor $a$ (where $D_s$ is the Geometric Mean Radius or self-GMD):
        

$$\lambda_a = 2 \times 10^{-7} \left( I_a \ln\frac{1}{D_s} + I_b \ln\frac{1}{D} + I_c \ln\frac{1}{D} \right) \text{ Wb-t/m}$$

- **Step 2:** Factor out $\ln\frac{1}{D}$ from the $I_b$ and $I_c$ terms:
    

$$\lambda_a = 2 \times 10^{-7} \left( I_a \ln\frac{1}{D_s} + (I_b + I_c) \ln\frac{1}{D} \right)$$

- **Step 3:** Substitute $I_b + I_c = -I_a$ (from the balanced condition):
    

$$\lambda_a = 2 \times 10^{-7} \left( I_a \ln\frac{1}{D_s} - I_a \ln\frac{1}{D} \right)$$

- **Step 4:** Apply the logarithm subtraction rule ($\ln A - \ln B = \ln\frac{A}{B}$):
    

$$\lambda_a = 2 \times 10^{-7} I_a \ln\left(\frac{1/D_s}{1/D}\right) = 2 \times 10^{-7} I_a \ln\frac{D}{D_s} \text{ Wb-t/m}$$

- **Step 5:** Divide by $I_a$ to get inductance per phase ($L_a = \frac{\lambda_a}{I_a}$):
    

$$L_a = 2 \times 10^{-7} \ln\frac{D}{D_s} \text{ H/m}$$




### 2. Transposition & Unsymmetrical Spacing

- **Concept & Purpose of Transposition**
    
    - **Problem:** When phase distances ($D_{12}, D_{23}, D_{31}$) are unequal, each phase has a different inductance, causing unequal voltage drops and an unbalanced circuit.
        
    - **Solution (Transposition):** Physically swapping conductor positions at regular intervals along the line so each conductor occupies every position ($1, 2, 3$) for one-third of the total length.
        
    - **Benefits:** Equalizes average inductance per phase, balances voltage drops, and stabilizes power transmission.
        
- **Step-by-Step Derivation**
    
    - **Step 1:** Write flux linkages of conductor $a$ in each of the three positions:
        
        - Position 1 ($a$ in 1, $b$ in 2, $c$ in 3): $\lambda_{a1} = 2 \times 10^{-7} \left( I_a \ln\frac{1}{D_s} + I_b \ln\frac{1}{D_{12}} + I_c \ln\frac{1}{D_{31}} \right)$
            
        - Position 2 ($a$ in 2, $b$ in 3, $c$ in 1): $\lambda_{a2} = 2 \times 10^{-7} \left( I_a \ln\frac{1}{D_s} + I_b \ln\frac{1}{D_{23}} + I_c \ln\frac{1}{D_{12}} \right)$
            
        - Position 3 ($a$ in 3, $b$ in 1, $c$ in 2): $\lambda_{a3} = 2 \times 10^{-7} \left( I_a \ln\frac{1}{D_s} + I_b \ln\frac{1}{D_{31}} + I_c \ln\frac{1}{D_{23}} \right)$
            
    - **Step 2:** Find the average flux linkage $\lambda_a = \frac{\lambda_{a1} + \lambda_{a2} + \lambda_{a3}}{3}$:
        

$$\lambda_a = \frac{2 \times 10^{-7}}{3} \left( 3 I_a \ln\frac{1}{D_s} + I_b \ln\frac{1}{D_{12}D_{23}D_{31}} + I_c \ln\frac{1}{D_{12}D_{23}D_{31}} \right)$$

- **Step 3:** Substitute $I_b + I_c = -I_a$:
    

$$\lambda_a = \frac{2 \times 10^{-7}}{3} \left( 3 I_a \ln\frac{1}{D_s} - I_a \ln\frac{1}{D_{12}D_{23}D_{31}} \right)$$

- **Step 4:** Bring the $\frac{1}{3}$ factor inside the second logarithm ($-\frac{1}{3}\ln\frac{1}{X} = \ln X^{1/3}$):
    

$$\lambda_a = 2 \times 10^{-7} I_a \ln\frac{\sqrt[3]{D_{12}D_{23}D_{31}}}{D_s} \text{ Wb-t/m}$$

- **Step 5:** Define Equivalent Equilateral Spacing ($D_{eq} = \sqrt[3]{D_{12}D_{23}D_{31}}$) and divide by $I_a$:
    

$$L_a = 2 \times 10^{-7} \ln\frac{D_{eq}}{D_s} \text{ H/m}$$

### 3. Bundled Conductors

- **Definition & Benefits**
    
    - **What it is:** Using two or more sub-conductors per phase spaced closely together, standard in Extra-High Voltage (EHV) lines above $230\text{ kV}$.
        
    - **Why use it:**
        
        - Reduces corona loss and radio interference.
            
        - Increases effective GMR ($D_s^b$), which decreases inductance and reactance.
            
        - Reduces surface voltage gradient (electric field stress).
            
        - Increases power transfer capability.
            
- **Bundle GMR ($D_s^b$) Formulas**
    
    - **2-strand bundle** (spacing $d$):
        

$$D_s^b = \sqrt[4]{(D_s \times d)^2} = \sqrt{D_s \times d}$$

- **3-strand bundle** (equilateral spacing $d$):
    

$$D_s^b = \sqrt[9]{(D_s \times d \times d)^3} = \sqrt[3]{D_s \times d^2}$$

- **4-strand bundle** (square spacing $d$, diagonal $\sqrt{2}d$):
    

$$D_s^b = \sqrt[16]{(D_s \times d \times d \times \sqrt{2}d)^4} = 1.09\sqrt[4]{D_s \times d^3}$$


### Composite Conductor vs. Bundled Conductor

- **Core Difference**
    
    - A **composite conductor** is made of multiple solid strands twisted or grouped _touching each other_ to form a single physical wire (such as a standard stranded ACSR cable).
        
    - A **bundled conductor** consists of two or more separate conductors (which themselves are usually composite/stranded) per phase, suspended _apart from each other_ by a fixed air gap ($d$, typically $30\text{–}50\text{ cm}$) using spacers.