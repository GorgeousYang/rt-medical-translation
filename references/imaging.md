# 医学影像术语

模态、扫描参数、影像质量、伪影、后处理。译法以 DICOM 标准属性名与厂商英文技术页为准。

## 一、影像模态

| 中文 | 英文 | 备注 |
|------|------|------|
| 计算机断层扫描 | computed tomography (CT) | DICOM 模态词 CT |
| 平扫 | non-contrast CT | 不译 plain scan；ACR 用 noncontrast |
| 增强扫描 | contrast-enhanced CT (CECT) | 单写 enhanced 不成立，必须带 contrast- |
| 螺旋 CT | helical CT / spiral CT | AAPM 用 helical，厂商界面多用 spiral |
| 锥形束 CT | cone-beam computed tomography (CBCT) | 放疗影像引导的标准写法 |
| 能谱 CT | spectral CT | 与 dual-energy CT 常作同义用 |
| 双能 CT | dual-energy CT (DECT) | |
| 双源 CT | dual-source CT (DSCT) | 双能 CT 的一种硬件实现 |
| 磁共振成像 | magnetic resonance imaging (MRI) | 不写 nuclear magnetic resonance imaging |
| T1 加权成像 | T1-weighted imaging (T1WI) | weighted 不可省 |
| T2 加权成像 | T2-weighted imaging (T2WI) | |
| 弥散加权成像 | diffusion-weighted imaging (DWI) | |
| 表观弥散系数图 | apparent diffusion coefficient (ADC) map | ADC 是计算图，不是序列名 |
| 压脂序列 | fat-suppressed sequence | STIR 与 FLAIR 均属反转恢复类 |
| 动态增强 | dynamic contrast-enhanced (DCE) | 完整写法 DCE-MRI |
| PET/CT | PET/CT | 全称 positron emission tomography/computed tomography |
| PET/MR | PET/MRI | |
| SPECT | single-photon emission computed tomography (SPECT) | |
| 超声 | ultrasonography (US) | DICOM 模态词 US |
| 数字 X 线摄影 | digital radiography (DR) | DICOM 模态词 DX |
| 计算机 X 线摄影 | computed radiography (CR) | 光激励荧光板，与 DR 平板探测器不同 |
| 透视 | fluoroscopy | DICOM 模态词 RF |
| 乳腺 X 线摄影 | mammography (MG) | 中文"钼靶"不译 molybdenum target |
| 数字减影血管造影 | digital subtraction angiography (DSA) | |
| 四维 CT | four-dimensional CT (4D-CT) | 亦称 respiration-correlated CT |
| CT 模拟定位 | CT simulation (CT-sim) | 放疗专用定位扫描，区别于诊断 CT |
| MR 模拟定位 | MR simulation (MR-SIM) | |

## 二、扫描参数与影像质量

| 中文 | 英文 | 备注 |
|------|------|------|
| 窗技术 | windowing | |
| 窗宽 | window width (WW) | DICOM (0028,1051) |
| 窗位 | window level (WL) | DICOM 正式名为 Window Center (0028,1050) |
| 管电压 | kilovoltage peak (kVp) | |
| 管电流 | tube current (mA) | 与 mAs 区分：mA 是电流，mAs 是电流×时间 |
| 毫安秒 | milliampere-second (mAs) | 不是"毫安每秒" |
| 层厚 | slice thickness | DICOM (0018,0050) |
| 层间距 | spacing between slices | DICOM (0018,0088)，层面中心到中心；层面间空隙另用 slice gap |
| 螺距 | pitch | 无单位量，每旋转进床距离 ÷ 总准直宽度 |
| 重建核 | convolution kernel | DICOM (0018,1210) |
| 视野 | field of view (FOV) | |
| 显示野 | display field of view (DFOV) | 重建显示范围 |
| 扫描野 | scan field of view (SFOV) | 采集范围，与 DFOV 不同 |
| 矩阵 | image matrix | 即 DICOM Rows × Columns |
| 像素 | pixel | 二维单元 |
| 体素 | voxel | 三维单元，尺寸 = 像素尺寸 × 层厚 |
| 空间分辨率 | spatial resolution | 亦称 high-contrast resolution |
| 密度分辨率 | contrast resolution | 亦称 low-contrast resolution |
| 时间分辨率 | temporal resolution | |
| 信噪比 | signal-to-noise ratio (SNR) | |
| 对比噪声比 | contrast-to-noise ratio (CNR) | CNR = (HU₁ − HU₂) / SD |
| 均匀性 | uniformity | 水模中心与周边 ROI 的 CT 值差 |
| CT 值 | CT number | 单位 Hounsfield unit (HU)；HU 是单位，CT number 是量 |
| 线性 | linearity | CT 值与线性衰减系数成正比的程度 |
| 图像噪声 | image noise | 均匀 ROI 内像素值的标准差 |
| 对比度 | contrast | 易错：contrast 单用是"对比度"，不是"对比剂" |
| 滤波反投影 | filtered back projection (FBP) | |
| 迭代重建 | iterative reconstruction (IR) | 不写 iteration reconstruction |
| 基于模型的迭代重建 | model-based iterative reconstruction (MBIR) | |

