# Month 20: Software Release, Verification & Checksum Security
> ทำ Software Release (v1.0-integration) จัดทำเอกสารทางเทคนิค และทำ Checksum ตรวจรับรองความถูกต้องของไฟล์วันแข่ง

---

## 🎯 เป้าหมายประจำเดือน
* สร้างซอฟต์แวร์เวอร์ชันสมบูรณ์เสร็จสิ้นอย่างเป็นทางการ (Freeze Code)
* ป้องกันเหตุการณ์คอมไพล์โค้ดผิดเวอร์ชันวันแข่งด้วยระบบผลรวมตรวจสอบ Checksum (SHA-256)
* ส่งมอบคู่มือการใช้และการทำงานระบบซอฟต์แวร์แบบสมบูรณ์แก่ทีมตรวจสภาพ

## 📅 รายละเอียดการศึกษารายสัปดาห์
* **สัปดาห์ที่ 1-2: Software Freeze & Git Tag Release**
  - ทำการตรวจสอบ Git History และล็อก Branch หลัก (Freeze Master/Main Branch)
  - ทำการติดป้ายระบุเวอร์ชัน `git tag -a v1.0-integration -m "Release version for race"`
* **สัปดาห์ที่ 3-4: Firmware Checksum Verification**
  - คำนวณผลรวมเช็คซัม (Checksum SHA-256) ของไฟล์เฟิร์มแวร์ .bin หลังคอมไพล์สำเร็จ
  - จัดเก็บคีย์ผลรวมตรวจสอบสำหรับนำไปยื่นแสดงกับวิศวกรผู้คุมกฎในวันตรวจเทคนิคจริง

## 💻 ตัวอย่างซอร์สโค้ดและตัวอย่างในโปรเจกต์ (Source Code & References)
* ตรวจสอบสคริปต์คำนวณความปลอดภัยในโฟลเดอร์: [checksum_gen](./checksum_gen)
  - [generate_checksum.py](./checksum_gen/generate_checksum.py) - สคริปต์สกัดค่าผลรวม (Checksum Utility) แบบ SHA-256 ป้องกันซอฟต์แวร์เสียหาย

## 🔍 คำสำคัญสำหรับศึกษาค้นคว้าต่อ (Keywords)
`Git release tagging`, `Firmware checksum security`, `SHA-256 verification`, `Code freezing process`

## 🛠️ อ้างอิงและแหล่งศึกษาเพิ่มเติม (Resources)
- [How to create Git tags](https://git-scm.com/book/en/v2/Git-Basics-Tagging)

