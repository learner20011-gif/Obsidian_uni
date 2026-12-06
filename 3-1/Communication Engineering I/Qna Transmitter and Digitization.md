# EEE 3117 — Transmitter and Digitization (QnA)

**Syllabus:** Elements of transmitter and their functions, Transmission technologies, Concept of wireless transmission with antennas, Transmit diversity schemes, Channel state information at the transmitter, transmission delay. Digitization: Sampling and its classification, Sampling theorem, Nyquist criterion, Aliasing effect and its elimination, Quantizing, Quantization noise, Non-uniform quantization, Signal to quantization error ratio, Encoding, Line coding formats, Sample and hold circuit, Quantizer and encoder circuits.

> **Questions:** [[Q Transmitter and Digitization]]

---

### **Transmitter Elements, Antennas, Transmit Diversity, CSI & Transmission Delay**

> [!abstract]- Core Concepts: Transmitter & Wireless Transmission
> - **Transmitter Elements:** Modulator $\to$ Up-converter/Mixer $\to$ Driver & Power Amplifier (PA) $\to$ Bandpass Filter $\to$ Transmitting Antenna.
> - **Transmit Diversity:** Uses multiple Tx antennas (e.g., Alamouti STBC) to combat multipath fading when Rx has limited antennas.
> - **CSI at Transmitter (CSIT):** Channel feedback enables adaptive modulation, power allocation (water-filling), and beamforming.
> - **Transmission Delay:** $T_{\text{tx}} = \frac{L_{\text{packet}}}{R_b}$ (time to push all bits onto the link).

_No questions found for this subtopic in the provided PYQ PDF._

---

### **Sampling Theorem, Nyquist Criterion, Aliasing & Sample-and-Hold**

> [!abstract]- Core Concepts: Sampling, Nyquist Criterion & Aliasing
> - **Sampling Theorem:** A band-limited signal with maximum frequency $f_m$ ($f_{\max}$) can be **exactly reconstructed** from its samples if $f_s \ge 2f_m$.
> - **Nyquist Rate:** Minimum sampling rate $f_N = 2f_m$ (Nyquist interval $T_N = \frac{1}{2f_m}$).
> - **Sampled Spectrum:** $X_s(f) = f_s \sum_{k=-\infty}^{\infty} X(f - k f_s)$ (periodic replicas of $X(f)$ spaced by $f_s$).
> - **Aliasing:** Spectral overlap when $f_s < 2f_m$; high frequencies fold into low frequencies, causing irreversible distortion.
>   - **Elimination:** (1) Pre-filter with an **anti-aliasing LPF** (cutoff $f_m$), and (2) sample at **$f_s > 2f_m$** (oversampling).

#### 1. **(p. 5, (b) — Topic-Wise PYQ, Series 21)** Demonstrate mathematically and graphically the significance of Nyquist rate in case of pulse communication system.
- **Mathematical Demonstration:**
  - Let $x(t)$ be band-limited to $|f| \le f_m$ with Fourier transform $X(f)$.
  - Ideal impulse sampling: $x_s(t) = x(t)\sum_{n=-\infty}^{\infty}\delta(t - nT_s)$.
  - Taking the Fourier transform (multiplication in time $\leftrightarrow$ convolution in frequency, where $\mathcal{F}\left\{\sum_{n=-\infty}^{\infty}\delta(t - nT_s)\right\} = f_s\sum_{k=-\infty}^{\infty}\delta(f - k f_s)$):
    $$X_s(f) = X(f) * \left[f_s\sum_{k=-\infty}^{\infty}\delta(f - k f_s)\right] = f_s \sum_{k=-\infty}^{\infty} X(f - k f_s)$$
  - The spectrum $X_s(f)$ consists of $X(f)$ repeated every $f_s$. For adjacent replicas ($k=0$ and $k=1$) not to overlap, we require:
    $$f_s - f_m \ge f_m \implies \mathbf{f_s \ge 2f_m}$$
  - The boundary **$f_s = 2f_m$** is the **Nyquist rate**. Passing $x_s(t)$ through an ideal LPF of cutoff $f_m$ recovers $X(f)$ exactly.
- **Graphical Demonstration:**
  ```
  1) f_s > 2f_m (No Aliasing - Guard band exists):
     /\        /\        /\
  --/--\------/--\------/--\--> f    (LPF cleanly isolates k=0)
  -fs  -fm   0   fm    fs

  2) f_s = 2f_m (Nyquist Rate - Replicas just touch):
     /\    /\    /\
  --/--\--/--\--/--\--> f
       -fm 0 fm

  3) f_s < 2f_m (Aliasing - Spectral overlap/distortion):
     /\  /\  /\
  --/--\/--\/--\--> f                (Irreversible distortion)
  ```

