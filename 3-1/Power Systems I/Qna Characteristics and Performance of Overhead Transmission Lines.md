# EEE 3111 — Characteristics and Performance of Overhead Transmission Lines (QnA)

**Syllabus:** Representation of lines, The short and medium-length transmission line, Phasors diagrams, The long transmission line, Equivalent circuits, Characteristic impedance, Surge impedance, Experimental determination of ABCD constants, Power circle diagram, Transmission efficiency and voltage regulation, Ferranti effect, Transmission line transients, Travelling waves, reflections.

> **Questions:** [[Q Characteristics and Performance of Overhead Transmission Lines]]

---

### **Classification, Short, Medium & Long Transmission Lines (ABCD Constants, Efficiency & Regulation)**

> [!abstract]- Core Concepts: Classification, Short, Medium & Long Transmission Lines
> - **Line Classification (50 Hz):**
>   - **Short ($< 80\text{ km}$):** Shunt $Y$ neglected; $A=D=1,\; B=Z,\; C=0$.
>   - **Medium ($80\text{–}240\text{ km}$):** Lumped $Y$ (Nominal T or $\pi$):
>     - **Nominal T:** $A=D=1+\frac{YZ}{2},\; B=Z\left(1+\frac{YZ}{4}\right),\; C=Y$
>     - **Nominal $\pi$:** $A=D=1+\frac{YZ}{2},\; B=Z,\; C=Y\left(1+\frac{YZ}{4}\right)$
>   - **Long ($> 240\text{ km}$):** Distributed parameters ($\gamma = \sqrt{zy},\; Z_c = \sqrt{z/y}$):
>     $$A=D=\cosh(\gamma l), \qquad B=Z_c\sinh(\gamma l), \qquad C=\frac{1}{Z_c}\sinh(\gamma l)$$
> - **Two-Port Symmetry & Reciprocity:** $A = D$ and $AD - BC = 1$.
> - **Performance Metrics:**
>   $$\%\text{ Regulation} = \frac{|V_S|/|A| - |V_R|}{|V_R|} \times 100\%, \qquad \%\eta = \frac{P_R}{P_S} \times 100\%$$

#### 1. (p. 7–8, (a) — Topic-Wise PYQ, Series 21) A balanced 3-phase load of $30\text{ MW}$ is supplied at $132\text{ kV}$, $50\text{ Hz}$ and $0.85\text{ p.f.}$ lagging by means of a transmission line. The series impedance of a single conductor is $(20+j52)\ \Omega$ and the total phase neutral admittance is $315 \times 10^{-6}\text{ simen}$. Using nominal T method, determine- (i) A, B, C, and D constant of the line (ii) Sending end voltage (iii) Regulation of the line

- **Given:** $P_R = 30\text{ MW}$, $V_{R,L-L} = 132\text{ kV} \implies V_R = \frac{132}{\sqrt{3}} = 76.21\text{ kV}\angle 0^\circ$, $\cos\phi_R = 0.85\text{ lag}$ ($\phi_R = 31.79^\circ$), $Z = 20 + j52\ \Omega$, $Y = j315 \times 10^{-6}\text{ S}$.
- **(i) ABCD Constants (Nominal T):**
  - $YZ = (j315 \times 10^{-6})(20 + j52) = -0.01638 + j0.00630$
  - $A = D = 1 + \frac{YZ}{2} = 1 + (-0.00819 + j0.00315) = 0.9918 + j0.00315 = \mathbf{0.9918\angle 0.18^\circ}$
  - $B = Z\left(1 + \frac{YZ}{4}\right) = (20 + j52)(1 - 0.004095 + j0.001575) = (20 + j52)(0.9959 + j0.001575)$
    $$B = (19.918 - 0.0819) + j(0.0315 + 51.787) = 19.84 + j51.82 = \mathbf{55.49\angle 69.05^\circ\ \Omega}$$
  - $C = Y = j3.15 \times 10^{-4} = \mathbf{3.15 \times 10^{-4}\angle 90^\circ\text{ S}}$
- **(ii) Sending-End Voltage:**
  - Receiving-end current ($\phi_R = \cos^{-1}(0.85) = 31.79^\circ$ lag):
    $$|I_R| = \frac{30 \times 10^6}{\sqrt{3} \times 132 \times 10^3 \times 0.85} = 154.37\text{ A} \implies I_R = 154.37\angle -31.79^\circ\text{ A}$$
  - $A V_R = (0.9918\angle 0.18^\circ)(76210\angle 0^\circ) = 75586.5\angle 0.18^\circ\text{ V} = 75586.1 + j240.1\text{ V}$
  - $B I_R = (55.49\angle 69.05^\circ)(154.37\angle -31.79^\circ) = 8565.4\angle 37.26^\circ\text{ V} = 6816.7 + j5186.3\text{ V}$
  - $V_S = A V_R + B I_R = (75586.1 + 6816.7) + j(240.1 + 5186.3) = 82402.8 + j5426.4\text{ V} = 82.58\angle 3.77^\circ\text{ kV/phase}$
  - Line-to-line sending-end voltage: $V_{S,L-L} = \sqrt{3} \times 82.58 = \mathbf{143.03\text{ kV}}$
- **(iii) Voltage Regulation:**
  $$\%\text{Reg} = \frac{|V_S|/|A| - |V_R|}{|V_R|} \times 100\% = \frac{82.58/0.9918 - 76.21}{76.21} \times 100\% = \mathbf{9.25\%}$$

#### 2. (p. 9, b) — Topic-Wise PYQ, Series 18) For medium transmission lines, prove that $\vec{A} = \vec{D}$ and $\vec{A}\vec{D} - \vec{B}\vec{C} = 1$. Where symbols have their usual meanings. Consider nominal T-method.

