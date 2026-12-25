# Summary for Variance-Reduced_Post-Training_via_Action-Level_Be.pdf

Based on the technical details provided, here is the structured summary:

### 1. Core Method
The authors developed **Action-Level Behavior Policy Optimization (AL-BPO)**, a reinforcement learning framework designed to minimize policy gradient variance. 
*   **Mechanism:** It decomposes gradient variance into state-dependent and action-dependent terms, performing a closed-form, per-state optimization of the action-sampling distribution ($\mu$). 
*   **Implementation:** The authors implemented two variants: a **TD-Critic** approach for discounted MDPs and **GRPO** (Group-Relative Policy Optimization) for LLM post-training.
*   **Validation:** The method was tested in three domains:
    *   **Synthetic environments:** Used to validate convergence bounds.
    *   **Continuous control:** Tested on the *Pendulum-v1* environment.
    *   **LLM Application:** Post-trained the **Qwen3-4B-Instruct** model for RF antenna design, utilizing 16 NVIDIA A10G GPUs and the Arena Physica EM foundation model (employing full-wave Palace simulations to evaluate resonance, gain, and efficiency).

### 2. Main Conclusions
The research concludes that AL-BPO effectively reduces the variance of gradient estimates, leading to faster convergence and improved training stability. 
*   **Quantitative Results:**
    *   Achieved a **25.3% reduction** in the second-moment of action-sampling for continuous control (*Pendulum-v1*).
    *   Demonstrated improved optimality gaps compared to standard policy gradient methods and higher success rates in RF antenna design compared to SFT and base models.
    *   Proved a convergence rate of $\mathcal{O}(1/\sqrt{N})$ for the policy gradient norm.
*   **Dosimetry/Exposure Data:** The provided text explicitly states: *"Note: This text does not mention RF/EMF dosimetry, SAR, or human exposure."* Consequently, the paper contains no data regarding dosimetry or human exposure assessment.

### 3. Limitations / Future Work
The provided text does not explicitly detail specific limitations or future work sections. However, the methodology notes that the theoretical convergence is contingent upon specific conditions, including:
*   The maintenance of **unbiasedness** in gradient estimation when reusing transitions.
*   Adherence to assumptions regarding **convexity, smoothness, and quadratic growth** (B1–B4).
*   The requirement that the step size and variance-reduction conditions are strictly met to guarantee the $\mathcal{O}(1/\sqrt{N})$ convergence rate.