### EEE 3111 — Electrical Design of Overhead Transmission Lines (QnA)

**Syllabus:** Types of conductors, Resistance, Definition of inductance, Inductance due to internal Flux, Inductance, and Capacitance Calculation, Double Circuit transmission lines, Bundled conductor lines, Charging current, Reactive power of line Parameters, Image conductors, Effect of earth on the line capacitance, Interference between power and communication lines.

> **Questions:** [[Q Electrical Design of Overhead Transmission Lines]]

---
**Q Electrical Design of Overhead Transmission Lines.md:** 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22
### **Types of Conductors, Resistance & Skin Effect**

> [!abstract]- Core Concepts: Types of Conductors, Resistance & Skin Effect
> - **Conductor Types:**
>   - **AAC** (All Aluminium Conductor), **AAAC** (All Aluminium Alloy Conductor), **ACSR** (Aluminium Conductor Steel Reinforced), **ACAR** (Aluminium Conductor Alloy Reinforced), **ACCC** (Aluminium Conductor Composite Core).
> - **DC vs. AC Resistance:**
>   $$R_{\text{DC}} = \frac{\rho l}{A}, \qquad R_{\text{AC}} > R_{\text{DC}} \text{ (due to skin effect, spirality, and temperature)}$$
> - **Skin Effect:** Tendency of alternating current to concentrate near the outer surface of a conductor due to higher internal flux linkages at the center, reducing effective cross-sectional area and increasing $R_{\text{AC}}$. Increases with **frequency ($f$)**, **conductor radius ($r$)**, **conductivity ($\sigma$)**, and **permeability ($\mu$)**.

#### 1. (p. 2, (c) — Topic-Wise PYQ, Series 21) Compare AAC, AAAC, ACSR, ACAR and ACCC conductors in terms of their construction, electrical properties, mechanical characteristics and cost.

| Conductor | Construction | Electrical Properties | Mechanical Characteristics | Cost |
|-----------|--------------|-----------------------|----------------------------|------|
| **AAC** | 100% EC-grade aluminium strands | Highest conductivity ($\approx 61\%$ IACS), lowest resistance | Low tensile strength, high sag; short spans only | Lowest |
| **AAAC** | High-strength Al-Mg-Si alloy strands | Lower conductivity ($\approx 52.5\%$ IACS), higher $R$ | High strength-to-weight ratio, superior corrosion resistance | Moderate–High |
| **ACSR** | Galvanized steel core + outer Al strands | Good conductivity ($\approx 61\%$ IACS in Al), slight magnetic core loss | Very high tensile strength, long spans, standard for HV/EHV | Economical (Best value) |
| **ACAR** | Al alloy core + outer EC-grade Al strands | Higher conductivity than AAAC, no steel magnetic losses | Better strength than AAC, lighter than ACSR | High |
| **ACCC** | Carbon/glass-fiber composite core + trapezoidal annealed Al strands | Highest ampacity (more Al area), lowest sag at high temp | Ultra-high tensile strength, very low thermal expansion | Highest |

#### 2. (p. 7, Q.2 (a) — Topic-Wise PYQ, Series 15) Define (i) transposition cycle, (ii) skin effect, (iii) corona effect.

- **(i) Transposition Cycle:** A regular physical exchange of the positions of the three phase conductors along a transmission line so that each conductor occupies each of the three spatial positions for one-third of the total line length, equalizing phase inductances and capacitances.
- **(ii) Skin Effect:** The non-uniform distribution of alternating current over a conductor's cross-section where current density is highest near the outer surface and lowest at the center, increasing effective AC resistance.
- **(iii) Corona Effect:** Partial ionization of air surrounding a high-voltage conductor when the surface electric field exceeds air's dielectric strength ($\approx 30\text{ kV/cm}$ peak), producing a violet glow, hissing noise, ozone, and power loss.

#### 3. (p. 14, (b) — Topic-Wise PYQ, Series 21) Define skin effect. Describe the effects of this on the conductor and also describe the factors influencing skin effect. *(Partially clipped fragment also on: p. 4, top (`describe the factors influencing skin effect.`))*

- **Skin Effect:** → *See Q.2(ii) above.*
- **Effects on the Conductor:**
  1. Reduces effective cross-sectional area carrying current, increasing **AC resistance** ($R_{\text{AC}} > R_{\text{DC}}$) and $I^2R$ power losses.
  2. Slightly reduces internal inductance ($L_{\text{int}}$) as less magnetic flux exists inside the conductor.
  3. Causes uneven heating across the conductor cross-section.
- **Factors Influencing Skin Effect:**
  1. **Frequency ($f$):** Higher frequency increases skin effect (negligible at DC, noticeable at $50/60\text{ Hz}$ for thick conductors, severe at high frequencies).
  2. **Conductor Diameter/Radius ($d$):** Larger diameter causes stronger skin effect.
  3. **Permeability ($\mu$):** Ferromagnetic materials (steel/iron) have much stronger skin effect than copper/aluminium.
  4. **Conductivity ($\sigma$):** Higher conductivity (lower resistivity $\rho$) increases skin effect.

#### 4. (p. 31, Q.1 — Class Test: 04, EEE 3111) Explain skin effect in transmission lines. Discuss about various types of aluminium conductors in transmission lines.

