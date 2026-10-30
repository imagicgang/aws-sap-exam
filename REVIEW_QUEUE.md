# REVIEW_QUEUE — รายการที่ต้องให้ William ตรวจ

(ดูกติกาใน CLAUDE.md หัวข้อ 6 และ 7 — อัปเดตไฟล์นี้ทุกครั้งที่เจอรายการใหม่)

## A. เฉลยที่น่าจะผิด — ยังไม่แก้ รอ William ตรวจ

ข้อเหล่านี้ยังไม่ได้เปลี่ยน `ANSWER_OVERRIDES` (479 ตัดสินใจแล้ว ดูหัวข้อ A1) ข้อ 487, 514, 520, 527 มีร่าง note ที่โครงสร้างเหมือน format 2 แต่ไม่มี flag `"format": 2` อยู่ใน commit `36d51a3` ทั้งที่เฉลยยังน่าสงสัย (progress จึงไม่นับเป็นเสร็จ) — คงไว้ตามคำสั่ง "ที่เหลือเหมือนเดิม" รอ William ตัดสินว่าจะเก็บหรือลบ

| ข้อ | เฉลยปัจจุบัน | น่าจะถูก | เหตุผลที่สงสัย + ลิงก์ docs | สถานะ |
|---:|:---:|:---:|---|---|
| 487 | A | ยังไม่แน่ใจ (ลองดู B หรือ D) | โจทย์ระบุว่าบริษัท **เริ่ม Migration Evaluator assessment แล้ว** จึงควรใช้ Migration Evaluator Collector แต่เฉลย A ให้ใช้ Application Discovery Agent และดาวน์โหลด Quick Insights จาก **Migration Hub** ซึ่งไม่ตรงกับข้อ 528 ที่ระบุว่า Quick Insights มาจาก Migration Evaluator https://docs.aws.amazon.com/migrationhub/latest/ug/migration-evaluator.html | รอตรวจ |
| 514 | A, E | ยังไม่แน่ใจ | ตัวเลือก E ให้ใช้ **PrivateLink และ Direct Connect** เชื่อมกับ **S3 Multi-Region Access Point** ซึ่งต้องตรวจว่า MRAP รองรับการเข้าถึงผ่าน PrivateLink หรือไม่ (ผมยังไม่ได้ยืนยันจาก docs) https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPointPermissions.html | รอตรวจ |
| 520 | A, B, D | ยังไม่แน่ใจ (D น่าสงสัย) | เฉลย D ให้เปิดการสแกนใน **Monitor settings** ของ Lambda ซึ่งยังไม่ได้ยืนยัน และตัวเลือก E ใช้ค่า tag `LambdaCodeScanning` ซึ่งอาจไม่ตรงกับ tag ที่ Inspector ใช้ยกเว้นการสแกน ควรตรวจ docs ว่า Inspector code scanning ควบคุมด้วย tag ใด https://docs.aws.amazon.com/inspector/latest/user/scanning-lambda.html | รอตรวจ |
| 527 | A, E | ยังไม่แน่ใจ | เฉลย E ใช้ condition `s3:DataAccessPointArn` ใน **bucket policy** ซึ่งต้องตรวจว่าเงื่อนไขนี้ใช้ใน bucket policy ได้จริงและเหมาะกับข้ามบัญชี ตัวเลือก B ระบุ access point ใน account ของ data scientists ซึ่งไม่ตรงกับ bucket ที่อยู่คนละ account https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-policies.html | รอตรวจ |

### A1. ตัดสินใจแล้ว (ไม่อยู่ในรายการรอตรวจ)

- **479**: William ตัดสินใจให้ใช้เฉลย **A** (เฉลยเดิมในไฟล์คือ C) → เพิ่ม `479: ["A"]` ใน `ANSWER_OVERRIDES` แล้ว และเขียน study note format 2 ตามเฉลย A แล้ว ข้อสังเกตที่ยังค้างคือ C ให้ CloudFront Functions อ่าน JWT ที่เข้ารหัส ซึ่งยังไม่ได้ยืนยันจาก docs (ดู `sourceCaveatTh` ในโน้ต)

