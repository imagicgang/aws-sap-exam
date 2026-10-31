# REVIEW_QUEUE — รายการที่ต้องให้ William ตรวจ

(ดูกติกาใน CLAUDE.md หัวข้อ 6 และ 7 — อัปเดตไฟล์นี้ทุกครั้งที่เจอรายการใหม่)

## A. เฉลยที่น่าจะผิด — ไม่มีรายการรอตรวจแล้ว

ทั้งสี่ข้อด้านล่างตัดสินใจแล้ว (ดูหัวข้อ A1) และ 479 เปลี่ยนเป็น A ใน `ANSWER_OVERRIDES` แล้ว


### A1. ตัดสินใจแล้ว (ไม่อยู่ในรายการรอตรวจ)

- **487, 514, 520, 527**: William ยืนยันให้ใช้เฉลยเดิม (487 A, 514 A, E, 520 A, B, D, 527 A, E) และร่าง note เดิมถูกแทนด้วย format 2 ครบแล้ว ข้อสังเกตบางจุดที่ยังไม่ได้ตรวจกับ docs ระบุไว้ใน `sourceCaveatTh` ของแต่ละข้อ
- **479**: William ตัดสินใจให้ใช้เฉลย **A** (เฉลยเดิมในไฟล์คือ C) → เพิ่ม `479: ["A"]` ใน `ANSWER_OVERRIDES` แล้ว และเขียน study note format 2 ตามเฉลย A แล้ว ข้อสังเกตที่ยังค้างคือ C ให้ CloudFront Functions อ่าน JWT ที่เข้ารหัส ซึ่งยังไม่ได้ยืนยันจาก docs (ดู `sourceCaveatTh` ในโน้ต)

## A2. เฉลยน่าสงสัยในช่วง 1–474 (ข้ามไว้ รอ William ตรวจ)

