# Month 16: Diagnostic Console & System Calibration
> เรียนรู้วิธีเชื่อมต่อคอนโซลคำสั่ง CLI เพื่อดีบั๊กปัญหาหน้างาน คาลิเบรตตั้งค่าจุดศูนยภาพคันเร่งและเกณฑ์ขีดจำกัดมอเตอร์ VESC

---

## 🎯 เป้าหมายประจำเดือน
* ใช้งานเครื่องมือ Diagnostic CLI Console บนโน้ตบุ๊กดีบั๊กเพื่อแก้ไขข้อผิดพลาดระบบย่อย
* สอบเทียบความสัมพันธ์แรงดันทางกายภาพกับลอจิกสั่งงาน (Parameter Calibration)
* ดีบั๊กความเสถียรและเรียกดู Log ประวัติข้อผิดพลาดบน VCU

## 📅 รายละเอียดการศึกษารายสัปดาห์
* **สัปดาห์ที่ 1-2: CLI Command Line Usage**
  - ต่อสายดีบั๊กเข้ากับ VCU และเข้าถึงคอมมานด์ไลน์ตรวจสถานะ (เช่น ตรวจสอบความถูกต้องของสวิทช์, ตรวจเช็กเฟส VESC)
  - คาลิเบรตหาแรงดันคันเร่งสูงสุด-ต่ำสุดจริงในขณะนั้นและอัปเดตลงค่าคงที่ซอฟต์แวร์
* **สัปดาห์ที่ 3-4: Real-time Signal Validation**
  - ตรวจจับความแม่นยำและการรบกวนของตัวตรวจจับรอบความเร็วล้อในสนามจำลองและปรับค่าคงที่กรองฝุ่นสัญญาณกวน (Software Debounce Filter)

## 💻 ตัวอย่างซอร์สโค้ดและตัวอย่างในโปรเจกต์ (Source Code & References)
* ตรวจสอบชุดคำสั่งคอนโซลดีบั๊กในโฟลเดอร์: [calibration_tool](./calibration_tool)
  - [vcu_calibrator.py](./calibration_tool/vcu_calibrator.py) - สคริปต์สอบเทียบค่า ADC ของคันเร่งแบบ CLI เพื่อบันทึกพารามิเตอร์ชั่วคราว

## 🔍 คำสำคัญสำหรับศึกษาค้นคว้าต่อ (Keywords)
`Diagnostic CLI Engine`, `Software debounce logic`, `Throttle calibration curve`, `System parameter tuning`

## 🛠️ อ้างอิงและแหล่งศึกษาเพิ่มเติม (Resources)
- [Software Debounce Techniques](https://www.embedded.com/)

