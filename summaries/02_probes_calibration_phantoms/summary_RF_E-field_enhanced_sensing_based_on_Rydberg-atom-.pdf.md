# Summary for RF_E-field_enhanced_sensing_based_on_Rydberg-atom-.pdf

### 1. Core Method

- **Room-temperature Cs Rydberg-EIT Stark sensor** in a vapor cell: 852-nm probe on $6S_{1/2} \rightarrow 6P_{3/2}$ and coupling laser to Rydberg states $43D_{5/2}$ (also tested $60S_{1/2}$, $90S_{1/2}$).
- **Heterodyne readout:** A 63-MHz signal field and a local-oscillator (LO) field are combined on parallel-plate electrodes. They are read out as heterodyne modulation of EIT transmission.
- **Density-matrix model:** Stark shift is quadratic in total field, $\propto \alpha E_{total}^2$. With LO, detection becomes linear in the signal, with gain $\propto$ polarizability $\times E_{LO}$. Model predicts, and experiment confirms, an **optimum LO strength** for each state.
- **Theoretical comparison:** Sensitivity calculated vs. carrier frequency for quadratic (no LO) and linear (heterodyne) scaling against a 1-cm dipole antenna, assuming ground-state density $4 \times 10^{11} \text{ cm}^{-3}$ with 0.25% Rydberg fraction. Transit-time broadening $\Gamma_{tran} = 245$ kHz for $v = 217$ m/s and 1 mm beam FWHM dominates over Rydberg collisional broadening and EIT linewidth.

### 2. Main Conclusions

- **Without LO:** Minimum detectable field $\sim 10$ V/m.
- **With LO at optimum at 63 MHz:**
  - $43D_{5/2}$: optimum LO 26.2 V/m $\rightarrow$ **2.56 µV/cm** (3.63 µV/cm at 3 dB SNR)
  - $60S_{1/2}$: optimum LO 22.3 V/m $\rightarrow$ **3.35 µV/cm**
  - $90S_{1/2}$: optimum LO 3 V/m $\rightarrow$ **0.96 µV/cm/$\sqrt{\text{Hz}}$**, polarizability $\alpha = 3505$ MHz·cm²/V²

  Sensitivity improves with polarizability, and required optimum LO decreases for higher states.
- This is **about an order of magnitude better than prior MHz Rydberg sensors**.
- At 63 MHz, the sensor **approaches the theoretical limit for a 1-cm dipole antenna** ($\sim$60 MHz).
- Because Stark-based sensitivity is **carrier-frequency independent**, unlike a dipole whose sensitivity degrades at low frequency, surpassing dipole antennas **below 1 MHz** is projected.

### 3. Limitations / Future Work

- At 63 MHz performance only *approaches*, not yet surpasses, the 1-cm dipole limit.
- **Transit-time broadening dominates** the coherence/EIT linewidth, limiting sensitivity in the room-temperature vapor.
- Projected improvement below 1 MHz requires, based on the quantified E-field-to-readout transmission coefficient:
  1. Selecting **higher-polarizability Rydberg states**,
  2. **Optimizing LO field** per state, and
  3. **Eliminating screening** of the applied RF field in the cell/electrode geometry.