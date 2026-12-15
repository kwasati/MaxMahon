# คิว: สแกนหาหุ้นปันผลตัวใหม่เข้า DCA (แนวนิเวศน์) + ตัวแทนขาเซียนฮงที่เลิก
ใบของ `C:\WORKSPACE\projects\4-MaxMahon\ROADMAP.md` · สร้าง 2026-12-14

## ขอบเขต
หาหุ้นปันผลระยะยาวตัวที่ 4 ของพอร์ตใหม่ = AMATA BBL TCAP + ตัวใหม่ 1 ตัว + เงินสด 5% (F7 F8 · Art 2026-12-14) · DCA ทุกเดือนไม่สนราคา เงินแต่ละเดือนไม่เท่ากัน · ขั้นตอนประจำ: `C:\WORKSPACE\projects\4-MaxMahon\docs\find-new-stock.md`
- หุ้นเซียนฮงเดิม TOA SISB SECURE MOSHI ถือไว้ ห้ามซื้อเพิ่ม ขายตอนได้ตัวใหม่ / แผนชัด (F8)
- คัดด้วยตัวเลข ไม่ตั้งเกณฑ์ขนาดเพิ่มจากด่าน 5 พันล้าน (Art 2026-12-15)

## สถานะ
2026-12-15 ตัวเต็ง = PTTEP (Art ชอบ อยากได้หุ้นพลังงาน) + KTC (Art หวั่นใจสุด: เคยพีค ราคาร่วงมาก) · BDMS ตก (ปันผลปกติไม่ถึงเกณฑ์ C2) · ผลทั้งหมด `C:\WORKSPACE\projects\4-MaxMahon\research\niwes-candidates-2026-12-14.md` ท่อน 4–6
ต่อ (ยังไม่ได้ทำ · Art สั่งลุยแล้ว 2026-12-15 แต่แท็บ Opus ชน limit ยังไม่มีเล่มไหนเขียน):
1. deep dive STANLY SAPPE SIS FTREIT (รอบ 2 คัดด้วยตัวเลข) + เจาะ KTC: ราคาตอนพีคกับเหตุที่ร่วง · ผู้บริหารทุกชุด · คดี · ข่าว 2015–2026 → ใบงานเขียนเสร็จแล้ว 5 ใบ (path ในท่อน ใบที่เกี่ยว)
2. วิธีส่ง: `ws.mjs plan maxmahon` → `ws.mjs desk` → `ws.mjs job <slug>` ทีละใบ → คัด `## งาน` จากใบเก่า (path ใบข้อเท็จจริง `_desk\maxmahon\xd73\facts\` ในใบเก่า → ออกใหม่ด้วย `fact_sheet.py <SYM> --out <ws.mjs file>`) → `ws.mjs send <job> --model opus` (N10)
3. ได้ครบ → เทียบกับ PTTEP KTC ในตารางท่อน 4 ของ niwes-candidates → เสนอตัวที่ 4 + สัดส่วน → Art เคาะ → แก้ `TARGETS` ใน `scripts\rebalance.py` + F1 ใน `roadmap\agreed-portfolio-framework.md` + เพิ่ม `normal_eps` / `growth_scenarios` ของตัวใหม่ใน config จากท่อนท้ายเล่ม

## ต้องเคาะ
1. ตัวที่ 4: PTTEP · KTC · หรือตัวจากรอบ 2 (หลัง deep dive ข้อ 1 ของ ต่อ)
2. สัดส่วนใหม่ — ร่างของหัว: AMATA 30 · BBL 25 · TCAP 20 · ตัวที่ 4 20 · เงินสด 5 (ถ้า KTC หุ้นการเงินรวม 65% ไม่นับ TISCO — R5 ว่าตั้งใจ)

## Art เคาะ / สั่ง (วันที่ + คำ Art)
- 2026-12-14 Art: "อีกอย่าง กูอยากทำการ scan หาหุ้นใหม่ ที่เน้นปันผลในระยะยาว เพราะแผนคือ dca ซื้อแบบไม่สนราคา ทุกเดือนละ 1-2 ครั้ง ด้วยเงินสด ที่ไม่ได้เท่ากันทุกเดือน เพราะขึ้นกับเงินที่หาได้ เป้าคือ dca หุ้นที่เลือกไว้ไปเรื่อยๆ เพื่อหวังปันผล ตามแนว niwes"
- 2026-12-14 "Art: แก้ในเอกสารด้วยว่าเราไม่เอาเซียนฮงแล้ว จะเหลือแค่ปันผล niwes อย่างเดียว"
- 2026-12-14 "Art: ใช่ ถือไว้ก่อนจนกว่าจะได้ตัวใหม่ หรือ คุยแผนจนชัดเจนแล้วค่อยขาย 4 ตัวนั้นทิ้ง"
- 2026-12-14 "Art (น้ำหนัก 25% ไปไหน): เอาไปกระจายใส่ 4+1 เพราะเราจะปรับพอร์ตใหม่ ให้เหลือหุ้นแค่ 4 ตัว + 1 เงินสด เพราะงั้นมันต้องปรับสัดส่วนใหม่หมด"
- 2026-12-14 "Art (4 ตัว = AMATA BBL TCAP + หาเพิ่ม 1 ตัว ใช่ไหม): ใช่ หาใหม่สิ"
- 2026-12-14 "Art (deep dive PTTEP BDMS + อัปเดต KTC): ok อย่าลืมวิเคราะห์ amata bbl tcap ด้วยว่าควรไปต่อไหม"
- 2026-12-15 "Art: 2 ตัวนี้ pptep ktc เป็น 2 ตัวที่กูเห็นด้วยนะ แต่ก็อย่าประมาทและอย่าลืมมองหุ้นตัวอื่นๆ เพราะตอนเราค้นหาจนได้ amata bbl tcap มา ก็เพราะเราไม่ได้มองแค่ว่าเป็นหุ้นใหญ่ แต่เรามองตัวเลขเป็นหลัก · ktc เป็นตัวที่กูหวั่นใจสุด เพราะมันเคยพีคสุดมาแล้ว และราคาร่วงจากตอนพีคมาเยอะ ต้องไปไล่ประวัติและตัวผู้บริหารทั้งอดีตและปัจจุบัน และไล่เรื่องข่าวๆต่างๆด้วย · ส่วน pptep นี่กูชอบนะ อยากได้หุ้นพลังงานมาไว้ในพอร์ตนานแล้ว"
- 2026-12-15 "Art (เกณฑ์ขนาดของนิเวศน์ = ไม่มีเลข · ด่านเรา 5 พันล้าน): งั้นไปดูกันที่ 5พันล้าน ว่าจะเจอตัวไหนบ้าง ลุยเลย"

## ใบที่เกี่ยว
- ใบงานที่ยังไม่ได้ทำ (ท่อน `## งาน` คัดใช้ได้ทั้งท่อน · โฟลเดอร์ไม่อยู่ใน git อยู่บนเครื่องนี้เท่านั้น): `C:\WORKSPACE\_archive\desk\2026-12\xd73\job-07-dd-stanly.md` · `C:\WORKSPACE\_archive\desk\2026-12\xd73\job-08-dd-sappe.md` · `C:\WORKSPACE\_archive\desk\2026-12\xd73\job-09-dd-sis.md` · `C:\WORKSPACE\_archive\desk\2026-12\xd73\job-10-dd-ftreit.md` · `C:\WORKSPACE\_archive\desk\2026-12\xd73\job-11-ktc-history.md`
- ผลรอบนี้ (ตาราง + เหตุคัด/ตัด รอบ 1–2): `C:\WORKSPACE\projects\4-MaxMahon\research\niwes-candidates-2026-12-14.md` · เล่ม `C:\WORKSPACE\projects\4-MaxMahon\research\pttep-deep-dive-2026-12-14.md` · `C:\WORKSPACE\projects\4-MaxMahon\research\ktc-deep-dive-2026-12-14.md` · `C:\WORKSPACE\projects\4-MaxMahon\research\bdms-deep-dive-2026-12-14.md`
- ผลสแกน 2026-12-14: `C:\WORKSPACE\projects\4-MaxMahon\reports\scan_2026-12-14.md`
- รอบก่อน (KBANK KTC HMPRO): `C:\WORKSPACE\projects\4-MaxMahon\research\niwes-candidates-2026-10-28.md`
- กรอบพอร์ต + เลิกเซียนฮง (F1 F5–F8): `C:\WORKSPACE\projects\4-MaxMahon\roadmap\agreed-portfolio-framework.md` · ด่านคัด (N4 N5 N10): `C:\WORKSPACE\projects\4-MaxMahon\roadmap\agreed-selection-system.md`
