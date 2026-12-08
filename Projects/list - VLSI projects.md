

  

### Summary Checklist: "Homework Mode" vs. "VLSI Job-Ready Mode"

| Step              | What Basic AI Tells You to Do                  | What You Must Do for a VLSI Job                                                   |
| ----------------- | ---------------------------------------------- | --------------------------------------------------------------------------------- |
| **Design**        | Jump straight into coding Verilog              | Draw block diagram & FSM states first                                             |
| **Coding**        | Write quick RTL, ignore warnings               | Parameterized RTL + zero Verilator `--lint-only` warnings                         |
| **Testing**       | Write a manual `initial` block, stare at waves | Python Golden Model + Cocotb randomized tests + SVA                               |
| **Proof**         | None                                           | SymbiYosys formal proof of no deadlocks/overflows                                 |
| **FPGA**          | Run Vivado behavioral sim                      | Yosys/nextpnr PnR on Tang Nano 9K + Pi/Arduino HIL test                           |
| **ASIC**          | None                                           | OpenLane Sky130 / **Cadence Innovus** flow → GDSII + MMMC STA & PPA signoff       |
| **Analog / Mask** | Schematic-only SPICE                           | **Cadence Virtuoso** XL/GXL + Spectre + DRC/LVS + Quantus PEX post-layout signoff |
| **Portfolio**     | Upload raw `.v` files                          | `Makefile` / Tcl / SKILL scripts + Block Diagram + PPA Table + Real Bug Log       |

### How to Adapt This Pipeline Across Your Curriculum

Not every project in your list is a pure digital RTL block. Adjust Stages 5 & 6 depending on the track:

- **Digital Foundations, Processors & DSP:** Run all 7 stages identically. Compare different architectures in your PPA table (e.g., Ripple-Carry vs. Kogge-Stone adder area, delay, and power on Tang Nano 9K, Sky130, and 45 nm/ASAP7 in **Cadence Innovus**).
    
- **FPGA Interfacing & Hardware-Software Co-Design:** Focus heavily on **Stage 5**. Use your Raspberry Pi as an automated `pytest` controller over SPI/UART/GPIO, and wire up your **INA219 sensor** to measure real milliwatts on the Tang Nano 9K power rail.
    
- **ASIC Physical Design (`🟣 [INNOVUS]` / OpenLane):** Start with an already-verified RTL block from Phase 1/3, then spend your energy on **Stage 6**—building MMMC timing constraints, UPF/CPF power domains, macro floorplans, CCOpt clock tree synthesis, SI/IR-drop closure, and metal-only ECOs in **Cadence Innovus** (and benchmarking against OpenROAD/OpenLane 2).
    
- **Analog, Mixed-Signal & Custom Mask Layout (`🔴 [VIRTUOSO]`):** Replace Stages 2–5 with **Virtuoso Schematic → Spectre / ADE Explorer-Assembler PVT & Monte Carlo → Virtuoso Layout XL/GXL (ModGen, common-centroid, guard rings) → PVS/Calibre DRC & LVS → Quantus QRC PEX post-layout verification** (or Xschem/Ngspice/Magic on Sky130), then unite analog + Innovus digital blocks in Stage 6/7.
    



**Hardware Allocation**

  

|**Platform**|**Primary Role**|**Capacity Limit**|**Target Workloads**|
|---|---|---|---|
|**Tang Nano 9K**|RTL prototyping|8,640 LUT4s|Pipelined RV32I, interfaces, HDMI, small DSP|
|**High-End PC / Linux Lab**|Commercial & Open EDA|Workstation RAM/CPU|**Cadence Innovus**, **Cadence Virtuoso**, OpenLane GDSII, UVM, Spectre/SPICE, superscalar cores|
|**Raspberry Pi**|HIL host controller|Linux GPIO speed|Automated Cocotb/pytest regression, SPI master|
|**Arduino**|Mixed-signal stimulus|16 MHz MCU|ADC sensor streaming, fault-injection target|
|**Discrete Parts**|Physical instrumentation|Breadboard parasitics|R-2R DAC, INA219 power rig, shunt side-channel|

The table above maps each piece of your hardware kit to its highest-value engineering role so you never bottleneck a large ASIC design on a small FPGA.

  

**Toolchain Setup**

  

- **RTL Simulation:** Install Verilator, Icarus Verilog, GTKWave, and Cocotb on Linux (or WSL2) to run cycle-accurate C++ and Python testbenches before touching hardware.
    
      
    
- **Open FPGA Flow:** Configure Yosys, nextpnr-himbaechl, Project Apicula, and openFPGALoader alongside vendor Gowin EDA to compare open-source versus proprietary synthesis results.
    
      
    
- **Commercial ASIC & Custom IC Stack (Cadence):**
  - **Digital PnR (`🟣 [INNOVUS]`):** Cadence **Innovus** (plus Genus/Tempus/Voltus if available) targeting **GPDK045 (45 nm)**, **ASAP7 (7 nm FinFET)**, Sky130, or university TSMC/GF PDKs for industry-standard MMMC, CCOpt CTS, UPF/CPF low-power, SI, and ECO flows.
  - **Analog & Custom Mask Layout (`🔴 [VIRTUOSO]`):** Cadence **Virtuoso Schematic & Layout Suite XL/GXL**, **ADE Explorer/Assembler + Spectre/SpectreRF**, **PVS/Pegasus/Calibre** (DRC/LVS), **Quantus QRC** (PEX), and **SKILL** scripting for PCells and layout automation.
    
      
    
