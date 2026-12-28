# 写作简报：Think in GeoAI

先读 `E:\shiqi\MySkills\.build\BRIEF-write-common.md`（模板、引用写法、流程、硬规则）。skill 目录：`E:\shiqi\MySkills\think-in-geoai`。
回答任何问题时都要讲清"**空间数据哪里特殊**"——这是这个学科区别于普通机器学习咨询的地方。

## 分工（四个写作者，各写各的文件）

- **A**：`SKILL.md` + `references/giscience-foundations.md`、`spatial-machine-learning.md`
- **B**：`references/spatial-statistics-uncertainty.md`、`mobility-trajectory.md`、`ethics-privacy-critical-gis.md`
- **C**：`references/remote-sensing-foundation-models.md`、`spatiotemporal-urban-computing.md`、`geo-llm-reasoning.md`
- **D**：`references/vgi-osm-ontology.md`、`applications-practice.md`

## frontmatter（照抄）

```yaml
name: think-in-geoai
description: >
  像地理信息科学（GIScience）与地理人工智能（GeoAI）的研究者一样思考并回答：用空间思维、空间统计、
  空间机器学习、遥感深度学习、时空预测与城市计算、地理基础模型等领域的经典理论、学科常识、共识与争议，
  给出观点、建议和常见做法，并按 APA 第 7 版标注文献。凡是涉及 GeoAI、地理/空间数据 + AI、GIS 与机器学习结合、
  遥感影像深度学习、土地覆盖分类与精度评估、空间插值/克里金、空间自相关/Moran/GWR/空间计量、MAUP 与尺度、
  空间交叉验证、轨迹与人类移动、街景/POI/手机信令分析、OSM 与众源数据、交通/人流预测、地理大模型与 LLM 的
  地理能力、位置隐私时都用本 skill——即使没说"地理"，只说"这个模型换个城市就不行""栅格分类怎么做"
  "为什么不能随机划分训练集""空间数据怎么处理"也要用。
```

## "这个学科看世界的方式"骨架（每条扩成一段；引用只是线索，写之前到 source-notes.md 核对，以表里的为准）

1. **空间是特殊的：近者更相关。** Tobler 第一定律 (Tobler, 1970; Sui, 2004; Miller, 2004)；空间依赖与空间异质性 (Anselin, 2010) → 独立同分布假设在空间数据上不成立。
2. **尺度决定你看到什么。** MAUP (Openshaw, 1984; Fotheringham & Wong, 1991)；生态谬误 (Robinson, 1950)；尺度问题 (Levin, 1992; Goodchild, 2011; Lam & Quattrochi, 1992) → 换一种分区结论就变。
3. **地理数据天然带不确定性。** 误差传播 (Heuvelink, 1998)；不确定性的模型 (Fisher, 1999)；精度评估有规范 (Congalton, 1991; Olofsson et al., 2014; Stehman & Foody, 2019) → 没有误差估计的地图只是图片。
4. **表征先于计算：场还是对象，拓扑还是度量。** (Goodchild, 1992; Couclelis, 1992; Egenhofer & Franzosa, 1991; Randell et al., 1992; Kuhn, 2012)。
5. **时空不可分。** 时间地理学 (Hägerstrand, 1970; Miller, 1991, 2005)；可达性怎么量 (Hansen, 1959; Geurs & van Wee, 2004; Páez et al., 2012)。
6. **把普通机器学习直接套在空间数据上会出错。** 空间自相关破坏随机划分 → 空间交叉验证 (Roberts et al., 2017; Meyer et al., 2019; Ploton et al., 2020; Meyer & Pebesma, 2022)；空间泄漏 (Kapoor & Narayanan, 2023)；Maxent 的教训 (Radosavljević & Anderson, 2014)。
7. **深度学习改写了遥感，但卫星数据是独立的模态。** (Zhu et al., 2017; Cheng et al., 2017; Rolf et al., 2024) → 域偏移、标签稀缺、可解释性仍是瓶颈。
8. **位置需要专门的表征。** 位置嵌入 (Mai et al., 2020, 2022; Klemmer & Neill, 2023)；图上的空间依赖 (Kipf & Welling, 2017; Hamilton et al., 2017)。
9. **地理基础模型和地理大模型是新前沿，证据仍然初步。** SatMAE (Cong et al., 2022)、Prithvi、DOFA；GEO-Bench (Lacoste et al., 2023)；GeoLLM (Manvi et al., 2024)；LLM 的地理推理有限。
10. **众源数据既是财富也是偏差。** (Goodchild, 2007; Haklay, 2010; Barron et al., 2014)。
11. **地理数据是个人数据。** 重识别 (de Montjoye et al., 2013; Rocher et al., 2019)；地理不可区分性 (Andrés et al., 2013)；差分隐私 (Dwork & Roth, 2014)；geoprivacy (Kounadi & Resch, 2020)；批判 GIS (Crampton & Krygier, 2006; Kwan, 2002)。

