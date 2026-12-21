# Summary for An_AI-Driven_Framework_for_Energy-Efficient_Enviro.pdf

### 1. Core Method: What did they do?

The paper describes a TinyML-enabled edge framework for utility-based, energy-budgeted activation of environmental sensors only — air quality, noise, and temperature sensors. There is no EMF dosimetry measurement or calculation.

- **Utility-based selection:** $R_s = \alpha \cdot I_s - \beta \cdot E_s$ ; $\text{score} = U_s / E_s$, using anomaly/variability feedback from TinyML.
- **Adaptive activation algorithm:** An $O(N)$ algorithm performing top-K sensor selection under an energy budget $B$, based on $\text{score} = U_s / E_s$.
- **Learning update:** EMA utility update $U_s(t+1) = (1-\eta)U_s(t) + \eta \hat{I}_s(t)$ from TinyML feedback.

The method was simulated on AQREAN traces for PM2.5, PM10, CO, NO2, O3, and SO2.

### 2. Main Conclusions: What were the key dosimetry results?

**None.** The described sections contain no non-ionizing radiation dosimetry methods, data, or results — no mention of electromagnetic fields, EMF field strength, power density, SAR, exposure limits/compliance, or measurement protocols.

The reported non-dosimetry results were:
- 70 mAh/day energy consumption (−42% vs. static activation)
- 91% high-pollution event detection
- 309-day estimated network lifetime

The brief conclusion states that edge intelligence and adaptive AI enable sustainable sensing infrastructure.

### 3. Limitations / Future Work: What are the gaps mentioned by the authors?

Future work is planned on:
- Practical pilots (evaluation to date is simulation-based)
- Heterogeneous sensors
- More robust learning mechanisms