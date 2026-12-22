# Summary for ProCal__A_Low-Cost_and_Programmable_Calibration_To.pdf

Based on the technical details provided, here is the structured summary for **ProCal**:

### 1. Core Method
The authors developed **ProCal**, a low-cost, programmable calibration tool designed to improve the accuracy of IoT device ADCs. The system overcomes the current-handling limitations of standard digital potentiometers (typically <20mA) by employing a **scalable architecture** consisting of a parallel resistor network controlled by **ADG1612 digital switches**. 

The method utilizes a **Fibonacci-based switching sequence** to expand the dynamic range for voltage (0.06mV to 5V) and current (0.476mA to 1A). To handle timing constraints, the tool uses a **software-based synchronization mechanism** that tracks output settling times (within 1μs), removing the need for precise time synchronization between the target ADC and external measurement equipment. Calibration is finalized by generating polynomial fitting curves or lookup tables to correlate ADC measurements with ground-truth data obtained from a Keithley DMM7510.

### 2. Main Conclusions
* **Significant Accuracy Gains:** The tool successfully reduced measurement error for various off-the-shelf ADCs (e.g., ATMega2560, MCP3208, and INA219) from approximately 0.2% down to **0.01%**.
* **Broad Dynamic Range:** The hardware effectively bridges the gap between low-power and high-power IoT sensing, supporting up to 1A of current and 5V of potential.
* **Synchronization Efficiency:** The GPIO-triggered synchronization and settling-time recording proved to be a viable, low-cost alternative to expensive, perfectly synchronized testing environments.

### 3. Limitations / Future Work
* **Dosimetry Context:** The provided text explicitly states that there is **no information related to dosimetry** in the source material. Therefore, no dosimetry-related results, limitations, or future work gaps were identified.
* **Scope:** While the text details the validation against COTS ADCs, it does not explicitly list future hardware iterations or specific limitations (such as thermal drift or long-term component aging) in the provided summary.