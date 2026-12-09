# Hands-Dirty Industry-Showcase VLSI Portfolio Playbook

> **Core Filter:** Every project in this list is strictly **anti-copy-paste**. Pure Verilog/Python coding exercises, software-only EDA scripts, and simulation-only blocks have been **removed**. Every remaining project forces manual work in **Cadence Virtuoso**, **Cadence Innovus**, or on a **physical Tang Nano 9K hardware bench**—producing artifacts that no one can fake with `Ctrl+C / Ctrl+V`.

---

## Anti-Copy-Paste Execution Rules

### 1. Enforce the "No-Code AI" Rule
Ban AI from outputting full `.v`, `.tcl`, or `.il` files. Only use AI to:
- Give you a **step-by-step lab sheet** (what button/command to run, what report to inspect, what engineering question to answer).
- Explain a cryptic **Cadence Virtuoso / Innovus / Yosys** error message.
- Critique layout screenshots, timing reports, or code *you* created manually.

### 2. Mandatory "Proof-of-Work" Deliverables (Every Project)
A polished final result alone looks copy-pasted. Every project repo **must** include:
1. **`debug_log.md` (The Ugly Intermediate Failures):** Screenshots of real failures—red DRC/LVS markers in Virtuoso, failing Innovus congestion/slack maps, or noisy benchtop waveforms—paired with the exact manual fix.
2. **Before-vs-After Quantitative Delta Table:** Real numbers from your own tool runs or physical instruments (e.g., naive vs. common-centroid PEX offset; v1 vs. v5 Innovus WNS/TNS/DRC count; measured mW on INA219).
3. **60–90 Second Live Voice Walkthrough Video:** Screen-record yourself panning through your live Virtuoso mask layout or Innovus GUI—or film your Tang Nano 9K desk rig running live—explaining *one ugly bug you hit and how you fixed it*.

---

## Lab Hardware & Commercial EDA Allocation

| **Platform / Tool** | **Primary Role** | **Why It Cannot Be Copy-Pasted** |
|---|---|---|
| **Cadence Virtuoso** (`🔴 [VIRTUOSO]`) | Custom IC mask layout (XL/GXL), ModGen, Spectre/ADE Assembler, PVS/Calibre DRC/LVS, Quantus QRC PEX | Manual polygon drawing, fingering, symmetry, guard rings, LVS short tracing, and post-layout PEX parasitic fixing |
| **Cadence Innovus** (`🟣 [INNOVUS]`) | Digital PnR, MMMC timing closure, CCOpt CTS, UPF/CPF power domains, SI crosstalk, IR-drop, Metal-Only ECO | Iterative manual floorplanning, macro halos, congestion debugging, clock-tree tuning, and post-route ECO surgery on real RTL |
| **Tang Nano 9K + Bench** (`⚡ [TANG 9K + BENCH]`) | Physical silicon bring-up with Raspberry Pi, Arduino, SPI ADC, INA219/shunt resistor, HDMI monitor, discrete parts | Real physical wiring, pin constraints, signal integrity, live hardware measurements, and desk video proof |

---

## Track 1: Cadence Virtuoso — Full-Custom IC Mask Layout & Analog Silicon Craft (`🔴 [VIRTUOSO]`)

*Target Roles: Analog/Mixed-Signal Layout Engineer, Mask Design Engineer, Custom Circuit / Memory Design Engineer.*
*Every project targets GPDK045, ASAP7, Sky130, or your university PDK and requires DRC-clean, LVS-clean, Quantus QRC PEX post-layout signoff.*

- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` **The "Bad vs. Good Layout" Mismatch & LDE Shootout (Diff-Pair + Cascode Current Mirror)**
  - **Hands-Dirty Milestones:**
    1. Run pre-layout Spectre DC/AC + 200-pt Monte Carlo to establish baseline offset ($\sigma_{V_{os}}$) and CMRR.
    2. Manually draw **Layout v1 (Naive)**: side-by-side transistors, no dummies, no guard rings, asymmetric metal routing; run PVS/Calibre DRC/LVS + Quantus PEX and log how much offset and CMRR degrade.
    3. Manually draw **Layout v2 (Crafted)**: common-centroid (`ABBA` / cross-quad) via ModGen, poly/OD dummy fingers to kill LOD/WPE, double guard rings, and symmetric M1–M3 routing.
    4. Extract Quantus PEX on v2, run Spectre Monte Carlo, and publish the side-by-side mask captures + before/after $\sigma_{V_{os}}$ and parasitic capacitance delta table.

- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` **Full-Custom Two-Stage Miller / Folded-Cascode Op-Amp Mask & PEX Closure**
  - **Hands-Dirty Milestones:**
    1. Size transistors via $g_m/I_d$ in Virtuoso Schematic and close PVT corners (SS/TT/FF, $-40^\circ\text{C}$ to $125^\circ\text{C}$) in ADE Assembler.
    2. Hand-layout the full Op-Amp in Virtuoso XL: common-centroid input pair, interdigitated mirror loads, MIM/MOM Miller cap with grounded bottom-plate shielding, and latch-up-safe well ties.
    3. Debug every DRC/LVS error by hand (logging at least 3 real violations in `debug_log.md`).
    4. Run Quantus PEX post-layout sim—when parasitic pole/cap drops your phase margin or UGBW, manually re-route critical high-impedance nodes until post-layout specs close across all corners.

- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` **Precision 8-Bit / 10-Bit Common-Centroid MOM/MIM CDAC Array Mask Layout**
  - **Hands-Dirty Milestones:**
    1. Design a single unit capacitor cell with strict symmetry and top-plate shielding in Virtuoso.
    2. Manually tile the binary-weighted or split-capacitor array in a common-centroid pattern surrounded by a full ring of grounded dummy capacitors.
    3. Route all bit switches and top-plate busses with equalized metal length and shielding to eliminate coupling mismatch.
    4. Extract exact parasitic capacitances via Quantus QRC, run Spectre transient sweep, and plot post-layout **INL / DNL** before and after manual routing equalization.

- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` **Full-Custom 6T SRAM Bitcell → 16×16 / 32×32 Tiled Array + Periphery**
  - **Hands-Dirty Milestones:**
    1. Hand-draw a minimum-DRC-pitch 6T bitcell in Virtuoso so `VDD`, `VSS`, `WL`, `BL`, and `BLB` abut cleanly when mirrored in X and Y.
    2. Tile into a 16×16 (or 32×32) array with edge dummy cells and well-tap straps every $N$ columns.
    3. Hand-draw pitch-matched periphery blocks (precharge/equalizer, column mux, latched differential sense amp, and wordline driver) aligned to the exact bitcell pitch.
    4. Run full-array DRC/LVS + Quantus PEX; compare single-cell vs. full-array Read/Write butterfly SNM and measure real bitline RC access-time degradation.

- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` **Bandgap Reference & Capless LDO "IR-Drop Failure & Power-Mesh Redesign"**
  - **Hands-Dirty Milestones:**
    1. Verify Bandgap TC ($\text{ppm}/^\circ\text{C}$) and Capless LDO loop stability/PSRR in Spectre across PVT.
    2. Lay out the 1:8 common-centroid PNP BJT array, matched poly-resistor serpentines with dummies, and wide multi-finger pass-FET array.
    3. **Intentional Failure Step:** Route the pass-FET initially with narrow M2/M3 metal → extract Quantus PEX → observe load-regulation failure and IR drop under peak load current.
    4. **Manual Redesign:** Rebuild an electromigration-safe M4–M6 power grid with dense via arrays and dedicated Kelvin-sense feedback routing; prove restored PSRR and transient load regulation post-PEX.

- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` **ESD-Protected Padring & Mixed-Signal I/O Cell Mask Layout**
  - **Hands-Dirty Milestones:**
    1. Hand-draw a bondpad + GGNMOS clamp + dual-diode ESD protection cell with wide ESD `VDD`/`VSS` bus rails in Virtuoso.
    2. Add deep N-well / double guard-ring latch-up isolation structures separating noisy digital I/O from sensitive analog pins.
    3. Run foundry DRC, metal density, and **antenna rule** checks—manually fix antenna violations via metal jumpering and antenna diodes.
    4. Assemble a mini 4-side padring around one of your analog macros and verify clean top-level LVS.

- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` **High-Speed Differential Clock Buffer / Ring-VCO Symmetry & Shielding Layout**
  - **Hands-Dirty Milestones:**
    1. Lay out a differential CML/CMOS clock tree or 4-stage differential ring VCO with strictly matched `CLK_P` / `CLK_N` lengths and coplanar ground shields.
    2. Isolate the block with substrate-noise guard rings and balanced dummy loads on every stage.
    3. Extract Quantus PEX (RC + coupling capacitance `CC`) and measure pre- vs. post-layout oscillation frequency shift, duty-cycle distortion, skew, and SpectreRF phase noise.
    4. Manually trim wire parasitics to bring differential skew below your target ps budget.

- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` `🟣 [INNOVUS]` **Full-Custom 8-Bit Datapath Bit-Slice vs. Synthesized Standard-Cell Shootout**
  - **Hands-Dirty Milestones:**
    1. Hand-draw a pitch-matched 8-bit arithmetic slice (e.g., Kogge-Stone adder or Booth slice + custom TSPC DFFs) on a uniform standard-cell rail height in Virtuoso.
    2. Pass DRC/LVS and extract Quantus PEX to measure true post-layout delay, area, and switching energy.
    3. Synthesize and PnR the exact same 8-bit block in **Cadence Innovus** using standard cells.
    4. Publish a head-to-head PPA table (area $\mu\text{m}^2$, delay ps, power $\mu\text{W}$) explaining *where* custom layout wins and *why*.

---

## Track 2: Cadence Innovus — Manual Physical Design, Timing & Silicon Closure (`🟣 [INNOVUS]`)

*Target Roles: Physical Design (PnR) Engineer, STA / Timing Closure Engineer, Low-Power / Signoff Engineer.*
*Rule: Do NOT waste weeks copy-pasting RTL. Take proven open-source RTL (`PicoRV32`, `Ibex`, `SERV`, or `AES-128`) and spend 100% of your energy doing manual, iterative silicon closure in Innovus.*

- `⭐ [SHOWCASE]` `🟣 [INNOVUS]` **The 5-Iteration Timing & Congestion Closure Log (`PicoRV32` / `Ibex`)**
  - **Hands-Dirty Milestones:**
    1. **v1 (Default Failure):** Import netlist into Innovus with an aggressive clock period so WNS is deeply negative and routing congestion is red; save floorplan, congestion map, and `report_timing`.
    2. **v2 (Floorplan & Pin Tuning):** Manually adjust aspect ratio, utilization, and pin placement along module boundaries; re-run placement and record congestion drop.
    3. **v3 (Placement Blockages & Bounds):** Add soft/partial blockages around congested mux/register-file hotspots and region bounds for critical modules.
    4. **v4 (CCOpt Useful Skew):** Run CCOpt CTS, inspect the clock tree debugger, and apply useful skew to borrow slack on critical paths.
    5. **v5 (VT-Swap & Post-Route Opt):** Swap HVT/SVT/LVT cells and run post-route optimization until WNS $\ge 0$, TNS $= 0$, and DRC $= 0$; publish all 5 iterations side-by-side.

- `⭐ [SHOWCASE]` `🟣 [INNOVUS]` **Multi-Mode Multi-Corner (MMMC) Signoff & Hold-Fixing Lab**
  - **Hands-Dirty Milestones:**
    1. Manually construct `mmmc.tcl` defining both `func` and `scan` modes across SS/TT/FF PVT and RC-worst/RC-best corners.
    2. Write real SDC exceptions (`set_false_path`, `set_multicycle_path`, `set_clock_groups`) for async resets and CDC crossings—verify no unconstrained paths remain.
    3. Observe worst-case setup failing in SS/RC-worst while hold fails in FF/RC-best simultaneously.
    4. Manually close both setup and hold across every active analysis view without blowing up buffer area, documenting the exact top-5 failing paths before and after.

- `⭐ [SHOWCASE]` `🟣 [INNOVUS]` **Multi-Macro SoC Floorplanning, Halos & Macro-to-Register Timing Closure**
  - **Hands-Dirty Milestones:**
    1. Take a CPU core (`PicoRV32`/`Ibex`) + 2 to 4 hard SRAM/accelerator macros (LEF/LIB/GDS).
    2. Manually experiment with at least 3 macro placement topologies (perimeter, flyline-driven, channelized) using Innovus flylines to minimize macro-to-logic wirelength.
    3. Add routing halos, placement blockages in narrow channels, and macro power rings/stripes; fix every narrow-channel congestion hotspot.
    4. Close macro-pin setup/hold timing and verify zero DRC shorts at macro boundaries.

