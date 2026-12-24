# 幻灯片文字翻译

仅在任务要求翻译幻灯片文字时使用。先依 theory.md、techniques.md 完成通用翻译，再按原页结构和信息层级加工。无 PPT 任务时不套此文件。

## 一、先定用途

先判断译后页面如何使用，以及页面本身需要独立承担哪些信息。页面可能供现场讲解、独立阅读，或兼顾两者。用途未明时先按原页信息结构翻译。保持原意的措辞与句式调整可直接进行，无须逐项询问。

| 用途 | 页面承担的功能 | 改法 |
|---|---|---|
| 当场讲 | 提示讲者、给听众定位 | 可凝练为片段，保留页面原有的事实、因果、条件与限定 |
| 发出去读 | 独立承担全部信息 | 保留完整句；压过头读者读不出因果 |

依据实际使用方式综合判断。现场讲解型允许依靠讲者解释；独立阅读型须让读者仅凭页面理解必要关系；双用途页面须兼顾现场可读性和会后独立理解所需的信息。问答、评审、客户会只能说明使用场合，不能单独决定压缩程度。有口播也不能据此认定页面只供现场讲解。

判成发出去读而页面已塞满长句时，问题不在句子长度，在这个内容该做成文档而不是幻灯片。此时提出改载体，不硬压。

## 二、保留什么

先确认页面标题、分点、图表、标注和已有备注各自的作用。保留源页事实、页序、对应关系和信息层级。保持原意时可直接改写措辞、句式及句内信息顺序，也可拆句或合句；每个原句的内容与作用须有对应，不得整句删除。页面内容在页面内完整表达。已有备注按源文处理。空间不足时先调整表达，仍不足则报告具体版面问题。

## 三、压成片段的三条手法

- 先判断每条是否需要完整句。片段中可省去能从标题、图示或同组要点唯一恢复的主语及系词；省略后若执行者、对象、状态或对比关系不清，就保留相应成分。
- 把 because、so、which、while 这类连接改成换行、冒号或箭头。
- 片段化后回查每个原句的因果、条件和限定是否仍由页面上的表达清楚承载，保留各原句的内容与作用。

对照一段 41 词的原文：

> National Assessment needs counts by radiotherapy technique, site and target volume. DICOM and treatment records have no such fields, so they are inferred from structure names and plan parameters. 2024: 1,200 cases across four systems, 12 key fields auto-filled and exported.

改成五行：

```
National Assessment counts
By technique, site and target volume
No such fields in DICOM or treatment records
Inferred from structure names and plan parameters
2024: 1,200 cases, four systems, 12 key fields auto-filled and exported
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

两个实测反例，都出自同一份稿：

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
- 标题按当前用途采用名词短语。主标题与副标题重复同一主张时，可直接凝练措辞，保留各自的识别及说明作用。承担对象识别的中心词按 writing-style.md 保持相称的一致。
- 系统或产品再次出现时，结合图文位置确认读者能否识别。对象清楚时可代指或省去已明内容，需要区分时恢复名称。

源稿的中文逗号不要直译。中文靠逗号一路连，英文里就是 comma splice，母语读者一眼能看出是译文。拆成两句，或改成分号加独立分句。

## 六、范畴词与名称的处理

“方案、工作、情况、环节、团队”等依当前作用处理，按 writing-style.md 统一判断称谓稳定和表达变化。查看它是否识别对象、区分范围、建立分类、承接回指或表达必要限定，再判断这些作用是否已由目标语其他成分承担。

例如 data management 已能承载一般的数据管理类别时，可按语境凝练“数据管理解决方案”。若后文在比较、批准或评价某份方案，就需保住相应对象的识别。指示词、序数和回指可帮助定位，删留仍依据实际意义与关系判断。

“方案”的具体所指可能是 option、approach、plan、proposal、protocol、treatment plan 或 solution。按当前对象及用途选义，并按已建立的篇章关系沿用准确名称。专名和用户已确认的写法依其范围保留。词语出现次数用于定位值得复查的段落，具体处理依识别、衔接和行文效果决定。

## 七、翻译负责到哪

翻译负责选词和决定压多短。同一句压到 5 词还是 12 词，取决于这页要讲什么、听众要抓什么，属语文判断。

不负责实现版面。量字宽、算行高、定字号、调框位置、用软换行还是分段、导出预览、写检查脚本，改的是呈现，不是译文。

空间确实不够时，说明哪一条放不下、它原本承担什么信息，并提出具体版面调整建议。表达优化须保留各原句的内容与作用，不得以空间不足为由整句删除。

## 八、复核

按 theory.md 第13节，以当前源页及用户最新确认为依据完成双向核查，通用初稿供对照并接受纠错。片段化、凝练或调整句式后，根据改动影响核对相关内容。另核对图表标签与正文指向同一对象，图注与正文采用准确一致的术语。不得为省字改技术概念、以近义概念替换术语、用未给出的数字替代评价。

回查清单：第四章六项无缺失；加粗范围未丢；无残留旧串；无双空格；无未译中文（含备注页）。标题与内容不对应时报告，不自行改配。

口播稿另走 speech.md，不能把版面片段直接当完整口播。语料统计的口径与边界见 ppt-corpus.md，统计不能反过来当规则用。
