# EEE 3117 — Overview of Communication Systems (QnA)

**Syllabus:** Basic principles, Fundamental elements, Message sources, Input-output transducers, Transmission policies, Analog and digital communication systems, their advantages and disadvantages, Introduction to communication networks, Communication traffics, Telephone, Satellite communication, RADAR communication, Fiber optic communication, Cellular communication, Radio and TV broadcasting, Radio switching systems, Cognitive radio networks etc.

> **Questions:** [[Q Overview of Communication Systems]]

---

### **Basic Principles, Elements, Message Sources & Transducers**

> [!abstract]- Core Concepts: Basic Principles & Elements
> - **Communication System:** Transfers information from a source to a destination over a physical medium (channel).
> - **Core Blocks:** Information Source $\to$ Input Transducer $\to$ Transmitter (Modulator/Amplifier) $\to$ Channel (+ Noise) $\to$ Receiver (Demodulator/Filter) $\to$ Output Transducer $\to$ Destination.
> - **Primary Design Trade-offs:** **Bandwidth ($B$)** and **Transmitted Power ($P_t$ / SNR)** vs. **Channel Capacity ($C$)**, **Cost**, and **Complexity**.

#### 1. **(p. 2, Q.1 (a) — Topic-Wise PYQ, Series 17)** Draw the block diagram of a communication system and explain the function of each block.
- **Block Diagram:**
  ```
  [Info Source] -> [Input Transducer] -> [Transmitter] -> [Channel] -> [Receiver] -> [Output Transducer] -> [Destination]
                                                              ^
                                                              |
                                                           [Noise]
  ```
- **Function of each block:**
  1. **Information Source:** Generates the original message (voice, video, text, data).
  2. **Input Transducer:** Converts non-electrical message into an electrical baseband signal (e.g., microphone, camera).
  3. **Transmitter:** Processes and modulates the baseband signal onto a high-frequency carrier and amplifies it for efficient radiation/transmission.
  4. **Channel:** Physical medium connecting Tx and Rx (twisted pair, coaxial cable, optical fiber, or free space). Introduces attenuation, distortion, and **noise**.
  5. **Receiver:** Amplifies the weak received signal, filters out noise/interference, and demodulates/decodes it back to baseband.
  6. **Output Transducer:** Converts the recovered electrical signal back into its original physical form (e.g., speaker, display).

#### 2. **(p. 2, (b) — Topic-Wise PYQ, Series 15)** Briefly explain the designing parameters of a communication system.
- **Key Designing Parameters:**
  1. **Transmission Bandwidth ($B$):** Available frequency spectrum; limits the data rate or number of multiplexed channels.
  2. **Transmitted Power ($P_t$) & SNR:** Higher power improves SNR and range, but increases cost, interference, and battery drain.
  3. **Channel Capacity ($C = B\log_2(1 + \text{SNR})$):** Maximum error-free bit rate achievable; dictates trade-offs between $B$ and SNR.
  4. **Fidelity / Quality of Service:** Measured by SNR (analog) or Bit Error Rate / BER (digital).
  5. **Modulation & Coding Scheme:** Determines spectral efficiency (bps/Hz) and power efficiency.
  6. **Cost, Complexity & Regulatory Limits:** Hardware cost, power consumption, and spectrum licensing rules.

#### 3. **(p. 14, Q.1 (a) — Odd Semester Exam 2023 (20 Series))** Succinctly describe elements of a communication system with a block diagram.
*(Exact duplicate also on: p. 2, Q.1 (a) (Topic-Wise PYQ, Series 20))*
→ *Very similar to Q.1 above — see answer to Q.1.*

---

### **Analog vs. Digital Communication, Transmission Policies & Networks**

> [!abstract]- Core Concepts: Transmission Policies & Networks
> - **Simplex:** Unidirectional only (e.g., TV/FM broadcast).
> - **Half-Duplex:** Bidirectional, but **one direction at a time** (e.g., walkie-talkie).
> - **Full-Duplex:** Bidirectional **simultaneously** (e.g., telephone, cellular).
> - **Analog vs. Digital:** Digital offers superior noise immunity (regeneration), encryption, and compression, at the cost of higher bandwidth and synchronization complexity.