- **Nominal T-Circuit:** Series impedance $Z$ is split into two halves ($Z/2$ each) on either side of the shunt admittance $Y$ at the midpoint.
  - Midpoint voltage: $V_C = V_R + I_R \frac{Z}{2}$
  - Shunt current: $I_C = Y V_C = Y V_R + \frac{YZ}{2} I_R$
  - Sending-end current: $I_S = I_R + I_C = Y V_R + \left(1 + \frac{YZ}{2}\right)I_R$
  - Sending-end voltage: $V_S = V_C + I_S \frac{Z}{2} = \left(1 + \frac{YZ}{2}\right)V_R + Z\left(1 + \frac{YZ}{4}\right)I_R$
- **Comparing with $V_S = A V_R + B I_R$ and $I_S = C V_R + D I_R$:**
  $$A = D = 1 + \frac{YZ}{2}, \qquad B = Z\left(1 + \frac{YZ}{4}\right), \qquad C = Y$$
  - Clearly, **$A = D$**.
  - **Checking $AD - BC$:**
    $$AD - BC = \left(1 + \frac{YZ}{2}\right)^2 - YZ\left(1 + \frac{YZ}{4}\right) = 1 + YZ + \frac{Y^2 Z^2}{4} - YZ - \frac{Y^2 Z^2}{4} = \mathbf{1}$$

#### 3. (p. 9, c) — Topic-Wise PYQ, Series 18) A $100\text{ km}$ long, three phase, $50\text{ Hz}$ transmission line has following constants: Resistance/phase/km=$0.1\ \Omega$, Reactance/phase/km=$0.5\ \Omega$, susceptance/phase/km=$10 \times 10^{-6}\text{ S}$. If the line supplies load of $20\text{ MW}$ at $0.9\text{ pf}$ lagging at $66\text{ kV}$ at the receiving end, calculate by nominal $\pi$-method: (i) Sending end power factor (ii) Regulation and (iii) Transmission efficiency.

- **Given:** $l = 100\text{ km}$, $Z = 100(0.1 + j0.5) = 10 + j50\ \Omega = 50.99\angle 78.69^\circ\ \Omega$, $Y = j100(10 \times 10^{-6}) = j0.001\text{ S}$, $V_R = \frac{66}{\sqrt{3}} = 38.105\text{ kV}\angle 0^\circ$, $\phi_R = \cos^{-1}(0.9) = 25.84^\circ\text{ lag}$, $I_R = \frac{20 \times 10^6}{\sqrt{3} \times 66 \times 10^3 \times 0.9} = 194.39\angle -25.84^\circ\text{ A}$.
- **ABCD Constants (Nominal $\pi$):**
  - $YZ = j0.001(10 + j50) = -0.05 + j0.01$
  - $A = D = 1 + \frac{YZ}{2} = 1 + (-0.025 + j0.005) = 0.975 + j0.005 = 0.9750\angle 0.29^\circ$
  - $B = Z = 10 + j50\ \Omega = 50.99\angle 78.69^\circ\ \Omega$
  - $C = Y\left(1 + \frac{YZ}{4}\right) = j0.001(0.9875 + j0.0025) = -2.5 \times 10^{-6} + j9.875 \times 10^{-4}\text{ S} = 9.875 \times 10^{-4}\angle 90.15^\circ\text{ S}$
- **Sending-End Voltage & Current:**
  - $A V_R = (0.9750\angle 0.29^\circ)(38105\angle 0^\circ) = 37153.0\angle 0.29^\circ\text{ V} = 37152.5 + j190.5\text{ V}$
  - $B I_R = (50.99\angle 78.69^\circ)(194.39\angle -25.84^\circ) = 9912.2\angle 52.85^\circ\text{ V} = 5986.3 + j7900.4\text{ V}$
  - $V_S = A V_R + B I_R = 43138.8 + j8090.9\text{ V} = 43.89\angle 10.62^\circ\text{ kV/phase}$ ($V_{S,L-L} = \sqrt{3} \times 43.89 = 76.02\text{ kV}$)
  - $C V_R = (9.875 \times 10^{-4}\angle 90.15^\circ)(38105\angle 0^\circ) = 37.63\angle 90.15^\circ\text{ A} = -0.10 + j37.63\text{ A}$
  - $D I_R = (0.9750\angle 0.29^\circ)(194.39\angle -25.84^\circ) = 189.54\angle -25.55^\circ\text{ A} = 171.00 - j81.74\text{ A}$
  - $I_S = C V_R + D I_R = 170.91 - j44.11\text{ A} = 176.51\angle -14.47^\circ\text{ A}$
- **Results:**
  - **(i) Sending-End Power Factor:** $\cos(\theta_{Vs} - \theta_{Is}) = \cos(10.62^\circ - (-14.47^\circ)) = \cos(25.09^\circ) = \mathbf{0.9056\text{ lagging}}$
  - **(ii) Regulation:** $\%\text{Reg} = \frac{43.89/0.9750 - 38.105}{38.105} \times 100\% = \mathbf{18.14\%}$
  - **(iii) Efficiency:** $P_S = 3 V_S I_S \cos\phi_S = 3(43.89\text{ kV})(176.51\text{ A})(0.9056) = 21.048\text{ MW} \implies \%\eta = \frac{20}{21.048} \times 100\% = \mathbf{95.02\%}$

#### 4. (p. 9, (c) — Topic-Wise PYQ, Series 17) A short 3-$\phi$ transmission line with an impedance of $(6+j8)\ \Omega$ per phase has sending and receiving end voltages of $120\text{ kV}$ and $110\text{ kV}$ respectively for some receiving end load at a p.f. of $0.9$ lagging. Determine (i) output power, and (ii) sending end power factor.

