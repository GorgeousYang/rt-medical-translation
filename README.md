# 放疗与医学影像翻译 Skill（rt-medical-translation）

面向放疗与医学影像专业材料的中英翻译 Agent Skill。工作流将「通用翻译」与「按载体加工」拆成两阶段：先产出自洽、准确的通用译文，再按文档、幻灯片或口播稿分别加工。内置 22 份参考文档、4 个结构与口播检查脚本及 17 项自动化回归测试（当前版本 `v3.6.1`）。

适用于支持加载 `SKILL.md` 的 Agent（Codex、Claude Code、WorkBuddy 等）。全部规则与脚本均在本地运行，不调用模型 API。

> 本仓库为去标识化公开版本：不含公司或项目名称、内部术语口径、真实稿件与个人信息。

相关文档：[完整翻译走查示例](docs/walkthrough.md) · [技能入口（SKILL.md）](SKILL.md)

> **《医学英译技能包的规则失效类型与修正方法》**：[速览](docs/rule-failure-framework.md) · [完整论文 PDF](docs/rule-failure-analysis.pdf)  
> 针对这个 Skill 的 50 次规则修改做了一次分类复盘：新增规则只能解决少数遗漏，绝大多数失效来自多处未同步、边界模糊或触发位置不当。文档整理了对应的修法与检查清单，也适用于维护其他同类规则库。

