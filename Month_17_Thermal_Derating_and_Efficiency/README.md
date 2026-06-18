# Month 17: Thermal Derating & Energy Efficiency Calibration
> ทดสอบและปรับปรุงซอฟต์แวร์จำกัดกำลังไฟฟ้าอัตโนมัติเมื่ออุณหภูมิมอเตอร์ร้อนจัด (Derating) และวิเคราะห์ปริมาณ Wh/km

---

## 🎯 เป้าหมายประจำเดือน
* สร้างระบบป้องกันอุปกรณ์เสียหายด้วยระบบตัดลดขีดจำกัดกำลังไฟฟ้าอัตโนมัติ (Thermal Derating)
* วัดและวิเคราะห์เปรียบเทียบอัตราสิ้นเปลืองพลังงานเฉลี่ยสะสม (Energy Efficiency: Watt-hour per kilometer)
* ประสานงานกับฝั่งวิทยุเพื่อรายงานระดับความปลอดภัยความร้อนหน้าจอควบคุม

## 📅 รายละเอียดการศึกษารายสัปดาห์
* **สัปดาห์ที่ 1-2: Thermal Derating Logic Verification**
  - ตั้งค่าลดลิมิตจ่ายกระแสไฟฟ้าขับเคลื่อนมอเตอร์ (Current Limit) อัตโนมัติในสัดส่วนเชิงเส้นเมื่ออุณหภูมิมอเตอร์ขึ้นสูงกว่า 70°C
  - ทำการดีบั๊กจำลองสัญญาณความร้อนสูงเพื่อตรวจสอบว่าระบบตอบสนองได้จริง
* **สัปดาห์ที่ 3-4: Wh/km Metric Verification**
  - คำนวณหาพลังงานไฟฟ้ารายรอบ (Current * Voltage * time) หารด้วยระยะทางจริง
  - ปรับปรุงการส่งรายงาน Wh/km ผ่าน LoRa และตรวจสอบตัวเลขบนจอเปรียบเทียบกับเครื่องจับเวลาพิท

## 💻 ตัวอย่างซอร์สโค้ดและตัวอย่างในโปรเจกต์ (Source Code & References)
* ตรวจสอบโปรแกรมจำลองความร้อนในโฟลเดอร์: [derating_sim](./derating_sim)
  - [thermal_derating_model.py](./derating_sim/thermal_derating_model.py) - แบบจำลองการคำนวณระดับกระแสลดหลั่นเมื่อเครื่องยนต์/มอเตอร์สะสมความร้อน

## 🔍 คำสำคัญสำหรับศึกษาค้นคว้าต่อ (Keywords)
`Thermal derating algorithm`, `Energy efficiency metric Wh/km`, `Current limiting control loop`

## 🛠️ อ้างอิงและแหล่งศึกษาเพิ่มเติม (Resources)
- [Thermal Protection in Motor Controllers](https://vesc-project.com/)

