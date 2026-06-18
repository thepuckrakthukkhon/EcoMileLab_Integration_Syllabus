# Month 12: Integrated VESC Tuning & Motor Commutation Test
> ต่อบอร์ดจริงบนโต๊ะแล็บรันขับมอเตอร์จริง ปรับแต่งพารามิเตอร์ VESC และตรวจสอบทิศทางการหมุนตลอดจน Feedback ของมอเตอร์

---

## 🎯 เป้าหมายประจำเดือน
* เรียนรู้การใช้โปรแกรม VESC Tool ในการจูนระดับมอเตอร์ไฟฟ้ากระแสสลับ
* สั่งหมุนมอเตอร์จริงโดยใช้สาย UART/CAN ควบคุมจาก VCU
* วิเคราะห์ข้อมูลป้อนกลับ (Feedback Loop) ทางคณิตศาสตร์ของ VESC FOC

## 📅 รายละเอียดการศึกษารายสัปดาห์
* **สัปดาห์ที่ 1-2: Motor Detection & VESC Tuning**
  - เชื่อมต่อโปรแกรม VESC Tool ผ่านคอมพิวเตอร์เข้ากับบอร์ด VESC ขับมอเตอร์
  - ทำการตรวจสอบหาพารามิเตอร์มอเตอร์ (Motor Detection: L, R, Flux Linkage)
  - ปรับจูนลิมิตการกินกระแสไฟตามกติกาของ Shell เพื่อไม่ให้กระแสไฟเกินเกณฑ์กำหนด
* **สัปดาห์ที่ 3-4: VCU-VESC Integration Commutation**
  - เขียนสคริปต์บน VCU เพื่อสั่งส่งค่าความต้องการแรงบิด/ความเร็วผ่านพอร์ต CAN หรือ UART สู่ VESC
  - ตรวจจับความถูกต้องของการหมุนกลับทิศทาง (Commutation Direction) และการอ่านข้อมูลสเตตัสความร้อน กระแสไฟย้อนกลับ

## 💻 ตัวอย่างซอร์สโค้ดและตัวอย่างในโปรเจกต์ (Source Code & References)
* ตรวจสอบค่าคอนฟิกตัวควบคุมความชิ้นในโฟลเดอร์: [vesc_tuning](./vesc_tuning)
  - [vesc_config_template.xml](./vesc_tuning/vesc_config_template.xml) - ไฟล์ตัวอย่างพารามิเตอร์ตั้งต้นสำหรับอัปโหลดเข้าตัว VESC ผ่าน VESC Tool

## 🔍 คำสำคัญสำหรับศึกษาค้นคว้าต่อ (Keywords)
`VESC Tool configuration`, `Field Oriented Control tuning`, `CAN bus VESC communication`, `Motor commutation test`

## 🛠️ อ้างอิงและแหล่งศึกษาเพิ่มเติม (Resources)
- [VESC Project Official Documentation](https://vesc-project.com/)

