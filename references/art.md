# 自适应放疗全流程术语

本表覆盖从参考计划到疗程结束评估的完整自适应链路，按术语出现的流程位置组织，不是按字母排序的词典。

判据来源：ESTRO 2023 年会 ART 专题（Riou，临床获益与 online/offline 界定）、ESTRO 物理工作组 POP-ART RT 调查第二部分（PMC7758781，四类 ART 策略的官方划分）、AAPM 第 43 届夏季学校教材第 9 章《MR-guided Online Adaptive Radiotherapy》（medicalphysics.org，在线 ART 各环节的原始定义）、ICRU Report 97（MR 引导放疗）、AAPM TG-132（配准）、TG-218（Gamma 分析）、TG-142（机器 QA），以及 Varian、Elekta、ViewRay、Accuray、RaySearch 的官方产品页。

三条使用规则：

1. **在线自适应放疗按同一概念保持称谓一致**。既有 ART 项目已确认使用 `online ART` 时，在该项目及适用受众范围内沿用，不为避免重复轮换同义称谓。新任务按 terminology.md、speech.md 判断缩写及首次释义要求，需要展开时可用 `online adaptive radiotherapy (ART)`。项目用法不自动扩展为所有任务的固定口径，`on-line ART` 等拼写变体不用于制造变化。
2. **厂商功能名不是通用术语**。第六节那些带官方大小写的写法只在指该厂商产品时使用，写通用技术描述时要退回通用词，否则等于替厂商做广告。
3. **中文同名但英文不同时，一律查第九节**。自适应计划、自动勾画、逐日剂量这几组各有两三种英文写法，选错不构成语法错误，但会让读者判断不出你说的是哪家系统、哪个环节。

## 一、分类框架

先立分类，后面的词条才有位置。ART 不是单一技术，业界按「决策时机」和「调整力度」分成若干策略，POP-ART RT 调查把临床在用的做法归为四类，这是目前引用最多的划分。

| 策略 | 英文 | 判据与做法 | 适用场景 |
|---|---|---|---|
| 离线即时触发 | offline ad-hoc | 治疗团队观察到肿瘤缩小、体重下降等明显变化后临时决定 | 变化缓慢且不可预期 |
| 离线判据触发 | offline protocol, predefined action levels | 在机影像上几何偏差超过预设阈值，转交医师或物理师决定后续分次是否改计划 | 可量化的系统偏差 |
| 离线计划扫描 | offline protocol, scheduled surveillance scans | 按预设分次编号采集监督扫描，据客观指标决定 | 变化渐进、需定期复核 |
| 在线计划库 | online using a plan library | 预先制备多套计划覆盖不同充盈状态，逐日选最优 | 可预期、幅度大的分次间变化，典型为膀胱、宫颈、直肠 |
| 在线逐日重计划 | online using daily replanning | 每日基于当日影像重勾画并重优化，当场出计划 | 任意类型分次间变化，资源消耗最大 |

补一条边界事实：真正的实时自适应（real-time ART，按实时解剖在照射中持续调整计划）目前尚无商用实现，综述明确表述该技术尚不存在。遇到原稿把「实时自适应」用作现有能力描述时，要判断它实际指的是分次内监测（intrafraction monitoring）还是在线逐日重计划，两者都不是 real-time ART。


## 二、ART 总称、分类与工作流骨架

### ART 总称与分类（20 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 自适应放疗 | adaptive radiotherapy (ART) | NRG 综述与 ESTRO POP-ART；缩写 ART，勿写成 adaptive RT 以外的变体 |
| 图像引导自适应放疗 | image-guided adaptive radiotherapy (IGART) | 胃肠肿瘤综述；易错：IGART 是 IGRT 的子集，不等同 IGRT |
| 在线自适应 | online ART | 项目锁定写法，不写全称；文献另有 oART、OnART 等写法，不统一，不采用。离线自适应对应 offline ART |
| 离线自适应 | offline adaptive radiotherapy (offline ART) | ESTRO POP-ART 分 offline ad-hoc 与 offline protocol 两类 |
| 实时自适应 | real-time adaptive radiotherapy (real-time ART) | ESTRO 与 NRG 三分类之三；主流写法 real-time ART |
| 分次间自适应 | interfractional plan adaptation | 阿姆斯特丹 MRgRT 研究；亦作 interfraction adaptation |
| 分次内自适应 | intrafractional plan adaptation | 同上文献；亦作 intrafraction plan adaptation，与 real-time ART 近义 |
| 基于分次的自适应 | 待核 | 仅查得 fraction-by-fraction 描述性说法，无固定英文术语，勿自造 fraction-based ART |
| 几何自适应 | geometry-based adaptive radiotherapy | Weidlich 2014 Cureus 分 geometry-based 与 dose-based；勿用 geometric adaptive |
| 剂量引导自适应 | dose-guided adaptive radiotherapy (DGART) | Zegers 2017 Acta Oncol；另见 DART 指其在线实现 |
| MR 引导自适应放疗 | MR-guided adaptive radiotherapy (MRgART) | 日本 JASTRO 在线 MRgART 指南；缩写 MRgART |
| CT 引导自适应放疗 | CT-guided adaptive radiotherapy (CTgART) | 胃肠肿瘤综述；易错：部分文献 CTgART 实指 CBCT 引导，须看原文定义 |
| 锥形束 CT 引导自适应 | CBCT-guided adaptive radiotherapy | Ethos 平台语境；勿与 fan-beam CT 引导混称 |
| 在线 MR 引导自适应 | online MR-guided adaptive radiotherapy (online MRgART) | JASTRO 指南标题用语；强调同一分次内完成 |
| 立体定向 MR 引导自适应放疗 | stereotactic MR-guided adaptive radiotherapy (SMART) | Bohoudi 2017 Radiother Oncol；缩写 SMART |
| 当日计划 | plan of the day (POD) | 膀胱癌文献；缩写 POD，指从计划库中选当日最适计划 |
| 计划库 | plan library | 亦作 library of plans；POP-ART 归为 online using a plan library；宫颈与膀胱 POTD 文献通用；勿与 plan bank 混用 |
| 闭环放疗 | closed-loop radiotherapy | Yan 1997 原始定义用 closed loop；易错：指反馈闭环，非设备闭环 |
| 自适应分次治疗 | adaptive fractionation therapy (AFT) | Lu 2008 Phys Med Biol；缩写 AFT，指调整分次剂量而非计划 |
| 生物学引导自适应放疗 | biologically guided adaptive radiotherapy | MDPI 2024 综述；与 anatomically guided 相对 |

### 工作流环节（20 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 参考计划 | reference plan | Ethos 与 Unity 均用；易错：与 initial plan 常混用但不等义；Ethos 与 Unity 通用；指已批准的初始计划，自适应时作为对照基准；Ethos 术语；初始批准的计划；来源 Elekta 官方 Unity 工作流描述 / 指自适应前的基准计划 / 勿写成 baseline plan 作官方对应词 |
| 初始计划 | initial treatment plan | 亦作 pre-treatment plan；指自适应前的基准计划 |
| 计划审批 | plan approval | NRG 用 documented physician approval；强调留痕 |
| 医师指令 | physician directive | NRG 用 physician directive；勿译 medical order |
| 每日影像采集 | daily imaging | 文献亦写 daily image acquisition；与 simulation imaging 区分 |
| 图像配准 | image registration | 分刚体与形变两类；易错：配准不等于摆位校正；TG-132 定义，求两组影像同一解剖点的几何变换 |
| 靶区与 OAR 重勾画 | re-contouring of targets and OARs | 主流 re-contouring；re-delineation 见 Elekta 临床叙述，二者可互换 |
| 重新模拟定位 | repeat simulation | NRG 亦作 re-simulation；指重做定位 CT |
| 计划重算 | plan recalculation | Unity 用 recalculated；Ethos 的 scheduled plan 即原计划重算 |
| 计划再优化 | plan re-optimization | 易错：粒子术语提案中专指保持布拉格峰分布仅调注量 |
| 完全再计划 | full re-planning | 粒子术语提案作 full adaptation；光子文献作 full online replanning |
| 剂量恢复 | dose restoration | 亦称 dose mimicking；目标是复现原剂量而非改进；粒子线术语建议文件；亦作 dose mimicking，以复现原剂量分布为目标 |
| 自适应计划 | adaptive plan | Ethos 缩写 ADP；亦作 adapted plan；与 scheduled plan（原计划按当日解剖重算）成对出现 |
| 预测剂量 | predicted dose | MRIdian 用语；指不调整时当日将接受的剂量 |
| 计划选择 | plan selection | TROG 试验用 ART plan selection；POD 的核心步骤 |
| 计划 QA | plan QA | NRG 用 PSQA 即 patient specific QA；自适应计划需逐次 QA |
| 治疗实施 | treatment delivery | 勿把 delivery 译作传输；与 beam-on 区分 |
| 束流门控 | beam gating | MRIdian 与 Radixact 均用 gating；属实时自适应手段 |
| 分次内成像 | intrafraction imaging | Accuray 技术页用语；与 pretreatment imaging 相对 |
| 剂量评估 | dose evaluation | 亦作 dosimetric evaluation；含 DVH 与等剂量线复核；通用表述 / 厂商官方界面多用 plan evaluation、DVH evaluation / 勿当作某家注册功能名 |

