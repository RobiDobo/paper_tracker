# Summary for Attention-based_Adversarial_Robust_Distillation_in.pdf

**1. Core Method**  
The paper proposes **Attention-based Adversarial Robust Distillation (ATARD)**, a knowledge-distillation framework that transfers adversarial robustness from large transformer models to compact ones for automatic modulation classification (AMC) in low-power IoT scenarios. It employs attention map alignment loss functions to preserve robust feature representations and is trained/defended against white-box adversarial attacks (FGM, PGD). Robustness is quantified via perturbation-to-noise ratio (PNR) and perturbation-to-generalized-noise ratio (PGNR), with the teacher model (801,675 params) guiding the student (230,699 params).

**2. Main Conclusions**  
The provided text **explicitly states there are no dosimetry results**, as the paper deals with adversarial machine learning for wireless signal classification, not non-ionizing radiation energy absorption, SAR, or exposure assessment. Key adversarial-robustness results instead show:  
- ATARD outperforms baselines (AT, ARD, NT) across PNR/PGNR ranges (-30 to -10 dB).  
- At PNR = -10 dB on RML data, ATARD achieves **71.7% accuracy under FGM attacks** (7% gain over ARD/RSLAD) and **~13% higher accuracy than AT under PGD attacks**.  
- On RDL data (Rayleigh fading, PGNR = -20 dB), ATARD achieves **19% higher accuracy than AT**.  
- Metrics include classification accuracy under varying SNRs (-20 to 18 dB), 11 modulation types (BPSK, QAM64, CPFSK, etc.), and channel models (Rayleigh/Rician fading, Alpha-stable noise).

**3. Limitations / Future Work**  
The extracted excerpt does **not contain an explicit "Limitations" or "Future Work" section**. The reported scope is confined to AMC under specific white-box adversarial settings, particular datasets (RML2016.10a, RDL2021.12), and predefined channel/PNR conditions. The text does not discuss generalization to real-world IoT deployment, black-box attacks, other wireless standards, or any integration with radiation dosimetry frameworks. Any gaps in those domains remain unaddressed in the provided material.