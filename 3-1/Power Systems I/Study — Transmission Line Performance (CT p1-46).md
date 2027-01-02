# Study — Transmission Line Performance (Pages 1–46)

## ZONE 1 — 60-Second Big Picture

- **Problem solved:** Predict sending-end voltage ($V_S$), current ($I_S$), power factor ($\cos\phi_S$), voltage regulation ($\%VR$), and efficiency ($\eta_T$) accurately without wasting effort on over-complex models.
- **Core governing law:** All four parameters ($R, L, C, G$) are truly **uniformly distributed** along length $l$; short/medium models lump them for simplicity, while long lines solve the exact differential equations ($dV/dx = Iz$, $dI/dx = Vy$).
- **System role:** Known load conditions ($V_R, I_R, \cos\phi_R$) + line constants ($R, X_L, Y$) → required sending-end conditions ($V_S, I_S, \cos\phi_S$) + performance metrics ($\%VR, \eta_T$).

```mermaid
flowchart TD
    A["Line Constants R L C G"] --> B["Overhead G ≈ 0"]
    B --> C["Line Length and Voltage"]
    C --> D["Short: <= 50 km, < 20 kV"]
    C --> E["Medium: 50-150 km, 20-100 kV"]
    C --> F["Long: > 150 km, > 100 kV"]
    D --> G["Ignore C; Series R + XL"]
    E --> H["Lump C at 1 or 2 Points"]
    F --> I["Distributed dx Element Equations"]
    H --> J["End Condenser (~10% error)"]
    H --> K["Nominal T (C at middle)"]
    H --> L["Nominal pi (C/2 each end)"]
    I --> M["Hyperbolic cosh and sinh Solution"]
    G --> N["VS, IS, %VR, Efficiency"]
    J --> N
    K --> N
    L --> N
    M --> N
```

---

## ZONE 2 — Tier 1: High-Yield Core (70% Mental Effort)

- [ ] **T1 [Predict / What-If]:** Why can conductance $G$ be ignored in overhead line calculations, and when does neglecting it break down?
> [!example]- Tap to Check
> - **Answer:** Leakage current across clean overhead insulators is tiny → $G \approx 0$, leaving only $R, L, C$.
> - **Breaks when:** Operating at very high voltage with **corona** or polluted/wet insulators, or inside **underground cables** (continuous insulation leakage).

- [ ] **T1 [Confusion-Buster]:** As line length crosses 50 km → 150 km+, what happens to the error of ignoring capacitance $C$ or lumping parameters?
> [!example]- Tap to Check
> - **Answer:** Length ↑ and voltage ↑ → charging current $I_C \propto \omega C l V$ ↑ → ignoring $C$ (short model) or lumping it (medium model) causes growing error in $I_S$, $V_S$, and $\%VR$.
> - **Formula / Rule:** $I_C = j\omega C V = j2\pi f C V$
> - **Breaks when:** Short lines ($< 50\text{ km}$, $< 20\text{ kV}$) where $I_C \ll I_R$; medium lines ($50\text{–}150\text{ km}$) require lumped $C$; long lines ($> 150\text{ km}$) require distributed $z\,dx$ and $y\,dx$.

- [ ] **T1 [Predict / What-If]:** In a short line carrying constant current $I$, load PF switches from **0.8 lagging** to **0.8 leading**. What happens to $V_S$, $\%VR$, and $\eta_T$?
> [!example]- Tap to Check
> - **Answer:** $V_S$ ↓ (can drop **below** $V_R$) → $\%VR$ ↓ (can become **zero or negative**). $\eta_T$ stays **unchanged** because line loss $I^2R$ and delivered power $V_R I_R \cos\phi_R$ do not depend on lag vs. lead.
> - **Formula / Rule:** $V_S \approx V_R + IR\cos\phi_R \pm IX_L\sin\phi_R$ (`+` lag, `-` lead); $\%VR = \frac{V_S - V_R}{V_R} \times 100$
> - **Breaks when:** Using the approximate $V_S$ formula at **leading PF** (or large $X_L$): the neglected imaginary term $j(IX_L\cos\phi_R + IR\sin\phi_R)$ becomes large relative to the small real drop → **appreciable error**.

- [ ] **T1 [Spot-the-Flaw]:** A student computes sending-end voltage for a short line with lagging PF using $V_S = V_R + I\sqrt{R^2 + X_L^2}$. Why is this wrong?
> [!example]- Tap to Check
> - **Answer:** Scalar addition assumes $\vec{V}_R$ and $\vec{I}\vec{Z}$ are **in phase**, which overestimates $V_S$. You must add phasors vectorially: $\vec{V}_S = \vec{V}_R + \vec{I}\vec{Z}$.
> - **Formula / Rule:** $V_S = \sqrt{(V_R\cos\phi_R + IR)^2 + (V_R\sin\phi_R + IX_L)^2}$
> - **Breaks when:** Only exact if load angle equals line impedance angle ($\phi_R = \tan^{-1}(X_L/R)$).

