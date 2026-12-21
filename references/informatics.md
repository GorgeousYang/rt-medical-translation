# 医疗信息学与行业标准术语

DICOM、HL7、IHE、术语标准、院内系统、数据互操作、软件交付。给国际厂商的对接材料里，这一节最容易出错——标准名有官方写法，不能意译。

## 一、DICOM

| 中文 | 英文 | 备注 |
|------|------|------|
| 医学数字成像与通信标准 | Digital Imaging and Communications in Medicine (DICOM) | 官方全称含复数 Communications，NEMA 维护 |
| 信息对象定义 | Information Object Definition (IOD) | Composite IOD / Normalized IOD 两类 |
| 服务类 | Service Class / SOP Class (Service-Object Pair Class) | SOP Instance 为服务对象对实例 |
| DICOM 消息服务元素 | DICOM Message Service Element (DIMSE) | 分 DIMSE-C 与 DIMSE-N |
| 存储请求 | C-STORE | C- 前缀指 Composite，不是 command |
| 查询请求 | C-FIND | MWL 也复用它 |
| 转移请求 | C-MOVE | 由 SCP 向第三方 AE 发起 C-STORE 子操作 |
| 获取请求 | C-GET | 与 C-MOVE 区别是同一 Association 内回传 |
| 连通性验证 | C-ECHO | 俗称 DICOM ping |
| 工作列表 | Modality Worklist (MWL) | 官方名 Modality Worklist Management，不译 work list |
| 存储承诺 | Storage Commitment | 存档方承诺长期保管，与传输成功不等价 |
| 结构化报告 | Structured Report (SR) | 不是 structured reporting |
| RT 结构集 | RT Structure Set | 中文"结构集"，不是"轮廓集合" |
| RT 计划 | RT Plan | |
| RT 剂量 | RT Dose | 含剂量网格、等剂量线、DVH |
| RT 图像 | RT Image | 模拟机、射野影像、DRR 的锥形束几何 |
| RT 离子计划 | RT Ion Plan | 质子 / 重离子，与 RT Plan 分属不同 IOD |
| 增强型 CT 图像 | Enhanced CT Image | 多帧 + 功能组 |
| 标签 | tag (Data Element Tag) | 形如 (0010,0010) |
| 私有标签 | private tag (Private Data Element) | 组号必须为奇数，须由 Private Creator 预留块 |
| 传输语法 | Transfer Syntax | 不写 transmission syntax |
| 一致性声明 | DICOM Conformance Statement | 不写 compliance statement |
| DICOM 网络服务 | DICOMweb | PS3.18 定义的 RESTful 服务统称 |
| 基于 ID 的查询服务 | QIDO-RS | Query based on ID for DICOM Objects – RESTful Services |
| Web 访问 DICOM 对象 | WADO-RS | Web Access to DICOM Objects – RESTful Services |
| Web 存储服务 | STOW-RS | Store Over the Web – RESTful Services |
| 服务类用户 / 服务类提供者 | SCU / SCP | Service Class User / Provider，不译"用户 / 供应商" |
| 唯一标识符 | Unique Identifier (UID) | Study / Series / SOP Instance UID |
| 值表示 | Value Representation (VR) | 如 LO、SQ、OB |
| 检查执行步骤 | Modality Performed Procedure Step (MPPS) | 与 MWL 互补 |
| 查询 / 检索 | Query/Retrieve (Q/R) | |

## 二、HL7 与集成

| 中文 | 英文 | 备注 |
|------|------|------|
| 健康信息交换标准 | Health Level Seven (HL7) | 名称源自 OSI 第 7 层 |
| HL7 第二版 | HL7 Version 2 (HL7 v2) | 管道分隔、MLLP 传输，院内仍为主流 |
| HL7 快速医疗互操作资源 | HL7 Fast Healthcare Interoperability Resources (FHIR) | 是 Interoperability，不是 Interoperable |
| 资源 | resource | FHIR 类型名首字母大写，如 Patient |
| 接口引擎 | interface engine | 亦称 integration engine |
| 入院、出院与转科消息 | Admit, Discharge, Transfer (ADT) | A01 入院、A03 出院、A08 更新 |
| 医嘱消息 | Order Message (ORM) | |
| 检验检查结果消息 | Unsolicited Observation Result (ORU) | ORU^R01 |
| 医疗企业集成 | Integrating the Healthcare Enterprise (IHE) | 不制定标准，做标准的选择与约束 |
| IHE 放射肿瘤域 | IHE Radiation Oncology (IHE-RO) | |
| 集成配置文件 | integration profile | 不写 integration specification |
| 参与角色 | actor | IHE 中保留 actor，不译"演员 / 执行者" |
| 事务 | transaction | 带编号，如 ITI-18、RO-7 |
| 跨企业文档共享 | Cross-Enterprise Document Sharing (XDS) | |
| 底层消息传输协议 | Minimal Lower Layer Protocol (MLLP) | HL7 v2 常用 TCP 封装 |
| 临床文档架构 | Clinical Document Architecture (CDA) | |

## 三、术语标准

