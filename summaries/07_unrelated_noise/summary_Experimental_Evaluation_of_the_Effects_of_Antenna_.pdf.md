# Summary for Experimental_Evaluation_of_the_Effects_of_Antenna_.pdf

Based on the extracted technical details from the paper, here is the final structured summary:

### 1. Core Method
* **System & Setup:** Evaluated a bistatic 2.4 GHz quadrature Doppler radar system (0 dBm output power, direct-conversion receiver) using 16 different transmitter/receiver combinations of microstrip patch antennas (single linearly polarized [LP] patch, single circularly polarized [CP] patch, $2\times2$ LP array, and $2\times2$ CP array). 
* **Testing Techniques:** Utilized a linear actuator with an aluminum-foil plate for initial controlled movement simulations, and conducted human subject testing at distances of 0.5 m and 1.5 m. Human respiration and heart rates were validated against a Biopac MP150-OXE100 fingertip pulse sensor, with signals processed using fifth-order Butterworth filters and autocorrelation-based pitch-finding techniques.
* **Analytical Modeling:** Analyzed electromagnetic interactions using the bistatic radar equation, scattering amplitude functions, Bessel functions for baseband signals ($R_I$ and $R_Q$), and the Ray Tracing Technique coupled with the Rayleigh criterion to account for multipath fading, surface roughness, and polarization mismatch losses. Antenna coupling and isolation were measured using an Anritsu MS4647B 70-GHz VNA.

### 2. Main Conclusions (Dosimetry & Performance Results)
* **Optimal Configuration:** The combination of an LP single-patch transmitter and a CP $2\times2$ array receiver yielded the best performance (-6.41 dB amplitude, compared to -22.77 dB for the reverse configuration).
* **Noise and SNR Improvements:** The optimal configuration achieved a system noise floor of ~-85 dBm (about 10 dB lower than the standard LP-LP setup), significantly reduced signal leakage, and improved the signal-to-noise ratio (SNR) to 27.01 dB.
* **Nonreciprocity:** The study demonstrated system nonreciprocity (swapping Tx/Rx antennas altered peak signal values), driven by differences in radar cross-section characteristics and multipath fading.
* **Physiological Detection Accuracy:** At a distance of 1.5 m, the recommended antenna configuration significantly outperformed the standard LP-LP setup, increasing average heart rate detection accuracy (measured within a 2% margin of a reference pulse over 5 minutes) from approximately 75% to 88%, while successfully detecting respiration (20 breaths/min) and heartbeat (70 beats/min) rates.

### 3. Limitations / Future Work
*(Note: While the provided text directly focuses on the empirical performance, setup parameters, and improvements of the radar configurations, explicit limitations or future work gaps are not detailed in the extracted text excerpts.)*