- **Given:** $R = 6\ \Omega$, $X = 8\ \Omega$, $V_S = \frac{120}{\sqrt{3}} = 69.282\text{ kV}$, $V_R = \frac{110}{\sqrt{3}} = 63.509\text{ kV}$, $\cos\phi_R = 0.9\text{ lag}$ ($\sin\phi_R = 0.4359$).
- **Find Load Current $I_R$:**
  Using $|V_S|^2 = \left[V_R + I_R(R\cos\phi_R + X\sin\phi_R)\right]^2 + \left[I_R(X\cos\phi_R - R\sin\phi_R)\right]^2$:
  - $R\cos\phi_R + X\sin\phi_R = 6(0.9) + 8(0.4359) = 5.4 + 3.4872 = 8.8871\ \Omega$
  - $X\cos\phi_R - R\sin\phi_R = 8(0.9) - 6(0.4359) = 7.2 - 2.6153 = 4.5847\ \Omega$
  - Substituting $V_S = 69282\text{ V}$ and $V_R = 63509\text{ V}$:
    $$(69282)^2 = (63509 + 8.8871\,I_R)^2 + (4.5847\,I_R)^2$$
    $$4.800 \times 10^9 = 4.0334 \times 10^9 + 1.1288 \times 10^6\,I_R + (78.981 + 21.019)I_R^2$$
    $$100\,I_R^2 + 1.1288 \times 10^6\,I_R - 7.667 \times 10^8 = 0$$
    $$I_R = \frac{-1.1288 \times 10^6 + \sqrt{(1.1288 \times 10^6)^2 - 4(100)(-7.667 \times 10^8)}}{2(100)} = 642.60\text{ A}$$
- **(i) Output Power:**
  $$P_{\text{out}} = \sqrt{3}\,V_{R,L-L}\,I_R\,\cos\phi_R = \sqrt{3}(110\text{ kV})(642.60\text{ A})(0.9) = \mathbf{110.19\text{ MW}}$$
- **(ii) Sending-End Power Factor:**
  - $I_R = 642.60\angle -25.84^\circ\text{ A}$, $Z = 6 + j8 = 10\angle 53.13^\circ\ \Omega$
  - $I_R Z = (642.60\angle -25.84^\circ)(10\angle 53.13^\circ) = 6426.0\angle 27.29^\circ\text{ V} = 5710.8 + j2946.1\text{ V}$
  - $V_S = 63509 + (5710.8 + j2946.1) = 69219.8 + j2946.1\text{ V} = 69.282\angle 2.44^\circ\text{ kV}$
  - $\phi_S = 2.44^\circ - (-25.84^\circ) = 28.28^\circ \implies \cos\phi_S = \mathbf{0.8807\text{ lagging}}$

#### 5. (p. 9, Q.8 (a) — Topic-Wise PYQ, Series 16) Explain with the aid of a phasor diagram, the effect of power factor upon the voltage drop in a transmission line.

- **Approximate Voltage Drop:** $\Delta V = |V_S| - |V_R| \approx I(R\cos\phi_R \pm X\sin\phi_R)$, where **$+$** is for **lagging p.f.** and **$-$** is for **leading p.f.**
  1. **Lagging Power Factor:** Both $IR\cos\phi_R$ and $IX\sin\phi_R$ add up, causing a **large positive voltage drop** ($V_S > V_R$) and positive regulation.
  2. **Unity Power Factor ($\sin\phi_R = 0$):** Voltage drop is small ($\approx IR$).
  3. **Leading Power Factor:** $IX\sin\phi_R$ opposes $IR\cos\phi_R$. When $X\sin\phi_R > R\cos\phi_R$, voltage drop becomes **negative** ($V_R > V_S$), giving negative regulation.

```text
  Lagging p.f.:                   Leading p.f.:
         Vs                              jIX
        /  \                            /   \
       /    jIX                   Vs---/-----IR
      /     /                      \
  Vr ──────► IR                 Vr ─┴──────────►
  (Vs > Vr)                     (Vr can exceed Vs)
```

#### 6. (p. 9, Q.8 (b) — Topic-Wise PYQ, Series 16) When the line parameters are considered as lumped parameters and distributed parameters in a power system. Briefly explain.

- **Lumped Parameters:** Used for **short ($<80\text{ km}$)** and **medium ($80\text{–}240\text{ km}$)** lines where line length is much smaller than the $50\text{ Hz}$ wavelength ($\lambda = 6000\text{ km}$). Total $R, L, C$ are concentrated as discrete circuit elements (Nominal T or $\pi$) with negligible error.
- **Distributed Parameters:** Used for **long lines ($>240\text{ km}$)** where $R, L, G, C$ are uniformly distributed along every infinitesimal element $dx$. Voltage and current vary continuously with distance, requiring hyperbolic/wave equations ($\cosh\gamma l, \sinh\gamma l$).

#### 7. (p. 9, Q.8 (c) — Topic-Wise PYQ, Series 16) Calculate the ABCD constants for nominal $\pi$-circuit model of a medium transmission line.

- In the **Nominal $\pi$ model**, total shunt admittance $Y$ is split equally into $Y/2$ at the receiving end and $Y/2$ at the sending end, with series impedance $Z$ in between:
  - Current through series branch: $I_Z = I_R + \frac{Y}{2}V_R$
  - Sending-end voltage: $V_S = V_R + I_Z Z = \left(1 + \frac{YZ}{2}\right)V_R + Z I_R$
  - Sending-end current: $I_S = I_Z + \frac{Y}{2}V_S = I_R + \frac{Y}{2}V_R + \frac{Y}{2}\left[\left(1 + \frac{YZ}{2}\right)V_R + Z I_R\right] = Y\left(1 + \frac{YZ}{4}\right)V_R + \left(1 + \frac{YZ}{2}\right)I_R$
