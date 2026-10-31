# Handoff: AWS SAP-C02 study notes (Q1–474) → Claude Code

ไฟล์นี้สรุปสถานะงานจาก session บน claude.ai เพื่อให้ Claude Code ทำงานต่อบน Mac ได้ทันที
(ไฟล์นี้อยู่ใน `handoff/` และไม่ได้ commit — ลบได้เมื่อไม่ต้องใช้แล้ว)

## เป้าหมายที่ค้างอยู่
1. ทำ format-2 study notes ให้ครบ Q1–474 (ข้ามข้อที่เฉลยน่าสงสัย ให้ log ใน `REVIEW_QUEUE.md`)
2. แก้ typo ใน `exam-banks.md` และ log เป็น B-section
3. Deploy frontend ขึ้น AWS profile `imagicgang` (ดู `deploy_to_aws.md`)

## สถานะปัจจุบัน
- Format-2 notes Q1–474: **450 ข้อ** (ข้ามไว้ 24 ข้อ — ดูด้านล่าง)
- Commit ล่าสุด `75f4252` — เพิ่มศัพท์จากตัวเลือกทุกคำลง `sourceGlossaryTh` (Thai meaning), `sourceTermsEn`, และ bullet ใน `shortNoteTh`
- `check_notes.py 1-474`: ผ่าน 450/450
- `bold_english.py --check`: ไม่มีข้อที่ขาดตัวหนา
- Deploy: **ยังไม่ได้ทำ** (ดูหัวข้อ Deploy)

## Commit สำคัญ (ล่าสุดก่อน)
- `75f4252` Add every technical term from options to shortNote and glossary (Q1-474)
- `aed19b0` Restore Q475-478 notes; flag Q479 in A2/D
- `3b0fe01` / `d52d69e` / `3c49aa7` / `e55aab7` — notes Q465–478 และ diagram fixes Q456–459

## ข้อที่ค้างต้องรีวิว
- **ข้ามไว้ 24 ข้อ** (ยังไม่มี format-2 note; รอตรวจเฉลย): 20, 44, 83, 90, 185, 196, 198, 200, 253, 296, 298, 317, 327, 333, 364, 376, 396, 401, 430, 441, 444, 448, 451, 453
- **Q255 และ Q265** อยู่ใน A2 ว่าข้าม แต่มีโน้ต format 2 อยู่แล้ว — ความไม่ตรงกันยังไม่ได้แก้
- **Q483** ต้นฉบับไม่มีตัวเลือก A (ใช้ B, C, D) — ผู้ใช้อนุมัติให้ใช้ตามนั้น (log แล้ว)
- **Q479** มีโน้ต format 2 เดิมอยู่ ไม่ได้แทนที่ (flag ใน A2/D แล้ว)
- ความหมายภาษาไทยของ glossary ใน `handoff/glossary-tools/gd*.py` เขียนโดย AI ยังไม่ได้ตรวจทาน — ควรสุ่มดูสัก 20–30 รายการ

## กฎรูปแบบโน้ต (format 2)
- ฟิลด์: `stemTh`, `optionsTh`, `answerTh`, `distractorsTh` (key = ตัวที่ผิด), `shortNoteTh`, `overviewTh`, `overviewFlow`, `diagram`, `memoryTipTh`, `references` (docs.aws.amazon.com เท่านั้น), `sourceTermsEn` (ต้องมีอยู่ในโจทย์/ตัวเลือกจริง), `sourceGlossaryTh` (`{term, meaning}`), `sourceCaveatTh` (ถ้ามี)
- Diagram: ถ้ามี N layers ต้องมี `links` จำนวน N−1
- `format` ต้องเป็น `2` และ key ของ `study-notes-*.json` คือเลขข้อเป็นสตริง
- `shortNoteTh` รูปแบบ: หัวข้อ `สรุปศัพท์ ...` + bullet `• **ศัพท์** คำอธิบาย` + บรรทัด `• ตัวหลอก: ...`