| ข้อ | เฉลยปัจจุบัน | น่าจะถูก | เหตุผลที่สงสัย + ลิงก์ docs | สถานะ |
|---:|:---:|:---:|---|---|
| 20 | A | D (น่าจะถูกกว่า) | โจทย์ถามต้นทุนต่ำสุดและไม่สนใจ retrieval แต่ S3 One Zone-IA มีราคาต่อ GB สูงกว่า S3 Glacier Deep Archive ทั้งตัวเลือก A และ D ใช้ "website hosting" ร่วมกับ "interface endpoint" ซึ่งต้องตรวจว่า website endpoint รองรับ interface endpoint หรือไม่ https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteEndpoints.html และราคาใน https://aws.amazon.com/s3/storage-classes/ | รอตรวจ |
| 44 | D | น่าจะยังไม่ถูก (ต้องหาเงื่อนไขอื่น) | ตัวเลือก D ใช้ condition key `aws:SourceIp` ซึ่งเป็น IP ของผู้เรียก API ไม่ใช่ CIDR ของกฎ security group จึงบล็อก 0.0.0.0/0 ไม่ได้ตรงตัว ควรใช้ `ec2:CidrIp` สำหรับ `ec2:AuthorizeSecurityGroupIngress` (ไม่มีในตัวเลือก) https://docs.aws.amazon.com/service-authorization/latest/reference/list_amazonec2.html และ https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_examples.html | รอตรวจ (มี note เก่าแบบไม่มี format 2 ค้างอยู่ใน study-notes-041-050.json) |
| 83 | C (Storage Lens) | B (S3 storage class analysis) | โจทย์ถามให้ระบุ storage class ที่เหมาะกับออบเจ็กต์จากแนวโน้มการใช้งาน ฟีเจอร์ที่วิเคราะห์รูปแบบการเข้าถึงเพื่อแนะนำชั้นเก็บคือ storage class analysis ส่วน Storage Lens ให้ภาพรวม usage/metrics แต่ไม่ได้แนะนำ storage class https://docs.aws.amazon.com/AmazonS3/latest/userguide/analytics-storage-class.html | รอตรวจ (มี draft เก่าค้างอยู่ใน study-notes-081-090.json) |
| 90 | D | B (CloudWatch, dest `like 203.0` / source `like 198.51.100.2`) | ตัวเลือก D สลับ source กับ destination ทำให้กรองทราฟฟิกขาเข้าจาก 198.51.100.2 เข้า VPC ไม่ได้ตรงทิศทาง ส่วน A/C ใช้ CloudTrail ซึ่งไม่ใช่ที่เก็บ VPC flow logs https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs.html | รอตรวจ |
| 185 | B | C | เฉลย B น่าจะถูก แต่ตัวเลือก C (DynamoDB resource-based policy) ก็ดูใช้ได้เช่นกันสำหรับการแชร์ตารางข้าม account ต้องตรวจว่าเงื่อนไขในโจทย์ตัดสินระหว่างสองตัวเลือกนี้อย่างไร https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/access-control-resource-based.html | รอตรวจ (ข้ามไม่มี note)
| 200 | B, C, E | B, C, E (ยืนยันกับต้นฉบับ PDF) | โจทย์ต้นฉบับมีตัวเลือกอักษร B ซ้ำ (บรรทัด `B. Test users are not in the AWSFederatedUsers group ...` อยู่ใต้ตัวเลือก B เดิม) ทำให้ไม่แน่ใจว่าโครงตัวเลือกถูกต้องหรือไม่ เฉลยที่ให้มา (trust policy / AssumeRoleWithSAML / SAML assertions) สอดคล้องกับคำอธิบาย ต้องตรวจ PDF ต้นฉบับว่ามีตัวเลือกที่ซ้ำอักษรหรือไม่ https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_saml.html | รอตรวจ (ข้ามไม่มี note) |
| 198 | A, E | A, D | เฉลยเลือก VPC peering (E) ซึ่งไม่ใช่ทางที่ on-premises จะเข้าถึง VPC ของ Region อื่นผ่าน DX ได้โดยตรง (peering ไม่ transitive และ private VIF ไม่ได้ผูกกับ VPC peer) DX gateway (A) เพียงพอสำหรับเชื่อม VPC ของทุก Region และ public services ต้องใช้ public VIF ซึ่งมีเฉพาะตัวเลือก D ต้องตรวจคำตอบเฉลยกับเอกสาร https://docs.aws.amazon.com/directconnect/latest/UserGuide/direct-connect-gateways.html และ https://docs.aws.amazon.com/directconnect/latest/UserGuide/WhatIsDirectConnect.html | รอตรวจ (ข้ามไม่มี note) |
| 196 | B, E | C, E | เฉลยใช้ ECS + ALB + scheduled scaling (B) ซึ่งยังต้องดูแล cluster/capacity เอง ส่วน API Gateway + Lambda และ S3/CloudFront (C) ไม่ต้องดูแลเซิร์ฟเวอร์เลยและขยายตามโหลดอัตโนมัติ คำอธิบายเฉลยเองก็ระบุว่า 'minimizes operational overhead' ในรูปแบบที่ต้องใช้ serverless มากกว่า ต้องตรวจว่า C กับ B ตัวไหนตอบเงื่อนไข 'minimizing operational overhead' ดีกว่า | รอตรวจ (ข้ามไม่มี note) |
| 253 | C (r6g.4xlarge, min 3 / desired 3 / max 12) | D หรือ C (ยังไม่แน่ใจ) | ตัวเลือก C (r6g.4xlarge, min 3, max 12) และตัวเลือก D (r6g.8xlarge, min 2, max 6) ให้ความจุสูงสุดเท่ากัน (192 vCPU และ 1,536 GiB) และทั้งคู่เป็น memory optimized ต่างกันที่ขนาด minimum และ granularity การคำนวณ "one quarter" จากโจทย์ไม่ชัดว่าอ้างอิงค่าใดจึงตัดสินไม่ได้ https://docs.aws.amazon.com/autoscaling/ec2/userguide/auto-scaling-groups.html | รอตรวจ (ข้ามไว้ มี note เก่าแบบไม่มี format 2 ค้างอยู่ใน study-notes-251-260.json) |
| 265 | B, E, F | B, E, F หรือ C, E, F | เอกสาร AWS ระบุว่าทั้ง management account (RemoveAccountFromOrganization) และ member account (leave-organization) เอาบัญชีออกจาก organization ได้ ทั้งสองทางทำได้ตามเอกสาร จึงไม่ชัดว่าตัวเลือก B หรือ C คือคำตอบที่ตั้งใจ ต้องดูบริบทข้อสอบ https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_remove.html และ https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_leave-as-member.html | รอตรวจ (ข้ามไว้ note เดิมยังอยู่ใน study-notes-261-270.json) |
| 253 | C (r6g.4xlarge, min 3 / desired 3 / max 12) | D (r6g.8xlarge, min 2 / desired 2 / max 6) | ทั้ง C และ D เป็น memory-optimized ได้ความจุสูงสุดเท่ากัน (192 vCPU) ต่างกันแค่ขนาด instance และค่า min/desired ไม่มีเงื่อนไขในโจทย์ที่ชัดพอจะตัดสินระหว่างสองตัวเลือกนี้ ต้องคำนวณ 25% ของความจุเดิมเทียบกับ min ที่ต้องการ https://docs.aws.amazon.com/autoscaling/ec2/userguide/asg-capacity-limits.html | รอตรวจ (ข้ามไม่มี note) |
| 255 | B, E | B, E (อาจต้องรวม C ด้วย) | เฉลย B และ E ตรวจ NACL ของ subnet และ SG ของ NLB แต่ตัวเลือก C (SG ของ EC2 อนุญาต ingress จาก NLB subnets) อาจจำเป็นด้วย เมื่อ NLB ไม่ preserve client IP และไม่แน่ใจว่าเฉลยหมายถึงเงื่อนไขไหนเป็นหลัก https://docs.aws.amazon.com/elasticloadbalancing/latest/network/load-balancer-target-groups.html#client-ip-preservation | รอตรวจ (ข้ามไม่มี note) |
| 296 | D | C (AWS Backup) | ตัวเลือก C (AWS Backup) อาจถูกกว่า D ในเชิงค่าใช้จ่ายซึ่งเป็นเงื่อนไขหลักของโจทย์ ต้องเทียบตัวเลือกกับเงื่อนไขโจทย์ต้นฉบับอีกครั้ง | รอตรวจ (ข้ามไม่มี note) |
| 298 | A | D (AWS Backup hourly cross-Region) | ตัวเลือก D (AWS Backup ตั้งเวลารายชั่วโมงและคัดลอกข้าม Region) อาจถูกกว่าและตรงกับ RPO ที่โจทย์กำหนดมากกว่าตัวเลือก A ต้องตรวจโจทย์ต้นฉบับอีกครั้ง | รอตรวจ (ข้ามไม่มี note) |
| 317 | A, B, F | A, B, C (ตัวเลือก C: replicate Secrets Manager secret และเลือก KMS key) | ตัวเลือก F อ้างถึง `multi-Region option` ของ API ที่ตั้งให้ Lambda backend ทำงานหลาย Region ซึ่งไม่มีใน API Gateway จริง ส่วนตัวเลือก C เป็นขั้นตอนที่จำเป็นกับ active-active (secret เป็น regional) และสอดคล้องกับตัวเลือก B | รอตรวจ (ข้ามไม่มี note) |
| 327 | B | D (RDS สำหรับ product และ DynamoDB global table สำหรับ session) | ตัวเลือก B ใช้ `global datastore` กับ ElastiCache for Memcached แต่ global datastore รองรับเฉพาะ Redis ถ้าต้นฉบับหมายถึง Redis ตัวเลือก B ถูก แต่ถ้าเป็น Memcached ตัวเลือก D ที่ใช้ DynamoDB global table เหมาะกับ performance สูงสุดกว่า ต้องตรวจ PDF ต้นฉบับ | รอตรวจ (ข้ามไม่มี note) |
| 333 | D | B (RDS snapshot ทุก 8 ชั่วโมงคัดลอกข้าม Region + ECR สองภูมิภาค + CloudFormation ตอนล้ม) | โจทย์ถามทางเลือกที่ถูกที่สุด (cost-effective) และ RPO 8 ชั่วโมง/RTO 24 ชั่วโมง ตัวเลือก B ตอบข้อกำหนดนี้โดยไม่ต้องรัน ALB, EC2 และ RDS ค้างไว้ในภูมิภาครอง ขณะที่ตัวเลือก D (pilot light) รัน ALB/EC2/RDS replica ตลอดเวลาและมีค่าใช้จ่ายสูงกว่า ต้องตรวจเฉลยกับ PDF ต้นฉบับ | รอตรวจ (ข้ามไม่มี note) |
| 364 | C | C (ยืนยันไม่ได้) | ตัวเลือก C และ D ในต้นฉบับถูกตัดข้อความ statement ของ SCP ทำให้ไม่รู้ว่า statement ระบุอะไร เฉลย C (SCP ที่ root) จึงตรวจไม่ได้ ต้องดู PDF ต้นฉบับ | รอตรวจ (ข้ามไม่มี note) |
| 376 | C | C หรือ D (ยังไม่แน่ใจ) | โจทย์ต้องการ 'ทำงานซ้ำเมื่อล้มเหลว' ซึ่งต้องมีคิว ตัวเลือก C ไม่มีคิว ส่วนตัวเลือก D ใช้ SQS และเก็บผลลัพธ์ปรับขนาดแล้วใน Standard-IA แต่ย้ายไป Glacier Deep Archive หลัง 6 เดือน ซึ่งเทียบกับ 'เก็บไว้สูงสุด 6 เดือน' ไม่ชัด ต้องตรวจ PDF ต้นฉบับ | รอตรวจ (ข้ามไม่มี note) |
| 396 | A | A (ยืนยันไม่ได้) | ข้อนี้ใช้ DAX เป็น cache แต่ DAX ใช้ได้เฉพาะหน้า DynamoDB ไม่ได้แทน cache ที่บริษัทใช้จริงคือ self-hosted Redis โหลดของ cache จึงยังไม่ลดลง ตัวเลือก 2 (ElastiCache + ALB + Auto Scaling + scheduled scaling) ตอบโจทย์ได้ตรงกว่า ต้องตรวจ PDF ต้นฉบับ | รอตรวจ (ข้ามไม่มี note) |
| 401 | B | B (ยืนยันไม่ได้) | เฉลย B ใช้ FSx File Gateway + FSx for Windows Multi-AZ SSD ซึ่งแพงและไม่ตรงกับ "rarely accessed" ตัวเลือก 3 (S3 File Gateway + S3 Standard-IA ทั้งสองชนิดไฟล์) เข้าถึงผ่าน SMB ได้และพร้อมใช้ภายในไม่กี่วินาที จึงน่าจะถูกกว่าและตอบโจทย์ได้ดีกว่า ต้องตรวจ PDF ต้นฉบับ | รอตรวจ (ข้ามไม่มี note) |
| 430 | C | B (ยืนยันไม่ได้) | โจทย์ถามให้ลด lag ของการอัปโหลดจาก Region ไกลไป S3 ที่ eu-north-1 มากที่สุด เฉลย C ใช้ bucket ระดับ Region + Cross-Region Replication ซึ่งยังมี lag จากการ replicate เพิ่ม ตัวเลือก 1 (S3 Transfer Acceleration บน bucket เดิม) ตอบโจทย์ลด lag ของการอัปโหลดโดยตรงกว่า ต้องตรวจ PDF ต้นฉบับ | รอตรวจ (ข้ามไม่มี note) |
| 441 | B, E | B, D | โจทย์ต้องการให้ LOB ถูกจำกัดบริการตาม governance จึงต้องมี SCP (ตัวเลือก D) ส่วนตัวเลือก E (consolidated billing) เกิดขึ้นเองเมื่อเชิญ account เข้า organization เฉลยในต้นฉบับจึงน่าจะไม่ครบ ต้องตรวจ PDF ต้นฉบับ | รอตรวจ (ข้ามไม่มี note) |
| 444 | A, E | B, E (หรือ B, A) | โจทย์ต้องการทั้งแก้ปัญหา DB และปรับปรุง monitoring แต่เฉลย A, E แก้เฉพาะ DB ไม่มีตัวเลือกด้าน monitoring ซึ่งควรเป็นตัวเลือก 1 (health check เป็นหน้า HTML + Route 53 check หน้าสินค้า + CloudWatch alarm) ต้องตรวจ PDF ต้นฉบับ | รอตรวจ (ข้ามไม่มี note) |
| 448 | A | A (ยืนยันไม่ได้) | โจทย์กำหนด read throughput รวม 225 MiBps แต่เฉลย A ตั้ง EFS provisioned throughput ไว้ 75 MiBps ซึ่งต่ำกว่าความต้องการ ต้องตรวจ PDF ต้นฉบับและตรวจว่าค่าใดเป็นค่าที่ถูกต้อง | รอตรวจ (ข้ามไม่มี note) |
| 451 | D | D (ยืนยันไม่ได้) | ตัวเลือก 0 ใช้ dynamic VPN ซึ่งเหมาะกับ BGP มากกว่า แต่ใส่ MACsec ซึ่งใช้ได้กับ Direct Connect ความเร็ว 10/100 Gbps เท่านั้น ตัวเลือก 3 ใช้ static VPN ซึ่งไม่ใช้ BGP เฉลย D จึงน่าสงสัย ต้องตรวจ PDF ต้นฉบับ | รอตรวจ (ยังเป็น note format เก่า ยังไม่แทนที่) |
| 453 | A | A หรือ B (ยืนยันไม่ได้) | เฉลย A สร้าง IAM role ใหม่และแผน backup ใหม่ แต่ AWS Backup ใช้ service-linked role AWSServiceRoleForBackup อยู่แล้ว ตัวเลือก 1 ใช้ role นั้นและตั้ง cron ทุก 30 นาที ซึ่งตอบ RPO 100 นาทีได้เช่นกันและไม่ต้องสร้าง role ใหม่ ต้องตรวจ PDF ต้นฉบับ | รอตรวจ (ยังเป็น note format เก่า ยังไม่แทนที่) |
| 479 | A | A หรือ C (ยืนยันไม่ได้) | เฉลย A ให้ ticketing service รับและส่งต่อ traffic ของ waiting room เอง จึงยังไม่แยกโหลดของ waiting room ออกจาก ticketing service ตัวเลือก C แยกที่ CloudFront แต่ CloudFront function เลือก origin ไม่ได้เอง ต้องตรวจ PDF ต้นฉบับ | รอตรวจ (มี note format 2 เดิมอยู่ ยังไม่แก้ ตรวจก่อนใช้) |

