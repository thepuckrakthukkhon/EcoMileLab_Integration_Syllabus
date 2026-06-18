# Month 10: VCU Hardware-in-the-Loop Integration Testing
> ดีบั๊กร่วมระหว่างโค้ดบอร์ด VCU ESP32 และเซนเซอร์จำลองของชุดทดสอบ HIL พร้อมปรับแต่งพารามิเตอร์ซอฟต์แวร์

---

## 🎯 เป้าหมายประจำเดือน
* รันการดีบั๊กจำลองสถานการณ์การขับขี่เสมือนจริงบนแท่น HIL Test Bench
* ตรวจจับความแม่นยำของการประมวลผลและการตอบสนองต่อเซนเซอร์
* ตรวจสอบว่า VCU ตอบสนองต่อค่าอินพุตจำลองอย่างถูกต้องและปลอดภัย

## 📅 รายละเอียดการศึกษารายสัปดาห์
* **สัปดาห์ที่ 1-2: Signal Response Verification**
  - ปล่อยสัญญาณคันเร่งจำลองจาก HIL แล้วบันทึกค่าที่ VCU อ่านได้เพื่อเปรียบเทียบกับค่าตั้งต้น
  - คาลิเบรตหาจุดเริ่มต้นและจุดสิ้นสุดของระดับคันเร่งคู่ (ADC Calibration Curve)
* **สัปดาห์ที่ 3-4: Speed Calculation Testing**
  - ปล่อยสัญญาณพัลส์จำลองความถี่ต่างๆ ตั้งแต่รอบช้าไปรอบเร็วสุด
  - ตรวจสอบอัลกอริทึมคำนวณรอบความเร็ว (RPM/Speed) และแก้ไขความหน่วงหรือสัญญาณแกว่งทางซอฟต์แวร์

## 💻 ตัวอย่างซอร์สโค้ดและตัวอย่างในโปรเจกต์ (Source Code & References)
* ตรวจสอบตัวทดสอบตรรกะในโฟลเดอร์: [integration_tests](./integration_tests)
  - [test_throttle_agreement.py](./integration_tests/test_throttle_agreement.py) - โค้ดตรวจสอบและทดสอบระบบ Safe-mode เมื่อสัญญาณคันเร่งสองข้างขัดแย้งกันเกินกำหนด

## 🔍 คำสำคัญสำหรับศึกษาค้นคว้าต่อ (Keywords)
`ADC Signal Calibration`, `Frequency to RPM software calculation`, `Integration testing on HIL`

## 🛠️ อ้างอิงและแหล่งศึกษาเพิ่มเติม (Resources)
- [ESP32 ADC Calibration API](https://docs.espressif.com/projects/esp-idf/en/latest/esp32/api-reference/peripherals/adc_oneshot.html)

