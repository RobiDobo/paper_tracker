# Summary for General_Electromagnetic_Reciprocity_Theorems_in_th.pdf

Based on the extracted details, this paper contains **no dosimetric data, SAR values, tissue properties, source models, or exposure results**. It is a purely theoretical derivation of reciprocity theorems.

### 1. Core Method: What did they do?

Derived frequency-domain and time-domain reciprocity and reaction theorems from Maxwell's dipolar equations and the vector Green identity for **linear bianisotropic media**.

* **Frequency-domain Lorentz, Feld–Tai, and Rumsey reciprocity** under reciprocity relations:
  $\epsilon = \epsilon^t$, $\mu = \mu^t$, $\nu = -\tau^t$

* **Equivalent-current bilinear theorems** that require no reciprocity relations, using:
  $J_{eq} = J - i\omega P + \nabla \times M$ and $J_P = J - i\omega P$
  - Lorentz-like (13)-(14)
  - Feld–Tai-like (18)-(19)  
  - Conjugate (24)-(25)
  
  Yielding zero surface/volume reaction integrals $\int (E_2 \cdot J_1 - H_2 \cdot M_1) dV = 0$ for a closed surface S outside impressed currents, via the infinite-sphere outgoing-radiation limit.

* **Other frequency-domain forms:**
  - Lossless conjugate reciprocity (20)-(22) and complementary (21),(23)
  - Acausal versions (26)-(27)
  - Time-domain convolution Lorentz forms (32)-(33)

* **Time-domain theorems (33)-(45):** Derived from frequency-domain forms via the Fourier convolution (29) and correlation (30) theorems.

* **Applications presented in the theory:**
  - PEC multiport waveguide junctions: reciprocal $Z = Z^t$ and lossless $Z = -Z^{t*}$
  - Degenerate modes in PEC resonant cavities: surface orthogonality of H fields and surface currents (57)-(59)
  - Transformer mutual-impedance symmetry with real lossless mutual inductance
  - Receiving-antenna open-circuit voltage and scattered field as volume integrals of the incident electric field dotted with transmit-mode induced equivalent currents

Part 5 is bibliography entries [12]-[46] on Lorentz/Carson, Rumsey, Onsager/Casimir, de Hoop, Kong, Kerns, Yaghjian, Collin, and Van Bladel.

### 2. Main Conclusions: What were the key dosimetry results?

**None.**

No SAR calculations, absorbed power, numerical tissue properties, biological models, non-ionizing exposure assessments, or measured dosimetric data are presented in any part.

The key conclusions are theoretical only: general Lorentz, Feld–Tai, conjugate, complementary, acausal, and time-domain convolution reciprocity/reaction formulations for antennas and scatterers in linear bianisotropic media, described as foundational formalisms that could be derivable for field-source calculations.

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?

No dosimetry-specific limitations or future work are described in the extracted sections.

The scope limitations implicit in the derivations are:

* Restricted to linear bianisotropic media, with standard Lorentz reciprocity requiring $\epsilon = \epsilon^t$, $\mu = \mu^t$, $\nu = -\tau^t$
* Equivalent-current theorems require a closed surface S outside the impressed currents
* Applications are limited to idealized PEC waveguide junctions, PEC cavities, transformers, and antennas — with no numerical tissue properties, source models for dosimetry, or exposure application