- **Hence:**
  $$A = D = 1 + \frac{YZ}{2}, \qquad B = Z, \qquad C = Y\left(1 + \frac{YZ}{4}\right)$$

#### 8. (p. 9, Q.8 (d) — Topic-Wise PYQ, Series 16) A three-phase, $50\text{ Hz}$, transmission line, $100\text{ Km}$ long delivers $36\text{ MW}$ at $0.8\text{ pf.}$ Lagging at $60\text{ kV}$ (phase). The line constants per conductor are $R = 2.5\ \Omega$, $L = 0.1\text{ H}$, $C = 0.25\ \mu\text{F}$. Shunt leakage may be neglected. Determine the voltage, current, power factor, active power and reactive voltamperes at the sending end. Also, determine the efficiency and regulation of the line. Use nominal $\pi$-method.

- **Given:** $V_R = 60\text{ kV}\angle 0^\circ$ (phase), $\phi_R = \cos^{-1}(0.8) = 36.87^\circ\text{ lag}$, $I_R = \frac{36 \times 10^6}{3 \times 60 \times 10^3 \times 0.8} = 250\angle -36.87^\circ\text{ A}$.
  - $Z = 2.5 + j2\pi(50)(0.1) = 2.5 + j31.416\ \Omega = 31.515\angle 85.45^\circ\ \Omega$
  - $Y = j2\pi(50)(0.25 \times 10^{-6}) = j7.854 \times 10^{-5}\text{ S}$
- **Nominal $\pi$ Constants:**
  - $YZ = (j7.854 \times 10^{-5})(2.5 + j31.416) = -0.002467 + j0.000196$
  - $A = D = 1 + \frac{YZ}{2} = 0.9988 + j0.0001 = 0.9988\angle 0.006^\circ$
  - $B = Z = 2.5 + j31.416\ \Omega = 31.515\angle 85.45^\circ\ \Omega$
  - $C = Y\left(1 + \frac{YZ}{4}\right) = j7.854 \times 10^{-5}(0.99938 + j0.00005) = -3.86 \times 10^{-9} + j7.849 \times 10^{-5}\text{ S} = 7.849 \times 10^{-5}\angle 90.00^\circ\text{ S}$
- **Sending-End Quantities:**
  - $A V_R = (0.9988\angle 0.006^\circ)(60000\angle 0^\circ) = 59926.0\angle 0.006^\circ\text{ V} = 59926.0 + j5.9\text{ V}$
  - $B I_R = (31.515\angle 85.45^\circ)(250\angle -36.87^\circ) = 7878.8\angle 48.58^\circ\text{ V} = 5212.4 + j5908.2\text{ V}$
  - **Voltage:** $V_S = A V_R + B I_R = 65138.4 + j5914.1\text{ V} = \mathbf{65.41\angle 5.19^\circ\text{ kV/phase}}$ ($\sqrt{3}\times 65.41 = 113.29\text{ kV}$ L-L)
  - $C V_R = (7.849 \times 10^{-5}\angle 90.00^\circ)(60000\angle 0^\circ) = 4.71\angle 90.00^\circ\text{ A} = 0 + j4.71\text{ A}$
  - $D I_R = (0.9988\angle 0.006^\circ)(250\angle -36.87^\circ) = 249.69\angle -36.86^\circ\text{ A} = 199.77 - j149.80\text{ A}$
  - **Current:** $I_S = C V_R + D I_R = 199.77 - j145.09\text{ A} = \mathbf{246.89\angle -35.99^\circ\text{ A}}$
  - **Power Factor:** $\phi_S = 5.19^\circ - (-35.99^\circ) = 41.18^\circ \implies \cos(41.18^\circ) = \mathbf{0.7527\text{ lagging}}$
  - **Active Power:** $P_S = 3 V_S I_S \cos\phi_S = 3(65.406\text{ kV})(246.89\text{ A})(0.7527) = \mathbf{36.46\text{ MW}}$
  - **Reactive Power:** $Q_S = 3 V_S I_S \sin\phi_S = 3(65.406\text{ kV})(246.89\text{ A})\sin(41.18^\circ) = \mathbf{31.90\text{ MVAR}}$
- **Efficiency & Regulation:**
  - **Efficiency:** $\%\eta = \frac{36}{36.46} \times 100\% = \mathbf{98.73\%}$
  - **Regulation:** $\%\text{Reg} = \frac{65.41/0.9988 - 60}{60} \times 100\% = \mathbf{9.15\%}$

#### 9. (p. 9, Q.4 (a) — Topic-Wise PYQ, Series 15) Transmission line is a perfect example of passive, linear and bilateral network. –Explain.

- **Passive:** Contains only $R, L, C, G$ elements; it has no internal energy sources and cannot amplify power.
- **Linear:** Its $R, L, C, G$ parameters remain constant independent of voltage and current magnitudes (superposition holds).
- **Bilateral:** Its electrical characteristics and $ABCD$ parameters are identical regardless of the direction of power flow ($S \to R$ or $R \to S$, so $A = D$).

#### 10. (p. 9, Q.4 (b) — Topic-Wise PYQ, Series 15) Express the input voltage and input current in terms of output voltage and output current for a long transmission line. Hence prove that $\vec{A} = \vec{D}$ and $\vec{A}\vec{D} - \vec{B}\vec{C} = 1$; where symbols have their usual meaning.