### 时间维度（11 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 分次 | fraction | 缩写 fx；勿译作分数 |
| 分次间 | interfraction | 亦写 inter-fraction；指两次治疗之间 |
| 分次内 | intrafraction | 亦写 intra-fraction；指单次照射期间 |
| 疗程 | treatment course | 亦作 course of treatment；非 cycle |
| 疗程中 | during the treatment course | 易错：不用 intracourse，文献无此搭配 |
| 疗程中评估 | 待核 | 仅查得 during the treatment course 与 mid-treatment 描述，无固定术语 |
| 每日 | daily | 与 per fraction 不等价，注意区分频次口径 |
| 每周 | weekly | 常作 weekly adaptation 频次；非 q1w 处方写法 |
| 按需 | on-demand | MDPI 2024 综述用 daily weekly or on-demand；连字符不可省 |
| 自适应触发时机 | adaptation timing | Roussakis 论文用 adaptation timing；临床亦作 trigger for adaptation |
| 当日解剖 | anatomy of the day | Ethos 与 MRIdian 均用；勿直译 anatomy of today；亦称 daily anatomy |

### 流程与角色（13 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 自适应决策 | decision to adapt | MRIdian 用 treat-as-is or adapt；名词化用 adaptation decision |
| 自适应工作流 | adaptive workflow | 亦作 ART workflow；平台文档高频 |
| 自适应流程 | ART process | Elekta 用 Online ART processes；指整体流程，与 workflow 近义 |
| 工作队列 | worklist | IHE-RO 用 treatment delivery worklist；勿译 task list |
| 批量处理 | batch processing | 文献用 batch planning 与 batch queue；指后台排队成批生成计划 |
| 自动审批 | 待核 | 仅查得 QA 领域 auto-approve，ART 在线流程无对应固定说法 |
| 人工确认 | manual confirmation | 文献用 manual inspection and confirmation；强调勾画后放行 |
| 自适应计划者 | adaptive planner | MRIdian 用语；可由物理师或剂量师担任 |
| 主治医师 | attending physician | 缩写 AP；与 covering physician 角色不同 |
| 放射治疗师 | radiation therapist (RTT) | 缩写 RTT；英式文献亦作 radiographer |
| 医学物理师 | medical physicist | 缩写 MP；勿简写 physicist 于正式译文 |
| 剂量师 | dosimetrist | 勿译作剂量学家；与 planning radiographer 对应 |
| 多学科团队 | multidisciplinary team (MDT) | 缩写 MDT；在线 ART 分工描述常用 |

## 三、触发、判据与决策

### 触发与判据（16 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 自适应触发 | adaptation trigger | NRG 综述；文献亦作 replanning trigger，勿写成 adaptive indication |
| 触发条件 | trigger criteria | B-ART 方案；单数亦见 trigger criterion，勿用 trigger factor |
| 触发阈值 | trigger threshold | 鼻咽癌 sCT 触发研究；与 action level 不等同，后者是可执行动作分级 |
| 行动阈值 | action level | Zhang 2018 Pract Radiat Oncol；亦作 action threshold，指触发人工复核的可执行阈值 |
| 影像触发 | image-based trigger | Roussakis 分类作 observation on image；与剂量触发并列，无单一固定说法 |
| 剂量触发 | dosimetric triggering | Lim 2014 IJROBP 标题作 dosimetrically triggered；形容词形式 dosimetry-triggered |
| 临床触发 | clinical observation | Roussakis 三类触发之一；指体重下降、面罩不合、可触及病灶变化等床旁观察 |
| 解剖学判据 | anatomical criteria | B-ART 方案；与剂量学判据成对出现，勿混作 geometric criteria |
| 剂量学判据 | dosimetric criteria | 文献常用 dose-volume criteria 指具体 DVH 达标项，二者不宜互替 |
| 临床判据 | clinical criteria | NRG 综述作 predefined clinical criteria；强调预设而非事后判断 |
| 评估判据 | evaluation criteria | 计划评估语境亦作 plan evaluation criteria；勿与 acceptance criteria 混用 |
| 偏差超限 | deviation exceeding tolerance | 文献表述为 exceed clinically acceptable errors 或 exceed predefined thresholds，无统一名词 |
| 累积剂量偏差 | cumulative dose deviation | MDACC 预测模型作 deviation between planned and accumulated dose；强调 planned 对 accumulated |
| 重新计划指征 | indication for replanning | NRG 综述亦作 indication for ART；指有客观依据的适应证，非个人偏好 |
| 体重下降阈值 | weight loss threshold | 头颈 ART 文献多用 15% 至 22% 作为再计划阈值；须写明基线为模拟定位体重 |
| 解剖学变化 | anatomical change | 与 anatomical variation 近义；interfractional 与 intrafractional 必须区分 |

### 决策逻辑（14 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 自适应决策 | adaptation decision | NRG 综述作 decision on whether to adapt；名词化时用 adaptation decision |
| 决策树 | decision tree | 头颈肿瘤缩小预测与宫颈 PoD 获益人群分层的标准用法；缩写 DT 少用 |
| 决策流程 | decision-making workflow | 亦作 clinical decision workflow；勿简写为 decision flow |
| 决策流程图 | decision flowchart | 宫颈 POTD 标准作业流程用 flowchart 指该图；决策树图另称 decision tree |
| 分级决策 | 待核 | 未查到固定英文；文献按 adaptation level 或 strategy 分级表述，tiered decision-making 无权威出处，勿自造 |
| 是否需要自适应 | need for adaptation | 亦作 assess the need for adaptation；不要译作 adaptive necessity |
| 预测计划 | predicted plan | AAPM 专著第 9 章；指原计划注量在当日解剖上重算，用于判断是否需自适应 |
| 继续原计划 | continue with the original plan | 平台语境作 scheduled plan（Ethos）或 reference plan（Unity），非 new plan |
| 修改计划 | plan modification | 亦作 treatment plan modification；泛指任何计划变更，不特指再优化 |
| 重新计划 | replanning | 与 re-optimization 区别：replanning 指重新生成计划，可换目标函数或束流设置 |
| 计划切换 | switch to the adapted plan | 无固定名词；Ethos 语境为在 scheduled plan 与 adapted plan 间选择，勿译 plan switching |
| 人工审核 | manual review | 亦作 physician review；文献强调 insufficient manual review 是主要失效模式 |
| 医师审批 | physician approval | NRG 综述作 documented physician approval；强调留痕，非口头同意 |
| 二次剂量验证 | secondary dose calculation | 亦作 independent dose calculation；Ethos 用 Mobius，Unity 用 RayStation 复核 |

### 计划选择策略（15 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 计划库方法 | plan-library approach | 粒子线术语建议文件列为标准策略名；与 full adaptation 相对 |
| 逐日计划 | plan of the day (POTD) | 缩写 POTD 与 PoD、POD 三种写法并存；POTD 多见于宫颈癌文献，正文首次出现须给全称 |
| 多计划库 | library of plans (LoP) | de Hond 2025 Radiother Oncol 用 LoP；与 plan library 同义，缩写须统一 |
| 预先计划库 | pre-generated plan library | 亦作 pre-optimized plan library；强调治疗前生成，与在线重优化相对 |
| 计划排序 | 待核 | 未查到固定英文；文献只做 plan selection 或 scoring 后取最优，plan ranking 非既有术语，勿自造 |
| 计划评分 | plan scoring | 膀胱 sCT 计划选择研究用 linear scoring function；商用评分系统另称 ProKnow score |
| 最优计划选择 | optimal plan selection | 亦作 identify the optimal plan；与 acceptable plan 分级概念配套使用 |
| 可接受计划 | acceptable plan | Mason 2025 PMB 的 qSOP 区分 optimal 与 acceptable；勿一律译成 optimal |
| 计划匹配 | plan matching | 文献表述为 select the plan best matching the current anatomy，名词形式不固定 |
| 计划选择一致性 | plan selection agreement | 亦作 concordance；宫颈多中心研究报告 63.5% concordance，注意与 observer variability 区分 |
| 计划使用频次 | plan selection frequency | 宫颈 POTD 文献统计各计划被选比例；勿译作 plan usage rate |
| 鲁棒备用计划 | robust backup plan | 宫颈 POTD 库中的 motion robust backup plan；用于其余计划均不可用时 |
| 空膀胱计划 | empty bladder plan | 宫颈 POTD 库三方案之一；缩写 EB，须与 intermediate bladder 区分 |
| 充盈膀胱计划 | full bladder plan | 宫颈 POTD 库三方案之一；缩写 FB，勿译作 filled bladder plan |
| 计划库更新 | plan library update | 文献表述为 offline replanning to generate an updated plan library；非 online 环节 |

