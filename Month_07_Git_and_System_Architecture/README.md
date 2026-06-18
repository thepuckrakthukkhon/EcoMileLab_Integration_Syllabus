# Month 07: Git, Documentation & System Architecture Setup
> ปูพื้นฐานแนวคิดการประสานงานระบบ (System Integration) และตกลงมาตรฐานข้อตกลงข้อมูล (Data Contract) ระหว่างทีม Embedded และ Telemetry

---

## 🎯 เป้าหมายประจำเดือน
* เข้าใจผังการไหลของข้อมูลในรถแข่งประหยัดพลังงาน (System Dataflow)
* ทำความเข้าใจกฎกติกาการใช้ Git ร่วมกับทีม Embedded และ Telemetry
* จัดตั้งและตกลงมาตรฐาน Data Contract (Byte Structure Schema) ร่วมกันเพื่อให้ Embedded เข้ารหัสและ Telemetry ถอดรหัสตรงกัน

## 📅 รายละเอียดการศึกษารายสัปดาห์
* **สัปดาห์ที่ 1: Git & GitHub Integration Workflows**
  - เรียนรู้วิธีการทำงานบน Git แบบ Multi-team (Branching, Pull Request, Conflicts resolution)
  - ทดลองจำลองแก้ไขข้อขัดแย้งของไฟล์ร่วมกัน
* **สัปดาห์ที่ 2: Data Contract Design**
  - ออกแบบและสรุปโครงสร้างข้อมูลไบนารีระดับบิต (Data Struct)
  - กำหนดตำแหน่งบิต ขนาดตัวแปร และประเภทตัวแปรของแต่ละข้อมูล เช่น ความเร็วรถ, กระแสไฟฟ้า, แรงดัน, อุณหภูมิ
* **สัปดาห์ที่ 3-4: System Signal & Architecture Mapping**
  - ร่างแผนผังการเดินสายสัญญาณและการไหลของระบบควบคุมไฟฟ้าต่ำ (Control Signals Layout)
  - จัดสัมมนาตกลงอินเตอร์เฟสความเชื่อมโยงกับทีมพัฒนาบอร์ด VCU

## 💻 ตัวอย่างซอร์สโค้ดและตัวอย่างในโปรเจกต์ (Source Code & References)
* ตรวจสอบโครงร่างสัญญาข้อมูลในโฟลเดอร์: [data_contract_design](./data_contract_design)
  - [data_contract_template.json](./data_contract_design/data_contract_template.json) - โครงสร้าง JSON ของสัญญาข้อมูล
  - [data_contract_test.py](./data_contract_design/data_contract_test.py) - สคริปต์ไพธอนสาธิตการแปลงข้อมูลเป็นระดับบิต (Struct Packaging)

## 🔍 คำสำคัญสำหรับศึกษาค้นคว้าต่อ (Keywords)
`System Integration Architecture`, `Data Contract Schema`, `Git Conflicts Resolution`, `Binary Serialization Struct`

## 🛠️ อ้างอิงและแหล่งศึกษาเพิ่มเติม (Resources)
- [Git & GitHub Workflows Guide](https://git-scm.com/doc)
- [Binary Structure Packaging in C/Python](https://docs.python.org/3/library/struct.html)

