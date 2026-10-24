#!/usr/bin/env python3
"""Repair mixed-language/OCR-corrupted Thai study notes against the source bank."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

# Full option translations for entries where the previous translation left clauses
# in English or corrupted service names. AWS product names and configuration values
# stay in English so they remain searchable and technically precise.
OPTION_FIXES = {
    (9, "E"): "สร้าง replication group สำหรับ ElastiCache for Redis cluster แล้วกำหนดให้ cluster ใช้ Auto Scaling group ที่มีความจุขั้นต่ำสอง instances",
    (9, "F"): "สร้าง replication group สำหรับ ElastiCache for Redis cluster แล้วเปิดใช้ Multi-AZ บน cluster",
    (15, "C"): "สร้าง authorization เพื่อเชื่อมโยง private hosted zone ในบัญชี A กับ VPC ใหม่ในบัญชี B",
    (36, "B"): "สร้าง AWS Lambda function เพื่อคัดลอก objects จาก S3 bucket ใน us-east-1 ไปยัง S3 bucket ใน Region ที่สอง เรียกใช้ Lambda function ทุกครั้งที่มีการเขียน object ลง bucket ใน us-east-1 จากนั้นตั้งค่า Amazon CloudFront distribution ให้มี origin group ซึ่งประกอบด้วย S3 bucket ทั้งสองเป็น origins",
    (58, "D"): "สร้าง image จาก instance แล้วเปิด EC2 instance ใหม่จาก image นั้น ผูก role ที่มีสิทธิ์เขียนข้อมูลลง Amazon S3 ให้ instance ใหม่ จากนั้นเรียกใช้คำสั่งเพื่อคัดลอกข้อมูลไปยัง Amazon S3",
    (69, "C"): "สร้าง VPC ใน us-east-1 และอีก VPC ใน us-west-1 ใน VPC ของ us-east-1 ให้สร้าง Application Load Balancer (ALB) ที่ครอบคลุมหลาย Availability Zones และสร้าง Auto Scaling group เพื่อกระจาย EC2 instances ไปยัง Availability Zones เหล่านั้น จากนั้นวาง Auto Scaling group ไว้หลัง ALB ทำการตั้งค่าแบบเดียวกันใน VPC ของ us-west-1 แล้วสร้าง Route 53 hosted zone พร้อม record แยกสำหรับ ALB แต่ละตัว เปิด health checks และกำหนด failover routing policy ให้แต่ละ record",
    (70, "D"): "สร้าง organization ใน AWS Organizations และเปิดใช้ all features จากนั้นสร้างและกำหนดค่า AD Connector เพื่อเชื่อมกับ on-premises Active Directory ของบริษัท ตั้งค่า IAM Identity Center ให้ใช้ AD Connector เป็น identity source สร้าง permission sets แล้ว map กับกลุ่มที่มีอยู่ใน Active Directory ของบริษัท",
    (123, "B"): "สร้าง Direct Connect gateway และ transit gateway ในบัญชีเครือข่ายส่วนกลาง แล้วเชื่อม transit gateway กับ Direct Connect gateway โดยใช้ transit VIF",
    (125, "F"): "สร้าง RDS for MySQL read replica",
    (168, "C"): "สร้าง AWS Control Tower landing zone ใหม่ใน management account ของบริษัท แล้วเพิ่ม production account และ development account ไปยัง OU ที่ตรงกันตามลำดับ",
    (168, "E"): "สร้าง guardrail จาก management account เพื่อตรวจจับการเข้ารหัส EBS",
    (168, "F"): "สร้าง guardrail สำหรับ production OU เพื่อตรวจจับการเข้ารหัส EBS",
    (169, "A"): "กำหนดให้ EC2 instances ใช้ AWS Elastic Disaster Recovery สร้าง cross-Region read replica สำหรับ RDS DB instance สร้าง ALB ใน AWS Region ที่สอง สร้าง AWS Global Accelerator endpoint และเชื่อม endpoint กับ ALB จากนั้นปรับ DNS records ให้ชี้ไปยัง Global Accelerator endpoint",
    (169, "B"): "กำหนดให้ EC2 instances ใช้ Amazon Data Lifecycle Manager (Amazon DLM) เพื่อถ่าย snapshot ของ EBS volumes ตั้งค่า RDS automated backups และจำลอง backups ไปยัง AWS Region ที่สอง สร้าง ALB ใน Region ที่สอง สร้าง AWS Global Accelerator endpoint และเชื่อม endpoint กับ ALB จากนั้นปรับ DNS records ให้ชี้ไปยัง Global Accelerator endpoint",
    (169, "C"): "สร้าง backup plan ใน AWS Backup สำหรับ EC2 instances และ RDS DB instance ตั้งค่าให้จำลอง backups ไปยัง AWS Region ที่สอง แล้วสร้าง ALB ใน Region ที่สอง วาง Amazon CloudFront distribution ไว้หน้า ALB และปรับ DNS records ให้ชี้ไปยัง CloudFront",
    (169, "D"): "กำหนดให้ EC2 instances ใช้ Amazon Data Lifecycle Manager (Amazon DLM) เพื่อถ่าย snapshot ของ EBS volumes สร้าง cross-Region read replica สำหรับ RDS DB instance สร้าง ALB ใน AWS Region ที่สอง สร้าง AWS Global Accelerator endpoint และเชื่อม endpoint กับ ALB",
    (191, "B"): "deploy application containers ด้วย Amazon Elastic Container Service (Amazon ECS) โดยใช้ Fargate launch type และใช้ Amazon FSx for Lustre เป็น shared storage ระบุ file system ID, container mount point และ authorization IAM role ของ FSx for Lustre ไว้ใน ECS task definition",
    (222, "D"): "สร้าง alarm สำหรับ custom metric ใน Amazon CloudWatch ให้ครอบคลุม failure scenarios แล้วกำหนดให้ alarm เผยแพร่ข้อความไปยัง Amazon Simple Notification Service (Amazon SNS) topic",
    (238, "E"): "สร้าง snapshot lifecycle policy ใน Amazon Data Lifecycle Manager (Amazon DLM) ให้สอดคล้องกับข้อกำหนดการเก็บรักษาแต่ละข้อ",
    (258, "C"): "สร้าง static website สำหรับอัปโหลดไฟล์สื่อ เก็บ static assets ใน Amazon S3 ใช้ AWS AppSync สร้าง API และใช้ AWS Lambda resolvers อัปโหลดไฟล์สื่อไปยัง Amazon S3 ใช้ Amazon Cognito ยืนยันตัวตนผู้ใช้",
    (267, "C"): "สร้าง AWS CodeBuild project ใหม่เพื่อสร้าง AMI ที่มี code เวอร์ชันใหม่ กำหนดให้ CodeBuild ปรับ launch template ของ Auto Scaling group ให้ใช้ AMI ใหม่นี้ แล้วสั่ง Amazon EC2 Auto Scaling ทำ instance refresh",
    (303, "B"): "สร้าง RSA key pair สำหรับ data-handing microservice โดยเฉพาะ อัปโหลด public key ไปยัง CloudFront distribution สร้าง field-level encryption profile และ configuration แล้วเพิ่ม configuration นี้ให้กับ CloudFront cache behavior",
    (307, "A"): "สร้าง private repository ใน Amazon ECR แล้วกำหนด permissions policy ให้ repository อนุญาตเฉพาะ ECR operations ที่จำเป็น ใส่เงื่อนไขให้อนุญาต operations เมื่อค่า aws:PrincipalOrgID condition key ตรงกับ ID ขององค์กรบริษัท เพิ่ม lifecycle rule เพื่อลบ untagged images ที่เกินจำนวนห้ารายการ",
    (307, "C"): "สร้าง private repository ใน Amazon ECR พร้อม permissions policy ที่มีเฉพาะ ECR operations ที่จำเป็น และเงื่อนไขอนุญาต operations สำหรับ account IDs ทั้งหมดในองค์กร ตั้ง Amazon EventBridge rule ให้ทำงานทุกวันเพื่อเรียก AWS Lambda function สำหรับลบ untagged images ที่เกินจำนวนห้ารายการ",
    (314, "B"): "สร้างกลุ่ม ENIs ขอไฟล์ license จากผู้ขายสำหรับกลุ่มนี้ แล้วเก็บไฟล์ license ไว้บน Amazon EC2 instance สร้าง AMI จาก instance และใช้ AMI นี้กับ EC2 instances ที่สร้างในอนาคตทั้งหมด",
    (324, "B"): "สร้าง Amazon DynamoDB tables ใหม่สำหรับแอปพลิเคชันโดยใช้ on-demand capacity แล้วใช้ gateway VPC endpoint สำหรับ DynamoDB เพื่อเชื่อมต่อกับ tables",
    (334, "A"): "สร้าง organization ใน AWS Organizations และสร้าง SCP เดียวเพื่อกำหนดสิทธิ์แบบ least privilege ให้ทุก account สร้าง OU เดียวสำหรับทุก account ตั้ง IAM identity provider เพื่อ federation กับ on-premises AD FS server ตั้ง central logging account พร้อมกระบวนการให้บริการที่สร้าง logs ส่ง log events มายัง account ส่วนกลาง แล้วเปิด AWS Config ใน account ส่วนกลางพร้อม conformance packs สำหรับทุก account",
    (343, "D"): "สร้าง client certificate สำหรับ API Gateway แล้วแจกจ่าย certificate ให้ AWS users และ roles ที่ต้องเข้าถึง endpoint กำหนดให้ API caller ส่ง client certificate เมื่อติดต่อ endpoint และใช้ Amazon CloudWatch trace กับวิเคราะห์ user requests ที่ส่งไปยัง API Gateway",
    (361, "B"): "สร้าง NLB ใน us-east-1 และสร้าง IP target group ที่ใช้ IP addresses ของ instances ใน eu-west-2 ซึ่งโฮสต์ SaaS service ตั้งค่า PrivateLink endpoint service ให้ใช้ NLB ใน us-east-1 แล้วอนุญาต AWS accounts ที่ระบุให้เชื่อมต่อกับ SaaS service",
    (425, "B"): "สร้าง S3 bucket สำหรับแอปพลิเคชัน แล้วคัดลอกข้อมูลจาก on-premises storage ไปยัง S3 bucket",
    (435, "B"): "สร้าง CloudFormation stack set ที่สร้าง VPC แล้วใช้ stack set เพื่อนำ VPC เข้าไปจัดการใน stack",
    (435, "D"): "สร้าง CloudFormation template ใหม่ที่สร้าง VPC แล้วใช้ AWS Serverless Application Model (AWS SAM) CLI เพื่อนำ VPC เข้าไปจัดการ",
    (449, "A"): "สั่งอุปกรณ์ AWS Snowball Edge Compute Optimized และเชื่อมต่ออุปกรณ์เข้ากับเครือข่ายท้องถิ่น ตั้งค่า AWS DataSync โดยระบุชื่อ target bucket แล้วถ่ายโอนข้อมูลผ่าน NFS ไปยังอุปกรณ์ เมื่อการทดลองเสร็จ ให้นำอุปกรณ์ส่งคืน AWS เพื่อโหลดข้อมูลเข้า Amazon S3",
    (449, "C"): "สั่งอุปกรณ์ AWS Snowcone พร้อม Amazon Linux 2 AMI แล้วเชื่อมต่ออุปกรณ์กับเครือข่ายท้องถิ่น เปิด Amazon EC2 instance บนอุปกรณ์ ติดตั้งและกำหนดค่า FTP server บน instance จากนั้นตั้งค่า sensors ให้อัปโหลดข้อมูลมายัง instance เมื่อการทดลองเสร็จ ให้นำอุปกรณ์ส่งคืน AWS เพื่อโหลดข้อมูลเข้า Amazon S3",
    (449, "D"): "สั่งอุปกรณ์ AWS Snowcone และเชื่อมต่อกับเครือข่ายท้องถิ่น กำหนดให้อุปกรณ์ใช้ Amazon FSx แล้วตั้งค่า sensors ให้อัปโหลดข้อมูลมายังอุปกรณ์ กำหนด AWS DataSync บนอุปกรณ์ให้ sync ข้อมูลที่อัปโหลดกับ Amazon S3 bucket เมื่อนำอุปกรณ์ส่งคืน AWS ข้อมูลจะถูกโหลดเป็น Amazon Elastic Block Store (Amazon EBS) volume",
    (453, "A"): "สร้าง IAM role ใหม่และ backup plan ใหม่ ใช้ IAM role นี้สร้าง backups และปรับ KMS key policy เพื่ออนุญาตให้ role ใช้ key ได้ จากนั้นกำหนดตาราง backup ของ file system ทุกชั่วโมง",
    (453, "B"): "สร้าง backup plan ใหม่ ปรับ KMS key policy เพื่ออนุญาตให้ AWSServiceRoleForBackup IAM role ใช้ key แล้วกำหนด custom cron expression ให้สำรอง file system ทุก 30 นาที",
    (456, "C"): "สร้าง AWS Batch compute environment ที่มีทั้ง Amazon EC2 On-Demand Instances และ Spot Instances แล้วกำหนด allocation strategy ของ Spot Instances เป็น SPOT_CAPACITY_OPTIMIZED",
    (456, "D"): "ใช้ Amazon Elastic Kubernetes Service (Amazon EKS) รัน processing jobs โดยใช้ managed node groups ที่ประกอบด้วยทั้ง Amazon EC2 On-Demand Instances และ Spot Instances",
    (459, "A"): "สร้าง IAM SAML 2.0 identity provider (IdP) ใน AWS Identity and Access Management (IAM) สร้าง IAM role ใหม่พร้อม trust policy ที่อนุญาต sts:AssumeRole API call ผูก IAM policy เดิมกับ role ใหม่นี้ แล้วกำหนดค่า GitHub ให้ใช้ SAML authentication สำหรับ pipeline",
    (471, "A"): "deploy Gateway Load Balancer ในบัญชีเครือข่ายส่วนกลาง แล้วตั้ง endpoint service ที่ใช้ AWS PrivateLink",
    (471, "B"): "deploy Network Load Balancer ในบัญชีเครือข่ายส่วนกลาง แล้วตั้ง endpoint service ที่ใช้ AWS PrivateLink",
    (471, "D"): "สร้าง Auto Scaling group กำหนด AWS Launch Wizard deployment ให้ใช้ script ใหม่เป็น user data เพื่อกำหนดค่า firewall appliances แล้วสร้าง target group ที่ใช้ IP target type",
    (471, "E"): "สร้าง VPC endpoints ในแต่ละ member account แล้วปรับ route tables ให้ชี้ไปยัง VPC endpoints เหล่านั้น",
    (471, "F"): "สร้าง VPC endpoints ในบัญชีเครือข่ายส่วนกลาง แล้วปรับ route tables ในแต่ละ member account ให้ชี้ไปยัง VPC endpoints เหล่านั้น",
    (472, "D"): "สร้าง failover routing policy ใน Route 53 สำหรับ database DNS record แล้วกำหนด primary และ secondary endpoints ให้ชี้ไปยัง endpoints ในแต่ละ Region",
    (507, "A"): "สร้าง AWS Lambda function เพื่ออัปเดต Amazon DynamoDB table ด้วยราคาใหม่ทุกครั้งที่ไฟล์ราคาถูกแก้ไข แล้วปรับ ticketing service ให้ค้นหาราคาจาก DynamoDB",
    (514, "C"): "สร้าง AWS Lambda function ที่ติดตามการกำหนดเส้นทาง client ไปยัง Regions",
}

STEM_FIXES = {
    468: "บริษัทติดตั้ง workloads ใน AWS หลายบัญชี แต่ละบัญชีมี VPC ซึ่งเผยแพร่ VPC Flow Logs เป็นไฟล์ข้อความไปยัง Amazon S3 bucket ส่วนกลาง และบีบอัดแต่ละไฟล์ด้วย gzip บริษัทต้องเก็บ log files ไว้โดยไม่มีกำหนด วิศวกรความปลอดภัยใช้ Amazon Athena query VPC Flow Logs เป็นครั้งคราว แต่ประสิทธิภาพ query ลดลงเมื่อจำนวน logs เพิ่มขึ้น Solutions Architect ต้องปรับปรุงประสิทธิภาพการวิเคราะห์ logs พร้อมลดพื้นที่จัดเก็บที่ VPC Flow Logs ใช้ วิธีใดให้ประสิทธิภาพดีขึ้นมากที่สุด?",
    77: "Example Corp. มีศูนย์ข้อมูล on-premises และ VPC ชื่อ VPC A อยู่ใน AWS account ของ Example Corp. เครือข่าย on-premises เชื่อมต่อกับ VPC A ผ่าน AWS Site-to-Site VPN และเซิร์ฟเวอร์ภายในองค์กรเข้าถึง VPC A ได้ถูกต้องแล้ว Example Corp. เพิ่งซื้อ AnyCompany ซึ่งมี VPC ชื่อ VPC B โดยเครือข่ายทั้งหมดไม่มีช่วง IP address ซ้ำกัน Example Corp. ทำ VPC peering ระหว่าง VPC A กับ VPC B แล้ว บริษัทต้องการให้เซิร์ฟเวอร์ on-premises เชื่อมต่อไปยัง VPC B โดยตั้งค่า network ACL และ security groups ถูกต้องแล้ว ควรเลือกวิธีใดโดยใช้ภาระงานปฏิบัติการน้อยที่สุด?",
    449: "บริษัทต้องเก็บข้อมูลจากการทดลองในพื้นที่ห่างไกลที่ไม่มีอินเทอร์เน็ต ระหว่างการทดลอง เซ็นเซอร์ที่เชื่อมต่อกับเครือข่ายท้องถิ่นจะสร้างข้อมูลรูปแบบเฉพาะของบริษัท 6 TB ตลอดหนึ่งสัปดาห์ เซ็นเซอร์กำหนดให้อัปโหลดไฟล์ข้อมูลไปยัง FTP server เป็นระยะได้ แต่ตัวเซ็นเซอร์ไม่มี FTP server ของตนเองและไม่รองรับโปรโตคอลอื่น บริษัทต้องรวบรวมข้อมูลไว้ส่วนกลางและย้ายไปยัง object storage ใน AWS Cloud ให้เร็วที่สุดหลังจบการทดลอง วิธีใดตอบโจทย์?",
    453: "บริษัทจัดเก็บและจัดการเอกสารใน file system ของ Amazon Elastic File System (Amazon EFS) โดยเข้ารหัส file system ด้วย AWS Key Management Service (AWS KMS) key และ mount file system นี้กับ Amazon EC2 instance ที่รันซอฟต์แวร์เฉพาะของบริษัท บริษัทเปิด automatic backups สำหรับ file system แล้ว โดย backups ใช้ AWS Backup default backup plan Solutions Architect ต้องทำให้กู้คืนเอกสารที่ถูกลบได้ภายใน RPO 100 นาที วิธีใดตอบโจทย์?",
    456: "บริษัทต้องรันงาน batch processing จำนวนมากกับข้อมูลใน Amazon S3 bucket งานเหล่านี้เป็น simulation และผลลัพธ์ไม่จำเป็นต้องได้ทันที กระบวนการจึงทนต่อการหยุดชะงักได้ แต่ละ job ต้องประมวลผลข้อมูลขนาด 15–20 GB จาก S3 bucket บริษัทจะเก็บผลลัพธ์ของ jobs ไว้ใน Amazon S3 bucket อีกแห่งเพื่อนำไปวิเคราะห์ต่อ วิธีใดคุ้มค่าที่สุด?",
    471: "บริษัทใช้ AWS Organizations และรัน firewall appliances สองตัวใน centralized networking account แต่ละตัวทำงานบน Amazon EC2 instance ที่ตั้งค่า high availability ด้วยตนเอง Transit gateway เชื่อม VPC ใน centralized networking account กับ VPCs ของ member accounts firewall appliance แต่ละตัวใช้ static private IP address เพื่อ route traffic จาก member accounts ออกอินเทอร์เน็ต เหตุการณ์ล่าสุดเกิดจาก script ที่ตั้งค่าผิดและสั่ง terminate firewall appliances ทั้งสอง ระหว่างสร้างขึ้นใหม่ บริษัทเขียน script สำหรับตั้งค่า appliances ตอนเริ่มทำงาน บริษัทต้องการปรับปรุงการติดตั้งให้ทันสมัยและรองรับการ scale out เมื่อ traffic เพิ่มขึ้น แต่ยังต้องใช้ firewall appliances ตามนโยบายองค์กร ผู้ผลิตยืนยันว่า firewall code รุ่นล่าสุดทำงานร่วมกับ AWS services ได้ทั้งหมด ควรใช้ขั้นตอนใดบ้างให้คุ้มค่าที่สุด? (เลือกสามข้อ)",
}

OPTION_FIXES.update({
    (468, "A"): "สร้าง AWS Lambda function เพื่อคลายการบีบอัดไฟล์ gzip แล้วบีบอัดใหม่ด้วย bzip2 จากนั้น subscribe Lambda function กับ S3 event notification ชนิด s3:ObjectCreated:Put ของ bucket",
    (468, "B"): "เปิด S3 Transfer Acceleration ให้ bucket และสร้าง S3 Lifecycle configuration เพื่อย้ายไฟล์ไปยัง S3 Intelligent-Tiering ทันทีหลังอัปโหลด",
    (468, "C"): "ปรับ VPC Flow Logs configuration ให้จัดเก็บไฟล์เป็น Apache Parquet และกำหนด partition รายชั่วโมงสำหรับ log files",
    (468, "D"): "สร้าง Athena workgroup ใหม่โดยไม่กำหนด data usage control limits แล้วใช้ Athena engine version 2",
    (47, "B"): "ติดตั้ง egress-only internet gateway ผูก Elastic IP address กับ gateway นี้ แล้วกำหนด elastic network interface ของ Lambda function ให้ใช้ egress-only internet gateway",
    (47, "C"): "ติดตั้ง internet gateway ผูก Elastic IP address กับ gateway แล้วกำหนด Lambda function ให้ใช้งาน internet gateway",
    (55, "F"): "เปิดใช้ Cost Explorer",
    (60, "C"): "สร้าง version ให้ Lambda function ที่ deploy ใหม่แต่ละตัว แล้วใช้ AWS CLI update-function-configuration command พร้อม routing-config parameter เพื่อกระจายโหลด",
    (60, "D"): "กำหนดค่า AWS CodeDeploy และใช้ deployment configuration ชื่อ CodeDeployDefault.OneAtATime เพื่อทยอยกระจายโหลด",
    (63, "B"): "สร้าง Amazon Elastic Container Service (Amazon ECS) task definition ใหม่ โดยกำหนด compatibility type เป็น AWS Fargate และให้ task definition ใช้ image ใหม่จาก Amazon Elastic Container Registry (Amazon ECR) ปรับ Lambda function ให้เรียก ECS task ด้วย task definition นี้เมื่อมีไฟล์ใหม่มาถึง Amazon S3",
    (63, "D"): "สร้าง Amazon Elastic Container Service (Amazon ECS) task definition ใหม่ โดยกำหนด compatibility type เป็น Amazon EC2 และให้ task definition ใช้ image ใหม่จาก Amazon Elastic Container Registry (Amazon ECR) ปรับ Lambda function ให้เรียก ECS task ด้วย task definition นี้เมื่อมีไฟล์ใหม่มาถึง Amazon S3",
    (64, "B"): "เปิดใช้ guardrail ที่เหมาะสมจากรายการ guardrails ที่ AWS Control Tower แนะนำอย่างยิ่ง แล้วนำ guardrail ไปใช้กับ production OU",
    (72, "B"): "สร้าง RDS proxy กำหนด RDS endpoint ที่มีอยู่เป็น target แล้วปรับ connection settings ของแอปพลิเคชันให้ชี้ไปยัง RDS proxy endpoint",
    (84, "B"): "ใช้ AWS Organizations และ deploy AWS CloudFormation templates จาก management account จากนั้นใช้ AWS Control Tower จัดการการ deploy ข้าม accounts",
    (85, "B"): "ใช้ AWS Organizations และ deploy AWS CloudFormation templates จาก management account จากนั้นใช้ AWS Control Tower จัดการการ deploy ข้าม accounts",
    (109, "B"): "เปิด EC2 instance termination protection แล้วใช้ Session Manager เข้าสู่ระบบ instance ที่ถูกระบุว่า unhealthy",
    (111, "A"): "เปิด IAM database authentication บน Aurora DB cluster แล้วปรับ IAM role ของ Lambda function ให้เข้าถึง database ด้วย IAM database authentication จากนั้นติดตั้ง gateway VPC endpoint สำหรับ Amazon S3 ใน VPC",
    (111, "B"): "เปิด IAM database authentication บน Aurora DB cluster แล้วปรับ IAM role ของ Lambda function ให้เข้าถึง database ด้วยวิธีนี้ และบังคับใช้ HTTPS ในการเชื่อมต่อกับ Amazon S3 ระหว่างถ่ายโอนข้อมูล",
    (125, "E"): "สร้าง Amazon Aurora Replica",
    (132, "C"): "สร้าง SCP แล้วใช้ aws:RequestedRegion condition key จำกัดการเข้าถึง AWS Regions ทั้งหมด ยกเว้น ap-northeast-1 จากนั้นผูก SCP กับ root OU",
    (148, "C"): "สร้าง AWS Database Migration Service (AWS DMS) replication servers และ target Amazon Aurora MySQL DB cluster เพื่อโฮสต์ฐานข้อมูล สร้าง DMS replication task เพื่อคัดลอกข้อมูลเดิมไปยัง target DB cluster สร้าง AWS Schema Conversion Tool (AWS SCT) change data capture (CDC) task ในพื้นที่เพื่อให้ข้อมูลตรงกัน แล้วติดตั้งซอฟต์แวร์ที่เหลือบน EC2 instances โดยเริ่มจาก base AMI ที่เข้ากันได้",
    (186, "E"): "เปิด S3 Versioning ให้ S3 bucket แต่ละแห่ง",
    (188, "B"): "ใช้ AWS Snowball Edge Storage Optimized กับแอปพลิเคชันที่มีข้อกำหนดด้านกฎระเบียบข้อมูลหรือต้องการ latency ระดับหลักหน่วยมิลลิวินาที เก็บอุปกรณ์ไว้ที่ on-premises site แล้ว deploy AWS Wavelength เพื่อโฮสต์ workloads ในโรงงาน",
    (197, "C"): "กำหนดค่า Amazon S3 ให้ส่ง events เมื่อมีการลบ object ไปยัง Amazon Simple Email Service (Amazon SES)",
    (201, "B"): "ติดตั้ง Amazon RDS Proxy layer ไว้หน้า DB instance แล้วเก็บ connection credentials ใน AWS Systems Manager Parameter Store",
    (205, "C"): "สร้าง bucket policy ที่ปฏิเสธ operations ที่ไม่เข้ารหัสทั้งหมดบน S3 bucket ที่เว็บแอปพลิเคชันใช้",
    (212, "C"): "สร้าง Amazon RDS Proxy DB instance แล้วเชื่อม RDS Proxy DB instance เข้ากับ Amazon RDS DB instance จากนั้นปรับ Lambda function ให้เขียนข้อมูลผ่าน RDS Proxy DB instance",
    (219, "B"): "เปิด AWS CloudTrail เพื่อบันทึกการเปลี่ยนแปลงของ EC2 security groups และเปิด Amazon CloudWatch rules เพื่อแจ้งเตือนเมื่อตรวจพบการตั้งค่าความปลอดภัยที่ไม่เป็นไปตามข้อกำหนด",
    (229, "B"): "ใช้ AWS Database Migration Service (AWS DMS) เพื่อย้ายฐานข้อมูลโดยคงแพลตฟอร์มเดิม กำหนด Amazon S3 เป็น target และตั้งค่า change data capture (CDC) replication เมื่อ source และ destination ซิงก์กันครบแล้ว ให้นำข้อมูลจาก Amazon S3 โหลดเข้า Amazon RDS for Microsoft SQL Server DB instance",
    (233, "C"): "สร้าง IAM user ใน management account ส่วนใน member accounts ให้สร้าง IAM group ที่มีสิทธิ์แบบ least privilege แล้วเพิ่ม IAM user จาก management account เข้าไปในแต่ละ IAM group",
    (254, "B"): "deploy DynamoDB Accelerator (DAX) ตั้งค่า DynamoDB auto scaling แล้วซื้อ Savings Plans ผ่าน Cost Explorer",
    (254, "D"): "deploy DynamoDB Accelerator (DAX) ใช้ provisioned capacity mode และกำหนดค่า DynamoDB auto scaling",
    (261, "C"): "deploy AWS IAM Identity Center (AWS Single Sign-On) ใน management account แล้วเชื่อม Identity Center กับ Azure Active Directory และตั้งให้ซิงก์ users กับ groups โดยอัตโนมัติ",
    (261, "E"): "สร้าง AWS IAM Identity Center (AWS Single Sign-On) permission sets แล้วผูก permission sets เข้ากับ IAM Identity Center groups และ AWS accounts ที่เกี่ยวข้อง",
    (262, "C"): "deploy AWS Elastic Beanstalk ให้แต่ละแอปพลิเคชันพร้อม Auto Scaling เพื่อให้มีทรัพยากรเพียงพอรองรับทุกคำขอ แล้วติดตามแต่ละ deployment ด้วย CloudWatch alarms",
    (267, "D"): "สร้าง AMI ใหม่ที่ติดตั้ง CodeDeploy agent แล้วกำหนด launch template ของ Auto Scaling group ให้ใช้ AMI ใหม่นี้ ผูก CodeDeploy deployment group กับ Auto Scaling group แทนการผูกกับ EC2 instances แต่ละตัว",
    (298, "C"): "ใช้ AWS Database Migration Service (AWS DMS) สร้าง DMS change data capture (CDC) task เพื่อ replicate การเปลี่ยนแปลงที่เกิดขึ้นต่อเนื่องจาก Aurora database ไปยัง Amazon S3 bucket ในอีก Region",
    (304, "A"): "สร้าง private hosted zone เปิดใช้ enableDnsSupport และ enableDnsHostnames attributes ใน VPC แล้วปรับ VPC DHCP options set ให้มี domain-name-servers=10.24.34.2",
    (307, "D"): "สร้าง public repository ใน Amazon ECR และกำหนดให้ ECR ใช้ interface VPC endpoint พร้อม endpoint policy ที่มีสิทธิ์จำเป็นสำหรับ images ที่บริษัทต้อง pull ใส่เงื่อนไขอนุญาต ECR operations สำหรับ account IDs ทั้งหมดในองค์กร แล้วตั้ง Amazon EventBridge rule ให้เรียก AWS Lambda function ทุกวันเพื่อลบ untagged images ที่เกินห้ารายการ",
    (313, "E"): "deploy firewall appliances สองตัวใน shared services VPC โดยวางทั้งสองตัวไว้ใน Availability Zone เดียวกัน",
    (317, "E"): "สร้าง Secrets Manager secret ใหม่ในแต่ละ Region ที่อยู่ในขอบเขต แล้วคัดลอก secret value จาก Region เดิมไปยัง secret ใหม่ในแต่ละ Region",
    (325, "D"): "สร้าง source endpoint สำหรับ on-premises MongoDB database โดยใช้ AWS Glue crawlers แล้วกำหนด continuous asynchronous replication ระหว่าง MongoDB database กับ Amazon DocumentDB database",
    (339, "D"): "ใช้ AWS Server Migration Service (AWS SMS) replication job เพื่อย้าย application server VM ไปยัง AWS",
    (345, "D"): "deploy Application Load Balancer (ALB) ที่ครอบคลุมหลาย Availability Zones (AZs) ใน VPC ของ us-east-1 และ deploy EC2 instances ข้ามหลาย AZs ใน Auto Scaling group ที่ ALB ให้บริการ ทำแบบเดียวกันใน us-west-1 จากนั้นสร้าง Amazon Route 53 records แยกตาม Region ให้ชี้ไปยัง ALB ใน Region นั้น และใช้ Route 53 health checks เพื่อให้บริการพร้อมใช้งานข้ามทั้งสอง Regions",
    (364, "D"): "สร้าง SCP และผูก SCP เข้ากับ management account ขององค์กร โดยใส่ statement ต่อไปนี้ใน SCP:",
    (371, "D"): "เปิด AWS IAM Identity Center (AWS Single Sign-On) และตั้ง directory ให้ใช้ external identity provider (IdP) ที่รองรับ SAML พร้อมเปิด automatic provisioning สร้าง IAM role ใหม่สำหรับ SAML 2.0 federation และกำหนด role policy ให้เข้าถึง ALB ได้ ผูก role ใหม่นี้กับทุกกลุ่ม แล้วสร้าง ALB listener rule ที่ระบุ authenticate-cognito action",
    (380, "D"): "สร้าง Amazon EventBridge event bus แบบกำหนดเอง แล้วตั้ง event bus นี้เป็น failure destination ของ Lambda function",
    (381, "F"): "เปิดการติดตามประสิทธิภาพของ Aurora MySQL DB cluster แล้วเผยแพร่ stream ไปยัง AWS X-Ray",
    (388, "B"): "สร้าง AWS WAF web ACL และกำหนด rule ให้ block requests ที่ไม่ได้มาจากประเทศที่ระบุ ผูก rule เข้ากับ web ACL แล้วผูก web ACL กับ ALB",
    (417, "D"): "เปิด Amazon GuardDuty พร้อม S3 protection feature สำหรับ account และ AWS Region นั้น แล้วเพิ่ม S3 Lifecycle rule เพื่อลบ objects หลังครบหนึ่งปี",
    (419, "B"): "เปิด Amazon Detective ให้กับองค์กรใน AWS Organizations แล้วกำหนด AWS account หนึ่งบัญชีเป็น delegated administrator ของ Detective",
    (419, "D"): "เปิด AWS Security Hub ให้กับองค์กรใน AWS Organizations แล้วกำหนด AWS account หนึ่งบัญชีเป็น delegated administrator ของ Security Hub",
    (431, "A"): "สร้าง AWS Transit Gateway แล้ว attach shared VPC และ VPCs ของ business units ที่ได้รับอนุญาตเข้ากับ transit gateway สร้าง transit gateway route table เดียวและ associate กับ VPC attachments ทั้งหมด อนุญาตให้ routes จาก attachments ถูก propagate เข้า route table โดยอัตโนมัติ แล้วกำหนด VPC route tables ให้ส่ง traffic ไปยัง transit gateway",
    (435, "C"): "สร้าง CloudFormation template ใหม่ที่ระบุเฉพาะ VPC resources และ configuration ที่มีอยู่ จากนั้นใช้ CloudFormation console สร้าง stack ใหม่ด้วยการ import resources ที่มีอยู่",
    (436, "C"): "กำหนดค่า Amazon Route 53 และ Amazon S3 bucket สำหรับ website hosting อัปโหลดไฟล์เกมไปยัง S3 bucket ใช้ Amazon CloudFront ให้บริการเว็บไซต์ แล้วเผยแพร่ game download URL ให้ผู้ใช้ดาวน์โหลด package",
    (453, "C"): "สร้าง IAM role ใหม่ ใช้ backup plan เดิม และปรับ KMS key policy เพื่ออนุญาตให้ IAM role ใหม่นี้ใช้ key ได้ จากนั้นเปิด continuous backups เพื่อรองรับ point-in-time recovery",
    (453, "D"): "ใช้ backup plan เดิม ปรับ KMS key policy เพื่ออนุญาตให้ AWSServiceRoleForBackup IAM role ใช้ key ได้ แล้วเปิด Cross-Region Replication ให้ file system",
    (457, "C"): "deploy AWS DataSync agent บน Amazon EC2 instance แบบ general purpose ที่สร้างใหม่ กำหนดให้ agent คัดลอกไฟล์ชุดหนึ่งจาก on-premises NFS server ไปยัง Amazon S3 Standard เมื่องานคัดลอกสำเร็จให้ลบข้อมูลจาก on-premises storage แล้วสร้าง S3 Lifecycle rule เพื่อย้าย objects จาก S3 Standard ไป S3 Glacier Deep Archive หลังหนึ่งวัน",
    (461, "C"): "สร้าง Amazon Elastic File System (Amazon EFS) file system แล้วสร้าง launch template และ Auto Scaling group สำหรับเปิด EC2 instances เพื่อรองรับ CMS สร้าง Network Load Balancer กระจาย traffic และสร้าง Amazon Aurora MySQL database ใช้ EC2 Auto Scaling scale-in lifecycle hook เพื่อ mount EFS file system ให้ EC2 instances",
    (472, "E"): "สร้าง hot standby database ใน secondary Region แล้วใช้ AWS Lambda function กู้คืน secondary database จาก RDS automatic backup ล่าสุดเมื่อ primary database ล้มเหลว",
    (510, "B"): "สร้าง IAM Identity Center role ให้กลุ่ม data scientists โดยกำหนดสิทธิ์อ่านและเขียน Amazon S3 แล้วเพิ่ม S3 bucket policy ที่อนุญาต role นี้ให้เข้าถึง bucket",
})

FLOW_FIXES = {
    468: ["VPC Flow Logs", "Amazon S3 · Parquet + hourly partitions", "Athena เลือกเฉพาะ partitions ที่ตรงกับเงื่อนไข", "อ่านเฉพาะ columns ที่ query", "สแกนข้อมูลน้อยลง · query เร็วขึ้น · ใช้พื้นที่น้อยลง"],
}


def main():
    notes = {}
    for path in sorted(DATA.glob("study-notes-[0-9]*.json")):
        notes.update(json.loads(path.read_text(encoding="utf-8")))

    # Remove single-letter OCR debris fused to the beginning of Thai option text.
    prefix_re = re.compile(r"^([A-Z])(?=[\u0E00-\u0E7F])")
    for qid, note in notes.items():
        options = note.get("optionsTh", {})
        for letter, value in list(options.items()):
            options[letter] = prefix_re.sub("", value)

    for (qid, letter), text in OPTION_FIXES.items():
        notes.setdefault(str(qid), {}).setdefault("optionsTh", {})[letter] = text
    for qid, text in STEM_FIXES.items():
        notes.setdefault(str(qid), {})["stemTh"] = text
    for qid, flow in FLOW_FIXES.items():
        notes.setdefault(str(qid), {})["overviewFlow"] = flow

    for path in sorted(DATA.glob("study-notes-[0-9]*.json")):
        chunk = json.loads(path.read_text(encoding="utf-8"))
        changed = False
        for qid in list(chunk):
            if qid in notes:
                chunk[qid] = notes[qid]
                changed = True
        if changed:
            path.write_text(json.dumps(chunk, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (DATA / "study-notes.json").write_text(json.dumps(notes, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Repaired {len(OPTION_FIXES)} option translations, {len(STEM_FIXES)} stems, and {len(FLOW_FIXES)} flows")


if __name__ == "__main__":
    main()
