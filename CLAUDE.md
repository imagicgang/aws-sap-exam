# CLAUDE.md — คู่มือทำงานในโปรเจกต์ SAP-C02 Practice Desk

อ่านไฟล์นี้ให้จบก่อนแก้อะไรทุกครั้ง (เขียนให้ละเอียดเพราะอาจสลับไปใช้โมเดลเล็ก เช่น Haiku — ทำตามขั้นตอนทีละข้อ อย่าข้าม และอย่าเดา)

เจ้าของโปรเจกต์: William (Thanapon) — full-stack engineer กำลังเตรียมสอบ AWS Solutions Architect Professional (SAP-C02)
ภาษาที่ใช้คุยและเขียนคำอธิบาย: **ไทย** (คงชื่อ AWS service / ศัพท์เทคนิคเป็นอังกฤษ)

---

## 0. กฎเหล็ก (อ่านก่อน)

1. **ห้ามอ่านหรือพิมพ์ `back-end/.env`** (มี OPENAI_API_KEY) ใช้ `.env.example` แทนถ้าจะดูโครงสร้าง
2. **ห้าม commit / push / deploy เอง** จนกว่า William จะสั่ง ถ้าสั่ง commit ให้ใส่ trailer ตามที่ระบบ/เซสชันกำหนด
3. **ห้ามแก้ไฟล์ที่เป็น generated output**: `front-end/data/questions.json` (สร้างจาก parse_exam.py), `front-end/data/study-notes.json` (aggregate เก่า ไม่ได้ถูกอ่านแล้ว), `dist/` และ `front-end/dist/` (gitignored, ถูกลบทิ้งเมื่อรัน build_static.py)
4. **ห้ามเปลี่ยนเฉลยเอง** ถ้าสงสัยว่าเฉลยผิด → ดูหัวข้อ 6 (ข้ามข้อนั้น แล้วจดลง `REVIEW_QUEUE.md` ให้ William ตรวจ)
5. **ห้ามเดาข้อเท็จจริงของ AWS** ตรวจจาก official docs (`docs.aws.amazon.com`) ทุกครั้งที่ไม่แน่ใจ และอย่ากุคุณสมบัติ/limit ที่ไม่มีใน docs
6. ไฟล์ใหม่ทุก component ใน UI ต้องมี style ของ **dark theme** ด้วยเสมอ (ดูหัวข้อ 9 — เคยมีบั๊ก glossary ไม่มืด)
7. ตอบ William เป็นภาษาไทย สุภาพ ตรงไปตรงมา ไม่ defensive ถ้าถูกแก้ให้ยอมรับและแก้

---

## 1. โครงสร้างโปรเจกต์

```
aws-sap-exam/
├── CLAUDE.md                ← ไฟล์นี้
├── REVIEW_QUEUE.md          ← รายการที่ต้องให้ William ตรวจ (เฉลยน่าสงสัย / typo ที่แก้แล้ว)
├── SKILL.md                 ← สำเนา skill `aws-exam-answer` (กฎรูปแบบคำตอบ — ต้นฉบับของหัวข้อ 3)
├── exam-banks.md            ← ต้นฉบับโจทย์ 529 ข้อ (ถอดจาก PDF Examice) — แก้ typo ของโจทย์ที่นี่
├── README.md, deploy_to_aws.md
├── back-end/                ← Go API (port 8080) แชท AI ถามต่อ + sync session (อย่าแตะถ้างานไม่เกี่ยว)
└── front-end/
    ├── index.html, app.js, auth.js, styles.css   ← static site (vanilla JS/HTML/CSS ไม่มี framework/bundler)
    ├── data/
    │   ├── study-notes-NNN-NNN.json   ← ★ ไฟล์ที่ต้องแก้ (ข้อละ 1 key, 10 ข้อ/ไฟล์ เช่น 131-140)
    │   ├── questions.json             ← generated (อย่าแก้มือ)
    │   └── study-notes.json           ← generated/เก่า (อย่าแก้, อย่าอ่านเป็น source)
    └── tools/
        ├── parse_exam.py    ← exam-banks.md + study-notes-*.json → data/questions.json
        ├── check_notes.py   ← ตัวตรวจรูปแบบ study note (ใช้ทุกครั้งก่อนบอกว่าเสร็จ)
        └── build_static.py  ← สร้าง dist/ สำหรับ deploy (ลบ dist เดิมทิ้ง)
```

