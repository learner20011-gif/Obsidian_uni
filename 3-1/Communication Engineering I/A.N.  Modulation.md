


![[Pasted image 20261212013658-annotated.png]]

![[Pasted image 20261212014040.png]]

![[Pasted image 20261212022255-annotated.png|700]]


### 2. Communication System Basics (Pages 6–12)

- **Purpose & Block Diagram**
    
    - **Goal:** Transfer information from a source to a destination.
        
    - **Signal Flow:**
        
        1. **Information Source & Input Transducer (e.g., Mic):** Converts a physical message (like sound) into an electrical signal.
            
        2. **Transmitter (Tx):** Encodes and **modulates** the signal onto a high-frequency carrier.
            
        3. **Channel:** The physical medium where **noise** enters and degrades the Signal-to-Noise Ratio ($S/N$).
            
        4. **Receiver (Rx):** **Demodulates** and decodes the signal back to its original form.
            
        5. **Destination & Output Transducer (e.g., Loudspeaker):** Converts the electrical signal back into human-usable information.
            
        
    
- **Why Modulation is Necessary**
    
    - **Reduce Antenna Height:**
        
        - Practical antennas require a length around $\lambda/4$ or $\lambda/2$.
            
        - Wavelength formula: $\lambda = \frac{c}{f}$ (where speed of light $c = 3 \times 10^8\text{ m/s}$).
            
        - _Step-by-step math for a_ _$3\text{ kHz}$_ _speech signal:_
            
            $$\lambda = \frac{3 \times 10^8\text{ m/s}}{3 \times 10^3\text{ Hz}} = 10^5\text{ meters} = 100\text{ km}$$
            
        - Building a $100\text{ km}$ (or even $25\text{ km}$ quarter-wave) antenna is physically impossible. Shifting to a high carrier frequency drastically shrinks $\lambda$.
            
        
    - **Avoid Signal Mixing (Multiplexing):** Audio signals all sit in the $20\text{ Hz}$–$20\text{ kHz}$ range. Modulation assigns each station a unique carrier frequency band so they do not interfere.
        
    - **Long-Distance Transmission:** High-frequency waves radiate efficiently over long distances.
        
    
- **Carrier Signal & Modulation Types**
    
    - **Carrier Equation:** $v_c(t) = V_c \cos(\omega_c t + \varphi_c)$
        
    - **Amplitude Modulation (AM):** Message $m(t)$ controls carrier amplitude ($V_c$).
        
    - **Frequency Modulation (FM):** Message $m(t)$ controls carrier frequency ($\omega_c$).
        
    - **Phase Modulation (PM):** Message $m(t)$ controls carrier phase ($\varphi_c$).
        
    
- **Bandwidth Definition**
    
    - The difference between the upper and lower frequencies in a continuous frequency band ($f_{\text{upper}} - f_{\text{lower}}$), measured in Hertz ($\text{Hz}$).
        
    

### 3. Amplitude Modulation (AM) Fundamentals (Pages 13–21)

- **Core Characteristics**
    
    - All message information is carried in the varying outer shape (**envelope**) of the carrier.
        
    - Received signal quality increases linearly with received signal power.
        
    - Occupies less bandwidth than FM.
        
    
- **Time-Domain Equations**
    
    - **Carrier Signal:** $v_c(t) = V_c \sin(\omega_c t)$ (or $A_c \cos(2\pi f_c t)$)
        
    - **Modulating Message Signal:** $v_m(t) = V_m \sin(\omega_m t)$
        
    - **Modulation Index (****$m$** **or** **$k$****):** Ratio of message peak voltage to carrier peak voltage ($0 \le m \le 1$):
        
        $$m = \frac{V_m}{V_c} = \frac{A_m}{A_c}$$
        
    - **Modulated AM Wave Derivation:**
        
        1. Varying amplitude: $A = V_c + V_m \sin(\omega_m t) = V_c(1 + m \sin(\omega_m t))$
            
        2. Instantaneous AM voltage: $v = V_c(1 + m \sin(\omega_m t)) \sin(\omega_c t)$
            
        3. Expand brackets: $v = V_c \sin(\omega_c t) + m V_c \sin(\omega_m t)\sin(\omega_c t)$
            
        4. Apply trig identity $\sin x \sin y = \frac{1}{2}[\cos(x-y) - \cos(x+y)]$:
            
            $$v = \underbrace{V_c \sin(\omega_c t)}_{\text{Unmodulated Carrier}} + \underbrace{\frac{m V_c}{2}\cos(\omega_c - \omega_m)t}_{\text{Lower Sideband (LSB)}} - \underbrace{\frac{m V_c}{2}\cos(\omega_c + \omega_m)t}_{\text{Upper Sideband (USB)}}$$
            
        
    
