# Summary for Coherent_All-Optical_Radio_Frequency_Phase_Sensing.pdf

**1. Core Method**

- Rydberg electrometry dosimetry in a magnetically-compensated, room-temperature Cs cell.
- All-optical four-photon closed loop:
  - 895 nm probe, $\Omega/2\pi = 5.9$ MHz
  - 636 nm coupling, $\Omega/2\pi = 10$ MHz
  - 496 nm coupling, $\Omega/2\pi = 3.3$ MHz
  - 2262 nm coupling, $\Omega/2\pi = 2.5$ MHz
  - Closed by a 10.48 GHz RF field, $\Omega_{RF}/2\pi = 10.9$ MHz, horn 25 cm away, on the $40D_{3/2} \rightarrow 41P_{3/2}$ transition.
- RF phase is encoded linearly as a $\cos(\phi)$ modulation of probe transmission, avoiding a heterodyne local oscillator and its associated loss of transparency/bandwidth.
- Readout by lock-in I/Q demodulation of the probe-transmission oscillation. For sensitivity, the bandpass-filtered (1.8–2.3 MHz) amplitude $R = \sqrt{I^2+Q^2}$ at ~1.9 MHz was measured vs. calibrated RF field, time-averaged over $\tau = 0.4$ ms ($B = 2.5$ kHz).

**2. Main Conclusions**

- The probe oscillation tracked RF detuning from 2.2 to 10.2 MHz with a consistent $0.94 \pm 0.05$ kHz FWHM linewidth, i.e. ~ms coherence, APD-limited at 10 MHz.
- The system reproduced 100 ns-rise $180^\circ$ phase-step transients.
- Lock-in I/Q demodulation accurately decoded 20 kHz phase sequences alternating $0^\circ$ with $90^\circ$, $135^\circ$, and $180^\circ$, demonstrating quantitative simultaneous amplitude and phase readout.
- Dosimetric response $R$ vs. RF field is linear. Its intersection with the RF-off noise floor gives $E_{min} = 3.7 \pm 2.0$ mV/cm for phase retrieval, i.e. $75 \pm 39$ $\mu$V/cm/$\sqrt{\text{Hz}}$ at $\tau = 0.4$ ms. Note: main text misprints $E_{min}$ in $\mu$V/cm.

**3. Limitations / Future Work**

Performance is currently limited by:
- Transit-time broadening ($2\pi \times 1.4$ MHz)
- Doppler mismatch
- Laser phase noise