- **Skin Effect:** → *See Q.2(ii) and Q.3 above.*
- **Types of Aluminium Conductors:** → *See Q.1 comparison table (AAC, AAAC, ACSR, ACAR, ACCC).*

---

### **Inductance, Internal Flux, GMR, GMD, Bundled & Double Circuit Lines**

> [!abstract]- Core Concepts: Inductance, Internal Flux, GMR, GMD, Bundled & Double Circuit Lines
> - **GMR (Geometric Mean Radius, $D_s$ or $r'$):**
>   - Solid round conductor of radius $r$: $r' = r e^{-1/4} = 0.7788\,r$.
>   - Composite conductor of $n$ strands: $D_s = \left(\prod_{i=1}^n \prod_{j=1}^n D_{ij}\right)^{1/n^2}$ where $D_{ii} = r'$.
> - **1-Phase Two-Wire Line:**
>   $$L_{\text{loop}} = 4 \times 10^{-7} \ln\left(\frac{D}{\sqrt{r_1' r_2'}}\right)\text{ H/m} \qquad \left(4 \times 10^{-7}\ln\frac{D}{r'}\text{ if } r_1'=r_2'=r'\right)$$
> - **3-Phase Transposed Line (Unsymmetrical Spacing $D_{12}, D_{23}, D_{31}$):**
>   $$D_{\text{eq}} = \sqrt[3]{D_{12} D_{23} D_{31}}, \qquad L_a = 2 \times 10^{-7} \ln\left(\frac{D_{\text{eq}}}{D_s}\right)\text{ H/m/phase}$$
> - **Bundled Conductors (2-subconductor bundle, spacing $d$):** $D_s^b = \sqrt{D_s \cdot d}$.
> - **Double-Circuit 3-Phase Line (Transposed):**
>   $$D_{\text{eq}} = (D_{AB} D_{BC} D_{CA})^{1/3}, \quad D_{s,\text{eq}} = (D_{sa} D_{sb} D_{sc})^{1/3}, \quad D_{sa} = \sqrt{r' D_{aa'}}$$

#### 5. (p. 5, Q.2 (a) — Topic-Wise PYQ, Series 21) Explain the effect of unsymmetrical spacing of conductor in a three-phase transmission line on the line parameter and system performance.

- **Effect on Line Parameters:** Unsymmetrical spacing causes unequal mutual flux linkages across the three phases, resulting in **unequal phase inductances** ($L_a \neq L_b \neq L_c$) and **unequal phase capacitances** ($C_a \neq C_b \neq C_c$).
- **Effect on System Performance:**
  1. **Unbalanced Voltage Drops:** Even with balanced 3-$\phi$ currents, unequal $j\omega L$ drops produce unbalanced voltages at the receiving end.
  2. **Neutral / Residual Currents:** Asymmetric charging currents create residual currents that induce interference in nearby communication lines.
  3. **Remedy:** Conductors are **transposed** at regular intervals to equalize average inductance and capacitance per phase.

#### 6. (p. 5, Q.2 (b) — Topic-Wise PYQ, Series 21) A single phase transmission line consists of two composite conductor, designated as X and Y. conductor X comprises n strands, while conductor Y comprises m strands respectively. All strands are assumed to have the same radius. Derive a general expression for the inductance of the line in terms of GMD and GMR.

- Let conductor $X$ have $n$ parallel strands ($a, b, \dots, n$) each carrying $I/n$, and return conductor $Y$ have $m$ parallel strands ($a', b', \dots, m'$) each carrying $-I/m$.
- **Flux linkage of strand $a$ in $X$:**
  $$\psi_a = 2 \times 10^{-7} \left[ \frac{I}{n}\ln\frac{1}{r' D_{ab}\cdots D_{an}} - \frac{I}{m}\ln\frac{1}{D_{aa'}D_{ab'}\cdots D_{am'}} \right] = 2 \times 10^{-7} I \ln \frac{(D_{aa'}D_{ab'}\cdots D_{am'})^{1/m}}{(r' D_{ab}\cdots D_{an})^{1/n}}$$
- **Inductance of strand $a$** is $L_a = \frac{\psi_a}{I/n} = n \frac{\psi_a}{I}$. The average inductance per strand is $L_{\text{av}} = \frac{L_a + L_b + \dots + L_n}{n}$, and since all $n$ strands are in parallel, the total inductance of conductor $X$ is $L_X = \frac{L_{\text{av}}}{n} = \frac{L_a + L_b + \dots + L_n}{n^2}$:
  $$L_X = 2 \times 10^{-7} \ln \frac{D_m}{D_{sX}}\text{ H/m}$$
  where:
  - **GMD ($D_m$):** $D_m = \left(\prod_{i=1}^n \prod_{j=1}^m D_{ij'}\right)^{1/(mn)}$
  - **GMR of $X$ ($D_{sX}$):** $D_{sX} = \left(\prod_{i=1}^n \prod_{k=1}^n D_{ik}\right)^{1/n^2}$ (with $D_{ii} = r'$)
- Similarly, $L_Y = 2 \times 10^{-7} \ln \frac{D_m}{D_{sY}}$, so total loop inductance is:
  $$L_{\text{total}} = L_X + L_Y = 2 \times 10^{-7} \ln \frac{D_m^2}{D_{sX} D_{sY}} = 4 \times 10^{-7} \ln \frac{D_m}{\sqrt{D_{sX} D_{sY}}}\text{ H/m}$$

#### 7. (p. 5, Q.2 (c) — Topic-Wise PYQ, Series 21) **[figure Involved]** Each conductor of the bundled conductor shown in the following figure is ACSR. Find the inductive reactance in ohms per kilometer per phase for $d = 45\text{ cm}$.

![[attachments/fig_p06_q2_c.png]]

- **Given:** Horizontal flat configuration of 2-subconductor bundles: $D_{ab} = 8\text{ m}$, $D_{bc} = 8\text{ m}$, $D_{ca} = 16\text{ m}$; subconductor spacing $d = 45\text{ cm} = 0.45\text{ m}$.
- **Equivalent GMD ($D_{\text{eq}}$):**
  $$D_{\text{eq}} = \sqrt[3]{8 \times 8 \times 16} = 8\sqrt[3]{2} = 10.079\text{ m}$$
- **Bundle GMR ($D_s^b$):**
  $$D_s^b = \sqrt{D_s \cdot d} = \sqrt{D_s \times 0.45}$$
  *(where $D_s$ is the GMR of the specific ACSR subconductor from conductor tables; e.g., for ACSR Pheasant, $D_s = 0.0142\text{ m} \implies D_s^b = \sqrt{0.0142 \times 0.45} = 0.0799\text{ m}$).*
- **Inductance & Inductive Reactance ($50\text{ Hz}$):**
  $$L = 2 \times 10^{-7} \ln\left(\frac{10.079}{\sqrt{0.45\,D_s}}\right) \times 10^3\text{ H/km}$$
  $$X_L = 2\pi f L = 2\pi(50) \times 2 \times 10^{-4} \ln\left(\frac{10.079}{D_s^b}\right)\ \Omega/\text{km/phase}$$
  *(With $D_s = 0.0142\text{ m}$: $L = 0.967\text{ mH/km}$, $X_L = 0.304\ \Omega/\text{km/phase}$.)*

#### 8. (p. 5–6, Q.3 (a) — Topic-Wise PYQ, Series 21) Show that the average inductance per phase of three phase lines unsymmetrical spacing is- $L_a = 2 \times 10^{-7} \ln \frac{D_{eq}}{D_s}\text{ H/m}$ Where symbols have their usual meanings.

- Consider a transposed 3-$\phi$ line with spacings $D_{12}, D_{23}, D_{31}$, conductor GMR $D_s$, and balanced currents $I_a + I_b + I_c = 0$.
- **Flux linkage of phase $a$ in each of the 3 transposition sections (length $1/3$ each):**
  - Position 1: $\psi_{a1} = 2 \times 10^{-7}\left(I_a \ln\frac{1}{D_s} + I_b \ln\frac{1}{D_{12}} + I_c \ln\frac{1}{D_{31}}\right)$
  - Position 2: $\psi_{a2} = 2 \times 10^{-7}\left(I_a \ln\frac{1}{D_s} + I_b \ln\frac{1}{D_{23}} + I_c \ln\frac{1}{D_{12}}\right)$
  - Position 3: $\psi_{a3} = 2 \times 10^{-7}\left(I_a \ln\frac{1}{D_s} + I_b \ln\frac{1}{D_{31}} + I_c \ln\frac{1}{D_{23}}\right)$
- **Average Flux Linkage of Phase $a$:**
  $$\psi_a = \frac{\psi_{a1} + \psi_{a2} + \psi_{a3}}{3} = \frac{2 \times 10^{-7}}{3}\left[3 I_a \ln\frac{1}{D_s} + (I_b + I_c)\ln\frac{1}{D_{12}D_{23}D_{31}}\right]$$
  Substituting $I_b + I_c = -I_a$ and $D_{\text{eq}} = (D_{12}D_{23}D_{31})^{1/3}$:
  $$\psi_a = 2 \times 10^{-7} I_a \ln\frac{D_{\text{eq}}}{D_s} \implies L_a = \frac{\psi_a}{I_a} = 2 \times 10^{-7} \ln\frac{D_{\text{eq}}}{D_s}\text{ H/m}$$

#### 9. (p. 6, (c) — Topic-Wise PYQ, Series 18) Prove that, the inductance per loop meter of a single-phase two wire line is $L = 4 \times 10^{-7} \ln \frac{D}{\sqrt{r_1' r_2'}}\text{ H/m}$ Where the symbols have their usual meanings.

- Consider two parallel conductors of radii $r_1, r_2$ separated by distance $D$ ($D \gg r_1, r_2$), carrying $+I$ and $-I$.
- **Inductance of Conductor 1** (internal + external flux up to $D$, using $\frac{\mu_0}{2\pi} = 2 \times 10^{-7}\text{ H/m}$ and $\frac{1}{4} = -\ln e^{-1/4}$):
  $$L_1 = \frac{\mu_0}{2\pi}\left(\frac{1}{4} + \ln\frac{D}{r_1}\right) = 2 \times 10^{-7}\left(\ln\frac{1}{e^{-1/4}} + \ln\frac{D}{r_1}\right) = 2 \times 10^{-7} \ln\left(\frac{D}{r_1 e^{-1/4}}\right) = 2 \times 10^{-7} \ln\frac{D}{r_1'}\text{ H/m}$$
- **Inductance of Conductor 2:**
  $$L_2 = 2 \times 10^{-7} \ln\frac{D}{r_2'}\text{ H/m}$$
- **Total Loop Inductance:**
  $$L = L_1 + L_2 = 2 \times 10^{-7}\left(\ln\frac{D}{r_1'} + \ln\frac{D}{r_2'}\right) = 4 \times 10^{-7} \ln\frac{D}{\sqrt{r_1' r_2'}}\text{ H/m}$$

#### 10. (p. 7, Q.2 (a) — Topic-Wise PYQ, Series 17) What is transposition cycle? Why is transposition important for 3-$\phi$ lines with unsymmetrical spacing? Explain with necessary figures.

- **Transposition Cycle:** → *See Q.2(i) above.*
- **Importance:** Unsymmetrical spacing causes unequal phase inductances and capacitances, leading to unbalanced receiving-end voltages and interference with nearby communication lines. Transposition ensures each conductor occupies every position for $1/3$ of the line, balancing $L$ and $C$ across all three phases.

```text
  Pos 1:   a ──────────── b ──────────── c
           │\            /│              │
  Pos 2:   c ──────────── a ──────────── b
           │              │\            /│
  Pos 3:   b ──────────── c ──────────── a
```

#### 11. (p. 7, Q.2 (c) — Topic-Wise PYQ, Series 17) **[figure Involved]** One circuit of a 1-$\phi$ transmission line is composed of three solid 0.30 cm radius wires. The return circuit is composed of two 0.60 cm radius wires. The arrangement is shown in the following figure. Find the inductance due to the current in each side of the line and the inductance of the complete line by H/m.

![[attachments/fig_p07_q2_c.png]]

- **Given:**
  - Side $X$: 3 wires ($a, b, c$) vertically spaced $5\text{ m}$ apart ($D_{ab}=5, D_{bc}=5, D_{ac}=10\text{ m}$), $r_x = 0.30\text{ cm} = 0.003\text{ m} \implies r_x' = 0.7788(0.003) = 0.002336\text{ m}$.
  - Side $Y$: 2 wires ($d, e$) vertically spaced $5\text{ m}$ apart ($D_{de}=5\text{ m}$), $r_y = 0.60\text{ cm} = 0.006\text{ m} \implies r_y' = 0.7788(0.006) = 0.004673\text{ m}$.
  - Horizontal distance between $X$ and $Y$: $10\text{ m}$.
- **GMR of Side $X$ ($D_{sX}$):**
  $$D_{sX} = \left[(0.002336)^3 \times 5^4 \times 10^2\right]^{1/9} = \mathbf{0.4526\text{ m}}$$
- **GMR of Side $Y$ ($D_{sY}$):**
  $$D_{sY} = \left[(0.004673)^2 \times 5^2\right]^{1/4} = \mathbf{0.1529\text{ m}}$$
- **Mutual GMD ($D_m$):**
  - Distances: $D_{ad} = D_{be} = 10\text{ m}$; $D_{ae} = D_{bd} = D_{ce} = \sqrt{10^2 + 5^2} = \sqrt{125}\text{ m}$; $D_{cd} = \sqrt{10^2 + 10^2} = \sqrt{200}\text{ m}$.
  $$D_m = \left(10 \times \sqrt{125} \times \sqrt{125} \times 10 \times \sqrt{200} \times \sqrt{125}\right)^{1/6} = \mathbf{11.2025\text{ m}}$$
- **Inductances:**
  - $L_X = 2 \times 10^{-7} \ln\left(\frac{11.2025}{0.4526}\right) = \mathbf{6.418 \times 10^{-7}\text{ H/m}}$
  - $L_Y = 2 \times 10^{-7} \ln\left(\frac{11.2025}{0.1529}\right) = \mathbf{8.589 \times 10^{-7}\text{ H/m}}$
  - $L_{\text{total}} = L_X + L_Y = \mathbf{1.501 \times 10^{-6}\text{ H/m}}$

#### 12. (p. 7, (b) [Q.2] — Topic-Wise PYQ, Series 15) Prove that, the inductance of a single phase two-wire line is $L = 4 \times 10^{-7} \ln \frac{D}{\sqrt{r_1' r_2'}}\text{ H/m}$; where symbols have their usual meaning.

→ *Exact duplicate of Q.9 above — see proof in Q.9.*

#### 13. (p. 17, Q.2 (b) — Odd Semester Exam 2023 (20 Series)) Show that, the inductance of a single phase two wire line is $L = 4 \times 10^{-7} \ln(D/r')\text{ H/m}$. *(Exact duplicate also on: p. 6, (b) (Topic-Wise PYQ, Series 20))*

→ *Special case of Q.9 above with identical conductors ($r_1' = r_2' = r'$) — see proof in Q.9.*

#### 14. (p. 27, Q.3 (a) — Odd Semester Exam 2017 (EEE 4141)) Prove that flux linkage due to single current carrying conductor is given by $\psi = \frac{\mu_0 I}{2\pi} \left[\frac{1}{4} + \int_r^\infty \frac{dx}{x}\right]$ where the symbols have their usual meaning.

- **Internal Flux Linkage (0 to $r$):**
  At radius $x < r$ inside a solid conductor carrying uniform current $I$, enclosed current is $I_x = I\frac{x^2}{r^2}$, so $H_x = \frac{Ix}{2\pi r^2}$ and $B_x = \frac{\mu_0 I x}{2\pi r^2}$.
  Differential flux $d\phi = B_x \, dx$ links only the fraction $\frac{x^2}{r^2}$ of the conductor:
  $$\psi_{\text{int}} = \int_0^r \frac{x^2}{r^2} \cdot \frac{\mu_0 I x}{2\pi r^2}\,dx = \frac{\mu_0 I}{2\pi r^4}\left[\frac{x^4}{4}\right]_0^r = \frac{\mu_0 I}{2\pi}\left(\frac{1}{4}\right)$$
- **External Flux Linkage ($r$ to $\infty$):**
  Outside the conductor ($x \ge r$), $B_x = \frac{\mu_0 I}{2\pi x}$ links the entire current $I$:
  $$\psi_{\text{ext}} = \int_r^\infty \frac{\mu_0 I}{2\pi x}\,dx = \frac{\mu_0 I}{2\pi}\int_r^\infty \frac{dx}{x}$$
- **Total Flux Linkage:**
  $$\psi = \psi_{\text{int}} + \psi_{\text{ext}} = \frac{\mu_0 I}{2\pi}\left[\frac{1}{4} + \int_r^\infty \frac{dx}{x}\right]$$

#### 15. (p. 27, Q.3 (b) — Odd Semester Exam 2017 (EEE 4141)) Prove that equivalent equilateral spacing for 3-phase line conductors is $d = \sqrt[3]{d_1 d_2 d_3}$, where the symbols have their usual meaning.

→ *Very similar to Q.8 above — equate $L_{\text{eq}} = 2 \times 10^{-7}\ln\frac{d}{D_s}$ for equilateral spacing $d$ to the average inductance $L_a = 2 \times 10^{-7}\ln\frac{(d_1 d_2 d_3)^{1/3}}{D_s}$ of a transposed unsymmetrical line, yielding $d = \sqrt[3]{d_1 d_2 d_3}$.*

#### 16. (p. 27, Q.3 (c) — Odd Semester Exam 2017 (EEE 4141)) **[figure Involved]** Find the inductance per phase per Km of double circuit 3-phase line shown in Figure-3 (c). The conductors are transposed and are of radius 0.75 cm each. The phase sequence is ABC.

![[attachments/fig_p27_q3_c.png]]

- **Given:** $r = 0.75\text{ cm} = 0.0075\text{ m} \implies r' = 0.7788(0.0075) = 0.005841\text{ m}$.
  - Coordinates: $a(-4, 8), b(-5, 4), c(-4, 0)$ and $c'(4, 8), b'(5, 4), a'(4, 0)$.
- **Self-GMD ($D_{s,\text{eq}}$):**
  - $D_{aa'} = D_{cc'} = \sqrt{8^2 + 8^2} = 11.3137\text{ m}$; $D_{bb'} = 10\text{ m}$.
  - $D_{sa} = D_{sc} = \sqrt{0.005841 \times 11.3137} = 0.2571\text{ m}$; $D_{sb} = \sqrt{0.005841 \times 10} = 0.2417\text{ m}$.
  - $D_{s,\text{eq}} = (0.2571 \times 0.2417 \times 0.2571)^{1/3} = \mathbf{0.2518\text{ m}}$
- **Mutual GMD ($D_{\text{eq}}$):**
  - $D_{ab} = D_{a'b'} = \sqrt{1^2 + 4^2} = \sqrt{17}\text{ m}$; $D_{ab'} = D_{a'b} = \sqrt{9^2 + 4^2} = \sqrt{97}\text{ m} \implies D_{AB} = (\sqrt{17}\sqrt{97})^{1/2} = 6.3724\text{ m}$.
  - By symmetry, $D_{BC} = 6.3724\text{ m}$.
  - $D_{ac} = D_{a'c'} = 8\text{ m}$; $D_{ac'} = D_{a'c} = 8\text{ m} \implies D_{AC} = 8.000\text{ m}$.
  - $D_{\text{eq}} = (6.3724 \times 6.3724 \times 8.000)^{1/3} = \mathbf{6.8744\text{ m}}$
- **Inductance per Phase per km:**
  $$L = 2 \times 10^{-7} \ln\left(\frac{6.8744}{0.2518}\right) \times 10^3 = \mathbf{0.6614\text{ mH/km}}$$

#### 17. (p. 31, Q.2 — Class Test: 04, EEE 3111) Find the inductance of a single-phase two wire line with necessary explanations and derivations.

→ *Very similar to Q.9 above — see derivation in Q.9.*

#### 18. (p. 32, Q.1 (a) — EEE 3111, CT-3) Analyze the concept of inductance in transmission lines by answering the following: (a) Concept and Importance of Inductance: i) Define inductance in the context of transmission lines. ii) Explain why inductance is important in the operation of power transmission systems.

- **(i) Definition:** Inductance ($L = \psi / I$) is the magnetic flux linkage per unit current produced by current flowing in the line conductors (both internal flux within the conductor and external flux between conductors).
- **(ii) Importance:**
  1. Dominates series impedance ($X_L = 2\pi f L \gg R$), governing **voltage drop** and **voltage regulation**.
  2. Limits **maximum power transfer** ($P_{\max} = \frac{V_S V_R}{X_L}$) and **steady-state stability**.
  3. Influences **fault current** magnitudes and **surge impedance** ($Z_c = \sqrt{L/C}$).

#### 19. (p. 32, Q.1 (b) — EEE 3111, CT-3) Inductance of a 3-Phase Line with Unsymmetrical Spacing: i) Explain the concept of transposition in transmission lines and its role in inductance. ii) Derive the formula for the inductance of a 3-phase overhead transmission line with unsymmetrical conductor spacing.

→ *See Q.10 (transposition) and Q.8 (derivation of $L_a = 2 \times 10^{-7}\ln(D_{\text{eq}}/D_s)$).*

#### 20. (p. 32, Q.1 (c) — EEE 3111, CT-3) Impact of Bundled Conductors on Line Inductance: i) Discuss how using bundled conductors affects the inductance and capacitance of transmission lines. ii) Explain why these changes are beneficial for the performance of the transmission system. iii) Explain how bundled conductors help reduce the voltage gradient around the conductors.

- **(i) Effect on $L$ and $C$:** Bundling increases the effective GMR ($D_s^b = \sqrt{D_s \cdot d}$), which **decreases inductance $L$** and **increases capacitance $C$**.
- **(ii) System Performance Benefits:**
  1. Lower $X_L$ increases **maximum power transfer capability** ($P_{\max} \propto 1/X_L$) and improves **transient stability**.
  2. Lower surge impedance ($Z_c = \sqrt{L/C}$) raises the **Surge Impedance Loading (SIL)**.
  3. Lower $X_L$ reduces reactive voltage drop ($IX_L$) and improves voltage regulation.
- **(iii) Voltage Gradient Reduction:** Splitting one large conductor into $n$ subconductors spaced apart distributes the charge over a larger effective perimeter, reducing the maximum surface electric field ($E_{\max}$), which raises the critical disruptive voltage $V_d$ and suppresses **corona loss** and radio interference.

#### 21. (p. 34, Q.1 — EEE 3211, CT-4 (A sec)) **[figure Involved]** Calculate the GMR of each of the conductors shown in following figure in terms of the radius r of an individual strand.

![[attachments/fig_p34_q1.png]]

*(Using $r' = 0.7788\,r$ for each individual strand):*
- **(a) 4 strands in a square** (side $2r$, diagonal $2\sqrt{2}\,r$):
  $$D_{s(a)} = \left[(r')^4 (2r)^8 (2\sqrt{2}\,r)^4\right]^{1/16} = \mathbf{1.7229\,r}$$
- **(b) 4 strands in a diamond** (adjacent $2r$, horizontal $2r$, vertical $2\sqrt{3}\,r$):
  $$D_{s(b)} = \left[(r')^4 (2r)^{10} (2\sqrt{3}\,r)^2\right]^{1/16} = \mathbf{1.6922\,r}$$
- **(c) 3 strands in a vertical line** (adjacent $2r$, outer $4r$):
  $$D_{s(c)} = \left[(r')^3 (2r)^4 (4r)^2\right]^{1/9} = \mathbf{1.7037\,r}$$
- **(d) 6 strands in a triangle** (3-2-1 equilateral stack, side $2r$):
  - Pairwise distances: 9 pairs at $2r$, 3 pairs at $2\sqrt{3}\,r$, 3 pairs at $4r$ (each counted twice in the $6^2=36$ product):
  $$D_{s(d)} = \left[(r')^6 (2r)^{18} (2\sqrt{3}\,r)^6 (4r)^6\right]^{1/36} = \mathbf{2.1023\,r}$$

#### 22. (p. 34, Q.2 — EEE 3211, CT-4 (A sec)) Calculate the inductance of single phase two wire line.

→ *Very similar to Q.9 above — see derivation in Q.9.*

---

### **Capacitance, Image Conductors & Effect of Earth**

> [!abstract]- Core Concepts: Capacitance, Image Conductors & Effect of Earth
> - **1-Phase Two-Wire Line:**
>   $$C_{ab} = \frac{\pi\varepsilon_0}{\ln(D/r)}\text{ F/m (line-to-line)}, \qquad C_n = 2 C_{ab} = \frac{2\pi\varepsilon_0}{\ln(D/r)}\text{ F/m (line-to-neutral)}$$
> - **3-Phase Transposed Line ($D_{\text{eq}} = \sqrt[3]{D_1 D_2 D_3}$):**
>   $$C_n = \frac{2\pi\varepsilon_0}{\ln(D_{\text{eq}}/r)}\text{ F/m/phase}$$
> - **Method of Images (Effect of Earth):** Earth is modeled as an equipotential plane at $0\text{ V}$ by placing an equal and opposite image charge $-q$ at depth $h$ below ground (total distance $2h$ from conductor at height $h$). For a 1-$\phi$ line at height $h$ above ground with spacing $D$:
>   $$C_{ab} = \frac{\pi\varepsilon_0}{\ln\left(\frac{D}{r\sqrt{1 + D^2/(4h^2)}}\right)} \quad \text{(earth slightly increases } C \text{)}$$

#### 23. (p. 6, (c) — Topic-Wise PYQ, Series 21) Explain the effect of the earth on the capacitance of a single phase line.

- The earth acts as a large conducting equipotential plane ($V = 0$) beneath the overhead conductors, distorting the electric field lines.
- Using the **method of images**, each conductor at height $h$ carrying $+q$ has an image conductor at depth $h$ carrying $-q$.
- Including image charges in the potential difference $V_{ab}$ (between $a$ at $+q$, $b$ at $-q$, image $a'$ at $-q$, image $b'$ at $+q$, where distance $D_{aa'} = D_{bb'} = 2h$ and $D_{ab'} = D_{ba'} = \sqrt{D^2 + 4h^2}$):
  $$V_{ab} = \frac{q}{\pi\varepsilon_0}\left[\ln\left(\frac{D}{r}\right) - \ln\left(\frac{\sqrt{D^2 + 4h^2}}{2h}\right)\right] = \frac{q}{\pi\varepsilon_0}\ln\left(\frac{D}{r\sqrt{1 + D^2/(4h^2)}}\right)$$
  $$C_{ab} = \frac{q}{V_{ab}} = \frac{\pi\varepsilon_0}{\ln\left(\frac{D}{r} \cdot \frac{2h}{\sqrt{4h^2 + D^2}}\right)} = \frac{\pi\varepsilon_0}{\ln\left(\frac{D}{r\sqrt{1 + D^2/(4h^2)}}\right)}\text{ F/m}$$
- Because $\sqrt{1 + D^2/(4h^2)} > 1$, the denominator decreases, meaning **the presence of earth increases the line capacitance** (though the effect is small when $h \gg D$).

#### 24. (p. 7, Q.3 (a) — Topic-Wise PYQ, Series 18) **[figure Involved]** Calculate the capacitance of a three phase line with unsymmetrical spacing which is shown in fig. 3a.

![[attachments/fig_p07_q3_a.png]]

- For a transposed 3-$\phi$ line with unsymmetrical spacings $D_{12}, D_{23}, D_{31}$ and conductor radius $r$ (assuming balanced charges $q_a + q_b + q_c = 0$):
  - Potential of phase $a$ to neutral in the 3 transposition positions:
    $$V_{an1} = \frac{1}{2\pi\varepsilon_0}\left(q_a\ln\frac{1}{r} + q_b\ln\frac{1}{D_{12}} + q_c\ln\frac{1}{D_{31}}\right)$$
    $$V_{an2} = \frac{1}{2\pi\varepsilon_0}\left(q_a\ln\frac{1}{r} + q_b\ln\frac{1}{D_{23}} + q_c\ln\frac{1}{D_{12}}\right)$$
    $$V_{an3} = \frac{1}{2\pi\varepsilon_0}\left(q_a\ln\frac{1}{r} + q_b\ln\frac{1}{D_{31}} + q_c\ln\frac{1}{D_{23}}\right)$$
  - Average voltage of phase $a$ to neutral over the 3 sections (using $q_b + q_c = -q_a$ and $D_{\text{eq}} = (D_{12}D_{23}D_{31})^{1/3}$):
    $$V_{an} = \frac{V_{an1} + V_{an2} + V_{an3}}{3} = \frac{1}{2\pi\varepsilon_0}\left[q_a \ln\frac{1}{r} + \frac{q_b + q_c}{3}\ln\frac{1}{D_{12}D_{23}D_{31}}\right] = \frac{q_a}{2\pi\varepsilon_0}\ln\frac{D_{\text{eq}}}{r}$$
  - Capacitance per phase to neutral:
    $$C_n = \frac{q_a}{V_{an}} = \frac{2\pi\varepsilon_0}{\ln\left(\frac{\sqrt[3]{D_{12}D_{23}D_{31}}}{r}\right)}\text{ F/m/phase}$$

#### 25. (p. 7, (b) — Topic-Wise PYQ, Series 17) What role does the capacitance play to classify the overhead transmission lines? Prove that per unit length capacitance between the conductors of a two-wire line is $C_{ab} = \frac{\pi \epsilon}{\ln(D/r)}\text{ ; where symbols have their usual meaning.}$

- **Role in Line Classification:**
  - **Short lines ($< 80\text{ km}$):** Shunt capacitance is negligible and omitted.
  - **Medium lines ($80\text{–}240\text{ km}$):** Shunt capacitance is significant and modeled as lumped parameters (Nominal T or $\pi$).
  - **Long lines ($> 240\text{ km}$):** Shunt capacitance is distributed uniformly along the entire line length.
- **Proof of $C_{ab}$:**
  For two parallel conductors $a$ ($+q$) and $b$ ($-q$) of radius $r$ separated by $D$ ($D \gg r$), the electric field at distance $x$ from $a$ along the line joining them is $E(x) = \frac{q}{2\pi\varepsilon x} + \frac{q}{2\pi\varepsilon(D - x)}$. Integrating from $x = r$ to $x = D - r$:
  $$V_{ab} = \int_r^{D-r} \frac{q}{2\pi\varepsilon}\left(\frac{1}{x} + \frac{1}{D-x}\right)dx = \frac{q}{2\pi\varepsilon}\left[\ln\frac{D-r}{r} + \ln\frac{D-r}{r}\right] \approx \frac{q}{\pi\varepsilon}\ln\left(\frac{D}{r}\right)$$
  $$C_{ab} = \frac{q}{V_{ab}} = \frac{\pi\varepsilon}{\ln(D/r)}\text{ F/m}$$

#### 26. (p. 7, (b) [2nd] — Topic-Wise PYQ, Series 15) Define image conductor. Prove that the capacitance to neutral for the two wire line is twice the line-to-line capacitance.

- **Image Conductor:** A fictitious conductor placed symmetrically below the earth's surface (at depth $h$ equal to the real conductor's height $h$ above ground) carrying an equal and opposite charge ($-q$) so that the earth plane remains at zero potential.
- **Proof ($C_n = 2 C_{ab}$):**
  In a two-wire line, the neutral plane is midway between conductors $a$ and $b$, so $V_{an} = V_{ab}/2$.
  $$C_{ab} = \frac{q}{V_{ab}}, \qquad C_n = \frac{q}{V_{an}} = \frac{q}{V_{ab}/2} = 2 C_{ab} = \frac{2\pi\varepsilon_0}{\ln(D/r)}\text{ F/m}$$

#### 27. (p. 18, Q.4 (a) — Odd Semester Exam 2023 (20 Series)) Define Image conductor. Explain the effect of the earth on the capacitance of a single-phase line. *(Exact duplicate also on: p. 6, Q.4 (a) (Topic-Wise PYQ, Series 20))*

→ *See Q.26 (definition of image conductor) and Q.23 (effect of earth on capacitance).*

#### 28. (p. 27, Q.4 (b) — Odd Semester Exam 2017 (EEE 4141)) Prove that capacitance from conductor to neutral is $C_1 = \frac{2\pi\varepsilon_0}{\log_e \frac{\sqrt[3]{D_1 D_2 D_3}}{r}}\text{ F/m}$ for 3-phase transposed line, where the symbols have their usual meaning.

→ *Exact duplicate of Q.24 above — see derivation in Q.24.*

---

### **Interference Between Power and Communication Lines**

> [!abstract]- Core Concepts: Interference Between Power and Communication Lines
> - **Electromagnetic (Inductive) Interference:** Current $I$ in power circuit $a\text{-}b$ induces a longitudinal EMF $E_m = j\omega M I$ in nearby communication circuit $c\text{-}d$:
>   $$M = 4 \times 10^{-7} \ln\sqrt{\frac{D_{ad} D_{bc}}{D_{ac} D_{bd}}}\text{ H/m}$$
> - **Electrostatic (Capacitive) Interference:** High voltage on power conductors induces potentials on parallel communication wires via mutual capacitance.
> - **Mitigation:** Transposition of both power and communication lines, increasing separation, or using shielded/underground cables.

#### 29. (p. 4–5, (c) — Topic-Wise PYQ, Series 21) **[figure Involved]** A single phase 60 Hz overhead power line is symmetrically supported on a horizontal cross-arm. Spacing between the centers of the conductors (assume a and b) is 2.5 m. A telephone line is also symmetrically supported on a horizontal cross-arm 1.8 m directly below the power line. Spacing between the centers of these conductors (assume c and d) is 1.0 m. The overall system is shown in the following figure. (i) Show that the mutual inductance per unit length between circuit a-b and circuit c-d is given by $4 \times 10^{-7} \ln \sqrt{\frac{D_{ad} D_{bc}}{D_{ac} D_{bd}}}$ Where symbols have their usual meanings. (ii) Compute the mutual inductance per kilometer between the power line and the telephone line.

![[attachments/fig_p05_q_c.png]]

- **(i) Derivation:**
  - Flux linking telephone loop $c\text{-}d$ due to $+I$ in conductor $a$: $\psi_{cd(a)} = 2 \times 10^{-7} I \ln\left(\frac{D_{ad}}{D_{ac}}\right)$.
  - Flux linking telephone loop $c\text{-}d$ due to $-I$ in conductor $b$: $\psi_{cd(b)} = -2 \times 10^{-7} I \ln\left(\frac{D_{bd}}{D_{bc}}\right) = 2 \times 10^{-7} I \ln\left(\frac{D_{bc}}{D_{bd}}\right)$.
  - Total mutual flux linkage per meter:
    $$\psi_{cd} = \psi_{cd(a)} + \psi_{cd(b)} = 2 \times 10^{-7} I \ln\left(\frac{D_{ad} D_{bc}}{D_{ac} D_{bd}}\right) = 4 \times 10^{-7} I \ln\sqrt{\frac{D_{ad} D_{bc}}{D_{ac} D_{bd}}}$$
  - Hence, mutual inductance per unit length:
    $$M = \frac{\psi_{cd}}{I} = 4 \times 10^{-7} \ln\sqrt{\frac{D_{ad} D_{bc}}{D_{ac} D_{bd}}}\text{ H/m}$$
- **(ii) Calculation:**
  - Horizontal offset between $a$ and $c$: $\frac{2.5 - 1.0}{2} = 0.75\text{ m}$; between $a$ and $d$: $\frac{2.5 + 1.0}{2} = 1.75\text{ m}$.
  - $D_{ac} = D_{bd} = \sqrt{0.75^2 + 1.8^2} = \mathbf{1.950\text{ m}}$
  - $D_{ad} = D_{bc} = \sqrt{1.75^2 + 1.8^2} = \mathbf{2.5105\text{ m}}$
  - Mutual inductance per km:
    $$M = 4 \times 10^{-7} \ln\left(\frac{2.5105}{1.950}\right) \times 10^3 = \mathbf{0.1011\text{ mH/km}}$$
