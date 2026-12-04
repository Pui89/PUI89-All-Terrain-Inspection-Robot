## วัตถุประสงค์และขอบเขตหลักฐาน
ติดป้ายกำกับพื้นผิว เหตุการณ์การเคลื่อนที่และฉากตรวจสอบของหุ่นยนต์สี่ขา วิดีโอจากหุ่นยนต์ของบุคคลอื่นเป็นข้อมูลอ้างอิง ไม่ใช่ผลทดสอบ Sentinel เอกสารนี้เป็น SPECIFIED

## งานหลัก
- `terrain`: grass, gravel, mud, wet_ground, slope, stairs, threshold, obstacle, unknown
- `locomotion_event`: stable, slip, stumble, recovery, obstacle_negotiation, unknown

## Metadata บังคับ
แหล่งข้อมูล/เจ้าของสิทธิ์, รุ่นหุ่นยนต์, ที่มาของหุ่นยนต์และเซนเซอร์, ตำแหน่งกล้อง, site/session, ลักษณะพื้นผิวและสิ่งกีดขวาง, timestamp, telemetry หากมีเครื่องมือวัดจริง, ผู้ดูแลความปลอดภัย, confidence และ uncertainty

## กฎและ QC
ห้ามเรียก ANYmal หรือหุ่นยนต์อื่นว่า Sentinel แยกการสังเกตจากวิดีโอออกจาก telemetry และ ground truth ที่วัดจริง บันทึก slip/stumble/recovery เฉพาะเมื่อเห็นชัด กรณีถูกบังให้ unknown รวมวิดีโอของหุ่นยนต์/site/session เดียวกันไว้ใน split เดียว ตรวจที่มาของ platform/เซนเซอร์ ความตรงเวลา ภาพเบลอ การบังและความเห็นพ้องผู้ติดป้าย

## ความปลอดภัย
ภารกิจต้องมีมนุษย์กำกับ ห้าม AI รับรองว่าพื้นที่ปลอดภัยเอง เมื่อเกิด critical fault ต้องหยุดอย่างปลอดภัยและแจ้งผู้ควบคุม ไม่ครอบคลุม narcotics หรือ forensic screening