#### 2. **(p. 5, (c) [2nd] — Topic-Wise PYQ, Series 21)** Briefly explain aliasing effect in signal transmission and its elimination technique.
- **Aliasing Effect:** When a signal is sampled below the Nyquist rate ($f_s < 2f_m$), adjacent spectral replicas $X(f - kf_s)$ **overlap**. High-frequency components fold back into the baseband ($|f| < f_m$), masquerading as lower frequencies and causing **irreversible distortion**.
- **Elimination Techniques:**
  1. **Anti-Aliasing Filter:** Pass the analog signal through a sharp **low-pass filter** before sampling to strictly band-limit it to $f_m$.
  2. **Oversampling ($f_s > 2f_m$):** Sample noticeably above the Nyquist rate (e.g., $f_s = 2.2f_m$ to $2.5f_m$) to create a **guard band** so practical (non-ideal) reconstruction filters can isolate the baseband cleanly.

#### 3. **(p. 6, (d) — Topic-Wise PYQ, Series 17)** For the signal: $m(t) = 3\cos 500\times \pi + 4\sin 1000\times \pi$. Determine sampling frequency and the Nyquist sampling rate.
- *(Note: Interpreting $500\pi$ and $1000\pi$ as angular frequencies $500\pi t$ and $1000\pi t$):*
  - Component 1: $2\pi f_1 = 500\pi \implies f_1 = 250\text{ Hz}$.
  - Component 2: $2\pi f_2 = 1000\pi \implies f_2 = 500\text{ Hz}$.
  - Maximum frequency: $f_{\max} = \max(250, 500) = 500\text{ Hz}$.
- **Nyquist Sampling Rate:**
  $$f_N = 2f_{\max} = 2 \times 500 = \mathbf{1000\text{ Hz}} \text{ (samples/sec)}$$
- **Sampling Frequency:** Any $f_s \ge \mathbf{1000\text{ Hz}}$ (minimum required sampling frequency is $1000\text{ Hz}$).

#### 4. **(p. 12, Q.1. — CT-04, 20 Series, Sec A)** Mathematically and graphically demonstrate the significance of Nyquist rate in case of pulse modulation.
→ *Identical to Q.1 above — see answer to Q.1.*

#### 5. **(p. 13, Q.2. — CT-04, 20 Series, Sec B)** **[figure Involved]** The following figure shows the spectrum of a message signal with frequency $f_{max} = 1\text{ Hz}$. The signal is sampled at the rate of $f_s = 2.5 f_{max}$ and then passed through an ideal low pass filter with $|H(f) = 1|$ for $-f_{max} < f < f_{max}$. Draw the followings
   (i) Spectrum of the sampled signal
   (ii) Response of the low pass filter
   (iii) Spectrum of the signal at the output of the filter

   ![[attachments/fig_p13_q_2.png]]

- **Given:** $f_{\max} = 1\text{ Hz}$, $f_s = 2.5 f_{\max} = 2.5\text{ Hz}$.
- **(i) Spectrum of the Sampled Signal ($X_s(f)$):**
  - Replicas of the triangle (width $\pm 1\text{ Hz}$) appear centered at $0, \pm f_s, \pm 2f_s, \dots = 0, \pm 2.5\text{ Hz}, \pm 5\text{ Hz}, \dots$:
    - Baseband: $[-f_{\max}, +f_{\max}] = [-1, +1]\text{ Hz}$
    - First replicas: $[f_s - f_{\max}, f_s + f_{\max}] = [1.5, 3.5]\text{ Hz}$ and $[-3.5, -1.5]\text{ Hz}$ (a $1.5 - 1 = 0.5\text{ Hz}$ guard band exists, so **no aliasing**).
  ```
     X_s(f)
       /\          /\          /\
  ----/--\--------/--\--------/--\----> f (Hz)
   -3.5 -1.5   -1  0  1    1.5   3.5
  ```
- **(ii) Response of the Ideal Low-Pass Filter ($|H(f)|$):**
  - Rectangular box of height $1$ from $f = -1\text{ Hz}$ to $+1\text{ Hz}$.
  ```
     |H(f)|
     1 +-------+
       |       |
  -----+-------+-----> f (Hz)
      -1   0   1
  ```
- **(iii) Spectrum at the Output of the Filter ($Y(f) = X_s(f)H(f)$):**
  - Only the baseband triangle $[-1, +1]\text{ Hz}$ passes through; all higher replicas are completely removed, **perfectly recovering $X(f)$**.
  ```
     Y(f)
           /\
  --------/--\--------> f (Hz)
         -1 0 1
  ```

#### 6. **(p. 15, Q.8 (b) — Odd Semester Exam 2023 (20 Series))** Demonstrate mathematically and graphically the significance of the Nyquist rate in the case of the pulse communication system.
*(Exact duplicate also on: p. 5, (b) (Topic-Wise PYQ, Series 20))*
→ *Exact duplicate of Q.1 above — see answer to Q.1.*