### 计划调整方式（14 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 位置适配 | Adapt to Position (ATP) | Elekta 官方写法；缩写 ATP 全称 Adapt to Position，Ethos 无此命名，用 scheduled plan 与 adaptive plan |
| 形状适配 | Adapt to Shape (ATS) | Elekta 官方写法；缩写 ATS 全称 Adapt to Shape，勿写成 adapt-to-shape 之外的 adaptive shaping |
| 简化形状适配 | ATS-Lite | 文献报道的中间方案；靶区稳定时仅改轮廓与相关 OAR，非厂商标准命名 |
| 位置修正 | position correction | IGRT 语境亦作 online correction；仅平移旋转校正，不改计划 |
| 平移修正 | translational correction | 文献作 couch translation 或 translational couch movement；与 rotation 校正分开表述 |
| 床移修正 | couch shift | 指实际移动治疗床；Unity 因床不能移而改用虚拟床移，二者不可混译 |
| 虚拟床移 | virtual couch shift | AAPM 专著第 9 章；ATP 的核心机制，移计划不移床 |
| 部分重优化 | segment weight optimization (SWO) | 缩写 SWO 全称 segment weight optimization；AAPM 专著列为 reoptimized plan 的轻量实现，与 full reoptimization 相对 |
| 全流程重优化 | full re-optimization | 亦作 complete re-optimization；含注量优化加叶片分段，与仅调权重相对 |
| 分段形状适形 | segment aperture morphing (SAM) | 缩写 SAM 全称 segment aperture morphing；Unity 分段适配的核心算法，靠 MLC 形变替代床移 |
| 原始分段 | original segments | Unity 六种适配方法中的 A 法；指沿用原分段与 MU 仅重算剂量 |
| 剂量重算 | dose recalculation | 与 re-optimization 区别：仅在新解剖上重算，优化变量不变 |
| 轮廓传播 | contour propagation | 多由形变配准完成；文献强调须人工编辑，不可直接采用；主流英文；structure propagation 亦见，二者勿对立使用 |
| 再优化 | re-optimization | 与 replanning 区别：保留原计划束流与分段框架，仅优化权重或形状；勿与 re-planning 互换 |

### 风险分层与量化（11 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 风险分层 | risk stratification | 头颈 ART 预测研究亦作 risk profile；ART risk profiles 指按再计划概率分组 |
| 剂量风险分层 | 待核 | 未查到现成英文对应；文献只有基于剂量学因素的 risk profiling 或 dosimetric predictors，勿自造 dosimetric risk stratification |
| 高危患者 | high-risk patient | 文献作 high-risk group 或 high risk profile；判定依据须写明是临床还是剂量学因素 |
| 累积剂量 | accumulated dose | 亦作 cumulative dose；NRG 综述强调其精度取决于 DIR 生成的 DVF |
| 逐日剂量 | dose of the day (DOTD) | 缩写 DOTD 全称 dose of the day；Accuray PreciseART 的既有功能名，勿译 daily dose |
| 预计总剂量 | projected total dose | Accuray 术语；指按末次分次解剖外推的全疗程剂量，与 accumulated dose 不同 |
| 计划质量指标 | plan quality metrics | 亦作 DVH metrics；具体指 target coverage 与 OAR dose 两类指标 |
| 剂量偏差 | dose deviation | 亦作 dosimetric deviation；须区分 planned 对 delivered 与 planned 对 accumulated；TG-218 剂量偏差直方图用此词；与 dose difference 同义但更常用于统计表述 |
| 覆盖率变化 | change in target coverage | NRG 综述举例 PTV coverage 下降 4.5%；勿简写为 coverage loss |
| 剂量学影响 | dosimetric impact | 触发判据核心概念，文献作 sufficient dosimetric impact；勿译作 dose effect；用于自适应前后剂量指标变化，如 dosimetric impact of online ART |
| 计划稳健性 | plan robustness | 文献作 robust toward changes in anatomy；与 robustness optimization 不同概念 |

## 四、影像、合成影像与配准

### 影像模态与采集（16 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 机房内影像（治疗室内成像） | in-room imaging | 上位概念；TG-132 用 in-room images；含 kV、MV、CBCT、CT-on-rails、MR，勿等同于 kV imaging |
| kV 级影像 | kilovoltage imaging | 缩写 kV imaging；与 megavoltage imaging 相对 |
| MV 级影像 | megavoltage imaging | 缩写 MV imaging；多经 EPID 采集，软组织对比低于 kV |
| 锥形束 CT | cone-beam CT | 缩写 CBCT；Radiopaedia 列为 CT 变体，锥形束加二维探测器 |
| 扇束 CT | fan-beam CT | 与 cone-beam 几何相对；常规诊断 CT 即扇束 |
| 诊断级 CT | diagnostic-quality CT | 与 CBCT 对比时的限定语；CT-on-rails 与 HyperSight 常用此说法 |
| 滑轨 CT | CT-on-rails | 亦称 in-room CT；治疗室内诊断级 CT |
| 磁共振影像 | magnetic resonance imaging | 缩写 MRI；MR-Linac 影像链的核心模态 |
| 超声影像 | ultrasound imaging | 缩写 US；经腹超声用于前列腺定位 |
| 表面成像 | surface imaging | 三维体表成像；SGRT 的成像基础 |
| 正电子发射断层成像 | positron emission tomography | 缩写 PET；临床多为 PET/CT |
| 机载影像系统 | on-board imager | 缩写 OBI；Varian 商品名，Elekta 对应 XVI |
| 电子射野影像装置 | electronic portal imaging device | 缩写 EPID；用治疗束本身成像 |
| kV 正交影像 | kV orthogonal radiographs | 与 DRR 比对；主要匹配骨性解剖 |
| 数字重建放射影像 | digitally reconstructed radiograph | 缩写 DRR；由计划 CT 前向计算生成 |
| 四维 CT | four-dimensional CT | 缩写 4DCT；按呼吸相位重排 |

### 合成与校正影像（19 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 合成 CT | synthetic CT | 缩写 sCT；上位概念，含 CBCT 来源与 MR 来源 |
| 虚拟 CT | virtual CT | 缩写 vCT；RayStation 特定算法，形变计划 CT 与校正 CBCT 混合，非 sCT 的通用同义词 |
| 伪 CT | pseudo-CT | MR 生成 CT 的文献常用；与 sCT 常混用，勿与 planning CT 的 pCT 缩写冲突 |
| 替代 CT | substitute CT | 同 sCT；MR-only 放疗文献用 |
| CBCT 校正 | CBCT correction | 含 HU 转换与低频伪影去除两个环节 |
| 校正 CBCT | corrected CBCT | 缩写 cCBCT；RayStation 算法名，与 vCT 并列 |
| HU 校正 | HU correction | 缩写全称 Hounsfield unit correction；亦称 CT number correction |
| HU 映射 | HU mapping | 亦称 CT number mapping；CBCT 强度到 HU 的体素级查找表 |
| 电子密度映射 | electron density mapping | 剂量计算用；体密度赋值时英文为 bulk density assignment |
| CT 值校准 | CT number calibration | 亦作 HU-density calibration |
| 散射校正 | scatter correction | 含 USC 与 ISC 两类实现 |
| 均匀性校正 | uniformity correction | 缩写 USC 即 uniform scatter correction |
| 伪影校正 | artifact correction | 含 beam hardening、ring、metal 等分支 |
| 截断校正 | truncation correction | 全称 projection data truncation correction |
| 视野补偿 | field-of-view extension | 亦作 CBCT padding 或 patching；勿直译 FOV compensation |
| 图像质量改善 | image quality improvement | 泛称；具体指标另立条目 |
| 金属伪影 | metal artifact | 缩写 MAR 即 metal artifact reduction |
| 射束硬化 | beam hardening | 表现为 cupping 与 streaks |
| 抗散射栅 | anti-scatter grid | 缩写 ASG；与软件散射校正互补 |