- **Frequency Spectrum & Bandwidth**
    
    - **Three Frequency Components:**
        
        1. **Lower Sideband (LSB):** $f_c - f_m$ (Amplitude = $\frac{m V_c}{2}$)
            
        2. **Carrier:** $f_c$ (Amplitude = $V_c$)
            
        3. **Upper Sideband (USB):** $f_c + f_m$ (Amplitude = $\frac{m V_c}{2}$)
            
        
    - **Total AM Bandwidth:** $\text{BW} = (f_c + f_m) - (f_c - f_m) = 2f_m$.
        
    

### 4. AM Power & Antenna Current Formulas (Pages 22–25)

- **Power Breakdown**
    
    - **Carrier Power:** $P_c = \frac{V_{\text{rms}}^2}{R} = \frac{(V_c/\sqrt{2})^2}{R} = \frac{V_c^2}{2R}$
        
    - **Sideband Power (each):**
        
        $$P_{\text{LSB}} = P_{\text{USB}} = \frac{(m V_c / 2\sqrt{2})^2}{R} = \frac{m^2 V_c^2}{8R} = \frac{m^2}{4} P_c$$
        
    - **Total Transmitted Power (****$P_{\text{AM}}$** **or** **$P_t$****):**
        
        $$P_{\text{AM}} = P_c + P_{\text{LSB}} + P_{\text{USB}} = P_c + \frac{m^2}{4}P_c + \frac{m^2}{4}P_c = P_c\left(1 + \frac{m^2}{2}\right)$$
        
    
- **Antenna Current Relationship**
    
    - Since $P = I^2 R$, dividing total power by carrier power gives:
        
        $$\frac{P_{\text{AM}}}{P_c} = \frac{I_t^2 R}{I_c^2 R} = \left(\frac{I_t}{I_c}\right)^2 = 1 + \frac{m^2}{2}$$
        
    - Taking the square root gives the total modulated antenna current ($I_t$):
        
        $$I_t = I_c\sqrt{1 + \frac{m^2}{2}}$$
        
        .
        
    

### 5. Modulation Depth Conditions (Pages 28–33)

- **Levels of Modulation (****$k = \frac{A_m}{A_c}$****)**
    
    - **$k = 0$****:** No modulation (pure unmodulated carrier).
        
    - **$0 < k < 1$****:** **Undermodulation** (envelope never touches zero; clean recovery).
        
    - **$k = 1$****:** **100% Modulation** (ideal maximum; envelope touches zero cleanly without distortion; maximum sideband power).
        
    - **$k > 1$****:** **Overmodulation** (envelope crosses zero and reverses phase, causing severe signal distortion).
        
    
- **Measuring Modulation Depth from a Waveform**
    
    - Given peak-to-peak maximum ($2A_{\max} = 2A_c + 2A_m$) and peak-to-peak minimum ($2A_{\min} = 2A_c - 2A_m$):
        
        $$k = \frac{2A_{\max} - 2A_{\min}}{2A_{\max} + 2A_{\min}} = \frac{A_{\max} - A_{\min}}{A_{\max} + A_{\min}} = \frac{A_m}{A_c}$$
    ### 1. Real-World Baseband Signals

- **What "Baseband" Means**
    
    - Baseband is the original, unmodulated information signal (voice, music, video) sitting at its natural low frequencies ($0\text{ Hz}$ up to a maximum frequency $B\text{ Hz}$).
        
    