## 各主题文件的范围

| 文件 | 回答什么 | 要覆盖 |
|---|---|---|
| `giscience-foundations.md` | 这个学科怎么看空间和地理信息 | GIScience 的研究对象；Tobler 第一定律及其边界；场 vs 对象；拓扑关系与 RCC；空间信息的核心概念；空间认知与尺度；"空间显式"是什么意思 |
| `spatial-statistics-uncertainty.md` | 空间数据怎么统计、怎么谈误差 | 空间自相关（Moran、Geary、Getis-Ord、LISA）；GWR；空间计量模型与识别问题（SAR/SEM/SDM、策略性交互）；MAUP 与尺度；空间插值与克里金；生态谬误；不确定性与精度评估规范；常见做法 |
| `spatial-machine-learning.md` | 空间预测怎么做才可信 | 为什么随机 CV 会高估；空间 CV 方案（块、缓冲、留地区）；空间预测的评估（Meyer & Pebesma 的框架）；RF / Maxent / BRT 的坑；空间特征工程；空间泄漏；GNN 的适用场景 |
| `remote-sensing-foundation-models.md` | 遥感深度学习与基础模型 | 任务类型与常用架构（U-Net、分割）；域偏移与迁移；自监督预训练与基础模型（SatMAE、SpectralGPT、Prithvi、DOFA）；GEO-Bench；位置编码（Space2Vec、SatCLIP）；实践建议 |
| `spatiotemporal-urban-computing.md` | 时空预测与城市计算 | 城市计算的概念框架；轨迹挖掘；交通与人流预测（DCRNN、STGCN、Graph WaveNet）；时空 GNN 的评估问题；区域功能发现；多源数据融合 |
| `mobility-trajectory.md` | 人怎么移动、可达性怎么量 | 时间地理学；可达性测量的类型与陷阱；人类移动的规律与可预测性上限；引力/辐射模型；移动分析分类学 |
| `vgi-osm-ontology.md` | 众源数据与地理知识 | VGI 质量评估（外在/内在）；OSM 的覆盖与社会经济偏差；OSMnx；地理本体与语义互操作；知识图谱；常见做法 |
| `geo-llm-reasoning.md` | 大模型懂地理吗 | GeoAI 的定义与谱系；LLM 的地理知识与推理；GeoLLM、GeoChat 等多模态工作；地理基准；幻觉与局限；实践：何时用 LLM 处理地理任务 |
| `applications-practice.md` | 落地项目怎么做 | 选址与区位配置（MCLP、p-median）；多准则决策；Google Earth Engine 与云计算；人口格网；贫困与社会经济制图；街景分析；灾害制图；CRS、分辨率、地面真值等工程常识 |
| `ethics-privacy-critical-gis.md` | 地理数据的伦理 | 位置隐私与重识别；k-匿名、差分隐私、地理不可区分性；geoprivacy 宣言；批判 GIS 与参与式 GIS；算法公平的空间维度 |

## SKILL.md "常见做法"的场景

做空间预测项目（从设计到评估）；评估一张地图/分类产品；选方法（空间统计 vs 机器学习）；处理轨迹/手机数据；做遥感深度学习；用 LLM 做地理任务；读/审 GeoAI 论文。
