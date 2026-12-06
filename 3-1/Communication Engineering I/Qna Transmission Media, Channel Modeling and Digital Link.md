# EEE 3117 — Transmission Media, Channel Modeling and Digital Link (QnA)

**Syllabus:** Types of media and their properties, Principle of information transmission through wire, Coaxial cable, Waveguide, Optical fiber, Radio link etc., Channel and its classification, PDF, CDF and MGF of channel gain, Modeling of fading channels, Expressions of received signals, Propagation delay, Bandwidth, Channel capacity and its classification, Outage probability, Bit error rate, Symbol error rate and their calculations, Digital link, Design of digital link.

> **Questions:** [[Q Transmission Media, Channel Modeling and Digital Link]]

---

### **Transmission Media (Wire, Coaxial, Waveguide, Optical Fiber, Radio Link)**

> [!abstract]- Core Concepts: Transmission Media
> - **Guided Media:**
>   - **Twisted Pair:** Cheap, flexible, susceptible to crosstalk/EMI; used in telephone/LAN (up to ~1 Gbps short range).
>   - **Coaxial Cable:** Inner conductor + dielectric + outer shield; better EMI immunity and higher BW (cable TV, RF feeds).
>   - **Waveguide:** Hollow metallic pipe for microwave/mmWave ($>3\text{ GHz}$); very low loss at high power.
>   - **Optical Fiber:** Light propagation via total internal reflection; ultra-high BW (Tbps), ultra-low attenuation ($\sim 0.2\text{ dB/km}$), immune to EMI.
> - **Unguided Media (Radio Link):** Free-space EM propagation (LOS, ground wave, sky wave); suffers path loss, multipath fading, and interference.

_No questions found for this subtopic in the provided PYQ PDF._

---

### **Channel Classification, Gain Statistics (PDF, CDF, MGF), Fading Models & Propagation Delay**

> [!abstract]- Core Concepts: Channel Modeling & Gain Statistics
> - **MIMO Received Signal:** $\mathbf{y} = \mathbf{H}\mathbf{x} + \mathbf{z}$, where $\mathbf{y} \in \mathbb{C}^{N_r \times 1}$, $\mathbf{H} \in \mathbb{C}^{N_r \times N_t}$, $\mathbf{x} \in \mathbb{C}^{N_t \times 1}$, $\mathbf{z} \sim \mathcal{CN}(0, \sigma^2 \mathbf{I})$.
> - **Channel Gain Statistics (for fading amplitude $\alpha \ge 0$ or SNR $\gamma$):**
>   - **PDF $f_\alpha(\alpha)$:** Relative likelihood of fading amplitude $\alpha$; $\int_0^\infty f_\alpha(\alpha)\,d\alpha = 1$.
>   - **CDF $F_\alpha(\alpha)$:** Cumulative probability $P(\alpha \le x) = \int_0^x f_\alpha(u)\,du$.
>   - **MGF $M_\alpha(s)$:** Moment Generating Function $M_\alpha(s) = \mathbb{E}[e^{s\alpha}] = \int_0^\infty e^{s\alpha} f_\alpha(\alpha)\,d\alpha$ (used to compute average BER/SER in closed form).
> - **Common Fading Models:** **Rayleigh** (NLOS), **Rician** (LOS + scattered), **Nakagami-$m$** (generalized).

#### 1. **(p. 6, (b) — Topic-Wise PYQ, Series 21)** Draw the MIMO wireless channel based on antenna configuration and hence obtain the received signal expression, $y = Hx + Z$, where the symbols have their usual meaning.
- **MIMO Wireless Channel Diagram ($N_t$ Tx antennas $\to$ $N_r$ Rx antennas):**
  ```
  Tx1 (x1) o---- h11 ----> o Rx1 (y1) + Z1
             \   h21   /
              \       /
               X     X
              /       \
             /   h12   \
  Tx2 (x2) o---- h22 ----> o Rx2 (y2) + Z2
  ```
- **Derivation of $\mathbf{y} = \mathbf{H}\mathbf{x} + \mathbf{Z}$:**
  - Each receive antenna $i \in \{1, \dots, N_r\}$ receives a linear combination of signals from all $N_t$ transmit antennas plus AWGN $Z_i$:
    $$y_i = \sum_{j=1}^{N_t} h_{ij} x_j + Z_i$$
  - Writing this in matrix-vector form across all $N_r$ receive antennas:
    $$\begin{bmatrix} y_1 \\ y_2 \\ \vdots \\ y_{N_r} \end{bmatrix} = \begin{bmatrix} h_{11} & h_{12} & \cdots & h_{1N_t} \\ h_{21} & h_{22} & \cdots & h_{2N_t} \\ \vdots & \vdots & \ddots & \vdots \\ h_{N_r 1} & h_{N_r 2} & \cdots & h_{N_r N_t} \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \\ \vdots \\ x_{N_t} \end{bmatrix} + \begin{bmatrix} Z_1 \\ Z_2 \\ \vdots \\ Z_{N_r} \end{bmatrix} \implies \mathbf{y} = \mathbf{H}\mathbf{x} + \mathbf{Z}$$
  - Where $\mathbf{x}$ is the transmitted vector, $\mathbf{H}$ is the $N_r \times N_t$ channel matrix, $\mathbf{Z}$ is the AWGN vector, and $\mathbf{y}$ is the received vector.

