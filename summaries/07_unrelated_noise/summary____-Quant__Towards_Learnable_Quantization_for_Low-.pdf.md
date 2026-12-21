# Summary for ___-Quant__Towards_Learnable_Quantization_for_Low-.pdf

Based solely on the extracted details provided:

### 1. **Core Method**: What did they do?

They did **not** study non-ionizing radiation dosimetry. They proposed **γ-Quant**, a learnable non-linear quantization method for low-bit ADCs:

$$Q(X, \gamma, \mu) = \hat{Q}_N(\text{sign}(X-\mu)\cdot|X-\mu|^\gamma)$$

* Jointly optimized with neural networks using a straight-through estimator.
* For CMOS images in [0,1]: $\mu = 0$, learnable $\gamma$ only (Eq. 6).
* For MEMS accelerometers in [-1,1]: learnable $\gamma$ and $\mu$ (Eq. 7).
* Applied to:
  1. Raw-image object detection on PASCAL RAW 12-bit data (2,129 train / 2,130 test images) with Faster R-CNN / PAA at 4–12 bits, and supplementary RAOD experiments at 4–24 bits.
  2. Wearable human activity recognition (HAR) from accelerometer data.

### 2. **Main Conclusions**: What were the key dosimetry results?

**There are no dosimetry results.** The extracted sections contain no non-ionizing radiation dosimetry methods, data, or results.

The paper's actual reported conclusions on quantization were:

* 4-bit γ-Quant was claimed to be comparable to 12-bit data for object detection, and 2-bit γ-Quant comparable for activity recognition.
* On PASCAL RAW, learned $\gamma \approx 0.29\text{–}0.36$ brought 4-bit performance up to log-quantization and sRGB levels.
* Supplementary RAOD results showed γ-Quant outperforming linear quantization and sRGB baselines, with visualized 4-bit examples at $\gamma = 0.136$ for PASCAL RAW and $\gamma = 6.395\times10^{-2}$ for RAOD.
* For HAR, initialization at $\gamma = 0.4$ vs. $\gamma = 1.0$ showed only marginal differences.

### 3. **Limitations / Future Work**: What are the gaps mentioned by the authors?

No dosimetry-related limitations or future work are mentioned in the extracted details, because the paper is not about dosimetry.

No specific γ-Quant limitations or future-work gaps are listed in the provided extracts either.