---

### **Quantization, Quantization Noise, Non-Uniform Quantization & SQNR**

> [!abstract]- Core Concepts: Quantization, Companding & SQNR
> - **Uniform Quantizer:** $L = 2^n$ levels, step size $\Delta = \frac{V_{\max} - V_{\min}}{L} = \frac{2m_p}{L}$.
> - **Quantization Error:** $e_q \in [-\Delta/2, +\Delta/2]$; mean-square quantization noise power $N_q = \frac{\Delta^2}{12}$.
> - **SQNR of Uniform PCM:**
>   - Sinusoidal signal: $\text{SQNR}_{\text{dB}} = 1.76 + 6.02n \approx (\alpha + 6n)\text{ dB}$.
>   - General signal with crest factor: $\text{SQNR}_{\text{dB}} = \alpha + 6.02n\text{ dB}$ (each extra bit adds $\approx 6\text{ dB}$).
> - **Non-Uniform Quantization (Companding):** Compressor ($\mu$-law or $A$-law) + Uniform Quantizer + Expander; keeps SNR nearly constant across weak and strong talkers.
> - **DPCM:** Quantizes the prediction error $e[n] = x[n] - \hat{x}[n]$ (smaller variance $\sigma_e^2 \ll \sigma_x^2$), yielding higher SNR than PCM for the same bit rate.

#### 7. **(p. 5, Q.7(a) — Topic-Wise PYQ, Series 21)** **[figure Involved]** Suppose you are utilizing the illustrated system of the following figure to transform an analog signal into digital one. The maximum and minimum value of the analog signal is $20$ and $0$, respectively. The sampled signal is $x(n) = \{3.7, 5.6, 8.3, 11.5, 14.2, 17.4\}$. Assume mid-rise type quantizer and draw the characteristics curve and output waveform of the quantizer for this particular operation. Also mention the quantized value, quantization error, and the output data of the encoder.

   ![[attachments/fig_p05_q_7_a.png]]

- **From Figure & Given:** Range $[0, 20]$, Encoder $= 2\text{ bits} \implies L = 2^2 = 4$ levels, Step size $\Delta = \frac{V_{\max} - V_{\min}}{L} = \frac{20 - 0}{4} = 5$.
- **Mid-Rise Quantizer Levels** (midpoint of each interval $[k\Delta, (k+1)\Delta)$ is $k\Delta + \Delta/2$):
  - $[0, 5) \to 2.5$ (`00`), $[5, 10) \to 7.5$ (`01`), $[10, 15) \to 12.5$ (`10`), $[15, 20] \to 17.5$ (`11`).
- **Quantization & Encoding Table:**
  | Sample $n$ | Input $x(n)$ | Quantized $\hat{x}(n)$ | Error $e_q = \hat{x}(n) - x(n)$ | Encoder Output |
  | :---: | :---: | :---: | :---: | :---: |
  | $1$ | $3.7$ | $2.5$ | $-1.2$ | `00` |
  | $2$ | $5.6$ | $7.5$ | $+1.9$ | `01` |
  | $3$ | $8.3$ | $7.5$ | $-0.8$ | `01` |
  | $4$ | $11.5$ | $12.5$ | $+1.0$ | `10` |
  | $5$ | $14.2$ | $12.5$ | $-1.7$ | `10` |
  | $6$ | $17.4$ | $17.5$ | $+0.1$ | `11` |
- **Final Encoder Output Bitstream:** `00 01 01 10 10 11` (`000101101011`).
- **Mid-Rise Characteristic Curve & Output Staircase:**
  ```
  Quantizer Characteristic:             Output Waveform x_hat(n):
  x_hat                                 x_hat
  17.5 |            +---                17.5 |                   +---
  12.5 |        +---+                   12.5 |           +---+---+
   7.5 |    +---+                        7.5 |   +---+---+
   2.5 +----+                            2.5 +---+
       +----+---+---+---+--> x               +---+---+---+---+---+---> n
       0    5  10  15  20                    1   2   3   4   5   6
  ```

#### 8. **(p. 5, (c) — Topic-Wise PYQ, Series 21)** Briefly explain the relation between quantization level, step size and quantization error.
- **Step Size ($\Delta$) vs. Quantization Levels ($L$):** For a peak-to-peak signal range $V_{pp} = V_{\max} - V_{\min}$:
  $$\Delta = \frac{V_{pp}}{L} \implies \Delta \propto \frac{1}{L}$$
- **Quantization Error ($e_q$) vs. Step Size ($\Delta$):** Maximum quantization error is $|e_q|_{\max} = \frac{\Delta}{2}$, and mean-square quantization noise power is $N_q = \frac{\Delta^2}{12}$.
- **Combined Relation:** Increasing the number of levels $L$ (more bits $n$) **decreases** the step size $\Delta$, which **reduces** the quantization error and increases SQNR.

