# Summary for CSI-free_Rotary_Antenna_Beamforming_for_Massive_RF.pdf

### 1. Core Method: What did they do?

The paper develops **CSI-free Rotary Antenna Beamforming (RAB)** for short-range Wireless Energy Transfer (WET) using a Uniform Linear Array (ULA). Instead of computing a full-CSI precoder, the array is mechanically/electronically rotated through $J$ angular positions $j$, each with transmit power $p_j$, and power is allocated across rotations via a max-min fairness LP in (17).

For human exposure, dosimetry is prioritized as **SAR (W/kg, tissue heating) over MPE (W/m²)**. A rotation-specific SAR constraint is introduced for each rotation $j$ and exposure scenario $z$:

$$ \mathrm{SAR}_{j,z} = p_j \mathbf{v}^H \mathbf{S}^{(z)} \mathbf{v} = \mathrm{Tr}(\mathbf{S}^{(z)}\mathbf{V}) = p_j s_z \le \delta_z $$

where $\mathbf{v}$ is the CSI-free precoder in (5), $\mathbf{S}^{(z)}$ is an $M \times M$ positive-definite conjugate-symmetric SAR measurement matrix per FCC constraint (whole-body, partial-body, feet, hands), and $\delta_z$ is the corresponding SAR limit.

For the specific precoder in (5), this simplifies analytically to:
$$ s_z = \sum_{l+m\ \mathrm{even}} S^{(z)}_{lm} - \sum_{l+m\ \mathrm{odd}} S^{(z)}_{lm} $$
which linearizes compliance to a simple power cap:
$$ p_j \le \min_z \delta_z / s_z \quad \text{for } j \in \mathcal{J}_{\mathrm{sar}} $$
where $\mathcal{J}_{\mathrm{sar}}$ are only the rotations whose main beams point toward nearby humans. These caps are added directly to the max-min LP (17).

In the numerical implementation, a **single 4×4 SAR matrix $\mathbf{S}$ (eq. 23)** is used with $M=4$. For RAB rotations 1–2, $\mathrm{SAR}_j = 1.18 p_j$, giving $p_j \le \delta/1.18$. This is contrasted with full-CSI benchmarking, where $\mathrm{SAR} = \mathrm{Tr}(\mathbf{S}\mathbf{V}_{\text{full-CSI}}) \le \delta$ is applied **globally** to all beams, because they are not rotation/location-specific.

### 2. Main Conclusions: What were the key dosimetry results?

The central dosimetry conclusion is qualitative in Part 1 and quantitative in Fig. 10: **RAB is significantly less sensitive to SAR constraints than full-CSI beamforming** and is claimed to be more EMF-friendly, because it does not require higher transmit power and RF pollution to achieve equivalent average RF gain.

Key quantitative result (Fig. 10, 32 devices, $M=4$):
- Unconstrained optimized RAB advantage over full-CSI: **~1.8 dB**
- At a tight limit $\delta = 0.25$ W/kg: advantage grows to **~5 dB**
- In the typical regulatory range $\delta = 1$–$2$ W/kg, full-CSI performance is seriously degraded by the global SAR constraint, while **RAB is no longer SAR-limited at $\delta \ge 1.25$ W/kg** for the adopted configuration.

This is presented as evidence that location-specific, rotation-wise caps are less restrictive than a global $\mathrm{Tr}(\mathbf{S}\mathbf{V})$ cap on a non-location-specific precoder.

### 3. Limitations / Future Work: What are the gaps?

No dedicated dosimetry validation or future-work agenda is presented. The gaps evident in the paper are:

- **No realistic dosimetry model:** No phantom model, tissue properties, operating frequency, or averaging mass (e.g., 1g/10g) are provided in Part 1. No SAR limits values, measurement procedures, or computed exposure results are given there — SAR appears only in notation.
- **Abstract implementation:** Numerical results use only a single abstract 4×4 matrix $\mathbf{S}$ (eq. 23) and a pointwise SAR model $\mathbf{v}^H\mathbf{S}\mathbf{v}$, with no anatomical model or experimental validation.
- **Limited scope of analysis:** Harvested power results are derived only for LOS/Rician channels and average RF gain under a **linear energy harvesting model**. No nonlinear EH, near-field, or body-shadowing effects are evaluated.
- **No new dosimetry methods in conclusion:** The final section contains only references — Khan et al. (2014) on SAR-constrained signal design, Chan & Means/FCC (2001) on FCC compliance evaluation, BSI (1999) for 30 MHz–6 GHz EMF evaluation, and iPhone XR RF exposure information — with no new data, measurements, or proposed dosimetric extensions.