## A3. ชุด A (A1–A30, id 530–559 — แทนที่ด้วยโจทย์จาก exambanks-v2 part-1 แล้ว)

| ข้อ | เฉลยปัจจุบัน | เหตุผลที่ข้าม / สงสัย | สถานะ |
|---:|:---:|---|---|
| A12 (id 541) | A | ตัวเลือกในไฟล์ต้นทางผิด: ตัวเลือก A ระบุว่าเมื่อปิด cross-zone instance ใน AZ X "ไม่ได้รับทราฟฟิก และแต่ละ instance ใน AZ Y ได้ 25%" ซึ่งไม่ตรงกับพฤติกรรมจริงของ ALB (ปิด cross-zone: X ได้ 50%, Y ได้ 12.5% ต่อตัว) ส่วนตัวเลือก B กับ C มีข้อความเหมือนกันทุกตัวอักษร คำอธิบายในไฟล์ต้นทางระบุว่าเฉลย A หมายถึง "เปิด: 20% ทุกตัว / ปิด: 50% และ 12.5%" น่าจะเป็นข้อความตัวเลือกที่ถอดผิด ไม่ได้แก้เองเพราะต้องเปลี่ยนตัวเลข (กฎหัวข้อ 7) https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/how-elastic-load-balancing-works.html | ข้าม ไม่มี note format 2 รอ William ยืนยันข้อความตัวเลือก A/B/C |
| A18 (id 547) | B | เฉลยตามไฟล์ต้นทาง (คำตอบที่ทำเครื่องหมายว่าถูก) แต่ AWS Firewall Manager คือบริการที่ออกแบบมาจัดการ WAF rule ข้าม organization และ auto-remediate ตัวเลือก C เอ่ยถึง Firewall Manager แต่ผนวก Lambda/cross-account role ที่ไม่จำเป็น จึงทำ note ตามเฉลย B และใส่ `sourceCaveatTh` ไว้ https://docs.aws.amazon.com/waf/latest/developerguide/fms-chapter.html | ทำ note แล้ว (ตามเฉลย B) ขอให้ตรวจ |

## A4. ชุด B (B1–B75 = id 560–634) และ C (C1–C75 = id 635–709) — ทำ note ครบ 150 ข้อ แต่ควรตรวจเฉลยบางข้อเพิ่ม

ทุกข้อใช้เฉลยจากไฟล์ต้นทาง (part-2, part-3) และ note ทำครบ format 2 แล้ว ข้อด้านล่างคือข้อที่เฉลยหรือข้อความตัวเลือกน่าสงสัย หรือทำ note ตามเฉลยแต่มี nuance ที่ควรตรวจกับ PDF ต้นฉบับ (ดู `sourceCaveatTh` ของแต่ละข้อ)

