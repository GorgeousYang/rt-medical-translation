# 英文汇报语料与口径统计

本文件是 `speech.md` 的证据底稿：55 条主语料、另附 7 条医学与政策场景参照、逐条链接、可获取状态、统计口径与使用边界。

## 一、语料构成

| 类别 | 条目 | 全文可编码 | 用途 |
|------|------|-----------|------|
| 上市公司业绩说明会 | E01–E39 | 39 | 句长、数字密度、人称、路标的主样本 |
| 央行记者会 | F01–F07 | 7 | 机构汇报与非商业语域对照 |
| 监管顾问委员会 | R01 | 1 | 医疗器械与 AI 的监管汇报 |
| 诺奖讲座记录 | N01–N08 | 2 份手稿，6 份视频/摘要页 | 学术报告结构参照，不计入统计 |
| 合计 | 55 | 47 | — |

另附 7 条医学与政策场景参照（M01–M07），只作写法参照，不参与统计，见第九节。

统计样本 47 份，约 50 万词。业绩说明会覆盖医疗科技（Medtronic、GE HealthCare、Intuitive Surgical、Boston Scientific、Stryker、Abbott、BD、Baxter、Edwards、ResMed、Insulet、DexCom、Hologic、Natera、Illumina、Agilent、Waters、Thermo Fisher、IQVIA）、制药（J&J、Merck、Pfizer、Amgen、Regeneron）、支付与流通（UnitedHealth、Elevance、Cigna、McKesson）、工业与科技（GE、Caterpillar、Apple、Microsoft、Alphabet、IBM、Cisco、Applied Materials、Nvidia、JPMorgan、Yum）。

## 二、统计口径

- 文本：HTML 或 PDF 逐字记录，去除导航、页眉与页码；业绩说明会取 "Full Conference Call Transcript" 起的正文，含问答。
- 分句：按 `.!?` 后接大写字母或数字切分；词数只统计含字母或数字的 token（连字符、百分号、货币符号随 token 计）。
- 句长：剔除 2 词以下的碎片（说话人标签、页码残留）后计算中位数、均值与 P90。
- 数字密度：匹配 `\b\d[\d,.]*%?` 的 token 数 ÷ 总词数 × 100。
- 第一人称复数：we / our / us / we're / we've / we'll ÷ 总词数 × 1000。
- 路标：moving on、turning to、next、first、second、third、finally、in summary、to summarize、going forward、as I mentioned、as we said、let me ÷ 总词数 × 1000。
- 这套口径只能测"表面可数"的特征，测不出论证质量；论证结构另由方法论文献约束。

## 三、统计结果

| 指标 | 业绩说明会（n=39） | 央行记者会（n=7） | 监管顾问会（n=1） | 合计（n=47） |
|------|------------------|------------------|------------------|-------------|
| 句长中位数（词） | 16 | 16 | 18 | 16 |
| 句长均值（词） | 17.5 | 19.0 | 22.7 | 17.8 |
| 句长 P90（词） | 32 | 35 | 46 | 32 |
| 数字（每百词） | 2.2 | 2.5 | 6.3 | 2.3 |
| 第一人称复数（每千词） | 44.0 | 32.1 | 21.7 | 42.0 |
| 第一人称单数（每千词） | 11.3 | 15.2 | 16.3 | 12.0 |
| 路标（每千词） | 8.3 | 3.0 | 2.6 | 7.4 |

读法：这些结果仅描述所列样本。商业问答、监管记录、技术演示的结构和讲述条件不同；频率不能推出目标稿件的正确句长、语速、人称或路标数量。中位数与 P90 也不能推出单句硬上限。

## 四、统计的使用边界

- 可在排练中用词数、句长和路标分布定位值得重听的段落，不据此自动删改。
- 主语与语态由真实施事和话题决定，不从 we 的频率推导动作应归团队。
- 路标由话题切换、回指和听众定位需要决定，不按时间间隔插入。
- 数字按事实和读法表达，单位、币种及比较基准依源稿与任务核对，不以密度控制事实数量。
- 本包未附全套编码文本和统计重算过程；表中数值是历史记录，本次未重新核验。不能把它们作为硬规则或已独立复现的结论。

## 五、业绩说明会（E01–E39）