- **Long Line Equations** (characteristic impedance $Z_c = \sqrt{z/y}$, propagation constant $\gamma = \sqrt{zy}$, length $l$):
  $$V_S = \cosh(\gamma l)\,V_R + Z_c\sinh(\gamma l)\,I_R$$
  $$I_S = \frac{1}{Z_c}\sinh(\gamma l)\,V_R + \cosh(\gamma l)\,I_R$$
- **Hence:** $A = D = \cosh(\gamma l)$, $B = Z_c\sinh(\gamma l)$, $C = \frac{1}{Z_c}\sinh(\gamma l)$.
  - Clearly, **$A = D$**.
  - **Checking $AD - BC$:**
    $$AD - BC = \cosh^2(\gamma l) - \left(Z_c\sinh(\gamma l)\right)\left(\frac{1}{Z_c}\sinh(\gamma l)\right) = \cosh^2(\gamma l) - \sinh^2(\gamma l) = \mathbf{1}$$

#### 11. (p. 9, Q.4 (c) — Topic-Wise PYQ, Series 15) A 3-$\phi$, $50\text{ Hz}$ overhead transmission line $100\text{ km}$ long has the following constants: Resistance/km/phase=$0.1\ \Omega$, inductive reactance/km/phase=$0.2\ \Omega$, capacitive susceptance/km/phase=$0.04 \times 10^{-4}\text{ Siemens}$. Determine (i) the sending end current, (ii) sending end voltage, (iii) sending end power factor and (iv) transmission efficiency when supplying a balanced load of $10,000\text{ kW}$ at $66\text{ kV}$, pf $0.8$ lagging. Use nominal T method.

- **Given:** $Z = 100(0.1 + j0.2) = 10 + j20\ \Omega$, $Y = j100(0.04 \times 10^{-4}) = j4 \times 10^{-4}\text{ S}$, $V_R = \frac{66}{\sqrt{3}} = 38.105\text{ kV}\angle 0^\circ$, $I_R = \frac{10 \times 10^6}{\sqrt{3} \times 66 \times 10^3 \times 0.8} = 109.35\angle -36.87^\circ\text{ A}$.
- **Nominal T Constants:**
  - $YZ = (j4 \times 10^{-4})(10 + j20) = -0.008 + j0.004$
  - $A = D = 1 + \frac{YZ}{2} = 0.996 + j0.002 = 0.9960\angle 0.12^\circ$
  - $B = Z\left(1 + \frac{YZ}{4}\right) = (10 + j20)(0.998 + j0.001) = 9.96 + j19.97\ \Omega = 22.32\angle 63.49^\circ\ \Omega$
  - $C = Y = j4 \times 10^{-4}\text{ S} = 4 \times 10^{-4}\angle 90^\circ\text{ S}$
- **Results:**
  - **(i) Sending-End Current:**
    - $C V_R = (4 \times 10^{-4}\angle 90^\circ)(38105\angle 0^\circ) = 15.24\angle 90^\circ\text{ A} = 0 + j15.24\text{ A}$
    - $D I_R = (0.9960\angle 0.12^\circ)(109.35\angle -36.87^\circ) = 108.91\angle -36.75^\circ\text{ A} = 87.26 - j65.17\text{ A}$
    - $I_S = C V_R + D I_R = 87.26 - j49.93\text{ A} = \mathbf{100.53\angle -29.78^\circ\text{ A}}$
  - **(ii) Sending-End Voltage:**
    - $A V_R = (0.9960\angle 0.12^\circ)(38105\angle 0^\circ) = 37952.8\angle 0.12^\circ\text{ V} = 37952.7 + j76.2\text{ V}$
    - $B I_R = (22.32\angle 63.49^\circ)(109.35\angle -36.87^\circ) = 2440.2\angle 26.62^\circ\text{ V} = 2181.5 + j1093.5\text{ V}$
    - $V_S = A V_R + B I_R = 40134.2 + j1169.7\text{ V} = 40.15\angle 1.67^\circ\text{ kV/phase} \implies V_{S,L-L} = \sqrt{3} \times 40.15 = \mathbf{69.54\text{ kV}}$
  - **(iii) Sending-End Power Factor:** $\cos(1.67^\circ - (-29.78^\circ)) = \cos(31.45^\circ) = \mathbf{0.8531\text{ lagging}}$
  - **(iv) Efficiency:** $P_S = 3 V_S I_S \cos\phi_S = 3(40.151\text{ kV})(100.53\text{ A})(0.8531) = 10.331\text{ MW} \implies \%\eta = \frac{10}{10.331} \times 100\% = \mathbf{96.80\%}$

#### 12. (p. 17, Q.3 (a) — Odd Semester Exam 2023 (20 Series)) Discuss the short, medium and long transmission lines. *(Exact duplicate also on: p. 8, Q.3 (a) (Topic-Wise PYQ, Series 20))*

| Type | Length ($50\text{ Hz}$) | Operating Voltage | Modeling |
|------|--------------------------|-------------------|----------|
| **Short** | $< 80\text{ km}$ | $< 20\text{ kV}$ | Lumped $R$ and $L$ only; shunt $C$ neglected |
| **Medium** | $80\text{–}240\text{ km}$ | $20\text{–}100\text{ kV}$ | Lumped $R, L, C$ (End-Condenser, Nominal T, or Nominal $\pi$) |
| **Long** | $> 240\text{ km}$ | $> 100\text{ kV}$ | Uniformly distributed $R, L, G, C$ (hyperbolic $ABCD$ equations) |