- [ ] **T1 [Confusion-Buster]:** Single-phase short line vs. Three-phase short line — how do $R$, $X_L$, $V_R$, and $P$ map when switching to a per-phase equivalent?
> [!example]- Tap to Check
> - **Answer:** **1-$\phi$** uses **loop** values ($R = 2R_{\text{cond}}$, $X_L = 2X_{\text{cond}}$) and full $V_R, P$. **3-$\phi$** analyzes **1 phase to neutral**: use **single-conductor** $R, X_L$, phase voltage $V_{ph} = V_L/\sqrt{3}$, and $P_{ph} = P_{3\phi}/3$.
> - **Formula / Rule:** $\%VR_{3\phi} = \frac{V_{S,ph} - V_{R,ph}}{V_{R,ph}} \times 100 = \frac{V_{S,L} - V_{R,L}}{V_{R,L}} \times 100$
> - **Breaks when:** Unbalanced 3-phase loads (symmetry is required to treat the line as 3 identical single-phase units).

- [ ] **T1 [Why / Mechanism]:** Why does the **End Condenser Method** introduce roughly **10% error** and **overestimate** line capacitance effects?
> [!example]- Tap to Check
> - **Answer:** It forces the **entire** charging current $I_C = jYV_R$ through **100%** of line impedance $R + jX_L$, whereas in a real line $I_C$ tapers linearly from full at the sending end to zero at the load end.
> - **Formula / Rule:** $\vec{I}_S = \vec{I}_R + j2\pi f C \vec{V}_R$ → $\vec{V}_S = \vec{V}_R + \vec{I}_S(R + jX_L)$
> - **Breaks when:** Medium lines needing high accuracy → switch to **Nominal T** or **Nominal $\pi$**.

- [ ] **T1 [Confusion-Buster]:** Compare **Nominal T** vs. **Nominal $\pi$** — where is $C$ placed, which voltage drives each charging current, and which current creates $I^2R$ loss?
> [!example]- Tap to Check
> - **Answer:** **Nominal T:** full $C$ at midpoint → $I_C$ driven by midpoint voltage $\vec{V}_1$; $I_S$ flows in sending half, $I_R$ in receiving half. **Nominal $\pi$:** $C/2$ at each end → $I_{C1}$ driven by $\vec{V}_R$, $I_{C2}$ driven by $\vec{V}_S$; single line current $\vec{I}_L = \vec{I}_R + \vec{I}_{C1}$ flows through full $R + jX_L$.
> - **Formula / Rule:** T uses $\vec{V}_1 = \vec{V}_R + \vec{I}_R(\vec{Z}/2)$; $\pi$ uses $\vec{I}_L = \vec{I}_R + j\frac{\omega C}{2}\vec{V}_R$.
> - **Breaks when:** Lines exceed ~150 km (both lump $C$ instead of distributing it continuously).

- [ ] **T1 [Why / Mechanism]:** In the rigorous long-line derivation ($x$ measured from the **receiving end**), why are both derivatives **positive**: $\frac{dV}{dx} = +Iz$ and $\frac{dI}{dx} = +Vy$?
> [!example]- Tap to Check
> - **Answer:** Moving away from the load ($x \to x + dx$) goes **upstream toward the sending end** → voltage climbs ($V + dV > V$ due to drop $Iz\,dx$) and current climbs ($I + dI > I$ due to shunt leakage $Vy\,dx$).
> - **Formula / Rule:** $\frac{d^2V}{dx^2} = yzV \Rightarrow V(x) = k_1\cosh(x\sqrt{yz}) + k_2\sinh(x\sqrt{yz})$
> - **Breaks when:** If $x$ were measured from the **sending end**, both equations would flip sign to $-Iz$ and $-Vy$.

- [ ] **T1 [Predict / What-If]:** In the long-line exact equations, what happens to the **hyperbolic power series** when $\sqrt{YZ}$ is small (short/medium line limit)?
> [!example]- Tap to Check
> - **Answer:** Higher-order terms vanish rapidly: $\cosh\sqrt{YZ} \approx 1 + \frac{YZ}{2}$ and $\sinh\sqrt{YZ} \approx \sqrt{YZ}\left(1 + \frac{YZ}{6}\right)$, collapsing smoothly toward **Nominal T / $\pi$** (2 terms) and **Short line** ($Y \to 0 \Rightarrow \cosh 0 = 1$, $\sinh 0 = 0$).
> - **Formula / Rule:** $\cosh\sqrt{YZ} = 1 + \frac{YZ}{2} + \frac{Y^2Z^2}{24} + \cdots$ ; $\sinh\sqrt{YZ} = \sqrt{YZ} + \frac{(YZ)^{3/2}}{6} + \cdots$
> - **Breaks when:** Very long lines ($> 250\text{–}300\text{ km}$) where $\frac{Y^2Z^2}{24}$ and higher terms remain significant.

---

## ZONE 3 — Tier 2: Problem Archetypes (25% Mental Effort)