#### 9. **(p. 5, Q.4 (a) — Topic-Wise PYQ, Series 18)** Determine the signal to quantization noise ratio of PCM system.
- Let the input be a full-scale sinusoid $m(t) = A_m\cos(\omega_m t)$ with peak-to-peak range $2A_m$, quantized into $L = 2^n$ levels with step size $\Delta = \frac{2A_m}{L}$.
- **Signal Power:** $S = \frac{A_m^2}{2}$.
- **Quantization Noise Power** (uniform error in $[-\Delta/2, +\Delta/2]$ with PDF $f_e(e) = \frac{1}{\Delta}$):
  $$N_q = \frac{1}{\Delta}\int_{-\Delta/2}^{\Delta/2} e^2\,de = \frac{1}{\Delta}\left[\frac{e^3}{3}\right]_{-\Delta/2}^{\Delta/2} = \frac{1}{3\Delta}\left(\frac{\Delta^3}{8} - \left(-\frac{\Delta^3}{8}\right)\right) = \frac{1}{3\Delta}\cdot\frac{2\Delta^3}{8} = \frac{\Delta^2}{12} = \frac{(2A_m/L)^2}{12} = \frac{A_m^2}{3L^2}$$
- **SQNR:**
  $$\text{SQNR} = \frac{S}{N_q} = \frac{A_m^2 / 2}{A_m^2 / (3L^2)} = \frac{3}{2}L^2 = \frac{3}{2}2^{2n}$$
- **In dB:**
  $$\text{SQNR}_{\text{dB}} = 10\log_{10}\left(\frac{3}{2}2^{2n}\right) = 10\log_{10}(1.5) + 10\log_{10}(2^{2n}) = 10(0.1761) + 20n(0.3010) = \mathbf{1.76 + 6.02n\text{ dB}}$$

#### 10. **(p. 5, (b) — Topic-Wise PYQ, Series 18)** With necessary diagrams, explain a technique for achieving non-uniform quantization using a uniform quantizer.
- **Companding (Compressor + Uniform Quantizer + Expander):**
  ```
  [Analog In] -> [Compressor (mu/A-law)] -> [Uniform Quantizer] -> [Channel] -> [Expander] -> [Analog Out]
  ```
- **How it works:**
  1. **Compressor (Tx):** Passes the signal through a nonlinear logarithmic curve ($\mu$-law or $A$-law) that **amplifies weak (low-amplitude) signals** and **compresses strong signals**.
  2. **Uniform Quantizer:** Quantizes the compressed signal with equal step sizes $\Delta$ (effectively giving smaller steps to weak signals and larger steps to strong signals).
  3. **Expander (Rx):** Applies the inverse nonlinear characteristic to restore the original dynamic range.

#### 11. **(p. 6, (b) — Topic-Wise PYQ, Series 18)** Show the DPCM system achieves higher SNR compared to PCM system.
- In **PCM**, the signal $x(n)$ itself (with variance $\sigma_x^2$) is quantized, giving $\text{SNR}_{\text{PCM}} = \frac{\sigma_x^2}{N_q}$.
- In **DPCM**, the transmitter predicts $\hat{x}(n)$ from past samples and quantizes only the **prediction error** $e(n) = x(n) - \hat{x}(n)$ (with variance $\sigma_e^2 \ll \sigma_x^2$ due to high sample-to-sample correlation).
- For the same number of bits $n$, the quantizer step size $\Delta_{\text{DPCM}}$ scales with $\sigma_e$ instead of $\sigma_x$, so quantization noise is reduced by the **prediction gain** $G_p = \frac{\sigma_x^2}{\sigma_e^2} > 1$:
  $$\text{SNR}_{\text{DPCM}} = \frac{\sigma_x^2}{N_{q,\text{DPCM}}} = G_p \cdot \text{SNR}_{\text{PCM}} \implies \text{SNR}_{\text{DPCM}} > \text{SNR}_{\text{PCM}}$$

#### 12. **(p. 6, Q.8. (a) — Topic-Wise PYQ, Series 17)** Show that the SNR of a PCM system in $(\alpha + 6n)\text{ dB}$, where the symbols have their usual meaning.
- For a general message signal with RMS value $\sigma_m$ and peak amplitude $m_p$ (crest factor $k_c = m_p/\sigma_m$), step size is $\Delta = \frac{2m_p}{2^n}$.
- Signal power $S = \sigma_m^2$, and quantization noise power:
  $$N_q = \frac{\Delta^2}{12} = \frac{(2m_p / 2^n)^2}{12} = \frac{4m_p^2}{12 \cdot 2^{2n}} = \frac{m_p^2}{3 \cdot 2^{2n}}$$