![MIT](https://img.shields.io/badge/License-MIT-0f766e)
![回归测试](https://img.shields.io/badge/回归测试-17%2F17%20通过-0f766e)
![参考文档](https://img.shields.io/badge/参考文档-22%20份-0f766e)
![辅助脚本](https://img.shields.io/badge/辅助脚本-4%20个-64748b)

---

## 一、问题背景

在放疗与医学影像材料的中英翻译中，高频失误主要集中在四类：

1. **术语漂移**：同一概念在同一份材料中交替使用不同英文（如 `online ART` 与 `online adaptive radiotherapy` 混用），或误将 `dose recalculation` 写成 `dose calculation`。
2. **载体错配**：幻灯片条目压缩后丢失否定、条件或比较基准；口播稿保留书面长句；或仅要求翻译 PPT 时额外生成未请求的讲稿。
3. **主张力度偏移**：原文未给出的因果、疗效或承诺被顺带补出，例如 `may reduce` 译为 `reduces`、`up to` 丢失上限含义。
4. **规则难复用**：当次会话确定的术语与风格口径无法沉淀到后续任务。

本仓库将判断规则、领域术语表与辅助检查脚本组织为可复用的 Skill，约束模型在翻译、压缩与校对时的处理边界。

## 二、方案总览与示例

```mermaid
flowchart LR
    A["源材料 + 任务说明"] --> B{"操作类型"}
    B -- "新译 / 重译" --> C["第一阶段：通用翻译<br/>理解、消歧、术语核对、成稿"]
    B -- "审阅 / 局部修改" --> R["以当前文件为基准校对<br/>不默认重译全文"]
    C --> D{"目标产物"}
    D -- "文档 / 普通文字" --> D1["直接交付通用译文"]
    D -- "幻灯片文字" --> D2["第二阶段：按原页结构压成版面语言<br/>只改文字，不改版式"]
    D -- "汇报稿 / 讲稿 / 备注" --> D3["第二阶段：按听众与场合改写口播<br/>涉及金额时按币种口径处理"]
    D1 --> E["交付核查：意义、条件、数字、术语、固定口径"]
    D2 --> E
    D3 --> E
    R --> E
```

### 转换示例（摘自 [`docs/walkthrough.md`](docs/walkthrough.md)，虚构例句）

- **原文**：在线自适应流程中，团队在每次治疗前采集锥形束 CT，据此重算剂量。若发现靶区覆盖不足，系统会提示物理师复核计划。与小样本回顾相比，该流程可能将计划调整时间缩短约 30%，但尚需前瞻性研究确认。
- **第一阶段（通用译文）**：`In the online adaptive workflow, the team acquires a cone-beam CT before each treatment and recalculates the dose from it. If target coverage is found to be insufficient, the system prompts the medical physicist to review the plan. Compared with a small retrospective review, the workflow may shorten plan adaptation time by about 30%, but prospective studies are still needed to confirm this.`
- **第二阶段（现场口播稿）**：`[Slide 1] Before each treatment in the online adaptive workflow, the team takes a cone-beam CT and recalculates the dose from it. If target coverage is too low, the system asks the medical physicist to review the plan.` / `[Slide 2] Compared with a small retrospective review, this may cut plan adaptation time by about 30 percent. Prospective studies still need to confirm that.`
- **压缩反例**：将“仍保持可见”误压为 `Original series intact`（仅表达“未损坏”，未表达“仍可见”，应写 `All original series stay visible`）。

## 三、核心设计

### 3.1 两阶段流程与修改边界

- **第一阶段**围绕当前文件建立实体、数值、单位、条件、步骤与立场对应，按参考规则产出自然的目标语译文；后续压缩或改写以此为基准。
- **第二阶段**仅执行载体所需加工：幻灯片区分现场讲解与发阅版本，口播稿先确认受众专业度、地区与币种口径。加工后必须回核源文，避免因字数或时长限制丢弃否定、条件、数字和主张力度。
- **不推断未请求的产物**：仅提供 PPT 翻译需求时不自动生成讲稿；审阅与局部修改严格以用户当前文件为准，只改指定范围。

### 3.2 五级术语管理

术语表按「概念所指」而非中文词面分级：

| 级别 | 判定 | 处理 |
| :--- | :--- | :--- |
| L1 标准锁定 | 适用标准规定的名称或标识 | 按标准保留（如 organ at risk、DICOM、TG-263 结构名） |
| L2 项目锁定 | 无唯一官方写法、但项目已定口径 | 跨材料保持一致并记录确认来源 |
| L3 等价候选 | 已核实等价的表达 | 可按搭配与读者选择，不为避重刻意轮换 |
| L4 语境分化 | 同一中文词在不同语境指代不同对象 | 按所指选词（如 `plan` → `treatment plan / proposal / options`） |
| L5 无定论 | 权威出处缺失或文献写法不一 | 给出定义后自定或改写避开 |

### 3.3 固定口径区分硬锁与软模板

`locked-phrasing.md` 将指定表达划分为硬锁（逐字保留）与软模板（约束语用功能与结构），记录原文、固定译文、适用位置、确认来源、锁定级别与最新覆盖指示。包内不预设任何具体项目的开场白或品牌口号。

### 3.4 辅助脚本与能力边界

4 个脚本仅负责可观察、可重复的结构与口播检查，均在输出 JSON 的 `not_checked` 字段中显式声明不可自动判定的维度：

| 脚本 | 职责 | 明确不检查的内容 |
| :--- | :--- | :--- |
| `scripts/extract_ppt.py` | 抽取 PPTX 文字、表格、嵌套组合与备注 | 图片/图表数据、视觉阅读顺序、漏译 |
| `scripts/align_slides.py` | 核对页码缺失、重复、乱序与超范围 | 单页内容、事实与话语功能对应 |
| `scripts/lint_speech.py` | 检查页码结构、近似词数、长句提示与术语候选（支持中英对照） | 语义保真、数值与币种等值、自然度 |
| `scripts/rehearsal_report.py` | 统计准备稿词数、实际时长与语速（支持可选转写稿） | 漏讲内容、语音识别准确度 |

## 四、目录结构

| 路径 | 说明 |
| :--- | :--- |
| `SKILL.md` | 入口文件：任务路径、两阶段流程、核查规则与引用索引 |
| `references/` | 22 份参考文档（含翻译方法、PPT/口播规则、从材料到讲稿执行流程、GB/T 17857—1999 术语对照 426 条及 8 份领域术语表；`art.md` 含 473 条术语对照，`tg263-structures.md` 含 717 个标准结构名） |
| `scripts/` | 4 个命令行检查脚本、共享解析模块与依赖清单 |
| `tests/` | 17 项自动化回归测试与示例口播稿 |
| `docs/rule-failure-framework.md` | 《医学英译技能包的规则失效类型与修正方法》（[完整论文 PDF](docs/rule-failure-analysis.pdf)） |
| `docs/walkthrough.md` | 两阶段转换走查示例与压缩失误反例 |

<details>
<summary><b>展开查看完整参考文档与辅助文件清单</b></summary>

| 目录 / 文件 | 内容 |
| :--- | :--- |
| `references/theory.md`、`techniques.md`、`writing-style.md`、`textbook-cases.md` | 理解消歧、翻译单位、常用技巧适用条件、语体立场与迁移边界参考 |
| `references/ppt-style.md`、`ppt-corpus.md` | 幻灯片加工规则与样本形式统计 |
| `references/speech.md`、`speech-writing.md`、`speech-scenarios.md`、`speech-corpus.md`、`speech-qa.md` | 口播稿加工、从材料到汇报稿执行流程、场景视角、语料统计与脚本能力说明 |
| `references/terminology.md`、`gbt17857-terms.md`、`locked-phrasing.md` | 核心术语规范、GB/T 17857—1999 中英术语对照（426 条）与固定口径记录规则 |
| `references/imaging.md`、`algorithms.md`、`dosimetry.md`、`art.md`、`anatomy.md`、`tg263-structures.md`、`informatics.md`、`regulatory.md` | 影像、算法、剂量、自适应放疗、解剖、TG-263 结构、DICOM/接口与法规术语表 |
| `data/terminology.yaml`、`corpus_registry.yaml` | 候选术语与禁用短语配置、语料登记模板 |
| `schemas/` | 可选的输入/输出翻译工作记录格式 |

</details>

## 五、质量验证

`tests/test_workflow_helpers.py` 包含 17 项自动化回归测试，按三类真实故障组织：

- **结构与页码检查**：中英对照时仅统计英文并排除元数据；对照顺序错位、页码乱序、重复与越界分别报错；识别 `[Slide N]` 块前的开场正文并放行元数据与提示语；嵌套组合、表格、图片与备注抽取正常。
- **术语与口播检查**：中文提示语在语言检查前剔除；候选术语缺失仅报 `WARN`（不强制替换）；词数统计仅计口播正文并输出 `not_checked` 字段。
- **异常输入拒收**：备注读取失败不静默视为空备注；非法术语表、空稿与非正时长返回明确错误；转写稿词数相同亦不误报为语义通过。

本机实测输出（Python 3.13、`python-pptx 1.0.2`、`PyYAML`）：

```text
$ python -m unittest tests/test_workflow_helpers.py
Ran 17 tests
OK

$ python scripts/lint_speech.py tests/golden_cases/sample_script.txt
{ "slides": [1, 2], "word_count": 29, "estimated_minutes": 0.22,
  "coverage": ["selected-language slide structure", "approximate English word count", "candidate terminology/style warnings"],
  "not_checked": ["semantic fidelity", "number/unit/currency equivalence", "discourse-function coverage", "naturalness", "visual layout"],
  "issues": [] }

$ python scripts/rehearsal_report.py tests/golden_cases/sample_script.txt --seconds 20
{ "script_words": 29, "reference_seconds_at_130_wpm": 13.4, "actual_seconds": 20.0, "script_based_wpm": 87.0,
  "not_checked": ["omitted content", "speech recognition accuracy", "translation quality"] }
```

## 六、快速开始

```powershell
# 克隆至 Codex skills 目录（目录名须与 SKILL.md 的 name 一致）
git clone https://github.com/GorgeousYang/rt-medical-translation.git "$HOME\.codex\skills\rt-medical-translation"

# 运行 17 项回归测试
cd "$HOME\.codex\skills\rt-medical-translation"
python -m unittest tests/test_workflow_helpers.py

# 运行口播检查
python scripts/lint_speech.py tests/golden_cases/sample_script.txt
python scripts/lint_speech.py tests/golden_cases/sample_script.txt --source 源文.txt --glossary data/terminology.yaml
```

典型调用指令示例：

```text
把这份放疗产品介绍的 PPT 翻成英文。听众是熟悉放射治疗的物理师，现场讲。只改幻灯片文字，版式不动，不要另写讲稿。
```

```text
只校对这份讲稿的英文表达，不重译全文；我改过的地方以文件里的最新版本为准。
```

## 七、已知边界与后续方向

- **无量化翻译质量基准**：当前仓库不包含中英平行语料人工评分，验证覆盖脚本、格式与回归规则，语义准确度与自然度仍需结合人工审校确认。
- **历史统计与外部标准时效**：`ppt-corpus.md` 与 `speech-corpus.md` 的统计为历史记录，未保留重算脚本；厂商条目与外部标准链接在正式对外使用前应核对当期官方来源。
- **私有口径需外部注入**：公开版仅提供候选术语表，使用方需在具体任务中补充项目级固定口径。
- **后续方向**：补充公开评测样例集与人工打分口径、定期核对外部标准更新（如 TG-263），并扩展英译中对称检查。

## License

[MIT](LICENSE)
