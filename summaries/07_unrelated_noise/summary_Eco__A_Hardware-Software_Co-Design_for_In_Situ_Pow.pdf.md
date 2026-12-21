# Summary for Eco__A_Hardware-Software_Co-Design_for_In_Situ_Pow.pdf

Based on the extracted details, this paper contains **no non-ionizing radiation dosimetry methods, data, or results**. It describes electrical power metering for low-end IoT nodes.

### 1. **Core Method**: What did they do?
- Developed **Eco**, a hardware-software co-design for in-situ electrical power measurement on class-1 IoT nodes.
- **Hardware:** A commodity external TI INA226 shunt monitor connected via I2C. Specifications reported: 81.92 mV maximum burden voltage, <2 µA idle current, using a 2 Ω shunt.
- **Software:** Platform-independent driver integrated into the RIOT OS, enabling per-thread and explicit application-level energy tracing.
- **Validation:** Calibrated and validated against a Keithley DMM7510 reference multimeter using a fixed-resistor load measured simultaneously by both the device under test and the reference over 1000 repeats, with 332 µs conversion and 16 averages.
- **Field trial:** Five-week outdoor trial with five energy-harvesting sensor nodes.

### 2. **Main Conclusions**: What were the key dosimetry results?
There are **no dosimetry results**. The key results are for electrical power measurement:

- **Accuracy:** ~1% overall. Median relative error is ~1% at 200 µA, improving to ~0.5‰ above 1.8 mA and remaining stable up to 40 mA, with a compensable linear absolute deviation.
- **Resolution:** 1.25 µA for current (2.5 µV shunt LSB / 2 Ω shunt) and 1.25 mV for voltage. Burden is ~80 mV at 40 mA.
- **Overhead:** ~1% energy overhead overall, compared to a prior solution at 10% accuracy / 10 µA resolution / ~0.05% overhead. Reported performance includes 33 µs read duration, 6 µW–1.1 mW power overhead, 0.16‰ CPU overhead at 1 Hz and 1.5% at 100 Hz, single-read I²C energy of ~100 nW·s to 4.5 µW·s depending on speed/pull-up configuration, and up to 560 B driver memory.
- **Conclusion:** Eco is presented as a portable, competitively accurate, low-overhead module for application- and thread-level tracing in RIOT, capable of supporting self-adaptation and detecting issues such as rising supercapacitor equivalent series resistance in the field trial.

### 3. **Limitations / Future Work**: What are the gaps mentioned by the authors?
The extracted sections do not list a dedicated future-work agenda. The limitations/trade-offs evident from the reported results are:

- Accuracy is poorer at low currents (~1% at 200 µA) than at higher currents, and requires compensation for linear deviation.
- Higher accuracy/resolution than the prior solution comes at the cost of higher energy/CPU overhead, which increases sharply with sampling rate (e.g., 1.5% CPU at 100 Hz).
- Measurement energy depends on I²C speed/pull-up configuration.
- Validation is reported for 200 µA to 40 mA with a 2 Ω shunt, and the field trial is limited to five nodes over five weeks.