- [ ] **Archetype 1 — Single-Phase Short Line (Exact Complex Notation & Efficiency)** *(Covers: Example 10.1, Slides 16–18)*
A single-phase overhead transmission line delivers $1100\text{ kW}$ at $33\text{ kV}$ and $0.8\text{ p.f. lagging}$. Total loop resistance and inductive reactance are $R = 10\ \Omega$ and $X_L = 15\ \Omega$. Find: (i) sending-end voltage, (ii) sending-end power factor, and (iii) transmission efficiency.
> [!tip]- Tap 1: Strategy & Formula (Mental Solve)
> - **Spot it:** Length $\le 50\text{ km}$ or no capacitance/susceptance given; single-phase power $P$, $V_R$, $\cos\phi_R$ given.
> - **Step-1 Move:** Set $\vec{V}_R = V_R + j0$ as reference phasor, then write lagging current $\vec{I} = I(\cos\phi_R - j\sin\phi_R)$.
> - **Formula:** $\vec{V}_S = \vec{V}_R + \vec{I}(R + jX_L)$; $\phi_S = \phi_R + \alpha$ (where $\alpha = \angle\vec{V}_S$); $\eta_T = \frac{P_R}{P_R + I^2R}\times 100$ *(Breaks when: capacitance $C$ or $Y$ is non-negligible).*
> - **Common Trap:** Forgetting the minus sign in $\vec{I} = I(\cos\phi_R - j\sin\phi_R)$ for **lagging** PF, or using $\cos\alpha$ instead of $\cos(\phi_R + \alpha)$ for sending-end PF.
>
> > [!note]- Tap 2: Full Step-by-Step Math (No Skips)
> > 1. **Find load current magnitude:** $I = \frac{P}{V_R\cos\phi_R} = \frac{1100 \times 10^3}{33000 \times 0.8} = \frac{1100000}{26400} = 41.67\text{ A}$
> > 2. **Find $\sin\phi_R$ and angle $\phi_R$:** $\sin\phi_R = \sqrt{1 - 0.8^2} = \sqrt{0.36} = 0.6$, $\phi_R = \cos^{-1}(0.8) = 36.87^\circ$
> > 3. **Write $\vec{I}$ in rectangular form:** $\vec{I} = 41.67(0.8 - j0.6) = 33.33 - j25\text{ A}$
> > 4. **Multiply $\vec{I}\vec{Z}$ (expand foil):** $(33.33 - j25)(10 + j15) = (33.33)(10) + (33.33)(j15) - (j25)(10) - j^2(25)(15)$
> > 5. **Replace $-j^2 = +1$:** $\vec{I}\vec{Z} = 333.3 + j500 - j250 + 375 = 708.3 + j250\text{ V}$
> > 6. **Add $\vec{V}_R = 33000 + j0$:** $\vec{V}_S = (33000 + 708.3) + j250 = 33708.3 + j250\text{ V}$
> > 7. **Compute magnitude $|V_S|$:** $V_S = \sqrt{33708.3^2 + 250^2} = \sqrt{1.13625 \times 10^9 + 62500} = 33709.3\text{ V}$ (slide: $33709\text{ V}$)
> > 8. **Angle $\alpha$ between $\vec{V}_S$ and $\vec{V}_R$:** $\alpha = \tan^{-1}\left(\frac{250}{33708.3}\right) = \tan^{-1}(0.007417) = 0.425^\circ$ (slide: $0.42^\circ$)
> > 9. **Sending-end PF angle & value:** $\phi_S = \phi_R + \alpha = 36.87^\circ + 0.42^\circ = 37.29^\circ \Rightarrow \cos\phi_S = \cos(37.29^\circ) = 0.7956\text{ lag}$
> > 10. **Line $I^2R$ loss:** $P_{\text{loss}} = I^2 R = (41.67)^2 \times 10 = 17364\text{ W} = 17.364\text{ kW}$
> > 11. **Efficiency:** $\eta_T = \frac{P_R}{P_R + P_{\text{loss}}} \times 100 = \frac{1100}{1100 + 17.364} \times 100 = \frac{1100}{1117.364} \times 100 = 98.44\%$
> > 12. **Final Answer:** $V_S = 33709\text{ V}$, $\cos\phi_S = 0.7956\text{ lag}$, $\eta_T = 98.44\%$