## B. Typo ในโจทย์ที่แก้แล้ว (แก้ใน exam-banks.md)

### B1. รอบ 475–529 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 485 | `Lambda function. and stored` | `Lambda function, and stored` |
| 486 | ตัวเลือก D `Region Associate` | `Region. Associate` |
| 487 | ตัวเลือก B `QuickSight When` | `QuickSight. When` |
| 488 | ตัวเลือก D `Gateway AP! Configure` | `Gateway API. Configure` |
| 491 | ตัวเลือก C `SnapStar` | `SnapStart` (พบ `SnapStar` รวม 6 จุดในไฟล์ แก้ทั้งหมด) |
| 492 | ตัวเลือก D `Verity` | `Verify` |
| 493 | ตัวเลือก A, B `tum features` | `turn features` |
| 493 | ตัวเลือก C `fail Use AWS` | `fail. Use AWS` |
| 498 | โจทย์ `Accompany runs` | `Company runs` |
| 499 | ตัวเลือก C `configuration o expire` | `configuration to expire` |
| 499 | ตัวเลือก E `Standard- IA` | `Standard-IA` |
| 500 | โจทย์ `web application The Lambda` | `web application. The Lambda` |
| 503 | โจทย์ `combination of stops` | `combination of steps` |
| 503 | ตัวเลือก C `C2 instances` | `EC2 instances` |
| 503 | ตัวเลือก E `Snowcons SSD` | `Snowcone SSD` |
| 505 | ตัวเลือก A `AUS Lambda` | `AWS Lambda` |
| 505 | ตัวเลือก B `IoT devices. process` | `IoT devices. Process` |
| 507 | ตัวเลือก A `DynramoDB` | `DynamoDB` |
| 507 | ตัวเลือก C `$3 object` | `S3 object` |
| 510 | โจทย์ `Group for the data scientists` | `A group for the data scientists` |
| 512 | โจทย์ `30-T8 repository` | `30-TB repository` |
| 515 | ตัวเลือก `VM ImporvExport` | `VM Import/Export` |
| 515 | โจทย์ `fled` | `filed` |
| 515 | ตัวเลือกที่สองที่มีป้าย `C.` ซ้ำ | `E.` (ทำให้ตัวเลือกเรียง A–E ครบ) |
| 516 | ตัวเลือก A, C `CloudTraii` / `CloudTral` | `CloudTrail` |
| 520 | ตัวเลือก F `the 3 bucket` | `the S3 bucket` |
| 526 | โจทย์ `Accompany is building` | `Company is building` |
| 526 | ตัวเลือก D `AWS loT Core` | `AWS IoT Core` |
| 526 | ตัวเลือก C `AWS Lambda,` | `AWS Lambda` |

### B2. รอบก่อนหน้า (ยังคงอยู่)

| ข้อ | เดิม | แก้เป็น | หมายเหตุ |
|---:|---|---|---|
| 483 | `Amazon ROS` (ตัวเลือก B และอีกหนึ่งจุด) | `Amazon RDS` | ตามกติกา RSD/ROS |
| 483 | `Muit-AZ` (ตัวเลือก C) | `Multi-AZ` | |
| หลายข้อ | คำติดกัน `AWSAmazon`, `NLCreate` ฯลฯ | ดูตารางด้านล่าง | |
| หลายข้อ | ประโยคติดกัน เช่น `.Which`, `.What`, `.How`, `.The` (~18 จุด) และ `What/Which/How` ติดกัน 2 จุด | เว้นวรรค/เพิ่มจุดให้ถูก | |

## B3. ตารางแก้ typo รอบแรก (ก่อน 475–529)

### แก้แล้ว (แก้ใน exam-banks.md แล้ว และรัน parse_exam แล้ว — รายการเหล่านี้ให้ตรวจคร่าว ๆ ด้วยครับ)

