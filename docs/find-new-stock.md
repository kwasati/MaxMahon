# หาหุ้นปันผลตัวใหม่ไว้ DCA (งานประจำ 2 ใน 3 · F7)

Art สั่ง scan หาหุ้นใหม่ → ทำตามนี้ · คำถามที่ต้องตอบ: "ตัวนี้ถือและซื้อทุกเดือนไปอีก 10–20 ปี แบบไม่สนราคา ปันผลจะพาไปถึงไหน เทียบกับตัวที่ถืออยู่" · คิวที่ใช้: `C:\WORKSPACE\projects\4-MaxMahon\roadmap\queue-new-stock-scan.md`

## ขั้นตอน (ตั้ง `PYTHONUTF8=1` ทุกคำสั่ง)
1. สแกนทั้งตลาด: `py C:\WORKSPACE\projects\4-MaxMahon\scripts\screen_stocks.py` แล้ว `py C:\WORKSPACE\projects\4-MaxMahon\scripts\scan.py` → `reports\scan_<วันที่>.md` (งบเพิ่งออก → ใส่ `--fresh` ที่ `screen_stocks.py`)
2. คัดสั้น (หัวทำ · คัดด้วยตัวเลข ห้ามตั้งเกณฑ์ขนาดบริษัทเพิ่มเอง — ด่าน ≥5 พันล้านพอแล้ว · นิเวศน์ไม่มีเลขขนาด (C5) · Art 2026-12-15 "เรามองตัวเลขเป็นหลัก"): จากท่อน "ผ่านทางหลัก" + "ผ่านทางอนุโลม" · เกณฑ์ตั้งต้น (เราตั้งเอง): จ่ายไม่ขาด ≥10 ปี · ลด ≥10% ใน 10 ปีไม่เกิน 1 ครั้ง · ปันผลโต 10 ปี ≥3% · ไม่มีธง · ตัดตัวที่ถืออยู่แล้ว · ท่อน "ต้องตรวจข้อมูลก่อนเชื่อ" ห้ามคัดจนพิสูจน์ตัวเลข · อ่านอัตราโตตาม `C:\WORKSPACE\projects\4-MaxMahon\knowledge\domain\growth-metric-traps.md` · เหลือ 3–5 ตัว พร้อมเหตุที่คัด 1 บรรทัด
3. ใบข้อเท็จจริงทุกตัวที่คัด: `py C:\WORKSPACE\projects\4-MaxMahon\scripts\fact_sheet.py <SYM> --refresh` → เทียบกับหุ้นที่ถือบนฐานเดียวกัน (ราคาวันเดียวกัน · ปันผลปกติปีล่าสุด · ตาราง DCA ปีที่ 10 / 20) ลง `research\niwes-candidates-<yyyy-mm-dd>.md` (แบบ: `research\niwes-candidates-2026-10-28.md` ท่อน 1–2)
4. ตัวที่ชนะตัวที่ถืออยู่อย่างน้อย 1 แกน → deep dive ตาม `C:\WORKSPACE\projects\4-MaxMahon\docs\deep-dive.md` (Opus · N10)
5. สรุปให้ Art: ตารางเทียบ + ตัวไหนน่าเข้า เข้าแทนน้ำหนักไหน → Art กับหัวตัดสิน · Art เคาะรับเข้าแผน → แก้ TARGETS ใน `scripts\rebalance.py` + F1 ใน `C:\WORKSPACE\projects\4-MaxMahon\roadmap\agreed-portfolio-framework.md`

## กติกา
- สายสแกนตัดสินด้วยตัวเลขตายตัว ไม่ใช้ AI (S1) · ความเห็น / คำตัดสินเริ่มที่ขั้น 2
- DCA ไม่สนราคา → ราคาไม่ใช่ด่าน (N5) ใช้แค่บอกจุดยิงกระสุน (F5) · ด่าน = yield ≥5% หรือ 2–5% ที่โตจนถึง 5% ใน 5 ปี (N4)
- หาเฉพาะหุ้นปันผลแนวนิเวศน์ · ขาเซียนฮงเลิกแล้ว ไม่ใช้ Hong scanner (F8)
- ไม่สั่งซื้อ / ขาย (R6)