Data flow: `exam-banks.md` ──parse_exam.py──▶ `questions.json` ◀── merge ── `study-notes-NNN-NNN.json`
เว็บอ่านแค่ `questions.json` (ฟิลด์ `study` ของแต่ละข้อ = โน้ตที่เราเขียน)

### คำสั่งที่ใช้บ่อย (รันจาก `front-end/`)

```sh
python3 -m http.server 4173                  # เปิดเว็บ: http://localhost:4173/?q=133
python3 tools/parse_exam.py                  # สร้าง data/questions.json ใหม่ (ต้องรันทุกครั้งหลังแก้ study-notes หรือ exam-banks.md)
python3 tools/bold_english.py 128-130       # ทำตัวหนาคำอังกฤษ (ทำหลังเขียน note format 2)
python3 tools/check_notes.py 133             # ตรวจ 1 ข้อ   (หรือ 131-140 / --all / --progress)
node --check app.js                          # ตรวจ syntax app.js หลังแก้
python3 tools/build_static.py                # สร้าง dist/ (ทำเมื่อ William สั่ง deploy เท่านั้น)
```
เปิดข้อไหนก็ได้ด้วย `?q=<เลขข้อ>` ต้องกด "ตรวจคำตอบ" ก่อนถึงจะเห็นส่วน review ทั้งหมด (กดเลือกตัวเลือกแล้วกดปุ่ม submit)

---

## 2. สถานะงาน (อัปเดตไฟล์นี้ทุกครั้งที่ทำเสร็จเพิ่ม)

- ทั้ง 529 ข้อมี `study` อยู่แล้ว แต่ **เป็นรูปแบบเก่า** (คุณภาพไม่คงที่: แปลโจทย์เพี้ยนจากเครื่องแปล, เหตุผลตัวเลือกผิดสั้นเกินไป, Short Note/glossary ไม่ครบ, บาง glossary **คัดลอกคำอธิบายผิดข้อ** เช่น "serverless … แต่ ALB ยังเป็น resource" ในข้อที่ไม่มี ALB)
- **รูปแบบใหม่ (format 2) ทำเสร็จแล้ว: ข้อ 128, 129, 130, 133** ← ใช้ 133 เป็นต้นแบบ (`front-end/data/study-notes-131-140.json` key `"133"`) ข้อ 128–130 อยู่ใน `study-notes-121-130.json`
- **ช่วง 475–529 (รอบล่าสุด): format 2 เสร็จแล้วทุกข้อยกเว้นที่ข้าม** — ไม่มีข้อที่ข้ามแล้ว: 479 (เฉลย A ตามการตัดสินใจ) และ 487, 514, 520, 527 (เฉลยเดิมตามที่ William ยืนยัน) มี note format 2 ครบ ดูรายละเอียดใน `REVIEW_QUEUE.md` หัวข้อ A1
- **ชุด A (A1–A30 = id 530–559): โจทย์ถูกแทนที่ด้วยชุดจาก exambanks-v2 part-1 (exam-bank-01-10/11-20/21-30)** — เขียน note format 2 ครบ 29 ข้อ ยกเว้น **A12 (id 541)** ที่ข้ามเพราะข้อความตัวเลือกในต้นฉบับผิด (ดู `REVIEW_QUEUE.md` หัวข้อ A3) คำอธิบายภาษาอังกฤษใน `exam-banks.md` ของ Q530–559 เขียนใหม่เป็นภาษาอังกฤษแล้ว ยกเว้น A12 ที่ยังเป็นคำอธิบายภาษาไทยจากไฟล์ต้นฉบับ
- **ชุด B (B1–B75 = id 560–634) และ C (C1–C75 = id 635–709): ทำ note format 2 ครบ 150 ข้อ** — ข้อที่ควรตรวจเฉลยเพิ่มอยู่ใน `REVIEW_QUEUE.md` หัวข้อ A4 ทุก note มี `sourceCaveatTh` เมื่อมี nuance
- ข้อ 483 มี note แล้ว ตัวเลือก A ไม่มีในต้นฉบับ ผู้ใช้ยืนยันให้ใช้ตามที่มี (ดู REVIEW_QUEUE หัวข้อ C)
- ข้อ 526 เฉลยที่ใช้คือ B (ยืนยันแล้วใน ANSWER_OVERRIDES) — note เขียนให้ตรงกับ B
- ข้อที่ทำเป็น format 2 แล้วจะมี `"format": 2` ใน study note → `python3 tools/check_notes.py --progress` แสดงรายการ
- บั๊กที่แก้แล้ว: dark theme ของกล่อง "ศัพท์เฉพาะจากโจทย์และตัวเลือก" (`.source-glossary`) — เพิ่มกฎท้าย `styles.css`
- Diagram แบบหลายชั้น (`study.diagram`) เพิ่มใน `app.js` (`renderLayeredDiagram`) + CSS prefix `.ld-` — ข้อที่ไม่มี `diagram` ใช้ตัว render เดิมจาก `overviewFlow`
- Diagram "รวมทุกข้อ" (combined) **พักไว้** จนกว่า William จะสั่ง

