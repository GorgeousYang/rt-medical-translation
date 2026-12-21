# 解剖结构与危及器官：中文 → TG-263 标准名

临床中文名到标准结构名的映射。完整 717 条见 `references/tg263-structures.md`，本文件只收高频项与易错项。

写进 PPT 或 DICOM 结构集时用 TG-263 Primary Name 那一列，不要用通用英文名——通用名只用于正文叙述。

## 一、中枢神经

| 中文 | TG-263 | 通用英文名 | 备注 |
|------|--------|-----------|------|
| 脑 | `Brain` | brain | |
| 脑干 | `Brainstem` | brain stem | 不是 Brain_Stem |
| 小脑 | `Cerebellum` | cerebellum | |
| 脊髓 | `SpinalCord` | spinal cord | 不是 Spinal_Cord |
| 颈段脊髓 | `SpinalCord_Cerv` | cervical spinal cord | |
| 胸段脊髓 | `SpinalCord_Thor` | thoracic spinal cord | |
| 马尾 | `CaudaEquina` | cauda equina | camelCase 特例 |
| 视神经 | `OpticNrv_L` / `OpticNrv_R` | optic nerve | Nrv = nerve |
| 视交叉 | `OpticChiasm` | optic chiasm | camelCase 特例 |
| 垂体 | `Pituitary` | pituitary gland | 不带 Glnd_ 前缀 |
| 下丘脑 | `Hypothalmus` | hypothalamus | 官方拼写少一个 a，照抄 |
| 海马 | `Hippocampus_L` / `Hippocampus_R` | hippocampus | 双侧写 `Hippocampi` |
| 颞叶 | `Lobe_Temporal_L` / `_R` | temporal lobe | |
| 额叶 | `Lobe_Frontal` | frontal lobe | |
| 顶叶 | `Lobe_Parietal` | parietal lobe | |
| 枕叶 | `Lobe_Occipital` | occipital lobe | |
| 脑室系统 | `Sys_Ventricular` | ventricular system | |
| 三叉神经 | `CN_V_L` | trigeminal nerve | 颅神经用罗马数字 |
| 面神经 | `CN_VII_L` | facial nerve | 不写 CN_7_L |

## 二、头颈

| 中文 | TG-263 | 通用英文名 | 备注 |
|------|--------|-----------|------|
| 腮腺 | `Parotid_L` / `Parotid_R` | parotid gland | 腺体中唯一不带 Glnd_ 前缀 |
| 颌下腺 | `Glnd_Submand_L` / `_R` | submandibular gland | Submand 是缩写 |
| 舌下腺 | `Glnd_Subling_L` / `_R` | sublingual gland | |
| 甲状腺 | `Glnd_Thyroid` | thyroid gland | |
| 晶体 | `Lens_L` / `Lens_R` | lens | 不写 Lens_Crystal |
| 眼球 | `Eye_L` / `Eye_R` | eye | |
| 耳蜗 | `Cochlea_L` / `Cochlea_R` | cochlea | |
| 颞下颌关节 | `Joint_TM_L` / `_R` | temporomandibular joint | 不写 TMJ_L |
| 下颌骨 | `Bone_Mandible` | mandible | 必须带 Bone_ |
| 上颌骨 | `Maxilla` / `Maxilla_L` | maxilla | 官方反而不带 Bone_ |
| 喉 | `Larynx` | larynx | |
| 声门 | `Glottis` | glottis | |
| 声带 | `VocalCord_L` / `VocalCord_R` | vocal cord | 不写 Vocal_Fold |
| 下咽 | `Laryngl_Pharynx` | hypopharynx / laryngopharynx | 官方无 Hypopharynx 条目 |
| 鼻咽 | `Nasopharynx` | nasopharynx | |
| 口咽 | `Oropharynx` | oropharynx | |
| 气管 | `Trachea` | trachea | |
| 颈段食管 | `Esophagus_S` | cervical esophagus | |
| 口腔 | `Cavity_Oral` | oral cavity | 不写 OralCavity |
| 舌 | `Tongue` | tongue | |
| 软腭 | `Palate_Soft` | soft palate | |
| 硬腭 | `Hardpalate` | hard palate | 连写 |
| 臂丛 | `BrachialPlex_L` / `_R` | brachial plexus | 连写 |
| 颈总动脉 | `A_Carotid_L` | common carotid artery | A = artery |
| 颈内静脉 | `V_Jugular_Int_L` | internal jugular vein | V = vein |

## 三、胸部

| 中文 | TG-263 | 通用英文名 | 备注 |
|------|--------|-----------|------|
| 全肺 | `Lungs` | lungs (both) | 复数表双侧 |
| 左肺 / 右肺 | `Lung_L` / `Lung_R` | left / right lung | 单侧用单数 Lung |
| 左上叶 | `Lung_LUL` | left upper lobe | LUL / LLL / RUL / RML / RLL |
| 心脏 | `Heart` | heart | |
| 左心室 | `Ventricle_L` | left ventricle | |
| 左前降支 | `A_LAD` | left anterior descending artery | |
| 食管 | `Esophagus` | esophagus | |
| 乳腺 | `Breast_L` / `Breast_R` | breast | 双侧写 `Breasts` |
| 胸壁 | `Chestwall` | chest wall | 连写，不写 Chest_Wall |
| 主动脉 | `A_Aorta` | aorta | |
| 上腔静脉 | `V_Venacava_S` | superior vena cava | 连写 Venacava |
| 纵隔 | `Mediastinum` | mediastinum | |
| 心包 | `Pericardium` | pericardium | |
| 膈 | `Diaphragm` | diaphragm | |
| 隆突 | `Carina` | carina | |