- **Open-Source ASIC & Analog Flow:** Deploy OpenLane 2, OpenROAD, SkyWater Sky130 PDK, Magic, KLayout, Netgen, Xschem, and Ngspice in Docker for portable GitHub-reproducible tapeout flows (e.g., Tiny Tapeout).
    
      
    
- **Automation Stack:** Standardize every project with GNU Make, **Innovus Tcl/CUI**, **Cadence SKILL**, Python golden models, and Git version control to mirror professional EDA workflows.
    
      
    

**Project Tagging Legend**

- `⭐ [SHOWCASE]` — **Graduate-job / industry portfolio showcase-level project** (resume centerpiece when executed with the 7-Stage Pipeline).
- `🧱 [FOUNDATION]` — **Stepping-stone / building-block project** (essential for learning; bundle into a larger system or deep PPA/Formal/GDSII study for portfolio impact).
- `⚡ [TANG 9K]` — **Qualifies & fits on Tang Nano 9K** (within 8,640 LUT4s, 26 BSRAMs, 20× 18×18 DSPs, 64 Mbit PSRAM).
- `🟣 [INNOVUS]` — **Cadence Innovus** digital physical design / PnR / signoff project (45 nm / ASAP7 / Sky130).
- `🔴 [VIRTUOSO]` — **Cadence Virtuoso** analog schematic, Spectre simulation, custom mask layout, PEX, or SKILL project.
- `🖥️ [PC / SKY130]` — **PC simulation, OpenLane Sky130, or EDA software** (does not run on Tang Nano 9K).

---

**Digital Foundations**

  

- `🧱 [FOUNDATION]` `⚡ [TANG 9K]` **Parameterized ALU:** Design a configurable arithmetic logic unit supporting arithmetic, bitwise logic, shifts, and status flags (Zero, Carry, Overflow, Negative) with a self-checking testbench.
    
      
    
- `🧱 [FOUNDATION]` `⚡ [TANG 9K]` **Barrel Shifter Library:** Build single-cycle logarithmic barrel shifters, priority encoders, and leading-zero counters optimized for minimal combinational logic depth.
    
      
    
- `🧱 [FOUNDATION]` `⚡ [TANG 9K]` **Adder PPA Study:** Implement Ripple-Carry, Carry-Lookahead, Carry-Select, and Kogge-Stone prefix adders, tabulating area, critical path delay, and power on both Gowin FPGA and Sky130 ASIC.
    
      
    
- `🧱 [FOUNDATION]` `⚡ [TANG 9K]` **Multiplier Comparison:** Synthesize Array, Wallace Tree, and Radix-4 Booth multipliers, comparing LUT fabric usage against hard Gowin 18x18 DSP slices and Sky130 standard cells.
    
      
    
- `🧱 [FOUNDATION]` `⚡ [TANG 9K]` **Hardware Dividers:** Architect restoring, non-restoring, and SRT radix-2 fixed-point dividers with early termination logic, analyzing latency-versus-area trade-offs.
    
      
    
- `🧱 [FOUNDATION]` `⚡ [TANG 9K]` **Pipelined CORDIC:** Build iterative and pipelined Coordinate Rotation Digital Computer cores to compute sine, cosine, arctangent, and vector rotations using only shifts and adds.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **IEEE-754 FPU:** Design a pipelined 32-bit floating-point adder, multiplier, and FMA supporting subnormal numbers, all four IEEE-754 rounding modes, hardware exception flags, Berkeley TestFloat verification, and Sky130 GDSII PPA signoff.
    
      
    
- `🧱 [FOUNDATION]` `⚡ [TANG 9K]` **Three-Block FSMs:** Write clean, synthesizable finite state machines (traffic controller or packet parser) using distinct state, next-state, and output blocks, then formally prove deadlock freedom.
    
      
    
- `🧱 [FOUNDATION]` `⚡ [TANG 9K]` **CDC Lab:** Build two-flip-flop synchronizers, pulse synchronizers, and req-ack handshakes, intentionally injecting setup/hold violations in simulation to observe metastability failures.
    
      
    
- `🧱 [FOUNDATION]` `⚡ [TANG 9K]` **Async Gray-Code FIFO:** Architect a dual-clock FIFO using Gray-code pointers and two-stage synchronizers to safely stream data between unrelated Raspberry Pi and FPGA clock domains (upgrade to showcase-level by proving full/empty safety with SymbiYosys formal verification).
    
      
    
- `🧱 [FOUNDATION]` `⚡ [TANG 9K]` **CRC and PRBS Engine:** Create a parallelizable Cyclic Redundancy Check (CRC-32) generator paired with an LFSR Pseudo-Random Binary Sequence (PRBS) link tester.
    
      
    

**FPGA Interfacing**

  

- `🧱 [FOUNDATION]` `⚡ [TANG 9K]` **UART with Flow Control:** Build a full-duplex UART transceiver with programmable baud generators, hardware RTS/CTS handshaking, majority-vote noise filtering, and internal FIFOs.
    
      
    
