# Month 08: VCU Low-Voltage PCB Signal Layout Review & Validation
> ร่วมตรวจสอบความถูกต้องของขาไมโครคอนโทรลเลอร์ ESP32 และแนวทางการเดินสายชีลด์ป้องกัน EMI ก่อนส่งผลิตบอร์ด PCB จริง

---

## 🎯 เป้าหมายประจำเดือน
* ตรวจสอบความถูกต้องของ Pinout configuration ของ ESP32 บนบอร์ด VCU PCB
* ป้องกันปัญหาการแทรกแซงทางแม่เหล็กไฟฟ้า (EMI) และสัญญาณกวนระดับฮาร์ดแวร์ก่อนส่งผลิตบอร์ด
* รับประกันความปลอดภัยด้านไฟฟ้าควบคุมแรงดันต่ำร่วมกับทีมออกแบบฮาร์ดแวร์

## 📅 รายละเอียดการศึกษารายสัปดาห์
* **สัปดาห์ที่ 1-2: VCU Pinout Mapping & Review**
  - ตรวจสอบความสอดคล้องของการใช้ขา ESP32 (เช่น ขา ADC สำหรับคันเร่ง, ขา I2C สำหรับ INA226/AS5600, ขา SPI สำหรับ LoRa)
  - ตรวจสอบการชนกันของการใช้งานอินเตอร์รัปต์และการบูตชิป (Boot Strapping Pins)
* **สัปดาห์ที่ 3-4: EMI Shielding & Low-Noise Verification**
  - ร่วมตรวจทานลายทองแดงของบอร์ด VCU ในโปรแกรม KiCad
  - ตรวจสอบแนวทางการเดินสายสัญญาณให้ขนานกับสายกราวด์เพื่อลด Noise กวนสัญญาณเซนเซอร์
  - ออกแบบวงจรขจัดสัญญาณกระเพื่อมเบื้องต้น (Hardware Low-pass RC Filter) บนช่องสัญญาณ ADC

## 💻 ตัวอย่างซอร์สโค้ดและตัวอย่างในโปรเจกต์ (Source Code & References)
* ตรวจสอบคู่มือและตารางขาพินในโฟลเดอร์: [pinout_verification](./pinout_verification)
  - [vcu_pin_mapping.csv](./pinout_verification/vcu_pin_mapping.csv) - ตารางแสดงขาและหน้าที่การทำงานของบอร์ด VCU ESP32
  - [signal_integrity_guide.md](./pinout_verification/signal_integrity_guide.md) - คู่มือลดสัญญาณกวนและวางกราวด์อย่างปลอดภัย

## 🔍 คำสำคัญสำหรับศึกษาค้นคว้าต่อ (Keywords)
`ESP32 strapping pins`, `PCB Signal Integrity VCU`, `EMI Shielding guidelines`, `Low-pass RC filter design`

## 🛠️ อ้างอิงและแหล่งศึกษาเพิ่มเติม (Resources)
- [KiCad PCB Review Checklist](https://www.kicad.org/)
- [ESP32 Hardware Design Guidelines (Espressif)](https://www.espressif.com/)