- `⭐ [SHOWCASE]` `🟣 [INNOVUS]` **Multi-Voltage & Power-Gated (UPF/CPF) Low-Power Physical Implementation**
  - **Hands-Dirty Milestones:**
    1. Partition a dual-block design (e.g., always-on RISC-V control + switchable AES/Systolic accelerator) into two voltage/power domains using a UPF/CPF file.
    2. Manually place the power-switch array, isolation cells, level shifters, and retention flops inside Innovus.
    3. Build separate PDN power rings/stripes for `VDD_AON` and `VDD_SW` without shorting domains.
    4. Run power-aware verification and compare leakage + dynamic power (mW) against the non-power-gated baseline.

- `⭐ [SHOWCASE]` `🟣 [INNOVUS]` **Signal Integrity (SI) Crosstalk Glitch & Dynamic IR-Drop / EM Rail Closure**
  - **Hands-Dirty Milestones:**
    1. Enable SI-aware delay calculation (`setDelayCalMode -SIAware true`) on a tightly routed block and locate real aggressor/victim nets causing delta-delay timing violations or noise glitches.
    2. Manually fix SI violations via non-default routing rules (NDR double-spacing), shielding, victim buffer insertion, and aggressor downsizing.
    3. Run static/dynamic IR-drop and electromigration (EM) rail analysis to generate an IR-drop heatmap with intentional hot spots.
    4. Manually widen power stripes / add via pillars in high-current regions until worst-case IR drop meets $< 5\%$ spec.

- `⭐ [SHOWCASE]` `🟣 [INNOVUS]` **Post-Route Metal-Only ECO Surgery (Functional & Hold-Time Patching)**
  - **Hands-Dirty Milestones:**
    1. Start from your completed, DRC-clean routed GDSII that includes pre-placed spare cells.
    2. Inject a real late-stage logic bug (e.g., inverted flag or missing gating condition) AND a post-route hold violation.
    3. Execute a strict **metal-only ECO** (`ecoDesign` / `ecoRoute`) in Innovus—wiring spare gates using only metal layers while freezing base layers (poly/diffusion/placement).
    4. Screenshot the exact metal patch overlay, verify zero new DRC/LVS errors, and confirm post-ECO timing closure.

- `⭐ [SHOWCASE]` `🟣 [INNOVUS]` **DFT Scan-Chain Stitching & Congestion-Driven Scan Reordering**
  - **Hands-Dirty Milestones:**
    1. Synthesize a design with scan-enabled flops and stitch multiple scan chains (recording the pre-reordering ratsnest/wirelength explosion).
    2. Run Innovus placement-aware **scan reordering** (`scanReorder`) and compare total wirelength, congestion, and hold-buffer count before vs. after.
    3. Close `scan_shift` mode hold timing in MMMC without degrading `func` mode setup slack.

---

## Track 3: Tang Nano 9K + Physical Benchtop Bring-Up (`⚡ [TANG 9K + BENCH]`)

*Target Roles: FPGA Engineer, Silicon Bring-Up / Validation Engineer, Hardware Security / Embedded SoC Engineer.*
*Rule: No simulation-only FPGA projects. Every project must involve real physical wiring, real external signals/sensors/monitors, and a live desk demo video.*

- `⭐ [SHOWCASE]` `⚡ [TANG 9K + BENCH]` **Real-World Power Profiling & Side-Channel CPA Attack/Defense Rig**
  - **Hands-Dirty Milestones:**
    1. Wire an **INA219** current sensor and a small **shunt resistor** inline with the Tang Nano 9K power rail on a breadboard/perfboard.
    2. Flash an AES-128 core onto the Tang Nano 9K driven by your Raspberry Pi/Arduino and log real physical mW vs. clock frequency (dynamic vs. static power plot).
    3. Capture real voltage-drop traces across the shunt resistor during AES encryptions and run Correlation Power Analysis (CPA) to observe real key-dependent leakage.
    4. Add a hardware countermeasure (random dummy cycles / masking / dual-rail balancing), re-measure on the exact same physical rig, and show the leakage peak collapse.