- **SQNR:**
  $$\text{SNR} = \frac{\sigma_m^2}{m_p^2 / (3 \cdot 2^{2n})} = \frac{3\sigma_m^2}{m_p^2}2^{2n} = \frac{3}{k_c^2} 2^{2n}$$
- **In dB:**
  $$\text{SNR}_{\text{dB}} = 10\log_{10}\left(\frac{3}{k_c^2}\right) + 20n\log_{10}(2) = 10\log_{10}\left(\frac{3}{k_c^2}\right) + 20n(0.3010) \approx \mathbf{(\alpha + 6n)\text{ dB}}$$
  where $\alpha = 10\log_{10}(3/k_c^2)$ depends on the signal statistics (e.g., $\alpha = 1.76\text{ dB}$ for a sinusoid) and $n$ is the number of bits per sample.

#### 13. **(p. 6, (c) [Q.8] — Topic-Wise PYQ, Series 17)** Show the DPCM system achieve higher SNR compare to PCM system.
→ *Exact duplicate of Q.11 above — see answer to Q.11.*

#### 14. **(p. 8, Q.2 — CT-02, Sec A (Selim Sir))** A signal $m(t)$ of $\text{BW} = 4\text{ kHz}$ is transmitted using binary companded PCM with $\mu = 100$. Compare the case of $L = 64$ with two case $L = 256$ from the point of view of transmission BW and output SNR.
- **Given:** $B = 4\text{ kHz}$, $\mu = 100$ ($\ln(1+\mu) = \ln(101) \approx 4.615$). Sampling rate $f_s = 2B = 8\text{ kHz}$, bit rate $R_b = n f_s = 2nB$, so minimum Nyquist bandwidth $BW = \frac{R_b}{2} = nB$.
- **Case 1 ($L = 64 \implies n_1 = \log_2 64 = 6\text{ bits}$):**
  - Transmission BW: $BW_1 = n_1 B = 6 \times 4\text{ kHz} = \mathbf{24\text{ kHz}}$.
  - Output SNR: $\text{SNR}_1 = \frac{3L^2}{[\ln(1+\mu)]^2} = \frac{3(64)^2}{(4.615)^2} = \frac{12288}{21.298} \approx 576.9 \implies 10\log_{10}(576.9) = \mathbf{27.61\text{ dB}}$.
- **Case 2 ($L = 256 \implies n_2 = \log_2 256 = 8\text{ bits}$):**
  - Transmission BW: $BW_2 = n_2 B = 8 \times 4\text{ kHz} = \mathbf{32\text{ kHz}}$.
  - Output SNR: $\text{SNR}_2 = \frac{3(256)^2}{(4.615)^2} = \frac{196608}{21.298} \approx 9231.2 \implies 10\log_{10}(9231.2) = \mathbf{39.65\text{ dB}}$.
- **Comparison:** Increasing $L$ from $64$ to $256$ increases required bandwidth by $33.3\%$ ($24 \to 32\text{ kHz}$) while improving output SNR by **$12.04\text{ dB}$**.

#### 15. **(p. 9, Question 2 — CT-02, Sec B (Selim Sir))** Show that the noise error that is SNR in digital signal $\alpha + Cn\text{ dB}$
→ *Very similar to Q.12 above — see derivation in Q.12 (where $C = 20\log_{10} 2 \approx 6.02 \approx 6$).*

#### 16. **(p. 12, Q.2. — CT-04, 20 Series, Sec A)** Draw the characteristics curve of a mid-rise type uniform quantizer and briefly explain the operation of it with numerical examples.
- **Characteristic Curve:** A staircase where the origin $(0,0)$ lies on a **vertical riser** (no zero output level):
  ```
  x_hat
   3Δ/2 |            +----+
    Δ/2 |       +----+
        +-------+----+----+---> x
   -Δ/2 |  +----+
  -3Δ/2 +--+
       -2Δ -Δ   0    Δ   2Δ
  ```
- **Operation:** Input range is divided into equal intervals of width $\Delta$. Any input $x$ falling in $[k\Delta, (k+1)\Delta)$ is mapped to the midpoint $(k + 0.5)\Delta$.
- **Numerical Example ($\Delta = 2\text{ V}$):**
  - Interval $[0, 2) \to +1\text{ V}$; $[-2, 0) \to -1\text{ V}$; $[2, 4) \to +3\text{ V}$.
  - If $x = 1.4\text{ V}$, output $\hat{x} = +1\text{ V}$ (error $e_q = -0.4\text{ V}$). If $x = -0.7\text{ V}$, output $\hat{x} = -1\text{ V}$.

