# Summary for Bistatic_Passive_Sensing_via_CSI_Power.pdf

Based on the technical details provided, here is the structured summary of the paper **WiDFS2.5**:

### 1. Core Method
The authors developed **WiDFS2.5**, a real-time passive sensing framework that utilizes **CSI (Channel State Information) power** rather than complex CSI for bistatic target tracking and gait recognition. 
*   **Mathematical Approach:** It utilizes the Hadamard product of CSI to inherently cancel time-varying phase offsets (TO, CFO, and PLL inconsistencies), eliminating the need for explicit hardware calibration.
*   **Signal Processing Pipeline:** A 3D Fourier transform pipeline is applied to the CSI-power cube to extract target delay, Angle of Arrival (AoA), and Doppler signatures.
*   **Optimization:** The framework employs **delay-AoA Gaussian focusing** and **mirror-contrast reweighting** to suppress noise and spectral leakage, and uses a physics-constrained **Extended Kalman Filter (EKF)** to track target trajectories and refine micro-Doppler features.

### 2. Main Conclusions
*   **Performance Metrics:** The system achieves an overall position error of **0.52 meters**.
*   **Robustness:** The multi-dimensional fusion (delay, AoA, and Doppler) significantly outperforms traditional Doppler-only baselines by providing resilience against sparse sampling, NLOS (Non-Line-of-Sight) multipath interference, noise, and non-rigid motion artifacts.
*   **Efficiency:** The method enables accurate human gait sensing and real-time tracking while maintaining robustness against common environmental signal distortions.
*   *(Note: The paper focuses exclusively on signal processing and ISAC; it contains no data or conclusions related to non-ionizing radiation dosimetry.)*

### 3. Limitations / Future Work
*   **Dosimetry/Biological Impact:** As noted in the provided text, the paper does not address non-ionizing radiation dosimetry, identifying it as outside the scope of this work.
*   **Future Scope:** While the paper demonstrates success in indoor/bistatic environments, the text implies that the focus remains on enhancing signal processing algorithms for human activity recognition and device-free tracking using Wi-Fi and LTE signals. Future work would likely continue to refine the precision of the EKF and the signal processing pipeline to handle increasingly complex multipath environments.