### 配准（21 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 图像融合 | image fusion | 与配准不同，指把配准结果叠加显示的环节；TG-132 |
| 刚性配准 | rigid registration | 缩写 RIR；保持所有点间距，含各方向平移与旋转 |
| 平移配准 | translational registration | 仅平移，无旋转 |
| 仿射配准 | affine registration | 在刚性基础上加缩放、剪切、平面反射，平行线仍平行 |
| 形变配准 | deformable registration | 与 DIR 同义；勿译 deformable fusion |
| 形变图像配准 | deformable image registration | 缩写 DIR；自由度可达源数据集体素数的三倍 |
| 位移矢量场 | deformation vector field | 缩写 DVF；亦称 displacement vector field |
| 配准精度 | registration accuracy | 与 registration error 分开处理，勿互替 |
| 配准误差 | registration error | 泛指；量化用 TRE、MDA、DSC |
| 目标配准误差 | target registration error | 缩写 TRE；标志点残差，TG-132 建议不超过 2 至 3 mm |
| 平均一致距离 | mean distance to agreement | 缩写 MDA；亦称 mean distance to conformity |
| Dice 相似系数 | Dice similarity coefficient | 缩写 DSC；TG-132 建议容差 0.8 至 0.9 |
| 雅可比行列式 | Jacobian determinant | 大于 1 膨胀，小于 1 收缩，小于等于 0 为非物理形变 |
| 配准掩膜 | registration mask | 限定参与配准的区域，可排除无关结构 |
| 感兴趣区域配准 | region-of-interest registration | 亦称 ROI-based registration |
| 骨性配准 | bony anatomy registration | 亦称 bone-based registration；软组织对比不足时的默认策略 |
| 软组织配准 | soft-tissue registration | CBCT 与 MR 引导常用 |
| 配准质量评估 | registration quality assessment | 含定性工具与定量指标两类 |
| 配准一致性 | registration consistency | MIRSIG 术语；正反向配准结果应一致 |
| 移动数据集 | moving dataset | TG-132 的 Study A，被变换的一方 |
| 固定数据集 | stationary dataset | TG-132 的 Study B，作为参考的一方 |

### 引导与监测（18 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 影像引导放疗 | image-guided radiation therapy | 缩写 IGRT |
| 每日影像引导 | daily image guidance | 与每周 port film 时代相对 |
| 分次内监测 | intrafraction monitoring | 与 interfraction 相对，注意拼写非 intra-fractional monitoring |
| 分次间变化 | interfraction variation | 含解剖与摆位改变 |
| 呼吸监测 | respiratory monitoring | 含表面替代信号与影像法 |
| 呼吸门控 | respiratory gating | 亦称 gating；按呼吸相位开关束 |
| 屏气 | breath-hold | 临床多与 DIBH 连用 |
| 深吸气屏气 | deep inspiration breath hold | 缩写 DIBH；乳腺癌与肺癌常用 |
| 追踪 | tracking | 实时跟随靶区位置 |
| 无标记追踪 | markerless tracking | 亦称 fiducial-free tracking |
| 六自由度校正 | six-degrees-of-freedom correction | 缩写 6DoF；三平移加三旋转 |
| 床移校正 | couch shift correction | 亦称 couch correction；读出轴为 Lat、Lng、Vrt |
| 等中心校正 | isocenter correction | 机器层面指等中心偏差修正，Varian 的 IsoCal 即此类；患者层面常说 isocenter alignment |
| 射束保持 | beam hold | 超阈值自动停束，亦称 automatic beam-hold |
| 表面引导放疗 | surface guided radiation therapy | 缩写 SGRT；非电离，Vision RT 与 C-RAD 为主流厂商 |
| 光学表面监测系统 | optical surface monitoring system | 缩写 OSMS；Varian 产品名 |
| 摆位验证 | position verification | 治疗前影像确认，区别于分次内监测 |
| 残余误差 | residual error | 校正后剩余偏差，与 action level 比较 |

### 分割与重勾画（13 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 自动勾画 | auto-contouring | 与 auto-segmentation 近义，临床流程语境更常用 |
| 自动分割 | auto-segmentation | 算法语境更常用，Ethos 官方称 AI segmentation |
| 智能勾画 | AI-based auto-contouring | 厂商营销词 Intelligent Contouring 未在官方英文页核实；Elekta 官方用 AI contouring |
| 重勾画 | re-contouring | 自适应流程中对当日影像的再勾画 |
| 形变轮廓传播 | deformable contour propagation | 基于 DIR 的传播，非 rigid copy |
| 轮廓编辑 | contour editing | Ethos 界面称 Edit Contours |
| 多模态辅助勾画 | 待核 | 文献见 multimodality-assisted contouring 与 multi-modality image-based contouring，未查到统一规范术语 |
| 影响结构 | influencer structure | Ethos 术语；影响靶区形状的邻近结构，可 AI 勾画或形变拷贝 |
| 预计划 | scheduled plan | Ethos 术语；参考计划在当日解剖上重算，勿译 planned plan |
| 自适应计划 | adapted plan | Ethos 术语；按当日解剖重新优化 |
| 图像分割 | image segmentation | 泛指，勿与 auto-segmentation 混同 |
| 深度学习分割 | deep-learning segmentation | 常用 CNN 或 U-Net 架构；来源 RaySearch 官方 RayStation 资料 / 带连字符 / 勿写成 deep learning auto segmentation 作固定名 |
| 结构集 | structure set | DICOM 对象；命名规范见 TG-263 |

## 五、剂量累积、评估与质量控制

### 剂量累积（19 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 剂量累积 | dose accumulation | 来源 AAPM TG-132 专题与 ESTRO 剂量映射工作组；勿与 dose summation（软件功能的“求和”）混用；来源 RaySearch 官方资料，作 dose deformation and accumulation / 通用技术词 / 勿写成 dose stacking |
| 形变剂量累积 | deformable dose accumulation | 缩写 DDA；AAPM 2019 专题与 Radiat Oncol 2024 述评均用此形，不写 deformable dose summation |
| 累积剂量分布 | accumulated dose distribution | 与 composite dose distribution（多疗程叠加）语义不同，前者强调逐分次累积 |
| 分次剂量 | fraction dose | 亦作 dose per fraction；单次剂量不可写成 single dose |
| 逐日剂量 | daily dose | 自适应文献常作 dose of the day，指当日解剖上的计算剂量 |
| 总疗程剂量 | total dose over the treatment course | NRG 自适应综述与 MR-linac 验证文献用 total dose；勿直译 whole course dose |
| 剂量映射 | dose mapping | ESTRO 工作组统一用 DMA 表示 dose mapping/accumulation |
| 剂量形变 | dose warping | 指按 DVF 变形后重采样；易与 dose mapping 混用，warping 强调几何变换 |
| 剂量追踪 | dose tracking | 常与 dose of the day 连用；非 tracer 意义上的 tracking；来源 RaySearch 官方 RayStation 资料 / 为模块名，首字母大写 / 勿写成 DoseTrack |
| 参考 CT 映射 | dose mapping to the reference CT | 参考数据集通常为计划 CT；NRG 综述表述为 warped back to the reference CT |
| 剂量累积误差 | dose accumulation error | 主要源于体素映射误差，高剂量梯度区被放大 |
| 剂量累积不确定性 | dose accumulation uncertainty | 与 DIR 不确定性同源；体积变化器官（膀胱、直肠）最大 |
| 独立剂量累积 | 待核 | 未查到固定英文搭配；若指不经 TPS 的独立累积流程，应表述为 independent verification of accumulated dose |
| 复合剂量 | composite dose | 多疗程或多模态叠加后的剂量，reirradiation 场景常用 |
| 剂量求和 | dose summation | MIM 产品页用词；与 dose accumulation 的算法含义需区分 |
| 直接剂量映射 | direct dose mapping | 与 voxel warping、energy/mass-congruent mapping 并列的三类映射策略 |
| 体素映射 | voxel mapping | DIR 假定一对一映射，器官充盈或靶区缩小时不成立 |
| 位移矢量场 | displacement vector field | 缩写 DVF；剂量形变与不确定性传播的计算基础 |
| 靶区配准误差 | target registration error | 缩写 TRE；AAPM TG-132 推荐的几何精度指标之一 |

### 剂量评估（15 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 计划质量评估 | plan quality assessment | 亦作 plan quality evaluation；英国文献用 plan appraisal |
| 覆盖率 | coverage | 常写 target coverage，缩写 TC，多定义为 V100% |
| 适形指数 | conformity index | 缩写 CI；Paddick 式与 ICRU 83 式定义不同，引用须注明 |
| 均匀性指数 | homogeneity index | 缩写 HI；ICRU 83 定义为 D2% 减 D98% 再除以 D50%，越小越均匀 |
| 剂量差图 | dose difference map | 逐体素相减得到；勿写成 dose subtraction image |
| 剂量比较 | dose comparison | 计划间或计算与测量间的分布比较 |
| DVH 比较 | DVH comparison | 累积 DVH 曲线对比，常配 DVH 指标差值 |
| DVH 指标 | DVH metrics | 亦作 DVH parameters；D98%、V100% 等统称 |
| 约束违反 | constraint violation | 亦作 dose constraint violation；勿用 constraint breach 作正式译名 |
| 约束满足率 | constraint compliance rate | 文献惯用 constraint compliance 或 fraction pass rate（Fx Pass %），rate 为统计量非固定术语 |
| 临床可接受性 | clinical acceptability | TG-218 用 clinically acceptable plan；指未超干预限值 |
| 梯度指数 | gradient index | 缩写 GI；亦称 R50%，即 50% 处方等剂量体积与 PIV 之比 |
| 处方等剂量体积 | prescription isodose volume | 缩写 PIV；适形指数计算的分子分母基础 |
| 剂量梯度 | dose gradient | 剂量映射不确定性与 gamma 失败点的敏感因素 |
| 剂量-体积约束 | dose-volume constraint | OAR 评估的基本单位，如 V36Gy 小于 1.5 cc |