#### 4. **(p. 2, Q.1. (a) — Topic-Wise PYQ, Series 15)** Compare half duplex and full duplex communication system on the following point: (i) definition, (ii) sketch and (iii) example.
| Feature | Half-Duplex System | Full-Duplex System |
| :--- | :--- | :--- |
| **(i) Definition** | Data flows in **both directions**, but **only one direction at a time** (alternating). | Data flows in **both directions simultaneously**. |
| **(ii) Sketch** | `[A] <==== (t1) ====> [B]` *(A sends at $t_1$, B sends at $t_2$)* | `[A] ====> [B]` and `[A] <==== [B]` *(simultaneous)* |
| **(iii) Example** | Walkie-talkie, police/CB radio, push-to-talk systems. | Telephone network, cellular mobile calls, modern Ethernet. |

---

### **Communication Applications (Telephone, Satellite, RADAR, Fiber Optic, Cellular, Broadcasting, Switching, Cognitive Radio)**

> [!abstract]- Core Concepts: Communication Applications
> - **FDM in Radio:** Stations use distinct carrier frequencies separated by at least the channel bandwidth to prevent interference.
> - **Telephone & Switching:**
>   - **Sidetone:** Controlled feedback of speaker's own voice to earpiece (confirms line is active).
>   - **Switching vs. Mesh:** Full mesh of $N$ users requires $\frac{N(N-1)}{2}$ links; a central switch needs only $N$ links.
> - **Satellite (GEO):** Altitude $\approx 35,786\text{ km}$, $24\text{ h}$ period (stationary relative to Earth), wide coverage (3 GEOs cover globe). Bands: L, S, C, X, Ku, Ka.
> - **RADAR Equation:** $P_r = \frac{P_t G^2 \lambda^2 \sigma}{(4\pi)^3 R^4}$, $R_{\max} = \left[\frac{P_t G^2 \lambda^2 \sigma}{(4\pi)^3 P_{r,\min}}\right]^{1/4}$.
> - **Cognitive Radio (CR):** Dynamic spectrum access via spectrum sensing, spectrum decision, spectrum sharing, and spectrum mobility.

#### 5. **(p. 2, Q.1 (a) — Topic-Wise PYQ, Series 21)** "In order to separate the various signals, radio stations must broadcast at different frequencies"-Justify this statement with numerical examples.
- **Justification:** If multiple radio stations transmit on the same carrier frequency, their spectra overlap in free space, making it impossible for a receiver's bandpass filter to isolate one station from another (co-channel interference). By assigning each station a distinct carrier frequency separated by at least one channel bandwidth (**Frequency Division Multiplexing, FDM**), a tunable receiver can select one station and reject all others.
- **Numerical Example (AM Broadcast):**
  - Standard AM audio bandwidth $f_m = 5\text{ kHz} \implies$ channel bandwidth $BW = 2f_m = 10\text{ kHz}$.
  - Station A transmits at $f_{c1} = 550\text{ kHz}$ (occupies $f_{c1} \pm f_m = 545\text{–}555\text{ kHz}$).
  - Station B transmits at $f_{c2} = 560\text{ kHz}$ (occupies $f_{c2} \pm f_m = 555\text{–}565\text{ kHz}$).
  - Because their bands do not overlap, tuning a receiver's BPF to $550\text{ kHz}$ cleanly isolates Station A.

#### 6. **(p. 2, (c) [Q.1] — Topic-Wise PYQ, Series 21)** What is the significance of sidetone in a telephone conversation? Mention the basic elements of telecommunication switching system.
- **Significance of Sidetone:**
  - Sidetone is the controlled portion of the speaker's own voice fed back from the microphone to their own earpiece.
  - **Importance:** It reassures the user that the telephone is working ("live") and helps the speaker naturally regulate their speaking volume (too little sidetone causes shouting; too much causes whispering).
- **Basic Elements of a Telecommunication Switching System:**
  1. **Switching Network (Matrix):** Establishes temporary physical/logical paths between caller and callee.
  2. **Control Unit (Processor):** Processes dialing digits, routes calls, and manages connections.
  3. **Signaling System:** Handles dial tone, ringing, busy tone, and call setup/teardown.
  4. **Subscriber Line Interface (SLIC):** Interfaces subscriber loops with the exchange (BORSCHT functions).