| ข้อ | เดิม | แก้เป็น |
|---|---|---|
| 24 | `NLCreate` | `NLB. Create` |
| 50 | `ALDisable` | `ALB. Disable` |
| 52, 342, 467 | `ALCreate` | `ALB. Create` |
| 69 | `ALSet`, `ALEnable`, `VPPlace` | `ALB. Set`, `ALB. Enable`, `VPC. Place` |
| 73 | `NLConnect` | `NLB. Connect` |
| 155 | `ALMigrate` | `ALB. Migrate` |
| 161 | `ALAdd` | `ALB. Add` |
| 167 | `ALProvide` | `ALB. Provide` |
| 192, 345 | `ALDeploy` | `ALB. Deploy` |
| 192 | `AWSAmazon EC2` | `Amazon EC2` |
| 218 | `VPDeploy` | `VPC. Deploy` |
| 232 | `VPUse` | `VPC. Use` |
| 243, 278, 349 | `VPConfigure` | `VPC. Configure` |
| 249 | `ALStore` | `ALB. Store` |
| 264 | `NLTurn`, `NLIn` | `NLB. Turn`, `NLB. In` |
| 268 | `ALAttach` | `ALB. Attach` |
| 304 | `VPActivate` | `VPC. Activate` |
| 319 | `VPEnsure` | `VPC. Ensure` |
| 371 | `ALSpecify` | `ALB. Specify` |
| 398 | `VPOrder` | `VPC. Order` |
| 411 | `MFConfigure` | `MFA. Configure` |
| 427 | `ALMove` | `ALB. Move` |
| 431 | `VPAccept` | `VPC. Accept` |
| 440 | `VPAssociate` | `VPC. Associate` |
| 462 | `ALIn` | `ALB. In` |

หมายเหตุ: ทั้งหมดเป็นรูปแบบเดียวกับตัวอย่างที่คุณให้ (`ALB. Deploy` → `ALDeploy`) จึงแก้เฉพาะคำที่มีตัวอักษรย่อ (ALB/VPC/NLB/MFA) นำหน้าแล้วติดคำกริยา
ยังไม่ได้ตรวจการแปลไทย (`stemTh`/`optionsTh`) ของข้อเหล่านี้ที่แก้ไว้ก่อนแล้ว จะตรวจตอนทำข้อนั้น

### ตัวอย่างที่แก้เฉพาะคำ 'AWSAmazon' → 'Amazon' (ข้อ 192) ก็รวมอยู่ในตารางแล้ว


## C. Typo ที่เจอแล้ว แต่ยังไม่แก้ / ไม่มั่นใจ

| ข้อ | ตำแหน่ง | ข้อความเดิม | น่าจะเป็น | หมายเหตุ |
|---:|---|---|---|---|
| 483 | ตัวเลือก A | ไม่มีในต้นฉบับที่ถอดจาก PDF | ต้องดูจาก PDF ต้นฉบับ | โน้ตของข้อ 483 เขียนให้ระบุว่าตัวเลือก A ไม่ได้ถอดมา ให้ตรวจก่อนใช้ |
| ? | – | `RSD` (William ยกเป็นตัวอย่าง `RSD -> ROS`) | – | `grep RSD exam-banks.md` ไม่พบ — ถ้าเจอที่ใดให้ถาม/แก้ตามบริบท |
| 192 | ตัวเลือก B | `referenced by the ALDeploy the` | `referenced by the ALB. Deploy the` | แก้แล้วตามตาราง B |
| 345 | ประโยคสุดท้ายของโจทย์ | `served by the ALDeploy the same solution` | `served by the ALB. Deploy the same solution` | แก้แล้วตามตาราง B |

## D. ข้อที่ถูกข้ามเพราะรอตรวจเฉลย

ข้อเหล่านี้เฉลยยังน่าสงสัยและยังไม่แก้เฉลย แต่ยังมีร่าง note ที่ไม่มี flag format 2 จากรอบก่อน (ขัดกับกติกาหัวข้อ 6 — รอ William ตัดสิน) — รายละเอียดดูที่หัวข้อ A
- 487, 514, 520, 527

ข้อที่มี note แล้วแต่มี caveat ให้ตรวจเพิ่ม (ไม่ได้ข้าม): 483 (ตัวเลือก A หาย), 492, 524 (ความสามารถ Trusted Advisor ส่งผลรายอินสแตนซ์ไป EventBridge), 512 (การให้ Rekognition ดึงไฟล์ผ่าน file gateway)