แผนต่อไป: ทำทีละช่วง 10 ข้อ (ตามไฟล์ chunk) รอ William บอกว่าจะเริ่มช่วงไหน อย่าทำทั้งหมดรวดเดียวโดยไม่ได้รับอนุญาต

---

## 3. รูปแบบคำตอบที่ต้องการ (format 2)

ทุกข้อต้องมี 7 ส่วนเรียงตามนี้ (เว็บ render ตามลำดับนี้อยู่แล้วใน `renderReview` ใน app.js):

| # | ส่วนบนเว็บ | ฟิลด์ใน study note | สิ่งที่ต้องเขียน |
|---|---|---|---|
| 1 | แปลโจทย์ | `stemTh` | แปลทั้งโจทย์เป็นไทยธรรมชาติ ไม่ตกเงื่อนไข ไม่ใช่แปลคำต่อคำจนอ่านไม่รู้เรื่อง |
| 2 | แปลตัวเลือก | `optionsTh` `{A:..,B:..}` | แปล **ทุกตัวเลือก** รวมตัวหลอก คงชื่อ AWS ไว้เป็นอังกฤษ |
| 3 | เฉลยและเหตุผล | `answerTh` | บอกตัวเลือกที่ถูก + เหตุผลชี้ขาดโยงกับ **ทุกข้อกำหนดในโจทย์** (latency, RPO/RTO, least overhead, multi-account ฯลฯ) |
| 4 | ทำไมตัวเลือกอื่นไม่เหมาะ | `distractorsTh` `{ตัวอักษร:..}` | ทุกตัวเลือกที่ **ไม่ใช่** เฉลย ต้องมี 1 รายการ อธิบายว่าผิดตรงข้อกำหนดไหน (บริการผิด/ทิศทางผิด/ไม่ป้องกันล่วงหน้า ฯลฯ) |
| 5 | Short Note | `shortNoteTh` (สรุปสั้น) + `sourceGlossaryTh` `[{term, meaning}]` | **inventory ศัพท์ทุกคำ** ในโจทย์และ *ทุกตัวเลือก* (รวมศัพท์ที่มีแต่ในตัวหลอก): บริการ, ฟีเจอร์, protocol, API/action, policy, metric, pattern. นิยามสั้น เข้าใจง่าย ห้ามตัดคำเพื่อให้สั้น |
| 6 | Overview | `overviewTh` + `overviewFlow` และ/หรือ `diagram` | อธิบายดีไซน์ที่ชนะเป็นขั้น ๆ ว่า component คุยกันยังไงและตรงข้อกำหนดอย่างไร + diagram |
| 7 | จำสั้น ๆ | `memoryTipTh` | กฎตัดสินใจ 1 ประโยคสำหรับสอบ |
| – | เอกสารอ้างอิง | `references` `[{label,url}]` | ลิงก์หน้า docs.aws.amazon.com ที่ตรงกับ claim (เว็บกรองเฉพาะ `https://docs.aws.amazon.com/` ข้อห้าม: หน้า search results) |
| – | ธง | `"format": 2` | ใส่ทุกข้อที่ทำใหม่เสร็จ |
| – | หมายเหตุ (ถ้ามี) | `sourceCaveatTh` | ใช้เมื่อเฉลยตามข้อสอบ ต่างจาก docs ปัจจุบัน (exam-vs-current nuance) — อธิบายว่าเฉลยที่ข้อสอบต้องการคืออะไร และอะไรเปลี่ยนไป |