- `🧱 [FOUNDATION]` `⚡ [TANG 9K]` **High-Speed SPI Core:** Design a configurable SPI master and slave supporting all four clock polarity/phase modes, validated at 50 MHz against a Raspberry Pi traffic generator.
    
      
    
- `🧱 [FOUNDATION]` `⚡ [TANG 9K]` **Multi-Master I2C:** Implement a state-machine I2C controller supporting clock stretching, bus arbitration, and multi-byte bursts to read real-time data from discrete IMU or temperature sensors.
    
      
    
- `🧱 [FOUNDATION]` `⚡ [TANG 9K]` **Dead-Time PWM Driver:** Architect a multi-channel PWM motor and inverter controller featuring programmable dead-time insertion and hardware fault-shutdown inputs.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **Bare-Metal HDMI Engine:** Write an 8b/10b TMDS serializer from scratch on the Tang Nano 9K to output 720p video test patterns, Conway's Game of Life, and zoomable Mandelbrot fractals.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **Hardware Sprite Terminal:** Design a VGA/HDMI text terminal and 2D tile graphics engine using character ROMs, hardware collision detection, and alpha blending.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **On-Chip Logic Analyzer:** Build an internal triggerable logic analyzer that samples internal FPGA signals into Gowin BSRAM and streams captured waveforms over UART to GTKWave.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **Digital Oscilloscope:** Combine an external high-speed SPI ADC, hardware trigger logic, dual-port video RAM, and your HDMI engine to build a real-time storage oscilloscope.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **PSRAM Memory Controller:** Write a custom delay-locked state machine to initialize and execute burst reads and writes on the Tang Nano 9K's onboard 64 Mbit PSRAM.
    
      
    
- `🧱 [FOUNDATION]` `⚡ [TANG 9K]` **Reciprocal Frequency Meter:** Implement a high-precision frequency and period counter using reciprocal counting across a reference PLL clock and external signal input.
    
      
    
- `🧱 [FOUNDATION]` `⚡ [TANG 9K]` **PLL Jitter Lab:** Configure the Gowin rPLL to synthesize multiple clock domains, perform dynamic phase shifting, and measure real-world clock jitter on an external scope.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **10/100 Ethernet MAC & UDP/IP Offload Engine:** Implement an RMII PHY interface, hardware CRC-32 framing, ARP responder, and zero-copy UDP/IP packetizer for deterministic low-latency streaming over Ethernet.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **USB 1.1 Full-Speed Device Controller (SIE):** Build a bare-metal USB Serial Interface Engine from scratch (DPLL clock recovery, NRZI encoding, bit-stuffing, CRC5/CRC16, endpoint FIFOs) enumerating as a CDC-ACM device on Linux/Windows.
    
      
    

**Processor Microarchitecture**

  

- `🧱 [FOUNDATION]` `⚡ [TANG 9K]` **Single-Cycle RV32I:** Design a baseline 32-bit RISC-V processor in Verilog executing the full RV32I base integer instruction set, verified with programs compiled via the RISC-V GNU toolchain.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **Five-Stage Pipelined Core:** Upgrade your RV32I CPU into a five-stage pipeline with full data-forwarding multiplexers, load-use hazard stall logic, and branch flush control.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **Branch Predictor Study:** Implement static, 2-bit saturating counter BHT, and Gshare branch predictors with a Branch Target Buffer (BTB), benchmarking Instructions Per Cycle (IPC) across Dhrystone loops.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **RV32IM Hardware Extension:** Integrate your custom Booth multiplier and non-restoring divider into the pipeline execution stage to support the standard M-extension ISA.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **L1 Cache Hierarchy:** Build direct-mapped instruction and two-way set-associative write-back data caches using BSRAM, complete with LRU replacement, dirty bits, and hit/miss performance counters.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **Bus Interconnect Fabric:** Architect an AXI4-Lite or Wishbone crossbar switch and an APB peripheral bridge with round-robin arbitration and memory-mapped address decoding.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **Scatter-Gather DMA:** Design a Direct Memory Access engine coupled with an ECC (SECDED Hamming code) memory controller to move sensor bursts into RAM without CPU intervention.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **Tang Nano RISC-V SoC:** Integrate your pipelined core, cache, bus fabric, UART, SPI, timer, and PLIC/CLINT interrupt controllers on the Tang Nano 9K, booting bare-metal C firmware.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **Custom ISA Extension:** Add custom SIMD dot-product or bit-manipulation instructions to your RISC-V decode/execute stages, modifying the assembler to emit custom opcodes.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **RISC-V JTAG Hardware Debug Module (DTM + DM):** Implement the RISC-V External Debug Spec (TAP controller, Debug Transport Module, Program Buffer, hardware breakpoints) so OpenOCD + GDB can halt, single-step, and inspect live registers on the Tang Nano 9K.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **Core Benchmarking Study:** Synthesize open-source SERV (bit-serial) and PicoRV32 cores alongside your custom CPU on the Tang Nano 9K and Sky130 to compare LUTs, Fmax, and energy per instruction.
    
      
    
- `⭐ [SHOWCASE]` `🖥️ [PC / SKY130]` **Cache-Coherent Dual-Core RV32I (MESI Snooping):** Build a dual-core shared-memory multiprocessor with private L1 caches and a snooping MESI coherence protocol, formally proving cache coherence invariants with SymbiYosys.
    
      
    