- [ ] **Archetype 2 — Short Line Leading-PF Twist & Approximate Formula Trap** *(Generated — Slides 12–14)*
Using the same single-phase line ($V_R = 33\text{ kV}$, $P = 1100\text{ kW}$, $R = 10\ \Omega$, $X_L = 15\ \Omega$), suppose the load changes to **$0.8\text{ p.f. leading}$**. Compare exact $V_S$ vs. the approximate formula $V_S \approx V_R + IR\cos\phi_R - IX_L\sin\phi_R$, and find $\%VR$.
> [!tip]- Tap 1: Strategy & Formula (Mental Solve)
> - **Spot it:** Same short line, but **leading PF** + asked to compare exact vs. approximate $V_S$.
> - **Step-1 Move:** Flip the sign of the reactive current component: $\vec{I} = I(\cos\phi_R + j\sin\phi_R)$.
> - **Formula:** $\vec{V}_S = (V_R + IR\cos\phi_R - IX_L\sin\phi_R) + j(IX_L\cos\phi_R + IR\sin\phi_R)$ *(Breaks when: real drop is near zero while $j$-term is large).*
> - **Common Trap:** Using the lagging approximate formula (`+ IX_L sin φ_R`) for a leading load, or assuming $\%VR$ cannot be negative.
>
> > [!note]- Tap 2: Full Step-by-Step Math (No Skips)
> > 1. **Same current magnitude:** $I = \frac{1100 \times 10^3}{33000 \times 0.8} = 41.67\text{ A}$
> > 2. **Write leading current phasor:** $\vec{I} = 41.67(0.8 + j0.6) = 33.33 + j25\text{ A}$
> > 3. **Expand $\vec{I}\vec{Z}$:** $(33.33 + j25)(10 + j15) = 333.3 + j500 + j250 + j^2(375)$
> > 4. **Replace $j^2 = -1$:** $\vec{I}\vec{Z} = (333.3 - 375) + j(500 + 250) = -41.7 + j750\text{ V}$
> > 5. **Add $\vec{V}_R$:** $\vec{V}_S = 33000 - 41.7 + j750 = 32958.3 + j750\text{ V}$
> > 6. **Exact magnitude:** $V_{S,\text{exact}} = \sqrt{32958.3^2 + 750^2} = \sqrt{1.08625 \times 10^9 + 562500} = 32966.9\text{ V}$
> > 7. **Approximate magnitude (drop $j$-term):** $V_{S,\text{approx}} = 33000 + 333.3 - 375 = 32958.3\text{ V}$
> > 8. **Error in voltage drop:** Exact drop $= -33.1\text{ V}$ vs. approx drop $= -41.7\text{ V}$ (26% error in drop!)
> > 9. **Exact voltage regulation:** $\%VR = \frac{32966.9 - 33000}{33000} \times 100 = \frac{-33.1}{33000} \times 100 = -0.10\%$
> > 10. **Final Answer:** $V_{S,\text{exact}} = 32966.9\text{ V}$, $V_{S,\text{approx}} = 32958.3\text{ V}$, $\%VR = -0.10\%$ (negative regulation)

- [ ] **Archetype 3 — Three-Phase Short Line (Per-Phase Conversion)** *(Generated — Slide 15)*
A 3-phase short transmission line delivers $20\text{ MW}$ at $66\text{ kV}$ (line-to-line) and $0.8\text{ p.f. lagging}$. Each conductor has $R = 5\ \Omega$ and $X_L = 12\ \Omega$. Determine: (i) sending-end line-to-line voltage, (ii) $\%VR$, and (iii) transmission efficiency.
> [!tip]- Tap 1: Strategy & Formula (Mental Solve)
> - **Spot it:** "3-phase", MW total, kV line-to-line, impedance **per conductor (per phase)**.
> - **Step-1 Move:** Convert immediately to **1 phase to neutral**: $V_{R,ph} = V_{R,L}/\sqrt{3}$ and $I = \frac{P_{3\phi}}{\sqrt{3}V_{R,L}\cos\phi_R}$.
> - **Formula:** $\vec{V}_{S,ph} = \vec{V}_{R,ph} + \vec{I}(R_{ph} + jX_{L,ph})$; $P_{\text{loss},3\phi} = 3I^2 R_{ph}$ *(Breaks when: unbalanced load).*
> - **Common Trap:** Doubling $R$ and $X_L$ (wrong—only 1-$\phi$ uses loop impedance!) or forgetting the factor of $3$ in total 3-$\phi$ loss.
>
> > [!note]- Tap 2: Full Step-by-Step Math (No Skips)
> > 1. **Per-phase receiving voltage:** $V_{R,ph} = \frac{66000}{\sqrt{3}} = 38105.1\text{ V}$
> > 2. **Line current (= phase current):** $I = \frac{20 \times 10^6}{\sqrt{3} \times 66000 \times 0.8} = \frac{20000000}{91452.3} = 218.69\text{ A}$
> > 3. **Current components:** $I\cos\phi_R = 218.69 \times 0.8 = 174.95\text{ A}$; $I\sin\phi_R = 218.69 \times 0.6 = 131.22\text{ A}$
> > 4. **Real part of $\vec{V}_{S,ph}$:** $V_{R,ph} + IR\cos\phi_R + IX_L\sin\phi_R = 38105.1 + (174.95)(5) + (131.22)(12)$
> > 5. **Sum real terms:** $38105.1 + 874.8 + 1574.6 = 40554.5\text{ V}$
> > 6. **Imaginary part of $\vec{V}_{S,ph}$:** $IX_L\cos\phi_R - IR\sin\phi_R = (174.95)(12) - (131.22)(5) = 2099.4 - 656.1 = 1443.3\text{ V}$
> > 7. **Phase sending-end voltage:** $V_{S,ph} = \sqrt{40554.5^2 + 1443.3^2} = \sqrt{1.64467 \times 10^9 + 2.0831 \times 10^6} = 40580.2\text{ V}$
> > 8. **Line-to-line sending voltage:** $V_{S,L} = \sqrt{3} \times 40580.2 = 70286.9\text{ V} = 70.29\text{ kV}$
> > 9. **Voltage regulation:** $\%VR = \frac{40580.2 - 38105.1}{38105.1} \times 100 = 6.50\%$
> > 10. **Total 3-phase line loss:** $P_{\text{loss}} = 3I^2R_{ph} = 3(218.69)^2(5) = 717401\text{ W} = 0.7174\text{ MW}$
> > 11. **Efficiency:** $\eta_T = \frac{20}{20 + 0.7174} \times 100 = 96.54\%$
> > 12. **Final Answer:** $V_{S,L} = 70.29\text{ kV}$, $\%VR = 6.50\%$, $\eta_T = 96.54\%$