#### 13. (p. 17, Q.3 (b) — Odd Semester Exam 2023 (20 Series)) Identify the limitations of end condenser method for the solution of medium transmission lines. An $11\text{ KV}$, 3-phase transmission line has a resistance of $1.5\ \Omega$ and reactance of $4\ \Omega$ per phase. Calculate the percentage regulation and efficiency of the line when a total load of $5000\text{ KVA}$ at $0.8$ lagging power factor is supplied at $11\text{ KV}$ at the distant end. *(Exact duplicate also on: p. 8, (b) [Q.3] (Topic-Wise PYQ, Series 20))*

- **Limitations of End-Condenser Method:**
  1. Concentrates the entire line capacitance at the receiving end, which is physically unrealistic and overestimates the charging current effect.
  2. Gives considerable error ($A \neq D$ and $AD - BC = 1$, asymmetric network) for lines longer than $\approx 150\text{ km}$.
- **Calculation (Short Line):**
  - $V_R = \frac{11000}{\sqrt{3}} = 6350.85\text{ V}\angle 0^\circ$, $\phi_R = \cos^{-1}(0.8) = 36.87^\circ\text{ lag}$, $I_R = \frac{5000 \times 10^3}{\sqrt{3} \times 11000} = 262.43\angle -36.87^\circ\text{ A}$.
  - $Z = 1.5 + j4 = 4.272\angle 69.44^\circ\ \Omega$
  - $I_R Z = (262.43\angle -36.87^\circ)(4.272\angle 69.44^\circ) = 1121.1\angle 32.57^\circ\text{ V} = 944.8 + j603.6\text{ V}$
  - $V_S = V_R + I_R Z = (6350.85 + 944.8) + j603.6 = 7295.6 + j603.6\text{ V} = 7320.5\angle 4.73^\circ\text{ V/phase}$
  - **Regulation:** $\%\text{Reg} = \frac{7320.5 - 6350.85}{6350.85} \times 100\% = \mathbf{15.27\%}$
  - **Efficiency:** $P_{\text{out}} = 5000 \times 0.8 = 4000\text{ kW}$, $P_{\text{loss}} = 3 I_R^2 R = 3(262.43)^2(1.5) = 309.9\text{ kW}$
    $$\%\eta = \frac{4000}{4000 + 309.9} \times 100\% = \mathbf{92.81\%}$$

#### 14. (p. 17, Q.3 (c) — Odd Semester Exam 2023 (20 Series)) Prove that for long transmission lines the sending end voltage and sending end current expressions are,
$$V_s = V_R\cosh\sqrt{YZ} + I_R\sqrt{Z/Y}\sinh\sqrt{YZ}$$
$$I_s = V_R\sqrt{Y/Z}\sinh\sqrt{YZ} + I_R\cosh\sqrt{YZ}$$
Where symbols have their usual meanings. *(Exact duplicate also on: p. 8, (c) [Q.3] (Topic-Wise PYQ, Series 20))*

- Consider an elemental section $dx$ at distance $x$ from the receiving end with series impedance $z\,dx$ and shunt admittance $y\,dx$:
  $$\frac{dV}{dx} = z I, \qquad \frac{dI}{dx} = y V \implies \frac{d^2V}{dx^2} = yz V = \gamma^2 V$$
- General solution ($Z_c = \sqrt{z/y} = \sqrt{Z/Y}$, $\gamma = \sqrt{zy}$, $\gamma l = \sqrt{YZ}$):
  $$V(x) = C_1 e^{\gamma x} + C_2 e^{-\gamma x}, \qquad I(x) = \frac{1}{Z_c}(C_1 e^{\gamma x} - C_2 e^{-\gamma x})$$
- Applying boundary conditions at $x = 0$ ($V = V_R, I = I_R$) gives $C_1 = \frac{V_R + Z_c I_R}{2}$ and $C_2 = \frac{V_R - Z_c I_R}{2}$.
- Substituting at $x = l$ ($V = V_S, I = I_S$) and using $\cosh\theta = \frac{e^\theta + e^{-\theta}}{2}$, $\sinh\theta = \frac{e^\theta - e^{-\theta}}{2}$:
  $$V_S = V_R\cosh\sqrt{YZ} + I_R\sqrt{Z/Y}\sinh\sqrt{YZ}$$
  $$I_S = V_R\sqrt{Y/Z}\sinh\sqrt{YZ} + I_R\cosh\sqrt{YZ}$$

#### 15. (p. 18, Q.4 (b) — Odd Semester Exam 2023 (20 Series)) A $132\text{ KV}$, $50\text{ Hz}$, 3-phase transmission line delivers a load of $50\text{ MW}$ at $0.8\text{ p.f.}$ lagging at the receiving end. The generalized constants of the transmission line are: $A = D = 0.95\angle 1.4^\circ$; $B = 96\angle 78^\circ$; $C = 0.0015\angle 90^\circ$; (i) Using the nominal T method, find the regulation of the line and charging current. (ii) Another $132\text{ KV}$, $50\text{ Hz}$, a 3-phase line has a regulation of $40\%$; which is good to use? *(Exact duplicate also on: p. 8–9, (b) (Topic-Wise PYQ, Series 20))*

