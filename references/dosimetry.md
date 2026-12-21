# 放疗剂量学与临床术语

剂量评估、计划优化、治疗实施、特殊技术、质量控制、临床流程。指标写法以 ICRU 83 / ICRU 91、AAPM TG-263 与 TG-218 为准。

## 一、剂量学指标与计划评估

| 中文 | 英文 | 备注 |
|------|------|------|
| 处方剂量 | prescription dose | 常以等剂量线百分比给出 |
| 剂量分布 | dose distribution | |
| 剂量覆盖率 | dose coverage / target coverage | |
| 适形指数 | conformity index (CI) | 主流写法 conformity；conformality index 仅少数学者使用 |
| 均匀性指数 | homogeneity index (HI) | ICRU 83 定义 HI = (D2% − D98%) / D50% |
| 梯度指数 | gradient index (GI) | GI = PIV_half / PIV，ICRU 91 推荐用于 SRS/SRT |
| D95 | D95% | 95% 体积所受最低剂量 |
| D98 | D98% | ICRU 83 的 near-minimum dose |
| D2 | D2% | ICRU 83 的 near-maximum dose |
| D50 | D50% | 即 median dose，ICRU 83 强烈推荐报告 |
| Dmean | Dmean / mean dose | |
| Dmax | Dmax | ICRU 91 建议以 D2% 替代单点最大值报告 |
| V20 | V20Gy | TG-263 规范写法 V20Gy[%]；口语写 V20 可以，正式表格补 Gy |
| V30 | V30Gy | |
| V5 | V5Gy | 低剂量区体积参数 |
| 剂量热点 | hot spot | ICRU 50：PTV 外超过处方剂量的区域 |
| 剂量冷点 | cold spot | 临床用语，非 ICRU 正式定义 |
| 剂量跌落 | dose fall-off | SRS/SBRT 计划质量指标，可用 GI 或 EFOD 量化 |
| 剂量限制 | dose constraint | 与 planning aim 并用 |
| 耐受剂量 | tolerance dose | 源自 Emami、QUANTEC 的 TD5/5 概念 |
| OAR 约束 | OAR constraint | 与 PRV constraint 区分 |
| QUANTEC 约束 | QUANTEC constraints | Quantitative Analyses of Normal Tissue Effects in the Clinic |
| 剂量体积约束 | dose-volume constraint (DVC) | |
| 计划评估 | plan evaluation | |
| 剂量验证 | dose verification | 患者层面的测量验证见第五节 |
| Gamma 分析 | gamma analysis | gamma index (γ)，Low 等 1998 |
| 3%/3mm | 3%/3 mm | TG-218 实际推荐 3%/2 mm |
| 2%/2mm | 2%/2 mm | 多用于 SRS/SBRT |
| 通过率 | passing rate | gamma passing rate (GPR)；TG-218 容差 ≥95%、干预 <90% |
| 独立剂量计算 | independent dose calculation | AAPM TG-219 |
| 二级检查 | secondary check | 不能替代测量型 QA |

## 二、计划与优化

| 中文 | 英文 | 备注 |
|------|------|------|
| 逆向计划 | inverse planning | 由目标反推注量 |
| 正向计划 | forward planning | |
| 优化目标 | optimization objective | 与 planning aim 不同层次 |
| 权重 | weight | objective weight / penalty weight |
| 注量图 | fluence map | 亦称 beamlet intensity map |
| 剂量体积优化 | dose-volume optimization | |
| 多目标优化 | multi-objective optimization | 结果为 Pareto 前沿 |
| 鲁棒优化 | robust optimization | 质子治疗处理不确定性的标准方法 |
| 计划比较 | plan comparison | |
| 计划选择 | plan selection | 自适应流程中的决策环节 |
| 自适应计划 | adaptive plan | 与 ART 配套 |
| 计划库 | plan library | |
| 逐日计划 | plan of the day (POTD) | 按当日解剖从计划库选计划，不是在线重优化 |
| 虚拟 CT | virtual CT (vCT) | 由 CBCT 校正生成并保留 HU，可直接算剂量 |
| 合成 CT | synthetic CT (sCT) | 常由 CBCT 或 MRI 生成 |
| 剂量累积 | dose accumulation | 全疗程实际受照剂量求和 |
| 形变剂量累积 | deformable dose accumulation | 依赖 DIR 将分次剂量映射回参考 CT |
| 代价函数 | cost function | 各目标加权求和 |

## 三、治疗实施

| 中文 | 英文 | 备注 |
|------|------|------|
| 摆位 | patient setup / positioning | |
| 摆位误差 | setup error | 文献主流写法 |
| 摆位不确定度 | setup uncertainty | 含系统性与随机性 |
| 系统误差 | systematic error (Σ) | van Herk 裕度式 M = 2.5Σ + 0.7σ |
| 随机误差 | random error (σ) | |
| 六维床 | six-degree-of-freedom (6-DoF) couch | |
| 千伏级成像 | kilovoltage (kV) imaging | |
| kV/kV 正交 | orthogonal kV/kV pair | |
| 超声引导 | ultrasound (US) guidance | |
| 表面引导 | surface-guided radiotherapy (SGRT) | |
| 呼吸门控 | respiratory gating | 相位或幅度门控 |
| 屏气 | breath-hold | |
| 深吸气屏气 | deep inspiration breath hold (DIBH) | |
| 追踪 | tracking | 束流随靶区移动，与 gating 不同 |
| 射野 | radiation field / treatment field | |
| 机架角 | gantry angle | |
| 准直器角 | collimator angle | |
| 床角 | couch angle | |
| 等中心 | isocenter | 英式拼写 isocentre，不写 iso-center |
| 源皮距 | source-surface distance (SSD) | |
| 源轴距 | source-axis distance (SAD) | 加速器标称 100 cm |
| 楔形板 | wedge | 楔形因子 wedge factor |
| 组织补偿物 | bolus | 直接用 bolus，不译注射用 bolus |
| 补偿器 | compensator | |
| 叶片 | leaf | MLC leaf |
| 动态调强 | dynamic MLC delivery (DMLC) | 亦称 sliding window |
| 静态调强 | step-and-shoot (SMLC) | |
| 共面 | coplanar | |
| 非共面 | non-coplanar | |
| 无均整器 | flattening filter free (FFF) | 高剂量率模式 |
| 剂量率 | dose rate | |
| 数字重建放射影像 | digitally reconstructed radiograph (DRR) | 摆位配准的参考影像 |

