# Month 09: Hardware-in-the-Loop (HIL) Test Bench Setup
> ต่อวงจรจำลองสัญญาณคันเร่งคู่และตัวส่งสัญญาณความเร็วล้อรอบล้อเพื่อช่วยทีมดีบั๊กซอฟต์แวร์บนโต๊ะแล็บได้อย่างปลอดภัย

---

## 🎯 เป้าหมายประจำเดือน
* สร้างชุด HIL Test Bench เพื่อจำลองสัญญาณอินพุตของรถ
* ลดความเสี่ยงจากการใช้งานไฟฟ้ากำลังสูงขณะดีบั๊กตรรกะควบคุมความปลอดภัย
* ทดสอบระบบซอฟต์แวร์ VCU ได้โดยไม่ต้องรอตัวรถจริงประกอบเสร็จ

## 📅 รายละเอียดการศึกษารายสัปดาห์
* **สัปดาห์ที่ 1-2: HIL Hardware & Signal Generation Setup**
  - ใช้แหล่งจ่ายไฟหรือบอร์ดจำลอง (เช่น Arduino/ESP32 เสริม) สร้างสัญญาณจำลองอนาล็อก 2 ช่อง (0-3.3V) เพื่อจำลองคันเร่งคู่ (Dual Channel Potentiometer)
  - ออกแบบวงจรกำเนิดความถี่สัญญาณพัลส์ (Pulse Generator) เลียนแบบสัญญาณเซนเซอร์ความเร็วรอบล้อ (Hall Effect Speed Sensor)
* **สัปดาห์ที่ 3-4: Assembly of HIL Bench**
  - ประกอบชุดอุปกรณ์บอร์ดทดสอบ HIL ลงแผงทดลองบนโต๊ะแล็บ
  - ต่อสายสัญญาณเชื่อมพอร์ต HIL เข้ากับขารับสัญญาณของบอร์ด VCU หลักอย่างเป็นระบบ

## 💻 ตัวอย่างซอร์สโค้ดและตัวอย่างในโปรเจกต์ (Source Code & References)
* ตรวจสอบตัวอย่างระบบจำลองในโฟลเดอร์: [hil_simulator](./hil_simulator)
  - [hil_pulse_gen.py](./hil_simulator/hil_pulse_gen.py) - สคริปต์จำลองการสร้างคลื่นความถี่พัลส์ความเร็วและแรงดันคันเร่งไฟฟ้าแบบคู่

## 🔍 คำสำคัญสำหรับศึกษาค้นคว้าต่อ (Keywords)
`Hardware-in-the-Loop simulator`, `Dual channel ADC throttle simulation`, `Speed sensor pulse generator`, `Signal generator testing`

## 🛠️ อ้างอิงและแหล่งศึกษาเพิ่มเติม (Resources)
- [HIL Simulation Principles](https://www.mathworks.com/)
- [Generating PWM/Analog signals for testing](https://docs.arduino.cc/)