| id | ข้อ | เฉลยปัจจุบัน | เหตุผลที่ควรตรวจ | สถานะ |
|---:|---|:---:|---|---|
| 589 | B30 | B, C | S3 Select ScanRange ระบุว่าใช้กับ CSV/JSON/Parquet ไม่ใช่ไฟล์ทั่วไป จึงน่าสงสัยว่า B ควรเป็นเฉลยหรือไม่ | ทำ note แล้ว ขอให้ตรวจ |
| 594 | B35 | A, B | ข้อ A อ้างว่า CloudFront เร่งการอัปโหลด ซึ่งไม่ตรงกับการใช้งานทั่วไปของ CloudFront | ทำ note แล้ว ขอให้ตรวจ |
| 607 | B48 | B, E | instance store ไม่คงทนเมื่อ instance หยุด ควรตรวจว่าเฉลย E เหมาะกับโจทย์ชั้นบริการหรือไม่ | ทำ note แล้ว ขอให้ตรวจ |
| 624 | B65 | B, E | เฉลยไม่ตรงกับข้อ C ที่ execution log ก็ช่วยได้เช่นกัน | ทำ note แล้ว ขอให้ตรวจ |
| 642 | C8 | B | ตัวเลือก B และ C ใกล้เคียงกันมาก ทำ note ตาม B | ทำ note แล้ว ขอให้ตรวจ |
| 652 | C18 | A | การใช้ inbound endpoint กับ private hosted zone ควรตรวจกับเอกสาร | ทำ note แล้ว |
| 658 | C24 | D | ตามเฉลยใช้ NLB หน้า ALB เพื่อ static IP ขณะที่ Global Accelerator (A) เป็นทางเลือกที่ AWS แนะนำมากกว่า | ทำ note แล้ว ขอให้ตรวจ |
| 670 | C36 | A | S3 event notification ไม่ได้ตอบ replication timing โดยตรง EventBridge (B) น่าจะถูกต้องกว่า | ทำ note แล้ว ขอให้ตรวจ |
| 692 | C58 | A, C | ข้อ C ("DynamoDB เท่านั้นสำหรับ checkpoint") ควรตรวจกับเอกสาร KCL ปัจจุบัน | ทำ note แล้ว ขอให้ตรวจ |
| 705 | C71 | B, E | ข้อ B อ้างเงื่อนไข public IP สำหรับ private zone ควรตรวจกับเอกสาร | ทำ note แล้ว |
| 706 | C72 | B | เลือก S3 Standard สำหรับข้อมูล 24 ชั่วโมง ควรตรวจกับราคาจริง | ทำ note แล้ว |
| 633 | B74 | B, C, D | ข้อ E ในตัวเลือกมีข้อความที่ควรตรวจกับเอกสาร Lambda | ทำ note แล้ว ขอให้ตรวจ |
| 654 | C20 | C, D | เลือก S3 Standard-IA + Athena ไม่ใช่ Redshift Spectrum ตามที่เฉลยแนะนำ | ทำ note แล้ว ขอให้ตรวจ |

ข้อสังเกตอื่น: note ของข้อ 530–559 (A-set) และ 560–709 ยังมีคำอธิบาย (`explanation`) เป็นภาษาอังกฤษที่เขียนใหม่ ส่วนคำแปลไทยทั้งหมดมาจากไฟล์ต้นทาง/เขียนใหม่

## B. Typo ในโจทย์ที่แก้แล้ว (แก้ใน exam-banks.md)

### B1. รอบ 475–529 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 485 | `Lambda function. and stored` | `Lambda function, and stored` |
| 486 | ตัวเลือก D `Region Associate` | `Region. Associate` |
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


### B4. typo รอบ 1–474 (ชุดแรก: ข้อ 15, 26, 27, 29, 40, 284)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 15 | โจทย์ `Route 53.During` และ `53.Which` | `Route 53. During`, `53. Which` |
| 26 | โจทย์ `days.A` และ `application.Which` | `days. A`, `application. Which` |
| 27 | ตัวเลือก B `Dynamo DB` | `DynamoDB` |
| 40 | โจทย์ `1 ТВ` (ตัว Т และ В เป็น Cyrillic) | `1 TB` |
| 29 | โจทย์ `a value or “compliance”` | `a value of “compliance”` |
| 284 | ตัวเลือก C `Dynamo DB auto scaling` | `DynamoDB auto scaling` |

### B5. typo รอบ 51–60 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 52 | โจทย์ `itis highly available` | `it is highly available` |
| 55 | โจทย์ `each time is responsible` | `each team is responsible` |
| 55 | ตัวเลือก A `user-define cost allocation tags` | `user-defined cost allocation tags` |
| 59 | โจทย์ `bucket m an AWS account` | `bucket in an AWS account` |
| 59 | ตัวเลือก D `objectACLs` | `object ACLs` |

### B6. typo รอบ 61–70 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 67 | ตัวเลือก B `{AWS RAM)` | `(AWS RAM)` |
| 68 | โจทย์ `process each file The script` | `process each file. The script` |

### B7. typo รอบ 71–80 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 73 | โจทย์ `Thousands or devices` | `Thousands of devices` |
| 77 | โจทย์ `VPC` ขึ้นบรรทัดใหม่แล้วตัดคำ `B to the transit gateway` (ทำให้ parser อ่าน `B` เป็นป้ายตัวเลือก) | รวมเป็นบรรทัดเดียว `VPC B to the transit gateway` |
| 77 | ตัวเลือก D `virtual private getaway` | `virtual private gateway` |

### B8. typo รอบ 81–90 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 83 | โจทย์ `identity the appropriate` | `identify the appropriate` |
| 84, 85 | ตัวเลือก A `control the various accounts,` ขึ้นบรรทัดใหม่ `Deploy` | `accounts. Deploy` |
| 84, 85 | ตัวเลือก B `from the management account Use AWS Control Tower` | `management account. Use AWS Control Tower` |
| 84, 85 | ตัวเลือก C `Cloud Formation template` | `CloudFormation template` |
| 86 | ตัวเลือก D `add instances. and phase out` | `add instances, and phase out` |
| 88 | ตัวเลือก D `environment. and owner` | `environment, and owner` |
| 89 | ตัวเลือก C `lo deny` | `to deny` |
| 90 | โจทย์ `Its NAT gateway` | `its NAT gateway` |
| 90 | ตัวเลือก A `elastic network interlace` | `elastic network interface` |

หมายเหตุ: ข้อ 85 มีโจทย์และตัวเลือกเหมือนข้อ 84 ทุกประการ (ซ้ำในไฟล์ต้นฉบับ) ทั้งสองข้อมี note แยกกันโดยเนื้อหาเดียวกัน

### B9. typo รอบ 91–100 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 91 | โจทย์ `consists or two separate` | `consists of two separate` |
| 91 | โจทย์ `configured low-way replication` | `configured two-way replication` (ตีความจากบริบท ควรให้ William ยืนยัน) |
| 92 | ตัวเลือก B `transition ... old 10 S3 Glacier Deep Archive` | `old to S3 Glacier Deep Archive` |
| 93 | โจทย์ `100 Mbps. and multiple` | `100 Mbps, and multiple` |
| 94 | โจทย์ `migrated Its forms-processing` | `migrated its forms-processing` |
| 94 | โจทย์ `accurate form extraction. minimize` | `accurate form extraction, minimize` |
| 94 | โจทย์ `minimize tong-term` | `minimize long-term` |
| 94 | ตัวเลือก A `system's APL.` | `system's API.` |
| 94 | ตัวเลือก C `machine teaming` | `machine learning` |
| 99 | โจทย์ `meets these requirements?` | `meets these requirements.` |
| 100 | ตัวเลือก D `and Invoke the Lambda function.` | `and invoke the Lambda function.` |

