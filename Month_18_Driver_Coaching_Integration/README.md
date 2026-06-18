# Month 18: Driver Coaching Integration & Coasting Drills
> ประสานและทดสอบตรรกะช่วยเหลือคนขับในสนามแข่ง ส่งสัญญาณไฟเตือนหรือข้อความทางหน้าจอให้ปล่อยรถไหลอิสระ (Coasting)

---

## 🎯 เป้าหมายประจำเดือน
* บูรณาการระบบสื่อสารช่วยเหลือนักแข่ง (Driver Coaching)
* ช่วยลดการสูญเสียพลังงานโดยส่งสัญญาณบอกจุดปิดคันเร่งและปล่อยรถไหล (Coasting Instruction)
* ทดสอบระบบประสานการตัดสินใจจากพิทไปยังหน้าจอควบคุมของคนขับจริง

## 📅 รายละเอียดการศึกษารายสัปดาห์
* **สัปดาห์ที่ 1-2: Coasting Logic Testing**
  - วิเคราะห์และดึงพิกัดสนามจำลองในรถมาเปรียบเทียบหาจุดปล่อยไหล (Coasting Point)
  - ประสานการส่งชุดพัลส์สัญญาณเสียงหรือไฟ LED กระพริบบนพวงมาลัยรถแข่ง
* **สัปดาห์ที่ 3-4: Pitch-to-Car Communication Loop**
  - ยิงสเตตัสความเร็วและปริมาณการสิ้นเปลืองสะสม เพื่อประเมินเวลาสิ้นสุดแต่ละรอบ
  - ปรับการแสดงผลแผงหน้าปัดหรือการแจ้งเตือนคนขับให้เหมาะสมและไม่รบกวนสมาธิขณะเลี้ยว

## 💻 ตัวอย่างซอร์สโค้ดและตัวอย่างในโปรเจกต์ (Source Code & References)
* ตรวจสอบสมการคำนวณระยะปล่อยไหลในโฟลเดอร์: [coasting_calc](./coasting_calc)
  - [coasting_advisor.py](./coasting_calc/coasting_advisor.py) - สคริปต์ประเมินความเร็วและระยะห่างจุดทางโค้งเพื่อแนะนำสเตตัสหน่วงความเร็ว (Coasting Advising)

## 🔍 คำสำคัญสำหรับศึกษาค้นคว้าต่อ (Keywords)
`Driver Coaching UI`, `Coasting efficiency strategy`, `HMI design in race cars`, `Telemetry visual feedbacks`

## 🛠️ อ้างอิงและแหล่งศึกษาเพิ่มเติม (Resources)
- [Coasting and Eco-Driving Strategies](https://www.sciencedirect.com/)

