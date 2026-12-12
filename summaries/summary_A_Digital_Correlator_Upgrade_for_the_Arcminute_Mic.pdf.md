# Summary for A_Digital_Correlator_Upgrade_for_the_Arcminute_Mic.pdf

**1. Core Method: What did they do?**

No non-ionizing radiation dosimetry method was used. The paper describes a technical upgrade to the Arcminute Microkelvin Imager (AMI) radio astronomy system:

* Implemented a new FX digital correlator for the 13.1–17.9 GHz band on CASPER ROACH2 / FPGA boards for RFI mitigation and improved dynamic range
* 5 Gsps digitisation via the ADC interface
* F-engine channelisation into 2048 subbands, giving 1.22 MHz channels
* Phase switching control and 10 GbE data transport
* FPGA timing closure at 312.5 MHz, with data handling at a 0.86 s dump rate

This work is unrelated to human exposure assessment. No SAR, field/power-density measurements, or limits are reported.

**2. Main Conclusions: What were the key dosimetry results?**

There are no dosimetry results.

The key technical results reported instead are:

* RFI flagging of ~20% for LA to 25–35% for SA at declination ~0°
* Dynamic range improvement from ~100 to ~1000
* For SA observations of 3C286, dynamic range improved from 230 to 3000
* Improved RFI containment enabling routine scientific operations since January 2016

**3. Limitations / Future Work: What are the gaps mentioned by the authors?**

No dosimetry-related limitations or future work are discussed in the extracted sections, because dosimetry is outside the scope of the paper.

The extracts conclude that the AMI digital correlator upgrade was successful and enabled routine operations, with no dosimetry gaps identified.