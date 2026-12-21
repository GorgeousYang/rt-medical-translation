# 术语口径

本文件是核心表：企业名写法参考、技术缩写、放疗主干术语、锁定与轮换边界、常见错译。领域细表在另外五份，按内容翻：`imaging.md`（影像模态参数伪影）、`algorithms.md`（算法与 AI 指标）、`dosimetry.md`（剂量学与临床）、`anatomy.md` 与 `tg263-structures.md`（解剖与标准结构名）、`informatics.md`（DICOM / HL7 / 系统对接）、`regulatory.md`（法规与质量体系）。

## 企业名写法参考（不强制全称）

厂商名的全称与缩写按原文或目标读者的习惯取舍，不再硬性要求写全称。同一实体须保持可识别且指称一致；首次全称后用已说明的缩写不构成混乱。客户或项目已确认的品牌名称依其适用范围沿用，不把全部厂商名都自动设为硬锁。

常见写法示例：

| 中文 / 俗称 | 参考英文写法 |
|-------------|-------------|
| 通用电气 / GE医疗 | GE / General Electric（按实体及语境选用；全称与缩写可在指称清楚时并用） |
| 射波刀 / CK | CyberKnife |
| 螺旋断层 / TOMO | Tomo / TomoTherapy（大小写按所选写法统一，不混用 TOMO） |
| 直线加速器 | linear accelerator (Linac) |

以上只作写法参考，不含任何项目的指定口径。翻译具体材料时，以当次任务给出的品牌写法为准；并列时逐个独立写，不把后一家挂到前一家名下。

正例：`Accuray Tomo and CyberKnife, Elekta and Varian`
反例：把 Elekta 写成 Accuray 名下。

## 技术缩写（依受众决定是否展开）

常见放疗缩写包括 TPS、DVH、ROI、OAR、DICOM、PACS、HIS、CBCT、ART、MLC、IMRT、VMAT、SBRT、SRS、IGRT、EBRT、QA、NMPA。

缩写的展开方式取决于读者：一般读者在首次出现时给全称和缩写；已确认的专业汇报听众可直接使用其熟悉的标准缩写，不必机械地首现展开。少见、歧义或可能妨碍理解的缩写仍需简释。无论是否展开，同一概念的缩写及大小写须全稿一致。

## 术语锁级：锁的是概念，不是中文词

本节只管理需要精确识别的专业概念和已确认名称，不管理全部叙述用词。同一个中文词可因义项不同而有不同译法；同一专业概念的表达则须避免被误认为另一概念。普通词语及术语周围的表达按 writing-style.md 灵活选择，不因出现在技术材料中就自动进入锁定。

### 五类术语状态（不代表语义判断的优先级）

| 级别 | 判定 | 处理 | 例 |
|---|---|---|---|
| L1 标准锁定 | 已核实适用标准对当前所指规定的名称或标识 | 按适用标准保留名称／标识；允许的缩写和语法变形仍依标准及语境 | organ at risk、DICOM（含复数 Communications）、TG-263 结构名、NMPA |
| L2 项目锁定 | 无官方唯一写法，但项目已定口径 | 全项目单一写法，跨材料、跨版本一致 | online ART、dose recalculation、dosimetric verification |
| L3 等价候选 | 在当前所指和用途下已核实等价的表达 | 可按搭配、话题和读者选择；新增候选需核义，不能仅为避重轮换 | contouring / delineation / segmentation |
| L4 语境分化 | 一个中文词对应的几个英文，各指不同对象、环节或语域 | 按所指定，不按语感、不按避免重复换 | plan → treatment plan（剂量实体）/ proposal（待批文件）/ options（待选方案） |
| L5 无定论 | 查不到权威出处，或文献本身写法不统一 | 不硬造官方感写法：改写句子避开，或首次出现处给定义后自定并在术语表标注，同篇沿用一个 | plan of the day 的 POD / POTD / PoD 三种并存；一键式工作流 |

判定顺序：先结合上下文确定当前所指、环节、范围和语域，排除不同义项（L4）；再核实是否有适用于这个所指的标准名称（L1）或项目确认口径（L2）；其余候选按当前语境是否等价判断（L3），不确定则记录问题或保留合理概括（L5）。标准与项目口径冲突时报告冲突，不能默默覆盖。

锁定不能先于消歧，也不能跨义项套用。有标准定义不等于只能采用一种英文表面形式；只有适用规范或用户确认确实限制写法时才锁定。项目锁应记录确认来源与适用范围；未经确认的参考译法不能自动升为 L2。