### 自适应放疗专属 QA（12 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 每次自适应 QA | per-fraction adaptive QA | 文献亦作 adaptive plan QA、plan QA per fraction；强调逐分次而非逐疗程 |
| 分次前 QA | pre-fraction QA | 通用表述为 pre-treatment QA；自适应语境强调分次照射前完成 |
| 独立剂量计算 | independent dose calculation | 缩写 IDC；ESTRO-EPTN 指南定义为用独立算法正向重算已批准计划 |
| 二次剂量校核 | secondary dose check | 亦作 secondary dose calculation 或 secondary dose/MU calculation；TG-219 中与 independent/second check 并提，独立性按 TG-114 由算法与束流数据判定 |
| 计划核验 | plan verification | 与 plan check（TG-275 计划与病历审核）不同，前者指剂量学核验 |
| 机器参数检查 | machine parameter check | 对应日志文件中的 leaf position、gantry angle、MU 等实际值核对 |
| 影像链 QA | 待核 | 影像链直译为 imaging chain，但 AAPM TG-142 用 imaging QA、TG-179 用 IGRT QA，未见 imaging chain QA 固定表述 |
| 端到端测试 | end-to-end test | 缩写 E2E；覆盖影像、配准、计划、QA、照射全链路 |
| 全流程验证 | end-to-end workflow validation | 文献标题作 end-to-end validation 与 end-to-end QA workflow |
| 失败模式分析 | failure mode analysis | 属 FMEA（failure mode and effects analysis，TG-100）组成部分，配 RPN 排序 |
| 在线计划 QA | online plan QA | 与 offline plan QA 相对；自适应计划出束前在治疗床上完成 |
| 计划完整性检查 | plan integrity check | 核对计划数据在 TPS 与记录验证系统间传输一致性 |

### 常规 QA 对照（15 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 患者特异性 QA | patient-specific QA | 缩写 PSQA；亦作 patient-specific quality assurance |
| Gamma 分析 | gamma analysis | 结合剂量差与 DTA 的 γ 指数法，Low 1998 提出 |
| 通过率 | gamma passing rate | TG-218 原文用 γ passing rate，图注亦作 gamma pass rate；勿写 pass percentage |
| 测量与计算比对 | measured-versus-calculated dose comparison | 文献常表述为 comparison between measured and calculated dose |
| 电离室测量 | ionization chamber measurement | 点剂量参考标准，常作绝对剂量校准 |
| 胶片测量 | film measurement | 现多用 radiochromic film（EBT3），需注明刻度曲线 |
| EPID 剂量学 | EPID dosimetry | EPID 为 electronic portal imaging device 缩写；分 pretreatment 与 in vivo 两类 |
| 日志文件分析 | log file analysis | 亦作 log file-based QA；含 trajectory log 与 dynalog |
| 容差限值 | tolerance limit | 缩写 TL；TG-218 取 γ 通过率不低于 95% |
| 干预限值 | action limit | 缩写 AL；TG-218 取 γ 通过率不低于 90%，低于则不得治疗 |
| 剂量阈值 | dose threshold | TG-218 取处方剂量 10%，用于排除低剂量区对通过率的偏置 |
| 探测器阵列 | detector array | 含二维电离室阵列与二极管阵列，属测量法 PSQA |
| 在体剂量测量 | in vivo dosimetry | 治疗中实测，可捕捉摆位与解剖变化类错误 |
| 机器日志文件 | machine log file | Varian 分 trajectory log 与 dynalog，采样间隔不同 |
| 剂量重建 | dose reconstruction | 由日志或 EPID 反推实际投照剂量，用于分次后核验 |

### 不确定性与误差（11 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 不确定性 | uncertainty | 与 error（已实现的偏差）严格区分，UK 共识术语表有明确定义 |
| 误差预算 | uncertainty budget | 剂量学惯用 uncertainty budget；error budget 罕见，宜并列注释 |
| 鲁棒性 | robustness | 指计划对既定不确定情形的钝感程度，非统计学稳健性 |
| 鲁棒性评估 | robustness evaluation | 亦作 robustness evaluation/uncertainty analysis，逐情形重算后比较 |
| 鲁棒优化 | robust optimization | 以 minimax 优化实现，RayStation 白皮书述最差情形下加权目标最优 |
| 最差情形评估 | worst-case evaluation | 亦作 worst-case scenario analysis；与 worst-case dose distribution 不同概念 |
| 边界评估 | margin assessment | 指 PTV 边界（margin）评估，文献有 CTV-to-PTV margin assessment；若指剂量分布边界则应改 boundary |
| 名义情形 | nominal scenario | 即无误差情形，与 perturbed scenario 对照 |
| 扰动情形 | perturbed scenario | 亦作 uncertainty scenario 或 error scenario |
| 摆位不确定度 | setup uncertainty | 通常以刚性位移量级描述，单位 mm |
| 射程不确定度 | range uncertainty | 质子治疗专用，常取相对阻止本领 3.5% 至 5% |

## 六、厂商系统与功能名

### 系统与平台（15 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 在线自适应放疗系统 | online adaptive radiotherapy system | 类别词，非注册商品名，不违反 online ART 锁定项（锁定针对动作与流程，系统类别名保留全称）/ 厂商原文多用 online adaptive RT、online adaptation / 勿逐字写成 on-line self-adaptive |
| MR 引导放疗系统 | MR-guided radiotherapy system (MRgRT) | Elekta 官网用 MR-guided radiotherapy / ViewRay Systems 原文用 MRI-guided radiation therapy / 缩写 MRgRT 为通用写法 |
| MR 直线加速器 | MR-Linac | Elekta 官方作 MR-linac，亦见 MR-Linac / 勿写成 MR linac 全小写 |
| 自适应放疗平台 | adaptive radiotherapy platform | Elekta 官网称 Unity 为 MR-guided adaptive radiotherapy platform / 属描述性表述，不是型号 |
| Ethos 治疗系统 | Ethos therapy | 来源 Varian 官网 / 官方定位原话为 an Adaptive Intelligence solution，引述时保留原文并加引号，自写正文不跟用 solution / Varian 现属 Siemens Healthineers |
| 自适应智能（品牌表述） | Adaptive Intelligence | 来源 Varian 官网及新闻稿 / 为商标式品牌词，官方中文页保留英文不译 / 勿意译成“自适应智能技术”后当产品名 |
| Halcyon 系统 | Halcyon system | 来源 Varian 官网 / 环形机架平台，可选 HyperSight / 官方拼写首字母大写，无数字后缀 |
| Elekta Unity | Elekta Unity | 来源 Elekta 官网 / 官方常简称 Unity，1.5 T MR-Linac / 勿写成 Unity MR-Linac System 等自造全称 |
| Unity Pro | Unity Pro | 来源 Elekta 官网 Unity 页面 / 为 Unity 的新一代平台名，非独立机型 / 勿拆写为 UnityPRO |
| MRIdian A3i | MRIdian A3i | 来源 ViewRay Systems 官网 / 大小写为 MRIdian，A3i 中 A 大写 i 小写 / 厂商现名 ViewRay Systems（原 ViewRay, Inc.） |
| MRIdian SMART | MRIdian SMART | 来源 ViewRay Systems 官方新闻稿 / 官方全称 Stereotactic MR-guided Adaptive Radiotherapy，另见 MR-guided stereotactic adaptive radiation therapy / 两种全称并存，缩写统一为 SMART |
| Radixact 系统 | Radixact System | 来源 Accuray 官网 / 另有 Radixact SynC System 型号写法 / 勿写成 Radixact X9 System 作为通用名 |
| CyberKnife S7 | CyberKnife S7 System | 来源 Accuray 官网 / 官方常带符号作 CyberKnife S7 System / 勿写成 CyberKnife S7 系统 混排 |
| RefleXion X1 | RefleXion X1 | 来源 RefleXion Medical 官网 / 平台名，厂商为 RefleXion Medical / 注意 X 大写、1 为数字 |
| SCINTIX 生物引导放疗 | SCINTIX biology-guided radiotherapy (BgRT) | 来源 RefleXion Medical 官网 / 属 RefleXion，与 ViewRay Systems 的 MRIdian 无关 / 勿把 SCINTIX 写成 MRIdian 的功能名 |