- [ ] **Archetype 4 — Medium Line: End Condenser Method** *(Covers: Example 10.10, Slides 25–27)*
A $100\text{ km}$ single-phase medium line has $r = 0.25\ \Omega/\text{km}$, $x_L = 0.8\ \Omega/\text{km}$, and susceptance $y = 14 \times 10^{-6}\text{ S/km}$. It delivers $15000\text{ kW}$ at $66000\text{ V}$, $0.8\text{ p.f. lagging}$. With total capacitance localized at the **receiving end**, find: (i) $I_S$, (ii) $V_S$, (iii) $\%VR$, and (iv) supply power factor.
> [!tip]- Tap 1: Strategy & Formula (Mental Solve)
> - **Spot it:** Length $50\text{–}150\text{ km}$ + "capacitance localized at receiving end".
> - **Step-1 Move:** Multiply per-km constants by $l = 100\text{ km}$, set $\vec{V}_R = 66000 + j0$, then add $\vec{I}_C = jYV_R$ directly to $\vec{I}_R$.
> - **Formula:** $\vec{I}_S = \vec{I}_R + jYV_R$; $\vec{V}_S = \vec{V}_R + \vec{I}_S(R + jX_L)$ *(Breaks when: accuracy better than ~10% is required — overestimates $C$).*
> - **Common Trap:** Using $\vec{I}_R$ instead of $\vec{I}_S$ in the voltage drop $\vec{I}\vec{Z}$, or omitting the $+j$ on capacitive current $\vec{I}_C$.
>
> > [!note]- Tap 2: Full Step-by-Step Math (No Skips)
> > 1. **Total line constants:** $R = 0.25 \times 100 = 25\ \Omega$; $X_L = 0.8 \times 100 = 80\ \Omega$; $Y = 14 \times 10^{-6} \times 100 = 14 \times 10^{-4}\text{ S}$
> > 2. **Load current magnitude:** $I_R = \frac{15000 \times 10^3}{66000 \times 0.8} = 284.09 \approx 284\text{ A}$
> > 3. **Load current phasor (0.8 lag):** $\vec{I}_R = 284(0.8 - j0.6) = 227.2 - j170.4 \approx 227 - j170\text{ A}$
> > 4. **Capacitive current at load end:** $\vec{I}_C = jYV_R = j(14 \times 10^{-4})(66000) = j92.4 \approx j92\text{ A}$
> > 5. **Sending-end current:** $\vec{I}_S = \vec{I}_R + \vec{I}_C = (227 - j170) + j92 = 227 - j78\text{ A}$
> > 6. **Magnitude $|I_S|$:** $I_S = \sqrt{227^2 + (-78)^2} = \sqrt{51529 + 6084} = \sqrt{57613} = 240.03 \approx 240\text{ A}$
> > 7. **Voltage drop $\vec{I}_S\vec{Z}$:** $(227 - j78)(25 + j80) = 5675 + j18160 - j1950 - j^2(6240)$
> > 8. **Replace $-j^2 = +1$:** $\vec{I}_S\vec{Z} = (5675 + 6240) + j(18160 - 1950) = 11915 + j16210\text{ V}$
> > 9. **Sending-end voltage:** $\vec{V}_S = 66000 + 11915 + j16210 = 77915 + j16210\text{ V}$
> > 10. **Magnitude $|V_S|$:** $V_S = \sqrt{77915^2 + 16210^2} = \sqrt{6.07075 \times 10^9 + 2.62764 \times 10^8} = 79583\text{ V}$
> > 11. **Voltage regulation:** $\%VR = \frac{79583 - 66000}{66000} \times 100 = 20.58\%$
> > 12. **Phase angles vs. $\vec{V}_R$:** $\theta_1 = \tan^{-1}\left(\frac{-78}{227}\right) = -18.96^\circ$; $\theta_2 = \tan^{-1}\left(\frac{16210}{77915}\right) = 11.75^\circ$ *(slide prints $0.2036 \to 11.50^\circ$)*
> > 13. **Supply PF angle & value:** $\phi_S = 18.96^\circ + 11.75^\circ = 30.71^\circ \Rightarrow \cos\phi_S = \cos(30.71^\circ) = 0.86\text{ lag}$ *(slide: $30.46^\circ \to 0.86\text{ lag}$)*
> > 14. **Final Answer:** $I_S = 240\text{ A}$, $V_S = 79583\text{ V}$, $\%VR = 20.58\%$, $\cos\phi_S = 0.86\text{ lag}$

