# Summary for Monolayer_graphene_bolometer_as_a_sensitive_far-IR.pdf

### 1. Core Method

The paper proposes far-IR power dosimetry using a **5 µm² monolayer graphene hot-electron bolometer** coupled to a planar antenna on high-resistivity Si.

* **Suppressed diffusion cooling:** NbN/NbTiN Andreev contacts with $T_c \approx 13$–$14$ K suppress electron diffusion cooling to the leads.
* **Readout:** 10 GHz narrowband Johnson-noise thermometry (JNT) with $\Delta f = 10$ MHz. This:
  - enables frequency-domain multiplexing, and
  - exponentially suppresses microwave-photon cooling $G_\gamma$.
* **Thermal model:**
  - Electron heat capacity: $C_e \approx 5\times10^{-21}T$ J/K at $n=10^{12}$ cm$^{-2}$
  - Electron-phonon cooling: $G_{e\text{-}ph}=4\Sigma A T^3$, with $\Sigma = 0.5$ mW·m$^{-2}$·K$^{-4}$ measured for CVD graphene
  - Total thermal conductance $G = G_{e\text{-}ph}+G_\gamma$ in parallel
  - Time constant: $\tau = C_e/(G_{e\text{-}ph}+G_\gamma)$
  - Dark thermal-fluctuation NEP: $\mathrm{NEP_{TEF}}=\sqrt{4k_BT^2G}$
* **Recommended operating mode:** Photon counting with sufficient energy resolution and pulse-amplitude thresholding to reduce system-noise contribution between rare detection events.

### 2. Main Conclusions

* At the practical **50 mK operating point with 10 GHz readout**, both predicted thermal-fluctuation NEP and readout NEP$_{\mathrm{JNT}}$ are $\sim10^{-21}$ W·Hz$^{-1/2}$.
* Even at **1 K**, NEP remains $10^{-18}$–$10^{-17}$ W·Hz$^{-1/2}$.
* This enables **background-photon-noise-limited sensing of $\sim0.1$ aW radiation loads above 1 THz**, projected suitable for spaceborne spectrometers. Operation to 1 K is projected for low-resolution imagers.
* Unlike TES bolometers, the graphene HEB has **no hard saturation**. The practical optical-load limit is set by the NbN Andreev-contact critical temperature, 13–14 K:
  - $P_{\max} \sim 0.1$ nW/pixel from a 50 mK base
  - Dynamic range $P_{\max}\tau^{1/2}/\mathrm{NEP} \sim 70$–$80$ dB
* **Multiplexing:** $\sim$100 pixels at 50 MHz spacing via a 9 GHz kinetic-inductance parametric LNA with 6 GHz bandwidth and $-52$ dBm 1-dB compression.
* System advantages: no bias lines, individual SQUIDs, or per-pixel temperature tuning required.

### 3. Limitations / Future Work

* **Small heat capacity complicates photon counting:** The extremely small $C_e$ causes significant temperature variation during a photon pulse, complicating photon-statistics analysis despite thresholded photon counting being recommended.
* **Energy-resolution requirement:** Photon counting can only suppress system noise between rare events if sufficient energy resolution is achieved.
* **Optical-load ceiling:** Usable load is limited to $\sim0.1$ nW/pixel by heating to the 13–14 K Andreev-contact $T_c$, replacing TES-type hard saturation with a contact-$T_c$ limit.
* The $\sim10^{-21}$ W·Hz$^{-1/2}$ performance at 50 mK and $10^{-18}$–$10^{-17}$ W·Hz$^{-1/2}$ at 1 K are **model predictions** based on the assumed $C_e$, $G_{e\text{-}ph}$, and $G_\gamma$ parameters, requiring experimental realization of the proposed narrowband JNT multiplexed readout.