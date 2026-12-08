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

* **Total External Flux Linkage ($\lambda_{\text{ext}}$) & Inductance ($L_{\text{ext}}$):** Integrate from the wire surface ($x = r$) to an external distance ($x = D$):

$$\lambda_{\text{ext}} = \int_r^D \frac{\mu_0 I}{2\pi x} dx = \frac{\mu_0 I}{2\pi} \Big[ \ln(x) \Big]_r^D = \frac{\mu_0 I}{2\pi} \ln\left(\frac{D}{r}\right)$$

Divide by $I$ and substitute $\mu_0 = 4\pi \times 10^{-7}$:

$$L_{\text{ext}} = \frac{\lambda_{\text{ext}}}{I} = \frac{4\pi \times 10^{-7}}{2\pi} \ln\left(\frac{D}{r}\right) = \mathbf{2 \times 10^{-7} \ln\left(\frac{D}{r}\right)\text{ H/m}}$$

---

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