| 中文 | 英文 | 备注 |
|------|------|------|
| 系统化医学术语—临床术语 | Systematized Nomenclature of Medicine — Clinical Terms (SNOMED CT) | 官方拼写 Systematized（z） |
| 逻辑观察标识符名称与代码 | Logical Observation Identifiers Names and Codes (LOINC) | Regenstrief Institute 维护 |
| 国际疾病分类第十版 | International Classification of Diseases, Tenth Revision (ICD-10) | WHO 维护 |
| 国际疾病分类临床修订本 | ICD-10, Clinical Modification (ICD-10-CM) | 美国临床修订版，与 ICD-10 不通用 |
| 国际肿瘤疾病分类第三版 | International Classification of Diseases for Oncology, Third Edition (ICD-O-3) | 含部位码与形态学码 |
| 放射学词典 | Radiology Lexicon (RadLex) | RSNA 维护 |
| 统一医学语言系统 | Unified Medical Language System (UMLS) | 美国 NLM |
| 术语服务器 | terminology server | FHIR 语境为 Terminology Service |
| 值集 | value set | 与 code system 区分 |
| 映射 | mapping | FHIR 用 ConceptMap 表达 |
| 编码体系 | coding system / code system | |

## 四、院内系统

| 中文 | 英文 | 备注 |
|------|------|------|
| 医院信息系统 | Hospital Information System (HIS) | |
| 放射科信息系统 | Radiology Information System (RIS) | 预约、登记、报告、计费 |
| 影像归档与通信系统 | Picture Archiving and Communication System (PACS) | |
| 电子病历 | Electronic Medical Record (EMR) | 单机构诊疗记录 |
| 电子健康记录 | Electronic Health Record (EHR) | 跨机构、全生命周期，与 EMR 不混用 |
| 实验室信息系统 | Laboratory Information System (LIS) | |
| 临床信息系统 | Clinical Information System (CIS) | |
| 肿瘤信息系统 | Oncology Information System (OIS) | IHE 文档中对应 actor 为 Treatment Management System (TMS) |
| 治疗计划系统 | Treatment Planning System (TPS) | |
| 预约排程 | scheduling | HL7 对应 SIU 消息族 |
| 报告工作站 | reporting workstation | |
| 影像归档 | image archiving | |
| 长期归档 | Long-Term Archive (LTA) | |
| 厂商中立归档 | Vendor Neutral Archive (VNA) | neutral 不是 neutralized |
| 云 PACS | cloud PACS | |
| 零 footprint 查看器 | zero-footprint viewer | Web 端免安装查看器，不直译 zero-install viewer |
| DICOM 打印 | DICOM print | PS3.4 Print Management |
| 胶片 | film (hardcopy film) | 胶片打印 film printing |

## 五、数据与互操作

| 中文 | 英文 | 备注 |
|------|------|------|
| 互操作性 | interoperability | 不写 interoperatability |
| 互联互通 | interoperability | 政策与测评语境固定译 interoperability，**不是 interconnection / connectivity** |
| 数据集成 | data integration | 与 interoperability 侧重不同 |
| 企业主患者索引 | Enterprise Master Patient Index (EMPI) | 实现一人一码与单一最佳记录 |
| 患者 ID | Patient ID | DICOM (0010,0020)，院内通常即 MRN |
| 访问控制 | access control | 与 authorization（授权）区分 |
| 审计日志 | audit trail | IHE 有 ATNA 规范；audit log 指日志文件本身 |
| 去标识化 | de-identification | DICOM PS3.15 Annex E 用语 |
| 匿名化 | anonymization | 不可逆、无法再识别 |
| 假名化 | pseudonymization | 保留重识别密钥，仍属个人数据（GDPR 4(5)） |
| 数据脱敏 | data masking | 展示层遮蔽，不等同去标识化 |
| 数据保留策略 | data retention policy | 常与 legal hold（法律保留）并列 |
| 备份 | backup | |
| 容灾 | disaster recovery (DR) | 指标为 RTO / RPO |
| 健康信息交换 | Health Information Exchange (HIE) | 区域 / 跨机构交换机制 |

## 六、软件产品与交付

| 中文 | 英文 | 备注 |
|------|------|------|
| 本地部署 | on-premises deployment | 拼写是 on-premises，不是 on-premise |
| 私有云 / 公有云 / 混合云 | private / public / hybrid cloud | |
| 软件即服务 | Software as a Service (SaaS) | |
| 版本号 | version number | 语义化版本 semantic versioning (SemVer) |
| 补丁 | patch | 紧急修复 hotfix |
| 热更新 | hot update | 非标准英文；对外文档按语境改用 hotfix 或 rolling update |
| 灰度发布 | canary release / canary deployment | 不写 gray release |
| 回滚 | rollback | |
| 停机窗口 | maintenance window | 亦称 downtime window |
| 服务等级协议 | Service Level Agreement (SLA) | |
| 可用性 | availability / uptime | |
| 并发 | concurrency | 并发用户数 concurrent users |
| 负载均衡 | load balancing | 组件 load balancer |
| 容器化 | containerization | |
| 微服务 | microservices | |
| 应用程序编程接口 | Application Programming Interface (API) | |
| 软件开发工具包 | Software Development Kit (SDK) | |
| 命令行接口 | Command-Line Interface (CLI) | |
| 单点登录 | single sign-on (SSO) | 不写 single-sign-on 作动词 |
| 基于角色的访问控制 | Role-Based Access Control (RBAC) | |