- `⭐ [SHOWCASE]` `⚡ [TANG 9K + BENCH]` **Live Physical Signal → HDMI Oscilloscope & 64-Pt FFT Spectrum Analyzer**
  - **Hands-Dirty Milestones:**
    1. Physically wire an external **SPI ADC** (and microphone or Arduino DAC/PWM waveform generator with a potentiometer) to Tang Nano 9K GPIO headers.
    2. Bring up bare-metal 720p HDMI output directly on a real physical monitor (proving PLL timing and TMDS serialization on silicon).
    3. Stream real ADC samples through a hardware trigger + dual-port BSRAM (or 64-pt streaming Radix-2 FFT) straight to the HDMI frame engine.
    4. Film a 60-second desk video turning a knob / sweeping frequency on the Arduino and watching the live oscilloscope waveform and FFT bars move in real time on the monitor.

- `⭐ [SHOWCASE]` `⚡ [TANG 9K + BENCH]` **Hardware Clock-Glitch Fault Injection Bench (Tang Nano 9K → Arduino Target)**
  - **Hands-Dirty Milestones:**
    1. Program an Arduino with a simple PIN-check or loop-counter firmware running off an external clock supplied directly by the Tang Nano 9K.
    2. Use the Tang Nano 9K's `rPLL` dynamic phase shifting and muxed clock-pulse logic to inject narrow, programmable clock glitches onto the Arduino clock line.
    3. Sweep glitch width and offset from your Raspberry Pi until you physically force the Arduino to skip a branch/instruction and bypass the check.
    4. Capture the exact glitch pulse and bypass proof on a logic analyzer/oscilloscope and document the physical timing window where faults occur.

- `⭐ [SHOWCASE]` `⚡ [TANG 9K + BENCH]` **Onboard 64 Mbit PSRAM Physical Calibration & Burst Bandwidth Bench**
  - **Hands-Dirty Milestones:**
    1. Bring up the Tang Nano 9K's physical onboard 64 Mbit HyperRAM/PSRAM chip from scratch—fighting real refresh timing, read-data latency, and phase alignment.
    2. Build an automated sweep over PLL phase offsets and clock frequencies (e.g., 50 MHz → 100+ MHz) running PRBS memory stress tests to find the real physical **passing eye window** on your specific board.
    3. Stream real sustained bursts (e.g., HDMI framebuffer or SPI capture) through PSRAM and log real measured MB/s throughput vs. theoretical peak.

- `⭐ [SHOWCASE]` `⚡ [TANG 9K + BENCH]` **Bare-Metal 720p HDMI Engine & Interactive Hardware Hardware-Debug Overlay**
  - **Hands-Dirty Milestones:**
    1. Close real Gowin `rPLL` (74.25 MHz pixel / 371.25 MHz 5× serializer) timing in `nextpnr-himbaechl` / Gowin EDA with zero negative slack.
    2. Bring up live 720p output on a physical monitor with hardware-rendered Conway's Game of Life or real-time zoomable Mandelbrot controlled via physical buttons/rotary encoder or UART.
    3. Overlay live internal FPGA telemetry (clock freq, LUT/FIFO fill level, real-time frame counter) rendered directly from hardware character ROM.

- `⭐ [SHOWCASE]` `⚡ [TANG 9K + BENCH]` **Multi-Sensor Physical Fusion Hub & Real-Time FOC Motor Bench**
  - **Hands-Dirty Milestones:**
    1. Wire real physical I2C/SPI IMU sensors (accelerometer/gyro) or a BLDC motor driver stage with dead-time protection to the Tang Nano 9K.
    2. Debug real-world pull-ups, bus arbitration, clock stretching, and noisy sensor spikes using an on-chip BSRAM logic analyzer dumped to GTKWave.
    3. Close a real-time fixed-point Kalman filter or FOC (Clarke/Park/SVPWM) loop on hardware and film the physical sensor/motor responding with measured microsecond loop latency.

