G2 = [
 [
  "AWS CloudFormation",
  [
   "AWS CloudFormation",
   "CloudFormation"
  ],
  "บริการ Infrastructure as Code ที่สร้าง resource ตาม template (JSON หรือ YAML) เป็นกลุ่มเรียกว่า stack",
  "IaC สร้าง resource จาก template เป็น stack"
 ],
 [
  "CloudFormation StackSets",
  [
   "CloudFormation StackSets",
   "AWS CloudFormation StackSets"
  ],
  "deploy stack เดียวกันข้ามหลายบัญชีและหลาย Region จากบัญชี management หรือ delegated administrator",
  "deploy stack ข้ามหลายบัญชีและ Region"
 ],
 [
  "DeletionPolicy",
  [
   "DeletionPolicy"
  ],
  "attribute ของ resource ใน template ที่กำหนดว่าจะเก็บ ลบ หรือ snapshot resource เมื่อ stack ถูกลบ",
  "กำหนดพฤติกรรมเมื่อ stack ถูกลบ"
 ],
 [
  "DependsOn",
  [
   "DependsOn"
  ],
  "attribute ของ template ที่กำหนดลำดับการสร้าง resource ที่พึ่งพากัน",
  "กำหนดลำดับการสร้าง resource"
 ],
 [
  "AWS CloudTrail",
  [
   "AWS CloudTrail",
   "CloudTrail"
  ],
  "บริการบันทึกการเรียก API และกิจกรรมในบัญชี AWS เป็น audit log",
  "บันทึก audit log ของการเรียก API"
 ],
 [
  "Amazon CloudWatch",
  [
   "Amazon CloudWatch",
   "CloudWatch"
  ],
  "บริการ monitoring ที่เก็บ metrics, logs, alarms และ dashboards",
  "monitoring: metrics, logs, alarms"
 ],
 [
  "Amazon CloudWatch Logs",
  [
   "Amazon CloudWatch Logs",
   "CloudWatch Logs"
  ],
  "บริการเก็บและค้นหา log จาก AWS และแอปพลิเคชัน",
  "เก็บและค้นหา log"
 ],
 [
  "CloudWatch Logs Insights",
  [
   "CloudWatch Logs Insights"
  ],
  "ภาษา query สำหรับวิเคราะห์ข้อมูลใน CloudWatch Logs",
  "query วิเคราะห์ log"
 ],
 [
  "CloudWatch alarm",
  [
   "CloudWatch alarm",
   "CloudWatch alarms"
  ],
  "แจ้งเตือนเมื่อ metric ผ่านเกณฑ์ที่กำหนด และสั่ง action ได้",
  "แจ้งเตือนเมื่อ metric ผ่านเกณฑ์"
 ],
 [
  "Custom metric",
  [
   "custom metric",
   "custom metrics"
  ],
  "metric ที่แอปส่งเข้า CloudWatch เอง นอกเหนือจาก metric มาตรฐานของบริการ",
  "metric ที่ผู้ใช้กำหนดเอง"
 ],
 [
  "AWS X-Ray",
  [
   "AWS X-Ray",
   "X-Ray",
   "X-Ray SDK",
   "AWS X-Ray SDK"
  ],
  "บริการ trace คำขอข้าม service เพื่อหาจุดคอขวดและ error",
  "trace คำขอข้าม service"
 ],
 [
  "AWS Config",
  [
   "AWS Config",
   "Config"
  ],
  "บริการบันทึกและประเมินการตั้งค่า resource ว่าตรงกับ rule ที่กำหนดหรือไม่",
  "ประเมินการตั้งค่า resource ตาม rule"
 ],
 [
  "AWS Config rules",
  [
   "AWS Config rule",
   "AWS Config rules",
   "Config rule",
   "Config rules",
   "Config Rules Re-evaluation Status"
  ],
  "rule ที่ใช้ตรวจการตั้งค่า resource และแจ้งเมื่อไม่เป็นไปตามที่กำหนด",
  "rule ตรวจการตั้งค่า resource"
 ],
 [
  "AWS Managed Rules",
  [
   "AWS Managed Rules"
  ],
  "rule สำเร็จรูปที่ AWS เขียนไว้ล่วงหน้า เช่นใน AWS Config หรือ WAF",
  "rule สำเร็จรูปจาก AWS"
 ],
 [
  "AWS Systems Manager",
  [
   "AWS Systems Manager",
   "Systems Manager",
   "AWS System Manager"
  ],
  "ชุดเครื่องมือจัดการ EC2 และเซิร์ฟเวอร์ on-premises เช่น Run Command, Patch Manager, Session Manager และ Parameter Store",
  "ชุดเครื่องมือจัดการ instance"
 ],
 [
  "AWS Systems Manager Parameter Store",
  [
   "AWS Systems Manager Parameter Store",
   "Systems Manager Parameter Store",
   "AWS System Manager Parameter Store",
   "Parameter Store"
  ],
  "บริการเก็บค่า configuration และ secret แบบ String หรือ SecureString แล้วดึงไปใช้ในแอปหรือ template",
  "เก็บค่า config และ secret ที่ดึงใช้ได้"
 ],
 [
  "SecureString",
  [
   "SecureString"
  ],
  "ชนิดของพารามิเตอร์ใน Parameter Store ที่เข้ารหัสด้วย KMS",
  "พารามิเตอร์ที่เข้ารหัสด้วย KMS"
 ],
 [
  "AWS Systems Manager Session Manager",
  [
   "AWS Systems Manager Session Manager",
   "Session Manager"
  ],
  "เข้า shell ของ instance ผ่าน SSM โดยไม่ต้องเปิดพอร์ต SSH หรือ RDP และไม่ต้องใช้ bastion host",
  "เข้า shell ของ instance โดยไม่เปิดพอร์ต"
 ],
 [
  "AWS Systems Manager Run Command",
  [
   "AWS Systems Manager Run Command",
   "Run Command",
   "AWS Systems Manager API SendCommand",
   "SendCommand"
  ],
  "รันคำสั่งบน instance จำนวนมากพร้อมกันผ่าน SSM",
  "รันคำสั่งบน instance จำนวนมาก"
 ],
 [
  "SSM Agent",
  [
   "AWS Systems Manager Agent",
   "Systems Manager Agent",
   "AWS Systems Manager Agent (SSM Agent)",
   "SSM Agent",
   "Systems Manager Agent"
  ],
  "โปรแกรมที่ติดตั้งบน instance เพื่อให้ SSM สื่อสารและจัดการได้",
  "agent บน instance สำหรับ SSM"
 ],
 [
  "AWS Systems Manager Patch Manager",
  [
   "AWS Systems Manager Patch Manager",
   "Patch Manager"
  ],
  "จัดการการ patch ระบบปฏิบัติการของ instance ตาม patch baseline และ maintenance window",
  "จัดการ patch ตาม baseline"
 ],
 [
  "AWS Systems Manager Automation",
  [
   "AWS Systems Manager Automation",
   "Systems Manager Automation"
  ],
  "รัน runbook อัตโนมัติ เช่น แก้ไขค่าหรือ patch instance",
  "รัน runbook อัตโนมัติ"
 ],
 [
  "AWS Systems Manager OpsCenter",
  [
   "AWS Systems Manager OpsCenter",
   "OpsCenter"
  ],
  "รวมปัญหาเชิงปฏิบัติการ (OpsItem) จากหลายแหล่งไว้ที่เดียว",
  "จัดการ OpsItem รวมศูนย์"
 ],
 [
  "AWS Systems Manager Application Manager",
  [
   "AWS Systems Manager Application Manager",
   "Application Manager"
  ],
  "ดูและจัดการ resource ของแอปพลิเคชันรวมกันเป็นกลุ่มเดียว",
  "มองและจัดการ resource ของแอปรวมกัน"
 ],
 [
  "Fleet Manager",
  [
   "Fleet Manager",
   "AWS Systems Manager Fleet Manager"
  ],
  "ส่วนของ Systems Manager สำหรับดูและจัดการ instance จำนวนมากแบบรวมศูนย์",
  "UI จัดการ instance จำนวนมาก"
 ],
 [
  "AWS Organizations",
  [
   "AWS Organizations",
   "Organizations"
  ],
  "บริการจัดการหลายบัญชี AWS เป็นองค์กรเดียว มี OU และ SCP",
  "จัดการหลายบัญชีเป็นองค์กรเดียว"
 ],
 [
  "Organizational unit (OU)",
  [
   "OU",
   "OUs",
   "organizational unit",
   "organizational units",
   "AWS Organizations OU"
  ],
  "กลุ่มของบัญชีใน AWS Organizations ที่นำ SCP ไปใช้ร่วมกันทั้งกลุ่ม",
  "กลุ่มบัญชีที่ใช้ SCP ร่วมกัน"
 ],
 [
  "Service control policy (SCP)",
  [
   "SCP",
   "SCPs",
   "service control policy",
   "service control policies",
   "AWS Organizations SCP",
   "FullAWSAccess SCP",
   "DenyAWSAccess SCP"
  ],
  "นโยบายใน AWS Organizations ที่กำหนดขอบเขตสิทธิ์สูงสุดของบัญชี โดยไม่ได้ให้สิทธิ์ด้วยตัวเอง",
  "นโยบายจำกัดสิทธิ์สูงสุดของบัญชี"
 ],
 [
  "AWS Control Tower",
  [
   "AWS Control Tower",
   "Control Tower"
  ],
  "ตั้งค่า landing zone หลายบัญชีตาม best practice พร้อม guardrails",
  "ตั้ง landing zone หลายบัญชีอัตโนมัติ"
 ],
 [
  "Guardrail",
  [
   "guardrail",
   "guardrails"
  ],
  "กฎควบคุมที่ Control Tower บังคับใช้ (preventive) หรือตรวจจับ (detective)",
  "กฎควบคุมของ Control Tower"
 ],
 [
  "AWS Service Catalog",
  [
   "AWS Service Catalog",
   "Service Catalog"
  ],
  "สร้างแคตตาล็อกของ template ที่อนุมัติแล้ว ให้ผู้ใช้ deploy ได้เองโดยไม่ต้องมีสิทธิ์เต็ม",
  "แคตตาล็อก template ที่อนุมัติแล้ว"
 ],
 [
  "TagOption Library",
  [
   "TagOption Library",
   "AWS Service Catalog TagOption Library"
  ],
  "ชุด tag ที่กำหนดไว้ล่วงหน้า เพื่อนำไปใช้กับ portfolio หรือ product ของ Service Catalog",
  "ชุด tag ที่กำหนดไว้ล่วงหน้า"
 ],
 [
  "AWS Trusted Advisor",
  [
   "AWS Trusted Advisor",
   "Trusted Advisor"
  ],
  "ให้คำแนะนำด้าน cost, security, performance, fault tolerance และ service limits",
  "คำแนะนำด้าน cost, security และ HA"
 ],
 [
  "AWS Well-Architected Tool",
  [
   "AWS Well-Architected Tool",
   "Well-Architected Tool"
  ],
  "ประเมินและบันทึกการออกแบบ workload เทียบกับ Well-Architected Framework",
  "ประเมิน workload ตาม Well-Architected"
 ],
 [
  "AWS Budgets",
  [
   "AWS Budgets",
   "Budgets"
  ],
  "ตั้งงบประมาณและแจ้งเตือนเมื่อค่าใช้จ่ายหรือการใช้งานเกินเป้าหมาย",
  "ตั้งงบและแจ้งเตือนค่าใช้จ่าย"
 ],
 [
  "AWS Cost Explorer",
  [
   "AWS Cost Explorer",
   "Cost Explorer",
   "AWS Cost Explorer API",
   "Cost Explorer API"
  ],
  "เครื่องมือวิเคราะห์ค่าใช้จ่ายและการใช้งานย้อนหลัง และพยากรณ์แนวโน้มได้",
  "วิเคราะห์และพยากรณ์ค่าใช้จ่าย"
 ],
 [
  "AWS Cost and Usage Report (CUR)",
  [
   "AWS CUR",
   "CUR",
   "AWS Cost and Usage Report"
  ],
  "รายงานค่าใช้จ่ายและการใช้งานแบบละเอียดที่ส่งไปยัง S3 เพื่อนำไปวิเคราะห์ต่อ",
  "รายงานค่าใช้จ่ายละเอียดส่งไป S3"
 ],
 [
  "AWS Cost Anomaly Detection",
  [
   "AWS Cost Anomaly Detection",
   "Cost Anomaly Detection"
  ],
  "ใช้ ML ตรวจจับค่าใช้จ่ายที่ผิดปกติและส่งการแจ้งเตือน",
  "ตรวจค่าใช้จ่ายผิดปกติด้วย ML"
 ],
 [
  "AWS Compute Optimizer",
  [
   "AWS Compute Optimizer",
   "Compute Optimizer"
  ],
  "แนะนำขนาด instance, Lambda และ EBS ที่เหมาะสมจากการใช้งานจริง",
  "แนะนำขนาด resource ที่เหมาะสม"
 ],
 [
  "AWS Pricing Calculator",
  [
   "AWS Pricing Calculator",
   "Pricing Calculator"
  ],
  "ประมาณค่าใช้จ่ายของสถาปัตยกรรมก่อนนำขึ้นใช้งาน",
  "ประมาณค่าใช้จ่ายล่วงหน้า"
 ],
 [
  "AWS Price List API",
  [
   "AWS Price List Bulk API",
   "Price List Bulk API",
   "AWS Price List Query API",
   "Price List Query API"
  ],
  "API สำหรับดึงข้อมูลราคาของ AWS แบบ bulk หรือแบบ query",
  "API ดึงข้อมูลราคา"
 ],
 [
  "AWS Billing",
  [
   "AWS Billing",
   "Billing"
  ],
  "บริการดูใบแจ้งหนี้และค่าใช้จ่ายของบัญชี",
  "ดูใบแจ้งหนี้และค่าใช้จ่าย"
 ],
 [
  "Cost Management",
  [
   "Cost Management",
   "AWS Cost Management"
  ],
  "กลุ่มเครื่องมือจัดการค่าใช้จ่าย เช่น Cost Explorer และ Budgets",
  "กลุ่มเครื่องมือจัดการค่าใช้จ่าย"
 ],
 [
  "All Upfront",
  [
   "All Upfront"
  ],
  "ตัวเลือกจ่ายเงินล่วงหน้าทั้งหมดของ Reserved Instances ซึ่งได้ส่วนลดสูงสุด",
  "จ่ายล่วงหน้าทั้งหมดได้ส่วนลดสูงสุด"
 ],
 [
  "AWS Business Support",
  [
   "AWS Business Support",
   "Business Support"
  ],
  "แพ็กเกจสนับสนุนระดับธุรกิจ มี Trusted Advisor เต็มชุดและเวลาตอบสนองตามระดับความรุนแรง",
  "แพ็กเกจสนับสนุนระดับธุรกิจ"
 ],
 [
  "AWS Enterprise Support",
  [
   "AWS Enterprise Support",
   "Enterprise Support"
  ],
  "แพ็กเกจสนับสนุนระดับสูงสุด มี Technical Account Manager (TAM) และเวลาตอบสนองเร็วที่สุด",
  "แพ็กเกจสนับสนุนสูงสุด มี TAM"
 ],
 [
  "AWS Health",
  [
   "AWS Health",
   "AWS Health Dashboard"
  ],
  "แจ้งสถานะบริการและเหตุการณ์ที่กระทบบัญชีของเรา",
  "แจ้งเหตุการณ์ที่กระทบบัญชี"
 ],
 [
  "AWS Management Console",
  [
   "AWS Management Console",
   "Management Console"
  ],
  "หน้าเว็บสำหรับจัดการบริการ AWS",
  "หน้าเว็บจัดการ AWS"
 ],
 [
  "AWS CLI",
  [
   "AWS CLI"
  ],
  "เครื่องมือ command line สำหรับเรียก API ของ AWS",
  "เครื่องมือ CLI เรียก API"
 ],
 [
  "AWS SDK",
  [
   "AWS SDK",
   "AWS SDKs",
   "AWS API",
   "AWS API Call"
  ],
  "ไลบรารีในภาษาโปรแกรมสำหรับเรียก API ของ AWS",
  "ไลบรารีเรียก API ในภาษาโปรแกรม"
 ],
 [
  "AWS Toolkit",
  [
   "AWS Toolkit"
  ],
  "ปลั๊กอินของ IDE สำหรับพัฒนาและ debug แอปที่ใช้ AWS",
  "ปลั๊กอิน IDE สำหรับ AWS"
 ],
 [
  "AWS Cloud Development Kit (AWS CDK)",
  [
   "AWS CDK",
   "AWS Cloud Development Kit",
   "AWS Cloud Development Kit (AWS CDK)"
  ],
  "เขียน IaC ด้วยภาษาโปรแกรม แล้ว synthesize ออกมาเป็น CloudFormation template",
  "เขียน IaC ด้วยภาษาโปรแกรม"
 ],
 [
  "AWS SAM",
  [
   "AWS SAM",
   "AWS Serverless Application Model",
   "AWS Serverless Application Model (AWS SAM)",
   "AWS Serverless Application Model (AWS SAM) CLI",
   "AWS SAM CLI"
  ],
  "framework ที่ย่อ template สำหรับ serverless ของ CloudFormation และมี CLI สำหรับทดสอบ",
  "IaC ย่อสำหรับ serverless"
 ],
 [
  "AWS OpsWorks",
  [
   "AWS OpsWorks",
   "OpsWorks"
  ],
  "บริการจัดการ configuration ด้วย Chef หรือ Puppet",
  "จัดการ configuration ด้วย Chef/Puppet"
 ],
 [
  "AWS CodeCommit",
  [
   "AWS CodeCommit",
   "CodeCommit"
  ],
  "Git repository แบบ managed ของ AWS",
  "Git repository ที่ AWS จัดการ"
 ],
 [
  "AWS CodeBuild",
  [
   "AWS CodeBuild",
   "CodeBuild"
  ],
  "บริการ build โค้ดแบบ managed ตามไฟล์ buildspec",
  "build โค้ดแบบ managed"
 ],
 [
  "AWS CodeDeploy",
  [
   "AWS CodeDeploy",
   "CodeDeploy"
  ],
  "บริการ deploy แอปไปยัง EC2, Lambda, ECS หรือเซิร์ฟเวอร์ on-premises พร้อม deployment configuration",
  "deploy แอปไปยัง EC2, Lambda, ECS"
 ],
 [
  "CodeDeployDefault.OneAtATime",
  [
   "CodeDeployDefault.OneAtATime"
  ],
  "deployment configuration ของ CodeDeploy ที่ deploy ทีละ instance",
  "deploy ทีละ instance"
 ],
 [
  "AWS CodePipeline",
  [
   "AWS CodePipeline",
   "CodePipeline"
  ],
  "บริการ CI/CD ที่ประสานขั้นตอน source, build, test และ deploy",
  "CI/CD ประสานขั้นตอน"
 ],
 [
  "AWS CodeArtifact",
  [
   "AWS CodeArtifact",
   "CodeArtifact"
  ],
  "repository แบบ managed สำหรับเก็บ package เช่น npm, Maven และ PyPI",
  "repository สำหรับ package"
 ],
 [
  "AWS Database Migration Service (AWS DMS)",
  [
   "AWS Database Migration Service (AWS DMS)",
   "AWS Database Migration Service",
   "AWS DMS",
   "DMS"
  ],
  "บริการย้ายฐานข้อมูลไป AWS หรือระหว่างฐานข้อมูล โดยฐานต้นทางยังใช้งานได้ระหว่างย้าย",
  "ย้ายฐานข้อมูลโดย downtime น้อย"
 ],
 [
  "AWS Schema Conversion Tool (AWS SCT)",
  [
   "AWS Schema Conversion Tool (AWS SCT)",
   "AWS Schema Conversion Tool",
   "AWS SCT",
   "Schema Conversion Tool"
  ],
  "เครื่องมือแปลง schema และโค้ดฐานข้อมูลเดิมให้เป็นรูปแบบของฐานข้อมูลปลายทาง",
  "แปลง schema ข้ามเอนจินฐานข้อมูล"
 ],
 [
  "Change data capture (CDC)",
  [
   "CDC",
   "change data capture"
  ],
  "ติดตามการเปลี่ยนแปลงข้อมูลอย่างต่อเนื่องเพื่อ replicate หลังการย้ายข้อมูลเริ่มต้น",
  "ติดตามการเปลี่ยนแปลงข้อมูลต่อเนื่อง"
 ],
 [
  "AWS Server Migration Service (AWS SMS)",
  [
   "AWS Server Migration Service (AWS SMS)",
   "AWS Server Migration Service",
   "AWS SMS"
  ],
  "บริการย้าย VM จาก on-premises ไป AWS (รุ่นเก่า ถูกแทนด้วย Application Migration Service)",
  "ย้าย VM จาก on-premises (รุ่นเก่า)"
 ],
 [
  "AWS Application Migration Service",
  [
   "AWS Application Migration Service",
   "Application Migration Service",
   "AWS Application Migration Service Agent"
  ],
  "ย้ายเซิร์ฟเวอร์แบบ lift-and-shift โดย replicate ไปยัง EC2 แล้ว cutover เมื่อพร้อม",
  "lift-and-shift เซิร์ฟเวอร์ไป EC2"
 ],
 [
  "AWS Application Discovery Service",
  [
   "AWS Application Discovery Service",
   "Application Discovery Service",
   "AWS Application Discovery Service Agentless Collector"
  ],
  "เก็บข้อมูลเซิร์ฟเวอร์ on-premises และความสัมพันธ์ระหว่างกันเพื่อวางแผนการย้าย",
  "เก็บข้อมูลเซิร์ฟเวอร์ก่อนย้าย"
 ],
 [
  "Application Discovery Agent",
  [
   "AWS Application Discovery Agent",
   "Application Discovery Agent"
  ],
  "agent ที่ติดตั้งบนเซิร์ฟเวอร์เพื่อเก็บ configuration และ performance",
  "agent เก็บข้อมูลเซิร์ฟเวอร์"
 ],
 [
  "Agentless Discovery Connector",
  [
   "Agentless Collector",
   "AWS Agentless Discovery Connector"
  ],
  "เก็บข้อมูลจาก vCenter โดยไม่ต้องติดตั้ง agent บนเซิร์ฟเวอร์",
  "เก็บข้อมูลโดยไม่ติดตั้ง agent"
 ],
 [
  "AWS Migration Hub",
  [
   "AWS Migration Hub",
   "Migration Hub"
  ],
  "ศูนย์กลางติดตามสถานะการย้ายระบบข้ามเครื่องมือย้ายต่างๆ",
  "ติดตามความคืบหน้าการย้ายรวมศูนย์"
 ],
 [
  "Migration Hub Strategy Recommendations",
  [
   "AWS Migration Hub Strategy Recommendations",
   "Migration Hub Strategy Recommendations"
  ],
  "วิเคราะห์แอปพลิเคชันและแนะนำกลยุทธ์การย้ายแบบ 6R",
  "แนะนำกลยุทธ์ย้ายแบบ 6R"
 ],
 [
  "Migration Evaluator",
  [
   "Migration Evaluator"
  ],
  "วิเคราะห์ inventory ของ on-premises เพื่อประมาณ TCO และจัดทำ business case",
  "ประเมิน TCO ก่อนย้าย"
 ],
 [
  "AWS Cloud Adoption Readiness Tool (CART)",
  [
   "AWS Cloud Adoption Readiness Tool (CART)",
   "Cloud Adoption Readiness Tool",
   "AWS Migration Readiness Assessment"
  ],
  "แบบประเมินความพร้อมขององค์กรก่อนใช้งานคลาวด์",
  "ประเมินความพร้อมขององค์กร"
 ],
 [
  "AWS Launch Wizard",
  [
   "AWS Launch Wizard"
  ],
  "ตั้งค่าแอประดับ enterprise เช่น SQL Server บน AWS ตาม best practice แบบอัตโนมัติ",
  "ตั้งค่าแอป enterprise อัตโนมัติ"
 ],
 [
  "AWS DataSync",
  [
   "AWS DataSync",
   "DataSync"
  ],
  "บริการย้ายและ sync ข้อมูลไฟล์หรือ object ระหว่าง on-premises กับ AWS ผ่าน agent",
  "ย้ายและ sync ข้อมูลไฟล์"
 ],
 [
  "AWS Transfer Family",
  [
   "AWS Transfer Family",
   "AWS Transfer"
  ],
  "บริการ SFTP, FTP และ FTPS ที่เก็บไฟล์ลง S3 หรือ EFS",
  "SFTP/FTP บน S3 หรือ EFS"
 ],
 [
  "SFTP",
  [
   "SFTP"
  ],
  "โปรโตคอลถ่ายโอนไฟล์ที่เข้ารหัสผ่าน SSH",
  "ถ่ายโอนไฟล์ผ่าน SSH"
 ],
 [
  "FTP",
  [
   "FTP"
  ],
  "โปรโตคอลถ่ายโอนไฟล์แบบไม่เข้ารหัส",
  "ถ่ายโอนไฟล์แบบไม่เข้ารหัส"
 ],
 [
  "VM Import/Export",
  [
   "VM Import",
   "VM Import/Export",
   "AWS VM Import/Export"
  ],
  "นำเข้า VM image จาก on-premises มาเป็น AMI ที่ใช้ใน EC2 ได้",
  "นำ VM image เข้าเป็น AMI"
 ],
 [
  "6R migration strategies",
  [
   "6Rs",
   "6 Rs",
   "6R"
  ],
  "กลยุทธ์ย้ายระบบ 6 แบบ: Rehost, Replatform, Repurchase, Refactor, Retire และ Retain",
  "กลยุทธ์ย้ายระบบ 6 แบบ"
 ],
 [
  "Rehost (lift and shift)",
  [
   "lift and shift",
   "lift-and-shift",
   "rehost",
   "Rehost"
  ],
  "ย้ายแอปขึ้นคลาวด์โดยไม่เปลี่ยนแปลงโค้ด",
  "ย้ายโดยไม่แก้โค้ด"
 ],
 [
  "Replatform",
  [
   "replatform",
   "Replatform"
  ],
  "ปรับบางส่วนของแอปให้ใช้บริการ managed โดยไม่เปลี่ยนสถาปัตยกรรมหลัก",
  "เปลี่ยนเป็นบริการ managed บางส่วน"
 ],
 [
  "Repurchase",
  [
   "repurchase"
  ],
  "เปลี่ยนไปใช้ซอฟต์แวร์แบบ SaaS แทนแอปเดิม",
  "เปลี่ยนไปใช้ SaaS"
 ],
 [
  "Refactor (re-architect)",
  [
   "refactor",
   "Refactor",
   "refactoring",
   "re-architect",
   "Re-architect",
   "Reconfigure"
  ],
  "ออกแบบโครงสร้างแอปใหม่ให้เป็น cloud-native เพื่อใช้ประโยชน์เต็มที่",
  "ปรับโครงสร้างแอปใหม่"
 ],
 [
  "Retire",
  [
   "retire"
  ],
  "ปิดแอปที่ไม่ได้ใช้งานแล้ว",
  "ปิดแอปที่ไม่ใช้"
 ],
 [
  "Retain",
  [
   "retain"
  ],
  "คงแอปไว้บน on-premises ต่อไปก่อนยังไม่ย้าย",
  "คงไว้บน on-premises"
 ],
 [
  "CMDB",
  [
   "CMDB"
  ],
  "ฐานข้อมูลที่เก็บ configuration items และความสัมพันธ์ของทรัพยากรไอทีขององค์กร",
  "ฐานข้อมูล configuration items"
 ],
 [
  "AWS Identity and Access Management (IAM)",
  [
   "AWS Identity and Access Management (IAM)",
   "AWS Identity and Access Management",
   "Identity and Access Management (IAM)",
   "Access Management (IAM)",
   "AWS IAM",
   "IAM"
  ],
  "บริการควบคุมสิทธิ์การเข้าถึงทรัพยากร AWS ด้วย user, group, role และ policy",
  "ควบคุมสิทธิ์ด้วย user, group, role และ policy"
 ],
 [
  "IAM role",
  [
   "IAM role",
   "IAM roles"
  ],
  "ตัวตนที่ไม่มี credential ถาวร ใช้รับสิทธิ์ชั่วคราวผ่านการ AssumeRole",
  "ตัวตนที่รับสิทธิ์ชั่วคราว"
 ],
 [
  "IAM policy",
  [
   "IAM policy",
   "IAM policies"
  ],
  "เอกสาร JSON ที่กำหนด Effect, Action, Resource และ Condition ของสิทธิ์",
  "เอกสาร JSON กำหนดสิทธิ์"
 ],
 [
  "Identity-based policy",
  [
   "identity-based policy",
   "identity-based policies"
  ],
  "policy ที่แนบกับ user, group หรือ role",
  "policy แนบกับตัวตน"
 ],
 [
  "Resource-based policy",
  [
   "resource-based policy",
   "resource-based policies"
  ],
  "policy ที่แนบกับ resource เช่น S3 bucket หรือ KMS key เพื่อระบุ principal ที่เข้าถึงได้",
  "policy แนบกับ resource"
 ],
 [
  "Permissions boundary",
  [
   "permissions boundary",
   "permission boundary",
   "permissions boundaries"
  ],
  "ขอบเขตสิทธิ์สูงสุดที่ user หรือ role จะได้รับ แม้ policy อื่นจะให้สิทธิ์มากกว่า",
  "ขอบเขตสิทธิ์สูงสุด"
 ],
 [
  "AssumeRole",
  [
   "AssumeRole",
   "AssumeRole API",
   "sts:AssumeRole",
   "AssumeRoleWithWebIdentity",
   "AssumeRoleWithWebIdentity API"
  ],
  "API ของ STS ที่แลกสิทธิ์ของ role เป็น credential ชั่วคราว",
  "API รับ credential ชั่วคราวของ role"
 ],
 [
  "AWS Security Token Service (AWS STS)",
  [
   "AWS Security Token Service (AWS STS)",
   "AWS Security Token Service",
   "AWS STS",
   "Security Token Service"
  ],
  "บริการออก credential ชั่วคราวให้ IAM role หรือ federated user",
  "ออก credential ชั่วคราว"
 ],
 [
  "Identity federation",
  [
   "federation",
   "federated access",
   "federated user",
   "federated users"
  ],
  "การให้ผู้ใช้จากระบบยืนยันตัวตนภายนอกเข้าใช้ AWS โดยไม่ต้องมี IAM user",
  "ให้ผู้ใช้ภายนอกเข้า AWS"
 ],
 [
  "SAML 2.0",
  [
   "SAML",
   "SAML 2.0",
   "SAML-based",
   "During SAML"
  ],
  "มาตรฐานแลกเปลี่ยนข้อมูลยืนยันตัวตนสำหรับ single sign-on ระหว่าง IdP กับ SP",
  "มาตรฐาน SSO ผ่าน IdP"
 ],
 [
  "Identity provider (IdP)",
  [
   "IdP",
   "identity provider",
   "identity providers"
  ],
  "ผู้ให้บริการยืนยันตัวตนที่ยืนยันตัวผู้ใช้แทนบริการอื่น",
  "ผู้ยืนยันตัวตนให้บริการอื่น"
 ],
 [
  "OpenID Connect (OIDC)",
  [
   "OIDC",
   "OpenID Connect"
  ],
  "มาตรฐานยืนยันตัวตนบน OAuth 2.0 ที่ส่ง ID token ให้แอป",
  "ยืนยันตัวตนด้วย ID token"
 ],
 [
  "SCIM",
  [
   "SCIM",
   "Cross-domain Identity Management (SCIM)"
  ],
  "มาตรฐานซิงก์ผู้ใช้และกลุ่มโดยอัตโนมัติระหว่าง IdP กับแอป",
  "ซิงก์ผู้ใช้อัตโนมัติ"
 ],
 [
  "AWS IAM Identity Center",
  [
   "AWS IAM Identity Center",
   "IAM Identity Center",
   "AWS Single Sign-On",
   "AWS SSO",
   "Single Sign-On"
  ],
  "บริการ SSO เข้าหลายบัญชีและแอปจากจุดเดียว กำหนดสิทธิ์ด้วย permission set",
  "SSO เข้าหลายบัญชีจากจุดเดียว"
 ],
 [
  "Permission set",
  [
   "permission set",
   "permission sets"
  ],
  "ชุดสิทธิ์ใน IAM Identity Center ที่สร้าง role ให้บัญชีเป้าหมาย",
  "ชุดสิทธิ์ใน Identity Center"
 ],
 [
  "Access Advisor",
  [
   "Access Advisor"
  ],
  "แสดงบริการที่ user หรือ role เคยเข้าถึงล่าสุด เพื่อลดสิทธิ์ที่ไม่ได้ใช้",
  "ดูบริการที่เคยใช้เพื่อลดสิทธิ์"
 ],
 [
  "IAM Access Analyzer",
  [
   "IAM Access Analyzer",
   "Access Analyzer",
   "Access Analyzer Finding"
  ],
  "ตรวจหา resource ที่เปิดให้เข้าถึงจากนอกบัญชีหรือองค์กร และตรวจ policy",
  "หา resource ที่เปิดให้คนนอก"
 ],
 [
  "ABAC",
  [
   "ABAC",
   "ABACs",
   "attribute-based access control"
  ],
  "ควบคุมสิทธิ์ด้วย tag หรือ attribute ของ principal และ resource",
  "ควบคุมสิทธิ์ด้วย tag"
 ],
 [
  "Multi-factor authentication (MFA)",
  [
   "MFA",
   "multi-factor authentication"
  ],
  "การยืนยันตัวตนหลายปัจจัย เช่น รหัสจากอุปกรณ์ เพิ่มความปลอดภัยจากรหัสผ่านอย่างเดียว",
  "ยืนยันตัวตนหลายปัจจัย"
 ],
 [
  "AWS KMS",
  [
   "AWS Key Management Service (AWS KMS)",
   "AWS Key Management Service",
   "AWS KMS",
   "KMS",
   "KMS key",
   "KMS keys"
  ],
  "บริการจัดการ key เข้ารหัส ใช้เข้ารหัสข้อมูลในบริการ AWS และควบคุมสิทธิ์ด้วย key policy",
  "บริการจัดการ key เข้ารหัส"
 ],
 [
  "Customer managed key",
  [
   "customer managed key",
   "customer managed keys",
   "customer-managed key",
   "customer-managed keys"
  ],
  "KMS key ที่ลูกค้าสร้างและกำหนด key policy เอง",
  "key ที่ลูกค้าจัดการเอง"
 ],
 [
  "Key policy",
  [
   "key policy",
   "key policies"
  ],
  "policy ที่แนบกับ KMS key กำหนดว่าใครใช้ key นั้นได้",
  "policy ของ KMS key"
 ],
 [
  "Envelope encryption",
  [
   "envelope encryption"
  ],
  "เข้ารหัสข้อมูลด้วย data key แล้วเข้ารหัส data key นั้นด้วย KMS key",
  "เข้ารหัส data key ด้วย KMS"
 ],
 [
  "SSE-S3",
  [
   "SSE-S3"
  ],
  "การเข้ารหัสฝั่ง server ของ S3 ที่ S3 จัดการ key ให้เอง",
  "S3 จัดการ key ให้"
 ],
 [
  "SSE-KMS",
  [
   "SSE-KMS"
  ],
  "การเข้ารหัสฝั่ง server ของ S3 ด้วย KMS key ซึ่งมี audit และควบคุมสิทธิ์ได้",
  "เข้ารหัส S3 ด้วย KMS key"
 ],
 [
  "SSE-C",
  [
   "SSE-C"
  ],
  "การเข้ารหัสฝั่ง server ของ S3 ด้วย key ที่ลูกค้าส่งมาในทุกคำขอ โดย AWS ไม่เก็บ key",
  "ลูกค้าส่ง key เอง"
 ],
 [
  "Server-side encryption (SSE)",
  [
   "SSE"
  ],
  "การเข้ารหัสข้อมูลที่ฝั่ง server ก่อนเก็บลงดิสก์",
  "เข้ารหัสฝั่ง server"
 ],
 [
  "AES-256",
  [
   "AES-256"
  ],
  "อัลกอริทึมเข้ารหัสแบบ symmetric ที่ใช้คีย์ขนาด 256 บิต",
  "อัลกอริทึมเข้ารหัส 256 บิต"
 ],
 [
  "AWS CloudHSM",
  [
   "AWS CloudHSM",
   "CloudHSM"
  ],
  "HSM แบบเฉพาะลูกค้า ลูกค้าควบคุม key เองทั้งหมด",
  "HSM เฉพาะลูกค้าควบคุม key เอง"
 ],
 [
  "AWS Secrets Manager",
  [
   "AWS Secrets Manager",
   "Secrets Manager"
  ],
  "เก็บ secret เช่น รหัสผ่านและ API key และหมุนเวียน (rotate) ให้อัตโนมัติได้",
  "เก็บและหมุน secret อัตโนมัติ"
 ],
 [
  "AWS Directory Service",
  [
   "AWS Directory Service",
   "Directory Service"
  ],
  "บริการ directory แบบ managed สำหรับ Microsoft AD หรือ Simple AD",
  "directory แบบ managed"
 ],
 [
  "AWS Managed Microsoft AD",
  [
   "AWS Managed Microsoft AD",
   "Managed Microsoft AD",
   "Microsoft Active Directory"
  ],
  "Active Directory ที่ AWS จัดการให้บน Windows Server และสร้าง trust กับ AD ที่ on-premises ได้",
  "Active Directory ที่ AWS จัดการ"
 ],
 [
  "AWS Directory Service Simple AD",
  [
   "AWS Directory Service Simple AD",
   "Simple AD"
  ],
  "directory ขนาดเล็กที่เข้ากันได้กับ Samba และไม่รองรับ trust",
  "directory ขนาดเล็กไม่รองรับ trust"
 ],
 [
  "AD Connector",
  [
   "AD Connector"
  ],
  "proxy ที่ส่งคำขอ directory ไปยัง AD on-premises โดยไม่เก็บข้อมูลผู้ใช้บน AWS",
  "proxy ไป AD on-premises"
 ],
 [
  "Active Directory",
  [
   "Active Directory",
   "Azure Active Directory"
  ],
  "บริการ directory ของ Microsoft สำหรับจัดการผู้ใช้และคอมพิวเตอร์ในองค์กร",
  "directory ของ Microsoft ในองค์กร"
 ],
 [
  "AD FS",
  [
   "AD FS",
   "Active Directory Federation Services",
   "Active Directory Federation Services (AD FS)"
  ],
  "บริการ federation ของ Microsoft ที่ออก SAML token ให้แอปและ AWS",
  "federation ของ Microsoft ที่ออก SAML"
 ],
 [
  "Amazon GuardDuty",
  [
   "Amazon GuardDuty",
   "GuardDuty"
  ],
  "บริการตรวจจับภัยคุกคามจากการวิเคราะห์ log ของ CloudTrail, DNS และ VPC flow logs",
  "ตรวจจับภัยคุกคามจาก log"
 ],
 [
  "AWS Security Hub",
  [
   "AWS Security Hub",
   "Security Hub"
  ],
  "รวม finding ด้านความปลอดภัยจากหลายบริการไว้ที่เดียวและตรวจตาม standard",
  "รวม finding ด้านความปลอดภัย"
 ],
 [
  "Amazon Inspector",
  [
   "Amazon Inspector",
   "Inspector"
  ],
  "สแกนช่องโหว่ของ EC2, container image และ Lambda",
  "สแกนช่องโหว่"
 ],
 [
  "Amazon Detective",
  [
   "Amazon Detective",
   "Detective"
  ],
  "วิเคราะห์และสืบสวนต้นเหตุของ finding ด้านความปลอดภัยด้วยกราฟ",
  "สืบสวนต้นเหตุของภัยคุกคาม"
 ],
 [
  "AWS Audit Manager",
  [
   "AWS Audit Manager",
   "Audit Manager"
  ],
  "รวบรวมหลักฐานการตรวจสอบ compliance โดยอัตโนมัติ",
  "รวบรวมหลักฐาน audit"
 ],
 [
  "AWS Resource Access Manager (AWS RAM)",
  [
   "AWS Resource Access Manager (AWS RAM)",
   "AWS Resource Access Manager",
   "AWS RAM",
   "Resource Access Manager"
  ],
  "แชร์ resource เช่น subnet หรือ Transit Gateway ข้ามบัญชีโดยไม่ต้องสร้างซ้ำ",
  "แชร์ resource ข้ามบัญชี"
 ],
 [
  "AWS Network Manager",
  [
   "AWS Network Manager",
   "Network Manager"
  ],
  "จัดการและมองเห็นเครือข่ายทั่วองค์กรที่เชื่อม on-premises กับ AWS",
  "มองและจัดการเครือข่ายรวม"
 ],
 [
  "Amazon Resource Name (ARN)",
  [
   "Amazon Resource Name (ARN)",
   "Amazon Resource Name",
   "ARN",
   "ARNs"
  ],
  "ชื่อเฉพาะสากลของ resource ใน AWS",
  "ชื่อเฉพาะของ resource"
 ],
 [
  "TLS",
  [
   "TLS",
   "TLS 1.2",
   "TLS 1.3"
  ],
  "โปรโตคอลเข้ารหัสการสื่อสารบนเครือข่าย (ผู้สืบทอด SSL)",
  "เข้ารหัสการสื่อสารบนเครือข่าย"
 ],
 [
  "SSL",
  [
   "SSL",
   "SSL/TLS"
  ],
  "โปรโตคอลเข้ารหัสรุ่นเก่า ปัจจุบันถูกแทนด้วย TLS",
  "โปรโตคอลเข้ารหัสรุ่นเก่า"
 ],
 [
  "CORS",
  [
   "CORS",
   "Cross-Origin Resource Sharing",
   "Access-Control-Allow-Origin"
  ],
  "กลไกที่เบราว์เซอร์ใช้อนุญาตคำขอข้าม origin ตามนโยบายของ server",
  "อนุญาต request ข้าม origin"
 ],
 [
  "SSH",
  [
   "SSH"
  ],
  "โปรโตคอลเข้าถึง shell ของเครื่องแบบเข้ารหัส ใช้พอร์ต 22",
  "เข้า shell แบบเข้ารหัส (พอร์ต 22)"
 ],
 [
  "RDP",
  [
   "RDP"
  ],
  "โปรโตคอลเข้าถึงเดสก์ท็อป Windows ใช้พอร์ต 3389",
  "เข้าเดสก์ท็อป Windows (พอร์ต 3389)"
 ],
 [
  "EC2 Instance Connect",
  [
   "EC2 Instance Connect",
   "EC2 Instance Connect CLI"
  ],
  "เข้า shell ของ EC2 ผ่าน SSH ด้วย key ชั่วคราวที่ส่งผ่าน API ไม่ต้องจัดการ key ถาวร",
  "SSH ด้วย key ชั่วคราว"
 ],
 [
  "API key",
  [
   "API key",
   "API keys",
   "API Key"
  ],
  "รหัสที่ระบุ client ที่เรียก API และใช้ควบคุม usage plan ได้",
  "รหัสระบุ client ของ API"
 ],
 [
  "Tags",
  [
   "tag",
   "tags",
   "resource tag",
   "resource tags"
  ],
  "คู่ key-value ที่ติดกับ resource ใช้จัดกลุ่ม ควบคุมสิทธิ์ และแยกค่าใช้จ่าย",
  "คู่ key-value ติดกับ resource"
 ],
 [
  "S3 Access Point",
  [
   "S3 access point",
   "S3 access points",
   "S3 Access Point",
   "access point",
   "access points",
   "AccessPointNetworkOrigin"
  ],
  "endpoint ที่มี policy ของตัวเองสำหรับเข้า bucket เหมาะกับ dataset ที่แชร์หลายทีม",
  "endpoint แยก policy สำหรับเข้า bucket"
 ],
 [
  "AWS IoT Core",
  [
   "AWS IoT Core",
   "IoT Core",
   "AWS IoT Core Data-ATS"
  ],
  "ให้อุปกรณ์ IoT เชื่อมต่อ cloud ผ่าน MQTT, HTTP และ device shadow",
  "เชื่อมอุปกรณ์ IoT ผ่าน MQTT"
 ],
 [
  "MQTT",
  [
   "MQTT"
  ],
  "โปรโตคอล publish/subscribe ที่เบาสำหรับอุปกรณ์ IoT",
  "pub/sub เบาสำหรับ IoT"
 ],
 [
  "AWS IoT Greengrass",
  [
   "AWS IoT Greengrass",
   "IoT Greengrass",
   "Greengrass"
  ],
  "รัน Lambda และ ML ที่ edge device ในพื้นที่ได้แม้ไม่มีอินเทอร์เน็ต",
  "รัน logic ที่ edge device"
 ],
 [
  "AWS IoT FleetWise",
  [
   "AWS IoT FleetWise",
   "IoT FleetWise"
  ],
  "เก็บและส่งข้อมูลยานพาหนะจาก edge ขึ้น cloud",
  "เก็บข้อมูลยานพาหนะจาก edge"
 ],
 [
  "AWS Data Pipeline",
  [
   "AWS Data Pipeline",
   "Data Pipeline"
  ],
  "บริการย้ายและแปลงข้อมูลระหว่าง AWS และ on-premises ตามตารางเวลา (รุ่นเก่า)",
  "ย้ายและแปลงข้อมูลตามตาราง (รุ่นเก่า)"
 ],
 [
  "AWS Data Exchange",
  [
   "AWS Data Exchange",
   "Data Exchange"
  ],
  "ซื้อและขายชุดข้อมูลจากผู้ให้บริการ third-party",
  "ซื้อขายชุดข้อมูล"
 ],
 [
  "AWS Lake Formation",
  [
   "AWS Lake Formation",
   "Lake Formation"
  ],
  "สร้าง data lake บน S3 และควบคุมสิทธิ์ระดับ table และ column",
  "data lake พร้อมควบคุมสิทธิ์"
 ],
 [
  "Data Catalog",
  [
   "Data Catalog",
   "AWS Glue Data Catalog"
  ],
  "ที่เก็บ metadata ของตารางและ schema ที่ใช้ร่วมกันกับ Athena, EMR และ Redshift Spectrum",
  "เก็บ metadata ของข้อมูล"
 ],
 [
  "Apache Parquet",
  [
   "Apache Parquet",
   "Parquet"
  ],
  "รูปแบบไฟล์แบบ columnar ที่บีบอัดได้ดี เหมาะกับการ query ด้วย Athena",
  "ไฟล์แบบ columnar"
 ],
 [
  "Apache Flink",
  [
   "Apache Flink"
  ],
  "framework ประมวลผล stream แบบ stateful ซึ่ง Managed Service for Apache Flink ใช้รัน",
  "ประมวลผล stream แบบ stateful"
 ],
 [
  "Kinesis Data Analytics",
  [
   "Kinesis Data Analytics"
  ],
  "วิเคราะห์ข้อมูล streaming ด้วย SQL หรือ Apache Flink (ปัจจุบันเรียก Managed Service for Apache Flink)",
  "วิเคราะห์ stream ด้วย SQL หรือ Flink"
 ],
 [
  "ETL",
  [
   "ETL"
  ],
  "Extract-Transform-Load คือดึง แปลง และโหลดข้อมูลไปยังปลายทาง",
  "ดึง แปลง โหลดข้อมูล"
 ],
 [
  "RDS Data API",
  [
   "Data API",
   "RDS Data API"
  ],
  "เรียก SQL ผ่าน HTTP ไปยัง Aurora โดยไม่ต้องเปิด connection ถาวร",
  "เรียก SQL ผ่าน HTTP"
 ],
 [
  "Concurrency Scaling",
  [
   "Concurrency Scaling"
  ],
  "Redshift เพิ่ม cluster ชั่วคราวเมื่อมี query จำนวนมากพร้อมกัน",
  "เพิ่ม cluster ชั่วคราวตามโหลด"
 ],
 [
  "Route 53 Resolver",
  [
   "Route 53 Resolver",
   "Resolver"
  ],
  "DNS resolver ที่ส่ง query ระหว่าง VPC กับ on-premises",
  "resolve DNS ระหว่าง VPC กับ on-premises"
 ],
 [
  "UltraWarm",
  [
   "UltraWarm"
  ],
  "tier ของ OpenSearch สำหรับข้อมูล log ที่เข้าถึงไม่บ่อย ราคาถูกกว่า",
  "tier ราคาถูกของ OpenSearch"
 ],
 [
  "Splunk",
  [
   "Splunk"
  ],
  "แพลตฟอร์มวิเคราะห์ log และ SIEM ของบริษัทภายนอก",
  "แพลตฟอร์ม log/SIEM ภายนอก"
 ],
 [
  "Babelfish for Aurora PostgreSQL",
  [
   "Babelfish",
   "Babelfish for Aurora PostgreSQL"
  ],
  "ชั้นที่ทำให้ Aurora PostgreSQL รับคำสั่ง T-SQL ของ SQL Server ได้",
  "รับ T-SQL บน Aurora PostgreSQL"
 ],
 [
  "Amazon Connect",
  [
   "Amazon Connect"
  ],
  "บริการ contact center บน cloud",
  "contact center บน cloud"
 ],
 [
  "Contact Lens",
  [
   "Contact Lens"
  ],
  "วิเคราะห์บทสนทนาใน Amazon Connect ด้วย ML",
  "วิเคราะห์การสนทนาด้วย ML"
 ],
 [
  "Contact Control Panel (CCP)",
  [
   "Contact Control Panel (CCP)",
   "Contact Control Panel",
   "CCP"
  ],
  "หน้าจอของ agent ใน Amazon Connect",
  "หน้าจอของ agent"
 ],
 [
  "Amazon Pinpoint",
  [
   "Amazon Pinpoint",
   "Pinpoint"
  ],
  "บริการ engage ลูกค้าผ่านอีเมล SMS และ push ตามกลุ่มผู้ใช้",
  "ส่งข้อความหลายช่องทางตามกลุ่ม"
 ],
 [
  "Amazon WorkSpaces",
  [
   "Amazon WorkSpaces",
   "Amazon Workspaces",
   "Amazon Workspace",
   "WorkSpaces"
  ],
  "เดสก์ท็อปเสมือน (VDI) บน Windows หรือ Linux ที่ AWS จัดการ",
  "เดสก์ท็อปเสมือนที่ AWS จัดการ"
 ],
 [
  "Amazon Managed Grafana",
  [
   "Amazon Managed Grafana",
   "Grafana"
  ],
  "dashboard แบบ managed สำหรับ metrics และ log",
  "dashboard แบบ managed"
 ],
 [
  "Amazon CodeGuru",
  [
   "Amazon CodeGuru",
   "CodeGuru"
  ],
  "บริการ ML ที่รีวิวโค้ดและหาจุดที่ทำงานไม่มีประสิทธิภาพ",
  "รีวิวโค้ดด้วย ML"
 ],
 [
  "Amazon Monitron",
  [
   "Amazon Monitron"
  ],
  "ระบบ IoT ตรวจสอบเครื่องจักรอุตสาหกรรมด้วย sensor และ ML",
  "ตรวจเครื่องจักรด้วย sensor และ ML"
 ],
 [
  "Amazon Lookout",
  [
   "Amazon Lookout"
  ],
  "บริการ ML ตรวจหาความผิดปกติจากข้อมูล sensor หรือข้อมูลธุรกิจ",
  "ตรวจความผิดปกติด้วย ML"
 ],
 [
  "S3 Inventory",
  [
   "S3 Inventory"
  ],
  "รายงานรายการ object และ metadata ใน bucket ออกเป็นไฟล์ CSV หรือ Parquet ตามกำหนดเวลา",
  "รายงานรายการ object ใน bucket"
 ],
 [
  "PutObject",
  [
   "PutObject"
  ],
  "API ของ S3 ที่อัปโหลด object เข้า bucket",
  "API อัปโหลด object ไป S3"
 ],
 [
  "GetObject",
  [
   "GetObject"
  ],
  "API ของ S3 ที่ดาวน์โหลด object",
  "API ดาวน์โหลด object"
 ],
 [
  "CopyObject",
  [
   "CopyObject",
   "CopyObject API"
  ],
  "API ของ S3 ที่คัดลอก object ภายใน S3 โดยไม่ต้องดาวน์โหลดมาก่อน",
  "API คัดลอก object ภายใน S3"
 ],
 [
  "CreateBucket",
  [
   "CreateBucket"
  ],
  "API ของ S3 ที่สร้าง bucket ใหม่",
  "API สร้าง bucket"
 ],
 [
  "EBS snapshot",
  [
   "EBS snapshot",
   "EBS snapshots"
  ],
  "สำเนาจุดเวลาของ EBS volume ที่เก็บใน S3 ภายในระบบ AWS",
  "สำเนา EBS volume ณ เวลาหนึ่ง"
 ],
 [
  "Point-in-time recovery (PITR)",
  [
   "point-in-time recovery",
   "point-in-time restore",
   "PITR"
  ],
  "กู้คืนฐานข้อมูลหรือตารางไปยังเวลาใดก็ได้ในช่วงที่เปิดไว้",
  "กู้คืนไปยังเวลาที่ต้องการ"
 ],
 [
  "Global secondary index (GSI)",
  [
   "global secondary index",
   "global secondary indexes",
   "GSI",
   "GSIs"
  ],
  "index ของ DynamoDB ที่ใช้ partition key ต่างจากตารางหลัก",
  "index ที่ key ต่างจากตารางหลัก"
 ],
 [
  "Local secondary index (LSI)",
  [
   "local secondary index",
   "local secondary indexes",
   "LSI"
  ],
  "index ของ DynamoDB ที่ใช้ partition key เดิมแต่ sort key ต่างกัน",
  "index ที่ใช้ partition key เดิม"
 ],
 [
  "Partition key",
  [
   "partition key",
   "partition keys"
  ],
  "คีย์หลักที่ DynamoDB ใช้กระจายข้อมูลไปยังแต่ละ partition",
  "คีย์กระจายข้อมูล"
 ],
 [
  "Sort key",
  [
   "sort key",
   "sort keys"
  ],
  "คีย์ที่เรียงข้อมูลภายในพาร์ทิชันเดียวกัน",
  "คีย์เรียงข้อมูลในพาร์ทิชัน"
 ],
 [
  "Strongly consistent read",
  [
   "strongly consistent",
   "Strongly consistent",
   "strongly consistent read",
   "strongly consistent reads"
  ],
  "การอ่านที่ได้ข้อมูลล่าสุดเสมอ แต่ใช้ความจุมากกว่า",
  "อ่านได้ข้อมูลล่าสุดเสมอ"
 ],
 [
  "Eventually consistent read",
  [
   "eventually consistent",
   "Eventually consistent",
   "eventually consistent read",
   "eventually consistent reads"
  ],
  "การอ่านที่อาจได้ข้อมูลเก่าชั่วครู่ แต่ถูกและเร็วกว่า",
  "อาจได้ข้อมูลเก่าชั่วครู่ แต่ถูกกว่า"
 ],
 [
  "RCU",
  [
   "RCU",
   "RCUs",
   "read capacity unit",
   "read capacity units"
  ],
  "หน่วยความจุการอ่านของ DynamoDB (1 RCU อ่านได้ 4 KB ต่อวินาทีแบบ strongly consistent)",
  "หน่วยความจุการอ่านของ DynamoDB"
 ],
 [
  "WCU",
  [
   "WCU",
   "WCUs",
   "write capacity unit",
   "write capacity units"
  ],
  "หน่วยความจุการเขียนของ DynamoDB (1 WCU เขียนได้ 1 KB ต่อวินาที)",
  "หน่วยความจุการเขียนของ DynamoDB"
 ],
 [
  "IOPS",
  [
   "IOPS"
  ],
  "จำนวนการอ่านหรือเขียนต่อวินาทีของ storage",
  "จำนวน I/O ต่อวินาที"
 ],
 [
  "DNS",
  [
   "DNS",
   "DNS server",
   "DNS servers",
   "DNS query",
   "DNS queries"
  ],
  "ระบบแปลงชื่อโดเมนเป็น IP address",
  "แปลงชื่อโดเมนเป็น IP"
 ],
 [
  "CNAME record",
  [
   "CNAME",
   "CNAME record",
   "CNAME records"
  ],
  "DNS record ที่ชี้ชื่อหนึ่งไปยังอีกชื่อ และใช้ที่ apex ของโดเมนไม่ได้",
  "ชี้ชื่อโดเมนไปอีกชื่อ"
 ],
 [
  "Alias record",
  [
   "alias record",
   "alias records",
   "Alias record",
   "Route 53 alias"
  ],
  "record ของ Route 53 ที่ชี้ไปยัง AWS resource ได้แม้อยู่ที่ apex ของโดเมน",
  "record ชี้ไป AWS resource ได้ที่ apex"
 ],
 [
  "BGP",
  [
   "BGP"
  ],
  "โปรโตคอลแลกเปลี่ยนเส้นทางระหว่างเครือข่าย ใช้กับ Direct Connect และ VPN",
  "โปรโตคอลแลกเปลี่ยนเส้นทาง"
 ],
 [
  "VPN",
  [
   "VPN",
   "VPNs"
  ],
  "อุโมงค์เข้ารหัสที่สร้างผ่านอินเทอร์เน็ต",
  "อุโมงค์เข้ารหัสผ่านอินเทอร์เน็ต"
 ],
 [
  "IPsec",
  [
   "IPSec",
   "IPsec"
  ],
  "ชุดโปรโตคอลเข้ารหัสระดับ network layer ที่ VPN ใช้",
  "โปรโตคอลเข้ารหัสระดับ IP"
 ],
 [
  "TCP",
  [
   "TCP"
  ],
  "โปรโตคอลส่งข้อมูลแบบเชื่อมต่อและเชื่อถือได้",
  "โปรโตคอลแบบเชื่อมต่อ"
 ],
 [
  "UDP",
  [
   "UDP"
  ],
  "โปรโตคอลส่งข้อมูลแบบไม่เชื่อมต่อ เร็วกว่าแต่ไม่รับประกันการส่งถึง",
  "โปรโตคอลแบบไม่เชื่อมต่อ"
 ],
 [
  "HTTP",
  [
   "HTTP"
  ],
  "โปรโตคอลการสื่อสารของเว็บ",
  "โปรโตคอลเว็บ"
 ],
 [
  "HTTPS",
  [
   "HTTPS"
  ],
  "HTTP ที่เข้ารหัสด้วย TLS",
  "HTTP ที่เข้ารหัสด้วย TLS"
 ],
 [
  "URL",
  [
   "URL",
   "URLs"
  ],
  "ที่อยู่ของทรัพยากรบนเว็บ",
  "ที่อยู่ของทรัพยากรบนเว็บ"
 ],
 [
  "Anycast IP",
  [
   "anycast",
   "Anycast"
  ],
  "IP เดียวที่ประกาศจากหลายตำแหน่ง traffic จะไปยังตำแหน่งที่ใกล้ที่สุด",
  "IP เดียวจากหลายตำแหน่ง"
 ],
 [
  "Access control list (ACL)",
  [
   "ACL",
   "ACLs"
  ],
  "รายการควบคุมการเข้าถึงของ S3 หรือ network",
  "รายการควบคุมการเข้าถึง"
 ],
 [
  "IP set",
  [
   "IPSet",
   "IP set",
   "IP sets"
  ],
  "กลุ่ม IP address ที่ใช้ใน rule ของ WAF หรือ Network Firewall",
  "กลุ่ม IP ที่ใช้ใน rule"
 ],
 [
  "Availability Zone (AZ)",
  [
   "Availability Zone",
   "Availability Zones",
   "Availability Zone-specific",
   "Availability Zones (AZs)",
   "AZ",
   "AZs"
  ],
  "data center แยกกันหนึ่งแห่งหรือหลายแห่งภายใน Region เชื่อมกันด้วยเครือข่ายความเร็วสูง",
  "data center แยกภายใน Region"
 ],
 [
  "AWS Region",
  [
   "AWS Region",
   "AWS Regions"
  ],
  "กลุ่ม AZ ทางภูมิศาสตร์ที่แยกจากกัน ข้อมูลไม่ออกนอก Region เว้นแต่กำหนดไว้",
  "กลุ่ม AZ ทางภูมิศาสตร์"
 ],
 [
  "Edge location",
  [
   "edge location",
   "edge locations",
   "Edge location",
   "Edge locations"
  ],
  "จุดกระจาย cache ของ CloudFront ทั่วโลก",
  "จุด cache ของ CloudFront"
 ],
 [
  "DR Region",
  [
   "DR Region",
   "DR Regions"
  ],
  "Region สำรองที่ใช้ดำเนินการ disaster recovery",
  "Region สำรองเมื่อเกิดภัยพิบัติ"
 ],
 [
  "Application Recovery Controller",
  [
   "Application Recovery Controller",
   "Route 53 Application Recovery Controller"
  ],
  "ควบคุม failover ของแอปข้ามหลาย Region ด้วย routing control",
  "ควบคุม failover ข้าม Region"
 ],
 [
  "EC2 Auto Scaling rolling update",
  [
   "AutoScalingRollingUpdate",
   "UpdatePolicy"
  ],
  "นโยบายอัปเดต Auto Scaling group ทีละชุดเมื่อมีการเปลี่ยน template",
  "อัปเดต ASG ทีละชุด"
 ],
 [
  "MySQL",
  [
   "MySQL",
   "MySQL DB",
   "MySQL DB instance",
   "MySQL database"
  ],
  "ระบบฐานข้อมูลเชิงสัมพันธ์แบบโอเพนซอร์ส ที่ RDS รองรับ",
  "ฐานข้อมูลเชิงสัมพันธ์โอเพนซอร์ส"
 ],
 [
  "PostgreSQL",
  [
   "PostgreSQL",
   "PostgreSQL DB"
  ],
  "ระบบฐานข้อมูลเชิงสัมพันธ์แบบโอเพนซอร์ส ที่รองรับ JSON และ extension",
  "ฐานข้อมูลเชิงสัมพันธ์โอเพนซอร์ส"
 ],
 [
  "Microsoft SQL Server",
  [
   "SQL Server",
   "Microsoft SQL Server"
  ],
  "ระบบฐานข้อมูลของ Microsoft ที่ RDS รองรับ",
  "ฐานข้อมูลของ Microsoft"
 ],
 [
  "MongoDB",
  [
   "MongoDB",
   "MongoDB compatibility",
   "with MongoDB compatibility"
  ],
  "ฐานข้อมูล document แบบ NoSQL ที่ DocumentDB มี API เข้ากันได้",
  "ฐานข้อมูล document NoSQL"
 ],
 [
  "SQL",
  [
   "SQL"
  ],
  "ภาษา query ของฐานข้อมูลเชิงสัมพันธ์",
  "ภาษา query ของฐานข้อมูล"
 ],
 [
  "Redis",
  [
   "Redis",
   "Redis OSS"
  ],
  "ฐานข้อมูล key-value ใน memory ที่รองรับโครงสร้างข้อมูลหลายแบบ",
  "key-value ใน memory"
 ],
 [
  "Kubernetes",
  [
   "Kubernetes"
  ],
  "ระบบโอเพนซอร์สสำหรับ orchestrate container",
  "orchestrate container"
 ],
 [
  "Docker",
  [
   "Docker"
  ],
  "แพลตฟอร์มสร้างและรัน container",
  "สร้างและรัน container"
 ],
 [
  "Infrastructure as code (IaC)",
  [
   "infrastructure as code",
   "Infrastructure as code",
   "IaC"
  ],
  "จัดการ infrastructure ด้วย template หรือโค้ด ทำซ้ำได้และตรวจสอบได้",
  "จัดการ infrastructure ด้วยโค้ด"
 ],
 [
  "Serverless",
  [
   "serverless"
  ],
  "รูปแบบที่ไม่ต้องจัดการเซิร์ฟเวอร์ และคิดค่าใช้จ่ายตามการใช้งาน",
  "ไม่ต้องจัดการเซิร์ฟเวอร์"
 ],
 [
  "Microservices",
  [
   "microservices",
   "microservice"
  ],
  "สถาปัตยกรรมที่แบ่งแอปเป็น service เล็กๆ ที่ deploy แยกกันได้",
  "แบ่งแอปเป็น service เล็ก"
 ],
 [
  "Monolithic architecture",
  [
   "monolithic",
   "monolith"
  ],
  "สถาปัตยกรรมที่รวมทุกส่วนของแอปไว้ในหน่วยเดียว",
  "แอปหน่วยเดียวรวมทุกส่วน"
 ],
 [
  "Decoupling",
  [
   "decouple",
   "decoupling",
   "decoupled"
  ],
  "แยกส่วนประกอบให้พึ่งพากันน้อยลง เช่น ผ่านคิวหรือ event",
  "แยกส่วนให้พึ่งพากันน้อย"
 ],
 [
  "Idempotent",
  [
   "idempotent",
   "idempotency"
  ],
  "การเรียกซ้ำให้ผลลัพธ์เดิมเสมอ จึงปลอดภัยเมื่อ retry",
  "เรียกซ้ำได้ผลเดิม"
 ],
 [
  "Throttling",
  [
   "throttling",
   "throttle",
   "throttled",
   "rate limiting"
  ],
  "จำกัดอัตราคำขอเพื่อป้องกันการใช้งานเกินและ overload",
  "จำกัดอัตราคำขอ"
 ],
 [
  "Exponential backoff",
  [
   "exponential backoff"
  ],
  "รอนานขึ้นเป็นทวีคูณก่อน retry เพื่อลดภาระระบบ",
  "รอนานขึ้นก่อน retry"
 ],
 [
  "Long polling",
  [
   "long polling"
  ],
  "SQS รอข้อความจนกว่าจะมาหรือหมดเวลา ช่วยลดคำขอที่ว่างเปล่า",
  "รอข้อความ ลดคำขอว่าง"
 ],
 [
  "Fan-out",
  [
   "fan-out",
   "fanout"
  ],
  "ส่งข้อความจาก topic ไปยังหลายคิวหรือบริการพร้อมกัน",
  "กระจายข้อความไปหลาย consumer"
 ],
 [
  "ApproximateAgeOfOldestMessage",
  [
   "ApproximateAgeOfOldestMessage"
  ],
  "metric ของ CloudWatch ที่บอกอายุของข้อความเก่าที่สุดในคิว",
  "metric อายุข้อความเก่าสุดในคิว"
 ],
 [
  "RTO (Recovery Time Objective)",
  [
   "RTO"
  ],
  "ระยะเวลาสูงสุดที่ยอมให้ระบบหยุดทำงานก่อนกู้คืนได้",
  "เวลาหยุดทำงานสูงสุดที่ยอมรับได้"
 ],
 [
  "RPO (Recovery Point Objective)",
  [
   "RPO"
  ],
  "ปริมาณข้อมูลสูงสุดที่ยอมสูญเสียได้ วัดเป็นช่วงเวลาย้อนหลัง",
  "ข้อมูลที่ยอมสูญเสียได้สูงสุด"
 ],
 [
  "Backup and restore",
  [
   "backup and restore"
  ],
  "กลยุทธ์ DR ที่สำรองข้อมูลไว้และกู้คืนเมื่อเกิดเหตุ RTO/RPO สูงที่สุดแต่ถูกที่สุด",
  "กลยุทธ์ DR ถูกแต่กู้ช้า"
 ],
 [
  "Pilot light",
  [
   "pilot light"
  ],
  "กลยุทธ์ DR ที่เก็บเฉพาะส่วนสำคัญ (เช่น ฐานข้อมูล) ทำงานไว้พร้อมเปิดใช้ทั้งระบบเมื่อเกิดเหตุ",
  "กลยุทธ์ DR เปิดเฉพาะส่วนสำคัญไว้"
 ],
 [
  "Warm standby",
  [
   "warm standby"
  ],
  "กลยุทธ์ DR ที่รันระบบขนาดย่อไว้ตลอดและขยายเมื่อเกิดเหตุ",
  "กลยุทธ์ DR ระบบขนาดย่อไว้ตลอด"
 ],
 [
  "Multi-site active-active",
  [
   "multi-site active-active",
   "active-active",
   "Active-active"
  ],
  "กลยุทธ์ DR ที่รันระบบเต็มรูปแบบหลาย Region พร้อมกัน ให้ RTO/RPO ต่ำที่สุดแต่แพงที่สุด",
  "รันหลาย Region พร้อมกัน RTO ต่ำสุด"
 ],
 [
  "Blue/green deployment",
  [
   "blue/green deployment",
   "blue/green deployments",
   "blue/green"
  ],
  "deploy เวอร์ชันใหม่ในสภาพแวดล้อมคู่ขนานแล้วสลับ traffic เมื่อพร้อม",
  "สลับ traffic จากเวอร์ชันเก่าไปใหม่"
 ],
 [
  "Canary deployment",
  [
   "canary deployment",
   "canary release",
   "canary"
  ],
  "ส่ง traffic ให้เวอร์ชันใหม่เพียงบางส่วนก่อน แล้วค่อยๆ เพิ่ม",
  "ทดลองกับ traffic บางส่วนก่อน"
 ],
 [
  "Rolling deployment",
  [
   "rolling deployment",
   "rolling update",
   "rolling updates"
  ],
  "อัปเดต instance ทีละชุดจนครบทั้งกลุ่ม",
  "อัปเดตทีละชุด"
 ],
 [
  "Immutable deployment",
  [
   "immutable deployment",
   "immutable"
  ],
  "สร้าง instance ใหม่ทั้งชุดแทนการอัปเดตของเดิม",
  "สร้างชุดใหม่แทนการอัปเดต"
 ],
 [
  "Lazy loading",
  [
   "lazy loading"
  ],
  "โหลดข้อมูลเมื่อจำเป็นต้องใช้จริงเท่านั้น",
  "โหลดเมื่อจำเป็นต้องใช้"
 ],
 [
  "Stateless",
  [
   "stateless"
  ],
  "ไม่เก็บสถานะของผู้ใช้ไว้ในเครื่อง ทำให้ scale และเปลี่ยนเครื่องได้ง่าย",
  "ไม่เก็บสถานะในเครื่อง"
 ],
 [
  "Stateful",
  [
   "stateful"
  ],
  "เก็บสถานะของผู้ใช้หรือเซสชันไว้กับเครื่องหรือ service",
  "เก็บสถานะไว้ในเครื่อง"
 ],
 [
  "Tiering",
  [
   "tiering"
  ],
  "การย้ายข้อมูลไปยังระดับราคาหรือประสิทธิภาพที่เหมาะสมตามการใช้งาน",
  "ย้ายข้อมูลตามระดับการใช้งาน"
 ]
]