- **Multi-Frequency Band vs. Single Test Tone**
    
    - **Single Test Tone:** In early math, we pretend $m(t) = V_m\cos(\omega_m t)$ (one pure pitch) to keep equations simple.
        
    - **Real Voice/Audio:** Real speech is a continuous bundle of many frequencies happening at the same time—not a single spike.
        
    - **Speech Numbers:** Raw voice from a microphone peaks near $800\text{ Hz}$ and stretches up to $10\text{ kHz}$. Telephone systems pass this through a Band-Limiting Filter (BLF) to keep only **$300\text{ Hz} – 3400\text{ Hz}$**.
        
    
- **Why Slides Draw a Sloped Wedge/Trapezoid**
    
    - Instead of a flat rectangle, textbooks draw a sloped shape (low on the left at low frequencies, tall on the right at high frequencies) as a visual marker so you can instantly tell whether the frequency order stays upright or flips backward after modulation.
        
    

### 2. Phase Reversal

- **What It Is**
    
    - Phase reversal is a sudden **$180^\circ$** **flip** in the carrier wave's oscillation—where a wave heading upward suddenly flips upside-down and heads downward.
        
    
- **Step-by-Step Math Cause**
    
    1. Look at the modulated signal equation:
        
        $$v_s(t) = \big[V_{DC} + V_m\cos(\omega_m t)\big]\cos(\omega_c t)$$
        
    2. During the negative trough of the message wave, $\cos(\omega_m t) = -1$, so the amplitude bracket becomes:
        
        $$\text{Envelope} = V_{DC} - V_m$$
        
    3. **Normal AM (****$V_{DC} \ge V_m$****):** $V_{DC} - V_m \ge 0$. The bracket stays positive, so the carrier never flips.
        
    4. **Overmodulation (****$V_{DC} < V_m$****) or DSBSC (****$V_{DC} = 0$****):** $V_{DC} - V_m$ becomes **negative**.
        
    5. Multiplying the carrier by a negative sign shifts its phase by $180^\circ$:
        
        $$-\cos(\omega_c t) = \cos(\omega_c t + 180^\circ)$$
        
    
- **Why It Matters**
    
    - A simple diode envelope detector only traces the outer top peaks of the wave. When the envelope crosses zero and flips phase, the detector bounces the negative dip upward, causing severe audio distortion
    -

### 1. Baseband Message Signals & Test Signals (Pages 36–40)

- **AM Envelope Principle**
    
    - The message signal $m(t)$ is impressed directly onto the amplitude of a high-frequency carrier $v_c(t) = V_c \cos(\omega_c t)$, where $\omega_c = 2\pi f_c$ and $f_c = \frac{1}{T}$.
        
    - The outer outline (**envelope**) of the modulated DSBAM wave matches the exact shape of $m(t)$.
        
    
- **Real-World Baseband Signals**
    
    - **General Baseband Spectrum:** Represented visually as a sloped block from low frequencies up to a maximum bandwidth $B\text{ Hz}$ (this sloped shape helps track frequency orientation after modulation).
        
    - **Speech Signal Spectrum:** Natural voice from a microphone peaks around $\approx 800\text{ Hz}$ and extends up to $10\text{ kHz}$.
        
    - **Band-Limited Speech (Telephony):** Filtered by a Band-Limiting Filter (BLF) to **$300\text{ Hz} – 3400\text{ Hz}$** before transmission.
        
    
- **Single-Tone Test Signal**
    
    - For simple math and hardware testing, complex speech is replaced by a single cosine wave: $m(t) = V_m \cos(\omega_m t)$.
        
    

### 2. DSBAM Circuit Architecture & Math Derivation (Pages 41–48)

- **Hardware Block Diagram (Generating AM)**
    
    1. **Potentiometer (****$V_{DC}$****):** Provides an adjustable DC offset voltage between $0\text{ V}$ and $+V\text{ Volts}$.
        
    2. **Summing Amplifier (e.g., Op-Amp):** Adds the DC offset to the message signal to output $V_{DC} + m(t)$.
        
    3. **Analog Multiplier (e.g., MC 1495):** Multiplies $(V_{DC} + m(t))$ by the carrier $\cos(\omega_c t)$ to produce the modulated output $v_s(t)$.
        
    
