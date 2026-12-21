# 幻灯片文字翻译

仅在任务要求翻译幻灯片文字时使用。先依 theory.md、techniques.md 完成通用翻译，再按原页结构和信息层级加工。无 PPT 任务时不套此文件。

## 一、先定用途

同一段中文，改成当场讲的页和发出去自己读的页，方向相反。用途定不下来，只做文字校对，不动结构。

| 用途 | 页面承担的功能 | 改法 |
|---|---|---|
| 当场讲 | 提示讲者、给听众定位 | 压成片段；因果、条件、限定移入备注，由口头补 |
| 发出去读 | 独立承担全部信息 | 保留完整句；压过头读者读不出因果 |

判据问三句：谁看（听众还是读者）、讲不讲（有无口播、备注、现场演示）、有没有人接话（问答、评审、客户会）。任一命中当场讲。

判成发出去读而页面已塞满长句时，问题不在句子长度，在这个内容该做成文档而不是幻灯片。此时提出改载体，不硬压。

## 二、保留什么

先确认页面标题、分点、图表、标注和备注各自的作用。翻译默认保留源页事实、页序、对应关系和信息层级。把细节移到备注、删内容、换标题主张或拆页属于额外编辑，须有任务授权；空间不足时先调整措辞，仍不足则报告具体问题，不自行删，也不改版式。

## 三、压成片段的三条手法

- 删主语和 be 动词，只留核心动作、对象和数字。
- 把 because、so、which、while 这类连接改成换行、冒号或箭头。
- 被删掉的因果整句移入备注，页面上不留半句。

对照一段 41 词的原文（示例，数字为示意）：

> National Assessment needs counts by radiotherapy technique, site and target volume. DICOM and treatment records have no such fields, so they are inferred from structure names and plan parameters. 2024: 1,200 cases across four systems, 12 key fields auto-filled and exported.

改成五行：

```
National Assessment counts
By technique, site and target volume
No such fields in DICOM or treatment records
Inferred from structure names and plan parameters
2024: 1,200 cases, four systems, 12 key fields auto-exported
```

因果链由阅读顺序承担，不再靠 so。原句的“要什么、缺什么、从哪来”三层各占一行，讲的时候按行说，视线不跳。

数字与关键词若在源文件里单独加粗，改写时保住加粗范围，不重建整段。

## 四、不许为省字删掉的东西

| 成分 | 删掉的后果 | 例 |
|---|---|---|
| 否定 | 意思反转 | no third-party viewer required 压缩时丢了 no，变成必须装第三方软件 |
| 情态 | 可能性被写成断言 | may reduce scatter 写成 reduces scatter |
| 主体 | 不知道谁做、做什么 | Opened in the built-in viewer 缺“打开的是什么”，补成 Retrieved images, structures, plans and dose open in the built-in viewer |
| 条件与限定 | 适用范围扩大 | only、per patient、up to 这类 |
| 比较基准 | 比较失去参照 | 比上一版快三倍，缺基准就变成绝对结论 |
| 指称先行词 | 定冠词悬空 | Any match shows the patient 单独看 the 无先行词，靠上一行 patient by patient 接住；单独成条要写 that patient |

两个压缩过头的反例：

- `Original series intact`：intact 只说没被破坏，没说还看得见，改回 `All original series stay visible`。
- `Five independent options` 后面漏了“可多选”：这是功能不是修饰，补 `Pick any combination`。

压缩后如果某条得靠整页上下文才读得通，先查上面六项是不是被删了。

## 五、片段的形式

| 类型 | 例 |
|---|---|
| 名词短语 | Multiple beams · Complex dose shaping · Sparing of surrounding structures |
| 分词打头 | Reducing scatter · Fitting the model · Merging sessions by date tag |
| 名词化 | Dose calculation · Target delineation · Treatment planning |
| 冒号引出 | Types of delivery: fractionated · single dose |
| 关键词并列 | Linear accelerator (Linac) · Tomotherapy · Gamma Knife · Proton therapy |
| 数字加短语 | 6 beams · 95% target coverage · 3 mm margin |

语法条目：

- 冠词按语法需要决定。片段里通常可删，完整句和回指处必须留（the Tomo TPS、the same retrieval）。
- 动词转名词或现在分词：delivers → delivery / delivering。
- 片段末尾不加句号；分号只用于同一行内的并列，不拿来收尾。
- 同页并列要点在语法上对齐，逻辑不同的不强行同形。
- 首字母大小写、标点、缩写跟随模板，不另立一套。
- 标题用名词短语，不用完整句。同一页的主标题与副标题不共用中心词，两行都收在 System 上会显得重复。
- 系统或产品全名在一页出现第二次时可省，不重复全称。

源稿的中文逗号不要直译。中文靠逗号一路连，英文里就是 comma splice，母语读者一眼能看出是译文。拆成两句，或改成分号加独立分句。

## 六、范畴词

“方案、工作、情况、环节、团队”不能按词表自动删。先判它在归类还是在指认。

- 归类：给东西贴类目标签，听者不需要知道是哪一份。删，只留核心名词。数据管理解决方案 → data management。
- 指认：听者要知道是哪一份、哪几个，或后文拿它当主角。译，并落到实类，不译 solution。

| 信号 | 判据 | 例 |
|---|---|---|
| 被回指 | 上下文有该、本、此、这、它 | 本方案分三期 → the proposal |
| 带定位成分 | 可加序数、量词、指示词 | 方案二、两套方案、第三版方案 → Option 2 / two options |
| 删后悬空 | 删掉后剩“X 的可行性、优缺点、审批” | 方案的可行性 → feasibility of the plan |

三条都不中即为归类。反向自问：删完英文读者会不会追问 which one? 或 of what? 会追问就不能删。

指认用法的落词，取决于它回答哪个问题：

| 回答的问题 | 英文 |
|---|---|
| 选哪个（一页在摆若干做法） | option / approach |
| 怎么做（一份可执行的安排） | plan |
| 批不批（提交给人过目） | proposal |
| 按什么规矩做 | protocol |
| 剂量怎么给 | treatment plan |

专有名称里的范畴词整体保留，不参与省略。Solution 不是禁词，卖点页可留一处，全篇只此一次。

## 七、翻译负责到哪

翻译负责选词和决定压多短。同一句压到 5 词还是 12 词，取决于这页要讲什么、听众要抓什么，属语文判断。

不负责实现版面。量字宽、算行高、定字号、调框位置、用软换行还是分段、导出预览、写检查脚本，改的是呈现，不是译文。

空间确实不够时，说明哪一条放不下、它原本承担什么信息，由用户决定删减还是调整版式。不自行压到失去原意，也不为迁就字号把译文改坏。

## 八、复核

逐条与通用译文及源页对照，查术语、数字、单位、条件、比较、否定、因果及主张力度。图表标签须与正文指向同一对象，图注与正文用同一术语。不得为省字改技术概念、以近义概念替换术语、用未给出的数字替代评价。

回查清单：第四章六项无缺失；加粗范围未丢；无残留旧串；无双空格；无未译中文（含备注页）。标题与内容不对应时报告，不自行改配。

口播稿另走 speech.md，不能把版面片段直接当完整口播。语料统计的口径与边界见 ppt-corpus.md，统计不能反过来当规则用。
