# Summary for Phase-sensitive_imaging_of_microwave_currents_in_s.pdf

**1. Core Method**  
- Implemented a *phase‑sensitive Laser‑Scanning Microscopy* (LSM) that locks a fast optical intensity modulator (modulating at **f/2**, i.e., half the microwave probe frequency) to the microwave signal.  
- The modulator creates a parametric **f/2** side‑band whose optical voltage contains both in‑phase and out‑of‑phase components; the local RF current amplitude is obtained from the **square‑root of the LSM voltage**, while the phase of the f/2 component directly maps the phase of the microwave current in the sample.  

**2. Main Conclusions (Dosimetry Results)**  
- The technique resolves **sign inversions of the microwave current phase** between adjacent antinodes of higher‑order standing‑wave modes (n = 2, 3) in a NbN Archimedean spiral resonator, confirming the theoretical standing‑wave structure.  
- It delivers **≈20 µm spatial resolution**, enabling full mapping of both **amplitude and phase** of microwave currents across complex planar superconductive circuits.  
- Demonstrated utility for **non‑ionizing radiation dosimetry** by producing micrometer‑scale current‑density profiles that can be directly compared with HFSS electromagnetic simulations.  

**3. Limitations / Future Work**  
- The authors note that the current implementation is limited to **planar, low‑loss resonator geometries** and requires precise synchronization of the optical modulator with the microwave source, which can be technically demanding.  
- No quantitative calibration of the LSM signal to absolute current‑density values is presented; future work should focus on **calibration standards** and **material‑independent scaling** for accurate dosimetry.  
- Extending the method to **three‑dimensional or heterogeneous superconductive structures**, higher‑frequency operation, and integration with real‑time imaging systems is identified as a key avenue for further development.