#### 17. **(p. 15, Q.8 (a) — Odd Semester Exam 2023 (20 Series))** In case of PCM, SNR varies from talker to talker and remains low most of the time when uniform quantization is employed. Analyze a procedure to overcome this problem associated with PCM.
*(Exact duplicate also on: p. 5, Q.8 (a) (Topic-Wise PYQ, Series 20))*
- **Problem:** In uniform quantization, $\Delta$ is fixed. Weak talkers (small signal amplitude) experience the same noise power $\Delta^2/12$ as loud talkers, resulting in poor SNR.
- **Solution (Companding / Non-Uniform Quantization):** → *See Q.10 above ($\mu$-law / $A$-law companding).* By using smaller quantization steps near zero and larger steps at high amplitudes, SNR remains nearly constant across a wide dynamic range of talker volumes.

---

### **Encoding, PCM & Line Coding Formats**

> [!abstract]- Core Concepts: PCM & Line Coding
> - **PCM Bit Rate & BW:** $R_b = n f_s$, minimum Nyquist BW $BW_{\min} = \frac{R_b}{2} = \frac{n f_s}{2}$.
> - **Delta Modulation (DM):** 1-bit DPCM; tracks $m(t)$ with fixed step $\pm\Delta$. Suffers from **slope overload** (if $\Delta f_s < |dm/dt|_{\max}$) and **granular noise**.
> - **Line Coding Formats:**
>   - **Unipolar NRZ / RZ:** `1` $\to +V$, `0` $\to 0$ (RZ returns to $0$ at mid-bit).
>   - **Polar NRZ / RZ:** `1` $\to +V$, `0` $\to -V$.
>   - **Bipolar (AMI):** `0` $\to 0$, `1` $\to$ alternates $+V, -V, +V, \dots$ (zero DC, error detection).
>   - **Split-Phase (Manchester):** `1` $\to$ high-to-low transition (`+V` then `-V`), `0` $\to$ low-to-high (`-V` then `+V`) (self-clocking, zero DC). *(Note: IEEE 802.3 uses opposite convention; either is valid if stated.)*

#### 18. **(p. 6, (c) — Topic-Wise PYQ, Series 18)** A TV signal (video and audio) has a bandwidth of $4.5\text{ MHz}$. The signal is sampled, quantized and binary coded to obtain a PCM signal. (i) determine the sampling rate if the signal is to be sampled at a rate $20\%$ above the Nyquist rate, (ii) if the samples are quantized into $1024$ levels, determine the number of binary pulses required to encode each sample.
- **Given:** $f_m = 4.5\text{ MHz}$, $L = 1024$.
- **(i) Sampling Rate ($20\%$ above Nyquist rate):**
  $$f_N = 2f_m = 2 \times 4.5\text{ MHz} = 9\text{ MHz}$$
  $$f_s = 1.20 \times 9\text{ MHz} = \mathbf{10.8\text{ MHz}} \text{ (samples/sec)}$$
- **(ii) Binary Pulses (bits) per Sample:**
  $$L = 2^n \implies 1024 = 2^n \implies n = \log_2(1024) = \mathbf{10\text{ bits/sample}}$$

#### 19. **(p. 6, Q.5 (a) — Topic-Wise PYQ, Series 18)** Discuss the operating principle of Delta modulation.
- **Principle:** Delta Modulation (DM) is a **1-bit DPCM** system that transmits only $1$ bit per sample indicating whether the analog signal $m(t)$ has increased or decreased relative to a staircase approximation $\hat{m}(t)$.
- **Operation:**
  1. **Comparator:** Computes error $e(nT_s) = m(nT_s) - \hat{m}(nT_s)$.
  2. **1-Bit Quantizer:** Outputs `1` ($+\Delta$) if $e \ge 0$, or `0` ($-\Delta$) if $e < 0$.
  3. **Accumulator (Integrator):** Updates $\hat{m}(nT_s) = \hat{m}((n-1)T_s) \pm \Delta$.
  4. **Demodulator:** Simply an accumulator/integrator followed by an LPF.
- **Limitations:** **Slope overload distortion** (when signal slope exceeds $\Delta f_s$) and **granular noise** (when signal is flat and $\hat{m}$ hunts by $\pm\Delta$).

#### 20. **(p. 6, (c) — Topic-Wise PYQ, Series 17)** Describe in detail the PCM technique with focus on its sampling rate, and signal to quantization noise ratio.
- **PCM Process:** Converts an analog signal into a binary digital stream via three steps:
  1. **Sampling:** Samples $m(t)$ at $f_s \ge 2f_m$ (Nyquist rate) to avoid aliasing.
  2. **Quantization:** Rounds each sample to one of $L = 2^n$ discrete levels (step size $\Delta = 2m_p/L$), introducing quantization noise $N_q = \Delta^2/12$.
  3. **Encoding:** Converts each quantized level into an $n$-bit binary codeword (bit rate $R_b = n f_s$).
- **SQNR:** → *See Q.9 / Q.12 above ($\text{SQNR}_{\text{dB}} = 1.76 + 6.02n\text{ dB}$ for a sinusoid).*