หมายเหตุ: ข้อ 96 อ้างถึง IAM policy ที่สร้างไว้ แต่ข้อความต้นฉบับไม่ได้แสดงเนื้อหา policy จึงตอบจากหลักการของ client-side encryption ด้วย KMS (ไม่สามารถตรวจกับ policy จริงได้)

### B10. typo รอบ 101–110 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 101 | โจทย์ `sates team` และตัวเลือก B `sates account` | `sales team` / `sales account` |
| 101 | ตัวเลือก D `Update the QuickSight rote, to` | `QuickSight role, to` |
| 103 | ตัวเลือก C `create a role Attach` | `create a role. Attach` |
| 103 | ตัวเลือก D `to the role Define` | `to the role. Define` |
| 103 | ตัวเลือก E `on the role In the production account` | `on the role. In the production account` |
| 104 | ตัวเลือก B `in the average CPU utilization` | `if the average CPU utilization` |
| 106 | โจทย์ `is stable. but` | `is stable, but` |
| 106 | ตัวเลือก A `permission 10 access` | `permission to access` |
| 107 | ตัวเลือก C `in us-west-2 10 direct traffic` | `in us-west-2 to direct traffic` |
| 108 | ตัวเลือก B `account 10 the consolidating billing` | `account to the consolidated billing` |
| 108 | ตัวเลือก C `management account 10 turn off` และ `HR departments production` | `management account to turn off` และ `HR department's production` |
| 109 | ตัวเลือก C `marked an unhealthy` | `marked as unhealthy` |

### B11. typo รอบ 111–120 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 111 | โจทย์ `security setup or an AWS Lambda` | `security setup of an AWS Lambda` |
| 111 | โจทย์ `retrieves, the latest changes` | `retrieves the latest changes` |
| 113 | โจทย์ `should a solutions architect lake` | `should a solutions architect take` |
| 115 | โจทย์ `with ... and in internet gateway` | `and an internet gateway` |
| 115 | โจทย์ `The solution architect needs` | `The solutions architect needs` |
| 116 | ตัวเลือก B `from the DX-8 connection` | `from the DX-B connection` |
| 118 | โจทย์ `take 10 meet these requirements` | `take to meet these requirements` |
| 118 | ตัวเลือก F `Amazon Cognoto user pools` | `Amazon Cognito user pools` |
| 119 | ตัวเลือก A `starts or slops instances based on me tag` | `starts or stops instances based on the tag` |
| 119 | ตัวเลือก A `based on the tag. day, and time` (ทำให้เป็น ตัวเลือก D) | `based on the tag, day, and time` |
| 119 | ตัวเลือก B `rule lo invoke` (2 จุด) | `rule to invoke` |
| 119 | ตัวเลือก C `evening, Configure` / `terminates, instances based on the lag` | `evening. Configure` / `terminates instances based on the tag` |
| 120 | ตัวเลือก B `function its Region limit` | `function reached its Region limit` |

### B12. typo รอบ 121–130 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 121 | โจทย์ `instances m a new` | `instances in a new` |
| 122 | โจทย์ `Amazon. S3 Use` | `Amazon S3. Use` |
| 122 | โจทย์ `Redshlft` | `Redshift` |

หมายเหตุ: ข้อ 121 เฉลยคือ D, E (GWLB ต่อ AZ + transit gateway) ทบทวนแล้วว่าเป็นดีไซน์ inspection VPC ที่สมเหตุสมผล จึงไม่ได้ข้าม

### B13. typo รอบ 131–140 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 131 | โจทย์ `deployed m the application account` | `deployed in the application account` |
| 134 | โจทย์ `on an Amazon EC2 Linux instances` | `on Amazon EC2 Linux instances` |
| 135 | ตัวเลือก C `in the sine Region` | `in the same Region` |
| 140 | โจทย์ `to customers A3 part of the solution` | `to customers as part of the solution` |

หมายเหตุ: ข้อ 131–140 เฉลยทั้งหมดตรงกับ key ที่ตรวจแล้ว ไม่มีข้อที่ต้องข้าม

### B14. typo รอบ 141–150 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 141 | โจทย์ `It takes 30 minutes to process a video Several` | `... a video. Several` |
| 141 | โจทย์ `Several times during the day. the development team` | `day. The development team` |
| 141 | โจทย์ `no errors m the application logs` | `no errors in the application logs` |
| 141 | ตัวเลือก A `termination protection tor the EC2 Instances` | `termination protection for the EC2 instances` |
| 142 | โจทย์ `inside the VPC Provision an EC2 instance` (ตัวเลือก D) | `inside the VPC. Provision an EC2 instance` |
| 144 | โจทย์ `has reached Its maximum capacity` | `has reached its maximum capacity` |
| 145 | โจทย์ `memory issues in response to these problems` | `memory issues. In response to these problems` |
| 146 | โจทย์ `containers m an Amazon Elastic Container Service` | `containers in an Amazon Elastic Container Service` |

หมายเหตุ: ข้อ 141–150 ทบทวนเฉลยแล้วไม่มีข้อที่น่าสงสัย ข้อ 147 ตัวเลือก C เป็นเฉลยเดียวแม้โจทย์ใช้คำว่า "solutions"

### B15. typo รอบ 151–160

ไม่พบ typo ที่ต้องแก้ใน 151–160 (exam-banks.md ไม่มีการเปลี่ยนแปลงในรอบนี้) ข้อ 151–160 ทบทวนเฉลยแล้ว ไม่มีข้อที่ต้องข้าม

### B16. typo รอบ 161–170 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 161 | ตัวเลือก C `Associate the LNB with one static IP` | `Associate the NLB with one static IP` |
| 161 | ตัวเลือก C `Delete the ALB Add the NLB IP addresses` | `Delete the ALB. Add the NLB IP addresses` |
| 168 | โจทย์ `encryption at rest current production accounts` | `encryption at rest for current production accounts` |
| 168 | ตัวเลือก C `production and development OUs. respectively.` | `production and development OUs, respectively.` |

หมายเหตุ: ข้อ 161–170 ทบทวนเฉลยแล้ว ไม่มีข้อที่ต้องข้าม ข้อ 170 เฉลยสองข้อ (C, D) ตรงตามการใช้ CloudWatch agent กับ Compute Optimizer

### B17. typo รอบ 171–180 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 179 | ตัวเลือก D `Amazon EventBndge event bus` | `Amazon EventBridge event bus` |
| 180 | ตัวเลือก A `for the ALB Add the SQS queue as the target` | `for the ALB. Add the SQS queue as the target` |

หมายเหตุ: ข้อ 171–180 ทบทวนเฉลยแล้ว ไม่มีข้อที่ต้องข้าม ข้อ 171 ตัวเลือก B (AWS Backup กับ CodeCommit) อ้างอิงจากเอกสารที่ทราบ ควรตรวจอีกครั้งเมื่อกลับบ้าน

### B18. typo รอบ 181–190 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 182 | โจทย์ `available2.` | `available. 2.` |
| 182 | โจทย์ `transit3.` | `transit. 3.` |
| 186 | ตัวเลือก B/C ส่วน `Access Point Change` | `Access Point. Change` |
| 189 | ตัวเลือก B `ECS tasks Create` | `ECS tasks. Create` |
| 190 | ตัวเลือก C `static website Set up origin failover` | `static website. Set up origin failover` |