#### 7. **(p. 2, (d) — Topic-Wise PYQ, Series 21)** Specify the frequency bands of a satellite communication for various applications.
| Band | Frequency Range | Primary Applications |
| :--- | :--- | :--- |
| **L-band** | $1\text{–}2\text{ GHz}$ | GPS/navigation, mobile satellite phones (Inmarsat, Iridium). |
| **S-band** | $2\text{–}4\text{ GHz}$ | Weather radar, space shuttle/ISS links, DTH audio. |
| **C-band** | $4\text{–}8\text{ GHz}$ | Fixed satellite services (FSS), cable TV feeds (low rain fade). |
| **X-band** | $8\text{–}12\text{ GHz}$ | Military & government secure communications, Earth observation. |
| **Ku-band** | $12\text{–}18\text{ GHz}$ | Direct-to-Home (DTH) satellite TV, VSAT broadband. |
| **Ka-band** | $26\text{–}40\text{ GHz}$ | High-throughput broadband internet (e.g., Starlink), 5G backhaul. |

#### 8. **(p. 2, Q.2 (a) — Topic-Wise PYQ, Series 21)** Mention the key features and functionalities of a cognitive radio networks.
- **Key Features:**
  - **Cognitive Capability:** Continuously senses the radio environment to detect unused spectrum holes (white spaces).
  - **Reconfigurability:** Dynamically adjusts operating frequency, modulation, power, and protocol via Software-Defined Radio (SDR).
- **Four Core Functionalities (Cognition Cycle):**
  1. **Spectrum Sensing:** Detects primary (licensed) user activity and identifies idle frequency bands.
  2. **Spectrum Management / Decision:** Selects the best available channel based on QoS requirements.
  3. **Spectrum Sharing:** Coordinates fair access among multiple secondary (unlicensed) users.
  4. **Spectrum Mobility:** Vacates the channel immediately when a primary user returns and hands off seamlessly to another idle band.

#### 9. **(p. 8, Q2 — CT-3, 2022 Series, Sec A (Selim Sir))** Discuss the reasons why different frequency bands are used in Radar and satellite communication systems for various applications, with suitable examples.
- **Reasons for using different frequency bands:**
  1. **Atmospheric & Rain Attenuation:** Higher frequencies (Ku, Ka) suffer severe rain fade, whereas lower frequencies (C, L) penetrate clouds and rain easily.
  2. **Antenna Size & Beamwidth:** Higher frequencies have shorter wavelengths ($\lambda = c/f$), enabling smaller antennas with narrower, high-gain beams.
  3. **Bandwidth Availability:** Higher frequency bands offer wider contiguous bandwidths for high-data-rate links or high-resolution radar.
  4. **Propagation & Penetration:** Lower frequencies (HF/VHF) travel farther or penetrate foliage/ground; microwaves provide line-of-sight precision.
- **Examples:**
  - **Satellite:** **C-band ($4\text{–}8\text{ GHz}$)** for reliable tropical TV distribution (low rain fade); **Ka-band ($26\text{–}40\text{ GHz}$)** for high-speed broadband.
  - **RADAR:** **S-band ($2\text{–}4\text{ GHz}$)** for long-range air traffic/weather surveillance; **X-band ($8\text{–}12\text{ GHz}$)** for high-resolution marine/missile tracking.

#### 10. **(p. 10, 2. — CT-03, Sec B (Selim Sir))** Write Radar's equation & it's design parameters.
- **Radar Range Equation:**
  $$P_r = \frac{P_t G^2 \lambda^2 \sigma}{(4\pi)^3 R^4} \qquad \text{and} \qquad R_{\max} = \left[\frac{P_t G^2 \lambda^2 \sigma}{(4\pi)^3 P_{r,\min}}\right]^{1/4}$$