- **Step-by-Step Time & Frequency Derivation**
    
    - **Step 1 — Output Equation:**
        
        $$v_s(t) = \big(V_{DC} + m(t)\big)\cos(\omega_c t) = V_{DC}\cos(\omega_c t) + m(t)\cos(\omega_c t)$$
        
    - **Step 2 — Substitute Test Signal** **$m(t) = V_m \cos(\omega_m t)$****:**
        
        $$v_s(t) = V_{DC}\cos(\omega_c t) + V_m \cos(\omega_m t)\cos(\omega_c t)$$
        
    - **Step 3 — Expand Using Trig Identity** **$\cos A \cos B = \frac{1}{2}[\cos(A+B) + \cos(A-B)]$****:**
        
        $$v_s(t) = \underbrace{V_{DC}\cos(\omega_c t)}_{\text{Carrier}} + \underbrace{\frac{V_m}{2}\cos\big((\omega_c + \omega_m)t\big)}_{\text{Upper Sideband (USB)}} + \underbrace{\frac{V_m}{2}\cos\big((\omega_c - \omega_m)t\big)}_{\text{Lower Sideband (LSB)}}$$
        
    
- **Resulting Frequency Spectrum Components**
    
    - **Carrier:** Frequency = $f_c$, Amplitude = $V_{DC}$
        
    - **Upper Sideband (USB):** Frequency = $f_c + f_m$, Amplitude = $\frac{V_m}{2}$
        
    - **Lower Sideband (LSB):** Frequency = $f_c - f_m$, Amplitude = $\frac{V_m}{2}$.
        
    

### 3. Modulation Depth ($m$) & Oscilloscope Formula (Pages 49–50)

- **Modulation Depth Definition**
    
    - Factor $V_{DC}$ out of the AM equation:
        
        $$v_s(t) = V_{DC}\left(1 + \frac{V_m}{V_{DC}}\cos(\omega_m t)\right)\cos(\omega_c t)$$
        
    - Modulation depth $m$ is the ratio of peak message voltage to DC carrier voltage:
        
        $$m = \frac{V_m}{V_{DC}}$$
        
    
- **Step-by-Step Oscilloscope Measurement Proof**
    
    - **Maximum peak-to-peak height:** $2E_{\max} = 2(V_{DC} + V_m) = 2V_{DC} + 2V_m$
        
    - **Minimum peak-to-peak height:** $2E_{\min} = 2(V_{DC} - V_m) = 2V_{DC} - 2V_m$
        
    - **Subtract numerator & add denominator:**
        
        $$m = \frac{2E_{\max} - 2E_{\min}}{2E_{\max} + 2E_{\min}} = \frac{(2V_{DC} + 2V_m) - (2V_{DC} - 2V_m)}{(2V_{DC} + 2V_m) + (2V_{DC} - 2V_m)}$$
        
    - **Simplify terms:**
        
        $$m = \frac{2V_{DC} + 2V_m - 2V_{DC} + 2V_m}{2V_{DC} + 2V_m + 2V_{DC} - 2V_m} = \frac{4V_m}{4V_{DC}} = \frac{V_m}{V_{DC}}$$
        
        .
        
    

### 4. The 3 Types of Double Sideband (DSB) Modulation (Pages 51–54)

- **How** **$V_{DC}$** **Controls Modulation Type (for a fixed** **$V_m$****)**
    
    1. **DSBAM (Double Sideband Amplitude Modulation — With Full Carrier):**
        
        - **Condition:** $V_{DC} \ge V_m \implies m \le 1$ (specifically $m < 1$ undermodulated, $m = 1$ 100% modulated).
            
        - **Behavior:** Carrier line at $f_c$ is large ($V_{DC} \ge V_m$); envelope never crosses zero (no phase reversal).
            
        
    2. **DSB Dim C (Double Sideband Diminished / Pilot Carrier):**
        
        - **Condition:** $0 < V_{DC} < V_m \implies 1 < m < \infty$ ($m > 1$).
            
        - **Behavior:** Carrier at $f_c$ is shrunk to a small "pilot" spike; envelope crosses zero and causes **phase reversal**.
            
        
    3. **DSBSC (Double Sideband Suppressed Carrier):**
        
        - **Condition:** $V_{DC} = 0 \implies m = \infty$.
            
        - **Behavior:** Carrier component at $f_c$ completely disappears ($0\text{ V}$); only the two sidebands ($\frac{V_m}{2}$ each) remain, with **phase reversal** every half-cycle.
            
        
    