หมายเหตุ: ข้อ 185 ข้าม (เฉลย B น่าสงสัย ดู A2) ไม่มี note format 2 และรอ William ตรวจ

### B19. typo รอบ 191–200 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 194 | ตัวเลือก A `to a second Region Modify the application` | `to a second Region. Modify the application` |
| 194 | ตัวเลือก C `in a second Region Deploy the application` | `in a second Region. Deploy the application` |
| 195 | ตัวเลือก A `Amazon ElastlCache for Redis` | `Amazon ElastiCache for Redis` |
| 198 | โจทย์ `an AWS Direct. Connect connection` | `an AWS Direct Connect connection` |
| 198 | ตัวเลือก E `the Regions Create a private VIF` | `the Regions. Create a private VIF` |
| 200 | ตัวเลือก E `or groups. In the company to IAM roles` | `or groups in the company to IAM roles` |

หมายเหตุ: ข้อ 196, 198, 200 ข้าม (เฉลยน่าสงสัย ดู A2) ยังไม่มี note format 2 ข้อ 200 มีตัวเลือกอักษร B ซ้ำในต้นฉบับ รอตรวจกับ PDF

### B20. typo รอบ 201–210 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 207 | ตัวเลือก B `based on the on-premises imports` | `based on the on-premises images` (สอดคล้องกับประโยค `Create images of all the servers` ก่อนหน้า ควรตรวจกับ PDF อีกครั้ง) |

หมายเหตุ: ข้อ 201–210 ทบทวนเฉลยแล้ว ไม่มีข้อที่ต้องข้าม

### B21. typo รอบ 211–220 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 214 | ตัวเลือก A `Lambda for yearly passtard rotation` | `Lambda for yearly password rotation` |

หมายเหตุ: ข้อ 211–220 ทบทวนเฉลยแล้ว ไม่มีข้อที่ต้องข้าม ข้อ 217 ตัวเลือก D (และ C) ระบุ `AWS Managed Rules in AWS Marketplace` ซึ่งอาจไม่ตรงกับการใช้งานจริงของ WAF (AWS Managed Rule groups มักเปิดใช้จากคอนโซล WAF) คำตอบ D ยังเป็นตัวที่ดีที่สุดในรายการ ควรตรวจถ้อยคำอีกครั้งเมื่อกลับบ้าน

### B22. typo รอบ 221–230 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 225 | โจทย์ `hosted on Amazon EC2. AWS Fargate. and AWS Lambda.` | `hosted on Amazon EC2, AWS Fargate, and AWS Lambda.` |
| 227 | โจทย์ `large-size. high-resolution image files` | `large-size, high-resolution image files` |
| 228 | โจทย์ `includes web. application, and database tiers` | `includes web, application, and database tiers` |

หมายเหตุ: ข้อ 221–230 ทบทวนเฉลยแล้ว ไม่มีข้อที่ต้องข้าม ข้อ 229 ขั้นสุดท้ายของตัวเลือก B (โหลดจาก S3 เข้า RDS for SQL Server) ไม่ใช่วิธีตรงไปตรงมาที่สุด จึงควรตรวจอีกครั้งเมื่อกลับบ้าน (มี caveat ใน note แล้ว)

### B23. typo รอบ 231–240 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 234 | ตัวเลือก A `During tailback` | `During failback` |
| 238 | โจทย์ `EC2 instances. Amazon Elastic File System` | `EC2 instances, Amazon Elastic File System` |
| 239 | โจทย์ `push of genomic data every second` และมีบรรทัดหลุด `` `8 KB` `` แทรกกลางประโยค | `push 8 KB of genomic data every second` (ลบบรรทัดหลุดออก) |
| 240 | โจทย์ `web. application, and NoSQL` | `web, application, and NoSQL` |

หมายเหตุ: ข้อ 231–240 ทบทวนเฉลยแล้ว ไม่มีข้อที่ต้องข้าม ข้อ 239 ประโยค `push of genomic data` อ่านจาก PDF ได้ไม่ชัด จึงเติม `8 KB` ตามบรรทัดที่หลุด ควรตรวจกับ PDF อีกครั้ง (ดูแถวใน C)

### B24. typo รอบ 241–250 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 244 | โจทย์และตัวเลือก A/B `Enable VPC flows logs` (2 จุด) | `Enable VPC flow logs` |

หมายเหตุ: ข้อ 241–250 ทบทวนเฉลยแล้ว ไม่มีข้อที่ต้องข้าม ชื่อ `S3 access point` ข้อ 243 ใช้ตัวอักษร ʼ (U+02BC) ในคำว่า `applicationʼs` และ `companyʼs` ซึ่งตั้งใจไม่แก้ตามแนวปฏิบัติเดิม

### B25. typo รอบ 251–260 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 254 | โจทย์ `throughout the day. and a limited set of keys` | `throughout the day, and a limited set of keys` |

หมายเหตุ: ข้อ 251–260 ทบทวนเฉลยแล้ว ข้ามสองข้อ (253, 255) รอตรวจที่บ้าน ดูแถวใน A2 ตัวอักษร ʼ (U+02BC) ในคำว่า `companyʼs` ข้อ 256 และ 259 ตั้งใจไม่แก้ตามแนวปฏิบัติเดิม

### B26. typo รอบ 261–270 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 262 | โจทย์ `less than 1 GB. though` | `less than 1 GB, though` |
| 263 | โจทย์ `starting at 1:00 AM. and take` | `starting at 1:00 AM, and take` |

หมายเหตุ: ข้อ 261–270 ทบทวนเฉลยแล้ว ไม่มีข้อที่ต้องข้าม ตัวอักษร ʼ (U+02BC) ในคำว่า `companyʼs` ข้อ 261, 264, 266 และ `groupʼs` ข้อ 267 ตั้งใจไม่แก้ตามแนวปฏิบัติเดิม

### B25. typo รอบ 251–280 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 274 | ตัวเลือก D `IgnorePublicAcIs` | `IgnorePublicAcls` |
| 277 | ตัวเลือก C `"Next”: "Email"` (ปิดเครื่องหมายคำพูดผิดชนิด) | `"Next": "Email"` |
| 278 | ตัวเลือก B `Configur&the on-premises DNS server` | `Configure the on-premises DNS server` |

หมายเหตุ: ข้อ 251–280 ทบทวนเฉลยแล้ว ไม่มีข้อที่ต้องข้ามเพิ่ม (ข้อ 253 และ 265 ข้ามไว้แล้วใน A2) ข้อ 254 เคยสงสัยว่ามี `day. and` แต่ตรวจแล้วในต้นฉบับเป็น `day, and` อยู่แล้ว จึงไม่มีการแก้ ข้อ 256, 259, 264, 266, 280 ใช้ตัวอักษร ʼ (U+02BC) ในคำว่า `companyʼs` ซึ่งตั้งใจไม่แก้

### B26. typo รอบ 281–290 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 288 | โจทย์ `upload their images. The will then overlay text` | `upload their images. They will then overlay text` |
| 289 | ตัวเลือก C `deploy the application in eu-wes&1` | `deploy the application in eu-west-1` |

หมายเหตุ: ข้อ 281–290 ทบทวนเฉลยแล้ว ไม่มีข้อที่ต้องข้าม

