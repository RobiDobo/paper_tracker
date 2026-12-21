# Summary for SigInt_at_the_Physical_Layer__Blind_Recognition_of.pdf

Based solely on the extracted details provided, this paper contains **no non-ionizing radiation dosimetry methods, data, or results**.

### 1. Core Method: What did they do?

The paper is on blind, open-set recognition of QAM modulation order for SIGINT at the physical layer, not on exposure assessment.

- **Algorithm:** RMS-normalized IQ feature blocks fed to one-class autoencoders in an autoencoder-bank. Performance was compared against a conventional C42 cumulant detector under injected Gaussian noise.
- **Evaluation metric:** Balanced accuracy for open-set recognition, and AUC versus IQ samples per feature vector and number of feature vectors.
- **SDR test setup:** USRP X310/X410 transceivers at $f_c$ = 900 MHz, $F_s$ = 2 MS/s, Tx/Rx gains of 5/35 dB.
  - Cabled link with a 20 dB attenuator
  - 2 m LoS wireless link, ~37.6 dB free-space path loss
  - 6.9 m NLoS wireless link

No transmitter power, E/H-field probe, power-density, or SAR measurement method is reported. The RF parameters above are communications-link parameters only.

### 2. Main Conclusions: What were the key dosimetry results?

**Dosimetry results: None.** There are no SAR, power-density, electric/magnetic field strength, or exposure-limit measurements or assessments in any of the extracted sections.

The key *modulation-recognition* findings reported instead are:

- Nominal-condition AUCs of at least 0.993 for QAM orders 4 to 1024 for the proposed autoencoder method vs. the C42 detector.
- The proposed autoencoder-bank outperforms reference [12] for K = 2 to 7 known QAM orders in open-set balanced accuracy.
- A minimum observation of 1,600 IQ samples is required, imposed by the QPSK preamble.
- The 2 m wireless LoS link represents approximately 17.6 dB more loss than the 20 dB cabled attenuator link (37.6 dB - 20 dB), which is an additional channel degradation for recognition testing.

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?

No dosimetry limitations or future work are mentioned, because dosimetry is not addressed in the paper.

For the recognition method itself, the extracts identify operational constraints rather than explicit future-work items:

- Performance depends on observation length, with a 1,600-sample minimum.
- Wireless operation incurs ~17.6 dB additional link loss compared to the cabled baseline, tested at both 2 m LoS (6λ, far-field at 900 MHz) and 6.9 m NLoS.
- Open-set detection is limited to the K = 2 to 7 known QAM orders evaluated against unknown orders.