ฟิลด์อื่นที่ยังอยู่ใน schema: `sourceTermsEn` (list ของศัพท์อังกฤษ ใช้เป็นแท็กใน diagram เดิม — ใส่รายการคำหลักที่ปรากฏในโจทย์/ตัวเลือก). ใส่ไว้ทุกข้อเหมือนต้นแบบข้อ 133

ข้อความเป็น plain text ได้ทุกส่วน ยกเว้น **ตัวหนาเฉพาะคำภาษาอังกฤษ** ในสี่ส่วนนี้: แปลตัวเลือก (`optionsTh`), เฉลยและเหตุผล (`answerTh`), ทำไมตัวเลือกอื่นไม่เหมาะ (`distractorsTh`), Short Note (`shortNoteTh`) — เว็บแปลง `**...**` เป็น <strong> ผ่าน fmt() ใน app.js แล้ว (เว็บไม่ได้ render markdown อื่น) ห้ามใส่ `**` ใน glossary/overview/จำสั้น ๆ เอง
การทำตัวหนาอัตโนมัติ: หลังเขียน study note format 2 ให้รัน `python3 tools/bold_english.py <เลขข้อ>` (ตัวเดียวกันนี้ลบ ** เก่าแล้วใส่ใหม่ได้ ปลอดภัยรันซ้ำ) และ `python3 tools/bold_english.py --check` เพื่อดูว่ามีข้อไหนยังไม่ได้ทำ

### หลักการเขียน (จาก SKILL.md)
- หากเฉลยที่ William ให้/ที่อยู่ในชุดข้อสอบ ดูไม่สอดคล้อง docs ปัจจุบัน ให้อธิบายคำตอบที่ข้อสอบต้องการ + บอก nuance ใน `sourceCaveatTh` (แต่ถ้าสงสัยว่า *เฉลยผิดจริง* ให้ใช้กฎหัวข้อ 6)
- ห้ามประดิษฐ์กลไก เช่น IAM group ไม่มี trust policy, security group ไม่มี deny rule, ห้ามพูดถึงบริการที่ไม่ได้อยู่ในตัวเลือกเว้นแต่จำเป็นต่อการอธิบาย
- อธิบายศัพท์ครั้งแรกที่ใช้ ทำความแตกต่างให้เป็นรูปธรรม (ALB vs NLB, backup vs replication, ฯลฯ)
- อย่าอ้างว่า William เลือกตัวเลือกไหน ยกเว้นเขาบอกจริง

---

## 4. Diagram

เว็บมี 2 โหมด (เลือกโดยดูว่ามี `study.diagram` หรือไม่ — ดู `renderArchitectureDiagram` ใน app.js):

