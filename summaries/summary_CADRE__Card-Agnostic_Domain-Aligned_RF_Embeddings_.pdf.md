# Summary for CADRE__Card-Agnostic_Domain-Aligned_RF_Embeddings_.pdf

Based solely on the extracted details provided:

### 1. **Core Method**: What did they do?
CADRE is a 13.56 MHz NFC / HF-RFID PIN-button recognition system, not a dosimetry study.

* Built a 13.56 MHz three-coil reader–card–button mutual-inductance and RLC circuit model to describe coupling effects on impedance.
* Validated the model with finite-element / COMSOL near-field simulations of magnetic field (A/m) and S11 across the 13.06–14.06 MHz band.
* Used a 64-dimensional CNN-LSTM encoder with adversarial domain adaptation, entropy regularization, and Mahalanobis-distance validation.
* Set authentication thresholds by Mahalanobis-distance thresholding calibrated from impostor distances, evaluated on 12 unseen NXP ICODE SLIX cards with 54,000 test samples.

### 2. **Main Conclusions**: What were the key dosimetry results?
**No dosimetry results are reported.**

No methods, data, or results are presented for SAR, absorbed power, tissue electric field, field exposure, or compliance with exposure limits in any of the extracted sections.

The reported conclusions are instead about recognizability:
* Button-position-dependent perturbations in the near-field simulations, without resonance detuning in the 13.06–14.06 MHz band.
* ~99.56% source accuracy and ~99.72% target accuracy for NFC button recognition.
* FAR 1.84%, FRR 1.63%, and AR 98.20% at alpha 0.025, for a 98.20% recognition acceptance rate.

### 3. **Limitations / Future Work**: What are the gaps mentioned by the authors?
No dosimetry-related limitations or future work are mentioned in the extracted sections, because exposure assessment was outside the scope of the work.

The EMF-related content is limited to validating that button position perturbs reader-card coupling sufficiently for PIN-digit recognition while preserving resonance.