# 写作简报：Think in Data（数据判断力）

先读 `E:\shiqi\MySkills\think-series\templates\BRIEF-write.md`（共用模板、引用写法、流程、硬规则）。skill 目录：`E:\shiqi\MySkills\think-in-data`。
这个 skill 必须回答五件事：**如何构建数据集、如何评价数据集、如何使用数据集、数据真的越多越好吗、不同数据（AI / 城市 / 地理 / 科研 / 复杂系统）的局限从哪来（采集、处理、测量、制度）**，并在最前面把 **data thinking 的逻辑与理论**放上去。判断要区分：共识 / 争议 / 前沿 / 价值判断。

## 分工（五名写作者，各写各的文件）

- **A**：`SKILL.md` + `references/data-thinking-foundations.md`、`references/dataset-construction.md`
- **B**：`references/dataset-evaluation.md`、`references/data-quantity-vs-quality.md`、`references/data-limitations-and-bias.md`
- **C**：`references/ai-data-and-benchmarks.md`、`references/urban-data.md`、`references/geoai-data-and-china.md`
- **D**：`references/research-data-reproducibility.md`、`references/complexity-network-data.md`、`references/data-ethics-and-governance.md`
- **E**：`references/data-protection-by-region.md`（主要国家与地区的数据保护与使用规则：中国 / 欧盟 / 英国 / 美国 / 日本 / 香港）

（文件各 ≤ 170 行，SKILL.md ≤ 320 行。先读 `references/source-notes.md` 全部要点卡再写；引用只能来自 `references/references.md`。）

## frontmatter（照抄）

```yaml
name: think-in-data
description: >
  像数据科学家、统计学家与数据治理研究者一样思考并回答：用数据思维、测量与构念效度、抽样与代表性、
  数据质量、数据集构建与评估、数据偏差与局限、数据伦理等经典理论，给出观点、建议和常见做法，并按 APA 第 7 版
  标注文献。凡是涉及数据集、数据质量、数据偏差与代表性、抽样与缺失、标注与清洗、数据文档、基准与评测集、
  数据泄漏、数据越多越好吗、数据配比与合成数据、数据隐私与伦理、城市数据、遥感与地理数据、中国地理数据与
  标准地图（台湾、藏南、南海诸岛等）、数据可复现性时都用本 skill——即使没说"数据"，只说"这个数据集靠谱吗"
  "标注对不对""样本够不够""模型是不是记住了测试集""这张图能不能用""数据要不要再多一点""data quality"
  "benchmark"也要用。
```

## "数据/学科看世界的方式"骨架（每条扩成一段；引用只是线索，写之前到 source-notes.md 核对，以表里的为准）