### โหมด A: `overviewFlow` (เดิม) — ใช้กับข้อง่าย ๆ ที่เป็นเส้นตรง
`overviewFlow` = list ของข้อความสั้น 3-5 ขั้น เว็บเรียงเป็นกล่องลูกศรอัตโนมัติ (heuristic) ผลมักแบน — **อย่าใช้เป็นหลักในรูปแบบใหม่** ยกเว้นข้อที่เป็น flow ตรง ๆ จริง ๆ (ยังต้องใส่เป็น fallback)

### โหมด B: `diagram` (ใหม่ — แนะนำสำหรับข้อ architecture ทุกข้อ) → "แบบหลายชั้น (layered)"
โครงสร้าง JSON (ดูตัวอย่างจริงที่ key `"133"`):

```json
"diagram": {
  "layers": [
    {
      "label": "ชั้นที่ 1 · …",
      "tone": "source",              // source (น้ำเงิน) | compute (ม่วง) | storage (เขียว)
      "groups": [
        {
          "label": "Region ต้นทาง (เดิม)",   // ขอบเขต เช่น Region / Account / VPC / AZ
          "tag": "มีอยู่แล้ว",                 // ป้ายเล็กมุมขวา (ไม่บังคับ)
          "status": "existing",               // existing = กรอบน้ำเงิน | new = กรอบเขียว (ส่วนที่ต้องสร้าง/แก้ตามเฉลย)
          "nodes": [
            {"title": "SNS topic", "detail": "…"},
            {"title": "SQS queue", "via": "ข้อความที่ลูกศรจากโหนดก่อนหน้านำพา", "detail": "…"}
          ]
        }
      ]
    }
  ],
  "links": ["ป้ายลูกศรจากชั้น 1 → ชั้น 2", "ป้ายลูกศรจากชั้น 2 → ชั้น 3"],   // ความยาว = จำนวนชั้น − 1
  "footnote": "ภาพนี้เป็น conceptual … กรอบน้ำเงิน = มีอยู่แล้ว, กรอบเขียว = สร้างเพิ่มตามเฉลย"
}
```
กฎ:
- ป้ายทุกอย่างเป็น **ภาษาไทย** (คงชื่อ AWS เป็นอังกฤษ)
- 2-4 ชั้น: ชั้น = ระดับ/หน้าที่ (เช่น ผู้ใช้/entry → ประมวลผล → เก็บข้อมูล, หรือ Organization → OU → Account); กลุ่มใน 1 ชั้นแสดงเคียงกัน (เช่น หลาย Region/หลาย Account)
- ทุกลูกศร (`via` และ `links`) ต้อง **ระบุว่าส่งอะไร** (requests, logs, replication, identity validation, route decision) และแยกเส้นทางควบคุม (control plane) vs เส้นทางข้อมูล (data plane) ถ้าเกี่ยว
- ใส่ขอบเขต (Account / Region / VPC / AZ) ผ่าน `groups[].label`
- เป็น **conceptual** ห้ามประดิษฐ์ชื่อ resource/port/config ที่โจทย์ไม่ได้ให้ — บอกใน `footnote`
- ใช้ `status: "new"` ทำให้เห็นว่าส่วนไหน "คือคำตอบที่ต้องทำ" และ `existing` คือของเดิม
- diagram เฉพาะ **ข้อนั้น** เท่านั้น (ไม่รวมข้อ)
- จำนวนกลุ่มใน 1 ชั้นอย่างมาก 4 (มือถือจะเรียงลงเป็นคอลัมน์เดียวอัตโนมัติ)
- ข้อที่ไม่ใช่ architecture (เช่น เปรียบเทียบ policy) ยังใช้ layers ได้ โดยให้ชั้น = ระดับของลำดับชั้น (Root → OU → Account → Role/Policy)

---

## 5. ขั้นตอนทำทีละข้อ (checklist — ทำตามลำดับ)

