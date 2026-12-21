---
name: rt-medical-translation
description: Chinese-English translation for radiotherapy and medical-imaging documents, PPT slide text, and explicitly requested briefing scripts. First complete a general translation using translation theory and techniques; adapt it to slide layout or spoken delivery only when the task calls for that format.
license: MIT
metadata:
  version: 3.3.1
  display_name: 放疗与医学影像通用翻译、PPT 与汇报稿
---

# 放疗、医学影像中英翻译

## 任务路径

先判定本次操作：

- **新译或用户明确要求从头重译**：先完成下述通用翻译，再按产物加工。
- **审阅、校对或局部修改**：以用户当前文件为基准，在相应范围运用同样的语义分析和表达判断；不默认重译全文，不要求另交一份通用译稿。用户只要检查或方案时不写入文件。
- **接受修改方案后执行**：只落实用户确认的内容；读取最新文件，避免用提案前的旧版本覆盖后续手动编辑。

先确定语言方向、产物、读者、使用目的与修改范围。汇报稿在起草前读取 speech.md，确认专业程度及国家／地区，沿用本任务已有回答；涉及金额时确定币种。语境信息参与第一阶段的词义和语体判断，第二阶段再针对载体加工。两阶段是质量关系，不要求逐句串行操作或交付两份稿件。

新译和重译先完成**通用翻译**：理解源稿，用通用技巧形成自然、准确、可独立交付的目标语译文。然后依据用户任务分流：

| 任务 | 第二阶段 |
|---|---|
| 普通文档或文字翻译 | 直接交付通用译文 |
| 翻译 PPT | 先定用途（当场讲或发出去读），再按原页结构和信息层级加工；只改文字，不改版式，读 references/ppt-style.md |
| 明确要求汇报稿、口播稿、讲稿、演讲稿或 speaker notes | 按听众专业程度、国籍／国家地区及讲述场合加工，依币种口径换算金额；读 references/speech.md |
| 同时需要版面与口播 | 分别以通用译文为基础加工，交叉核对事实 |

只有 PPT 不推断需要讲稿。源稿本身是讲稿也不能代替用户对目标产物的指示。用户要普通翻译时，不强行压成短语或套汇报结构。

## 第一阶段：完成通用翻译

先读 references/theory.md、references/techniques.md；语体判断见 references/writing-style.md。理论用于选择译法，技巧按问题灵活组合。通用译文必须已是自然目标语，不能故意直译后把意义修复留到第二阶段。

1. 读取用户**当前修改的文件**（包括已打开文件中尚未保存的编辑），确认原件路径；多份 DOCX、PPT、备注和图表须登记来源，不能默默选旧稿覆盖用户修改。
2. 明确方向、读者、目的和产物；核对用户已确定的译法及 references/locked-phrasing.md。具体用户指示优先。
3. 建立源内容对应：主张、实体、数值、单位、时间、地点、型号、资质、步骤、条件、例外和立场。多源先比对重复与冲突，冲突不自行糅成新事实。
4. 按概念核对术语，读取 references/terminology.md 和对应领域表。明确官方名称、项目定译、可接受变体及语境分化。术语一致性不扩展为普通用词一律固定；按 writing-style.md 判断词汇复现、近义替换、代指、省略和句式变化。
5. 先理清动作与关系，再运用解包、词性转换、增减、重复、正反表达、切分合并、移位等技巧，写出完整译文。译入语语法和表达习惯独立判断，不能机械反转英译汉实例。
6. 与源稿核对参与者、动作、条件、边界、逻辑、情态、立场及形式效果。不能编数值、因果、机制、疗效、建议或承诺。外部知识用于核疑，不悄悄加入正文。
7. 若没有 PPT 或口播任务，此处完成交付。

## 第二阶段：载体加工

PPT 与汇报稿在第一阶段译文基础上分别加工。缩句、补路标和调整顺序后，回核通用译文与源稿。数字、条件、证据、流程、实体及主张力度不能为词数或时长指标而消失。

范畴词按具体意义处理：看它是否区分对象、建立回指、表达边界或交际作用；已由其他成分承担时可省，删后有歧义则保留或具体化。“西门子团队的产品经理”在公司名已表达组织归属、无团队区分时可写 the product manager from Siemens；“两个团队”的 team 不能省。

客户或项目已确认的固定句按 locked-phrasing.md 回查。未获确认的模板不冒充通用硬规则。第一阶段和第二阶段均需遵守当次任务的固定译法。

## 交付核查

以用户请求决定文件形式、对照方式、术语表及改动说明。中英对照默认保持内容对应；要求左右对照时可用连续表格，并按页面宽度和可读性设置列宽。用户最新编辑优先；覆盖原件前做好可恢复备份，避免沿用旧版本。

核查以意义与语篇作用对应，不以相同词、句数或编号出现为依据。先在当前译文及相邻上下文定位承载表达，再判定已保留、需改善、真正缺失或待确认；合并、代指和自然引入都可能完成对应。只有确认缺失才补译，已有对应则不重复增补。变更后复查与前后文是否重复、是否删掉原有功能。

确实缺失的内容须补译、说明获授权的删减或标明冲突/待确认；未处理完不能声称完整。版面视觉检查、读稿计时与自动脚本各有边界，不能替代意义核查。

## 参考文件

| 文件 | 用途 |
|---|---|
| references/theory.md | 理解、消歧、翻译单位、意义与形式、读者及双向核查的完整判断逻辑 |
| references/techniques.md | 技巧的适用条件、选择方法、例子及改后回核 |
| references/textbook-cases.md | 全书理论与 19 个实践单元的判断依据、得失及迁移边界；需核实技巧的来由时读 |
| references/writing-style.md | 通用译文的语体及立场 |
| references/ppt-style.md | 幻灯片文字的第二阶段加工：用途判定、压缩手法、不可删项、片段形式、范畴词、与版面编排的分界 |
| references/ppt-corpus.md | 幻灯片版面的语料统计与形式参考，含样本口径与适用边界 |
| references/speech.md | 汇报稿第二阶段加工及项目开场 |
| references/locked-phrasing.md | 固定句的记录方法、硬锁与软模板的区分及回查范围 |
| references/terminology.md | 企业名、专业概念及术语辨析 |
| references/imaging.md | 影像与配准 |
| references/algorithms.md | 算法、指标及部署 |
| references/dosimetry.md | 剂量、计划、QA 和临床流程 |
| references/art.md | 自适应放疗流程与术语辨析 |
| references/informatics.md | DICOM、接口、院内系统及软件交付 |
| references/regulatory.md | 注册、质量、临床事务和合规术语 |
| references/anatomy.md、references/tg263-structures.md | 解剖与标准结构名 |
| references/speech-corpus.md | 原有口播语料及统计来源，统计仅供参考 |
| schemas/、scripts/ | 输入输出约定、抽取和检查辅助工具；具体任务以本流程和用户指示为准 |

写临床结构标识符时核对 TG-263 表并保留规定拼写；普通 prose 中的器官名不强制改成机器结构 ID。领域表中的变体按所指和实际场景选择，有争议或变化的标准应核实当前权威来源。

speech-scenarios.md 提供可选场景视角，不默认指定学术场景。speech-corpus.md 与 ppt-corpus.md 的频率只描述各自样本，推不出硬性上限。schemas/ 是可选工作记录格式，不强制额外交付内容；脚本的输入、依赖、覆盖范围与盲区见 speech-qa.md。没有脚本能替代语义核查。

