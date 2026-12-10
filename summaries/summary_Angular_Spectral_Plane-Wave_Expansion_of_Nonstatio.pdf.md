# Summary for Angular_Spectral_Plane-Wave_Expansion_of_Nonstatio.pdf

### 1. Core Method: What did they do?

This is a theoretical paper on characterizing **time-varying RF fields in mode-stirred reverberation chambers** for EMC immunity testing. No phantom, probe, or chamber measurements are reported.

**Two approaches to the cavity field are contrasted:**
- **Modal expansions:** explicit cavity eigenmodes.
- **Angular-spectral plane-wave expansions (Eqs. 16-17):** plane waves integrated over $2\pi$ sr for a half-space or $4\pi$ sr for full space. This is used to obtain local-field statistics without explicit eigenmodes, specifically for highly overmoded cavities.

**Nonstationary field model:**
Nonstationarity is modeled as a slipping first-order Langevin-Itô process:

$$dY/dt + Y/\tau = X/\tau$$

where $X(t)$ is the stationary source/stirring excitation and $Y(t)$ is the cavity field. Each stirring step $\delta t$ produces a $\tau$-weighted mixture of the decaying previous field and the emerging new field. Closed-form Eq. (5) includes a nonzero initial field.

The model is extended to second-order processes for a Device Under Test (DUT) with a first-order relaxation-type frequency response, as a cascaded system, typically with $\tau_1 \ll \tau_2$ for cavity and DUT, to predict DUT response $W(t) = h * Y$.

**Spectral derivation:**
The cavity relaxation time is $\tau = Q/\omega$. Via the $\delta t/\tau \to 0$ limit and a Fourier-Stieltjes spectral expansion of $X(t)$, the nonstationary field is derived as:

$$Y(t) = \int \varphi(t;\omega,\tau) e^{j\omega t} dZ_X(\omega)$$

$$\varphi = \frac{1 - e^{-(1+j\omega\tau)(t-t_0)/\tau}}{1+j\omega\tau}$$

This recovers the stationary expansion for $\omega\tau \to 0$, $t/\tau \to \infty$.

A single mean $\tau$ is justified only in a narrow band, where modal $\tau$ values are argued to be closely spaced and equalized by coupling. Illustrated with $\tau = 0.3\,\delta t$.

Significance is framed in terms of ratios of stirring correlation time to cavity decay time, antenna/DUT response time, and source period. Even shifts of a few hundred Hz at 1 GHz are noted to cause wideband distortion.

### 2. Main Conclusions: What were the key dosimetry results?

**There are no direct SAR or absorbed-dose results in Part 1.** The dosimetry-relevant conclusions are limited to theoretical statistics of field energy density, which would be an input to exposure assessment.

**Field statistics:**
Mean, covariance (Eq. 20), and variance / structure function (Eq. 21) are derived from the spectral representation.

For white-noise excitation:
$$\sigma_Y^2 = (\pi \sigma_X^2/\tau)\,[1-e^{-2(t-t_0)/\tau}]$$

For Ornstein-Uhlenbeck excitation with correlation time $T$:
$$\sigma_Y^2 \propto [2\sigma_0^2 T/(\tau+T)]\,[1-e^{-2(t-t_0)/\tau}]$$

Conclusion: Field variance and exposure energy build up on timescale $\tau$, regardless of whether $\tau$ is larger or smaller than $T$. Buildup is slowest for large $\tau$. In the example $\omega = 2\pi \times 10^9$ rad/s, strongest variability occurs at $t \sim 2\pi/\omega$.

**Energy density:**
For analytic fields, instantaneous electric energy density $W_e$ (and magnetic $W_h$, with $\epsilon \to \mu$) is proportional to $|Y(t)|^2$.

The Appendix (Eqs. 50-65) derives the instantaneous electric energy density $w_e(t')$ and the integrated $W_e(t) = W_{e1}+W_{e2}+W_{e3}+W_{e4}$ for the nonstationary stochastic field, showing:
- $\langle W_{e2} \rangle = \langle W_{e3} \rangle = 0$
- $\langle W_{e4} \rangle$ is a spectral integral over $dF_X(\omega)$

This cascaded first-order cavity + first-order DUT model is applied conceptually to compare mode-stirred vs. mode-tuned reverberation-chamber exposure.

The angular spectral formulation is concluded to be suitable, in principle, for characterizing dynamic random EM fields from moving boundaries, scanning, and frequency changes in highly overmoded cavities. The only illustration given is the modulating kernel $\phi(t;\omega,\tau)$ at 1 GHz for $\tau = 1, 10, 100, 1000$ ns (Fig. 2).

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?

Gaps evident from the stated scope of Part 1:

1.  **No dosimetric validation:** No measured SAR, absorbed dose, or exposure data are reported. Results are limited to field variance and electric energy density statistics.
2.  **No experimental validation:** No comparison to measured reverberation-chamber data. Illustration is limited to Fig. 2, the theoretical kernel $\phi(t;\omega,\tau)$.
3.  **Single-$\tau$, narrowband approximation:** Use of one mean relaxation time relies on closely spaced, coupling-equalized modal $\tau$ values in a narrow band. Extension to distributed $\tau$, wideband, and frequency-agile cases is not demonstrated, and small frequency shifts are noted to cause distortion.
4.  **Highly overmoded cavity assumption:** The angular-spectral $2\pi$/$4\pi$ sr approach is framed for highly overmoded cavities with moving boundaries, scanning, and frequency changes, without demonstration in low-Q, undermoded, or near-field/DUT-coupled cases beyond the idealized cascaded $\tau_1 \ll \tau_2$ model.
5.  **Timescale coupling not yet quantified experimentally:** Relevance depends on stirring correlation time vs. cavity decay vs. antenna/DUT response vs. source period, but no chamber measurements are provided to determine these regimes in practice.