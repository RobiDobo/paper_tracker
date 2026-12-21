# Summary for Repurposing_Microcontroller_Graphics_Engines_for_D.pdf

Based on the extracted details, this paper contains **no non-ionizing radiation dosimetry methods, data, or results** — there is no discussion of fields, exposure, SAR, or measurement uncertainty. The summary below therefore reflects the paper's actual topic: repurposing microcontroller graphics engines (GEs) for deep-learning inference.

### 1. Core Method: What did they do?

- **Profiled five MCU graphics engines** for deep-learning inference using on-chip timing and electrical power measurements taken during WFI idle to isolate GE busy power.
- **Mapped INT8 deep-learning layers to GE operations:**
  - Convolution via shifted views and constant-colour blends into separate 8-bit positive/negative accumulators, P and N
  - Activations via 256-entry colour lookups
  - Pooling via bilinear / max operations
- **Handled 8-bit quantization errors** (rounding, truncation, saturation) with an accuracy-bounded MILP compiler that partitions layers between CPU and GE. GE layers sum at most 49 products.
- **Measured power and energy** on four microcontroller boards using a Nordic Power Profiler Kit II and a Joulescope JS320, comparing GE offloading against SIMD CPU-only execution across eight models.
- **Applied the approach to camera-frame preparation** for a Visual Wake Words (VWW) NPU model on RA8P1/STM32 smart glasses.

### 2. Main Conclusions: What were the key dosimetry results?

**There were no dosimetry results.**

The key results reported for GE offloading vs. CPU-only execution were:

- **1.16–1.47× latency speedup**
- **1.17–1.30× energy improvement / reduction**
- **1.28–1.80× reduced CPU busy time**
- GE busy power of **5–23 mW**, with **2.6–36× MAC speedup** over CPU SIMD kernels
- Numerical error of roughly **1–2 steps RMS for tier-III GEs** and **2–12 steps for alpha-blend chains**, with bias correction reducing truncation error to RMS ~ sqrt(K/12)
- For the smart-glasses camera case at 96 MHz: **5.2× higher throughput and 4.8× lower energy per frame** versus CPU frame preparation

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?

No dosimetry-related limitations or future work are mentioned, because dosimetry is not the paper's subject.

For its actual topic, the extracted sections identify technical constraints rather than an explicit future-work list:

- 8-bit accumulators and alpha-blending introduce rounding, truncation, and saturation/overflow errors that grow with the number of accumulated products
- GE execution must therefore be restricted (e.g., ≤49 products per GE layer) and partitioned by the MILP compiler to stay within accuracy bounds
- Performance and accuracy vary by GE tier and clock configuration