1. เปิดข้อใน `exam-banks.md` (ค้น `### Question N`) และดู `front-end/data/questions.json` ของข้อนั้น (`stem`, `options`, `answers`)
2. **ตรวจโจทย์ภาษาอังกฤษว่ามี typo/OCR หรือไม่** (หัวข้อ 7) แก้ที่ `exam-banks.md` ถ้าเจอ
3. อ่านเฉลย `answers` (เฉลยที่ใช้จริง = Suggested answer ใน exam-banks.md ยกเว้น `ANSWER_OVERRIDES` ใน `tools/parse_exam.py`) แล้ว **ประเมินว่าถูกไหม** ด้วยความรู้ + docs
   - ถ้าสงสัยว่าผิด → **หยุดข้อนี้ ข้ามไปข้อถัดไป** และบันทึกใน `REVIEW_QUEUE.md` (หัวข้อ 6)
4. ค้น/อ่าน official AWS docs ที่เกี่ยวข้อง (WebSearch/WebFetch) ยืนยันข้อเท็จจริงสำคัญ (limit, ทิศทาง, ข้อจำกัดข้าม Region/Account, ชื่อ feature)
5. ทำ inventory ศัพท์: ไล่ทุกบรรทัดของโจทย์ + ทุกตัวเลือก ดึงศัพท์เทคนิคทั้งหมด → เขียน `sourceGlossaryTh` (ห้ามใช้ glossary เก่าซ้ำโดยไม่อ่าน — ของเก่ามีคัดลอกผิดข้อ)
6. เขียน study note ทุกฟิลด์ในหัวข้อ 3 รวม `diagram` และ `"format": 2` (ยังไม่ต้องใส่ ** เอง) แล้วแก้ใน `front-end/data/study-notes-NNN-NNN.json` (key = เลขข้อเป็น string) — ใช้ Python โหลด/แก้/เขียนกลับ `json.dumps(..., ensure_ascii=False, indent=2)` ไฟล์เหล่านี้ round-trip ได้ตรงตัว diff จะเล็ก
6b. รัน `python3 tools/bold_english.py <เลขข้อ>` เพื่อทำตัวหนาคำภาษาอังกฤษในสี่ส่วนที่กำหนด
7. รัน `python3 tools/parse_exam.py` แล้ว `python3 tools/check_notes.py <เลขข้อ>` ต้องผ่านทุกข้อ
8. เปิดดูหน้าเว็บ `?q=<เลข>` ทั้ง **ธีมสว่างและธีมมืด** และหน้าจอแคบ (มือถือ ~390px) ว่า diagram/glossary อ่านได้ ไม่ล้นจอ ไม่มีข้อความตกขอบ
9. ทำครบ 10 ข้อของไฟล์ (หรือช่วงที่ William สั่ง) → สรุปให้ William: ข้อที่ทำแล้ว, ข้อที่ข้าม (เฉลยน่าสงสัย), typo ที่แก้, สิ่งที่ยังไม่ได้ตรวจ → **อัปเดตหัวข้อ 2 ในไฟล์นี้ และ `REVIEW_QUEUE.md`**

---

## 6. นโยบายเฉลยน่าสงสัย (สำคัญ)

William สั่งว่า: **ข้อไหนที่ดูแล้วเฉลยอาจผิด ให้ยังไม่แก้ ข้ามไปทำข้ออื่น แล้วเก็บรายการไว้บอกเขาให้ตรวจก่อน**