- **Given:** $V_R = \frac{132}{\sqrt{3}} = 76.21\text{ kV}\angle 0^\circ$, $I_R = \frac{50 \times 10^6}{\sqrt{3} \times 132 \times 10^3 \times 0.8} = 273.37\angle -36.87^\circ\text{ A}$.
- **(i) Regulation & Charging Current:**
  - $A V_R = (0.95\angle 1.4^\circ)(76210\angle 0^\circ) = 72399.7\angle 1.40^\circ\text{ V} = 72378.1 + j1768.9\text{ V}$
  - $B I_R = (96\angle 78^\circ)(273.37\angle -36.87^\circ) = 26243.2\angle 41.13^\circ\text{ V} = 19766.8 + j17262.0\text{ V}$
  - $V_S = A V_R + B I_R = 92145.0 + j19030.9\text{ V} = 94.09\angle 11.67^\circ\text{ kV/phase}$ ($162.97\text{ kV}$ L-L)
  - **Regulation:** $\%\text{Reg} = \frac{94.09/0.95 - 76.21}{76.21} \times 100\% = \mathbf{29.96\%}$
  - **Charging Current:** Under no-load ($I_R = 0$), $I_C = C V_R = (0.0015\angle 90^\circ)(76210) = \mathbf{114.32\angle 90^\circ\text{ A}}$. Under load, $I_S = C V_R + D I_R = (0 + j114.32) + (259.70\angle -35.47^\circ) = 211.50 - j36.38\text{ A} = 214.61\angle -9.76^\circ\text{ A}$, and $|I_S - I_R| = |(211.50 - j36.38) - (218.70 - j164.02)| = |-7.20 + j127.64| = \mathbf{127.84\text{ A}}$.
- **(ii) Comparison:** The **first line ($29.96\%$ regulation)** is better than the second line ($40\%$ regulation) because lower voltage regulation means smaller voltage variation between no-load and full-load.

#### 16. (p. 33, 1. — CT 4 (B)) What is the justification in neglecting line capacitance in short transmission lines ?

- For short lines ($< 80\text{ km}$), the total shunt capacitance is very small, and operating voltages are relatively low ($< 20\text{ kV}$). Consequently, the charging current ($I_C = 2\pi f C V$) is negligible compared to the load current and has almost no effect on voltage drop or efficiency.

#### 17. (p. 33, 2. — CT 4 (B)) phasor diagram of Nominal phi method

- In the **Nominal $\pi$ method**, $I_R$ lags $V_R$ by $\phi_R$:
  1. $I_{C1} = V_R (j\omega C/2)$ leads $V_R$ by $90^\circ$.
  2. Series line current: $I_L = I_R + I_{C1}$.
  3. Sending-end voltage: $V_S = V_R + I_L R + j I_L X_L$.
  4. $I_{C2} = V_S (j\omega C/2)$ leads $V_S$ by $90^\circ$.
  5. Sending-end current: $I_S = I_L + I_{C2}$.

```text
          Vs
         /|
        / | jIL*XL
       /  |
      /   └─ IL*R
     /
  Vr ──────────────► (Reference)
     \
      \  IC1 (leads Vr by 90°)
       \
        └─► IR (lags Vr by φr)
```

#### 18. (p. 33, 3. — CT 4 (B)) A long transmission line is open circuited at the receiving end. Will there be any current in the line at the sending end ? Explain your answer.

- **Yes.** Even with the receiving end open-circuited ($I_R = 0$), the distributed shunt capacitance along the line draws a **capacitive charging current** from the sending end:
  $$I_S = C V_R = \frac{V_R}{Z_c}\sinh(\gamma l) \neq 0$$
  This charging current leads the voltage by $\approx 90^\circ$ and causes the receiving-end voltage to rise above the sending-end voltage (Ferranti effect).

#### 19. (p. 33, 4. — CT 4 (B)) Math

*(Note: The numerical problem statement was not printed in the source PYQ sheet (`Math`). For CT-4 short/medium-line numericals, use $V_S = A V_R + B I_R$, $I_S = C V_R + D I_R$, $\%\text{Reg} = \frac{|V_S|/|A| - |V_R|}{|V_R|}\times 100\%$, and $\%\eta = \frac{P_R}{P_S}\times 100\%$.)*

---

### **Power Circle Diagram**

> [!abstract]- Core Concepts: Power Circle Diagram
> - **Receiving-End Power Circle (3-Phase, Line-to-Line $V_S, V_R$ in kV):**
>   - **Center $C_r$:** Distance $OC_r = \frac{|A| V_R^2}{|B|}$ MVA at angle $(\beta - \alpha)$ in the 3rd quadrant:
>     $$C_r = \left(-\frac{|A|V_R^2}{|B|}\cos(\beta - \alpha),\; -\frac{|A|V_R^2}{|B|}\sin(\beta - \alpha)\right)$$
>   - **Radius:** $R_r = \frac{V_S V_R}{|B|}$ MVA.
>   - **Maximum Power Transfer:** $P_{R,\max} = \frac{V_S V_R}{|B|} - \frac{|A|V_R^2}{|B|}\cos(\beta - \alpha)$ MW (at $\delta = \beta$).

#### 20. (p. 17, Q.2 (a) — Odd Semester Exam 2023 (20 Series)) **[figure Involved]** The following figure represents the power diagram of a three phase line. The constants of the line are $A = D = 0.9\angle 2^\circ$; $B = 140\angle 70^\circ$; ohms per phase. The line delivers $60\text{ MVA}$ at $132\text{ KV}$ and $0.8\text{ p.f.}$ lagging. Find the followings: (i) Complete the diagram considering $OC_r = 2.8\text{ cm}$. (ii) The maximum power that can be delivered. (iii) Receiving end real and reactive power. *(Exact duplicate also on: p. 8, Q.2 (a) (Topic-Wise PYQ, Series 20))*

![[attachments/fig_p18_q2_a.png]]

- **Given:** $A = 0.9\angle 2^\circ$ ($\alpha = 2^\circ$), $B = 140\angle 70^\circ\ \Omega$ ($\beta = 70^\circ$), $S_R = 60\text{ MVA}$, $V_R = 132\text{ kV}$, $\cos\phi_R = 0.8\text{ lag}$ ($\phi_R = 36.87^\circ$).
- **(iii) Receiving-End Real & Reactive Power:**
  $$P_R = 60 \times 0.8 = \mathbf{48\text{ MW}}, \qquad Q_R = 60 \times 0.6 = \mathbf{36\text{ MVAR (lagging)}}$$
