![[Pasted image 20261229233415-annotated.png]]![[Pasted image 20261230001104-annotated.png]]

![[Pasted image 20261230011721-annotated.png]]





### 1. Voltage Induced in a Simple Rotating Loop

- **Core Idea:** Spinning a wire loop inside a uniform magnetic field ($\mathbf{B}$) generates a **sine wave** voltage[cite: 1].
    
- **Governing Formula:**
    
    - $e_{\text{ind}} = (\mathbf{v} \times \mathbf{B}) \cdot \mathbf{l}$
        
        - $\mathbf{v}$ = velocity of the wire
            
        - $\mathbf{B}$ = magnetic field
            
        - $\mathbf{l}$ = length of the wire segment[cite: 1]
            
- **Step-by-Step Segment Calculation:**
    
    - **Segment** **$ba$** **(side wire):**
        
        - Moves through $\mathbf{B}$ at angle $\theta_{ab}$:
            
        - $e_{ba} = vBl \sin \theta_{ab}$ (directed **into** the page)[cite: 1]
            
    - **Segments** **$cb$** **and** **$ad$** **(end wires):**
        
        - Parallel to the plane of rotation, so $(\mathbf{v} \times \mathbf{B})$ is perpendicular to $\mathbf{l}$ (dot product $= 0$):
            
        - $e_{cb} = 0$, $e_{ad} = 0$[cite: 1]
            
    - **Segment** **$dc$** **(opposite side wire):**
        
        - Moves through $\mathbf{B}$ at angle $\theta_{cd}$:
            
        - $e_{dc} = vBl \sin \theta_{cd}$ (directed **out of** the page)[cite: 1]
            
- **Total Induced Voltage:**
    
    1. Add all four segments in series: $$e_{\text{ind}} = e_{ba} + e_{cb} + e_{dc} + e_{ad}$$
        
    2. Plug in values: $$e_{\text{ind}} = vBl \sin \theta_{ab} + 0 + vBl \sin \theta_{cd} + 0$$
        
    3. Because the loop is symmetric, $\theta_{ab} = \theta_{cd} = \theta$: $$e_{\text{ind}} = 2vBl \sin \theta$$
        
    4. Substitute circular motion equations ($\theta = \omega t$ and $v = r\omega$): $$e_{\text{ind}} = 2(r\omega)Bl \sin(\omega t) = (2rl)B\omega \sin(\omega t)$$
        
    5. Replace loop area $A = \text{width} \times \text{length} = 2rl$: $$e_{\text{ind}} = AB\omega \sin(\omega t)$$
        
    6. Replace maximum flux $\phi_{\max} = AB$: $$\mathbf{e_{\text{ind}} = \phi_{\max} \omega \sin(\omega t)}$$[cite: 1]
        
- **What Determines Peak Voltage:**
    
    - 1. Magnetic flux inside the machine ($\phi_{\max}$)
            
    - 2. Speed of rotation ($\omega$)
            
    - 3. Construction constant (number of loops, etc.)[cite: 1]
            

---

### 2. Torque Induced in a Current-Carrying Loop

- **Core Idea:** Sending current ($i$) through a wire loop inside a magnetic field creates a twisting force (**torque**) that also varies like a **sine wave**[cite: 1].
    
- **Governing Formulas:**
    
    - Force on a wire: $\mathbf{F} = i(\mathbf{l} \times \mathbf{B})$
        
    - Torque: $\tau = (\text{force}) \times (\text{perpendicular distance}) = F(r \sin \theta) = rF \sin \theta$[cite: 1]
        
- **Step-by-Step Segment Calculation:**
    
    - **Segment** **$ab$****:**
        
        - $F = ilB$ (pointing **down**)
            
        - $\tau_{ab} = (ilB)(r \sin \theta_{ab}) = rilB \sin \theta_{ab}$ (**clockwise**)[cite: 1]
            
    - **Segment** **$bc$****:**
        
        - $F = ilB$ (**into** the page)
            
        - $\tau_{bc} = 0$ (force acts straight along the pivot line; no twist)[cite: 1]
            
    - **Segment** **$cd$****:**
        
        - $F = ilB$ (pointing **up**)
            
        - $\tau_{cd} = (ilB)(r \sin \theta_{cd}) = rilB \sin \theta_{cd}$ (**clockwise**)[cite: 1]
            
    - **Segment** **$da$****:**
        
        - $F = ilB$ (**out of** the page)
            
        - $\tau_{da} = 0$ (force acts straight along the pivot line; no twist)[cite: 1]
            
