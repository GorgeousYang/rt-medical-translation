# 放疗与医学影像翻译 Skill（rt-medical-translation）

面向放疗与医学影像专业材料的中英翻译 Agent Skill：把「翻译得对」和「翻译得像这个载体」拆成两步——先完成自然、准确的通用译文，再按文档、幻灯片或口头汇报分别加工。内置 20 份参考文档、4 个可运行的辅助脚本和 14 项自动化回归测试。

适用于能够加载 `SKILL.md` 的 Agent（Codex、Claude Code、WorkBuddy 等）。全部规则与脚本都在本地，不调用任何模型 API。

> 本仓库为去标识化后的作品版：不含公司或项目名称、内部术语口径、真实稿件与个人信息。术语表中的厂商写法仅为公开参考。

![MIT](https://img.shields.io/badge/License-MIT-0f766e)
![回归测试](https://img.shields.io/badge/回归测试-14%2F14%20通过-0f766e)
![参考文档](https://img.shields.io/badge/参考文档-20%20份-0f766e)
![辅助脚本](https://img.shields.io/badge/辅助脚本-4%20个-64748b)

---

## 一、问题背景

给放疗、医学影像这类专业材料做中英翻译，最常见的失败不是「单词不会」，而是下面四类：

1. **术语漂移**：同一份材料里 `online ART` 与 `online adaptive radiotherapy` 交替出现，`dose recalculation` 被写成 `dose calculation`。字面都通顺，读者却会以为是两个概念。
2. **载体错配**：幻灯片条目压成短语后丢了否定、条件或比较基准；口头汇报带着书面长句；或者用户只要翻译幻灯片，却被顺手补了一份讲稿。
3. **自作主张**：原文没给的因果、疗效或承诺被「顺」出来，`may reduce` 成了 `reduces`，`up to` 丢了上限。
4. **规则不可复用**：这次聊清楚的好译法，换一份材料、换一个会话就丢了。

通用大模型能完成初译，但这些问题需要一套可复用的规则、知识库和检查流程来兜底。这个 Skill 把专业材料翻译的工作方法固化下来：什么时候该怎么判断、遇到歧义怎么办、哪些内容不能被压缩掉、交付前要回查什么。

## 二、方案总览

核心是把「翻译」与「载体适配」分成两阶段，中间不混在一起：

```mermaid
flowchart LR
    A["源材料 + 任务说明"] --> B{"这是什么操作?"}
    B -- "新译 / 重译" --> C["第一阶段：通用翻译<br/>理解、消歧、术语核对、成稿"]
    B -- "审阅 / 局部修改" --> R["以当前文件为基准校对<br/>不默认重译全文"]
    C --> D{"产物是什么?"}
    D -- "文档 / 普通文字" --> D1["直接交付通用译文"]
    D -- "幻灯片文字" --> D2["第二阶段：按原页结构与信息层级<br/>压成版面语言，只改文字不改版式"]
    D -- "汇报稿 / 讲稿 / 备注" --> D3["第二阶段：按听众专业度与场合<br/>改写为口语，金额按币种口径换算"]
    D1 --> E["交付核查：意义、条件、数字、术语、固定口径"]
    D2 --> E
    D3 --> E
    R --> E
```

四类任务的分流规则写在 `SKILL.md` 的「任务路径」里：**读当前文件 → 判操作 → 判产物 → 先通用翻译 → 再载体加工**。两阶段是质量关系，不要求逐句串行，也不要求额外交付两份稿件。

## 三、核心设计

### 3.1 先通用翻译，再按载体加工

- **第一阶段**读当前修改中的文件，建立源文对应（实体、数值、单位、条件、步骤、例外、立场），按 `theory.md`、`techniques.md` 的选择译法，写出已自然的目标语译文。后续压缩、改写都以此为基准，避免「直译了再修」。
- **第二阶段**只做载体需要的加工。幻灯片看用途（当场讲还是发出去读）；汇报稿先问受众专业程度与国家／地区、涉及金额确定币种。缩句或口语化之后，必须回核通用译文与源稿，数字、条件、证据、流程、实体和主张力度不能为字数或时长消失。
- **只有 PPT 时不推断需要讲稿**。源稿本身是讲稿，也不能代替用户对目标产物的指示。
- **审阅与局部修改**以用户当前文件为准，只改指定范围；用户只要检查或方案时不写文件；执行修改方案前读取最新文件，避免用旧版本覆盖手动编辑。

### 3.2 术语管理的是概念，不是中文词

术语表按「所指」分级，而不是列一份同义词表：

| 级别 | 判定 | 处理 |
|---|---|---|
| L1 标准锁定 | 适用标准规定的名称或标识 | 按标准保留，如 organ at risk、DICOM、TG-263 结构名 |
| L2 项目锁定 | 无官方唯一写法、但项目已定口径 | 同一项目、跨材料保持一致，并记录确认来源 |
| L3 等价候选 | 已核实等价的表达 | 可按搭配、话题和读者选择，不为避重轮换 |
| L4 语境分化 | 同一个中文词对应不同英文、各指不同对象 | 按所指选，如 plan → treatment plan / proposal / options |
| L5 无定论 | 查不到权威出处或文献写法不一 | 不硬造「官方感」写法；给定义后自定或改写避开 |

配套规则还有：词形变化、全称与缩写并用、单复数与冠词、句式重构都**不算**换词；同一概念在同一份材料里出现两种非等价英文、用错义项、为通顺换掉 L1/L2 项才算错。`art.md`、`tg263-structures.md` 等 8 份领域表按影像、算法、剂量、解剖、DICOM／接口、法规等维度给出逐条写法与易错点。

### 3.3 固定口径分硬锁与软模板

客户或模板指定的表达、「开场先说致谢再介绍」这类语用功能，性质不同。`locked-phrasing.md` 把它们分成硬锁（逐字保留）与软模板（只约束功能与结构），给出固定口径表的字段（原文、固定英文、适用位置、确认来源、锁定级别、最新覆盖指示）和回查范围（正文、标题、页脚、图表标签、speaker notes）。包内**不预设**任何具体项目的开场白、项目口号或品牌口径——没有确认来源的只作候选。

### 3.4 把「查不了什么」写进工具

四个辅助脚本只做可观察、可重复的事，每个都在输出里声明自己**不能证明**什么：

| 脚本 | 做什么 | 明确不做什么 |
|---|---|---|
| `scripts/extract_ppt.py` | 抽取 PPTX 的文字、表格、嵌套组合与备注；对图片等未抽取项给出警告 | 不识别图片与图表数据，不保证视觉阅读顺序，不替你核对漏译 |
| `scripts/align_slides.py` | 核对所选语言的页码是否缺失、重复、乱序、超范围 | 不检查某页内容、事实或话语功能是否对应 |
| `scripts/lint_speech.py` | 页码结构、近似词数、可选长句提示、术语表候选表达是否出现；支持中英对照顺序 | 不判断语义保真、数值与币种等值、自然度 |
| `scripts/rehearsal_report.py` | 准备稿词数、实际时长、可选转写稿词数与语速 | 不判断漏讲了什么；词数相同也可能内容不同 |

设计上的取舍是：宁可报告「这里需要人工判断」，也不把结构检查包装成「翻译合格」。术语表为候选词的提示只报 `WARN`，允许语境消歧和词形变化，不自动替换。

### 3.5 交付核查以意义对应，不以字面为准

核查时先在当前译文与上下文中定位承载表达，再判定「已承担、需改善、确实缺失、待确认」；合并、代指、自然引入都可能完成对应，不重复增补。确实缺失的内容要补译、说明获授权的删减，或标明冲突待确认；没处理完不声称完整。自动脚本的检查结果与人工意义核查分开陈述。

## 四、包内组成

| 目录 / 文件 | 内容 |
|---|---|
| `SKILL.md` | 入口：任务路径、两阶段流程、交付核查、参考文件索引 |
| `references/theory.md` | 理解、消歧、翻译单位、意义与形式、双向核查的判断逻辑 |
| `references/techniques.md` | 解包、词性转换、增减、重复、正反表达、切分合并、移位等技巧的适用条件与回改核查 |
| `references/writing-style.md` | 通用译文的语体、立场、复现与变化 |
| `references/textbook-cases.md` | 叶子南《高级英汉翻译理论与实践》19 个实践单元的判断与迁移边界 |
| `references/ppt-style.md`、`ppt-corpus.md` | 幻灯片第二阶段加工规则；一组技术演讲条目的形式统计与适用边界 |
| `references/speech.md`、`speech-scenarios.md`、`speech-corpus.md`、`speech-qa.md` | 口播稿加工、可选场景视角、公开语料的统计与边界、脚本能力说明 |
| `references/terminology.md` | 核心术语表：缩写、锁级、常见错译、音译与数字规范 |
| `references/imaging.md`、`algorithms.md`、`dosimetry.md`、`art.md`、`anatomy.md`、`tg263-structures.md`、`informatics.md`、`regulatory.md` | 八份领域表；其中 `art.md` 覆盖自适应放疗全流程（473 条术语与对照），`tg263-structures.md` 收录 717 个标准结构名 |
| `references/locked-phrasing.md` | 固定口径的记录方法与回查规则 |
| `data/terminology.yaml`、`corpus_registry.yaml` | 脚本用的候选术语与禁用短语；后续语料扩充的登记模板 |
| `schemas/` | 可选的翻译工作记录格式（输入 / 输出各一份），不强制额外交付 |
| `scripts/` | 四个命令行辅助脚本、共享解析模块与依赖清单 |
| `tests/` | 14 项自动化回归测试与一份示例口播稿 |
| `docs/walkthrough.md` | 一个虚构例句的完整走查：通用译文 → 版面文字 / 口播稿，以及压缩失误的反例 |

## 五、质量验证

### 5.1 自动化回归测试

`tests/test_workflow_helpers.py` 针对真实的失败模式写了 14 项测试，覆盖：中英对照时只统计英文且排除元数据、对照顺序错误与配对错误被拒绝、非法术语表返回输入错误、页码乱序与重复分别报错、页码范围非法被拒绝、候选术语缺失只报 WARN、嵌套组合／表格／图片／备注的抽取行为、备注读取失败不被当成「没有备注」、幻灯片页码不一致能被 CLI 检出、词数统计只计口播且输出包含 `not_checked`、空稿与非正时长被拒绝、转写稿词数相同也不输出「通过」。

### 5.2 实测输出

在本机 Python 3.13、python-pptx 1.0.2、PyYAML 环境下：

```text
$ python -m unittest tests/test_workflow_helpers.py
Ran 14 tests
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

### 5.3 没有做的事

- **没有做大规模翻译质量的量化评测**。包内没有中英平行语料与人工评分，也没有「比基线模型提升 X%」这类数字；现有验证只说明脚本与格式检查按预期工作。
- `ppt-corpus.md` 与 `speech-corpus.md` 的统计是历史记录，未随包保留原始编码与重算脚本；参考文档里已注明它们只描述样本，不能推出词数上限、语速或硬规则。
- 术语表的厂商条目、外部链接为编写时收集，未逐条复核现行官网；正式对外材料仍应以当次官方来源为准。

## 六、快速开始

把仓库克隆到所用 Agent 的 skills 目录，或在支持技能导入的 Agent 中直接安装；也可以只把 `SKILL.md` 与 `references/` 作为提示词上下文贴给任意对话模型。

```powershell
# 以 Codex 为例（目录名需与 SKILL.md 的 name 一致）
git clone https://github.com/GorgeousYang/rt-medical-translation.git "$HOME\.codex\skills\rt-medical-translation"

# 运行回归测试
cd "$HOME\.codex\skills\rt-medical-translation"
python -m unittest tests/test_workflow_helpers.py

# 运行口播检查
python scripts/lint_speech.py tests/golden_cases/sample_script.txt
python scripts/lint_speech.py tests/golden_cases/sample_script.txt --source 源文.txt --glossary data/terminology.yaml
```

给 Agent 的任务可以这样写：

```text
把这份放疗产品介绍的 PPT 翻成英文。听众是熟悉放射治疗的物理师，现场讲。只改幻灯片文字，版式不动，不要另写讲稿。
```

```text
只校对这份讲稿的英文表达，不重译全文；我改过的地方以文件里的最新版本为准。
```

```text
这段汇报稿要让非专业听众听懂，受众主要在美国；涉及金额的部分按美元处理并保留换算依据。
```

## 七、局限与后续方向

- 语义是否对应、语气是否自然，最终仍靠模型按 `theory.md` 与交付核查判断；脚本只覆盖可观察的结构与格式问题。
- 术语分级与固定口径方法已成型，但公开包只带候选术语表，不含任何项目的私有词表；使用者需要按自己的项目在当次任务中补充固定口径。
- 打包前的人工试读部分（如中文读者的反馈）未做，仅有面向文稿的规则。
- 可继续做：可公开的评测样例集与打分口径；把更多外部标准（如 TG-263 更新版本）纳入定期核对；支持英译中场景的对称检查。

## License

[MIT](LICENSE)