- **(i) Completing the Diagram ($OC_r = 2.8\text{ cm}$):**
  - Magnitude of $OC_r$: $OC_r = \frac{|A| V_R^2}{|B|} = \frac{0.9 \times 132^2}{140} = 112.01\text{ MVA}$
  - **Scale:** $\frac{112.01\text{ MVA}}{2.8\text{ cm}} = \mathbf{40.0\text{ MVA/cm}}$
  - Angle of $OC_r$ below negative MW axis: $\beta - \alpha = 70^\circ - 2^\circ = 68^\circ$.
  - Plot operating point $M$ at $(P_R = 48\text{ MW}, Q_R = +36\text{ MVAR}) \equiv (1.2\text{ cm}, 0.9\text{ cm})$ in the 1st quadrant; distance $C_r M$ gives the circle radius $R_r$:
    - Calculating $V_S$:
      - $V_R = \frac{132}{\sqrt{3}} = 76.21\text{ kV}\angle 0^\circ$, $I_R = \frac{60 \times 10^6}{\sqrt{3} \times 132 \times 10^3} = 262.43\angle -36.87^\circ\text{ A}$
      - $A V_R = (0.9\angle 2^\circ)(76210\angle 0^\circ) = 68589.2\angle 2.00^\circ\text{ V} = 68547.4 + j2393.7\text{ V}$
      - $B I_R = (140\angle 70^\circ)(262.43\angle -36.87^\circ) = 36740.5\angle 33.13^\circ\text{ V} = 30767.6 + j20080.2\text{ V}$
      - $V_S = A V_R + B I_R = 99315.1 + j22473.9\text{ V} = 101.83\angle 12.75^\circ\text{ kV/phase} \implies V_{S,L-L} = \sqrt{3} \times 101.83 = \mathbf{176.37\text{ kV}}$.
    - Radius: $R_r = \frac{V_S V_R}{|B|} = \frac{176.37 \times 132}{140} = \mathbf{166.29\text{ MVA}}$ ($\mathbf{4.16\text{ cm}}$).
  - Draw the circle centered at $C_r$ with radius $C_r M = 4.16\text{ cm}$.
- **(ii) Maximum Power Delivered:**
  $$P_{R,\max} = \frac{V_S V_R}{|B|} - \frac{|A|V_R^2}{|B|}\cos(\beta - \alpha) = 166.29 - 112.01\cos(68^\circ) = \mathbf{124.33\text{ MW}}$$

---

### **Ferranti Effect**

> [!abstract]- Core Concepts: Ferranti Effect
> - **Definition:** Under **no-load or light-load** conditions on a medium/long transmission line, the receiving-end voltage exceeds the sending-end voltage ($|V_R| > |V_S|$).
> - **Cause:** The capacitive charging current $I_C$ (leading $V_R$ by $90^\circ$) flows through the line's series inductance $L$, producing an inductive drop $j I_C X_L$ that is **$180^\circ$ out of phase** with $V_R$, so $V_S \approx V_R - I_C \omega L < V_R$.
> - **Voltage Rise Formula:** $\Delta V \approx \frac{\omega^2 L C l^2}{2} V_R = \frac{1}{2}\omega^2 l^2 \times (10^{-9}/9) V_R$ (proportional to $l^2$).
> - **Mitigation:** Connect **shunt reactors** at the receiving end (or intermediate substations) during light load to absorb excess reactive power.

#### 21. (p. 8, b) — Topic-Wise PYQ, Series 21) Explain the Ferranti effect in transmission line using a phasor diagram.

- **Explanation:** Under no-load or light-load, a long/medium transmission line draws a significant capacitive charging current $I_C$ due to distributed shunt capacitance $C$. This current leads $V_R$ by $90^\circ$.
- As $I_C$ flows through the series inductance $L$, the voltage drop $j I_C X_L$ is in **phase opposition** to $V_R$ ($j \cdot j = -1$). Neglecting $R$:
  $$V_S = V_R + j I_C X_L = V_R - \omega^2 L C l^2 V_R \text{ (lumped)} \implies |V_R| > |V_S|$$
- **Phasor Diagram:**

```text
   IC (leads Vr by 90°)
   ▲
   │
   │     IC*R
   │    ┌────►
   │    │
   │    │ jIC*XL (opposes Vr)
   └────┴───────────► Vr (Reference)
   ├─── Vs ───┤
   (Vs < Vr)
```

#### 22. (p. 9, Q.5 (a) — Topic-Wise PYQ, Series 15) Discuss farranti effect.

→ *Very similar to Q.21 above — see explanation and phasor diagram in Q.21.*

#### 23. (p. 17, Q.1 (b) — Odd Semester Exam 2023 (20 Series)) With the necessary vector diagram, define the Ferranti effect. How to reduce this effect? *(Exact duplicate also on: p. 8, (b) (Topic-Wise PYQ, Series 20))*

- **Definition & Vector Diagram:** → *See Q.21 above.*
- **How to Reduce the Ferranti Effect:**
  1. **Shunt Reactors:** Connect inductive shunt reactors at the receiving end (or intermediate buses) during light-load/no-load to absorb the excess capacitive reactive power.
  2. **Synchronous Condensers:** Operate synchronous condensers in under-excited mode to absorb lagging VARs.
  3. **Switching Out Parallel Lines:** De-energize one circuit of a double-circuit line during off-peak hours.
