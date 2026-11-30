
### Chapter Execution Rule

Split every chapter into three blocks:

- **20% Worked Examples:** Trace solved problems step by step before reading theory.
    
- **60% Practice (5–8 Odd Problems or Code):** Solve odd-numbered textbook problems or write/debug embedded/HDL code without looking at solutions first.
    
- **20% Redraw from Memory:** Sketch schematics, state machines, timing waveforms, or driver call flows from memory, then check against the book.
    

### Phase 1: Instant Hands-On Hook (Start Here)

- **Digital Logic (Morris Mano — Ch. 4–7)**
    
    - **Focus:** Adders, multiplexers, decoders, finite state machines (FSMs), counters, and RAM.
        
    - **Goal:** Build core combinational and sequential blocks fast.
        
- **Analog Circuits (Sedra & Smith — Ch. 2 & 4)**
    
    - **Focus:** Op-amp configurations and slew rate; diode rectifiers, clippers, and Zener regulators.
        
    - **Goal:** Spot signal saturation, clipping limits, and basic regulation behavior quickly.
        
- **Embedded RTOS (Valvano Vol. 2 — Ch. 3–4)**
    
    - **Focus:** Context switching, round-robin and priority scheduling, semaphores, and watchdogs.
        
    - **Goal:** Get multitasking, concurrency primitives, and fault recovery running early.
        

### Phase 2: Core Interview Depth

- **CMOS VLSI (Weste & Harris — Ch. 1.4, 9, 10 & 4)**
    
    - **Focus:** CMOS gates, static vs. dynamic logic, setup/hold static timing analysis (STA) and synchronizers, and logical effort delay.
        
    - **Goal:** Master sizing for speed and avoiding metastability or race conditions.
        
- **Analog MOSFETs (Sedra & Smith — Ch. 5, 7, 8–10)**
    
    - **Focus:** MOSFET biasing, common-source (CS), common-gate (CG), and common-drain (CD) gain, current mirrors, differential pairs, and Miller frequency response.
        
    - **Goal:** Analyze small-signal gain, impedance, and dominant-pole roll-off.
        
- **Embedded Drivers & Control (Valvano Vol. 2 — Ch. 1.6–1.7, 2 & 10)**
    
    - **Focus:** Pointers and FIFOs, interrupts, ADC/DAC, UART/SPI/I2C, and PWM motor and PID control.
        
    - **Goal:** Write clean peripheral drivers and closed-loop control code.
        

### Phase 3: Systems & Polish

- **Digital Foundations & CPU (Morris Mano — Ch. 1.5, 2–3, 9–10)**
    
    - **Focus:** Two's complement overflow, Karnaugh maps (K-maps), NAND/NOR conversion, and ALU and control unit design.
        
    - **Goal:** Connect low-level Boolean simplification to datapath and control execution.
        
- **VLSI Power, Memory & DFT (Weste & Harris — Ch. 5–6, 11–12 & 15.5)**
    
    - **Focus:** Dynamic and leakage power, repeaters, adders, 6T SRAM, and scan design for testability.
        
    - **Goal:** Handle interconnect delay, memory cell trade-offs, and manufacturing test hooks.
        
- **RTOS Scheduling & IoT (Valvano Vol. 2 — Ch. 5 & 9)**
    
    - **Focus:** Priority inversion, rate monotonic scheduling (RMS), CAN, and BLE/MQTT.
        
    - **Goal:** Evaluate real-time schedulability and device-to-network communication.
        

### Skip Entirely (Low ROI for Interviews)

- **Mano:** Ch. 3.9–3.11 (Quine-McCluskey tabular minimization); Ch. 11–13 (legacy computer consoles and RTL, TTL, or ECL gates).
    
- **Sedra & Smith:** Ch. 3 (semiconductor physics); Ch. 6 (heavy BJT biasing—skim basics only if needed); Ch. 12–16 (power amplifiers and oscillators).
    
- **Weste & Harris:** Ch. 3 (fabrication chemistry); Ch. 8 (SPICE syntax); Ch. 13.5 (PLL math); Ch. 14.5 (chip economics).
    
- **Valvano Vol. 2:** Ch. 1.4–1.5 (assembly boilerplate); Ch. 6 (DSP filter math); Ch. 8 (SD/Flash file systems).
    

### Quick Reference Table

|**Phase**|**Track & Book**|**Key Chapters**|**Core Topics**|
|---|---|---|---|
|**1: Hook**|Digital (Mano)|Ch. 4–7|Adders, muxes, decoders, FSMs, counters, RAM|
|**1: Hook**|Analog (Sedra)|Ch. 2, 4|Op-amps, slew rate, rectifiers, clippers, Zeners|
|**1: Hook**|RTOS (Valvano)|Ch. 3–4|Context switch, RR/priority, semaphores, watchdogs|
|**2: Depth**|VLSI (Weste)|Ch. 1.4, 4, 9–10|CMOS gates, static/dynamic, STA/sync, logical effort|
|**2: Depth**|MOSFETs (Sedra)|Ch. 5, 7–10|Biasing, CS/CG/CD, mirrors, diff pairs, Miller BW|
|**2: Depth**|Drivers (Valvano)|Ch. 1.6–1.7, 2, 10|FIFOs, interrupts, ADC/DAC, UART/SPI/I2C, PWM/PID|
|**3: Polish**|CPU/Logic (Mano)|Ch. 1.5, 2–3, 9–10|2's comp overflow, K-maps, NAND/NOR, ALU/control|
|**3: Polish**|VLSI Sys (Weste)|Ch. 5–6, 11–12, 15.5|Power, repeaters, adders, 6T SRAM, scan DFT|
|**3: Polish**|RTOS/IoT (Valvano)|Ch. 5, 9|Priority inversion, RMS, CAN, BLE/MQTT|