- **Total Induced Torque:**
    
    1. Add all four segments: $$\tau_{\text{ind}} = \tau_{ab} + \tau_{bc} + \tau_{cd} + \tau_{da} = rilB \sin \theta_{ab} + 0 + rilB \sin \theta_{cd} + 0$$
        
    2. Set $\theta_{ab} = \theta_{cd} = \theta$: $$\tau_{\text{ind}} = 2rilB \sin \theta$$
        
    3. Express current $i$ using the loop's own magnetic field formula: $$B_{\text{loop}} = \frac{\mu i}{G} \implies i = \frac{G}{\mu} B_{\text{loop}}$$
        
    4. Substitute $i$, area $A = 2rl$, and rename external stator field $B$ to $B_S$: $$\tau_{\text{ind}} = (2rl)\left(\frac{G}{\mu} B_{\text{loop}}\right) B_S \sin \theta = \frac{AG}{\mu} B_{\text{loop}} B_S \sin \theta$$
        
    5. Group the geometry/material constants into $k = \frac{AG}{\mu}$: $$\mathbf{\tau_{\text{ind}} = k B_{\text{loop}} B_S \sin \theta} \quad \text{or} \quad \mathbf{\boldsymbol{\tau}_{\text{ind}} = k \mathbf{B}_{\text{loop}} \times \mathbf{B}_S}$$[cite: 1]
        
- **What Determines Torque:**
    
    - 1. Rotor magnetic field strength ($B_{\text{loop}}$)
            
    - 2. External/stator magnetic field strength ($B_S$)
            
    - 3. Sine of the angle between the two fields ($\sin \theta$)
            
    - 4. Machine construction constant ($k$)[cite: 1]
            

---


### 1. Fundamental Setup

- **Core Principle:** Three **equal-magnitude currents** shifted by **$120^\circ$** **in time**, flowing through three **coils placed** **$120^\circ$** **apart in space**, add up to form a **single magnetic field** of **constant strength (****$1.5 B_M$****)** that spins smoothly[cite: 2].
    