### 5. DSBAM Bandwidth & Frequency Inversion (Pages 55–56)

- **Frequency Translation (Up-Conversion)**
    
    - Because AM is linear (superposition holds), modulating a baseband signal of bandwidth $0\text{ to }B\text{ Hz}$ shifts the entire spectrum up to center around $f_c$.
        
    
- **Sideband Orientation**
    
    - **Upper Sideband (USB):** Spans from $f_c$ to $f_c + B$. It is an exact **frequency-shifted replica** of $m(t)$.
        
    - **Lower Sideband (LSB):** Spans from $f_c - B$ to $f_c$. It is a **frequency-inverted (mirror-image) replica** of $m(t)$ (high baseband frequencies sit near $f_c - B$, and low baseband frequencies sit near $f_c$).
        
    
- **Total Bandwidth Formula**
    
    $$\text{Bandwidth} = (f_c + B) - (f_c - B) = \mathbf{2B\text{ Hz}}$$
    
    _(Twice the highest baseband frequency_ _$B$__)_.
    

### 6. Power Efficiency & "Useful" Power in DSBAM (Pages 57–60)

- **Normalized Average Power Breakdown (****$R = 1\ \Omega$****)**
    
    - Using $P = (V_{\text{rms}})^2 = \left(\frac{V_{\text{pk}}}{\sqrt{2}}\right)^2 = \frac{V_{\text{pk}}^2}{2}$ and $V_m = m V_{DC}$:
        
        - **Carrier Power (****$P_c$****):** $P_c = \frac{V_{DC}^2}{2}$
            
        - **USB Power (****$P_{\text{USB}}$****):** $P_{\text{USB}} = \left(\frac{V_m}{2\sqrt{2}}\right)^2 = \frac{V_m^2}{8} = \frac{m^2 V_{DC}^2}{8} = P_c \frac{m^2}{4}$
            
        - **LSB Power (****$P_{\text{LSB}}$****):** $P_{\text{LSB}} = \left(\frac{V_m}{2\sqrt{2}}\right)^2 = \frac{V_m^2}{8} = \frac{m^2 V_{DC}^2}{8} = P_c \frac{m^2}{4}$
            
        
    - **Total Power (****$P_T$****):**
        
        $$P_T = P_c + P_{\text{USB}} + P_{\text{LSB}} = P_c + P_c\frac{m^2}{4} + P_c\frac{m^2}{4} = P_c\left(1 + \frac{m^2}{2}\right)$$
        
    
- **Proportion of "Useful" Power Ratio**
    
    - Because the carrier carries zero information and both sidebands carry identical copies of the message, only **one sideband** (e.g., $P_{\text{USB}}$) is counted as unique "useful" power:
        
        $$\frac{P_{\text{USB}}}{P_T} = \frac{P_c \frac{m^2}{4}}{P_c\left(1 + \frac{m^2}{2}\right)} = \frac{\frac{m^2}{4}}{\frac{2 + m^2}{2}} = \frac{m^2}{4} \cdot \frac{2}{2 + m^2} = \frac{m^2}{4 + 2m^2}$$
        
    
- **Step-by-Step Efficiency Numbers**
    
    - **Case 1 — Practical Average Speech/Audio (****$m = 0.3$****):**
        
        $$\frac{P_{\text{USB}}}{P_T} = \frac{(0.3)^2}{4 + 2(0.3)^2} = \frac{0.09}{4 + 2(0.09)} = \frac{0.09}{4.18} \approx 0.0215 = \mathbf{2.15\%}$$
        
        _(Only_ **_$2.15\%$_** _is unique useful information;_ **_$\approx 95.7\%$_** _is wasted in the carrier!)_
        
    - **Case 2 — Maximum Possible DSBAM (****$m = 1$****):**
        
        $$\frac{P_{\text{USB}}}{P_T} = \frac{1^2}{4 + 2(1)^2} = \frac{1}{4 + 2} = \mathbf{\frac{1}{6}\ (\approx 16.67\%)}$$
        
        _(Even at 100% modulation, only_ **_$1/6$_** _of total power is useful, while_ **_$2/3$_** _stays in the carrier)_