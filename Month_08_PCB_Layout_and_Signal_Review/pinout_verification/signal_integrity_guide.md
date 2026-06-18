# Signal Integrity & Noise Management Guide

## 1. Grounding Rules
- **Star Grounding:** Tie low-voltage signal ground and high-voltage power ground at one single point (usually at the negative terminal of the 48V-to-12V buck converter).
- **No Ground Loops:** Do not form loops with ground wires as they act as antennas for EMI.

## 2. Shielding and Twisting
- **Twisted-Pair Wiring:** Twist signal lines (like I2C SDA/SCL, CAN H/L) together with their corresponding ground wire (3-5 twists per inch).
- **Metal Shielding:** Wrap sensor lines in braided copper shield. Connect shield to system chassis ground at ONE end only.