### 自适应功能与工作流（30 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 智能勾画 | AI segmentation | 来源 Varian 官网 Ethos 页 / 官方未见 Intelligent Contouring 写法，勿自造 / 大小写为 AI segmentation |
| 自动勾画 | AI-based auto contouring | 来源 Elekta 官网 Unity Pro 页 / 新闻稿另作 AI-assisted contouring / 勿写成 auto-contouring AI |
| 自动计划 | AI planning | 来源 Varian 官网 Ethos 页 / 与 AI segmentation 并列出现 / 勿扩写成 AI auto-planning |
| 自动计划（Pinnacle） | Auto-Planning | 来源 Philips 官方 Pinnacle³ 资料 / 带连字符，首字母大写 / 勿写成 Autoplanning 或 Auto Planning |
| 自动分割引擎 | auto-segmentation engine | 通用表述，非厂商功能名 / 各厂商分别用 AI segmentation、AutoSegmentation、deep-learning segmentation / 翻译时优先落到具体厂商写法 |
| 自动勾画（MRIdian） | auto-contour | 来源 ViewRay Systems 官方发布 / 与 auto-adapt、auto-gate 并列 / 勿写成 autocontour |
| 自动适应 | auto-adapt | 来源 ViewRay Systems 官方发布 / 指当日计划自动重优化 / 勿与 Elekta 的 Adapt to Shape 混用 |
| 自动门控 | auto-gate | 来源 ViewRay Systems 官方发布 / 另有 automated beam gating 表述 / 勿写成 autogating |
| 自动分割（Accuray） | AutoSegmentation | 来源 Accuray 官网 / 官方为一个词，中间无空格无连字符 / 勿写成 Auto Segmentation |
| 自适应计划 | adaptive planning | 来源 RaySearch 官方 RayStation 资料 / 通用技术词 / 勿与 adaptive therapy 混为一谈 |
| 自适应再计划 | adaptive replanning | 来源 RaySearch 官方 RayStation 资料 / 亦作 adaptive re-planning / 名词统一用 replanning |
| 位置自适应 | Adapt to Position (ATP) | 来源 Elekta 官网及官方临床文献 / 刚性位移参考剂量，不作轮廓重画 / 勿把 ATP 释为 Adaptive Treatment Planning |
| 形状自适应 | Adapt to Shape (ATS) | 来源 Elekta 官网及官方临床文献 / 按当日形变结构重新优化 / 勿把 ATS 释为 Adaptive Tracking System |
| 在线自适应工作流 | online adaptive workflow | 来源 Elekta 官网 / 与 offline adaptive 相对 / 勿写成 in-line workflow |
| 治疗床上自适应 | on-table adaptive workflow | 来源 ViewRay Systems 官网 / 强调患者不离开治疗床 / 勿写成 on-couch 与 on-table 混用同一译名 |
| 治疗床上自适应（Varian） | on-couch adaptive therapy | 来源 Varian 官方新闻稿 / Varian 惯用 on-couch / 与 ViewRay Systems 的 on-table 属不同厂商习惯 |
| 离线自适应放疗 | offline adaptive radiotherapy | 来源 Varian 官方网络研讨会用语及 Accuray 资料 / 与 online adaptive 相对 / 勿译成 off-line adaptive |
| PreciseART 离线自适应 | PreciseART Adaptive Radiation Therapy | 来源 Accuray 官网 / 官方注明为 offline adaptive 软件功能 / 大小写为 PreciseART，ART 全大写 |
| PreciseRTX 再治疗 | PreciseRTX Re-treatment | 来源 Accuray 官网 / 官方带连字符 Re-treatment / 勿写成 Retreatment 单独作为产品名 |
| 可变形配准 | deformable image registration (DIR) | 通用技术词，各厂商通用 / 缩写 DIR / 勿写成 deformable registration algorithm 作为术语名 |
| ADMIRE 配准引擎 | ADMIRE | 来源 Elekta 产品命名，全称 Advanced Medical Image Registration Engine / 是配准与轮廓传播引擎，不是影像链名称 / 全大写，勿写作 Admire |
| 多图谱自动勾画 | multi-atlas-based segmentation (MABS) | 来源 RaySearch 官方 RayStation 资料 / 缩写 MABS / 勿与 model-based segmentation (MBS) 混写 |
| 综合运动管理 | Comprehensive Motion Management | 来源 Elekta 官网 Unity Pro 页 / 含真实 MR 追踪与自动门控 / 三个词首字母均大写 |
| 同步追踪技术 | Synchrony | 来源 Accuray 官网 / 官方称 Synchrony real-time target tracking，Radixact 与 CyberKnife 共用 / 勿写成 Synchrony Respiratory Tracking 作为现用全称 |
| 自动束流控制 | automated beam control | 来源 ViewRay Systems 官网 / 与实时追踪配套 / 勿写成 automatic beam gating 表同一功能 |
| 优化器（Accuray） | VOLO Optimizer | 来源 Accuray 官网 / Radixact 侧作 VOLO Ultra / VOLO 全大写 |
| ClearRT 千伏 CT | ClearRT | 来源 Accuray 官网 / 官方描述为 helical fan-beam kVCT imaging / 勿写成 Clear CT 或 ClearRT CT |
| 数据管理系统（Accuray） | iDMS Data Management System | 来源 Accuray 官网 / 小写 i 开头大写 DMS / 勿写成 IDMS |
| 计划库管理 | 待核 | 仅查到 plan selection、plan comparison、plan summing 等官方表述，未见“计划库管理”对应固定功能名 / 建议按上下文译作 plan library 并注明为描述性表述 |
| 一键式工作流 | 待核 | 官方无对应固定功能名 / Philips 白皮书作 one push of the button，Elekta 作 guided workflow / 勿将 one-click workflow 当作厂商功能名 |

### 影像链与硬件（15 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 环形机架 | ring gantry | 来源 Varian 与 Accuray 官网，作 ring-gantry / Halcyon、Radixact、Unity 均属此结构 / 勿写成 O-ring 作为正式术语 |
| 机载影像系统 | onboard imaging | 通用表述 / Varian 产品名为 On-Board Imager (OBI) / 勿把 OBI 当作所有厂商通用词 |
| 迭代 CBCT 重建 | iterative CBCT reconstruction | 来源 Varian 官方 HyperSight 资料 / 用于降噪并提升 HU 准确性 / 勿写成 iterative cone-beam reconstruction 作产品名 |
| 迭代 CBCT（缩写） | iCBCT | 来源 Varian 官方资料 / 小写 i 加全大写 CBCT / 勿写成 ICBT 或 i-CBCT |
| 散射校正重建模式 | iCBCT Acuros | 来源 Varian 官方资料 / 在 iCBCT 基础上加散射校正 / 勿与剂量算法 Acuros XB 混写 |
| HyperSight 成像 | HyperSight imaging | 来源 Varian 官网 / 为 Ethos 与 Halcyon 的选配功能 / 一个词，S 大写，勿写成 Hyper Sight |
| 计划级 CBCT | Cone Beam CT for Planning (CBCTp) | 来源 Varian 官方 HyperSight 资料 / 与 IGRT 模式并列 / 小写 p 为模式标识 |
| 双能 CT | dual-energy CT (DECT) | 通用技术词 / 放疗端双能 CBCT 目前多为研究阶段，勿当作在售功能名 / 勿写成 double-energy CT |
| 三维 MR 影像 | 3D MR imaging | 来源 Elekta 官方 Unity 资料，每日 3D MR / 勿写成 3D-MRI 作产品名 |
| 电影 MR | cine MR | 来源 Elekta 官网，序列名作 Pelvis cine、Head and Neck cine / 亦作 cine imaging / 勿译成 movie MRI |
| 诊断级 1.5 T MR | diagnostic-quality 1.5T MRI | 来源 Elekta 官网 / 数字与单位间不加空格 / 勿写成 1.5 Tesla MRI 作为官方固定写法 |
| 0.35 T MR | 0.35 T MRI | 来源 ViewRay Systems 官方资料 / MRIdian 场强 / 勿写成 0.35 Tesla 单独使用 |
| 螺旋扇形束 kVCT | helical fan-beam kVCT imaging | 来源 Accuray 官网 ClearRT 描述 / 带连字符 fan-beam / 勿写成 fan beam CT |
| 高速多叶光栅 | ultra-fast multi-leaf collimator (MLC) | 来源 Accuray 官网 Radixact 页 / 带连字符 multi-leaf / 缩写 MLC |
| InTempo 影像系统 | InTempo Imaging System | 来源 Accuray 官方资料 / 配合 Synchrony 基准标记追踪 / 注意 Tempo 的 T 大写 |