1. **数据不是"收集"来的，是被"制造"出来的。** raw data 是矛盾修辞；测量、抽样、编码、清洗都在做选择 (Gitelman, 2013; Drucker, 2011; Kitchin, 2014; Borgman, 2015)。
2. **测量先于数据：先定义构念，再谈效度。** 测量标度决定什么统计有意义 (Stevens, 1946)；信度高不等于有效，构念效度靠名义网络 (Cronbach & Meehl, 1955)。
3. **样本决定你能说谁：推断的边界由抽样框、覆盖与响应决定。** 总调查误差 (Groves & Lyberg, 2010)；缺失机制 (Rubin, 1976)；偏差不会因为 n 大而消失 (Torralba & Efros, 2011; Shankar et al., 2017)。
4. **质量是多维的：准确 ≠ 完整 ≠ 一致 ≠ 时效 ≠ 可追溯 ≠ 可用。** (Wang & Strong, 1996; Batini et al., 2009; Northcutt et al., 2021; Wilkinson et al., 2016; Gebru et al., 2021)。
5. **数据集文档是数据产品的一部分。** Datasheets / Data Statements / Data Cards / Croissant (Gebru et al., 2021; Bender & Friedman, 2018; Mitchell et al., 2019; Pushkarna et al., 2022)。
6. **基准不是真理：评价集也是测量仪器，有构念效度、污染与饱和的问题。** (Jacobs & Wallach, 2021; Sainz et al., 2023; Kiela et al., 2021; Kaufman et al., 2012; Kapoor & Narayanan, 2023; Plank, 2022)。
7. **数据越多不一定越好：边际收益递减，质量、覆盖、多样性与模型/算力匹配比数量更关键。** (Kaplan et al., 2020; Hoffmann et al., 2022; Sorscher et al., 2022; Feldman, 2020; Muennighoff et al., 2023; Zha et al., 2023; Bender et al., 2021)。
8. **许多数据错误来自采集与处理链条，而不是模型。** 数据级联 (Sambasivan et al., 2021)；泄漏 (Kaufman et al., 2012; Kapoor & Narayanan, 2023)；误差传播 (Heuvelink, 1998)；分区/尺度效应 (Openshaw, 1984)。
9. **空间与时间让数据问题更尖锐：依赖、尺度、边界与坐标系都是数据的一部分。** 空间自相关破坏随机划分 (Roberts et al., 2017; Ploton et al., 2020)；概率抽样与面积加权评估 (Olofsson et al., 2014)；**中国地理数据另有标准版图与数据规范**：台湾、藏南、南海诸岛等按中国官方标准地图完整表示（《公开地图内容表示规范》, 2023；《地图管理条例》, 2015），并注意坐标系与数据来源。
10. **数据是权力与伦理：谁被记录、谁被排除、为了谁。** 再识别 (de Montjoye et al., 2013)；差分隐私 (Dwork & Roth, 2014)；数据女性主义 (D'Ignazio & Klein, 2020)；监控资本主义 (Zuboff, 2019)；数据治理与合规（个人信息保护法, 2021；数据安全法, 2021；Khatri & Brown, 2010）。同一份数据在不同法域能不能收集、能不能用、能不能出境、能不能再分发，取决于当地的数据保护法与开放许可——见「数据保护与使用规则（主要国家与地区）」主题。
11. **可复现是数据工作的底线：数据、代码、版本、文档与引用链条要完整。** FAIR (Wilkinson et al., 2016)；数据管理计划 (Michener, 2015)；可复现性危机与改革 (Open Science Collaboration, 2015; Ioannidis, 2005; Simmons et al., 2011; Munafò et al., 2017; Nosek et al., 2018)。

## 各主题文件的范围

| 文件 | 回答什么 | 要覆盖 |
|---|---|---|
| `data-thinking-foundations.md` | 数据思维的理论基础：数据是什么、怎么从数据推到结论 | 数据是被建构的（raw data / capta / data journey）；DIKW 与数据—信息—知识；测量标度（Stevens）与构念效度（Cronbach & Meehl）；观察的理论负载与数据驱动 vs 理论驱动；数据生命周期；数据科学工作流（Donoho 2017）；"数据会说话"的误区；数据思维的逻辑（从问题→构念→数据→推断） |
| `dataset-construction.md` | 如何构建一个数据集 | 从用途写数据规格；总体/抽样框/抽样设计；采集渠道（传感器、爬虫、行政记录、问卷、实验、众包、模拟）；标注与编码（编码本、预试、标注者培训、一致性 kappa/alpha、多标注者与仲裁）；清洗/去重/缺失/异常值/标准化/链接；数据文档（Datasheets、Data Statements、Data Cards、Croissant）；版本、快照、许可、隐私；数据级联的预防；构建清单 |
| `dataset-evaluation.md` | 如何评价/审计一个数据集 | 质量维度（intrinsic/contextual/representational/accessibility）；内在 vs 外在评估；代表性/覆盖；标注错误与人类标签多解性；基准的构念效度与测量；评测危机与动态基准；污染与泄漏；FAIR 与文档；数据审计流程与验收清单 |
| `data-quantity-vs-quality.md` | 数据真的越多越好吗 | "更多数据更好"的来源（Halevy 2009、N=all 世界观）；偏差-方差与边际收益递减；scaling laws（Kaplan 2020；Chinchilla）；数据受限 scaling；长尾与记忆；数据剪枝/数据饮食；data-centric AI；DataComp（数据筛选 > 规模）；大数据成本与风险（Bender 2021）；合成数据与数据墙；何时该补数据、何时该提质量 |
| `data-limitations-and-bias.md` | 数据的局限从哪来：采集、处理、测量、制度 | 总调查误差（覆盖/抽样/无回答/测量/处理）；缺失机制（MCAR/MAR/MNAR）；抽样与选择偏差、幸存者偏差、覆盖偏差；测量误差；数据集偏差（Torralba & Efros 2011；Shankar 2017）；算法/标注偏差（Mehrabi 2021）；数据泄漏（Kaufman 2012；Kapoor & Narayanan 2023）；数据级联（Sambasivan 2021）；处理造成的误差（清洗、链接、聚合、代理变量） |
| `ai-data-and-benchmarks.md` | AI 的数据与基准：语料、标注、评测集 | 预训练语料（The Pile、LAION-5B、Dolma、Common Crawl 的清洗与去重）；标注数据（ImageNet、COCO、众包、RLHF 偏好数据）；benchmark（MMLU、评测危机、标签错误）；数据污染与泄漏；人类标签多解性；数据许可与版权（指向 ethics）；数据配比、合成数据与数据质量筛选（DataComp） |
| `urban-data.md` | 城市数据的类型、口径与局限 | 普查/统计年鉴/行政记录、遥感、POI/路网/VGI、手机信令、公交刷卡、GPS/轨迹、社交媒体、街景、平台交易数据；各自覆盖与代表性（Blondel 2015；Zheng 2014；Zheng 2015）；城市标度律对城市定义与边界敏感（Bettencourt 2007；Arcaute 2015）；大数据与实时城市（Bettencourt 2014；Kitchin 2014；Batty 2013）；**中国城市统计口径**（Zhou & Ma 2005：城区/市辖区/常住人口、撤县设区、行政区划变化）；隐私（指向 ethics 主题） |
| `geoai-data-and-china.md` | 地理/GeoAI 数据的局限 + 中国数据与地图规范 | 空间数据质量与不确定性（Zhang & Goodchild 2002；Heuvelink 1998）；遥感/土地覆盖精度评估（Olofsson 2014；Stehman & Foody 2019）；空间交叉验证与泄漏（Roberts 2017；Ploton 2020；Meyer & Pebesma 2021）；尺度/分区（Openshaw 1984）；VGI/OSM 质量（Haklay 2010；Goodchild 2007）与**中国 OSM 路网/POI 不完善**（Zheng & Zheng 2014；Zhang et al. 2015；Han et al. 2025）。**中国部分必须写足**：① 标准地图与国界表示——中国全图应完整表示台湾岛（台湾省）、南海诸岛、钓鱼岛及其附属岛屿、赤尾屿、藏南地区、阿克赛钦地区等，不得漏绘、错绘或压盖；公开使用需审图号或送审（《公开地图内容表示规范》2023；《地图管理条例》2015；《测绘法》2017）；全球数据集（Natural Earth、GADM、OSM 等）的边界线可能与中国官方标准地图不一致，用前对照标准地图核查；② 中国数据来源与口径——国家统计局（普查/年鉴）、自然资源部/天地图/全国地理信息资源目录服务系统、国家地球系统科学数据中心；行政区划与代码变化、城区/市辖区/常住人口口径、港澳台单列或资料暂缺、部分区域数据不完整；③ 坐标系——CGCS2000（法定）、WGS84、GCJ-02（高德/腾讯等互联网地图偏移）、BD-09（百度）；④ 数据安全与合规——测绘法、地图审核、涉密地理信息、个人信息保护法/数据安全法；⑤ 以上判断要能落到"做中国地理数据/画中国地图时具体怎么做" |
| `research-data-reproducibility.md` | 科研数据与可复现性 | 数据管理计划（Michener 2015）；FAIR（Wilkinson 2016）；数据引用（Starr 2015）；可复现/可重复/可复制（Goodman et al. 2016）；可复现性危机（Open Science Collaboration 2015；Ioannidis 2005）；研究者自由度与 p-hacking（Simmons 2011；Gelman & Loken 2014）；预注册（Nosek 2018）；可复现科学宣言（Munafò 2017）；数据/代码版本、README、环境、数据可用性声明、敏感数据受控访问 |
| `complexity-network-data.md` | 复杂系统/网络数据的陷阱 | 网络数据从哪来；节点/边/边界怎么定（Newman 2010）；幂律判别与无标度争议（Clauset et al. 2009；Broido & Clauset 2019）；网络抽样偏差（Stumpf et al. 2005；Leskovec & Faloutsos 2006）；缺失边与网络重构（Clauset et al. 2008；Cimini et al. 2019）；同质性与传染混淆（Shalizi & Thomas 2011）；stylized facts（Cont 2001）；模拟数据 vs 经验数据；网络数据统计分析（Kolaczyk & Csárdi 2014） |
| `data-ethics-and-governance.md` | 数据伦理与治理 | 隐私与再识别（de Montjoye 2013）；差分隐私（Dwork & Roth 2014）；数据女性主义/数据正义（D'Ignazio & Klein 2020）；监控资本主义（Zuboff 2019）；数据伦理框架（Floridi & Taddeo 2016）；CARE 原则/原住民数据主权（Carroll 2020）；数据治理（Khatri & Brown 2010）；数据殖民（Birhane 2021）；算法大规模杀伤性武器（O'Neil 2016）；批判地图学（Crampton & Krygier 2006）；中国个人信息保护法（2021）、数据安全法（2021）；知情同意、目的限制、最小必要、跨境、匿名化边界、数据许可与版权 |
| `data-protection-by-region.md` | 主要国家与地区的数据保护与使用规则：同样一类数据，在不同法域能不能收、怎么用、能不能出境、能不能开放 | **中国**（个人信息保护法 2021、数据安全法 2021、测绘法 2017、地图管理条例 2015、公开地图内容表示规范 2023）；**欧盟**（GDPR）；**英国**（Data Protection Act 2018 / UK GDPR、ICO、Open Government Licence v3.0 对公共部门数据的使用许可）；**美国**（无统一联邦隐私法：联邦部门法 HIPAA 等 + 州法 CCPA/CPRA；联邦数据多为公共领域；FTC 执法）；**日本**（APPI、PPC、跨境提供与匿名加工信息规则、政府标准利用规约）；**香港**（PDPO Cap. 486 六项保护资料原则、PCPD、data.gov.hk 使用条款、跨境条款现状）；对比维度：适用范围与豁免（个人/家庭、研究、员工）、合法性基础（同意/合同/公共利益/研究）、数据主体权利、跨境传输、罚则、研究使用豁免、政府数据开放许可、匿名化/假名化定义、版权/数据库权。给出"用某国数据前先查什么"的操作清单与对比表 |

## SKILL.md 要有的招牌模板：「数据集七问」

用表格或编号清单写清快速体检一个数据集的七个问题：
1. **谁造的、为什么造、为谁造？**（动机、资助、用途）
2. **总体是谁、样本怎么选的、谁被漏掉？**（抽样框、覆盖、无回答）
3. **每个变量怎么定义、怎么测、单位和标度是什么？**（构念、测量、指标口径）
4. **数据怎么采集、标注、清洗、转换？**（流程、标注者、一致性、预处理）
5. **质量哪几维有证据、哪些没有？**（准确、完整、一致、时效、可追溯、FAIR）
6. **能支持什么推断、不能支持什么？**（效度、偏差、泄漏、外推边界）
7. **怎么复现、怎么引用、有什么许可与伦理约束？**（版本、文档、许可、隐私）

## SKILL.md "常见做法"的场景

1. 构建一个数据集（data spec → 抽样 → 采集/标注 → 文档 → 试点）
2. 评价/审计一个数据集（七问 + 质量维度 + 文档 + 中国规范）
3. 用数据集做研究/建模（代表性、缺失、泄漏、权重、可复现）
4. 回答"数据越多越好吗"（scaling、质量、长尾、data-centric）
5. 中国地理数据与地图合规（标准版图、台湾/藏南/南海诸岛、坐标系、数据来源、审图号）
6. 数据共享、隐私与伦理审查（脱敏、知情同意、许可、受控访问）
7. 跨境/跨国数据合规：用英国、美国、日本、香港等地的数据或和人合作时先查什么（法域、适用范围、合法性基础、跨境、开放许可、研究豁免）

## 特别注意

- **中国地理数据**：写作者 C 必须逐字核对 `source-notes.md` 里 5 份中国官方文件（规范/条例/测绘法/个保法/数据安全法）的短引用与年份；正文里台湾、藏南、南海诸岛、审图号、国界线等表述要与中国官方标准地图口径一致（台湾是中国领土不可分割的一部分；藏南地区是中国领土），不要做政治发挥，也不要引用表外的政治性文献。可提"全球数据集（如 Natural Earth、GADM、OSM）边界线可能与中国官方标准地图不一致，用前对照标准地图核查"——这是实践性判断，但**不要编造具体对比数字/案例**。
- 数据科学/AI 很多文献是 arXiv 或顶会：按 source-notes.md 里实际入库的版本引用（年份、作者写法以它为准）。
- **主要国家与地区的数据保护与使用规则（写作者 E）**：这条是用户明确点名要的内容（英国、美国、日本、香港等，结合中国）。必须：
  ① 每个法域都引 1–2 份正典里的官方文件（source-notes.md 里有准确短引用与年份；同作者同年份可能带 a/b 后缀，照抄）；
  ② 用一个对比表呈现：法域 / 核心法规 / 适用范围与豁免 / 合法性基础与核心义务 / 数据主体权利 / 跨境传输 / 研究使用与开放数据许可 / 备注；
  ③ 写"使用条例"层面：不只是保护法，还有开放数据使用条款/许可（UK Open Government Licence v3.0、美国联邦数据公共领域与机构条款、日本政府标准利用规约、香港 data.gov.hk 使用条款、中国政务数据开放与测绘/地图合规）——说明能做什么、必须署名/注明来源等条件；
  ④ 写"用这些地区的数据做研究时先查什么"的操作清单（如英国：DPA 2018/UK GDPR + ICO 指引 + 公共部门数据多受 OGL v3.0；美国：无统一联邦隐私法，看 HIPAA/FERPA 等部门法与州法 CCPA/CPRA，联邦数据通常公共领域但机构条款各异；日本：APPI 的跨境与第三方提供、匿名加工信息；香港：PDPO 六原则、data.gov.hk 条款；欧盟 GDPR 作为对照；中国：PIPL/DSL/测绘法/地图管理条例/公开地图内容表示规范）；
  ⑤ 写明边界：法规会修订，以官方最新文本为准；这里是概览不是法律意见；不要编具体罚则数字/条款号，除非 source-notes 里明确写了；没有把握就写定性（如"设有罚则"）。不要写"XX 是唯一/最严"这类无依据的最高级。
- 引用格式、check 清零、行数限制、硬规则都按 `templates/BRIEF-write.md`。写完立刻 `python -I scripts/build_references.py check`。