ทำดังนี้:
- ไม่แก้ `ANSWER_OVERRIDES`, ไม่แก้ exam-banks.md ส่วนเฉลย, ไม่เขียน study note format 2 ของข้อนั้น (ปล่อยข้อความเดิมไว้)
- เพิ่มแถวใน `REVIEW_QUEUE.md` หัวข้อ A: เลขข้อ, เฉลยปัจจุบัน, เฉลยที่คิดว่าน่าจะถูก, **เหตุผลสั้น ๆ ที่ผิดสังเกต + ลิงก์ docs** (William จะเช็คเองแล้วบอกกลับ)
- ถ้า William ยืนยันให้เปลี่ยน → เพิ่มใน `ANSWER_OVERRIDES` ของ `tools/parse_exam.py` (รูปแบบ `{135: ["C"]}`) แล้วทำข้อนั้นเป็น format 2
- เฉลยที่ William เคยแก้แล้ว (อยู่ใน `ANSWER_OVERRIDES`): ข้อ 135→C, 361→B, 414→C, 479→A (เดิม C ตัดสินใจเปลี่ยนแล้ว), 526→B — ถือว่าถูกต้องแล้ว
- ตัวอย่างสิ่งที่ "ผิดสังเกต": เฉลยขัดกับ docs ปัจจุบันชัดเจน, ตัวเลือกที่เฉลยใช้บริการไม่ตรงข้อกำหนด, จำนวนที่ต้องเลือก (selectCount) ไม่ตรงกับจำนวน answers, ตัวเลือกที่ดีกว่าอย่างเห็นได้ชัด
- ถ้าเฉลยแค่ "ต่างจาก docs ปัจจุบันเล็กน้อยแต่เป็นคำตอบที่ข้อสอบต้องการ" → ไม่ต้องข้าม ทำ format 2 ตามเฉลย และบอก nuance ใน `sourceCaveatTh`

---

## 7. นโยบายแก้โจทย์ที่เขียนผิด (typo / OCR)

โจทย์ใน `exam-banks.md` ถอดจาก PDF จึงมีตัวสะกดผิดและคำติดกัน ตัวอย่างที่ William ยกมา: `RSD -> ROS`, `ALB. Deploy => ALDeploy`
ตัวอย่างจริงที่พบแล้ว: ข้อ 192 ตัวเลือก B และข้อ 345 มี `ALDeploy the` (ควรเป็น `ALB. Deploy the` — ประโยคจบ "...referenced by the ALB." แล้วขึ้นประโยคใหม่ "Deploy the...")

กฎ:
1. **แก้ที่ `exam-banks.md`** (ไฟล์ต้นฉบับ — git เก็บประวัติเดิมไว้ให้อยู่แล้ว) แล้วรัน `parse_exam.py` เพื่อให้ `stem`/`options` บนเว็บถูกต้อง ห้ามแก้ `questions.json` ตรง ๆ
2. แก้ **เฉพาะเมื่อมั่นใจจากบริบท** ว่าคำที่ถูกคืออะไร (เช่น ชื่อบริการ AWS ที่สะกดผิด, คำถูกยุบรวม, ตัวย่อผิด เช่น RDS เขียนเป็น RSD) ห้ามเปลี่ยนความหมายหรือเปลี่ยนตัวเลข/เงื่อนไขของโจทย์
3. แก้ให้ตรงที่ผิดเท่านั้น (minimal edit) ห้ามเรียบเรียงโจทย์ใหม่หรือจัดย่อหน้าใหม่ทั้งข้อ
4. ถ้าไม่มั่นใจว่าเดิมคืออะไร → อย่าแก้ จดลง `REVIEW_QUEUE.md` หัวข้อ C ให้ William ตัดสิน
5. แก้ทุกจุดในข้อนั้นที่เป็นอาการเดียวกัน และตรวจให้แน่ใจว่าคำแปลไทย (`stemTh`, `optionsTh`) ใช้คำที่ถูกต้อง (ไม่แปลตาม typo)
6. บันทึกทุกการแก้ใน `REVIEW_QUEUE.md` หัวข้อ B: เลขข้อ | เดิม | แก้เป็น | เหตุผล
7. ข้อที่เป็น "เฉลยน่าสงสัย" (หัวข้อ 6) ก็ยังแก้ typo ของโจทย์ได้ถ้ามั่นใจ แต่ไม่แตะเฉลย
8. ขณะทำแต่ละข้อ ให้สแกนหา pattern ทั่วไปด้วย เช่น `grep -n "AL[A-Z][a-z]" exam-banks.md`, ตัวพิมพ์เล็กใหญ่ผิดของชื่อบริการ, คำภาษาอังกฤษติดกันโดยไม่มีเว้นวรรค (เจอที่ไหนจดไว้ที่ `REVIEW_QUEUE.md`)