## Pipeline (รันจาก `front-end/`)
```sh
python3 tools/bold_english.py A-B && python3 tools/parse_exam.py && python3 tools/check_notes.py A-B
python3 tools/bold_english.py --check
```
- `parse_exam.py` สร้าง `data/questions.json` จาก `data/study-notes-*.json` — อย่าแก้ questions.json ตรงๆ
- ข้อมูล exam อยู่ที่ `exam-banks.md` (ถ้าแก้ typo ให้ log ใน `REVIEW_QUEUE.md` เป็น B-section)

## เครื่องมือ enrichment ศัพท์ (`handoff/glossary-tools/`)
- `gd1.py`, `gd2.py`, `gd3.py` — พจนานุกรม (term, aliases, ความหมายไทยยาว, คำอธิบายสั้น)
- `engine.py` — ตัวจับศัพท์และ logic เพิ่ม glossary/shortNote (ค่า `IGNORE` = alias ที่กำกวม)
- `engine2.py` — เวอร์ชันเร็ว; `python3 engine2.py report 1 474` = ดูศัพท์ใน option ที่ยังไม่มีใน dictionary; `python3 engine2.py apply A B` = เพิ่มศัพท์ลงโน้ต format 2 ในช่วง A–B
- ใช้ได้กับโน้ตใหม่ทันที: เพิ่มข้อ → รัน `apply` เฉพาะช่วงนั้น → รัน validation chain
- `apply` เช็กศัพท์ที่มีอยู่แล้วก่อนเพิ่ม จึงรันซ้ำได้โดยไม่ซ้ำ แต่ถ้าอยากเริ่มใหม่ให้ restore `front-end/data/` จาก commit ก่อนแล้วค่อย apply

## Deploy
- Stack: CloudFront `E1F9QAF5ZWW6W8` (https://d8mgftt04xvfe.cloudfront.net/), S3 `aws-sap-wntp-v1`, API Gateway `pvfjguwaag`, Lambda `aws-sap-wntp-v1-session`, DynamoDB `aws-sap-wntp-v1-sessions`, Cognito `ap-southeast-7_ryZClB53o`, region `ap-southeast-7`, profile `imagicgang`, account คาดหวัง `301431061500`
- การเปลี่ยนรอบนี้เป็น frontend/data อย่างเดียว → ไม่ต้องแก้ Lambda หรือ CloudFormation
```sh
cd /Users/thanapon/Documents/Working/personal/aws-sap-exam
COGNITO_DOMAIN=https://sap-c02-study-301431061500.auth.ap-southeast-7.amazoncognito.com \
COGNITO_CLIENT_ID=5nt6b6mu4k31460emrq40js53i \
python3 front-end/tools/build_static.py
aws sts get-caller-identity --profile imagicgang     # ต้องได้ account 301431061500
aws s3 sync front-end/dist/ s3://aws-sap-wntp-v1/ --delete --exclude "deploy/*" --profile imagicgang --region ap-southeast-7
aws cloudfront create-invalidation --distribution-id E1F9QAF5ZWW6W8 --paths '/*' --profile imagicgang
```
- หลัง deploy ตรวจที่ `https://d8mgftt04xvfe.cloudfront.net/?q=474`
- Session เดิม (cloud) ถูก block การเข้า AWS ที่ egress proxy — ต้องรันบน Mac

## กฎที่ผู้ใช้ตั้งไว้
- ข้อที่เฉลยน่าสงสัย: ข้าม แล้ว log ใน `REVIEW_QUEUE.md` (A2 table และ D bullets) ไม่แก้เอง
- Typo: แก้ใน `exam-banks.md` แล้ว log เป็น B-section
- ไฟล์ untracked `AGENTS.md`, `SKILL.md`, `deploy_to_aws.md` — ห้าม add เข้า commit
- Commit ต้องใส่ trailers: `Co-Authored-By: Claude Haiku 5.5 <noreply@anthropic.com>` และ `Claude-Session: https://claude.ai/code/session_01DrPxcgQKnUJZLNxwbjjP36`
- ผู้ใช้เขียนภาษาไทยในการสื่อสาร; ตอบเป็นภาษาไทย

## สิ่งที่ไม่ได้ย้ายมา
- ประวัติแชททั้งหมดอยู่ในระบบ cloud ไม่ได้อยู่บน Mac — ไฟล์นี้คือสรุปที่ตั้งใจให้ใช้แทน
