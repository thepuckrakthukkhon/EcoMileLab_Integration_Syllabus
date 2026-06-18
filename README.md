# 🏎️ EcoMileLab Software Integration Team Syllabus

> คลังรวบรวมข้อมูลการเรียนรู้และการทดสอบระบบรวมซอฟต์แวร์ (Software Integration, HIL Testing, Safety Verification) สำหรับการออกแบบรถประหยัดพลังงานเพื่อลุยศึก **Shell Eco-Marathon** ตั้งแต่ 0 ถึง 100%

คลังเก็บข้อมูลนี้สร้างขึ้นและดูแลโดยทีม **Software Integration** เพื่อเป็นแนวทางการศึกษาค้นคว้า การสร้างชุดทดสอบ Hardware-in-the-Loop (HIL) การเชื่อมต่อระบบไฟต่ำควบคุมกับวงจรกำลังไฟฟ้าแรงสูง และการทดสอบระบบป้องกันเหตุฉุกเฉิน (Safety Failsafe) ตลอดระยะเวลารวม 25 เดือน เพื่อประสานการทำงานระหว่างทีม **Embedded** และทีม **Telemetry & Data** ได้อย่างราบรื่น

---

## 🎯 จุดประสงค์ของคลังข้อมูลนี้
* **ประสานงานระบบซอฟต์แวร์รอบคันรถ:** ตรรกะการควบคุมและสื่อสารต้องผ่านด่านตรวจความปลอดภัยและทำงานร่วมกันได้อย่างสมบูรณ์แบบ
* **ระบบทดสอบเสมือนจริง (HIL Bench):** เพื่อเป็นแหล่งเรียนรู้การสร้างบอร์ดทดสอบ HIL ปลดล็อกความสามารถในการดีบั๊กและจำลองเซนเซอร์คันเร่งและสัญญาณล้อก่อนรถจริงพร้อมวิ่ง
* **ยึดมั่นความปลอดภัยตามกติกาสากล:** รวบรวมแนวทางทดสอบ Fail-safe ทางไฟฟ้าและซอฟต์แวร์ (Shell Rules Art. 37 & 57) เพื่อให้การันตีผ่านด่านตรวจสภาพรอบแรก 100%

---

## 📂 สิ่งที่อยู่ข้างในคลังข้อมูลนี้
* **HANDBOOK.md:** คู่มือฉบับย่อที่อธิบายสถาปัตยกรรมระบบรวม ซอฟต์แวร์เซฟตี้ ข้อกำหนด Data Contract v1 การจูนมอเตอร์ VESC และการจัดระเบียบสายไฟ (Harness Routing) เพื่อเลี่ยงสัญญาณกวน (EMI)
* **โฟลเดอร์บทเรียนรายเดือน (Month 07 ถึง Month 21-25):**
  * **README.md ประจำเดือน:** คู่มือคำอธิบาย วิธีทดสอบ และเกณฑ์การประเมิน
  * **Source Code / Simulation ตัวอย่าง:** สคริปต์สแกนตรวจสอบ การออกแบบ HIL, โมเดลจำลอง และตรรกะการสกัดการทำงานของระบบ (Emergency Trigger)

---

## 🗺️ แผนการศึกษารายเดือนของทีม Integration (Monthly Syllabus Index)