- [ ] **Archetype 5 — Medium Line: Nominal T Method** *(Generated — Slides 28–30)*
A single-phase medium line has $R = 20\ \Omega$, $X_L = 60\ \Omega$, and total shunt admittance $Y = j1.0 \times 10^{-3}\text{ S}$. It delivers $I_R = 200\text{ A}$ at $V_R = 66\text{ kV}$, $0.8\text{ p.f. lagging}$. Using the **Nominal T Method**, find $V_S$, $I_S$, $\%VR$, and $\cos\phi_S$.
> [!tip]- Tap 1: Strategy & Formula (Mental Solve)
> - **Spot it:** "Nominal T" — full $C$ lumped at the midpoint, $Z/2$ on each side.
> - **Step-1 Move:** Find the midpoint voltage $\vec{V}_1 = \vec{V}_R + \vec{I}_R(\vec{Z}/2)$ FIRST before computing charging current $\vec{I}_C$.
> - **Formula:** $\vec{V}_1 = \vec{V}_R + \vec{I}_R(\vec{Z}/2) \to \vec{I}_C = j\omega C\vec{V}_1 \to \vec{I}_S = \vec{I}_R + \vec{I}_C \to \vec{V}_S = \vec{V}_1 + \vec{I}_S(\vec{Z}/2)$ *(Breaks when: line $> 150\text{ km}$).*
> - **Common Trap:** Multiplying $Y$ by $\vec{V}_R$ instead of $\vec{V}_1$, or forgetting to halve $\vec{Z}$ (`R/2 + jX_L/2`).
>
> > [!note]- Tap 2: Full Step-by-Step Math (No Skips)
> > 1. **Half impedance:** $\vec{Z}/2 = \frac{20}{2} + j\frac{60}{2} = 10 + j30\ \Omega$
> > 2. **Load current phasor:** $\vec{I}_R = 200(0.8 - j0.6) = 160 - j120\text{ A}$
> > 3. **Receiving-half drop $\vec{I}_R(\vec{Z}/2)$:** $(160 - j120)(10 + j30) = 1600 + j4800 - j1200 + 3600 = 5200 + j3600\text{ V}$
> > 4. **Midpoint voltage $\vec{V}_1$:** $\vec{V}_1 = 66000 + (5200 + j3600) = 71200 + j3600\text{ V}$
> > 5. **Midpoint charging current:** $\vec{I}_C = (j10^{-3})(71200 + j3600) = j71.2 + j^2(3.6) = -3.6 + j71.2\text{ A}$
> > 6. **Sending-end current:** $\vec{I}_S = (160 - j120) + (-3.6 + j71.2) = 156.4 - j48.8\text{ A}$
> > 7. **Magnitude $|I_S|$:** $I_S = \sqrt{156.4^2 + (-48.8)^2} = \sqrt{24460.96 + 2381.44} = 163.84\text{ A}$
> > 8. **Sending-half drop $\vec{I}_S(\vec{Z}/2)$:** $(156.4 - j48.8)(10 + j30) = 1564 + j4692 - j488 + 1464 = 3028 + j4204\text{ V}$
> > 9. **Sending-end voltage:** $\vec{V}_S = (71200 + j3600) + (3028 + j4204) = 74228 + j7804\text{ V}$
> > 10. **Magnitude $|V_S|$:** $V_S = \sqrt{74228^2 + 7804^2} = 74637.1\text{ V}$
> > 11. **Regulation:** $\%VR = \frac{74637.1 - 66000}{66000} \times 100 = 13.09\%$
> > 12. **Angles & sending PF:** $\theta_I = \tan^{-1}\left(\frac{-48.8}{156.4}\right) = -17.33^\circ$; $\theta_V = \tan^{-1}\left(\frac{7804}{74228}\right) = 6.00^\circ \Rightarrow \phi_S = 6.00^\circ - (-17.33^\circ) = 23.33^\circ \Rightarrow \cos\phi_S = 0.918\text{ lag}$
> > 13. **Final Answer:** $V_S = 74637\text{ V}$, $I_S = 163.84\text{ A}$, $\%VR = 13.09\%$, $\cos\phi_S = 0.918\text{ lag}$