- `⭐ [SHOWCASE]` `⚡ [TANG 9K + BENCH]` **Overnight Raspberry Pi ↔ Tang Nano 9K Silicon HIL Stress Rig**
  - **Hands-Dirty Milestones:**
    1. Wire a high-speed SPI/parallel bus between your Raspberry Pi and Tang Nano 9K (with proper ground returns and level-safe 3.3V wiring).
    2. Deliberately stress async clock-domain crossings (unrelated Pi SPI clock vs. FPGA PLL clock) across millions of real hardware packets overnight.
    3. Intentionally inject a bad synchronizer first to capture a real physical metastability/corrupted-packet failure on silicon, then fix it with your Gray-code Async FIFO and prove 0 errors over 10M+ physical transactions.

---

## Track 4: Flagship Hands-Dirty Capstones

Pick **one** capstone aligned with your target job role:

- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` `🟣 [INNOVUS]` **Capstone A — Full Mixed-Signal IC (SAR ADC or Charge-Pump PLL)**
  - Hand-draw the analog front-end (StrongARM comparator + common-centroid CDAC, or PFD/CP/VCO) in **Virtuoso XL** (DRC/LVS/Quantus PEX), implement the digital SAR/divider block in **Innovus**, integrate both in **Virtuoso AMS**, and close post-layout INL/DNL or phase noise across PVT.

- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` **Capstone B — Tapeout-Ready Full-Custom Silicon Macro & Padframe**
  - Hand-craft a Bandgap + Capless LDO + 32×32 6T SRAM slice inside an ESD-protected padframe in **Virtuoso XL/GXL**—zero DRC/LVS/Antenna errors, full Quantus QRC PEX PVT/Monte Carlo signoff, and live voice walkthrough of your mask hierarchy.

- `⭐ [SHOWCASE]` `🟣 [INNOVUS]` `⚡ [TANG 9K + BENCH]` **Capstone C — Full-Stack Physical SoC (Innovus Multi-Macro Signoff + Real Silicon Bring-Up)**
  - Run a pipelined RV32IM SoC (`PicoRV32`/`Ibex` + custom peripheral) live on the **Tang Nano 9K** booting C firmware over real UART/SPI/HDMI, then take the exact SoC + hard SRAM macros through **Cadence Innovus** (5-iteration floorplan, MMMC, UPF power gating, SI/IR-drop, and a metal-only ECO).

- `⭐ [SHOWCASE]` `⚡ [TANG 9K + BENCH]` `🟣 [INNOVUS]` **Capstone D — Physical Hardware Security Bench & Silicon Hardening**
  - Build a live desk side-channel CPA + clock-glitch attack rig against AES on the **Tang Nano 9K** using real shunt/INA219 hardware measurements, implement hardware countermeasures, prove attack failure on the physical bench, and close the hardened macro in **Innovus**.

---

## Hands-Dirty Execution Roadmap

| **Phase** | **Focus** | **Primary Lab Environment** | **Mandatory Proof-of-Work Milestone** |
|---|---|---|---|
| **Phase 1** | Physical Bench & Real Signals | Tang Nano 9K + Pi/Arduino + ADC/Monitor | Live HDMI/PSRAM or HIL Metastability Fail→Fix + 60s Desk Video |
| **Phase 2** | Manual Digital PnR Closure | **Cadence Innovus** (45 nm / ASAP7) | 5-Iteration `PicoRV32` Closure Log + MMMC + Metal-Only ECO |
| **Phase 3** | Full-Custom IC Mask Layout | **Cadence Virtuoso** (XL/GXL + Quantus PEX) | Bad-vs-Good Diff-Pair Shootout + Op-Amp + 16×16 6T SRAM + Bandgap/LDO IR Redesign |
| **Phase 4** | Flagship Unfakeable Capstone | Virtuoso + Innovus + Physical Bench | One complete Capstone (A, B, C, or D) + `debug_log.md` + Live Voice Walkthrough |

---

## Core Reference Textbooks
- **Custom Layout & Mask Design:** Alan Hastings (*The Art of Analog Layout*)
- **Analog Circuit Design:** Behzad Razavi (*Design of Analog CMOS Integrated Circuits*)
- **Digital VLSI & Physical Design:** Weste & Harris (*CMOS VLSI Design: A Circuits and Systems Perspective*)
- **Computer Architecture:** Patterson & Hennessy (*Computer Organization and Design — RISC-V Edition*)
