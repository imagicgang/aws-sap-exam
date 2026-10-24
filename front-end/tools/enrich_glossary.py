#!/usr/bin/env python3
"""Attach a Thai definition to each technical term detected in each question."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

FOUNDATIONS = {
    "AWS": "Amazon Web Services คือแพลตฟอร์มคลาวด์ที่ให้บริการคอมพิวต์ เครือข่าย ฐานข้อมูล ที่เก็บข้อมูล และบริการอื่น ๆ",
    "Amazon": "ชื่อแบรนด์ของบริการ AWS เช่น Amazon S3 และ Amazon EC2; ตัวคำนี้เพียงอย่างเดียวยังไม่ระบุบริการเฉพาะ",
    "Amazon EC2": "บริการเครื่องเสมือนบน AWS ให้เลือกชนิดเครื่อง ระบบปฏิบัติการ และกำลังประมวลผลได้",
    "EC2": "บริการเครื่องเสมือนบน AWS (Elastic Compute Cloud)",
    "Amazon S3": "บริการจัดเก็บข้อมูลแบบ object โดยเก็บข้อมูลเป็น object ภายใน bucket",
    "S3": "บริการจัดเก็บข้อมูลแบบ object ของ AWS; bucket เป็นภาชนะสำหรับจัดกลุ่ม object",
    "S3 bucket": "ภาชนะระดับบนสุดสำหรับจัดเก็บและกำหนดสิทธิ์ให้ S3 objects",
    "Amazon VPC": "เครือข่ายเสมือนที่แยกขอบเขตบน AWS ใช้กำหนด subnet, route และ security controls",
    "VPC": "เครือข่ายเสมือนที่แยกขอบเขตบน AWS (Virtual Private Cloud)",
    "VPC endpoint": "จุดเชื่อมต่อจาก VPC ไปยังบริการ AWS หรือบริการ endpoint โดยไม่ต้องส่งผ่านอินเทอร์เน็ตสาธารณะ",
    "Amazon RDS": "บริการฐานข้อมูลเชิงสัมพันธ์แบบ managed ที่ช่วยดูแลงานติดตั้ง สำรองข้อมูล และบำรุงรักษา",
    "RDS": "บริการฐานข้อมูลเชิงสัมพันธ์แบบ managed ของ AWS",
    "Aurora": "ฐานข้อมูลเชิงสัมพันธ์ที่ AWS ออกแบบให้ทำงานร่วมกับ MySQL หรือ PostgreSQL ได้",
    "Amazon DynamoDB": "ฐานข้อมูล NoSQL แบบ key-value/document ที่ปรับขนาดและจัดการโครงสร้างพื้นฐานให้อัตโนมัติ",
    "DynamoDB": "ฐานข้อมูล NoSQL แบบ key-value/document ของ AWS",
    "Amazon Route 53": "บริการ DNS สำหรับจดทะเบียนโดเมน ตอบคำถามชื่อโดเมน และเลือกเส้นทางไปยัง endpoint",
    "Route 53": "บริการ DNS ของ AWS สำหรับจัดการชื่อโดเมนและ routing policy",
    "DNS": "ระบบแปลงชื่อโดเมน เช่น api.example.com ให้เป็นข้อมูลปลายทางอย่าง IP address",
    "Region": "พื้นที่ทางภูมิศาสตร์ของ AWS ซึ่งประกอบด้วย Availability Zones หลายแห่ง",
    "Availability Zone": "ตำแหน่งศูนย์ข้อมูลที่แยกจาก AZ อื่นภายใน Region เดียวกัน เพื่อช่วยออกแบบความทนทาน",
    "AZ": "Availability Zone หรือกลุ่มศูนย์ข้อมูลที่แยกจากกันภายใน AWS Region",
    "on-premises": "ระบบหรือศูนย์ข้อมูลที่องค์กรติดตั้งและดูแลเองนอก AWS",
    "Amazon ECS": "บริการจัดการและรัน container workload ของ AWS",
    "ECS": "บริการจัดการและรัน container workload ของ AWS (Elastic Container Service)",
    "Amazon EKS": "บริการ Kubernetes แบบ managed บน AWS",
    "EKS": "บริการ Kubernetes แบบ managed ของ AWS (Elastic Kubernetes Service)",
    "AWS Fargate": "compute engine แบบ serverless สำหรับรัน container โดยไม่ต้องจัดการ EC2 worker nodes",
    "Fargate": "compute engine แบบ serverless สำหรับ container ไม่ต้องดูแลเครื่อง EC2 เอง",
    "AWS Lambda": "บริการรันโค้ดเป็น function เมื่อเกิด event โดย AWS จัดการ server และการขยายจำนวนให้",
    "Lambda": "บริการรันโค้ดเป็น function ตาม event โดยไม่ต้องดูแล server",
    "API Gateway": "บริการสร้าง จัดการ ป้องกัน และติดตาม API ที่รับคำขอจาก client แล้วส่งต่อไปยัง backend",
    "API": "ช่องทางหรือสัญญาที่ client ใช้เรียกความสามารถและข้อมูลของระบบอื่น",
    "Amazon CloudFront": "บริการ CDN ที่ cache และส่งเนื้อหาผ่าน edge locations ใกล้ผู้ใช้",
    "CloudFront": "บริการ CDN ของ AWS สำหรับ cache และส่งเนื้อหาจาก edge locations ใกล้ผู้ใช้",
    "Amazon CloudWatch": "บริการเก็บ metrics, logs และ alarms เพื่อติดตามสถานะและตอบสนองต่อเหตุการณ์",
    "CloudWatch": "บริการติดตาม metrics/logs และสร้าง alarm สำหรับทรัพยากรและแอปพลิเคชัน",
    "Amazon CloudTrail": "บริการบันทึกเหตุการณ์การเรียก AWS API เพื่อใช้ตรวจสอบและ audit การเปลี่ยนแปลง",
    "CloudTrail": "บริการบันทึกกิจกรรมและการเรียก AWS API เพื่อการตรวจสอบย้อนหลัง",
    "AWS IAM": "บริการจัดการตัวตนและสิทธิ์เข้าถึง AWS resources",
    "IAM": "ระบบจัดการตัวตนและสิทธิ์ว่าใครหรืออะไรทำ action ใดกับ resource ได้",
    "IAM role": "ตัวตน IAM ที่รับ temporary credentials ได้โดยผู้ใช้หรือบริการที่ trust policy อนุญาต",
    "AWS KMS": "บริการสร้างและควบคุม cryptographic keys ที่ใช้เข้ารหัสและถอดรหัสข้อมูล",
    "KMS": "บริการจัดการกุญแจเข้ารหัสของ AWS (Key Management Service)",
    "AWS Organizations": "บริการจัดกลุ่มและบริหารหลาย AWS accounts พร้อมใช้ policy กับ account/OU ได้",
    "Organizations": "บริการจัดการหลาย AWS accounts เป็นองค์กรเดียวและกำหนด governance policy",
    "SCP": "Service Control Policy ใช้กำหนดขอบเขตสูงสุดของสิทธิ์ใน accounts ภายใต้ Organizations; ไม่ได้ให้สิทธิ์ด้วยตัวเอง",
    "OU": "Organizational Unit คือกลุ่มย่อยของ accounts ใน AWS Organizations สำหรับจัดโครงสร้างและรับ policy",
    "AWS Direct Connect": "การเชื่อมต่อเครือข่ายส่วนตัวจากศูนย์ข้อมูลหรือสำนักงานองค์กรไปยัง AWS",
    "Direct Connect": "ลิงก์เครือข่ายส่วนตัวระหว่างองค์กรกับ AWS",
    "Transit Gateway": "ศูนย์กลาง routing ที่เชื่อม VPCs และเครือข่ายองค์กรหลายชุดเข้าด้วยกัน",
    "NAT Gateway": "บริการแปลงที่อยู่เครือข่าย ช่วยให้ resource ใน private subnet เริ่มเชื่อมต่อ IPv4 ออกนอก subnet ได้",
    "NAT": "การแปลง network address; ในโจทย์ AWS มักหมายถึงทางออก IPv4 จาก private subnet",
    "Amazon SQS": "บริการ message queue สำหรับพักข้อความและแยกผู้ส่งออกจากผู้ประมวลผล",
    "SQS": "บริการคิวข้อความของ AWS เพื่อ decouple ผู้ส่งและผู้รับข้อความ",
    "Amazon SNS": "บริการ pub/sub สำหรับกระจาย notification ไปยัง subscriber หลายปลายทาง",
    "SNS": "บริการส่งข้อความแบบ publish/subscribe ไปยัง subscriber เช่น email, Lambda หรือ SQS",
    "EventBridge": "บริการ event bus สำหรับรับ จับคู่ และส่งต่อ events ไปยัง targets หรือ workflow",
    "AWS Step Functions": "บริการประสานลำดับงานและ state ระหว่าง AWS services ด้วย workflow",
    "Step Functions": "บริการสร้าง workflow ที่ประสานขั้นตอนและจัดการสถานะ/การลองใหม่",
    "AWS CodePipeline": "บริการจัดลำดับและประสานขั้นตอน source, build, test, approval และ deployment",
    "CodePipeline": "บริการ orchestration สำหรับ pipeline ที่เชื่อม source, build, test และ deploy",
    "AWS CodeBuild": "บริการ build และทดสอบโค้ดโดย AWS จัดการ build environment ให้",
    "CodeBuild": "บริการ compile/build/test โค้ดบน build environment ที่ AWS จัดการ",
    "AWS CodeDeploy": "บริการ automate การ deploy application ไปยัง compute targets และกำหนด traffic shifting/rollback ได้",
    "CodeDeploy": "บริการ automate deployment และควบคุมวิธี rollout หรือ rollback ของ application",
    "Jenkins": "ระบบ automation ที่นิยมใช้ทำ CI/CD เช่น build, test และเรียก deployment steps",
    "GitHub": "บริการจัดเก็บ source code ด้วย Git และทำงานร่วมกันผ่าน repository และ event integrations",
    "webhook": "HTTP callback ที่ระบบหนึ่งส่งไปยัง URL ของอีกระบบเมื่อเกิด event เช่น push commit",
    "Amazon ECR": "container image registry แบบ managed สำหรับจัดเก็บและดึง Docker/OCI images",
    "ECR": "บริการ registry ของ AWS สำหรับจัดเก็บ container images",
    "Amazon EFS": "ระบบไฟล์ NFS แบบ shared และ elastic ที่ mount ใช้ร่วมกันจากหลาย compute clients",
    "EFS": "บริการ shared file storage แบบ NFS ที่ขยายขนาดให้อัตโนมัติ",
    "Amazon FSx": "บริการ file system ที่ managed โดย AWS โดยมีตัวเลือกตาม workload และ protocol",
    "Amazon EBS": "block storage สำหรับผูกเป็น volume ให้ EC2 instances",
    "EBS": "block storage volume ที่ใช้กับ EC2 instance",
    "Amazon ElastiCache": "บริการ in-memory cache แบบ managed เช่น Redis/Valkey หรือ Memcached",
    "ElastiCache": "บริการ cache ในหน่วยความจำแบบ managed ของ AWS",
    "Amazon Redshift": "คลังข้อมูลสำหรับ analytics และ SQL queries บนข้อมูลปริมาณมาก",
    "Redshift": "บริการ data warehouse สำหรับวิเคราะห์ข้อมูลด้วย SQL",
    "Amazon Kinesis": "ชุดบริการรับและประมวลผล data streams แบบต่อเนื่อง",
    "Kinesis": "บริการรับ/ประมวลผลข้อมูลแบบ stream ต่อเนื่อง",
    "Amazon OpenSearch": "บริการค้นหาและวิเคราะห์ข้อมูล เช่น log, metrics และข้อความ",
    "OpenSearch": "ระบบค้นหาและ analytics สำหรับข้อมูลข้อความและ log",
    "AWS WAF": "ไฟร์วอลล์ระดับเว็บที่ตรวจ HTTP(S) requests ด้วย rules ก่อนถึง application",
    "WAF": "Web Application Firewall สำหรับกรองและควบคุม HTTP(S) requests",
    "AWS X-Ray": "บริการ trace คำขอผ่าน application components เพื่อช่วยวิเคราะห์ latency และข้อผิดพลาด",
    "X-Ray": "บริการ distributed tracing สำหรับติดตาม request และวิเคราะห์ปัญหาระหว่าง service",
    "AWS DMS": "บริการย้ายและจำลองข้อมูลระหว่างฐานข้อมูล โดยรองรับการโหลดครั้งแรกและ change replication",
    "DMS": "บริการ Database Migration Service สำหรับย้ายหรือ replicate ข้อมูลฐานข้อมูล",
    "AWS Glue": "บริการ integration แบบ serverless สำหรับค้นหา เตรียม และแปลงข้อมูล",
    "Glue": "บริการเตรียมและแปลงข้อมูลแบบ managed รวมถึงสร้าง data catalog",
    "Amazon Athena": "บริการ query ข้อมูลใน S3 ด้วย SQL โดยไม่ต้องจัดการ database server",
    "Athena": "บริการวิเคราะห์ข้อมูลใน S3 ด้วย SQL แบบ serverless",
    "AWS Config": "บริการบันทึก configuration history และประเมิน resources เทียบกับกฎ compliance",
    "AWS RAM": "บริการแชร์ AWS resources อย่างควบคุมได้ระหว่าง accounts หรือหน่วยงาน",
    "PrivateLink": "เทคโนโลยีเชื่อมต่อแบบ private ไปยัง service ผ่าน interface endpoint โดยไม่เปิด public internet",
    "VPC peering": "การเชื่อม VPC สองแห่งแบบ private โดยตรง; ไม่ทำหน้าที่เป็น transitive router",
    "VPN": "อุโมงค์เครือข่ายเข้ารหัสที่เชื่อม client หรือเครือข่ายเข้ากับอีกเครือข่ายผ่าน IP network",
    "Route table": "ชุดกฎที่กำหนดว่า traffic ปลายทางแต่ละช่วงจะส่งไปยัง target ใด",
    "Security group": "virtual firewall แบบ stateful ที่ควบคุม inbound/outbound traffic ของ resource",
    "Network ACL": "กฎ firewall ระดับ subnet แบบ stateless ซึ่งตรวจ inbound และ outbound แยกกัน",
    "CIDR": "รูปแบบเขียนช่วง IP address เช่น 10.0.0.0/16",
    "IP": "Internet Protocol; หมายเลขและรูปแบบที่ใช้ระบุปลายทางบนเครือข่าย IP",
    "IPv4": "Internet Protocol รุ่น 4 ใช้ address 32 บิต",
    "IPv6": "Internet Protocol รุ่น 6 ใช้ address 128 บิต",
    "HTTP": "โปรโตคอลรับส่งคำขอและผลตอบกลับระหว่าง web client กับ server",
    "HTTPS": "HTTP ที่เข้ารหัสช่องทางสื่อสารด้วย TLS",
    "TLS": "โปรโตคอลเข้ารหัสและตรวจสอบตัวตนของการสื่อสารผ่านเครือข่าย",
    "SSL": "ชื่อโปรโตคอลรุ่นเก่าที่ถูกแทนที่ด้วย TLS; เอกสารบางแห่งยังใช้เรียก TLS แบบไม่เป็นทางการ",
    "REST": "รูปแบบออกแบบ API ที่ใช้ resource และ HTTP methods เป็นหลัก",
    "SAML": "มาตรฐานแลกเปลี่ยน assertion เพื่อทำ federated identity และ single sign-on",
    "OIDC": "OpenID Connect; ชั้นยืนยันตัวตนบน OAuth 2.0 ที่ใช้ token และ identity claims",
    "SCIM": "มาตรฐาน API สำหรับ provision และจัดการข้อมูลผู้ใช้/กลุ่มระหว่างระบบ identity",
    "MFA": "การยืนยันตัวตนหลายปัจจัย โดยใช้หลักฐานมากกว่าหนึ่งประเภท",
    "SSH": "โปรโตคอลเชื่อมต่อและบริหารเครื่องระยะไกลแบบเข้ารหัส",
    "RDP": "โปรโตคอล remote desktop ที่ใช้เข้าถึงหน้าจอ Windows จากระยะไกล",
    "NFS": "โปรโตคอลแชร์ไฟล์ผ่านเครือข่ายที่ใช้แพร่หลายในระบบ Unix/Linux",
    "SMB": "โปรโตคอลแชร์ไฟล์และทรัพยากรเครือข่ายที่ใช้ทั่วไปใน Windows",
    "SFTP": "โปรโตคอลโอนไฟล์ผ่านช่องทาง SSH ที่เข้ารหัส",
    "MQTT": "โปรโตคอลส่งข้อความแบบ publish/subscribe ขนาดเล็ก นิยมใช้กับ IoT",
    "BGP": "โปรโตคอล routing ระหว่าง autonomous systems และใช้แลกเปลี่ยนเส้นทางเครือข่าย",
    "KMS key": "กุญแจเข้ารหัสที่ AWS KMS ควบคุมการใช้งานและ policy",
    "ARN": "Amazon Resource Name คือรหัสระบุ AWS resource แบบเฉพาะ รวม account/Region/resource ตามชนิดบริการ",
    "IAM policy": "เอกสาร JSON ที่ระบุ principal ทำ action ใดกับ resource ภายใต้เงื่อนไขใดได้",
    "trust policy": "ส่วนของ IAM role policy ที่กำหนดว่า principal ใดรับ role ได้",
    "AssumeRole": "การเรียก STS เพื่อรับ temporary credentials ของ IAM role ที่อนุญาตให้เรียกใช้",
    "STS": "AWS Security Token Service ใช้ออก temporary security credentials",
    "S3 object": "ข้อมูลหนึ่งรายการใน S3 ประกอบด้วยเนื้อหาและ object key ภายใน bucket",
    "object key": "ชื่อ path-like identifier ที่ใช้ระบุตำแหน่ง object ภายใน S3 bucket",
    "queue": "พื้นที่พักข้อความเพื่อให้ผู้ส่งและผู้ประมวลผลทำงานแยกเวลาและแยกภาระกันได้",
    "dead-letter queue": "คิวปลายทางสำหรับเก็บข้อความที่ประมวลผลไม่สำเร็จตามจำนวน retry ที่กำหนด",
    "cross-Region": "การทำงานหรือจำลองข้อมูลข้าม AWS Regions ซึ่งช่วยรองรับ DR/latency แต่ต้องคำนึงถึง delay และ cost",
    "cross-account": "การเข้าถึงหรือแชร์ resource ระหว่าง AWS accounts โดยใช้ policy และ trust ที่เหมาะสม",
    "RTO": "Recovery Time Objective คือเวลาสูงสุดที่ยอมให้ระบบหยุดก่อนกลับมาให้บริการ",
    "RPO": "Recovery Point Objective คือปริมาณข้อมูลย้อนหลังสูงสุดที่ยอมสูญเสียได้เมื่อกู้คืน",
    "DR": "Disaster Recovery คือแผนและกลไกกู้ระบบหลังเหตุขัดข้องรุนแรง",
    "SLA": "Service Level Agreement คือข้อตกลงระดับบริการและเงื่อนไขการให้บริการ",
    "CPU": "หน่วยประมวลผล; metric CPU utilization ใช้แสดงสัดส่วนการใช้งานกำลังประมวลผล",
    "RAM": "หน่วยความจำหลักที่ใช้เก็บข้อมูลระหว่างโปรแกรมทำงาน",
    "IOPS": "จำนวน input/output operations ต่อวินาที ใช้วัดอัตราการทำงานของ storage",
    "GB": "กิกะไบต์ หน่วยวัดปริมาณข้อมูลหรือความจุ",
    "TB": "เทราไบต์ หน่วยวัดปริมาณข้อมูลหรือความจุที่ใหญ่กว่า GB",
    "JSON": "รูปแบบข้อความสำหรับแลกเปลี่ยนข้อมูลแบบ key/value และ arrays",
    "CLI": "Command Line Interface คือเครื่องมือสั่งงานผ่านบรรทัดคำสั่ง",
    "SDK": "Software Development Kit คือชุดไลบรารีและเครื่องมือให้โปรแกรมเรียกบริการ",
    "container": "หน่วยแพ็กแอปและ dependencies ให้รันอย่างสม่ำเสมอโดยใช้ kernel ร่วมกับ host",
    "Docker image": "แพ็กเกจ immutable ที่บรรจุ filesystem และ metadata สำหรับสร้าง container",
    "GitHub webhook": "การตั้งค่า HTTP event callback จาก GitHub ไปยัง endpoint ของระบบปลายทาง",
    "webhook": "HTTP callback ที่ส่ง event เช่น push commit ไปยัง URL ของระบบปลายทาง",
    "blue/green deployment": "วิธี deploy ที่มี environment เดิมและ environment ใหม่แยกกัน แล้วค่อยย้าย traffic หลังตรวจสอบ",
    "rollback": "การย้อน deployment หรือ traffic กลับไปใช้ version/environment ที่ทำงานได้ก่อนหน้า",
    "health check": "การตรวจสัญญาณตอบสนองของ endpoint หรือ resource เพื่อพิจารณาว่ายังพร้อมให้บริการหรือไม่",
    "failover routing": "นโยบายเปลี่ยนปลายทางไปยังระบบสำรองเมื่อปลายทางหลักไม่ผ่าน health check",
    "CloudWatch alarm": "เงื่อนไขแจ้งเตือนเมื่อ metric ผ่าน threshold/เงื่อนไขที่กำหนด และอาจเรียก action ต่อ",
    "web ACL": "ชุดกฎของ AWS WAF ที่ใช้ตัดสินว่าจะ allow, block หรือจัดการ web request อย่างไร",
    "Availability Zones": "ศูนย์ข้อมูล/กลุ่มศูนย์ข้อมูลที่แยกจากกันภายใน Region เดียวกัน",
    "Regions": "พื้นที่ทางภูมิศาสตร์หลายแห่งของ AWS; แต่ละ Region แยกจากกันในเชิงบริการและข้อมูล",
    "API Gateway REST API": "ชนิด API Gateway ที่รองรับ REST API features เช่น resource/method, authorization และ API key usage plan",
    "API Gateway HTTP API": "ชนิด API Gateway ที่เน้น HTTP proxy/integration และมี feature set เรียบง่ายกว่า REST API",
    "CloudFormation": "บริการ Infrastructure as Code ที่สร้างและปรับปรุง AWS resources จาก template",
    "Amazon CloudFormation": "บริการ Infrastructure as Code ที่สร้างและจัดการ AWS resources ด้วย template",
    "CloudTrail": "บริการเก็บประวัติการเรียก AWS API เพื่อ audit ผู้เรียกและการเปลี่ยนแปลง",
    "CloudWatch Logs": "บริการเก็บ ค้นหา และตั้ง retention ให้ log จาก applications และ AWS services",
    "S3 Glacier": "กลุ่ม storage classes สำหรับเก็บข้อมูลระยะยาว โดยเวลาและค่า retrieval ขึ้นกับ class",
    "Glacier Deep Archive": "S3 storage class สำหรับข้อมูลที่แทบไม่เรียกใช้และต้องการต้นทุนจัดเก็บต่ำ โดย retrieval ใช้เวลานาน",
    "Reserved Instances": "ทางเลือกกำหนด commitment ระยะยาวเพื่อรับส่วนลดค่าใช้จ่าย compute ที่เข้าเงื่อนไข",
    "On-Demand": "รูปแบบจ่ายตามการใช้งานจริงโดยไม่ทำ commitment ล่วงหน้า",
    "Spot Instances": "กำลังประมวลผล EC2 ที่ใช้ capacity ส่วนเกินในราคาต่ำกว่า แต่ AWS อาจเรียกคืนได้",
    "Capacity Reservation": "การจอง EC2 capacity ใน Availability Zone ที่ระบุ เพื่อให้มั่นใจว่ามี capacity ใช้ได้",
    "WebSockets": "โปรโตคอลการเชื่อมต่อสองทางที่เปิดค้างไว้เพื่อส่งข้อมูล real-time ระหว่าง client/server",
    "API Gateway usage plan": "การตั้ง quota และ throttling สำหรับ API keys ที่ผูกกับ API stages",
    "throttling": "การจำกัดอัตราคำขอเพื่อป้องกันระบบรับ traffic เกินที่กำหนด",
    "CORS": "กฎ browser ที่ควบคุมว่าเว็บ origin ใดเรียก resource/API ข้าม origin ได้",
    "SSE-KMS": "การเข้ารหัส S3 ฝั่ง server โดยใช้ AWS KMS key จัดการกุญแจ",
    "SSE-S3": "การเข้ารหัส S3 ฝั่ง server โดย AWS จัดการ encryption keys ให้",
    "APIs": "พหูพจน์ของ API: ช่องทางหรือสัญญาที่ client ใช้เรียกความสามารถของระบบอื่น",
    "NoSQL": "กลุ่มฐานข้อมูลที่ไม่ยึด relational tables แบบดั้งเดิม เช่น key-value, document, graph หรือ wide-column",
    "capacity provider": "การตั้งค่า ECS ที่กำหนดแหล่ง compute capacity เช่น Fargate หรือ Auto Scaling group ให้ tasks ใช้งาน",
    "predictive scaling": "นโยบาย Auto Scaling ที่คาดการณ์โหลดจากรูปแบบย้อนหลังแล้วปรับ capacity ล่วงหน้า",
    "scheduled scaling": "นโยบาย Auto Scaling ที่ปรับ capacity ตามวันและเวลาที่กำหนดไว้ล่วงหน้า",
    "step scaling": "นโยบาย Auto Scaling ที่ปรับ capacity เป็นขั้นตามการเปลี่ยนของ CloudWatch alarm metric",
    "Gateway Load Balancer": "Load balancer สำหรับกระจาย traffic ไปยัง virtual network appliances เช่น firewall",
    "GWLB": "Gateway Load Balancer ใช้กระจาย network traffic ไปยัง virtual appliances เพื่อ inspection/ประมวลผล",
    "Geolocation routing": "นโยบาย Route 53 ที่เลือก DNS response ตามตำแหน่งทางภูมิศาสตร์ของผู้ใช้",
    "Geoproximity routing": "นโยบาย Route 53 ที่เลือก resource ตามตำแหน่งและ bias เพื่อขยาย/หดพื้นที่รับ traffic",
    "IdP": "Identity Provider คือระบบต้นทางที่ยืนยันตัวตนและออก assertion/token ให้บริการอื่น",
    "AdministratorAccess": "AWS managed IAM policy ที่ให้สิทธิ์ดูแลระบบกว้างมาก เกือบทุก action/resource",
    "PowerUserAccess": "AWS managed IAM policy ที่ให้สิทธิ์จัดการบริการส่วนใหญ่ แต่จำกัดการจัดการ IAM permissions",
    "ServiceCatalogEndUserAccess": "AWS managed IAM policy สำหรับผู้ใช้ปลายทางดูและเปิดใช้ผลิตภัณฑ์ AWS Service Catalog",
    "AES-256": "มาตรฐาน symmetric encryption แบบ AES ที่ใช้กุญแจขนาด 256 บิต",
    "CIFS": "ชื่อเดิม/ชื่อที่เกี่ยวข้องกับ SMB สำหรับแชร์ไฟล์ผ่านเครือข่าย โดยเฉพาะระบบ Windows",
    "CMDB": "Configuration Management Database คือคลังข้อมูล inventory และความสัมพันธ์ของระบบ IT",
    "EMRFS": "ตัวเชื่อมของ Amazon EMR ที่ให้ Hadoop workloads อ่าน/เขียนข้อมูลใน Amazon S3",
    "KPL": "Kinesis Producer Library ช่วยส่งข้อมูลไป Kinesis Data Streams พร้อม batching, retry และ aggregation",
    "Kafka": "แพลตฟอร์ม distributed event streaming ที่จัดเก็บ event streams และให้ consumer อ่าน",
    "MemoryDB": "Amazon MemoryDB for Redis เป็น in-memory database แบบ managed ที่รองรับ Redis-compatible API",
    "Redis": "in-memory data store ที่ใช้เป็น cache, data structure store หรือ message broker",
    "MSMQ": "Microsoft Message Queuing คือบริการ message queue ใน Windows environment",
    "FTP": "File Transfer Protocol คือโปรโตคอลโอนไฟล์เก่าที่ไม่เข้ารหัสข้อมูลโดยตัวมันเอง",
    "RADIUS": "โปรโตคอลรวมศูนย์ authentication, authorization และ accounting สำหรับ network access",
    "RAID": "วิธีรวม disk หลายลูกเพื่อเพิ่มประสิทธิภาพหรือความทนทานตามระดับ RAID",
    "OWASP": "องค์กรเผยแพร่แนวทางและรายการความเสี่ยงด้านความปลอดภัยของ web applications",
    "OAI": "Origin Access Identity คือกลไก CloudFront แบบเดิมที่จำกัด S3 origin ให้เข้าผ่าน distribution ที่กำหนด",
    "OAC": "Origin Access Control ให้ CloudFront ลงนามคำขอไป S3 origin และจำกัดสิทธิ์ผ่าน bucket policy",
    "ODBC": "มาตรฐาน interface สำหรับ application เชื่อมต่อ database ผ่าน drivers",
    "Oracle": "ระบบจัดการ relational database ของ Oracle ซึ่งสามารถรันบนบริการฐานข้อมูลที่รองรับใน AWS",
    "SQL Server": "ระบบ relational database ของ Microsoft ที่ใช้ T-SQL และรองรับบน RDS หรือ EC2",
    "Linux": "ระบบปฏิบัติการตระกูล Unix-like ที่นิยมใช้กับ server และ cloud workloads",
    "PowerShell": "ภาษา shell และ scripting ของ Microsoft สำหรับจัดการระบบและ automate งาน",
    "PHP": "ภาษาโปรแกรมที่นิยมใช้พัฒนาเว็บฝั่ง server",
    "JAR": "Java Archive คือไฟล์แพ็กเกจคลาสและ resource ของแอป Java",
    "multi-tenant": "สถาปัตยกรรมที่ระบบรองรับลูกค้าหลายราย โดยแยกข้อมูลและสิทธิ์ตาม tenant",
    "Single-AZ": "การวาง resource ใน Availability Zone เดียว ซึ่งอาจทนต่อความเสียหายได้น้อยกว่า Multi-AZ",
    "AZs": "พหูพจน์ของ Availability Zone; ตำแหน่งศูนย์ข้อมูลที่แยกกันใน Region เดียว",
    "AZ1": "ป้ายชื่อแทน Availability Zone หนึ่งแห่งในโจทย์ ไม่ใช่ชื่อ AZ จริง",
    "AZ2": "ป้ายชื่อแทน Availability Zone อีกแห่งในโจทย์ ไม่ใช่ชื่อ AZ จริง",
    "AZ3": "ป้ายชื่อแทน Availability Zone อีกแห่งในโจทย์ ไม่ใช่ชื่อ AZ จริง",
    "OUs": "พหูพจน์ของ Organizational Unit คือกลุ่ม accounts ใน AWS Organizations",
    "DS": "ตัวย่อที่ขึ้นกับบริบท; ใน AWS อาจหมายถึง Directory Service หรือ DataSync",
    "ES": "ตัวย่อที่ขึ้นกับบริบท; อาจหมายถึง Elasticsearch/OpenSearch service รุ่นเดิม",
    "FS": "File system คือระบบจัดระเบียบไฟล์และ directory บน storage",
    "LOB": "Line of Business คือหน่วยธุรกิจหรือสายงานภายในองค์กร",
    "MAC": "Media Access Control address คือรหัสที่ระบุ network interface ในระดับ link layer",
    "MAM": "Mobile Application Management คือการจัดการแอปบนอุปกรณ์พกพาขององค์กร",
    "MB": "เมกะไบต์ หน่วยวัดขนาดข้อมูล",
    "NS": "Name Server คือ DNS server ที่ให้ข้อมูล authoritative ของโดเมน",
    "INET": "ชนิด address family สำหรับ IPv4 ใน network configuration บางระบบ",
    "CAK": "Connectivity Association Key ใช้กับ MACsec บน Direct Connect เพื่อปกป้องการเชื่อมต่อ",
    "CCP": "ตัวย่อที่ขึ้นกับบริบทของโจทย์ ไม่ใช่ชื่อ AWS service ที่ระบุได้โดยลำพัง",
    "CD": "Continuous Delivery/Deployment คือแนวทาง automate การส่ง code changes ผ่าน pipeline ไปสู่ release",
    "CMS": "Content Management System คือระบบสร้าง จัดเก็บ และเผยแพร่เนื้อหา",
    "QA": "Quality Assurance คือกระบวนการตรวจคุณภาพซอฟต์แวร์และความสอดคล้องกับข้อกำหนด",
    "UI": "User Interface คือส่วนติดต่อที่ผู้ใช้ใช้ดูและสั่งงาน application",
    "VMS": "ระบบหรือกลุ่ม Virtual Machines ที่จัดการและรัน workload เสมือน",
    "DataAccessPointArn": "ฟิลด์ ARN ที่ระบุ S3 Access Point ซึ่งแยกจุดเข้าถึงและ policy จาก bucket",
    "DatabaseConnections": "CloudWatch metric ที่นับจำนวน database connections ในช่วงเวลาหนึ่ง",
    "DataOps": "แนวปฏิบัติและ automation สำหรับพัฒนา ทดสอบ และดูแล data pipelines",
    "DataSource": "แหล่งข้อมูลต้นทางที่ระบบ query หรือดึงข้อมูลมาประมวลผล",
    "DefaultTargetCapacityType": "คุณสมบัติ ECS capacity provider strategy ที่กำหนดชนิด capacity เริ่มต้นให้ task placement",
    "DependsOn": "คุณสมบัติ CloudFormation ที่ระบุลำดับ dependency ระหว่าง resources",
    "ErrorEquals": "ฟิลด์ Step Functions ที่ระบุ error names ให้ Catch หรือ Retry จัดการ",
    "GroupMaxSize": "ขีดจำกัดจำนวน instances สูงสุดของ Auto Scaling group",
    "MaxBatchSize": "จำนวนสูงสุดของ records/messages ที่ batch หนึ่งส่งให้ consumer ประมวลผล",
    "OldestInstance": "ลำดับเลือก instance ที่เก่าที่สุดใน Auto Scaling group เมื่อทำ scale-in",
    "ObjectCreated": "ชนิด S3 event ที่เกิดเมื่อสร้าง object เช่น Put, Copy หรือ multipart upload completion",
    "ProvisionedThroughputExceededException": "ข้อผิดพลาดเมื่อ request เกิน throughput ที่ provision ไว้หรือ service limit",
    "ReadProvisionedThroughputExceeded": "metric/ข้อผิดพลาดที่ระบุว่า DynamoDB reads เกิน read capacity ที่ provision",
    "RequestedRegion": "IAM global condition key สำหรับจำกัด Region ปลายทางของ AWS API request",
    "SecureTransport": "IAM/S3 condition key ที่ตรวจว่าคำขอใช้ HTTPS/TLS หรือไม่",
    "SerialNumber": "รหัส serial ที่ระบุอุปกรณ์หรือ MFA device ตามบริบทของ API",
    "StringEquals": "ตัวดำเนินการ IAM condition สำหรับตรวจว่าค่าข้อความตรงกัน",
    "StringNotEquals": "ตัวดำเนินการ IAM condition สำหรับตรวจว่าค่าข้อความไม่ตรงกัน",
    "TooManyRequestsException": "ข้อผิดพลาดเมื่อส่ง request เกิน rate limit; มักแก้ด้วย backoff และ retry",
    "TotalRequestLatency": "metric ที่วัด latency รวมของ request ตามนิยามของ AWS service นั้น",
    "TotalTargetCapacity": "ค่ารวม capacity เป้าหมายของ fleet ตาม units ที่กำหนด",
    "TRANSFERRING": "สถานะที่หมายถึงกำลังส่งข้อมูล; รายละเอียดขึ้นกับ AWS service ที่รายงานสถานะ",
    "WorkSpace": "Amazon WorkSpaces virtual desktop ที่ให้ผู้ใช้เข้าถึง desktop บน AWS",
    "AppSync": "บริการสร้าง GraphQL APIs และเชื่อม data sources พร้อม real-time features",
    "Cognito": "บริการ sign-up/sign-in, user directory และ federated identity สำหรับแอป",
    "AppStream": "บริการ stream desktop applications ไปยังผู้ใช้ผ่าน browser",
    "CodeArtifact": "บริการเก็บและแชร์ software packages/dependencies สำหรับ build pipelines",
    "CodeGuru": "บริการวิเคราะห์ code/recommendations เพื่อช่วยค้นหาข้อบกพร่องและปรับประสิทธิภาพ",
    "Amazon MQ": "บริการ message broker แบบ managed ที่รองรับ broker engines และ protocols ที่นิยมใช้",
    "Macie": "บริการค้นหาและช่วยปกป้องข้อมูลอ่อนไหวใน Amazon S3",
    "GuardDuty": "บริการตรวจจับภัยคุกคามจาก logs และ signals ของบัญชี เครือข่าย และ workloads",
    "SageMaker": "บริการสร้าง ฝึก และ deploy machine-learning models",
    "FleetWise": "บริการเก็บและจัดโครงสร้างข้อมูลจากยานพาหนะเพื่อใช้วิเคราะห์ fleet",
    "Amazon QuickSight": "บริการ business intelligence สำหรับสร้าง visualization, dashboards และรายงาน",
    "Migration Hub": "ศูนย์ติดตามความคืบหน้าการย้าย workload ไป AWS จาก migration tools หลายตัว",
    "Application Discovery Service": "บริการเก็บ inventory และ dependencies ของ server เพื่อวางแผน migration",
    "Transfer Family": "บริการ managed file transfer ผ่าน SFTP/FTPS/FTP ที่เชื่อมกับ S3 หรือ EFS",
    "Amazon WorkSpaces": "บริการ virtual desktop แบบ managed สำหรับให้ผู้ใช้เข้าถึง desktop บน AWS",
    "AI": "Artificial Intelligence คือเทคนิคให้ระบบทำงานที่ต้องอาศัยการจำแนก คาดการณ์ หรือสร้างผลลัพธ์คล้ายการใช้ความรู้",
    "AUTH": "ส่วนย่อของ authentication/authorization; หมายถึงการยืนยันตัวตนหรือการตรวจสิทธิ์ตามบริบท",
    "DevOps": "แนวปฏิบัติที่รวมการพัฒนาและปฏิบัติการเข้าด้วยกัน เพื่อส่งมอบและดูแลซอฟต์แวร์อย่างต่อเนื่อง",
    "GBps": "กิกะไบต์ต่อวินาที เป็นหน่วยอัตราการรับส่งข้อมูล",
    "GP2": "ชนิด EBS General Purpose SSD รุ่น gp2 ที่คิด performance ตามขนาด volume; รุ่นใหม่คือ gp3",
    "InstanceType": "ชื่อ field/condition key ที่ระบุชนิด EC2 instance เช่นตระกูลและขนาดเครื่อง",
    "InternalError": "ข้อผิดพลาดภายใน service; ผู้เรียกมัก retry แบบ exponential backoff เมื่อ operation ปลอดภัยต่อการ retry",
    "MiBps": "เมบิไบต์ต่อวินาที เป็นหน่วย throughput ของข้อมูล",
    "PIOPS": "Provisioned IOPS คือ storage configuration ที่กำหนดจำนวน I/O operations ต่อวินาทีไว้ล่วงหน้า",
    "PrincipalTag": "IAM condition key ที่อ้างถึง tag ของ principal ปัจจุบัน เพื่อทำ attribute-based access control",
    "ReplicaSet": "Kubernetes controller ที่รักษาจำนวน Pod replicas ให้ตรงกับจำนวนที่กำหนด",
    "ReplicaSets": "Kubernetes ReplicaSet หลายชุดที่คอยรักษาจำนวน Pod ให้ตรงตาม desired count",
    "ROS": "Robot Operating System คือชุด middleware/libraries สำหรับพัฒนา application ด้าน robotics",
    "RTC": "Real-Time Communication คือการสื่อสารที่ส่งข้อมูลโต้ตอบด้วย latency ต่ำ เช่นเสียง/วิดีโอสด",
    "SMS": "Short Message Service คือบริการส่งข้อความตัวอักษรไปยังโทรศัพท์มือถือ",
    "SnapStart": "AWS Lambda SnapStart ลดเวลา cold start โดยสร้าง snapshot ของ execution environment ในช่วง publish version",
    "SourceIp": "IAM condition key ที่ใช้ตรวจ source IP address ของคำขอที่เข้าถึง AWS service",
    "SSE-C": "S3 Server-Side Encryption with Customer-Provided Keys; client ส่ง key ไปกับ request และต้องเก็บ key เอง",
    "unit testing": "การทดสอบฟังก์ชันหรือส่วนย่อยของโปรแกรมแยกจากส่วนอื่น เพื่อเช็กผลลัพธ์ตามที่คาด",
    "static code analysis": "การตรวจ source code โดยไม่รันโปรแกรม เพื่อค้นหาปัญหา style หรือช่องโหว่ตามกฎที่กำหนด",
    "in-place deployment": "การติดตั้งเวอร์ชันใหม่ทับบน compute instances เดิม โดย instance อาจหยุดให้บริการระหว่างอัปเดต",
    "all-at-once deployment": "รูปแบบ rollout ที่อัปเดต targets ทั้งหมดในคราวเดียว จึงกระทบวงกว้างหาก deployment ล้มเหลว",
    "in-place": "การอัปเดต application บน compute instances เดิม โดยติดตั้งเวอร์ชันใหม่ทับลงไป",
    "zero downtime": "การอัปเดตระบบโดยยังให้ผู้ใช้เรียกใช้งานได้ต่อเนื่อง ไม่มีช่วงหยุดบริการตามข้อกำหนด",
    "private GitHub repository": "พื้นที่ Git repository ที่จำกัดผู้มีสิทธิ์อ่านหรือแก้ source code",
    "GitHub repository": "พื้นที่เก็บ source code และประวัติการเปลี่ยนแปลงที่จัดการด้วย Git บน GitHub",
    "Jenkins plugin for AWS CodeBuild": "ส่วนเสริมที่ให้ Jenkins เรียก build jobs บน AWS CodeBuild แทนการรันบน Jenkins agent เอง",
    "pipeline": "ลำดับขั้นตอนอัตโนมัติที่ส่ง artifact ผ่าน source, build, test, approval และ deploy",
    "build": "ขั้นตอนแปลง source code และ dependencies ให้เป็น artifact ที่พร้อมทดสอบหรือ deploy",
    "unit test": "การทดสอบส่วนย่อยของโปรแกรมแยกจากส่วนอื่นเพื่อยืนยันพฤติกรรมที่กำหนด",
    "deployment": "การนำ application version หรือ configuration ไปติดตั้งและใช้งานใน environment เป้าหมาย",
    "repository": "พื้นที่เก็บไฟล์และประวัติ version ของ source code หรือ package",
}

NOISE = {
    "amazon", "all", "am", "ap", "ap1", "aus", "bulK", "businessunit", "anycompany",
    "developmentunit", "nonprod", "solution", "true", "false", "highest", "lowest", "least",
    "most", "fewest", "largest", "fastest", "minimal", "maximize", "latest", "slatest",
    "accept", "insert", "get", "put", "post", "link", "unlink", "lock", "unlock", "text", "retain",
    "us", "ca", "hr", "it", "id", "am", "pm", "all", "one", "two", "three",
    "cioudformation", "cloudtraii", "cloudtrai", "cloudwalch", "eventbiridge", "eventbndge",
    "elastlcache", "imporvexport", "snapstar", "lNB", "lnb", "anycompany", "apl", "ats",
    "cart", "ckn", "ciso", "cio", "dba-", "dba", "dx-8", "dx-a", "dx-b", "gpu-",
    "ip-", "nfs-", "sftp-", "rest-", "api-", "ec2-", "vpc-", "net", "link", "solution",
    "ignorepublicacis", "lor",
}

ALIASES = {
    "Amazon EC2": "EC2", "Amazon RDS": "RDS", "Amazon DynamoDB": "DynamoDB",
    "Amazon API Gateway": "API Gateway", "Amazon CloudFront": "CloudFront",
    "Amazon Route 53": "Route 53", "Amazon ECS": "ECS", "Amazon EKS": "EKS",
    "Amazon VPC": "VPC", "AWS CloudFormation": "CloudFormation", "AWS CloudTrail": "CloudTrail",
    "AWS Systems Manager": "Systems Manager", "AWS IAM Identity Center": "IAM Identity Center",
    "Availability Zones": "Availability Zone", "Regions": "Region", "VPCs": "VPC",
    "S3 buckets": "S3 bucket", "S3 objects": "S3 object", "Read replicas": "Read replica",
    "Auto Scaling groups": "Auto Scaling group", "Route tables": "Route table",
    "Security Groups": "Security group", "Network ACLs": "Network ACL",
    "Interface endpoint": "Interface VPC endpoint", "Gateway endpoint": "Gateway VPC endpoint",
    "dead-letter queue": "dead-letter queue", "on-premises": "on-premises",
    "cross-Region": "cross-Region", "cross-account": "cross-account",
}

def norm(value):
    value = re.sub(r"^(aws|amazon)\s+", "", value.strip(), flags=re.I)
    value = re.sub(r"[^a-z0-9]+", "", value.lower())
    if value.endswith("ies") and len(value) > 4:
        value = value[:-3] + "y"
    elif value.endswith("s") and len(value) > 4:
        value = value[:-1]
    return value

def note_entries(notes):
    found = {}
    for note in notes.values():
        for line in note.get("shortNoteTh", "").splitlines():
            m = re.match(r"\s*[-•]\s*([^—:]+?)\s*[—:]\s*(.+)", line)
            if m:
                found.setdefault(norm(m.group(1)), m.group(2).strip())
    return found

def note_labels(notes):
    found = {}
    for note in notes.values():
        for line in note.get("shortNoteTh", "").splitlines():
            m = re.match(r"\s*[-•]\s*([^—:]+?)\s*[—:]\s*(.+)", line)
            if m:
                found.setdefault(m.group(1).strip(), m.group(2).strip())
    return found

def definition_for(term, entries):
    if term.strip().lower() in {x.lower() for x in NOISE}:
        return None
    if term in FOUNDATIONS:
        return FOUNDATIONS[term]
    alias = ALIASES.get(term)
    if alias and alias in FOUNDATIONS:
        return FOUNDATIONS[alias]
    key = norm(term)
    if key in entries:
        return entries[key]
    for label, meaning in FOUNDATIONS.items():
        if norm(label) == key:
            return meaning
    for label, meaning in entries.items():
        if key and (key in label or label in key) and min(len(key), len(label)) >= 5:
            return meaning
    # Common AWS API action names are permission identifiers, not standalone products.
    if re.match(r"^(Create|Put|Get|List|Describe|Update|Delete|Associate|Disassociate|Modify|Register|Remove|Start|Run|Send|Copy|Generate|Authorize|Assume|Invite|Move|Purchase|Refresh|Export|Import|Execute|Invoke|Attach|Detach|Enable|Disable|Tag|Untag|Set|Cancel|Complete|Add|Batch|Query|Scan|Transact|Publish|Subscribe|Receive|Respond|Update|Validate|Terminate|Stop|Reboot|Launch|Create|Grant|Revoke)[A-Z]", term):
        return "ชื่อ AWS API operation ที่ใช้ระบุการกระทำ; ใน IAM policy มักเขียนเป็น service-prefix:ActionName เพื่ออนุญาตหรือปฏิเสธการเรียก operation นั้น"
    acronym = term.upper()
    acronyms = {
        "ACL": "Access Control List คือรายการกฎที่ระบุผู้มีสิทธิ์และระดับการเข้าถึง resource",
        "AD": "Active Directory คือ directory service สำหรับจัดการผู้ใช้ กลุ่ม และการยืนยันตัวตนในองค์กร",
        "AZ": FOUNDATIONS["AZ"], "CDK": "Cloud Development Kit ใช้เขียน infrastructure definition ด้วยภาษาโปรแกรมแล้ว synthesize เป็น template",
        "CDC": "Change Data Capture คือการอ่านและส่งต่อเฉพาะการเปลี่ยนแปลงข้อมูลจากฐานข้อมูลต้นทาง",
        "CI": "Continuous Integration คือการรวม code changes บ่อยครั้งพร้อม build/test อัตโนมัติ",
        "CIDR": FOUNDATIONS["CIDR"], "CMK": "Customer-managed key คือ KMS key ที่ลูกค้าสร้างและควบคุม policy/lifecycle เอง",
        "CPU": FOUNDATIONS["CPU"], "CRR": "Cross-Region Replication คือการ replicate S3 objects ไป bucket ใน Region อื่น",
        "CORS": FOUNDATIONS["CORS"], "CSV": "Comma-Separated Values คือรูปแบบตารางข้อความที่คั่นแต่ละค่าด้วย comma",
        "CVE": "Common Vulnerabilities and Exposures คือรหัสอ้างอิงช่องโหว่ซอฟต์แวร์ที่เผยแพร่สู่สาธารณะ",
        "DB": "Database คือระบบจัดเก็บและจัดการข้อมูลให้ค้นหา/ปรับปรุงได้", "DBA": "Database Administrator คือผู้ดูแลฐานข้อมูล",
        "DHCP": "โปรโตคอลแจก network configuration เช่น IP address ให้เครื่องในเครือข่าย",
        "DLM": "Data Lifecycle Manager ใช้ automate lifecycle ของ EBS snapshots และ AMIs ตาม policy",
        "DR": FOUNDATIONS["DR"], "DX": FOUNDATIONS["Direct Connect"], "EFA": "Elastic Fabric Adapter คือ network interface สำหรับ HPC workloads ที่ต้องการการสื่อสารประสิทธิภาพสูง",
        "ELB": "Elastic Load Balancing กระจายคำขอไปยัง targets หลายตัวและตรวจสุขภาพปลายทาง",
        "EMR": "บริการ managed cluster สำหรับ big data frameworks เช่น Apache Spark",
        "ENI": "Elastic Network Interface คือ virtual network card ที่ผูกกับ AWS resource",
        "ETL": "Extract, Transform, Load คือขั้นตอนดึง แปลง และนำข้อมูลเข้าเป้าหมาย",
        "FIFO": "First In, First Out คือคิวที่รักษาลำดับข้อความตามข้อกำหนดของบริการ",
        "GB": FOUNDATIONS["GB"], "GBps": "กิกะไบต์ต่อวินาที เป็นหน่วยอัตราการรับส่งข้อมูล",
        "HDD": "Hard Disk Drive คือสื่อจัดเก็บข้อมูลแบบจานหมุน",
        "HDFS": "Hadoop Distributed File System คือระบบไฟล์กระจายสำหรับชุดข้อมูลขนาดใหญ่",
        "HPC": "High Performance Computing คือการประมวลผลสมรรถนะสูง มักใช้ cluster และเครือข่าย latency ต่ำ",
        "HTML": "ภาษามาร์กอัปที่ใช้กำหนดโครงสร้างเนื้อหาบนเว็บ", "HTTP": FOUNDATIONS["HTTP"], "HTTPS": FOUNDATIONS["HTTPS"],
        "IA": "Infrequent Access คือ storage class สำหรับข้อมูลที่เรียกใช้น้อยและคิดค่าจัดเก็บ/เรียกคืนตามเงื่อนไข",
        "ID": "รหัสระบุรายการหรือ resource; ความหมายเฉพาะขึ้นกับบริบทของโจทย์",
        "IDE": "Integrated Development Environment คือโปรแกรมรวม editor, debugger และเครื่องมือพัฒนา",
        "IOPS": FOUNDATIONS["IOPS"], "IP": FOUNDATIONS["IP"], "IPv4": FOUNDATIONS["IPv4"], "IPv6": FOUNDATIONS["IPv6"],
        "JSON": FOUNDATIONS["JSON"], "JWT": "JSON Web Token คือ token รูปแบบมาตรฐานที่บรรจุ claims และอาจมีลายเซ็นตรวจสอบความถูกต้อง",
        "KB": "กิโลไบต์ หน่วยวัดขนาดข้อมูล", "KMS": FOUNDATIONS["KMS"], "MFA": FOUNDATIONS["MFA"],
        "MiBps": "เมบิไบต์ต่อวินาที เป็นหน่วย throughput ของข้อมูล", "ML": "Machine Learning คือวิธีสร้างแบบจำลองให้เรียนรู้รูปแบบจากข้อมูล",
        "MQ": "Message Queue คือคิวพักข้อความเพื่อแยกการทำงานของ producer และ consumer",
        "MSK": "Amazon Managed Streaming for Apache Kafka คือบริการ Kafka แบบ managed บน AWS",
        "NAS": "Network Attached Storage คือที่เก็บไฟล์ที่แชร์ผ่านเครือข่าย",
        "NACL": FOUNDATIONS["Network ACL"], "NAT": FOUNDATIONS["NAT"], "NFS": FOUNDATIONS["NFS"], "NoSQL": "กลุ่มฐานข้อมูลที่ไม่จำกัดตารางสัมพันธ์แบบดั้งเดิม เช่น key-value, document, graph หรือ wide-column",
        "OCR": "Optical Character Recognition คือการแปลงภาพตัวอักษรเป็นข้อความที่ค้นหา/ประมวลผลได้",
        "OLAP": "Online Analytical Processing คือการ query/สรุปข้อมูลหลายมิติสำหรับงานวิเคราะห์",
        "ORC": "รูปแบบไฟล์ columnar สำหรับจัดเก็บและ query ข้อมูล analytics อย่างมีประสิทธิภาพ",
        "OU": FOUNDATIONS["OU"], "PAN": "Primary Account Number คือหมายเลขบัตรชำระเงินที่ถือเป็นข้อมูลอ่อนไหว",
        "PB": "เพตะไบต์ หน่วยความจุข้อมูลขนาดใหญ่", "PGP": "ระบบเข้ารหัสและลงลายมือชื่อแบบ public-key ที่มักใช้กับการเข้ารหัสไฟล์",
        "POSIX": "มาตรฐาน interface/พฤติกรรมของระบบปฏิบัติการ Unix-like รวมถึง semantics ของ file system",
        "RAM": FOUNDATIONS["RAM"], "RDP": FOUNDATIONS["RDP"], "RI": "Reserved Instance คือ commitment การใช้ compute ระยะยาวเพื่อรับส่วนลดตามเงื่อนไข",
        "RTO": FOUNDATIONS["RTO"], "RPO": FOUNDATIONS["RPO"], "RSA": "อัลกอริทึม public-key cryptography สำหรับเข้ารหัสหรือลงลายมือชื่อ",
        "S3": FOUNDATIONS["S3"], "SAML": FOUNDATIONS["SAML"], "SAN": "Storage Area Network คือเครือข่ายเฉพาะสำหรับเชื่อม storage แบบ block ให้ servers",
        "SDK": FOUNDATIONS["SDK"], "SES": "Amazon Simple Email Service คือบริการส่งอีเมลผ่าน API หรือ SMTP",
        "SFTP": FOUNDATIONS["SFTP"], "SLA": FOUNDATIONS["SLA"], "SMTP": "โปรโตคอลส่งอีเมลระหว่าง client และ mail servers",
        "SNMP": "โปรโตคอลติดตามและจัดการอุปกรณ์เครือข่าย", "SQL": "Structured Query Language คือภาษาสำหรับ query และจัดการข้อมูล relational database",
        "SSD": "Solid State Drive คืออุปกรณ์จัดเก็บข้อมูลแบบ flash memory", "SSE": "Server-Side Encryption คือการเข้ารหัสข้อมูลโดยบริการปลายทาง เช่น S3",
        "SSH": FOUNDATIONS["SSH"], "SSL": FOUNDATIONS["SSL"], "SSM": "AWS Systems Manager คือบริการปฏิบัติการและจัดการทรัพยากร AWS แบบรวมศูนย์",
        "STS": FOUNDATIONS["STS"], "TB": FOUNDATIONS["TB"], "TCO": "Total Cost of Ownership คือค่าใช้จ่ายรวมตลอดอายุการใช้งาน รวมทั้งบริการและงานปฏิบัติการ",
        "TLS": FOUNDATIONS["TLS"], "URL": "Uniform Resource Locator คือที่อยู่ที่ระบุตำแหน่ง resource และวิธีเข้าถึง",
        "VIF": "Virtual Interface ของ Direct Connect ใช้เชื่อม private/public AWS services หรือ transit gateway ตามชนิด interface",
        "VM": "Virtual Machine คือเครื่องคอมพิวเตอร์จำลองที่รันระบบปฏิบัติการและ workload แยกจากเครื่องจริง",
        "WAF": FOUNDATIONS["WAF"], "WAN": "Wide Area Network คือเครือข่ายที่เชื่อมสถานที่ห่างไกลหลายแห่ง",
        "XML": "รูปแบบ markup สำหรับแทนข้อมูลแบบมีโครงสร้างด้วย tags",
    }
    if acronym in acronyms:
        return acronyms[acronym]
    # Product names whose glossary entry is described under a longer spelling.
    for label, meaning in FOUNDATIONS.items():
        if norm(label) == key or norm(label).endswith(key) and len(key) >= 4:
            return meaning
    # Keep the glossary tied to the actual exam context instead of displaying an unexplained list.
    if re.search(r"(App|Amazon|AWS|Cloud|Code|Elastic|Route|Security|Systems|Storage|Transfer|Migration|QuickSight|WorkSpaces|GuardDuty|Macie|SageMaker|Cognito|AppSync|FleetWise|Firehose|Glacier|OpenSearch|Redshift|Aurora|ElastiCache|Kinesis|Inspector|OpsCenter|Beanstalk|WorkLink)", term):
        return f"{term} เป็นชื่อบริการหรือฟีเจอร์ใน AWS; ใช้ตามหน้าที่เฉพาะของบริการนั้นในบริบทของโจทย์นี้ และดูคำอธิบายเฉลยประกอบ"
    return None

def main():
    notes = {}
    # Read only numbered source chunks. study-notes.json is a generated aggregate.
    for path in DATA.glob("study-notes-[0-9]*.json"):
        notes.update(json.loads(path.read_text(encoding="utf-8")))
    entries = note_entries(notes)
    labels = note_labels(notes)
    questions = json.loads((DATA / "questions.json").read_text(encoding="utf-8"))
    all_terms = sorted({term for q in questions for term in q["study"].get("sourceTermsEn", [])}, key=str.casefold)
    catalog_terms = sorted(set(all_terms) | set(labels) | set(FOUNDATIONS), key=lambda term: (-len(term), term.casefold()))
    ignored_terms = {term.lower() for term in NOISE}
    definitions = {}
    missing = []
    for term in catalog_terms:
        if term.lower() in ignored_terms:
            continue
        definition = FOUNDATIONS.get(term) or labels.get(term) or definition_for(term, entries)
        if definition:
            definitions[term] = definition
        elif term.lower() not in {x.lower() for x in NOISE}:
            missing.append(term)
    definition_by_norm = {norm(term): meaning for term, meaning in definitions.items()}
    term_patterns = [(term, re.compile(rf"(?<![A-Za-z0-9]){re.escape(term)}s?(?![A-Za-z0-9])", re.I))
                     for term in catalog_terms if len(term) > 2 and term.lower() not in ignored_terms]
    for q in questions:
        study = q.get("study", {})
        glossary = []
        seen = set()
        english = " ".join([q.get("stem", ""), *(option.get("text", "") for option in q.get("options", []))])
        matched_terms = [term for term, pattern in term_patterns if pattern.search(english)]
        terms = sorted(set(study.get("sourceTermsEn", [])) | set(matched_terms), key=lambda term: (-len(term), term.casefold()))
        study["sourceTermsEn"] = terms
        for term in terms:
            if term.lower() in ignored_terms:
                continue
            display_term = "AWS" if term.casefold() == "aws" else term
            key = norm(display_term)
            canonical_foundation = next(
                (label for label in FOUNDATIONS if label.casefold() == term.casefold()), None
            )
            meaning = (
                FOUNDATIONS[canonical_foundation]
                if canonical_foundation
                else definitions.get(term) or definition_by_norm.get(key)
            )
            if key in seen or not meaning:
                continue
            seen.add(key)
            glossary.append({"term": display_term, "meaning": meaning})
        study["sourceGlossaryTh"] = glossary
        notes[str(q["id"])] = study
    # Preserve the original chunk files so the parser and future edits keep a single source of truth.
    for path in DATA.glob("study-notes-*.json"):
        chunk = json.loads(path.read_text(encoding="utf-8"))
        for qid in list(chunk):
            if qid in notes:
                chunk[qid] = notes[qid]
        path.write_text(json.dumps(chunk, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (DATA / "study-notes.json").write_text(json.dumps(notes, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Glossary terms covered: {len(definitions)} / {len(all_terms)} detected; questions: {len(questions)}")
    print(f"Questions with at least one glossary entry: {sum(bool(q['study']['sourceGlossaryTh']) for q in questions)} / {len(questions)}")
    print("Unresolved non-noise terms:", ", ".join(missing))

if __name__ == "__main__":
    main()