#### 2. **(p. 6, Q.5(a) — Topic-Wise PYQ, Series 21)** If $\alpha =$ Fading amplitude of the channel and $f_\alpha(\alpha) =$ probability density function of $\alpha$. Write down the mathematical expression of PDF, CDF and MGF for the channel.
- **1. Probability Density Function (PDF):**
  $$f_\alpha(\alpha) \ge 0, \qquad \int_0^\infty f_\alpha(\alpha)\,d\alpha = 1$$
  *(For Rayleigh fading: $f_\alpha(\alpha) = \frac{2\alpha}{\Omega}\exp\left(-\frac{\alpha^2}{\Omega}\right)$ for $\alpha \ge 0$, where $\Omega = \mathbb{E}[\alpha^2]$.)*
- **2. Cumulative Distribution Function (CDF):**
  $$F_\alpha(x) = P(\alpha \le x) = \int_0^x f_\alpha(\alpha)\,d\alpha$$
- **3. Moment Generating Function (MGF):**
  $$M_\alpha(s) = \mathbb{E}[e^{s\alpha}] = \int_0^\infty e^{s\alpha} f_\alpha(\alpha)\,d\alpha$$

#### 3. **(p. 6, Q.6. (a) — Topic-Wise PYQ, Series 15)** What are the channel selection criteria of a communication system?
- **Key Channel Selection Criteria:**
  1. **Bandwidth & Data Rate:** Must support the required signal bandwidth and target capacity.
  2. **Attenuation & Distance:** Path loss per km determines repeater/amplifier spacing.
  3. **Noise & Interference Immunity:** Resistance to EMI, crosstalk, and external RF interference.
  4. **Reliability & Fading Characteristics:** Stability against weather, multipath fading, and outage.
  5. **Cost & Ease of Installation:** Material, trenching/licensing, and maintenance cost.
  6. **Security & Mobility:** Physical security (fiber vs. wireless) and support for mobile users.

#### 4. **(p. 15, Q.7 (b) — Odd Semester Exam 2023 (20 Series))** Briefly describe the CDF, PDF, and MGF of a communication channel.
*(Exact duplicate also on: p. 6, (b) (Topic-Wise PYQ, Series 20))*
- **PDF ($f_\gamma(\gamma)$ or $f_\alpha(\alpha)$):** Describes the probability distribution of instantaneous channel gain or SNR; used to compute average performance metrics.
- **CDF ($F_\gamma(\gamma_{\text{th}})$):** Gives the probability that the channel gain/SNR falls below a threshold $\gamma_{\text{th}}$—directly used to find **Outage Probability**.
- **MGF ($M_\gamma(s)$):** Laplace-like transform of the PDF ($\mathbb{E}[e^{s\gamma}]$); simplifies finding **average BER/SER** over fading channels and analyzing **diversity combining** (where total MGF is the product of branch MGFs).

---

### **Channel Capacity, Bandwidth, Outage Probability, BER & SER**

> [!abstract]- Core Concepts: Capacity, Outage, BER & SER
> - **Shannon-Hartley Capacity:** $C = B\log_2(1 + \text{SNR}) = B\log_2\left(1 + \frac{S}{N + I}\right)\text{ bps}$.
> - **Outage Probability ($P_{\text{out}}$):** Probability that instantaneous SNR $\gamma$ (or capacity $C$) falls below a required threshold $\gamma_{\text{th}}$:
>   $$P_{\text{out}} = P(\gamma < \gamma_{\text{th}}) = F_\gamma(\gamma_{\text{th}}) = \int_0^{\gamma_{\text{th}}} f_\gamma(\gamma)\,d\gamma$$
> - **BER & SER:**
>   - $\text{BER} = \frac{\text{Number of bit errors}}{\text{Total transmitted bits}}$, $\text{SER} = \frac{\text{Number of symbol errors}}{\text{Total transmitted symbols}}$.
>   - Average BER in fading: $\bar{P}_b = \int_0^\infty P_b(\gamma) f_\gamma(\gamma)\,d\gamma$.

#### 5. **(p. 8, Q1 — CT-3, 2022 Series, Sec A (Selim Sir))** A wireless system operates over a bandwidth of $3\text{ MHz}$. The Signal power is $5\text{W}$ and Noise power $1\text{ mW}$ with Interference power of $4\text{W}$. Find the channel capacity of this wireless system.
- **Given:** $B = 3\text{ MHz} = 3 \times 10^6\text{ Hz}$, $S = 5\text{ W}$, $N = 1\text{ mW} = 0.001\text{ W}$, $I = 4\text{ W}$.
- **Signal-to-Interference-plus-Noise Ratio (SINR):**
  $$\text{SINR} = \frac{S}{N + I} = \frac{5}{0.001 + 4} = \frac{5}{4.001} \approx 1.2497$$