### 商业与市场表述（10 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 自适应治疗 | adaptive radiotherapy (ART) | 通用表述，缩写 ART / Varian 亦用 adaptive therapy / 勿写成 adaptive radiation 表同一概念 |
| 精准放疗 | precision radiotherapy | 通用表述 / Elekta 品牌语用 precision radiation medicine / 勿写成 precise radiotherapy |
| 个体化治疗 | personalized treatment | Varian 官网用 personalized cancer care / 英式拼写为 personalised，需与全文一致 / 勿写成 individual therapy |
| 实时适应 | real-time adaptation | Accuray 官网用 real-time delivery adaptation / 通用表述 / 勿写成 realtime adaptation |
| 治疗当日调整 | on-table adaptation | ViewRay Systems 与 Elekta 官方均用 on-table 表述 / Varian 惯用 on-couch adaptation / 两种写法不要混用在同一文档 |
| 流程效率 | workflow efficiency | 通用表述 / Elekta 另用 operational efficiency / 勿写成 process efficiency 表放疗工作流；亦作 workflow optimization；反义表述 workflow complexity |
| 减少 PTV 外扩 | reduced PTV margins | 通用表述 / Elekta 官网原文为 smaller or zero margins / 勿写成 reduced PTV expansion |
| 零外扩 | zero margin | 来源 Elekta 官网 Unity Pro 页，作 smaller or zero margins、0mm PTV / 勿写成 no-margin |
| 15 分钟治疗时段 | 15-minute timeslot | 来源 Varian 官网 Ethos 描述 / timeslot 为一个词 / 勿写成 time slot 作官方引文 |
| 患者吞吐量 | patient throughput | 来源 ViewRay Systems 官网 / 通用运营表述 / 勿写成 patient flow 表同一指标 |

### 通用产品与技术词（9 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 治疗计划系统 | treatment planning system (TPS) | 通用类别，缩写 TPS / Varian 产品为 Eclipse，Elekta 为 Monaco，Philips 为 Pinnacle³ / 勿把 TPS 扩写成 treatment process system |
| 肿瘤信息系统 | oncology information system (OIS) | 通用类别，缩写 OIS / 典型产品为 ARIA、MOSAIQ / 勿与 TPS 混用 |
| 治疗管理系统 | treatment management system | Elekta ONE 文案中 treatment management 指功能而非系统名 / 放疗信息化语境通常应译 oncology information system / 易错点：不要把该词当作 OIS 的同义正式名 |
| 影像归档与通信系统 | picture archiving and communication system (PACS) | 通用类别，缩写 PACS / 勿写成 image archiving system |
| 剂量验证系统 | dose verification system | 通用类别 / 厂商工作流中亦称 patient-specific QA / 勿写成 dose check system |
| 独立剂量验证 | independent dose verification | 来源 Elekta 与 ViewRay Systems 官方工作流描述 / 常由第三方软件完成 / 勿写成 second check calculation 作正式术语 |
| 合成 CT | synthetic CT (sCT) | 来源 Varian 官方 Adaptive Intelligence Consortium 白皮书 / 小写 s 大写 CT / 勿写成 pseudo-CT |
| 剂量体积直方图 | dose-volume histogram (DVH) | 通用技术词，缩写 DVH / 带连字符 dose-volume / 勿写成 DV histogram |
| 计划比较与计划叠加 | plan comparison and plan summing | 来源 Accuray 官网 Accuray Precision 描述 / 勿写成 plan merge |

## 七、临床适应证与结局

### 适应证与治疗部位（20 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 前列腺癌 | prostate cancer | 局限性前列腺癌 = localized prostate cancer |
| 膀胱癌 | bladder cancer | 膀胱保留治疗 = bladder preservation |
| 肌层浸润性膀胱癌 | muscle-invasive bladder cancer | 缩写 MIBC；ART 指征中最常引用的膀胱癌类型 |
| 宫颈癌 | cervical cancer | 子宫颈癌同此译法 |
| 局部晚期宫颈癌 | locally advanced cervical cancer | 缩写 LACC |
| 头颈鳞状细胞癌 | head and neck squamous cell carcinoma | 缩写 HNSCC；泛指时用 head and neck cancer |
| 肺癌 | lung cancer | 中央型肺癌 = centrally located lung cancer |
| 非小细胞肺癌 | non-small cell lung cancer | 缩写 NSCLC；小细胞肺癌 = small cell lung cancer |
| 胰腺癌 | pancreatic cancer | — |
| 局部晚期胰腺癌 | locally advanced pancreatic cancer | 缩写 LAPC；不可切除 = unresectable |
| 肝癌 | hepatocellular carcinoma | 缩写 HCC；文献亦用 liver cancer 泛指 |
| 食管癌 | esophageal cancer | 英式拼写 oesophageal；两者并存于同一期刊 |
| 直肠癌 | rectal cancer | 局部晚期直肠癌 = locally advanced rectal cancer |
| 乳腺癌 | breast cancer | 保乳术后放疗 = adjuvant breast radiotherapy |
| 脑转移 | brain metastases | 单数 brain metastasis；术后瘤腔 = resection cavity |
| 寡转移 | oligometastatic disease | 缩写 OMD；寡转移灶 = oligometastases；寡进展 = oligoprogression |
| 局部晚期 | locally advanced | 缩写 LA；常作 LA-HNSCC、LACC |
| 复发再程 | re-irradiation for recurrence | 再程放疗 = re-irradiation 亦拼 reirradiation；非 retreatment 单词对应 |
| 术后瘤腔 | resection cavity | 脑转移术后靶区；亦作 postoperative cavity、surgical cavity |
| 前列腺床 | prostatic fossa | 前列腺切除术后放疗靶区；亦作 prostate bed |

### 临床获益与结局指标（13 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 靶区外扩缩减 | PTV margin reduction | 文献固定搭配为 margin reduction；margin shrinkage 专指肿瘤体积缩小，不可混用 |
| 外扩边界 | margin | 完整表述 CTV-to-PTV margin；动词义用 margin expansion |
| 安全边界 | safety margin | 出自 ICRU 62 对几何不确定度的处理；非 PTV margin 的同义词 |
| 正常组织受量降低 | reduced dose to normal tissues | 亦作 reduced dose to organs at risk、improved sparing |
| 危及器官受量 | dose to organs at risk | 缩写 OAR；OAR = organ at risk |
| 毒性降低 | toxicity reduction | 亦作 reduced toxicity；具体表述 lower rates of grade ≥ 3 toxicity |
| 局部控制率 | local control rate | 缩写 LC；区域控制 = locoregional control |
| 无进展生存 | progression-free survival | 缩写 PFS；生化失败无进展生存 = biochemical failure-free survival |
| 总生存 | overall survival | 缩写 OS；中位总生存 = median overall survival |
| 生活质量 | quality of life | 缩写 QoL；患者报告结局 = patient-reported outcome，缩写 PRO |
| 治疗时间 | treatment time | 单次占用时间须写 on-table time 或 on-couch treatment time，避免歧义 |
| 剂量学优势 | dosimetric advantage | 亦作 dosimetric benefit；与 clinical benefit 分开陈述 |
| 临床获益 | clinical benefit | 关键区分：剂量学优势已确立，临床获益尚待前瞻试验证实 |

### 结局与毒性（12 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 急性毒性 | acute toxicity | 常定义为放疗开始后 90 天内；不同试验界限可为 180 天 |
| 晚期毒性 | late toxicity | 亦作 late radiation morbidity；RTOG/EORTC 量表用后者 |
| 泌尿系统毒性 | genitourinary toxicity | 缩写 GU toxicity；勿写 urinary toxicity 替代全部 GU 事件 |
| 胃肠道毒性 | gastrointestinal toxicity | 缩写 GI toxicity；与 GU 常并列报告 |
| 口干 | xerostomia | 正式术语为 xerostomia，dry mouth 仅作通俗解释；客观指标 = salivary gland hypofunction |
| 放射性直肠炎 | radiation proctitis | 亦作 radiation-induced proctitis；以直肠出血为主要表现 |
| 放射性膀胱炎 | radiation cystitis | 常与 radiation proctitis 并列报告 |
| 毒性分级 | toxicity grading | 动词用法 graded per CTCAE 或 scored per RTOG；分级体系须点名版本 |
| CTCAE 分级 | CTCAE grade | 全称 Common Terminology Criteria for Adverse Events；写作 grade 1 至 grade 5 |
| RTOG 分级 | RTOG grading scale | 完整名称 RTOG/EORTC late radiation morbidity scoring schema |
| 3 级及以上毒性 | grade ≥ 3 toxicity | 亦写作 grade 3 or higher；英式文献偶作 G3+ |
| 不良事件 | adverse event | 缩写 AE；严重不良事件 = serious adverse event，缩写 SAE |