- `⭐ [SHOWCASE]` `🖥️ [PC / SKY130]` **Out-of-Order Simulator:** Use your PC to design and simulate a Tomasulo-based out-of-order execution engine in SystemVerilog featuring Reservation Stations, register renaming, and a Reorder Buffer.
    
      
    
- `⭐ [SHOWCASE]` `🖥️ [PC / SKY130]` **Superscalar & Vector Unit:** Architect a dual-issue superscalar pipeline or a 4-lane SIMD vector co-processor with a custom Python assembler for parallel matrix workloads.
    
      
    

**DSP and Accelerators**

  

- `🧱 [FOUNDATION]` `⚡ [TANG 9K]` **FIR Filter Architectures:** Build Direct, Transposed, Symmetric, and multiplierless Distributed Arithmetic FIR filters, analyzing fixed-point quantization noise against floating-point Python models.
    
      
    
- `🧱 [FOUNDATION]` `⚡ [TANG 9K]` **IIR Biquad Equalizer:** Design a cascaded fixed-point IIR audio filter, studying coefficient sensitivity, overflow saturation logic, and zero-input limit-cycle oscillations.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **Streaming Radix-2 FFT:** Implement a 64-point pipelined Fast Fourier Transform spectrum analyzer fed by an external microphone/ADC and rendered in real time over HDMI.
    
      
    
- `🧱 [FOUNDATION]` `⚡ [TANG 9K]` **CIC Decimation Chain:** Build a Cascaded Integrator-Comb filter and polyphase FIR decimator to downsample high-rate bitstream data from an I2S MEMS microphone.
    
      
    
- `🧱 [FOUNDATION]` `⚡ [TANG 9K]` **Sigma-Delta ADC/DAC:** Model a first-order and second-order Sigma-Delta modulator in Verilog paired with an external discrete RC low-pass stage to perform analog-to-digital conversion.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **Systolic Array Engine:** Construct a 4x4 (fits cleanly on Tang Nano 9K DSPs) or 8x8 (Sky130 / tight on 9K) weight-stationary systolic array to perform parallel matrix multiplication with local register-to-register routing.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **Quantized CNN Accelerator:** Build an INT8 or Binarized Neural Network (XNOR-popcount) inference engine with hardware ReLU/Sigmoid LUTs and zero-skipping sparsity logic for MNIST classification.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **Streaming Vision Pipeline:** Use FPGA line buffers to compute real-time 3x3 Sobel edge detection and Gaussian blur convolutions on incoming video frames with zero frame-buffer latency.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **Real-Time Hardware JPEG / QOI Image Encoder:** Implement a streaming 8×8 2D-DCT + quantization + ZigZag/RLE pipeline (or QOI lossless encoder) that compresses incoming camera/SPI frames in real time with minimal BSRAM buffering.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **Cryptographic Cores:** Implement iterative and pipelined AES-128, ChaCha20 stream cipher, and SHA-256 hash engines, validating throughput against NIST test vectors.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **Forward Error Correction:** Design a hardware Hamming SECDED, Reed-Solomon, or hard-decision Viterbi convolutional decoder to correct burst errors over noisy communication links.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **SDR Baseband Modem:** Combine a Direct Digital Synthesizer (DDS/NCO), digital mixer, and matched filter to modulate and demodulate FSK and BPSK baseband signals in hardware.
    
      
    

**Hardware-Software Co-Design**

  

- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **Multi-Sensor Fusion Hub:** Acquire concurrent data from multiple I2C/SPI accelerometers and gyroscopes on the FPGA, run a fixed-point hardware Kalman filter, and stream fused orientation to the Raspberry Pi.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **High-Speed Pi-to-FPGA Link:** Build a custom packetized SPI protocol with hardware CRC-32 checking and DMA storage to stream megabits per second between your Raspberry Pi and Tang Nano 9K.
    
      
    
- `🧱 [FOUNDATION]` `⚡ [TANG 9K]` **Arduino Stimulus Generator:** Program your Arduino to act as a deterministic mixed-signal waveform, protocol-error, and asynchronous interrupt injector for FPGA stress testing.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **FOC Motor Controller:** Implement Field-Oriented Control hardware blocks (Clarke transform, Park transform, and Space Vector PWM) in Verilog to drive a brushless DC motor with ultra-low loop latency.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **Edge-AI PPA Shootout:** Run the exact same quantized neural network or PID control loop across your Arduino, Raspberry Pi, and Tang Nano 9K, publishing a latency, throughput, and joules-per-inference comparison table.
    
      
    
- `🧱 [FOUNDATION]` `⚡ [TANG 9K]` **INA219 Power Rig:** Wire an INA219 current-sensing module onto the Tang Nano 9K power rail, logging real dynamic versus static power dissipation via Arduino/Pi across varying clock frequencies.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **Hardware Security Lab:** Use your power-measurement rig and FPGA PLL delay lines to build a Ring Oscillator PUF, a metastable TRNG, a Side-Channel Correlation Power Analysis (CPA) rig, and a clock-glitch fault injector.
    
      
    

**Verification Engineering**

  

- `🧱 [FOUNDATION]` `🖥️ [PC / SKY130]` **Constrained-Random Cocotb:** Write Python-driven randomized testbenches in Cocotb that stress-test your ALU, caches, and DSP cores against golden NumPy and PyCryptodome models.
    
      
    