หมายเหตุ: `grep RSD exam-banks.md` ยังไม่พบ — อาจอยู่ใน study note ภาษาไทยหรือข้อความอื่น; ถ้าเจอที่ไหนให้แก้ตามกฎข้างบน

---

## 8. ตรวจก่อนบอกว่าเสร็จ (Verification)

```sh
cd front-end
python3 -c "import json,glob;[json.load(open(f)) for f in glob.glob('data/study-notes-[0-9]*.json')];print('json ok')"
python3 tools/parse_exam.py
python3 tools/check_notes.py <ข้อหรือช่วง>      # ต้องไม่มี ERROR
node --check app.js
git diff --stat                                  # ต้องมีแค่ไฟล์ที่ตั้งใจแก้
```
ถ้าแก้ UI (app.js/styles.css) ให้เปิดเว็บดูจริง (ธีมสว่าง/มืด/มือถือ) เพราะ `check_notes.py` ตรวจแค่ข้อมูล ไม่ตรวจหน้าตา
ถ้าเปิดเว็บเองไม่ได้ ให้บอก William ตรง ๆ ว่ายังไม่ได้ตรวจหน้าตา อย่าบอกว่า "ตรวจแล้ว"

---

## 9. สไตล์ / บั๊กที่เคยเจอ

- `styles.css`: ธีมสว่างเป็นค่าเริ่มต้น ธีมมืดใช้ selector `[data-theme="dark"] …` ตอนท้ายไฟล์ ทุก component ใหม่ต้องเพิ่มกฎของธีมมืดคู่กัน (บั๊กเดิม: `.source-glossary` ไม่มีกฎธีมมืด จึงเป็นกล่องขาวบนพื้นมืด — แก้แล้ว)
- ระวัง specificity: `.review-section p` / `[data-theme="dark"] .review-section p` กำหนดสี/ขนาด `<p>` ทุกตัวในส่วน review — ถ้าเพิ่ม `<p>` ใน diagram ให้เขียน selector ที่เจาะจงกว่า (ตัวอย่าง `.ld-footnote`)
- Diagram อยู่ใน `.architecture-diagram` พื้นเข้มเสมอทั้งสองธีม
- มือถือ: breakpoint 620px/760px; ห้ามให้มี horizontal scroll
- ฟอนต์ DM Sans / IBM Plex Sans Thai โหลดจากภายนอก (ในสภาพแวดล้อมที่ไม่มีเน็ตจะตกไป fallback ซึ่งปกติ)

---

## 10. อ้างอิงอื่น

- Deploy: `deploy_to_aws.md`, `back-end/template.yaml` (SAM/CloudFormation, ap-southeast-7; S3 + CloudFront; `/api/*` → HTTP API; Cognito JWT; DynamoDB sync) — **ห้าม deploy เองถ้าไม่ได้สั่ง**
- เว็บ production (ของ William เอง): https://d8mgftt04xvfe.cloudfront.net
- ต้นแบบคำตอบ: ข้อ 133 (SNS cross-Region fan-out ไป SQS+Lambda, เฉลย A,C) และข้อ 133 ใช้ `diagram` 3 ชั้น (publish → ประมวลผลรายภูมิภาค → เก็บผลลัพธ์)
- ตัวอย่างข้อมูลอ้างอิง AWS ที่ตรวจแล้วในข้อ 133: SNS รองรับ cross-Region delivery ไป SQS และ Lambda; ต้องรันคำสั่ง subscribe ใน Region ของ topic; Region แบบ opt-in ต้องใช้ service principal เฉพาะ Region; Lambda กับ SQS ที่เป็น event source ต้องอยู่ Region เดียวกัน