| 编号 | 语料 | 日期 | 词数 | 句长中位 | 链接 |
|------|------|------|------|---------|------|
| E01 | Hologic (HOLX) Q3 2022 Earnings Call Transcript | 2022-07-27 | 9084 | 16 | [link](https://www.fool.com/earnings/call-transcripts/2022/07/27/hologic-holx-q3-2022-earnings-call-transcript/) |
| E02 | Edwards (EW) Q4 2025 Earnings Call Transcript | 2026-02-10 | 8615 | 13 | [link](https://www.fool.com/earnings/call-transcripts/2026/02/10/edwards-ew-q4-2025-earnings-call-transcript/) |
| E03 | Yum (YUM) Q1 2026 Earnings Transcript | 2026-04-29 | 7785 | 15 | [link](https://www.fool.com/earnings/call-transcripts/2026/04/29/yum-yum-q1-2026-earnings-transcript/) |
| E04 | Alphabet (GOOGL) Q1 2026 Earnings Call Transcript | 2026-04-29 | 8475 | 17 | [link](https://www.fool.com/earnings/call-transcripts/2026/04/29/alphabet-googl-q1-2026-earnings-call-transcript/) |
| E05 | Baxter (BAX) Q1 2026 Earnings Call Transcript | 2026-04-30 | 8673 | 16 | [link](https://www.fool.com/earnings/call-transcripts/2026/04/30/baxter-bax-q1-2026-earnings-call-transcript/) |
| E06 | Cigna Group (CI) Q1 2026 Earnings Call Transcript | 2026-05-01 | 10438 | 18 | [link](https://www.fool.com/earnings/call-transcripts/2026/05/01/cigna-group-ci-q1-2026-earnings-call-transcript/) |
| E07 | McKesson (MCK) Q4 2026 Earnings Transcript | 2026-05-08 | 8673 | 17 | [link](https://www.fool.com/earnings/call-transcripts/2026/05/08/mckesson-mck-q4-2026-earnings-transcript/) |
| E08 | Stryker (SYK) Q2 2026 Earnings Call Transcript | 2026-08-03 | 9625 | 12 | [link](https://www.fool.com/earnings/call-transcripts/2026/08/03/stryker-syk-q2-2026-earnings-call-transcript/) |
| E09 | DexCom (DXCM) Q2 2026 Earnings Call Transcript | 2026-08-03 | 11323 | 14 | [link](https://www.fool.com/earnings/call-transcripts/2026/08/03/dexcom-dxcm-q2-2026-earnings-call-transcript/) |
| E10 | Illumina (ILMN) Q2 2026 Earnings Call Transcript | 2026-08-03 | 7069 | 15 | [link](https://www.fool.com/earnings/call-transcripts/2026/08/03/illumina-ilmn-q2-2026-earnings-call-transcript/) |
| E11 | GE HealthCare (GEHC) Q2 2026 Earnings Call Transcript | 2026-08-03 | 9143 | 15 | [link](https://www.fool.com/earnings/call-transcripts/2026/08/03/ge-healthcare-gehc-q2-2026-earnings-call-transcript/) |
| E12 | Regeneron (REGN) Q2 2026 Earnings Call Transcript | 2026-08-03 | 8773 | 19 | [link](https://www.fool.com/earnings/call-transcripts/2026/08/03/regeneron-regn-q2-2026-earnings-call-transcript/) |
| E13 | Apple (AAPL) Q3 2026 Earnings Call Transcript | 2026-08-07 | 8489 | 15 | [link](https://www.fool.com/earnings/call-transcripts/2026/08/07/apple-aapl-q3-2026-earnings-call-transcript/) |
| E14 | Boston Scientific (BSX) Q2 2026 Earnings Call Transcript | 2026-08-07 | 7943 | 18 | [link](https://www.fool.com/earnings/call-transcripts/2026/08/07/boston-scientific-bsx-q2-2026-earnings-call-transcript/) |
| E15 | Microsoft (MSFT) Q4 2026 Earnings Call Transcript | 2026-08-07 | 9658 | 17 | [link](https://www.fool.com/earnings/call-transcripts/2026/08/07/microsoft-msft-q4-2026-earnings-call-transcript/) |
| E16 | Caterpillar (CAT) Q2 2026 Earnings Call Transcript | 2026-08-11 | 9333 | 17 | [link](https://www.fool.com/earnings/call-transcripts/2026/08/11/caterpillar-cat-q2-2026-earnings-call-transcript/) |
| E17 | Waters (WAT) Q2 2026 Earnings Call Transcript | 2026-08-11 | 9069 | 16 | [link](https://www.fool.com/earnings/call-transcripts/2026/08/11/waters-wat-q2-2026-earnings-call-transcript/) |
| E18 | Merck (MRK) Q2 2026 Earnings Call Transcript | 2026-08-11 | 8446 | 17 | [link](https://www.fool.com/earnings/call-transcripts/2026/08/11/merck-mrk-q2-2026-earnings-call-transcript/) |
| E19 | Pfizer (PFE) Q2 2026 Earnings Call Transcript | 2026-08-11 | 8435 | 16 | [link](https://www.fool.com/earnings/call-transcripts/2026/08/11/pfizer-pfe-q2-2026-earnings-call-transcript/) |
| E20 | Amgen (AMGN) Q2 2026 Earnings Call Transcript | 2026-08-11 | 8591 | 17 | [link](https://www.fool.com/earnings/call-transcripts/2026/08/11/amgen-amgn-q2-2026-earnings-call-transcript/) |
| E21 | Insulet (PODD) Q2 2026 Earnings Call Transcript | 2026-08-12 | 8682 | 17 | [link](https://www.fool.com/earnings/call-transcripts/2026/08/12/insulet-podd-q2-2026-earnings-call-transcript/) |
| E22 | Natera (NTRA) Q2 2026 Earnings Call Transcript | 2026-08-13 | 10815 | 14 | [link](https://www.fool.com/earnings/call-transcripts/2026/08/13/natera-ntra-q2-2026-earnings-call-transcript/) |
| E23 | BD (BDX) Q3 2026 Earnings Call Transcript | 2026-08-13 | 7485 | 16 | [link](https://www.fool.com/earnings/call-transcripts/2026/08/13/bd-bdx-q3-2026-earnings-call-transcript/) |
| E24 | ResMed (RMD) Q4 2026 Earnings Call Transcript | 2026-08-14 | 9964 | 14 | [link](https://www.fool.com/earnings/call-transcripts/2026/08/14/resmed-rmd-q4-2026-earnings-call-transcript/) |
| E25 | Cisco (CSCO) Q4 2026 Earnings Call Transcript | 2026-08-19 | 10292 | 14 | [link](https://www.fool.com/earnings/call-transcripts/2026/08/19/cisco-csco-q4-2026-earnings-call-transcript/) |
| E26 | Applied Materials (AMAT) Q3 2026 Earnings Call Transcript | 2026-08-20 | 9846 | 15 | [link](https://www.fool.com/earnings/call-transcripts/2026/08/20/applied-materials-amat-q3-2026-earnings-call-transcript/) |
| E27 | Agilent (A) Q3 2026 Earnings Call Transcript | 2026-08-31 | 10310 | 16 | [link](https://www.fool.com/earnings/call-transcripts/2026/08/31/agilent-a-q3-2026-earnings-call-transcript/) |
| E28 | Nvidia (NVDA) Q2 2027 Earnings Call Transcript | 2026-08-31 | 8013 | 16 | [link](https://www.fool.com/earnings/call-transcripts/2026/08/31/nvidia-nvda-q2-2027-earnings-call-transcript/) |
| E29 | Medtronic (MDT) Q1 2027 Earnings Call Transcript | 2026-09-08 | 10453 | 14 | [link](https://www.fool.com/earnings/call-transcripts/2026/09/08/medtronic-mdt-q1-2027-earnings-call-transcript/) |
| E30 | UnitedHealth (UNH) Q3 2026 Earnings Call Transcript | 2026-10-13 | 9059 | 15 | [link](https://www.fool.com/earnings/call-transcripts/2026/10/13/unitedhealth-unh-q3-2026-earnings-call-transcript/) |
| E31 | J&J (JNJ) Q3 2026 Earnings Call Transcript | 2026-10-13 | 9708 | 15 | [link](https://www.fool.com/earnings/call-transcripts/2026/10/13/jj-jnj-q3-2026-earnings-call-transcript/) |
| E32 | JPMorgan Chase (JPM) Q3 2026 Earnings Call Transcript | 2026-10-13 | 10170 | 12 | [link](https://www.fool.com/earnings/call-transcripts/2026/10/13/jpmorgan-chase-jpm-q3-2026-earnings-call-transcript/) |
| E33 | GE (GE) Q3 2026 Earnings Call Transcript | 2026-10-20 | 7953 | 17 | [link](https://www.fool.com/earnings/call-transcripts/2026/10/20/ge-ge-q3-2026-earnings-call-transcript/) |
| E34 | IBM (IBM) Q3 2026 Earnings Call Transcript | 2026-10-21 | 8930 | 16 | [link](https://www.fool.com/earnings/call-transcripts/2026/10/21/ibm-ibm-q3-2026-earnings-call-transcript/) |
| E35 | Abbott (ABT) Q3 2026 Earnings Call Transcript | 2026-10-21 | 12189 | 14 | [link](https://www.fool.com/earnings/call-transcripts/2026/10/21/abbott-abt-q3-2026-earnings-call-transcript/) |
| E36 | Intuitive Surgical (ISRG) Q3 2026 Earnings Call Transcript | 2026-10-21 | 8670 | 17 | [link](https://www.fool.com/earnings/call-transcripts/2026/10/21/intuitive-surgical-isrg-q3-2026-earnings-call-transcript/) |
| E37 | Thermo Fisher (TMO) Q3 2026 Earnings Call Transcript | 2026-10-21 | 8489 | 15 | [link](https://www.fool.com/earnings/call-transcripts/2026/10/21/thermo-fisher-tmo-q3-2026-earnings-call-transcript/) |
| E38 | Elevance (ELV) Q3 2026 Earnings Call Transcript | 2026-10-21 | 9157 | 15 | [link](https://www.fool.com/earnings/call-transcripts/2026/10/21/elevance-elv-q3-2026-earnings-call-transcript/) |
| E39 | IQVIA (IQV) Q3 2026 Earnings Call Transcript | 2026-10-27 | 7482 | 11 | [link](https://www.fool.com/earnings/call-transcripts/2026/10/27/iqvia-iqv-q3-2026-earnings-call-transcript/) |

## 六、央行记者会（F01–F07）

均为美联储主席记者会逐字记录，含开场陈述与问答。

| 编号 | 语料 | 词数 | 句长中位 | 链接 |
|------|------|------|---------|------|
| F01 | FOMC Press Conference, 2024-09-18 | 9082 | 15 | [link](https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20240918.pdf) |
| F02 | FOMC Press Conference, 2024-12-18 | 10080 | 16 | [link](https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20241218.pdf) |
| F03 | FOMC Press Conference, 2025-03-19 | 9575 | 16 | [link](https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20250319.pdf) |
| F04 | FOMC Press Conference, 2025-06-18 | 9757 | 16 | [link](https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20250618.pdf) |
| F05 | FOMC Press Conference, 2025-09-17 | 9326 | 15 | [link](https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20250917.pdf) |
| F06 | FOMC Press Conference, 2025-12-10 | 9400 | 14 | [link](https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20251210.pdf) |
| F07 | FOMC Press Conference, 2026-03-18 | 8950 | 17 | [link](https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20260318.pdf) |

## 七、监管顾问委员会（R01）

| 编号 | 语料 | 词数 | 句长中位 | 链接 |
|------|------|------|---------|------|
| R01 | FDA Digital Health Advisory Committee, Day 1: Total Product Lifecycle Considerations for Generative AI-Enabled Devices, 2024-11-20（ACSI 逐字记录） | 75922 | 18 | [meeting page](https://www.fda.gov/advisory-committees/advisory-committee-calendar/november-20-21-2024-digital-health-advisory-committee-meeting-announcement-11202024) |

这份记录的价值不在句法，而在"赞助方陈述—FDA 陈述—委员会提问"的回合结构：每方先用一段话给结论，再逐页给证据，时间被严格切分。写监管类汇报时按这个回合排，不按论文排。

## 八、学术讲座参照（N01–N08）

不计入统计，只用于核对学术报告的开场、致谢位置与结果段组织。

| 编号 | 语料 | 可获取形态 | 链接 |
|------|------|-----------|------|
| N01 | Katalin Karikó, Nobel Lecture 2023, *Developing mRNA for Therapy: My Journey* | 讲稿手稿 | [link](https://www.nobelprize.org/prizes/medicine/2023/kariko/lecture/) |
| N02 | Drew Weissman, Nobel Lecture 2023 | 页面（视频与摘要） | [link](https://www.nobelprize.org/prizes/medicine/2023/weissman/lecture/) |
| N03 | David Julius, Nobel Lecture 2021, *From peppers to peppermints* | 讲稿手稿 | [link](https://www.nobelprize.org/prizes/medicine/2021/julius/lecture/) |
| N04 | Gary Ruvkun, Nobel Lecture 2024, *A vast and ancient hidden world of microRNAs* | 页面（视频与摘要） | [link](https://www.nobelprize.org/prizes/medicine/2024/ruvkun/lecture/) |
| N05 | Geoffrey Hinton, Nobel Lecture 2024 | 页面（视频与摘要） | [link](https://www.nobelprize.org/prizes/physics/2024/hinton/lecture/) |
| N06 | David Baker, Nobel Lecture 2024 | 页面（视频与摘要） | [link](https://www.nobelprize.org/prizes/chemistry/2024/baker/lecture/) |
| N07 | Moungi Bawendi, Nobel Lecture 2023 | 页面（视频与摘要） | [link](https://www.nobelprize.org/prizes/chemistry/2023/bawendi/lecture/) |
| N08 | William Kaelin, Nobel Lecture 2019 | 页面（视频与摘要） | [link](https://www.nobelprize.org/prizes/medicine/2019/kaelin/lecture/) |

## 九、医学与政策场景参照（M01–M07）

下列材料与本 skill 的领域更近：肿瘤与放疗的公共卫生报告、医学会开幕、保险支付机构的例会开场。**不参与第二、三节的统计**，只用于核对两件事——医学场合的开场怎样把议题落到具体事实，机构例会的开场怎样铺陈议程。

| 编号 | 语料 | 形态 | 可取用的写法 | 链接 |
|------|------|------|-------------|------|
| M01 | Margaret Chan, WHO, *Opening statement at the UICC World Cancer Congress*, 2008 | 全文 | 礼仪性致谢起手，随即转向全球癌症负担与公平，不停在客套 | [link](https://www.who.int/news-room/speeches/item/opening-statement-at-the-uicc-world-cancer-congress) |
| M02 | Margaret Chan, WHO, *Address at the 8th Stop Cervical, Breast and Prostate Cancer in Africa conference*, 2014 | 全文 | 用单点事实替代抽象呼吁；放疗可及性写作可直接借这个句式 | [link](https://www.who.int/news-room/speeches/item/who-director-general-addresses-conference-on-cervical-cancer-in-africa) |
| M03 | Tedros Adhanom Ghebreyesus, WHO, *Opening remarks at the event marking one year of the Cervical Cancer Elimination Effort*, 2021 | 全文 | 以个案故事开场，再给可感的尺度，把技术议题转成具身叙事 | [link](https://www.who.int/news-room/speeches/item/who-director-general-s-opening-remarks-at-marking-one-year-of-the-cervical-cancer-elimination-effort---17-november-2021) |
| M04 | Michael E. Chernew, MedPAC, *Chair's Opening Remarks*, April 2025 public meeting | 全文 PDF | 机构例会的开场：会议定位、议程铺陈、主持人交接（未逐字核引） | [link](https://www.medpac.gov/wp-content/uploads/2024/08/April2025_MedPAC_public_meeting_transcript_SEC.pdf) |
| M05 | Michael E. Chernew, MedPAC, *Chair's Remarks*, September 2025 public meeting | 全文 PDF | 现场连线的真实口语样本，可对照"稿面语"与"现场语"的差别（未逐字核引） | [link](https://www.medpac.gov/wp-content/uploads/2025/09/September-2025-public-meeting-transcript-SEC.pdf) |
| M06 | Amol S. Navathe, MedPAC, *Chair's Opening Remarks*, October 2026 public meeting | 全文 PDF | 议程铺陈与交接式过渡（未逐字核引） | [link](https://www.medpac.gov/wp-content/uploads/2026/01/October-2026-public-meeting-transcript.pdf) |
| M07 | Victor Ambros, Nobel Lecture 2024, *The marvelous unfolding story of microRNAs* | 全文 PDF | 口语化开场与"我怎么走到这里"的个人线索（未逐字核引） | [link](https://www.nobelprize.org/uploads/2024/12/ambros-lecture.pdf) |

已逐字核引的三句（其余条目只核到页面与形态，未逐字核引）：

- M01：`First and foremost, let me thank you for this opportunity to address such a distinguished audience.`
- M02：`Fifteen countries did not have even a single radiotherapy machine.`
- M03：`Last month, I had the honour of meeting the family of Henrietta Lacks.`

M02 这一句值得单独记：它没有形容词，没有"形势严峻"，只有一个可数的空缺，缺口因此可感。中文稿里"放疗资源分布不均""基层能力薄弱"这类判断，英文口播优先换成同类的单点事实；没有事实就删，不换形容词。

## 十、方法论文献

以下文献用于约束论证结构与交付形态；语料统计只提供句法与人称的表面分布，不承担结构判断。

| 文献 | 文献讨论的可选思路（不作为本技能的固定规则） |
|------|-------------|
| Bourne PE. [Ten Simple Rules for Making Good Oral Presentations](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.0030077). *PLoS Comput Biol* 2007;3(4):e77. | 以听众为中心；少即是多；只讲有内容的部分；让核心信息可记住；守时；视觉辅助不喧宾夺主；开场与收尾都要设计 |
| Alley M. *The Craft of Scientific Presentations*. 2nd ed. Springer, 2013. 站点：[assertion-evidence.com](https://www.assertion-evidence.com/) | 断言—证据式页面：标题写结论，图作证据；每页一个主张；讲者说论证，幻灯片给证据 |
| Minto B. *The Pyramid Principle*. 3rd ed. Pearson, 2009. | 结论先行，支撑分组，组内同层；30 秒能说清的主张先行于细节 |
| Hall GM (ed). *How to Present at Meetings*. 3rd ed. Wiley-Blackwell, 2012. | 医学会议报告的时长控制、幻灯片数量与问答准备 |
| Young R. *Writing and Presenting in English: The Rosetta Stone of Science*. Elsevier, 2006. | 非母语讲者的英文口播句式、重音与停顿 |
| Schwabish J. *Better Presentations*. Columbia University Press, 2016. | 数据页的呈现顺序：先结论，再图表，再注释；避免装饰性图形 |

## 十一、历史参考链接

以下为历史收集的外部资源，本次未重新核验。原有章节映射已失效，予以删除。它们不构成本技能的执行规则；标题改写、重排、评分或收尾方式均按用户任务与现有内容判断，不自动引入。

- [Gabberflast/academic-pptx-skill](https://github.com/Gabberflast/academic-pptx-skill)
- [guycoful/public-speaking-skill](https://github.com/guycoful/public-speaking-skill)
- [dungnotnull/communication-presentation-coach-agent-skill](https://github.com/dungnotnull/communication-presentation-coach-agent-skill)
- [MichaelRochonnn/mckinsey-bcg-consulting](https://github.com/MichaelRochonnn/mckinsey-bcg-consulting)

## 十二、局限

- 公开可得全文的汇报以业绩说明会为主，学术会议报告多为视频或摘要，无法逐字编码；学术结构部分由方法论文献补足，两者不互相替代。
- 句长与数字密度是表面指标，不能判断论证是否成立。统计只回答"英文汇报通常怎么说"，不回答"这份汇报该说什么"。
- 业绩说明会的问答段由分析师提问驱动，句长偏短；统计把问答计入，因此中位句长略低于纯陈述稿。因此不能由该样本给纯陈述稿设定句长目标。
- 诺奖讲座手稿经过编辑，不是逐字口播；只作结构参照，不用于句法统计。
- 第九节的 7 条医学与政策材料只核到页面可访问与形态（全文 / PDF），其中 3 条逐字核引；它们不进统计，不能用来支撑任何"比例""密度"类说法。

## 十三、线上说明会开场观察（补充，不计入统计）

这部分不计入句长、数字密度或路标统计，只用于说明开场形式随场合变化。政府机构与线上 webinar / webcast 的公开记录中，可见 `Good afternoon, and thank you for joining us today.` 这类先问候再致谢的开场，随后交代讲者身份、会议目的和议程。`Distinguished guests` 多见于大会、典礼或正式欢迎辞；`everyone` 可见于部分线上会议记录。这些都只是观察到的实例，不应被写成固定模板或统计结论；正式技术汇报、学术会议和内部场合的开场应各自按场合与人选决定。

参照：

- [CMS AHEAD Model Overview Webinar](https://www.cms.gov/files/document/ahead-model-overview-webinar-trans.pdf)
- [U.S. Census Bureau CPS Modernization Webinar](https://www.census.gov/content/dam/Census/newsroom/press-kits/2023/20231024-transcript-cps-modernization-webinar.pdf)
- [NHTSA Click It or Ticket Kickoff Event](https://www.nhtsa.gov/speeches-and-presentations/2025-click-it-or-ticket-kickoff)