- `⭐ [SHOWCASE]` `🖥️ [PC / SKY130]` **SystemVerilog UVM Lite:** Build a modular SystemVerilog verification environment in Verilator featuring drivers, monitors, agents, scoreboards, and functional coverage collection.
    
      
    
- `⭐ [SHOWCASE]` `🖥️ [PC / SKY130]` **AXI4-Lite / AXI-Stream Verification IP (VIP) Suite:** Architect a reusable, protocol-compliant VIP package with randomized master/slave BFMs, full SVA protocol checker suite, scoreboard, and functional/toggle coverage closure reports.
    
      
    
- `🧱 [FOUNDATION]` `🖥️ [PC / SKY130]` **Assertion-Based SVA:** Embed concurrent SystemVerilog Assertions directly into your AXI/Wishbone interconnects and FIFOs to catch protocol violations on the exact offending clock cycle.
    
      
    
- `⭐ [SHOWCASE]` `🖥️ [PC / SKY130]` **Formal Verification Suite:** Use SymbiYosys and Z3/Boolector SMT solvers on your PC to mathematically prove that your FIFOs never overflow, arbiters never starve, and cryptographic keys never leak.
    
      
    
- `⭐ [SHOWCASE]` `🖥️ [PC / SKY130]` **Bug-Injection Study:** Intentionally seed ten subtle architectural bugs (off-by-one counters, missing forwarding paths, CDC races) into your RTL and document your testbench's bug-detection rate.
    
      
    
- `⭐ [SHOWCASE]` `🖥️ [PC / SKY130]` **Stuck-At Fault Simulator:** Run gate-level fault simulation to measure what percentage of single stuck-at-0 and stuck-at-1 manufacturing defects your verification vectors successfully detect.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` **Automated HIL Regression:** Connect your Raspberry Pi GPIO pins to the Tang Nano 9K to run overnight pytest hardware-in-the-loop regressions that verify millions of physical silicon cycles.
    
      
    

**ASIC Physical Design (`🟣 [INNOVUS]` & OpenLane 2)**

  

- `🧱 [FOUNDATION]` `🟣 [INNOVUS]` `🖥️ [PC / SKY130]` **First RTL-to-GDSII Tapeout:** Push your parameterized ALU and CORDIC cores through **Cadence Innovus** (45 nm / ASAP7) and OpenLane 2 (Sky130), generating clean GDSII layouts with zero DRC/LVS errors and comparing commercial vs. open-source PPA.
    
      
    
- `⭐ [SHOWCASE]` `🟣 [INNOVUS]` **Multi-Mode Multi-Corner (MMMC) Timing Closure (45 nm / ASAP7):** Write a full `mmmc.tcl` covering functional + scan modes across SS/TT/FF PVT and RC-best/RC-worst extraction corners; run **Innovus CCOpt** CTS with useful skew, close setup/hold across all corners, and publish signoff QoR tables.
    
      
    
- `⭐ [SHOWCASE]` `🟣 [INNOVUS]` **Multi-Voltage & Power-Gated (UPF/CPF) Low-Power Block:** Architect a 2-voltage-domain subsystem (e.g., always-on RISC-V control + power-gated Systolic/Crypto accelerator) using **UPF/CPF** in Innovus—inserting level shifters, isolation cells, power switches, and retention flops, and quantifying dynamic + leakage power savings.
    
      
    
- `⭐ [SHOWCASE]` `🟣 [INNOVUS]` **Signal Integrity (SI) Crosstalk & IR-Drop / EM Closure:** Run SI-aware delay calculation (`setDelayCalMode -SIAware true`) in Innovus to detect and fix crosstalk delta-delay/glitch violations, then run static/dynamic IR-drop and electromigration (EM) rail analysis to optimize PDN metal strapping.
    
      
    
- `⭐ [SHOWCASE]` `🟣 [INNOVUS]` `🖥️ [PC / SKY130]` **Timing Closure Lab:** Intentionally over-constrain your clock period to induce negative slack, then close timing systematically via RTL pipelining, useful skew, VT-swapping (HVT/SVT/LVT), buffer resizing, and combinational cone restructuring.
    
      
    
- `⭐ [SHOWCASE]` `🟣 [INNOVUS]` `🖥️ [PC / SKY130]` **Floorplan and PDN Exploration:** Sweep core utilization percentages, aspect ratios, pin placements, and Power Distribution Network metal stripe pitches in Innovus/OpenROAD to minimize congestion, wirelength, and IR drop.
    
      
    
- `⭐ [SHOWCASE]` `🟣 [INNOVUS]` `🖥️ [PC / SKY130]` **Clock Tree Synthesis Study:** Compare conventional CTS, H-tree, and clock-mesh networks using **Innovus CCOpt**, logging clock skew, insertion delay, OCV impact, and clock-tree power dissipation.
    
      
    
- `⭐ [SHOWCASE]` `🟣 [INNOVUS]` `🖥️ [PC / SKY130]` **DFT Scan-Chain Insertion:** Replace standard flip-flops with scan-enabled flops, stitch a full boundary and internal scan chain (with scan-reordering in Innovus to minimize routing congestion), and generate ATPG test patterns.
    
      
    
- `⭐ [SHOWCASE]` `🟣 [INNOVUS]` `🖥️ [PC / SKY130]` **Hierarchical Macro-Hardening & Multi-Macro SoC Floorplan:** Harden an SRAM or accelerator macro separately (exporting LEF/GDS/LIB), then integrate multiple hard macros inside a top-level SoC floorplan in **Innovus** with routing halos, placement blockages, PDN rings, and macro-to-register timing closure.
    
      
    
- `⭐ [SHOWCASE]` `🟣 [INNOVUS]` `🖥️ [PC / SKY130]` **Post-Route Metal-Only ECO Flow:** Inject a functional or hold-timing bug into a post-route netlist and fix it using spare cells and metal-only Engineering Change Orders (`ecoDesign` / `ecoRoute` in Innovus or OpenROAD) without re-running full synthesis or placement.
    
      
    
- `⭐ [SHOWCASE]` `🟣 [INNOVUS]` **Reusable Innovus Tcl / CUI Automated PnR Flow:** Build a clean, parameterized `init → floorplan → power → place → ccopt → route → opt → signoff` Tcl/CUI script suite with automated QoR/timing/congestion report parsing that works across multiple RTL blocks.
    
      
    
- `⭐ [SHOWCASE]` `🖥️ [PC / SKY130]` **Tiny Tapeout Silicon Submission:** Package your best compact design (such as a custom RISC-V peripheral or DSP core) into the Tiny Tapeout harness to have it fabricated on a real multi-project wafer.
    
      
    

**Analog and Circuit VLSI (`🔴 [VIRTUOSO]` & Sky130)**

  

- `🧱 [FOUNDATION]` `🔴 [VIRTUOSO]` **CMOS Inverter & Ring Oscillator:** Characterize CMOS inverter Voltage Transfer Curves (VTC), noise margins, and a 7-stage ring oscillator across PVT corners using **Virtuoso Schematic + ADE Explorer/Assembler + Spectre**.
    
      
    
- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` **Custom Standard-Cell Library:** Hand-draw physical layouts for NAND2, NOR2, XOR2, and D-Flip-Flop cells in **Virtuoso Layout XL**, run PVS/Calibre DRC & LVS, extract RC parasitics with **Quantus QRC**, and characterize a Liberty `.lib` timing model.
    
      
    
- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` **gm/Id Op-Amp Design:** Design a two-stage Miller-compensated or folded-cascode differential operational amplifier in **Virtuoso + Spectre** using the modern transconductance-efficiency ($g_m/I_d$) methodology with ADE Assembler PVT & Monte Carlo sweeps.
    
      
    
- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` **Bandgap and Capless LDO Regulator:** Architect a temperature-independent CMOS bandgap voltage reference paired with a low-dropout (LDO) linear voltage regulator in **Virtuoso**, verifying PSRR, line/load transient regulation, and loop stability across corners.
    
      
    
- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` **6T SRAM Bitcell & Monte Carlo Yield Analysis:** Design a 6-transistor SRAM cell with sense amplifiers and precharge circuitry in **Virtuoso + Spectre**, running 1,000-point Monte Carlo process/mismatch simulations to plot Read/Write butterfly curves and $6\sigma$ yield.
    
      
    
- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` `🟣 [INNOVUS]` **Mixed-Signal SAR ADC & Charge-Pump PLL (Virtuoso AMS):** Co-simulate a transistor-level StrongARM comparator + capacitive DAC (or PFD/CP/VCO with SpectreRF phase noise) in **Virtuoso AMS** alongside Innovus-synthesized digital SAR/divider logic.
    
      
    

**Custom Layout & IC Mask Design (`🔴 [VIRTUOSO]` — Layout XL/GXL / PVS / Calibre / Quantus PEX / SKILL)**

*(Dedicated track for Analog Layout, Mask Design, Custom Digital, and Memory Layout Engineer roles. Every project must deliver: DRC-clean GDSII, LVS-clean report, Quantus QRC RC Parasitic Extraction (PEX), and pre- vs. post-layout Spectre verification.)*

- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` **Matched Differential Pair & Cascode Current Mirror Mask Layout:** Hand-craft a precision analog input stage and current mirror in **Virtuoso Layout XL/GXL** using **ModGen**, **common-centroid (`ABBA` / cross-quad)** and **interdigitated** fingering, poly/diffusion dummy devices, double guard rings (N+/P+ tap rings), and symmetric metal routing; quantify pre- vs. post-layout input-referred offset and CMRR via **Quantus PEX**.
    
      
    
- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` **Advanced-Node (45 nm / ASAP7) Layout-Dependent Effects (LOD / WPE) Study:** Lay out matched analog blocks and systematically demonstrate **Length of Diffusion (LOD)**, **Well Proximity Effect (WPE)**, and OD/Poly density dummy-fill effects—proving how common-centroid + dummy-device isolation slashes post-layout PEX Monte Carlo mismatch.
    
      
    
- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` **Full-Custom Two-Stage Miller Op-Amp Mask Layout:** Lay out your gm/Id Op-Amp end-to-end in **Virtuoso Layout XL**—integrating common-centroid input pair, matched current-mirror loads, MIM/MOM Miller compensation capacitor with grounded bottom-plate shielding, and latch-up compliant well ties; prove post-layout phase margin, UGBW, and slew-rate closure across PVT corners in Spectre.
    
      
    
- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` **Precision Binary-Weighted & Split-Capacitor CDAC Array Layout:** Design the mask layout for an 8-bit or 10-bit unit-capacitor MOM/MIM DAC array using common-centroid placement, dummy perimeter capacitors, and equal-length shielded top-plate routing to minimize parasitic mismatch; extract parasitics with **Quantus PEX** and simulate post-layout INL/DNL.
    
      
    
- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` **Full-Custom 6T SRAM Macro Slice (Bitcell Array + Periphery):** Push beyond a single bitcell by tiling a 16×16 or 32×32 pitch-matched 6T SRAM array in **Virtuoso** with custom-drawn wordline drivers, precharge/equalization blocks, column multiplexers, and differential sense amplifiers; run full-array DRC/LVS/Quantus PEX and verify post-layout read/write SNM and bitline access time.
    
      
    
- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` **Bandgap Reference & High-Current LDO Power-Stage Mask Layout:** Execute a full power-management mask layout featuring a 1:8 common-centroid PNP BJT array, matched poly-resistor serpentines with dummies, wide multi-finger pass-FET array with electromigration-safe metal strapping (M4–M6 power grid), and Kelvin sense routing to minimize IR drop; verify post-layout PSRR and line/load transient stability.
    
      
    
- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` **ESD-Protected Padring & Mixed-Signal I/O Cell Layout:** Hand-draw a silicon-ready analog/digital I/O pad cell in **Virtuoso** including bondpad, GGNMOS + dual-diode ESD clamp structures, deep N-well / double guard-ring latch-up isolation, wide ESD power/ground bus rails, and antenna-diode protection; pass strict DRC, density, and antenna checks.
    
      
    
- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` **High-Speed Differential Clock Buffer / Ring-VCO Mask Layout:** Lay out a symmetric differential CML/CMOS clock distribution tree or differential ring/LC VCO with matched wire parasitics, coplanar ground shielding, substrate-noise guard rings, and balanced load dummy cells; compare pre- vs. post-layout skew, duty-cycle distortion, and SpectreRF phase noise.
    
      
    
- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` `🟣 [INNOVUS]` **Full-Custom Datapath Bit-Slice & Liberty Characterization:** Hand-craft a pitch-matched 8-bit arithmetic bit-slice (e.g., Kogge-Stone adder or Booth partial-product slice + custom TSPC DFFs) on a uniform standard-cell grid in **Virtuoso**, characterize `.lib` timing/power models from Quantus PEX netlists, and publish a quantitative PPA comparison against **Innovus** synthesized standard cells.
    
      
    
- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` **Cadence SKILL PCell & Automated Layout Generator:** Write reusable **Cadence SKILL** scripts to build a parameterized cell (PCell)—such as a common-centroid MOM capacitor array or guard-ringed multi-finger transistor array—plus an automated pin/via/antenna audit utility for Virtuoso Layout.
    
      
    

**EDA and CAD Algorithms**

  

- `⭐ [SHOWCASE]` `🖥️ [PC / SKY130]` **Event-Driven Logic Simulator:** Write a gate-level digital logic simulator in C++ or Python supporting inertial/transport delays, four-state logic (0, 1, X, Z), and VCD waveform output.
    
      
    
- `⭐ [SHOWCASE]` `🖥️ [PC / SKY130]` **Graph-Based STA Engine:** Build a custom Static Timing Analyzer in Python that parses a synthesized Verilog netlist and Liberty file, builds a Directed Acyclic Graph, and calculates arrival/required times and slack.
    
      
    
- `⭐ [SHOWCASE]` `🖥️ [PC / SKY130]` **BDD & SAT Equivalence Checker:** Implement a Reduced Ordered Binary Decision Diagram (ROBDD) package or PySAT-based miter circuit tool to formally prove two netlists are boolean-equivalent.
    
      
    
- `⭐ [SHOWCASE]` `🖥️ [PC / SKY130]` **Simulated Annealing Placer:** Code a standard-cell placement tool in C++ that minimizes Half-Perimeter Wirelength (HPWL) via simulated annealing, exporting live animations of cell convergence.
    
      
    
- `⭐ [SHOWCASE]` `🖥️ [PC / SKY130]` **Lee / A-Star Maze Router:** Build a multi-layer grid router that routes multi-terminal nets around blockages while enforcing preferred metal layer directions and via penalties.
    
      
    
- `⭐ [SHOWCASE]` `🖥️ [PC / SKY130]` **Python Hardware Generator:** Use Amaranth HDL, MyHDL, or Chisel to build a highly parameterized hardware generator that emits optimized SystemVerilog for arbitrary filter taps or matrix dimensions.
    
      
    

**Flagship Capstones**

  

- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` `🟣 [INNOVUS]` **Capstone A (Full-Stack RISC-V SoC & Tapeout):** Boot C firmware on your pipelined RV32IM SoC on the Tang Nano 9K, verify it with Cocotb/Formal, and push the CPU core + hard SRAM macros through **Cadence Innovus** (MMMC + CCOpt + UPF) and OpenLane Sky130 to GDSII with full PPA signoff.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` `🟣 [INNOVUS]` **Capstone B (Edge-AI Accelerator & Quantization Flow):** Train a quantized neural network in PyTorch, export INT8 weights to a custom systolic array on the Tang Nano 9K, measure real power via INA219, and run multi-voltage power-gated PnR in **Cadence Innovus** (plus Sky130 GDSII).
    
      
    
- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` `🟣 [INNOVUS]` **Capstone C (Mixed-Signal SAR ADC IC):** Design a complete 8-bit/10-bit charge-redistribution SAR ADC with transistor-level StrongARM comparator + common-centroid CDAC in **Cadence Virtuoso** (DRC/LVS/Quantus PEX), synthesized digital calibration/SAR logic in **Innovus**, and full **Virtuoso AMS** mixed-signal co-verification.
    
      
    
- `⭐ [SHOWCASE]` `⚡ [TANG 9K]` `🟣 [INNOVUS]` **Capstone D (Hardware Security & Cryptoprocessor SoC):** Integrate AES-128, SHA-256, TRNG, and a Ring Oscillator PUF into an AXI4-Lite peripheral block, paired with a real side-channel CPA attack and mitigation report, plus Innovus physical implementation.
    
      
    
- `⭐ [SHOWCASE]` `🟣 [INNOVUS]` `🖥️ [PC / SKY130]` **Capstone E (Custom Superscalar / Out-of-Order Core + EDA Flow):** Design a dual-issue or Tomasulo out-of-order RISC-V processor on your PC accompanied by a custom Python assembler, UVM-style scoreboard, and hierarchical **Innovus** macro synthesis & timing closure.
    
      
    
- `⭐ [SHOWCASE]` `🔴 [VIRTUOSO]` **Capstone F (Tapeout-Ready Full-Custom Mixed-Signal Macro & Mask Signoff):** Combine a full-custom Bandgap + Capless LDO + Matched CDAC/Comparator or 32×32 6T SRAM macro inside an ESD-protected padframe in **Cadence Virtuoso XL/GXL**—delivering zero DRC/LVS/Antenna errors, Quantus QRC PEX post-layout PVT/Monte Carlo signoff, and a reusable **SKILL PCell** generator.
    
      
    

**Execution Roadmap**

  

|**Phase**|**Months**|**Primary Domain**|**Target Hardware / Tools**|**Milestone Deliverable**|
|---|---|---|---|---|
|**Phase 1**|1 to 2|Toolchain and RTL Foundations|PC + Tang Nano 9K|ALU, Adders, Booth, CORDIC, Async FIFO|
|**Phase 2**|3 to 4|FPGA Interfaces and Verification|Tang Nano + Pi/Arduino|UART, SPI, I2C, PSRAM, HDMI, Cocotb/Formal|
|**Phase 3**|5 to 7|Computer Architecture|Tang Nano + PC|5-Stage RV32IM SoC, Cache, Bus, C Firmware|
|**Phase 4**|8 to 10|ASIC PnR, Analog & Custom Layout|**Cadence Innovus + Virtuoso** (45 nm/ASAP7/Sky130)|MMMC/UPF GDSII, STA/SI/IR closure, 6T SRAM Macro, Op-Amp & CDAC Mask Layout (DRC/LVS/PEX) + SKILL PCell|
|**Phase 5**|11 to 12|Accelerators, EDA, and Capstone|Full Stack Lab + Cadence|Systolic CNN, Tapeout SoC, or Mixed-Signal IC + IEEE Paper|

Run verification (Cocotb + SymbiYosys) and ASIC physical implementation (**Cadence Innovus** / OpenLane PPA reports) continuously inside every phase rather than saving them for the final months.

  

**Portfolio Standards**

  

- **GitHub Repository Structure:** Give every project a clean directory layout (`rtl/`, `tb/`, `formal/`, `fpga/`, `asic/` or `innovus/`, `virtuoso/` or `layout/`, `scripts/`, `docs/`, `Makefile`) so recruiters can inspect your RTL, Innovus Tcl flows, SKILL scripts, and reports in seconds.
    
      
    
- **Mandatory README Visuals:** Include a high-resolution architectural block diagram, finite-state-machine diagram, annotated GTKWave/Spectre waveforms, **Innovus** floorplan/CTS/congestion screenshots, and **Virtuoso / KLayout** GDSII renders in every project README.
    
      
    
- **Quantitative PPA & Signoff Tables:** Report concrete engineering numbers for every block—LUT4 count, BSRAM usage, Fmax (MHz), ASIC cell area ($\mu\text{m}^2$), MMMC setup/hold slack, IR-drop, static/dynamic power (mW), and pre- vs. post-layout Quantus PEX specs.
    
      
    
- **Failure and Bug Logs:** Dedicate a section in each README to real bugs you caught (such as an async FIFO Gray-code glitch or setup-time violation) and show the before-and-after waveforms.
    
      
    
- **Technical Writing & Open Source:** Publish three deep-dive engineering blog posts, write an IEEE-format conference paper for your capstone, and submit documentation or bug fixes to Yosys, Cocotb, or OpenLane.
    
      
    
- **Core Reference Textbooks:** Keep Harris & Harris (Digital Design and Computer Architecture), Weste & Harris (CMOS VLSI Design), Razavi (Design of Analog CMOS Integrated Circuits), Hastings (The Art of Analog Layout), and Patterson & Hennessy (RISC-V Edition) beside your workstation.