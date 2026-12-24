# 术语口径

本文件是核心表：企业名写法参考、技术缩写、放疗主干术语、锁定与轮换边界、常见错译。领域细表在另外五份，按内容翻：`imaging.md`（影像模态参数伪影）、`algorithms.md`（算法与 AI 指标）、`dosimetry.md`（剂量学与临床）、`anatomy.md` 与 `tg263-structures.md`（解剖与标准结构名）、`informatics.md`（DICOM / HL7 / 系统对接）、`regulatory.md`（法规与质量体系）。

某中文术语是否为国家规范词、国标给出的英文对应词是什么，查 `gbt17857-terms.md`（GB/T 17857—1999，426 条中英对照）。该表英文是 1999 年原文对应词，与现行口径概念重合、英文为旧写法的词条已剔除；中文规范出处可用，英文表面形式仍按本文件消歧规则与 locked-phrasing.md 现行口径判定，不因国标写了某英文就照搬。

## 企业名写法参考（不强制全称）

厂商名的全称与缩写按原文或目标读者的习惯取舍，不再硬性要求写全称。同一实体须保持可识别且指称一致；首次全称后用已说明的缩写不构成混乱。项目已确认的品牌名称依其适用范围沿用，不把全部厂商名都自动设为硬锁。

| 中文 / 俗称 | 参考英文写法 |
|-------------|-------------|
| 大医 | Our United |
| 新华 | Shinva |
| 联影 | United Imaging |
| 通用电气 / GE医疗 | GE / General Electric（按实体及语境选用；全称与缩写可在指称清楚时并用） |
| 射波刀 / CK | CyberKnife |
| 螺旋断层 / TOMO | Tomo / TomoTherapy（大小写按所选写法统一，不混用 TOMO） |

并列时逐个独立写，不把后一家挂到前一家名下。

正例：`Accuray Tomo and CyberKnife, Our United and Shinva`
反例：把 Shinva 写成 Accuray 名下。

## 技术缩写（依受众决定是否展开）

常见放疗缩写包括 TPS、DVH、ROI、OAR、DICOM、PACS、HIS、CBCT、ART、MLC、IMRT、VMAT、SBRT、SRS、IGRT、EBRT、QA、NMPA。

缩写的展开方式取决于读者：一般读者在首次出现时给全称和缩写；已确认的专业汇报听众可直接使用其熟悉的标准缩写，不必机械地首现展开。少见、歧义或可能妨碍理解的缩写仍需简释。无论是否展开，同一概念的缩写及大小写须全稿一致。

## 术语的确认与使用

本文件负责核查专业概念、标准名称、项目口径及候选译法的依据与适用范围。先结合上下文确认当前所指、义项及用途，再决定采用哪种表达。标准化对象可以是词，也可以是具有专门含义的词组或更长表达。

词汇在篇章中需要多大程度的稳定、普通措辞何时变化，以及怎样通过代指和句式调整改善行文，统一按 writing-style.md 判断。篇内建立的主题或分类名称按当前材料的识别与回指需要使用，适用范围记录到当前材料或已确认项目。

### 五类术语状态（不代表语义判断的优先级）

| 级别 | 判定 | 处理 | 例 |
|---|---|---|---|
| L1 标准锁定 | 已核实适用标准对当前所指规定的名称或标识 | 按适用标准保留名称／标识；允许的缩写和语法变形仍依标准及语境 | organ at risk、DICOM（含复数 Communications）、TG-263 结构名、NMPA |
| L2 项目锁定 | 项目已确认适用于当前概念的写法 | 在确认范围内沿用约定形式，按最新用户指示及允许的语法变化使用 | online ART、dose recalculation、dosimetric verification |
| L3 等价候选 | 在当前所指和用途下已核实等价的表达 | 可按搭配、话题和读者选择；新增候选需核义，不能仅为避重轮换 | contouring / delineation / segmentation |
| L4 语境分化 | 一个中文词对应的几个英文，各指不同对象、环节或语域 | 按所指定，不按语感、不按避免重复换 | plan → treatment plan（剂量实体）/ proposal（待批文件）/ options（待选方案） |
| L5 无定论 | 查不到权威出处，或文献本身写法不统一 | 不硬造官方感写法：改写句子避开，或首次出现处给定义后自定并在术语表标注，同篇沿用一个 | plan of the day 的 POD / POTD / PoD 三种并存；一键式工作流 |