- **Phase Currents:**
    
    - $i_{aa'}(t) = I_M \sin(\omega t)$
        
    - $i_{bb'}(t) = I_M \sin(\omega t - 120^\circ)$
        
    - $i_{cc'}(t) = I_M \sin(\omega t - 240^\circ)$[cite: 2]
        
- **Magnetic Flux Densities (****$\mathbf{B} = \mu \mathbf{H}$****):**
    
    - $\mathbf{B}_{aa'}(t) = B_M \sin(\omega t) \angle 0^\circ$
        
    - $\mathbf{B}_{bb'}(t) = B_M \sin(\omega t - 120^\circ) \angle 120^\circ$
        
    - $\mathbf{B}_{cc'}(t) = B_M \sin(\omega t - 240^\circ) \angle 240^\circ$[cite: 2]
        

---

### 2. Example 1: Snapshot at $\omega t = 0^\circ$

- **Step 1 — Find each coil's field:**
    
    - $\mathbf{B}_{aa'} = B_M \sin(0^\circ) \angle 0^\circ = 0$
        
    - $\mathbf{B}_{bb'} = B_M \sin(-120^\circ) \angle 120^\circ = -\frac{\sqrt{3}}{2} B_M \angle 120^\circ$
        
    - $\mathbf{B}_{cc'} = B_M \sin(-240^\circ) \angle 240^\circ = +\frac{\sqrt{3}}{2} B_M \angle 240^\circ$[cite: 2]
        
- **Step 2 — Convert angles to** **$\hat{x}$** **and** **$\hat{y}$** **components:**
    
    - $120^\circ$: $\cos 120^\circ = -\frac{1}{2}$, $\sin 120^\circ = +\frac{\sqrt{3}}{2}$
        
    - $240^\circ$: $\cos 240^\circ = -\frac{1}{2}$, $\sin 240^\circ = -\frac{\sqrt{3}}{2}$
        
- **Step 3 — Add vectors together:** $$\mathbf{B}_{\text{net}} = 0 + \left(\frac{\sqrt{3}}{2} B_M\right)\left[-\left(-\frac{1}{2}\hat{x} + \frac{\sqrt{3}}{2}\hat{y}\right) + \left(-\frac{1}{2}\hat{x} - \frac{\sqrt{3}}{2}\hat{y}\right)\right]$$ $$= \left(\frac{\sqrt{3}}{2} B_M\right)\left[\frac{1}{2}\hat{x} - \frac{\sqrt{3}}{2}\hat{y} - \frac{1}{2}\hat{x} - \frac{\sqrt{3}}{2}\hat{y}\right]$$ $$= \left(\frac{\sqrt{3}}{2} B_M\right)(-\sqrt{3}\hat{y}) = -\frac{3}{2} B_M \hat{y}$$
    
- **Result:** $\mathbf{\mathbf{B}_{\text{net}} = -1.5 B_M \hat{y} = 1.5 B_M \angle -90^\circ}$ (points straight down)[cite: 2].
    

---

### 3. Example 2: Snapshot at $\omega t = 90^\circ$

- **Step 1 — Find each coil's current and field:**
    
    - $i_{aa'} = I_M \sin(90^\circ) = I_M \implies \mathbf{B}_{aa'} = B_M \angle 0^\circ$
        
    - $i_{bb'} = I_M \sin(-30^\circ) = -0.5 I_M \implies \mathbf{B}_{bb'} = -0.5 B_M \angle 120^\circ$
        
    - $i_{cc'} = I_M \sin(-150^\circ) = -0.5 I_M \implies \mathbf{B}_{cc'} = -0.5 B_M \angle 240^\circ$[cite: 2]
        
- **Step 2 — Add vectors together** _(using the corrected blue box on the slide; the red box contains a copy-paste typo from the previous example)_: $$\mathbf{B}_{\text{net}} = B_M\left[\hat{x} - \frac{1}{2}(\cos 120^\circ \hat{x} + \sin 120^\circ \hat{y}) - \frac{1}{2}(\cos 240^\circ \hat{x} + \sin 240^\circ \hat{y})\right]$$ $$= B_M\left[\hat{x} - \frac{1}{2}\left(-\frac{1}{2}\hat{x} + \frac{\sqrt{3}}{2}\hat{y}\right) - \frac{1}{2}\left(-\frac{1}{2}\hat{x} - \frac{\sqrt{3}}{2}\hat{y}\right)\right]$$ $$= B_M\left(\hat{x} + \frac{1}{4}\hat{x} - \frac{\sqrt{3}}{4}\hat{y} + \frac{1}{4}\hat{x} + \frac{\sqrt{3}}{4}\hat{y}\right)$$ $$= B_M\left(\hat{x} + \frac{1}{2}\hat{x}\right) = \frac{3}{2} B_M \hat{x}$$
    
- **Result:** $\mathbf{\mathbf{B}_{\text{net}} = 1.5 B_M \angle 0^\circ}$ (same magnitude, rotated **$90^\circ$** **counterclockwise** to point right)[cite: 2].
    

---

### 4. General Proof (Valid for Any Time $t$)

- **Step 1 — Break each coil's field into** **$\hat{x}$** **and** **$\hat{y}$** **components:**
    
    - $\mathbf{B}_{aa'}(t) = B_M \sin(\omega t)\hat{x}$
        
    - $\mathbf{B}_{bb'}(t) = -0.5 B_M \sin(\omega t - 120^\circ)\hat{x} + \frac{\sqrt{3}}{2} B_M \sin(\omega t - 120^\circ)\hat{y}$
        
    - $\mathbf{B}_{cc'}(t) = -0.5 B_M \sin(\omega t - 240^\circ)\hat{x} - \frac{\sqrt{3}}{2} B_M \sin(\omega t - 240^\circ)\hat{y}$[cite: 2]
        
- **Step 2 — Expand the shifted sines using** **$\sin(A - B) = \sin A \cos B - \cos A \sin B$****:**
    
    - $\sin(\omega t - 120^\circ) = -\frac{1}{2}\sin(\omega t) - \frac{\sqrt{3}}{2}\cos(\omega t)$
        
    - $\sin(\omega t - 240^\circ) = -\frac{1}{2}\sin(\omega t) + \frac{\sqrt{3}}{2}\cos(\omega t)$
        
- **Step 3 — Combine all** **$\hat{x}$** **terms:** $$B_x = B_M \sin(\omega t) - \frac{1}{2} B_M\left(-\frac{1}{2}\sin\omega t - \frac{\sqrt{3}}{2}\cos\omega t\right) - \frac{1}{2} B_M\left(-\frac{1}{2}\sin\omega t + \frac{\sqrt{3}}{2}\cos\omega t\right)$$ $$= B_M\sin\omega t + \frac{1}{4}B_M\sin\omega t + \frac{\sqrt{3}}{4}B_M\cos\omega t + \frac{1}{4}B_M\sin\omega t - \frac{\sqrt{3}}{4}B_M\cos\omega t$$ $$= \left(1 + \frac{1}{4} + \frac{1}{4}\right) B_M \sin(\omega t) = 1.5 B_M \sin(\omega t)$$
    
- **Step 4 — Combine all** **$\hat{y}$** **terms:** $$B_y = \frac{\sqrt{3}}{2} B_M\left(-\frac{1}{2}\sin\omega t - \frac{\sqrt{3}}{2}\cos\omega t\right) - \frac{\sqrt{3}}{2} B_M\left(-\frac{1}{2}\sin\omega t + \frac{\sqrt{3}}{2}\cos\omega t\right)$$ $$= -\frac{\sqrt{3}}{4}B_M\sin\omega t - \frac{3}{4}B_M\cos\omega t + \frac{\sqrt{3}}{4}B_M\sin\omega t - \frac{3}{4}B_M\cos\omega t$$ $$= \left(-\frac{3}{4} - \frac{3}{4}\right) B_M \cos(\omega t) = -1.5 B_M \cos(\omega t)$$
    
- **Final Result:** $$\mathbf{\mathbf{B}_{\text{net}}(t) = (1.5 B_M \sin \omega t)\hat{x} - (1.5 B_M \cos \omega t)\hat{y}}$$
    
    - **Magnitude:** $\sqrt{(1.5 B_M)^2 (\sin^2 \omega t + \cos^2 \omega t)} = \mathbf{1.5 B_M}$ (always constant).
        
    - **Motion:** Rotates counterclockwise at constant angular speed $\omega$[cite: 2].