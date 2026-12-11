


![[Pasted image 20261212013658.png]]

![[Pasted image 20261212014040.png]]

![[Pasted image 20261212022255-annotated.png]]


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