判定顺序：先结合上下文确定当前所指、环节、范围和语域，排除不同义项（L4）；再核实是否有适用于这个所指的标准名称（L1）或项目确认口径（L2）；其余候选按当前语境是否等价判断（L3），不确定则记录问题或保留合理概括（L5）。标准与项目口径冲突时报告冲突，不能默默覆盖。

锁定不能先于消歧，也不能跨义项套用。有标准定义不等于只能采用一种英文表面形式；只有适用规范或用户确认确实限制写法时才锁定。项目锁应记录确认来源与适用范围；未经确认的参考译法不能自动升为 L2。

### 将核查结果用于译文

采用标准或项目名称时，记录当前概念、适用写法、确认依据及范围。语法重组仍须保留概念，例如 dose recalculation 可按句法表达为 recalculate the dose。单复数、允许的缩写及完整名称按规范与读者需要使用。逐字指定的名称或标识依其实际要求处理。

误把 predicted plan 写成 predicted dose 会改变对象。调整任何候选表达前，核对它是否仍指当前概念。候选表外的表达也按语义、搭配及领域依据核实，不能仅以出现在哪张表中决定对错。篇内复现与表达变化的完整判断见 writing-style.md。

### 常用候选译法表

下表未注明适用标准或项目确认来源的条目均为参考候选，不自动锁定。斜线不保证任意互换：有些是词形变化，有些须按所指区分，如单次分次与分次安排。标注 L3 也只表示有待在当前语境核实的等价候选；先消歧，再定用法。

| 中文 | 英文（依语境选用） |
|------|-------------|
| 在线自适应 | **online ART** |
| 离线自适应 | offline ART |
| 自适应放疗 | adaptive radiotherapy |
| 剂量重算 | dose recalculation |
| 剂量验证 | dose verification |
| 剂量学验证 | dosimetric verification |
| 危及器官 | organ at risk (OAR) |
| 计划系统 | treatment planning system (TPS) |
| 靶区 | target volume |
| 临床靶区 | clinical target volume (CTV) |
| 计划靶区 | planning target volume (PTV) |
| 大体肿瘤靶区 | gross tumor volume (GTV) |
| 剂量体积直方图 | dose-volume histogram (DVH) |
| 影像引导 | image guidance / image-guided |
| 调强放射治疗 | intensity-modulated radiation therapy (IMRT) |
| 容积旋转调强 | volumetric modulated arc therapy (VMAT) |
| 立体定向体部放疗 | stereotactic body radiation therapy (SBRT) |
| 立体定向放射外科 | stereotactic radiosurgery (SRS) |
| 外照射放疗 | external beam radiation therapy (EBRT) |
| 电子射野影像装置 | electronic portal imaging device (EPID) |
| 锥形束计算机断层扫描 | cone-beam CT (CBCT) |
| 多叶准直器 | multi-leaf collimator (MLC) |
| 机器跳数 / 监测单位 | monitor unit (MU) |
| 分次 / 分次照射 | fraction / fractionation |
| 最大耐受剂量 | maximum tolerated dose (MTD) |
| 质量保证 | quality assurance (QA) |
| 螺旋断层放疗 | helical tomotherapy (Tomo) |
| 射波刀 | CyberKnife |
| 医学影像存档与通信系统 | picture archiving and communication system (PACS) |
| 医院信息系统 | hospital information system (HIS) |
| 定位影像 | 原定位 CT／模拟定位影像与当次摆位影像须依上下文区分；不能仅凭中文“定位”套用 setup image |
| 计划审核 | plan review |
| 计划交付 | plan delivery |
| 自动勾画 / 自动分割 | auto-contouring / auto-segmentation（L3） |
| 勾画 / 靶区勾画 | contouring / delineation / segmentation（L3） |