#### 21. **(p. 6, (b) — Topic-Wise PYQ, Series 17)** A signal $m(t)$ band limited to $3\text{ kHz}$ is sampled at a rate $30\%$ higher than the Nyquist rate. The maximum acceptable error in the sample amplitude is $0.8\%$ of the peak amplitude $m_p$. The quantized samples are binary coded. Find the minimum bandwidth of a channel.
- **Given:** $f_m = 3\text{ kHz}$, $e_{\max} = 0.008\,m_p$.
- **Step 1 (Sampling rate):**
  $$f_s = 1.30 \times (2f_m) = 1.30 \times 6\text{ kHz} = 7.8\text{ kHz}$$
- **Step 2 (Bits per sample $n$):** Since $\Delta = \frac{2m_p}{L}$:
  $$e_{\max} = \frac{\Delta}{2} = \frac{2m_p / L}{2} = \frac{m_p}{L} \le 0.008\,m_p \implies L \ge \frac{1}{0.008} = 125$$
  Choosing the next power of $2$: $L = 128 = 2^7 \implies n = \log_2(128) = 7\text{ bits/sample}$.
- **Step 3 (Minimum Channel Bandwidth):**
  $$R_b = n f_s = 7 \times 7.8\text{ kHz} = 54.6\text{ kbps}$$
  For baseband binary transmission, minimum Nyquist bandwidth is $BW_{\min} = \frac{R_b}{2}$:
  $$BW_{\min} = \frac{54.6\text{ kHz}}{2} = \mathbf{27.3\text{ kHz}}$$

#### 22. **(p. 6, (b) [Digital] — Topic-Wise PYQ, Series 21)** Implement the following line coding technique to convert the digital data $01100101$ into digital signal and graphically demonstrate the output signals (i) polar RZ, (ii) bipolar NRZ.
- **Data:** `0 1 1 0 0 1 0 1`
- **(i) Polar RZ** (`1` $\to +V$ for half-bit then $0$; `0` $\to -V$ for half-bit then $0$):
  ```
  +V |     +--+  +--+           +--+        +--+
   0 +--+--+  +--+  +--+--+--+--+  +--+--+--+  +-->
  -V |  +--+        +--+  +--+        +--+
       0    1    1    0    0    1    0    1
  ```
- **(ii) Bipolar NRZ / AMI** (`0` $\to 0$; `1` $\to$ alternates $+V, -V, +V, -V$ for full bit):
  ```
  +V |     +----+              +----+
   0 +-----+    |    +---------+    +----+    +--->
  -V |          +----+                   +----+
       0    1    1    0    0    1    0    1
  ```

#### 23. **(p. 7, (b) — Topic-Wise PYQ, Series 17)** Consider the following binary sequences: (i) an alternating sequence of 1's and 0's, (ii) a long sequence of 1's followed by a long sequence of 0's, (iii) a long sequence of 1's followed by single 0 and a long sequence of 1's.
   Sketch the waveform for each of these sequences using the following methods of representing symbols 1 and 0. (i) On-off signaling, (ii) Polar signaling, (iii) Return to zero signaling, and (iv) Bipolar signaling.
- **Sequence (i): `1 0 1 0 1 0`**
  - **On-Off (Unipolar NRZ):** `+V, 0, +V, 0, +V, 0`
  - **Polar (NRZ):** `+V, -V, +V, -V, +V, -V`
  - **RZ (Unipolar RZ):** `(+V,0), (0,0), (+V,0), (0,0), (+V,0), (0,0)`
  - **Bipolar (AMI):** `+V, 0, -V, 0, +V, 0`
- **Sequence (ii): `1 1 1 1 0 0 0 0`**
  - **On-Off:** `+V` (4 bits), `0` (4 bits) *(loses sync on long `0`s)*
  - **Polar:** `+V` (4 bits), `-V` (4 bits)
  - **RZ:** `(+V,0)` $\times 4$, `0` (4 bits)
  - **Bipolar:** `+V, -V, +V, -V, 0, 0, 0, 0`
- **Sequence (iii): `1 1 1 0 1 1 1`**
  - **On-Off:** `+V, +V, +V, 0, +V, +V, +V`
  - **Polar:** `+V, +V, +V, -V, +V, +V, +V`
  - **RZ:** `(+V,0) x3, 0, (+V,0) x3`
  - **Bipolar:** `+V, -V, +V, 0, -V, +V, -V`

#### 24. **(p. 7, (c) — Topic-Wise PYQ, Series 17)** Explain the desirable properties of a line coder.
1. **Self-Synchronization (Timing Recovery):** Sufficient level transitions so the receiver clock stays synchronized even during long runs of `1`s or `0`s.
2. **Zero DC Component:** Eliminates baseline wander and allows AC-coupled/transformer isolation.
3. **Low Transmission Bandwidth:** Concentrates signal energy at lower frequencies to minimize ISI.
4. **Error Detection Capability:** Built-in rules (like AMI alternation) allow detecting single-bit errors.
5. **Noise Immunity & Transparency:** High SNR tolerance and ability to transmit arbitrary bit patterns.