- [ ] **Archetype 6 — Medium Line: Nominal $\pi$ Method** *(Generated — Slides 31–33)*
Solve the exact same line as Archetype 5 ($R = 20\ \Omega$, $X_L = 60\ \Omega$, $Y = j1.0 \times 10^{-3}\text{ S}$, $I_R = 200\text{ A}$, $V_R = 66\text{ kV}$, $0.8\text{ lag}$) using the **Nominal $\pi$ Method**. Find $V_S$, $I_S$, $\%VR$, and $\cos\phi_S$.
> [!tip]- Tap 1: Strategy & Formula (Mental Solve)
> - **Spot it:** "Nominal $\pi$" — shunt admittance split into **$Y/2$ at sending end** and **$Y/2$ at receiving end**, full $\vec{Z}$ in the middle.
> - **Step-1 Move:** Add receiving-end charging current $\vec{I}_{C1} = (Y/2)\vec{V}_R$ to $\vec{I}_R$ to get the single series line current $\vec{I}_L$.
> - **Formula:** $\vec{I}_L = \vec{I}_R + \frac{\vec{Y}}{2}\vec{V}_R \to \vec{V}_S = \vec{V}_R + \vec{I}_L\vec{Z} \to \vec{I}_S = \vec{I}_L + \frac{\vec{Y}}{2}\vec{V}_S$ *(Breaks when: line $> 150\text{ km}$).*
> - **Common Trap:** Forgetting to divide $Y$ by 2 at **both** ends, or using $\vec{V}_R$ instead of $\vec{V}_S$ when computing $\vec{I}_{C2}$.
>
> > [!note]- Tap 2: Full Step-by-Step Math (No Skips)
> > 1. **Half admittance:** $\vec{Y}/2 = j0.5 \times 10^{-3}\text{ S}$
> > 2. **Receiving-end charging current:** $\vec{I}_{C1} = (j0.5 \times 10^{-3})(66000) = j33\text{ A}$
> > 3. **Series line current $\vec{I}_L$:** $\vec{I}_L = (160 - j120) + j33 = 160 - j87\text{ A}$
> > 4. **Series voltage drop $\vec{I}_L\vec{Z}$:** $(160 - j87)(20 + j60) = 3200 + j9600 - j1740 + 5220 = 8420 + j7860\text{ V}$
> > 5. **Sending-end voltage:** $\vec{V}_S = 66000 + (8420 + j7860) = 74420 + j7860\text{ V}$
> > 6. **Magnitude $|V_S|$:** $V_S = \sqrt{74420^2 + 7860^2} = 74833.9\text{ V}$
> > 7. **Sending-end charging current:** $\vec{I}_{C2} = (j0.5 \times 10^{-3})(74420 + j7860) = -3.93 + j37.21\text{ A}$
> > 8. **Sending-end current:** $\vec{I}_S = (160 - j87) + (-3.93 + j37.21) = 156.07 - j49.79\text{ A}$
> > 9. **Magnitude $|I_S|$:** $I_S = \sqrt{156.07^2 + (-49.79)^2} = 163.82\text{ A}$
> > 10. **Regulation & PF:** $\%VR = \frac{74833.9 - 66000}{66000} \times 100 = 13.38\%$; $\theta_V = \tan^{-1}\left(\frac{7860}{74420}\right) = 6.03^\circ$, $\theta_I = \tan^{-1}\left(\frac{-49.79}{156.07}\right) = -17.69^\circ \Rightarrow \phi_S = 23.72^\circ \Rightarrow \cos\phi_S = 0.916\text{ lag}$
> > 11. **Final Answer:** $V_S = 74834\text{ V}$, $I_S = 163.82\text{ A}$, $\%VR = 13.38\%$, $\cos\phi_S = 0.916\text{ lag}$ *(compare vs. Nominal T: $V_S = 74637\text{ V}$, $\%VR = 13.09\%$)*

- [ ] **Archetype 7 — Long Line Rigorous Derivation & Hyperbolic Power Series** *(Generated — Slides 37–46)*
Derive the exact sending-end voltage $V_S$ and current $I_S$ equations of a long transmission line of length $l$ with per-unit-length series impedance $z$ and shunt admittance $y$, starting from a differential element $dx$ at distance $x$ from the receiving end. Express the result using total $Z = zl$, $Y = yl$, and expand $\cosh\sqrt{YZ}$ and $\sinh\sqrt{YZ}$.
> [!tip]- Tap 1: Strategy & Formula (Mental Solve)
> - **Spot it:** "Rigorous method", "element $dx$", "derive $V_S$ and $I_S$ for long line".
> - **Step-1 Move:** Write KVL & KCL across element $dx$: $\frac{dV}{dx} = Iz$ and $\frac{dI}{dx} = Vy$, then differentiate the first w.r.t. $x$ to decouple $V$.
> - **Formula:** $V_S = V_R\cosh\sqrt{YZ} + I_R\sqrt{\frac{Z}{Y}}\sinh\sqrt{YZ}$; $I_S = V_R\sqrt{\frac{Y}{Z}}\sinh\sqrt{YZ} + I_R\cosh\sqrt{YZ}$ *(Breaks when: $z, y$ are non-uniform along the line).*
> - **Common Trap:** Mixing up $\sqrt{Z/Y}$ (characteristic impedance multiplying $I_R$ in $V_S$ eq.) with $\sqrt{Y/Z}$ (admittance multiplying $V_R$ in $I_S$ eq.). Check units: $\Omega \times \text{A} = \text{V}$, $\text{S} \times \text{V} = \text{A}$.
>
> > [!note]- Tap 2: Full Step-by-Step Math (No Skips)
> > 1. **KVL on element $dx$:** $dV = I(z\,dx) \Rightarrow \frac{dV}{dx} = Iz \quad \text{...(i)}$
> > 2. **KCL on element $dx$:** $dI = V(y\,dx) \Rightarrow \frac{dI}{dx} = Vy \quad \text{...(ii)}$
> > 3. **Differentiate (i) w.r.t. $x$:** $\frac{d^2V}{dx^2} = z\frac{dI}{dx}$
> > 4. **Substitute (ii) into step 3:** $\frac{d^2V}{dx^2} = z(Vy) = yzV \quad \text{...(iii)}$
> > 5. **General hyperbolic solution:** $V = k_1\cosh(x\sqrt{yz}) + k_2\sinh(x\sqrt{yz}) \quad \text{...(iv)}$
> > 6. **Differentiate (iv) w.r.t. $x$:** $\frac{dV}{dx} = k_1\sqrt{yz}\sinh(x\sqrt{yz}) + k_2\sqrt{yz}\cosh(x\sqrt{yz})$
> > 7. **Equate to (i) ($\frac{dV}{dx} = Iz$) and divide by $z$:** $I = \sqrt{\frac{y}{z}}\left[k_1\sinh(x\sqrt{yz}) + k_2\cosh(x\sqrt{yz})\right] \quad \text{...(v)}$
> > 8. **Apply boundary at $x = 0$ ($V = V_R, I = I_R$):** From (iv), $V_R = k_1\cosh 0 + k_2\sinh 0 = k_1(1) + 0 \Rightarrow k_1 = V_R$
> > 9. **Find $k_2$ at $x = 0$:** From (v), $I_R = \sqrt{\frac{y}{z}}\left[0 + k_2(1)\right] \Rightarrow k_2 = \sqrt{\frac{z}{y}}\,I_R$
> > 10. **Substitute $k_1, k_2$ and set $x = l$:** $V_S = V_R\cosh(l\sqrt{yz}) + I_R\sqrt{\frac{z}{y}}\sinh(l\sqrt{yz})$ and $I_S = V_R\sqrt{\frac{y}{z}}\sinh(l\sqrt{yz}) + I_R\cosh(l\sqrt{yz})$
> > 11. **Convert to total $Z = zl$, $Y = yl$:** Notice $l\sqrt{yz} = \sqrt{(lz)(ly)} = \sqrt{YZ}$ and $\sqrt{\frac{y}{z}} = \sqrt{\frac{yl}{zl}} = \sqrt{\frac{Y}{Z}}$
> > 12. **Final Answer:**
> > $$V_S = V_R\cosh\sqrt{YZ} + I_R\sqrt{\frac{Z}{Y}}\sinh\sqrt{YZ}$$
> > $$I_S = V_R\sqrt{\frac{Y}{Z}}\sinh\sqrt{YZ} + I_R\cosh\sqrt{YZ}$$
> > Power series: $\cosh\sqrt{YZ} = 1 + \frac{ZY}{2} + \frac{Z^2Y^2}{24} + \cdots$ and $\sinh\sqrt{YZ} = \sqrt{YZ} + \frac{(YZ)^{3/2}}{6} + \cdots$