## 四、特殊技术

| 中文 | 英文 | 备注 |
|------|------|------|
| 质子治疗 | proton therapy / proton beam therapy (PBT) | |
| 重离子治疗 | heavy-ion radiotherapy | 碳离子作 carbon-ion radiotherapy (CIRT) |
| 布拉格峰 | Bragg peak | |
| 扩展布拉格峰 | spread-out Bragg peak (SOBP) | |
| 被动散射 | passive scattering (PS) | |
| 笔形束扫描 | pencil beam scanning (PBS) | 亦称 spot scanning |
| 鲁棒性 | robustness | |
| 相对生物效应 | relative biological effectiveness (RBE) | 质子临床按固定 RBE = 1.1（ICRU 78） |
| 钴灰当量 | cobalt gray equivalent (CGE) | RBE 加权剂量单位 |
| 近距离治疗 | brachytherapy (BT) | |
| 腔内治疗 | intracavitary brachytherapy | |
| 组织间插植 | interstitial brachytherapy | |
| 表面施源器 | surface applicator | |
| 源驻留 | source dwell | 驻留位置 dwell position，驻留时间 dwell time |
| 驻留位置优化 | dwell position / dwell time optimization | ICRU 89、GEC-ESTRO |
| 后装治疗 | afterloading | 遥控后装 remote afterloading |
| 术中放疗 | intraoperative radiation therapy (IORT) | |
| 全身照射 | total body irradiation (TBI) | |
| 螺旋断层治疗 | helical tomotherapy | Accuray TomoTherapy / Radixact |

## 五、质量控制

| 中文 | 英文 | 备注 |
|------|------|------|
| 机器 QA | machine QA / equipment QA | 与患者特异性 QA 相对 |
| 患者特异性 QA | patient-specific QA (PSQA) | TG-218 |
| 日检 / 月检 / 年检 | daily / monthly / annual QA | TG-142，按频次分级 |
| 剂量仪 | dosimeter | |
| 电离室 | ionization chamber | |
| 胶片剂量学 | film dosimetry | 多用 radiochromic film |
| EPID 剂量学 | EPID dosimetry | EPID = electronic portal imaging device |
| 水箱扫描 | water tank scanning | 采 PDD 与 profile |
| 百分深度剂量 | percentage depth dose (PDD) | 参考点为 dmax |
| 离轴比 | off-axis ratio (OAR) | 与 organ at risk 同缩写 OAR，极易混淆，同页出现时写全 |
| 输出因子 | output factor | TG-71 区分 Sc,p / Sc / Sp |
| 温压修正 | temperature-pressure correction (k_TP) | |
| 容差限值 | tolerance limit (TL) | |
| 干预限值 | action limit (AL) | TG-218：γ < 90% 不得治疗 |
| 绝对剂量校准 | absolute dose calibration | 依 TG-51 水中吸收剂量规程 |
| 端到端测试 | end-to-end test | 影像-计划-照射全链路，用 anthropomorphic phantom |

## 六、临床流程

| 中文 | 英文 | 备注 |
|------|------|------|
| 模拟定位 | simulation / CT simulation | |
| 定位 CT | planning CT (pCT) | 与 vCT、sCT 相对 |
| 标记点 / 金标 | fiducial marker | 亦称 implanted fiducial |
| 体位固定装置 | immobilization device | |
| 热塑膜 | thermoplastic mask | |
| 真空垫 | vacuum cushion | |
| 分次 | fraction | |
| 分次方案 | fractionation schedule | |
| 超分割 | hyperfractionation | |
| 加速分割 | accelerated fractionation | |
| 同步加量 | simultaneous integrated boost (SIB) | 对照序贯加量 sequential boost (SEQB) |
| 剂量绘画 | dose painting | |
| 再程放疗 | re-irradiation | 带连字符；累积剂量需 EQD2 折算 |
| 姑息放疗 | palliative radiotherapy | |
| 根治性放疗 | definitive radiotherapy | 亦称 radical radiotherapy |
| 辅助放疗 | adjuvant radiotherapy | |
| 新辅助 | neoadjuvant | |
| 同步放化疗 | concurrent chemoradiotherapy (CCRT) | |
| 靶区勾画 | target delineation / target contouring | |
| 危及器官勾画 | OAR delineation / OAR contouring | 命名依 TG-263 |
| 计划审核 | plan review | 区别于 chart review（治疗记录审核） |
| 治疗前验证 | pretreatment verification | |
| 首次治疗 | first treatment / first fraction | |
| 在程影像 | in-treatment imaging | 不译 in-course imaging |
| 疗程 | treatment course | |
| 随访 | follow-up | |
| 不良事件评价标准 | Common Terminology Criteria for Adverse Events (CTCAE) | 现行 v5.0；与 RTOG 分级不可互换 |
| 无进展生存 | progression-free survival (PFS) | |
| 局控率 | local control rate (LCR) | |
| 总生存 | overall survival (OS) | |
