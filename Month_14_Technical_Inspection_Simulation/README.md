# Month 14: Tech Inspection Simulation (Art. 37 & 57 Compliance Drill)
> จำลองซ้อมการตรวจผ่านข้อกำหนดความปลอดภัยไฟฟ้าสากล ยืนยันปุ่ม E-Stop และ BMS Failsafe ตัดไฟได้ทันท่วงที

---

## 🎯 เป้าหมายประจำเดือน
* ยืนยันการทำงานของระบบเซฟตี้ 100% ตามข้อบังคับสากลของ Shell Eco-Marathon
* ซ้อมจำลองตรวจสภาพโดยการทริกเหตุฉุกเฉินและวัดเวลาการดับของระบบกำลังไฟฟ้า
* เตรียมความพร้อมในการนำรถเข้าด่าน Scrutineering ในวันแข่งจริง

## 📅 รายละเอียดการศึกษารายสัปดาห์
* **สัปดาห์ที่ 1-2: E-Stop Kill Timing Verification (Art. 37)**
  - กดปุ่ม E-Stop ขณะมอเตอร์กำลังหมุนรอบสูงเพื่อตรวจสอบการปลด Contactor
  - ใช้สโคปตรวจจับเวลาการลดแรงดันไฟฟ้ากำลังสูงลงต่ำกว่าสเตจอันตราย (ต้องสลายกระแสไฟมอเตอร์และลดโวลต์เป็นศูนย์ภายใน 100ms)
* **สัปดาห์ที่ 3-4: BMS Under-Volt / Over-Temp Failsafe Drill (Art. 57)**
  - จำลองความล้มเหลวโดยส่งสัญญาณ BMS Fault สเตตัสเข้าไปใน VCU
  - ยืนยันว่าระบบ VCU ทำการปลดปล่อยรีเลย์และ Contactor หลักออกอย่างเป็นระบบโดยอัตโนมัติ

## 💻 ตัวอย่างซอร์สโค้ดและตัวอย่างในโปรเจกต์ (Source Code & References)
* ตรวจสอบแบบซ้อมการผ่านกติกาในโฟลเดอร์: [compliance_drill](./compliance_drill)
  - [art37_57_compliance_log.md](./compliance_drill/art37_57_compliance_log.md) - บันทึกและเกณฑ์การทดสอบการตัดกระแสไฟฟ้าตามกฎข้อที่ 37 และ 57

## 🔍 คำสำคัญสำหรับศึกษาค้นคว้าต่อ (Keywords)
`Shell Eco-marathon Scrutineering`, `Emergency Stop kill time`, `BMS safety shutdown`, `Fail-safe verification`

## 🛠️ อ้างอิงและแหล่งศึกษาเพิ่มเติม (Resources)
- [Shell Eco-marathon Official Chapter I Rules](https://www.shellecomarathon.com/)