## 四、腹盆

| 中文 | TG-263 | 通用英文名 | 备注 |
|------|--------|-----------|------|
| 肝 | `Liver` | liver | |
| 胃 | `Stomach` | stomach | |
| 十二指肠 | `Duodenum` | duodenum | |
| 小肠 | `Bowel_Small` | small bowel | 不写 SmallBowel |
| 大肠 | `Bowel_Large` | large bowel | |
| 直肠 | `Rectum` | rectum | |
| 肛管 | `Canal_Anal` | anal canal | 词序与英文相反 |
| 膀胱 | `Bladder` | bladder | |
| 前列腺 | `Prostate` | prostate | |
| 精囊 | `SeminalVes` | seminal vesicles | |
| 尿道 | `Urethra` | urethra | |
| 前列腺部尿道 | `Urethra_Prostatc` | prostatic urethra | 官方拼写少一个 i，照抄 |
| 子宫 | `Uterus` | uterus | |
| 宫颈 | `Cervix` | cervix uteri | |
| 阴道 | `Vagina` | vagina | |
| 阴道残端 | `VaginalCuff` | vaginal cuff | 连写 |
| 卵巢 | `Ovary_L` / `Ovary_R` | ovary | 双侧写 `Ovaries` |
| 股骨头 | `Femur_Head_L` / `_R` | femoral head | 不写 FemoralHead_L |
| 肾 | `Kidney_L` / `Kidney_R` | kidney | 双侧写 `Kidneys` |
| 胰腺 | `Pancreas` | pancreas | |
| 胆囊 | `Gallbladder` | gallbladder | |
| 脾 | `Spleen` | spleen | |
| 输尿管 | `Ureter_L` | ureter | 双侧写 `Ureters` |
| 阴茎球 | `PenileBulb` | penile bulb | 连写 |
| 骶骨 | `Sacrum` | sacrum | 不带 Bone_ |
| 降结肠 | `Colon_Decending` | descending colon | 官方拼写少一个 s，照抄 |

## 五、淋巴引流区与血管

| 中文 | TG-263 | 通用英文名 | 备注 |
|------|--------|-----------|------|
| 颈淋巴结 II 区 | `LN_Neck_II_L` | cervical level II | LN = lymph node，侧别在末尾 |
| 颈淋巴结 III 区 | `LN_Neck_III_L` | cervical level III | |
| 颈淋巴结 IV 区 | `LN_Neck_IV_L` | cervical level IV | |
| 颈淋巴结 V 区 | `LN_Neck_V_L` | cervical level V | |
| 颈淋巴结 VII 区 | `LN_Neck_VII_L` | cervical level VII | 上纵隔 |
| 腹主动脉旁淋巴结 | `LN_Paraaortic` | para-aortic lymph nodes | 不设左右分项 |
| 髂总淋巴结 | `LN_Iliac_L` | common iliac lymph nodes | |
| 髂外淋巴结 | `LN_Iliac_Ext_L` | external iliac lymph nodes | |
| 髂内淋巴结 | `LN_Iliac_Int_L` | internal iliac lymph nodes | |
| 闭孔淋巴结 | `LN_Obturator_L` | obturator lymph nodes | |
| 骶前淋巴结 | `LN_Presacral_L` | presacral lymph nodes | |
| 腋窝 I 级淋巴结 | `LN_Ax_L1_L` | axillary level I | |
| 内乳淋巴结 | `LN_IMN_L` | internal mammary lymph nodes | |
| 锁骨上淋巴结 | `LN_Sclav_L` | supraclavicular lymph nodes | |
| 髂总动脉 | `A_Iliac_L` | common iliac artery | |
| 髂外动脉 | `A_Iliac_Ext_L` | external iliac artery | |
| 股动脉 | `A_Femoral_L` | femoral artery | |

## 六、靶区与辅助结构

| 中文 | 命名 | 说明 |
|------|------|------|
| 大体肿瘤体积 | `GTV` | 原发 / 淋巴结加后缀 p / n，如 `GTVp` |
| 临床靶体积 | `CTV` | |
| 内靶体积 | `ITV` | |
| 计划靶体积 | `PTV` | 带剂量写末尾，如 `PTV_6000`（cGy） |
| 计划危及器官体积 | 后缀 `_PRV` | 如 `Brainstem_PRV`；外扩 3 mm 写 `Brainstem_PRV03` |
| 体廓 | `Body` | 官方为 Body，不是全大写 BODY |
| 外轮廓 | `External` | 含体位固定物等体外物品 |
| 标记物 | `Markers` | 金标、基准标记 |
| 补偿物 | `Bolus` | 带厚度写 `Bolus_10mm` |
| 优化结构、回避结构 | 无标准名 | TG-263 未定义，各地惯用 z 前缀或 Avoid，写 PPT 时说明是本机构约定 |

## 七、命名易错点复盘

| 错法 | 正确 | 原因 |
|------|------|------|
| `Spinal_Cord` | `SpinalCord` | 复合词连写，不拆 |
| `Chest_Wall` | `Chestwall` | 连写 |
| `Brachial_Plexus_L` | `BrachialPlex_L` | 连写 |
| `Cochlea_Left` | `Cochlea_L` | 侧别一律单字母 |
| `BODY` | `Body` | 只有首字母大写 |
| `Hypothalamus` | `Hypothalmus` | 官方拼写错误已固化，改了就匹配不上 |
| `Descending_Colon` | `Colon_Decending` | 同上 |
| `Glnd_Parotid_L` | `Parotid_L` | 腮腺是特例 |
| `Level_II_L` | `LN_Neck_II_L` | 淋巴结必须带 LN_ 根 |