### 对比剂与造影剂（ESUR 指南第 10 版官方区分）

这两个词在中文里常混用，但英文有明确分工，照下面用：

| 中文 | 英文 | 定义 |
|------|------|------|
| 对比剂 | contrast agent | 通称。任何改变影像对比的物质，覆盖 X 线、MR、超声三类 |
| 造影剂 | contrast medium | 仅限 X 线对比剂（碘剂、钡剂、空气、二氧化碳） |

依据为 ESUR《Guidelines on Contrast Agents》第 10 版术语节原文：contrast agent 是泛指三类模态的通称，contrast medium 应保留给改变 X 线束透射的物质。写 X 线场景（CT 增强）用 contrast medium 更准，写 MR 或跨模态泛指用 contrast agent。

| 其他相关 | 英文 | 备注 |
|---|---|---|
| 注射速率 | injection rate / flow rate | 单位 mL/s |
| 扫描延迟 | scan delay | |
| 团注 | bolus injection | 与滴注 infusion 区分 |
| 团注跟踪 | bolus tracking | 阈值触发法 |
| 盐水冲管 | saline flush | |

## 三、伪影

| 中文 | 英文 | 备注 |
|------|------|------|
| 伪影 | artifact | 英式拼写 artefact，同一文档内统一 |
| 金属伪影 | metal artifact | |
| 金属伪影校正 | metal artifact reduction (MAR) | 校正是 reduction，不是 removal |
| 线束硬化 | beam hardening | 不写 beam sclerosis |
| 线束硬化校正 | beam hardening correction (BHC) | |
| 杯状伪影 | cupping artifact | 线束硬化的典型表现 |
| 运动伪影 | motion artifact | |
| 截断伪影 | truncation artifact | 体部超出重建 FOV 被截断 |
| 环状伪影 | ring artifact | 多因探测器通道失灵或校准不良 |
| 条纹伪影 | streak artifact | 常与金属、光子饥饿并存 |
| 光子饥饿 | photon starvation | 高衰减体素致探测器光子数不足 |
| 散射 | scatter | 校正作 scatter correction |
| 部分容积效应 | partial volume averaging | Radiopaedia 用 averaging，不写 effect |

## 四、后处理与配准

| 中文 | 英文 | 备注 |
|------|------|------|
| 多平面重建 | multiplanar reconstruction (MPR) | DICOM 正式名 Multi-Planar Reformatting |
| 曲面重建 | curved planar reformation (CPR) | |
| 最大密度投影 | maximum intensity projection (MIP) | |
| 最小密度投影 | minimum intensity projection (MinIP) | 注意大小写 |
| 容积重建 | volume rendering (VR) | 不写 volume reconstruction |
| 表面遮盖显示 | shaded surface display (SSD) | DICOM 现称 Surface Shading |
| 图像融合 | image fusion | 融合是配准后的叠加显示，不等于配准本身 |
| 图像配准 | image registration | |
| 刚性配准 | rigid registration | 6 自由度，平移 + 旋转 |
| 形变配准 | deformable image registration (DIR) | 不写 deformable fusion |
| 感兴趣区 | region of interest (ROI) | 三维情形亦称 volume of interest (VOI) |