---

## ZONE 4 — Tier 3: Reference & Low-Yield Details (5% Effort — Collapsed by Default)

> [!abstract]- Reference & Formula Sheet (Open Only When Needed)
> **Four Transmission Line Constants:** Resistance ($R$), Inductance ($L$), Capacitance ($C$), Conductance ($G$, leakage at insulators/corona — usually neglected for overhead lines).
>
> **Overhead Line Classification Table:**
>  | Type | Length | Operating Voltage | Capacitance ($C$) Treatment | Model |
> | :--- | :--- | :--- | :--- | :--- |
> | **Short** | $\le 50\text{ km}$ | $< 20\text{ kV}$ | Neglected | Lumped series $R + jX_L$ |
> | **Medium** | $50\text{–}150\text{ km}$ | $> 20\text{ kV}$ and $< 100\text{ kV}$ | Lumped at 1 or 2 points | End Condenser, Nominal T, Nominal $\pi$ |
> | **Long** | $> 150\text{ km}$ | $> 100\text{ kV}$ | Uniformly distributed | Rigorous hyperbolic ($\cosh, \sinh$) |
>
> **Key Definitions:**
> - **Voltage Regulation ($\%VR$):** $\frac{V_S - V_R}{V_R} \times 100$ (low $\%VR$ is desired: minimal voltage swing from no-load to full-load).
> - **Transmission Efficiency ($\eta_T$):** $\frac{\text{Receiving-end power}}{\text{Sending-end power}} \times 100 = \frac{V_R I_R \cos\phi_R}{V_S I_S \cos\phi_S} \times 100$.
> - **Shunt Admittance (Long line):** $Y = G + jB$ (conductance $G$ from insulator/corona loss; susceptance $B = \omega C$ from line-to-neutral capacitance).
>
> **Method Comparison Summary:**
> | Method | Where $C$ sits | Charging current formula | Key equations |
> | :--- | :--- | :--- | :--- |
> | **Short** | Ignored | $0$ | $\vec{V}_S = \vec{V}_R + \vec{I}\vec{Z}$, $\vec{I}_S = \vec{I}_R$ |
> | **End Condenser** | All at receiving end | $\vec{I}_C = j\omega C\vec{V}_R$ | $\vec{I}_S = \vec{I}_R + \vec{I}_C$, $\vec{V}_S = \vec{V}_R + \vec{I}_S\vec{Z}$ (~10% error) |
> | **Nominal T** | All at middle | $\vec{I}_C = j\omega C\vec{V}_1$ | $\vec{V}_1 = \vec{V}_R + \vec{I}_R\frac{\vec{Z}}{2}$, $\vec{V}_S = \vec{V}_1 + \vec{I}_S\frac{\vec{Z}}{2}$ |
> | **Nominal $\pi$** | $C/2$ at each end | $\vec{I}_{C1}=j\frac{\omega C}{2}\vec{V}_R$, $\vec{I}_{C2}=j\frac{\omega C}{2}\vec{V}_S$ | $\vec{I}_L = \vec{I}_R + \vec{I}_{C1}$, $\vec{V}_S = \vec{V}_R + \vec{I}_L\vec{Z}$, $\vec{I}_S = \vec{I}_L + \vec{I}_{C2}$ |
> | **Long (Rigorous)** | Distributed along $l$ | $dI = Vy\,dx$ | $V_S = V_R\cosh\sqrt{YZ} + I_R\sqrt{\frac{Z}{Y}}\sinh\sqrt{YZ}$ |