依据：原书指出标准化语篇的词语只占全文 5%–10%，但承载全部重要信息，译法不同会造成严重混乱；科技语篇的锚定对象是**专业概念本身**，不是句法、被动、名词化这些语言手段。所以英文的语序、从句、语态该重组就重组，概念层不动。

### 不算换词的四件事

- **词形变化**：dose recalculation（名词）/ recalculate the dose（动词）/ recalculated dose（分词修饰）。锁的是术语的词干与固定搭配，不是语法形态。
- **全称与缩写并用**：是否首现展开由目标读者决定；已确认的专业汇报听众可直接使用熟悉的标准缩写。选择全称、缩写或两者并用不构成术语变换，但全稿须保持一致。
- **单复数与冠词**：organ at risk / organs at risk 按语法需要变。
- **句式重构**：语态、从句、语序按英文习惯重排，术语本身不动。

### 算换词的四种错

- 同一概念在同一份材料里出现两种非等价英文
- 用了不属于该义项的英文词（predicted plan 写成 predicted dose）
- 在 L1、L2 项上为求通顺换说法
- 未核对所指、搭配与语域就新增或轮换候选表达

正例：全文 `dose recalculation`，第 3 页、第 8 页、第 12 页写法一致。
反例（混用非等价词）：同一份材料里 `predicted plan` 与 `predicted dose` 交替出现，把一份可评估的计划对象说成了剂量。
反例（无依据替换）：未核实语义和实际功能，就将已有专业表达换成 `AI sketching`。错误依据是概念与语域不符，不是候选表外所有表达天然错误。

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

### 候选词在当前语境中的选择

contouring、delineation、segmentation 等在部分材料中可表达相同任务，但不能由它们在文献中共同出现，就推出任意语境可互换。先核对操作、对象及专业用途；作者或项目刻意区分它们时保留区别。若当前所指确实相同，可依据搭配和衔接选词，不为避免复现强行轮换。

### 轮换的边界

复现是否需要调整取决于其功能与上下文，不设次数阈值。术语、对照和步骤可能需要重复；缺少作用的普通用词复现按 writing-style.md 处理。下列分类均须先核当前所指：

**核实当前语境等价后可灵活表达**（L3 与普通词）

- 勾画 ↔ delineation ↔ segmentation
- 自动勾画 ↔ auto-contouring ↔ auto-segmentation
- 普通名词与动词（非术语、非专名），语义确实等价的

**不轮换**（L1、L2 与专名）

- 技术缩写：TPS / DVH / ROI / OAR / CBCT / ART / MLC
- 厂商与企业专名（保持实体可识别；已说明的全称与缩写可并用）：Elekta / Varian / Siemens Healthineers / GE HealthCare / Accuray / Tomo / CyberKnife
- 产品名：Eclipse / ARIA / Ethos / Synergy
- L1 标准术语与 L2 项目锁定项：dose recalculation、online ART、organ at risk 等

**看似可换、其实属 L4 语境分化（不能当同义词换）**

- `plan` 可能是普通安排，也可能在既定上下文中明确代指 treatment plan；需看当前指称。
- `verification` 与 `check` 在受控流程或项目定义中可能承担不同功能，不能仅为避重互换。
- `study` 在 DICOM 对象语境有特定含义，不能不经核义便换为 examination。

这些例子说明所指与用途须先判断，不构成跨语境的永久不等价词表。

候选表帮助核义，不是封闭词库。新增表达有依据且不改变所指时可采用；项目已确认的定义项与名称则按其实际锁定范围保持一致。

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

正例：`Elekta`、`Siemens Healthineers`、`Synergy`、`ViewRay Systems`、`RaySearch`。
反例：自造音译厂商名、把产品名意译成非官方写法、把标准术语拆解（`inflammation of the brain and spinal cord` 而非 `encephalomyelitis`）。

文化专有项三步走：找国际等价物 → 没有就音译 + 一句功能解释 → 绝不硬译成形近义但技术含义不同的英文词。

## 数字规范

- 英文材料：数量、百分比、参数一律用阿拉伯数字（例：约 37% → approximately 37%）。
- 用户明确指定的固定表达和界面标签保留其确认写法；in one place、one-click 等普通表达不因曾出现就永久锁定。
- 数字、单位、误差范围、临床限制条件逐字保留，不得因求流畅而删减。

以上缩写译法为放疗通用规范，与 GitHub 医学术语表（yimmy23/medical-en-zh-glossary，CC0）交叉核对；企业名按本文前节写法参考处理，不强制全称。