- **Channel Capacity:**
  $$C = B\log_2(1 + \text{SINR}) = 3 \times 10^6 \times \log_2(1 + 1.2497) = 3 \times 10^6 \times \frac{\log_{10}(2.2497)}{\log_{10}(2)}$$
  $$C = 3 \times 10^6 \times \frac{0.3521}{0.3010} = 3 \times 10^6 \times 1.1697 \approx \mathbf{3.509\text{ Mbps}}$$

#### 6. **(p. 8, Q.3 — CT-04, Sec A (Selim Sir))** What is BER? $12\%$ BER
- **Bit Error Rate (BER):** The ratio of the number of bits received in error to the total number of transmitted bits over a given time interval:
  $$\text{BER} = \frac{N_{\text{err}}}{N_{\text{total}}}$$
- **Meaning of $12\%$ BER ($\text{BER} = 0.12$):**
  - On average, **$12$ out of every $100$ transmitted bits** are received incorrectly (e.g., `1` decoded as `0` or vice versa).
  - For example, if $1000$ bits are sent, approximately $120$ bits will be erroneous. (In practical digital links, acceptable BER is typically $10^{-3}$ to $10^{-9}$, so $12\%$ represents a severely degraded link requiring FEC or retransmission.)

#### 7. **(p. 10, 1. — CT-04, Sec B (Selim Sir))** Shanon's theorem math, determine channel capacitance
- **Shannon-Hartley Theorem:** The maximum theoretical error-free data rate (channel capacity $C$) of an AWGN channel of bandwidth $B$ (in Hz) is:
  $$C = B \log_2\left(1 + \frac{S}{N}\right) \text{ bits/sec}$$
  where $S$ is average signal power ($\text{W}$) and $N = N_0 B$ is noise power ($\text{W}$).
- *(For a numerical problem, substitute the given $B$, $S$, and $N$ (or $\text{SNR} = 10^{\text{SNR}_{\text{dB}}/10}$) into the formula above; e.g., see Q.5.)*

#### 8. **(p. 15, Q.7 (a) — Odd Semester Exam 2023 (20 Series))** What are meant by channel capacity and outage probability of a wireless communication?
*(Exact duplicate also on: p. 6, Q.7 (a) (Topic-Wise PYQ, Series 20))*
- **Channel Capacity ($C$):** The maximum achievable bit rate (in bps) at which information can be transmitted reliably over a communication channel with arbitrarily low error probability ($C = B\log_2(1 + \text{SNR})$).
- **Outage Probability ($P_{\text{out}}$):** The probability that the instantaneous SNR $\gamma$ (or instantaneous capacity) falls below a minimum required threshold $\gamma_{\text{th}}$ for reliable communication:
  $$P_{\text{out}} = P(\gamma < \gamma_{\text{th}}) = F_\gamma(\gamma_{\text{th}})$$

#### 9. **(p. 15, Q.7 (c) — Odd Semester Exam 2023 (20 Series))** How can we calculate the BER and SER of a certain communications?
*(Exact duplicate also on: p. 6, (c) (Topic-Wise PYQ, Series 20))*
- **1. Empirical / Measurement Method:**
  $$\text{BER} = \frac{\text{Number of bit errors}}{\text{Total bits transmitted}}, \qquad \text{SER} = \frac{\text{Number of symbol errors}}{\text{Total symbols transmitted}}$$
- **2. Analytical Method (AWGN Channel):**
  - Expressed using the $Q$-function or $\text{erfc}$:
    - **BPSK:** $P_b = Q\left(\sqrt{\frac{2E_b}{N_0}}\right) = \frac{1}{2}\text{erfc}\left(\sqrt{\frac{E_b}{N_0}}\right)$.
    - **$M$-QAM / $M$-PSK:** Compute SER $P_s(\gamma)$ from constellation geometry, then convert to BER via Gray coding: $\text{BER} \approx \frac{\text{SER}}{\log_2 M}$.
- **3. Analytical Method (Fading Channel):**
  - Average the conditional AWGN error probability over the channel SNR PDF $f_\gamma(\gamma)$ (or use the MGF method):
    $$\bar{P}_b = \int_0^\infty P_b(\gamma)\, f_\gamma(\gamma)\,d\gamma$$

---

### **Digital Link & Design of Digital Link**

> [!abstract]- Core Concepts: Digital Link Design
> - **Link Budget:** $P_{\text{rx (dBm)}} = P_{\text{tx (dBm)}} + G_{\text{tx}} + G_{\text{rx}} - L_{\text{path}} - L_{\text{misc}}$.
> - **Required $E_b/N_0$:** $\frac{E_b}{N_0} = \frac{S}{N_0 R_b} = \text{SNR} \cdot \frac{B}{R_b}$.
> - **Design Steps:** Determine target $R_b$ and BER $\to$ choose modulation & FEC $\to$ find required $E_b/N_0$ $\to$ compute link budget with fade margin $\to$ verify $P_{\text{rx}} \ge P_{\text{sens}}$.

_No questions found for this subtopic in the provided PYQ PDF._