### B27. typo รอบ 291–300 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 291 | ตัวเลือก B `Network LoadBalancer` | `Network Load Balancer` |
| 296 | โจทย์ `Amazon API Gateway The application` | `Amazon API Gateway. The application` |
| 296 | โจทย์ `EventBridge. and Lambda` | `EventBridge, and Lambda` |
| 299 | โจทย์ `LEAST development me?` | `LEAST development effort?` |
| 299 | ตัวเลือก B `create a now AMI` | `Create a new AMI` |
| 299 | ตัวเลือก A `(with MongoDB compatibility.` | `(with MongoDB compatibility).` |
| 300 | ตัวเลือก C `CloudWalch` | `CloudWatch` |
| 300 | ตัวเลือก B `Return to Migration Hub Create a move group` | `Return to Migration Hub. Create a move group` |

หมายเหตุ: ข้อ 291–300 ทบทวนเฉลยแล้ว ข้อ 296 และ 298 ข้ามไว้ (ดู A2) ข้อ 297 ไม่มีการแก้โจทย์

### B28. typo รอบ 301–310 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 301 | ตัวเลือก D `configure a rale-based rule` | `configure a rate-based rule` (AWS WAF rate-based rule) |
| 301 | ตัวเลือก B `appropriate request quota Configure route-level` | `appropriate request quota. Configure route-level` |
| 302 | ตัวเลือก B `replication job for the VMS.` | `replication job for the VMs.` |
| 303 | ตัวเลือก B `dedicated to the data-handing microservice` | `dedicated to the data-handling microservice` |
| 304 | โจทย์ `CIDR block. ... Route 53` / `10.24.34.0/24` (ขึ้นบรรทัดแยก) / `Resolver for DNS.` | `CIDR block 10.24.34.0/24. ... Route 53 Resolver for DNS.` (จัดตำแหน่ง CIDR ให้ถูก) |
| 304 | ตัวเลือก C `configure doman-name-servers=` | `configure domain-name-servers=` |
| 307 | ตัวเลือก A/B/C `aws:PrincipalOrglD` (3 จุด, OCR อ่าน I เป็น l) | `aws:PrincipalOrgID` |
| 307 | ตัวเลือก C `in the organization Schedule a daily` | `in the organization. Schedule a daily` |
| 308 | ตัวเลือก A `as the target resource Use the` | `as the target resource. Use the` |

หมายเหตุ: ข้อ 301–310 ทบทวนเฉลยแล้ว ไม่มีข้อที่ต้องข้าม

### B29. typo รอบ 311–330 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | เดิม | แก้เป็น |
|---:|---|---|
| 313 | ตัวเลือก C `attach it to the new Gateway Load Balancer Add each` | `... Gateway Load Balancer. Add each` |
| 314 | ตัวเลือก C `from the vendor .When the response` | `from the vendor. When the response` |
| 314 | ตัวเลือก E `to use for all future EC2 stances` | `EC2 instances` |
| 314 | โจทย์ `network adapter It takes 12 hours` | `network adapter. It takes 12 hours` |
| 316 | ตัวเลือก C `AWS CioudFormation template` | `AWS CloudFormation template` |
| 317 | โจทย์ `DynamoDB global table The API key` | `DynamoDB global table. The API key` |
| 317 | ตัวเลือก D `convert an existing key to a multiRegion key` | `multi-Region key` |
| 318 | ตัวเลือก C `Network Load Balancer Store sessions` | `Network Load Balancer. Store sessions` |
| 329 | ตัวเลือก C `CloudF ormation stack` | `CloudFormation stack` |

หมายเหตุ: ข้อ 311–320 ทบทวนเฉลยแล้ว ข้อ 317 ข้ามไว้ (ดู A2) ข้อ 321–330 ยังไม่ได้เขียน note (ข้อ 327 ข้ามไว้ ดู A2)

### B30. typo รอบ 340–359 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | จุดที่แก้ | เดิม | แก้เป็น |
|---:|---|---|---|
| 346 | โจทย์ | `multiple NET Framework components` | `multiple .NET Framework components` |
| 346 | ตัวเลือก A | `INET Core components` | `.NET Core components` |
| 346 | ตัวเลือก A | `EventBiridge` | `EventBridge` |
| 346 | ตัวเลือก B | `DynamoDUse` | `DynamoDB. Use` |
| 346 | ตัวเลือก D | `NET Core components` | `.NET Core components` |
| 351 | ตัวเลือก D | `IAM policy than allows` | `IAM policy that allows` |
| 352 | ตัวเลือก A | `itis in the TRANSFERRING` | `it is in the TRANSFERRING` |
| 359 | โจทย์ | `1 million.csv files` | `1 million .csv files` |

### B31. typo รอบ 360–369 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | จุดที่แก้ | เดิม | แก้เป็น |
|---:|---|---|---|
| 360 | ตัวเลือก 3 | `Create an AWS. Config rule` | `Create an AWS Config rule` |
| 362 | ตัวเลือก 0 | `Create a new 3 Storage Lens dashboard` | `Create a new Amazon S3 Storage Lens dashboard` |
| 365 | โจทย์ | `public internet.What` (ขึ้นบรรทัดใหม่ `should`) | `public internet. What should` |

### B32. typo รอบ 370–379 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | จุดที่แก้ | เดิม | แก้เป็น |
|---:|---|---|---|
| 371 | ตัวเลือก 1–3 (4 จุด) | `ldP` | `IdP` |
| 374 | ตัวเลือก 1 | `Mulli-AZ` | `Multi-AZ` |
| 374 | ตัวเลือก 2 | `MultiAZ DB` | `Multi-AZ DB` |
| 378 | ตัวเลือก 3 | `OAI user 3: PutObject` | `OAI user s3:PutObject` |

### B33. typo รอบ 390–394 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | จุดที่แก้ | เดิม | แก้เป็น |
|---:|---|---|---|
| 391 | ตัวเลือก 2 | `Sign in in by using` | `Sign in by using` |
| 391 | ตัวเลือก 2 | `finance 1@example.com` | `finance1@example.com` |
| 394 | โจทย์ | `Accompany is deploying` | `A company is deploying` |

### B34. typo รอบ 405–409 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | จุดที่แก้ | เดิม | แก้เป็น |
|---:|---|---|---|
| 407 | โจทย์ | `10% higher the average` | `10% higher than the average` |

### B35. typo รอบ 420–424 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | จุดที่แก้ | เดิม | แก้เป็น |
|---:|---|---|---|
| 421 | โจทย์ | `API Gateway. AWS Lambda, and` | `API Gateway, AWS Lambda, and` |

### B36. typo รอบ 425–429 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | จุดที่แก้ | เดิม | แก้เป็น |
|---:|---|---|---|
| 427 | ตัวเลือก 3 | `Shield Advanced Create` | `Shield Advanced. Create` |

### B37. typo รอบ 430–434 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | จุดที่แก้ | เดิม | แก้เป็น |
|---:|---|---|---|
| 431 | โจทย์ | `each other Network` | `each other. Network` |
| 434 | ตัวเลือก 2 | `Change the VPCs DHCP` | `Change the VPC's DHCP` |

### B38. typo รอบ 440–444 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | จุดที่แก้ | เดิม | แก้เป็น |
|---:|---|---|---|
| 441 | ตัวเลือก 2 | `each LOB. as appropriate` | `each LOB, as appropriate` |