### 试验与研究设计（14 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 前瞻性研究 | prospective study | 前瞻性队列 = prospective cohort study |
| 回顾性研究 | retrospective study | 单中心回顾性 = single-center retrospective study |
| 单臂研究 | single-arm study | 完整表述 single-arm prospective study；无对照组 |
| 随机对照试验 | randomized controlled trial | 缩写 RCT；随机化 = randomization |
| 多中心研究 | multicenter study | 英式拼写 multicentre；多中心随机 = multicenter randomized |
| 注册研究 | registry study | 完整表述 prospective observational registry；登记库 = registry |
| 临床试验分期 | trial phase | I 至 III 期 = phase I、phase II、phase III；不写 stage |
| 入组 | enrollment | 美式试验多用 accrual；入组率 = accrual rate |
| 主要终点 | primary endpoint | ClinicalTrials.gov 字段作 Primary Outcome Measure |
| 次要终点 | secondary endpoint | 与 exploratory endpoint 层级不同，勿混 |
| 探索性终点 | exploratory endpoint | 常见于方案 Exploratory Objectives 段落 |
| 真实世界数据 | real-world data | 缩写 RWD；真实世界证据 = real-world evidence，缩写 RWE |
| 可行性研究 | feasibility study | 可行性 = feasibility；可行性终点常含流程耗时 |
| 中位随访 | median follow-up | 随访时间单位统一为 months |

### 证据强度与评价（7 项）

| 中文 | 英文 | 备注 |
|---|---|---|
| 证据等级 | level of evidence | 缩写 LoE；牛津 CEBM 分 1 至 5 级 |
| 证据质量 | quality of evidence | ASTRO 指南表头用 Quality of Evidence，分 High、Moderate、Low |
| 推荐强度 | strength of recommendation | 分 Strong 与 Conditional；勿与证据质量互换 |
| 临床证据 | clinical evidence | 与 dosimetric evidence 相对；oART 领域多为 early clinical evidence |
| 临床效用 | clinical utility | 常与 cost-effectiveness 并列作为待验证项 |
| 成本效益 | cost-effectiveness | 成本效益分析 = cost-effectiveness analysis；勿写 cost-efficiency |
| 共识推荐 | consensus recommendation | 来源如 ESTRO/EORTC Delphi consensus |


## 八、在线 ART 工作流的原始定义

这一节单独列，因为这几个词在厂商材料与文献里被反复使用却很少解释，而它们恰好是中译英最容易翻错的部分。定义取自 AAPM 第 43 届夏季学校教材第 9 章原文。

| 中文 | 英文 | 备注 |
|---|---|---|
| 预测计划 | predicted plan | 把基线计划的原始通量放到当日解剖（新轮廓与新密度）上重算所得；用于判断是否需要自适应，不是治疗计划 |
| 重优化计划 | reoptimized plan | 基于新通量生成的在线自适应计划，由 segment weight optimization 或 full reoptimization 得到；与预测计划的区别是通量是否重新优化 |
| 位置适配 | adapt to position (ATP) | 只修正位置偏移、不改轮廓，本质是虚拟床移（virtual couch shift）；优化目标是复现原剂量分布。AAPM 原文明确 Unity 的床不动，靠移动计划实现 |
| 形状适配 | adapt to shape (ATS) | 更新靶区与 OAR 轮廓后重优化；用于参考影像与当日影像差异具临床意义时 |
| 电影磁共振 | cine MR | 二维快速 MR，用于实时追踪与门控；帧率取决于序列，呼吸门控需更高帧率以降低门控延迟 |
| 门控边界 | gating boundary | 由靶区 ROI 几何外扩或某条等剂量线生成的允许范围；后者即剂量引导追踪 |
| 剂量引导追踪 | dose-guided tracking | 以等剂量线而非几何外扩生成边界，追踪的是剂量覆盖而非解剖位置 |
| 基线漂移 | baseline shift | 靶区平均位置的持续偏移，区别于呼吸这类瞬时运动；检出后需更新等中心、重算剂量并调整追踪边界 |
| 完成计划 | completion plan | 照射中断后剩余的计划或通量，由原自适应计划中未投照的束流与子野构成 |
| 形变 CT | deformed CT | 将 CT 形变配准到主影像上，用于电子密度计算；局部密度可能需手工指派轮廓修正 |

两个易错点：

- **predicted plan 不是「预测的剂量」**，它是一份真实重算出来的计划，只是通量仍取自基线计划。译成 predicted dose 会丢掉「这是一个可评估的计划对象」这层意思。
- **ATP 的 virtual couch shift 是比喻**。原文说得很清楚：床不动，动的是计划。中文若写「虚拟移床」容易被理解成软件模拟了一次床移、床其实也会动；写「以计划平移代替床移」更准。



## 九、同一中文的多种英文写法

这些条目在主表里都保留了两三种写法，因为它们各自对应不同的系统、环节或语域，不是同义替换。选哪个取决于你描述的对象。

| 中文 | 写法 A | 写法 B | 判别依据 |
|---|---|---|---|
| 自适应计划 | adaptive plan（Ethos 缩写 ADP） | adapted plan | 指重优化后的新计划对象时两者都成立；Ethos 界面用 adaptive plan，文献叙述既往计划被「adapt」后常用 adapted plan |
| 自适应计划（动作） | adaptive planning | — | 指流程或功能（如 RaySearch 的 adaptive planning 模块）而非某一份计划，不要与计划名词混用 |
| 自动勾画 | auto-contouring | auto-segmentation | 临床流程语境多用 auto-contouring；算法与评价语境多用 auto-segmentation；两者同义，同页内轮换使用 |
| 智能勾画 | AI-based auto-contouring | AI segmentation | 两家官方用词不同：Elekta 用 AI contour 类表述，Varian 用 AI segmentation。Intelligent Contouring 未在官方英文页核实到，不要自造 capitalized 产品名 |
| 机载影像系统 | on-board imager (OBI) | on-board imaging | OBI 是 Varian 商品名，Elekta 对应系统叫 XVI；写通用描述或跨厂商对比时用 on-board imaging |
| 合成 CT | synthetic CT (sCT) | virtual CT (vCT) | sCT 是上位概念，含 CBCT 来源与 MR 来源；vCT 在 RayStation 中特指由形变计划 CT 与校正 CBCT 混合生成的影像，多数文献混用但严格说不等同 |
| 逐日剂量 | dose of the day (DOTD) | daily dose | DOTD 是自适应语境的固定说法，指当日解剖上的计算剂量；daily dose 也指分次处方剂量，有歧义 |
| 自适应决策 | decision to adapt | adaptation decision | 前者是流程动作，MRIdian 界面表述为 treat-as-is or adapt；后者是名词化表述，用于流程文档与图表标签 |
| 位移矢量场 | deformation vector field (DVF) | displacement vector field | DVF 缩写两者共用；医学影像配准文献以 deformation vector field 为主，力学与光流语境多用 displacement vector field |



## 十、待核与不收录

以下条目查了但没有定论，按「不硬填」处理。原稿遇到这些词时，要么改写句子避开，要么在首次出现处给出定义再自定英文。

| 中文 | 查到的情况 | 处理建议 |
|---|---|---|
| 剂量风险分层 | 文献有 risk stratification（按临床或解剖因素分层）、有 dosimetrically triggered adaptation（剂量判据触发自适应）、有 risk-adaptive treatment（风险自适应治疗），未见 dosimetric risk stratification 这一固定搭配 | 若原稿是自建概念，首次出现处给定义后自定英文，建议 risk stratification based on dosimetric criteria；不要假装它是业界现成术语 |
| 基于分次的自适应 | 文献按 offline 与 online 两分，未见 fraction-based adaptive radiotherapy 作为术语 | 改写为 online ART 或 offline ART，指明是哪一类 |
| 分级决策 | 文献用 adaptation level 或 strategy 描述层级，无 tiered decision-making 的权威出处 | 改写为层级化的决策流程描述，不造名词 |
| 计划排序 | 文献只做 plan selection 或先 scoring 再取最优，plan ranking 不是既有术语 | 若指流程环节，写 plan scoring and selection |
| 疗程中评估 | 可写作 mid-treatment assessment 或 on-treatment evaluation，但均非固定术语 | 按语境写作 mid-treatment review |
| 自动审批 | 未见对应固定英文；在线 ART 的自动环节通常描述为 automated approval 或 auto-approval，但无标准出处 | 描述具体动作，如 plans requiring no manual edit |
| 多模态辅助勾画 | 文献见 multimodality-assisted contouring 与 multi-modality image-based contouring 两种，无统一规范 | 取 multimodality-assisted contouring，同页内保持一致 |
| 独立剂量累积 | 无固定搭配 | 改写为 independent verification of accumulated dose |
| 影像链 QA | AAPM TG-142 用 imaging QA，TG-179 用 IGRT QA，未见 imaging chain QA | 按引用标准选 imaging QA 或 IGRT QA |
| 计划库管理 | 官方只见 plan selection、plan comparison、plan summing，无对应功能名 | 作为动作描述写 plan library management，不作功能名 |
| 一键式工作流 | 官方无统一功能名，Philips 作 one push of the button，Elekta 作 guided workflow | 写 single-click workflow 或直接描述步骤数，不冒用厂商表述 |

