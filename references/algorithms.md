# 影像算法与人工智能术语

图像处理、分割、配准、重建生成、评价指标、部署。指标命名以国际通用写法为准（Metrics Reloaded、MONAI、torchmetrics）。

## 一、图像处理基础

| 中文 | 英文 | 备注 |
|------|------|------|
| 灰度 | grayscale | 灰度值用 gray value / voxel intensity，不写 gray scale value |
| 直方图均衡 | histogram equalization (HE) | 局部版 CLAHE |
| 阈值分割 | thresholding | 阈值本身为 threshold；Otsu 为常用自动阈值法 |
| 形态学操作 | morphological operations | 结构元素 structuring element (SE) |
| 腐蚀 | erosion | |
| 膨胀 | dilation | 不译 expansion |
| 开运算 | opening | 先腐蚀后膨胀 |
| 闭运算 | closing | 先膨胀后腐蚀 |
| 连通域 | connected component | 连通域标记 connected-component labeling |
| 边缘检测 | edge detection | |
| 滤波器 | filter | 高斯 / 中值 / 双边 = Gaussian / median / bilateral |
| 插值 | interpolation | 最近邻 / 双线性 / 三线性 = nearest-neighbor / bilinear / trilinear |
| 重采样 | resampling | 配准后的重采样结果称 warped image |
| 下采样 | downsampling | 需配抗锯齿 anti-aliasing |
| 上采样 | upsampling | 解码器常用转置卷积 transposed convolution |
| 归一化 | normalization | 强度归一化 intensity normalization |
| 数据增强 | data augmentation | 不写 data enhancement |
| 图像块 | image patch | 中文可直接保留 patch |
| 滑窗 | sliding window | 与 patch-based 训练不是同一概念 |
| 掩膜 | mask / binary mask | |
| 各向同性体素间距 | isotropic voxel spacing | |

## 二、分割

| 中文 | 英文 | 备注 |
|------|------|------|
| 语义分割 | semantic segmentation | 不区分个体实例 |
| 实例分割 | instance segmentation | 需区分同类个体 |
| 二值分割 | binary segmentation | 前景 / 背景两类 |
| 多标签分割 | multi-label segmentation | 各类独立二值，非互斥 |
| 多类别分割 | multiclass segmentation | 类别互斥，通常配 softmax |
| U-Net 类架构 | U-Net-like architecture / U-Net variants | 不写 U-Net type network |
| 编码器-解码器 | encoder–decoder | |
| 跳跃连接 | skip connection | U-Net 原文用 skip connection |
| 损失函数 | loss function | |
| Dice 损失 | Dice loss | 常与交叉熵联合使用 |
| 交叉熵损失 | cross-entropy loss (CE) | 二值版 BCE |
| Dice 系数 | Dice similarity coefficient (DSC) | 不写 Dice index |
| Jaccard 指数 / 交并比 | Jaccard index / intersection over union (IoU) | 二者同义；DSC = 2·IoU/(1+IoU) |
| Hausdorff 距离 | Hausdorff distance (HD) | 亦称 maximum symmetric surface distance |
| 95% Hausdorff 距离 | 95th-percentile Hausdorff distance (HD95) | 医学分割最常用的边界指标 |
| 平均对称表面距离 | average symmetric surface distance (ASSD) | 双向平均，单位 mm |
| 归一化表面距离 | normalized surface distance (NSD) | 对参考标注不确定性更稳健 |
| 敏感度 | sensitivity | 亦称 recall / true positive rate (TPR) |
| 特异度 | specificity | true negative rate (TNR) |
| 精确率 | precision / positive predictive value (PPV) | |
| 召回率 | recall | 与 sensitivity 同义 |
| F1 分数 | F1 score | 宏 / 微 / 加权 = macro / micro / weighted |
| 混淆矩阵 | confusion matrix | 由 TP / FP / TN / FN 构成 |
| 过分割 / 欠分割 | over-segmentation / under-segmentation | |
| 后处理 | post-processing | 如保留最大连通域 keep largest connected component |

## 三、配准