- **Design Parameters:**
  - $P_t$: Transmitted peak power ($\text{W}$)
  - $G$: Antenna gain (assumed equal for Tx/Rx)
  - $\lambda$: Operating wavelength ($\text{m}$)
  - $\sigma$: Radar Cross Section (RCS) of the target ($\text{m}^2$)
  - $R$: Distance (range) to the target ($\text{m}$)
  - $P_{r,\min}$: Minimum detectable signal power at the receiver ($\text{W}$)

#### 11. **(p. 14, Q.1 (b) — Odd Semester Exam 2023 (20 Series))** Mention the advantages of the GEO satellite compared to other satellites.
*(Exact duplicate also on: p. 2, (b) (Topic-Wise PYQ, Series 20))*
- **Advantages of Geostationary Earth Orbit (GEO) Satellites ($\approx 35,786\text{ km}$):**
  1. **Stationary relative to Earth:** Orbits at the exact rotational speed of Earth ($24\text{ h}$ period), eliminating complex tracking antennas on the ground.
  2. **Wide coverage:** A single GEO satellite covers $\sim 1/3$ of the Earth's surface; **3 satellites** provide near-global coverage (except poles).
  3. **Minimal Doppler shift:** Zero relative velocity between satellite and fixed ground stations.
  4. **Continuous $24/7$ connectivity:** No handoffs needed between satellites.

#### 12. **(p. 14, Q.1 (c) — Odd Semester Exam 2023 (20 Series))** Specify the frequency range of Radar communication for numerous applications.
*(Exact duplicate also on: p. 2, (c) [Q.1] (Topic-Wise PYQ, Series 20))*
| Radar Band | Frequency Range | Applications |
| :--- | :--- | :--- |
| **HF / VHF** | $3\text{–}300\text{ MHz}$ | Over-the-horizon (OTH) long-range surveillance, stealth detection. |
| **UHF** | $0.3\text{–}1\text{ GHz}$ | Ballistic missile early warning, foliage penetration. |
| **L-band** | $1\text{–}2\text{ GHz}$ | Long-range air traffic control (en-route surveillance). |
| **S-band** | $2\text{–}4\text{ GHz}$ | Terminal air traffic control, long-range weather radar, marine radar. |
| **C-band** | $4\text{–}8\text{ GHz}$ | Medium-range weather tracking, missile/satellite tracking. |
| **X-band** | $8\text{–}12\text{ GHz}$ | Police speed radar, military fire-control, high-res marine navigation. |
| **Ku / K / Ka** | $12\text{–}40\text{ GHz}$ | Airport surface detection, automotive collision-avoidance radar ($24/77\text{ GHz}$). |

#### 13. **(p. 14, Q.1 (d) — Odd Semester Exam 2023 (20 Series))** Draw the basic block diagram of a TV receiver.
*(Exact duplicate also on: p. 2, (d) (Topic-Wise PYQ, Series 20))*
- **Basic Block Diagram (Monochrome / Superheterodyne TV Receiver):**
  ```
  [Antenna] -> [RF Tuner] -> [VIF Amplifier] -> [Video Detector] -> [Video Amp] -> [CRT / Display]
                                  |                                      |
                                  v                                      v
                           [Sound IF (SIF)]                       [Sync Separator]
                                  |                                      |
                                  v                                      v
                           [FM Detector] -> [Audio Amp] -> [Speaker]  [H & V Deflection]
  ```

#### 14. **(p. 14, Q.2 (b) — Odd Semester Exam 2023 (20 Series))** Suppose you are going to connect 50 telephone subscribers in your locality between two methods (interconnected and switching system) of connecting subscribers with each other; justify which one you prefer to utilize.
*(Exact duplicate also on: p. 2, (b) (Topic-Wise PYQ, Series 20))*
- **Preference:** I would utilize the **Switching System**.
- **Justification (for $N = 50$ subscribers):**
  - **Fully Interconnected (Mesh) System:** Requires $\frac{N(N-1)}{2} = \frac{50 \times 49}{2} = \frac{2450}{2} = \mathbf{1,225}$ dedicated cable links, which is prohibitively expensive, bulky, and hard to expand (adding 1 user requires 50 new lines).
  - **Switching System (Star topology):** Requires only $N = \mathbf{50}$ subscriber lines connected to a central exchange/switch, drastically reducing cabling cost, maintenance, and simplifying scalability.