#### 25. **(p. 7, Q.6. (a) — Topic-Wise PYQ, Series 15)** Construct NRZ, RZ and split-phase format for the binary data '011010'.
- **Data:** `0 1 1 0 1 0`
- **Unipolar NRZ** (`0` $\to 0$, `1` $\to +V$):
  ```
  +V |     +----+----+     +----+
   0 +-----+         +-----+    +----+-->
       0    1    1     0    1    0
  ```
- **Unipolar RZ** (`0` $\to 0$, `1` $\to +V$ for first half, $0$ for second half):
  ```
  +V |     +--+  +--+        +--+
   0 +-----+  +--+  +--+-----+  +----+-->
       0    1    1     0     1    0
  ```
- **Split-Phase (Manchester)** (`1` $\to +V$ to $-V$; `0` $\to -V$ to $+V$):
  ```
  +V |  +--+  +--+  +--+  +--+  +--+
   0 +--+--+--+--+--+--+--+--+--+--+--+-->
  -V +--+     +--+  +--+--+     +--+  +--+
       0     1     1     0     1     0
  ```

#### 26. **(p. 7, (c) — Topic-Wise PYQ, Series 15)** Mention the properties of a line coder.
→ *Exact duplicate of Q.24 above — see answer to Q.24.*

#### 27. **(p. 8, Q2 — CT-04, Sec A (Selim Sir))** Manchester coding
- **Definition:** A **split-phase (biphase)** line coding scheme where every bit period has a **mid-bit transition** used for both data and clock synchronization:
  - **Logic `1`:** High-to-low transition (`+V` in first half, `-V` in second half).
  - **Logic `0`:** Low-to-high transition (`-V` in first half, `+V` in second half).
- **Advantages:** Self-clocking (no synchronization loss), **zero DC component**, and simple error detection (missing mid-bit transition = error).
- **Disadvantage:** Requires **twice the bandwidth** of NRZ due to mid-bit transitions.

#### 28. **(p. 10, 2. — CT-04, Sec B (Selim Sir))** Draw Manchester data from code
- **Decoding Rule (Standard convention: `+V -> -V` = `1`, `-V -> +V` = `0`):**
  1. Divide the waveform into equal bit intervals $T_b$.
  2. Observe the transition at the **midpoint ($T_b/2$)** of each bit interval:
     - Falling edge (`+V` $\to$ `-V`) $\implies$ **`1`**
     - Rising edge (`-V` $\to$ `+V`) $\implies$ **`0`**
  *(Example: Waveform `[-+ | +- | +- | -+]` decodes to `0 1 1 0`.)*

#### 29. **(p. 13, Q.1. — CT-04, 20 Series, Sec B)** Draw the block diagram of a PCM system and briefly describe the transmitter portion of the mentioned system.
- **PCM System Block Diagram:**
  ```
  Transmitter:
  [m(t)] -> [LPF (Anti-alias)] -> [Sampler] -> [Quantizer] -> [Encoder] -> PCM Out
  
  Channel & Receiver:
  PCM In -> [Regenerative Repeater] -> [Decoder] -> [Reconstruction LPF] -> m_hat(t)
  ```
- **Transmitter Portion Description:**
  1. **Anti-Aliasing LPF:** Band-limits $m(t)$ to $f_m$ to prevent aliasing.
  2. **Sampler:** Samples the signal at $f_s \ge 2f_m$ (converting continuous-time to discrete-time PAM).
  3. **Quantizer:** Maps each continuous sample amplitude to the nearest of $L = 2^n$ discrete levels.
  4. **Encoder:** Converts each quantized level into an $n$-bit binary pulse sequence.

#### 30. **(p. 15, Q.8 (c) — Odd Semester Exam 2023 (20 Series))** What is meant by line coding of communication systems? Draw the unipolar RZ line-coded signal of digital data $1010011$.
*(Exact duplicate also on: p. 7, (c) (Topic-Wise PYQ, Series 20))*
- **Line Coding:** The process of converting a binary digital bit stream (`1`s and `0`s) into a physical **time-domain electrical waveform (pulse sequence)** suitable for transmission over a baseband channel.
- **Unipolar RZ Waveform for `1 0 1 0 0 1 1`** (`1` $\to +V$ for first half-bit then $0$; `0` $\to 0$ for full bit):
  ```
  +V |+--+     +--+           +--+  +--+
   0 ++  +-----+  +-----------+  +--+  +-->
      1    0    1    0    0    1    1
  ```