| 中文 | 英文 | 备注 |
|------|------|------|
| 刚性配准 | rigid registration (RIR) | 保持所有点间距离 |
| 仿射配准 | affine registration | 刚性 + 缩放 / 剪切 / 镜像 |
| 形变配准 | deformable image registration (DIR) | AAPM TG-132 作 deformable registration |
| 形变矢量场 | deformation vector field (DVF) | 每体素一个位移矢量 |
| 形变后图像 | warped image | 配准重采样结果，属派生图像 |
| B 样条 | B-spline | 自由形变 free-form deformation (FFD) |
| 互信息 | mutual information (MI) | 归一化互信息 NMI |
| 相似性测度 | similarity metric | TG-132 作 registration (or similarity) metric |
| 变换矩阵 | transformation matrix | |
| 配准误差 | registration error | 泛称；具体分 TRE / FRE |
| 目标配准误差 | target registration error (TRE) | 临床最相关指标 |
| 基准点配准误差 | fiducial registration error (FRE) | 不能替代 TRE |
| 基准点定位误差 | fiducial localization error (FLE) | 不可直接测量 |
| 多模态配准 | multi-modal registration | 常配互信息 |
| 单模态配准 | mono-modal registration | 常用 SSD / NCC |

## 四、重建与生成

| 中文 | 英文 | 备注 |
|------|------|------|
| 稀疏视角重建 | sparse-view reconstruction | |
| 超分辨率 | super-resolution (SR) | |
| 去噪 | denoising | |
| 伪影校正 | artifact correction | 金属伪影用 reduction 不用 correction |
| 投影域 / 图像域 / 双域 | projection domain / image domain / dual domain | |
| 域迁移 | domain translation | 图像到图像转换，输出为新图像 |
| 域适应 | domain adaptation | 对齐特征分布，通常不生成图像；与域迁移不同 |
| 域偏移 | domain shift | 同 domain gap，跨中心性能下降的根因 |
| CycleGAN | CycleGAN | 非配对转换，靠 cycle consistency loss |
| 生成对抗网络 | generative adversarial network (GAN) | 生成器 generator / 判别器 discriminator |
| 扩散模型 | diffusion model | 去噪扩散概率模型 DDPM |
| 合成 CT | synthetic CT (sCT) | |
| 伪 CT | pseudo-CT | MR-only 场景；缩写作 pCT 易与 planning CT 冲突 |
| 虚拟 CT | virtual CT (vCT) | 基于 DIR 生成的 sCT 变体；与放疗流程里的 vCT 需按语境区分 |
| HU 映射 | HU mapping | 亦作 HU conversion |
| 平均绝对误差 | mean absolute error (MAE) | sCT 评价常以 HU 为单位报告 |
| 结构相似性 | structural similarity index measure (SSIM) | |
| 峰值信噪比 | peak signal-to-noise ratio (PSNR) | 单位 dB |

## 五、检测、分类与训练

| 中文 | 英文 | 备注 |
|------|------|------|
| 目标检测 | object detection | 输出框 / 位置 |
| 图像分类 | image classification | 图级标签 |
| 迁移学习 | transfer learning | |
| 预训练 | pretraining | 预训练模型 pretrained model |
| 微调 | fine-tuning | |
| 推理 | inference | 不写 reasoning |
| 训练集 / 验证集 / 测试集 | training / validation / test set | 验证集用于调参，不作最终报告 |
| 数据标注 | annotation | 标注者 annotator / rater |
| 参考标准 | ground truth (GT) | 中文"金标准" |
| 交叉验证 | cross-validation | k 折 k-fold |
| 泛化能力 | generalization | 跨中心泛化 cross-site generalization |
| 过拟合 | overfitting | |
| 类别不平衡 | class imbalance | |
| 假阳性 / 假阴性 | false positive (FP) / false negative (FN) | |
| 平均精度均值 | mean average precision (mAP) | 需注明 IoU 阈值 |

## 六、工程与部署

| 中文 | 英文 | 备注 |
|------|------|------|
| 推理延迟 | inference latency | 需注明硬件、批大小、精度 |
| 吞吐量 | throughput | 不与 latency 混用 |
| GPU 显存 | GPU memory | 正式写作 GPU memory footprint |
| 模型压缩 | model compression | 含剪枝 / 量化 / 蒸馏 / 低秩分解 |
| 量化 | quantization | 训练后量化 PTQ；量化感知训练 QAT |
| 剪枝 | pruning | 结构化 / 非结构化 pruning |
| 知识蒸馏 | knowledge distillation | 教师-学生 teacher–student |
| 端侧部署 | on-device deployment | 亦称 edge deployment |
| 联邦学习 | federated learning | 数据不出院，只交换模型参数 |
| 可解释性 | interpretability | 事后解释用 explainability / post-hoc explanation |
| 注意力机制 | attention mechanism | |
| 参数量 | number of parameters | 常以 M（百万）计 |
| 计算量 | computational cost (FLOPs) | 与参数量不是一回事 |
| 混合精度 | mixed precision | FP16 / BF16 |