自适应放疗的流程级词条不重复收在本表，另见 references/art.md。计划库、逐日计划、位置适配与形状适配、合成 CT、剂量累积、逐日剂量这类词只有放在自适应链路里才对得上，单独查会取错。

### 候选表达的语境核查

contouring、delineation、segmentation 等在部分材料中可表达相同任务，具体使用时仍须核对操作、对象和专业用途。作者或项目对它们有实际区分时保留区别。plan 可能是普通安排，也可能在上下文中代指 treatment plan。verification 在受控流程中可能与一般 check 承担不同功能，study 在 DICOM 对象语境也有特定含义。

这些差别用于确定当前义项。选义与依据明确后，按 writing-style.md 处理稳定称谓、必要复现及普通表达变化。

## 英文技术语料的常见错译

同一概念的直译陷阱，逐一核对：

| 中文 | 常见错译 | 正确 |
|------|---------|------|
| 造影剂 | contrast | contrast agent / contrast medium |
| 剂量重算 | dose calculation / dose re-calculate | dose recalculation |
| 危及器官 | dangerous organs / risk organs | organs at risk |
| 计划系统 | plan system | treatment planning system (TPS) |
| 影像引导 | image guide | image guidance / image-guided |
| 自动勾画 | automatic sketching | auto-contouring |
| 处方剂量 | dose prescription | prescription dose |
| 剂量学验证 | dosage verification | dosimetric verification |
| 多叶准直器 | multi leaf collimator device | multi-leaf collimator (MLC) |
| 调强放疗 | intensity strengthened radiotherapy | intensity-modulated radiation therapy (IMRT) |
| 呼吸门控 | breath door control | respiratory gating |
| 随访 | visit follow | follow-up |
| 知情同意 | knowing agreement | informed consent |
| 剂量递增 | dose rising | dose escalation |

其他高频陷阱（英汉同形词，义项需逐一核对）：`contrast`（对比度 / 对照剂）、`discharge`（出院 / 放电）、`model`（模型 / 型号）、`plan`（计划 / 方案）、`study`（研究 / 检查）、`projection`（投影 / 投照）、`block`（挡块 / 分块）、`seed`（粒子源 / 种子）、`field`（射野 / 场）。

## 音译与专名

专名三原则：名从主人（用目标语社区公认英文名）、约定俗成优先（已有国际通用名的产品按通用写法）、音意兼顾只可用于品牌传播类材料（临床、监管、技术文档一律不用）。

正例：`Elekta`、`Siemens Healthineers`、`Synergy`、`General Electric`、`United Imaging`。
反例：自造音译厂商名、把产品名意译成非官方写法、把标准术语拆解（`inflammation of the brain and spinal cord` 而非 `encephalomyelitis`）。

文化专有项三步走：找国际等价物 → 没有就音译 + 一句功能解释 → 绝不硬译成形近义但技术含义不同的英文词。

## 数字规范

- 数字形式服从载体和表达作用。数据表、图表标签、技术参数、百分比及带单位的测量值通常用阿拉伯数字，便于核对，如 approximately 37%、3 mm。普通叙述中的小整数、概括性计数和固定表达按英语习惯及文体处理，如 two main topics；汇报稿还应方便讲者读出。遵循用户、模板或目标出版物的明确格式要求，同类数据保持一致，数值及精确程度须保真。
- 用户明确指定的固定表达和界面标签保留其确认写法；in one place、one-click 等普通表达不因曾出现就永久锁定。
- 数字、单位、误差范围、临床限制条件逐字保留，不得因求流畅而删减。

以上缩写译法为放疗通用规范，与 GitHub 医学术语表（yimmy23/medical-en-zh-glossary，CC0）交叉核对；企业名按本文前节写法参考处理，不强制全称。