### B39. typo รอบ 455 (แก้ใน exam-banks.md แล้ว และ regenerate questions.json แล้ว)

| ข้อ | จุดที่แก้ | เดิม | แก้เป็น |
|---:|---|---|---|
| 455 | stem | `based on the NET Framework` | `based on the .NET Framework` |
| 455 | ตัวเลือก A และ D | `AWS Toolkit for NET` | `AWS Toolkit for .NET` |

## C. Typo ที่เจอแล้ว แต่ยังไม่แก้ / ไม่มั่นใจ

| ข้อ | ตำแหน่ง | ข้อความเดิม | น่าจะเป็น | หมายเหตุ |
|---:|---|---|---|---|
| 483 | ตัวเลือก A | ไม่มีในต้นฉบับที่ถอดจาก PDF | รับทราบแล้ว ผู้ใช้ยืนยันให้ใช้ตามที่มี | ปิดเรื่องแล้ว |
| ? | – | `RSD` (William ยกเป็นตัวอย่าง `RSD -> ROS`) | – | `grep RSD exam-banks.md` ไม่พบ — ถ้าเจอที่ใดให้ถาม/แก้ตามบริบท |
| 192 | ตัวเลือก B | `referenced by the ALDeploy the` | `referenced by the ALB. Deploy the` | แก้แล้วตามตาราง B |
| 345 | ประโยคสุดท้ายของโจทย์ | `served by the ALDeploy the same solution` | `served by the ALB. Deploy the same solution` | แก้แล้วตามตาราง B |
| 153 | ตัวเลือก E `Set the path pattern to \\ Set the precedence to 0` | สัญลักษณ์ path pattern อ่านไม่ออกจาก PDF | ไม่ได้ใช้เป็นหลักในการตัดสิน (ตัวเลือก E ไม่ใช่เฉลยอยู่แล้ว) ยังไม่แก้ เพราะไม่ทราบค่าจริง |
| 184 | ตัวเลือก A | `Aurora global tables` | ไม่ใช่ชื่อบริการที่มีจริง (Aurora มี global database) | เป็นตัวหลอกที่ไม่ถูกต้องตั้งแต่ต้น ไม่แก้ในโจทย์ ใช้เป็นตัวหลอกและบันทึกไว้ใน sourceCaveatTh ของ note |
| 200 | ตัวเลือก B (ซ้ำ) | `B. Test users are not in the AWSFederatedUsers group in the company's IdP.` | ตัวเลือกอักษร B ซ้ำกับตัวเลือก B เดิม (trust policy) | ยังไม่แก้โครงตัวเลือก รอตรวจกับ PDF ต้นฉบับก่อน (ดู A2 ข้อ 200) |
| 239 | โจทย์ ประโยค `push 8 KB of genomic data` | ไม่แน่ใจว่า PDF ต้นฉบับเขียนว่า `push of genomic data` หรือ `push 8 KB of genomic data` | ลบบรรทัด `8 KB` ที่หลุดออกแล้ว และเติมกลับเข้าประโยค | ตรวจกับ PDF ต้นฉบับอีกครั้ง |

## D. ข้อที่ถูกข้ามเพราะรอตรวจเฉลย
- ข้อ 364: ข้าม เพราะข้อความ statement ของ SCP ในตัวเลือก C/D ถูกตัด ตรวจเฉลยไม่ได้ (ดู A2)
- ข้อ 376: ข้าม เพราะเฉลย C ไม่มีคิวสำหรับการรันซ้ำ และตัวเลือก D มีคิวแต่ไม่ตรงกับ 6 เดือน ต้องตรวจ PDF (ดู A2)
- ข้อ 396: ข้าม เพราะเฉลย A ใช้ DAX ซึ่งเป็น cache ของ DynamoDB ไม่ได้ลดโหลดของ Redis ที่ใช้อยู่จริง ตัวเลือก 2 (ElastiCache) น่าจะตรงกว่า ต้องตรวจ PDF (ดู A2)
- ข้อ 401: ข้าม เพราะเฉลย B (FSx File Gateway + FSx Multi-AZ SSD) แพงและไม่ตรงกับไฟล์ที่เข้าถึงน้อย ตัวเลือก 3 (S3 File Gateway + Standard-IA) น่าจะตรงกว่า ต้องตรวจ PDF (ดู A2)
- ข้อ 430: ข้าม เพราะเฉลย C (bucket ระดับ Region + CRR) ยังมี lag จากการ replicate ตัวเลือก 1 (Transfer Acceleration) น่าจะลด lag ได้มากกว่า ต้องตรวจ PDF (ดู A2)
- ข้อ 441: ข้าม เพราะเฉลย B, E ไม่มี SCP (ตัวเลือก D) ที่จำกัดบริการตาม governance (ดู A2)
- ข้อ 444: ข้าม เพราะเฉลย A, E แก้เฉพาะปัญหาฐานข้อมูล ไม่มีการปรับปรุง monitoring ตามโจทย์ (ดู A2)
- ข้อ 448: ข้าม เพราะเฉลย A ตั้ง EFS throughput 75 MiBps ต่ำกว่า 225 MiBps ที่โจทย์ต้องการ (ดู A2)
- ข้อ 451: ข้าม เพราะเฉลย D (static VPN ที่ไม่ใช้ BGP) น่าสงสัยเมื่อเทียบกับ dynamic VPN และ MACsec ใช้ไม่ได้กับ DX 1 Gbps (ดู A2)
- ข้อ 453: ข้าม เพราะเฉลย A สร้าง IAM role ใหม่ ทั้งที่ตัวเลือก 1 ใช้ AWSServiceRoleForBackup และ cron 30 นาทีได้เช่นกัน (ดู A2)
- ข้อ 479: key น่าสงสัย (มี note format 2 เดิมอยู่ ยังไม่แก้) เพราะเฉลย A ยังให้ ticketing service ส่งต่อ traffic ของ waiting room เอง ส่วนตัวเลือก C แยกที่ CloudFront แต่ CloudFront function เลือก origin ไม่ได้ (ดู A2)

ไม่มีข้อที่ข้ามแล้ว — 479, 487, 514, 520, 527 ตัดสินใจแล้วและมี note format 2 ครบ (ดูหัวข้อ A1)

ข้อที่ข้ามในรอบ 251–260 (รอตรวจที่บ้าน ดูแถวใน A2): 253, 255

ข้อที่ข้ามรอตรวจเฉลย (เพิ่ม): 265 (ดู A2) — note เดิมยังอยู่ ต้องตรวจทบทวนตอนกลับบ้าน
ข้อที่ข้ามรอตรวจเฉลย (เพิ่ม): 253 (ดู A2) — มี note เก่าแบบไม่มี format 2 ค้างอยู่ ต้องทำใหม่หลังตรวจ

ข้อที่มี note แล้วแต่มี caveat ให้ตรวจเพิ่ม (ไม่ได้ข้าม): 483 (ตัวเลือก A ไม่มีในต้นฉบับ — ยอมรับตามที่มี), 492, 524 (ความสามารถ Trusted Advisor ส่งผลรายอินสแตนซ์ไป EventBridge), 512 (การให้ Rekognition ดึงไฟล์ผ่าน file gateway)