| เดือน | หัวข้อการเรียนรู้หลัก | รายละเอียดเนื้อหาสำหรับฝั่ง Integration | ลิงก์รายละเอียดบทเรียน |
| :---: | :--- | :--- | :---: |
| **Month 07** | Git, Documentation & System Architecture | ทำความเข้าใจโครงสร้างและภาพรวมของระบบรถแข่ง, ตกลงมาตรฐาน Data Contract ระหว่างทีม Embedded & Telemetry | [Month_07_Git_and_System_Architecture](./Month_07_Git_and_System_Architecture) |
| **Month 08** | PCB Design Review & Signal Mapping | ร่วมรีวิววงจร VCU low-voltage PCB Signal Layout ป้องกัน EMI และจัดทำ Pinout mapping ที่ปลอดภัย | [Month_08_PCB_Layout_and_Signal_Review](./Month_08_PCB_Layout_and_Signal_Review) |
| **Month 09** | HIL Test Bench Setup | ออกแบบชุดจำลองสัญญาณเซนเซอร์คันเร่งคู่ (ADC) และความเร็วล้อ (Pulse) ส่งให้บอร์ด VCU ดีบั๊กบนโต๊ะปฏิบัติการ | [Month_09_HIL_Test_Bench_Setup](./Month_09_HIL_Test_Bench_Setup) |
| **Month 10** | HIL Integration Testing | การเขียนโค้ดระบบจำลอง และดีบั๊กร่วมกับโค้ด VCU FOC เพื่อเช็กความถูกต้องของการประมวลผลเซนเซอร์จำลอง | [Month_10_HIL_Integration_Testing](./Month_10_HIL_Integration_Testing) |
| **Month 11** | Contactor & Safety Relay Integration | เชื่อมต่อ VCU สั่งจ่ายไฟ Low-Voltage เข้าไปสั่งตัดต่อ High-Voltage Contactor/Relay 48V อย่างปลอดภัย | [Month_11_Contactor_and_Safety_Relay_Integration](./Month_11_Contactor_and_Safety_Relay_Integration) |
| **Month 12** | Integrated VESC Tuning & Motor Commutation | ประกอบทดสอบ VESC ร่วมกับมอเตอร์จริง ปรับจูน FOC Feedback และทิศทางการหมุนมอเตอร์ผ่านระบบไฟฟ้า | [Month_12_VESC_Tuning_and_Commutation](./Month_12_VESC_Tuning_and_Commutation) |
| **Month 13** | Complete Vehicle Software Integration & Harness | ติดตั้งระบบไฟฟ้าทั้งหมดลงตัวรถคันจริง จัดสายไฟ (Harness Routing) แผงสวิตช์ควบคุมหลัก และทดสอบสัญญาณกวน | [Month_13_Vehicle_Software_Integration_and_Harness](./Month_13_Vehicle_Software_Integration_and_Harness) |
| **Month 14** | Technical Inspection Simulation (Art. 37 & 57) | ซ้อมตรวจสภาพทางเทคนิคเสมือนจริง ยืนยันระบบกดปุ่ม E-Stop และการตัดจ่ายกระแสไฟทันที 100ms ปลอดภัย | [Month_14_Technical_Inspection_Simulation](./Month_14_Technical_Inspection_Simulation) |
| **Month 15** | First Field Trial & Telemetry Verification | วิ่งทดสอบสนามครั้งแรก ตรวจการทำงานของเซนเซอร์ขณะสั่นสะเทือน ตรวจวัด Packet loss ของวิทยุ LoRa หน้างาน | [Month_15_First_Field_Trial](./Month_15_First_Field_Trial) |
| **Month 16** | Diagnostic Console & System Calibration | ทดสอบใช้ Diagnostic CLI Console ในการดึงสเตตัส สอบเทียบพารามิเตอร์คันเร่งและเกณฑ์ขีดจำกัดมอเตอร์ | [Month_16_Diagnostic_Console_and_Calibration](./Month_16_Diagnostic_Console_and_Calibration) |
| **Month 17** | Thermal Derating & Energy Efficiency | สอบเทียบระบบจำกัดกำลังไฟ (Thermal Derating) เมื่อมอเตอร์ร้อน และตรวจสอบข้อมูล Wh/km ร่วมกับพิทสเตชัน | [Month_17_Thermal_Derating_and_Efficiency](./Month_17_Thermal_Derating_and_Efficiency) |
| **Month 18** | Driver Coaching Integration & Coasting | นำระบบแนะนำการขับ (Driver Coaching) ขึ้นรถจริงและฝึกซ้อมตรรกะสั่งปล่อยรถไหลอิสระ (Coasting) | [Month_18_Driver_Coaching_Integration](./Month_18_Driver_Coaching_Integration) |
| **Month 19** | Long-Run Reliability & Load Testing | วิ่งต่อเนื่องนานกว่า 2 ชั่วโมง เพื่อทดสอบความร้อนสะสม ชิ้นส่วนไฟฟ้า และตรวจสอบ Memory Leak ของซอฟต์แวร์ | [Month_19_Long_Run_Reliability](./Month_19_Long_Run_Reliability) |
| **Month 20** | Software Release & Checksum Verification | การจัดตั้ง Software Release (v1.0-integration) และตรวจสอบค่าผลรวม Checksum ป้องกันไฟล์เสียก่อนแข่ง | [Month_20_Software_Release_and_Checksum](./Month_20_Software_Release_and_Checksum) |
| **Month 21-25** | Race Operation & Scrutineering Support | สแตนด์บายสนับสนุนหน้าด่าน Scrutineering จริง วางแผนสำรองสายสัญญาณพิทเลน และเตรียม VCU สำรองพร้อมใช้ | [Month_21_25_Race_Operation](./Month_21_25_Race_Operation) |

---

## 🛠️ ขั้นตอนสำหรับการเริ่มต้นสำหรับผู้เรียนใหม่ (How to Start)
1. **ติดตั้งโปรแกรมเตรียมพร้อม:**
   - ติดตั้งตัวรันประวัติเวอร์ชัน [Git For Windows](https://git-scm.com/)
   - ติดตั้ง [VS Code Editor](https://code.visualstudio.com/) หรือ IDE ที่รองรับ Python/C
2. **ดาวน์โหลดเอกสารคู่มือแผนรายเดือน:**
   - ตรวจดูหัวข้อและข้อกำหนดความสัมพันธ์เชิงเวลาได้ในไฟล์หลัก [EcoMileLab_Learning_Roadmap.xlsx](../EcoMileLab_Learning_Roadmap.xlsx)
3. **ทำการ Clone คลังเก็บข้อมูลนี้เพื่อเรียนรู้:**
   ```bash
   git clone <ลิ้งก์ของ GitHub Repo นี้เมื่อคุณสร้างเสร็จ>
   ```

---
*EcoMileLab — Software Integration & Safety Verification for Sustainable Racing*
