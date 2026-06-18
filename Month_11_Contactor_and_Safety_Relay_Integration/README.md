# Month 11: Low-Voltage Interface to High-Voltage Contactor Integration
> ประสานงานต่อวงจรระดับสัญญาณ VCU GPIO เข้าควบคุมการตัดต่อรีเลย์กำลังไฟฟ้าสูง 48V และวงจรหน่วงพรีชาร์จ (Pre-charge Delay)

---

## 🎯 เป้าหมายประจำเดือน
* เชื่อมต่อวงจรไฟต่ำ VCU ควบคุมรีเลย์กำลังหลักสำหรับตัดต่อระบบแบตเตอรี่ขับเคลื่อน 48V
* ควบคุมตรรกะการหน่วงเวลา Pre-charge เพื่อป้องกันหน้าสัมผัสคอนแทกเตอร์พังชำรุด
* ตรวจสอบความถูกต้องของสเตจตรรกะการเปิดปิดวงจรด้วยมัลติมิเตอร์และออสซิลโลสโคป

## 📅 รายละเอียดการศึกษารายสัปดาห์
* **สัปดาห์ที่ 1-2: Pre-charge Logic Review & Circuit Assembly**
  - ต่อบอร์ดขับมอเตอร์ VESC ร่วมกับบอร์ด VCU และตัวต้านทาน Pre-charge
  - ประกอบสวิตช์ทรานซิสเตอร์กำลัง (MOSFET/Optocoupler) เพื่อแปลงขาสัญญาณ VCU GPIO 3.3V ไปทริกคอยล์รีเลย์ 12V
* **สัปดาห์ที่ 3-4: Delay & Safety Verification**
  - ตรวจวัดการทำงานของ VCU ในการเปิดรีเลย์ Pre-charge ก่อน แล้วเว้นจังหวะ 1-2 วินาทีให้ประจุเต็ม จึงสั่งประกบคอนแทกเตอร์หลัก
  - ใช้มัลติมิเตอร์วัดแรงดันปลายทางเพื่อให้แน่ใจว่าได้ 48V เต็มและหน้าสัมผัสไม่มีประกายไฟแลบ

## 💻 ตัวอย่างซอร์สโค้ดและตัวอย่างในโปรเจกต์ (Source Code & References)
* ตรวจสอบแผนผังตรรกะควบคุมในโฟลเดอร์: [contactor_logic](./contactor_logic)
  - [contactor_fsm.md](./contactor_logic/contactor_fsm.md) - สเตตแมชชีนออกแบบการสลับสถานะของตัวต้านทานพรีชาร์จและคอนแทกเตอร์กำลังหลัก

## 🔍 คำสำคัญสำหรับศึกษาค้นคว้าต่อ (Keywords)
`Pre-charge circuit logic`, `Optocoupler relay driver`, `High voltage contactor control`, `ESP32 transistor switch`

## 🛠️ อ้างอิงและแหล่งศึกษาเพิ่มเติม (Resources)
- [Pre-charge Circuit Design Guide](https://en.wikipedia.org/wiki/Pre-charge)

