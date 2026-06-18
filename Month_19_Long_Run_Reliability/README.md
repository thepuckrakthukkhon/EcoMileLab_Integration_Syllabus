# Month 19: Long-Run Reliability & Load Testing
> ทดสอบความเสถียรของระบบไฟฟ้ารถวิ่งต่อเนื่องเกิน 2 ชั่วโมง ปราศจากบั๊กความจำรั่วไหล (Memory Leak) และระบบค้าง

---

## 🎯 เป้าหมายประจำเดือน
* มั่นใจว่าซอฟต์แวร์ระบบรวมทั้งหมดทำงานได้เสถียรต่อเนื่องตราบเท่าระยะเวลาวิ่งแข่งจริง
* ทดสอบระบบและสแกนพารามิเตอร์หาภาวะคอขวด ข้อผิดพลาดหน่วยความจำ (Memory Leak) และสัญญาณรบกวนสะสม
* ตรวจสอบการตอบสนองของระบบ Watchdog Timer (WDT) เมื่อระบบหลักขัดข้อง

## 📅 รายละเอียดการศึกษารายสัปดาห์
* **สัปดาห์ที่ 1-2: 2-Hour Continuous Bench Test**
  - เปิดบอร์ด VCU และ VESC ทำงานขับมอเตอร์ต่อเนื่องยาว 2 ชั่วโมงขึ้นไปบน HIL
  - สแกนดูการใช้งานหน่วยความจำ RAM ของ ESP32 ทุกๆ 1 นาที หากพบว่ามีค่าลดลงเรื่อยๆ (Memory Leak) ให้ไล่โค้ดตรวจเช็กหน่วยความจำ
* **สัปดาห์ที่ 3-4: Watchdog Timer (WDT) Verification**
  - ตรวจสอบระบบรีเซ็ตตัวเองและเปิดการทำงานของ Watchdog Timer
  - จำลองสภาวะโค้ดค้าง (Hang/Infinite Loop) เพื่อดูว่า ESP32 สามารถรีบูตตัวเองกลับมาทำงานสเตจหลักและสั่งตัดระบบไฟฟ้าได้อย่างปลอดภัยหรือไม่

## 💻 ตัวอย่างซอร์สโค้ดและตัวอย่างในโปรเจกต์ (Source Code & References)
* ตรวจสอบเครื่องมือไล่วิเคราะห์หน่วยความจำในโฟลเดอร์: [memory_leak_check](./memory_leak_check)
  - [leak_checker.py](./memory_leak_check/leak_checker.py) - สคริปต์สแกนค่าข้อความหน่วยความจำคงเหลือเพื่อตรวจจับการรั่วไหล (Memory Leak Parser)

## 🔍 คำสำคัญสำหรับศึกษาค้นคว้าต่อ (Keywords)
`ESP32 Memory Leak detection`, `Watchdog Timer verification`, `Long-run reliability test`, `Software runtime exceptions`

## 🛠️ อ้างอิงและแหล่งศึกษาเพิ่มเติม (Resources)
- [Debugging Memory Leaks in ESP-IDF](https://docs.espressif.com/projects/esp-idf/en/latest/esp32/api-reference/system/mem_alloc.html)

