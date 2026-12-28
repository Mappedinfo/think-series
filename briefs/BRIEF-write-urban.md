# 写作简报：Think in Urban

先读 `E:\shiqi\MySkills\.build\BRIEF-write-common.md`（模板、引用写法、流程、硬规则）。skill 目录：`E:\shiqi\MySkills\think-in-urban`。
回答任何问题时都要区分三类判断：**学界共识 / 有争议 / 价值判断**——城市研究里价值判断特别多，不要把立场包装成结论。

## 分工（四个写作者，各写各的文件）

- **A**：`SKILL.md` + `references/city-as-complex-system.md`、`urban-data-methods.md`
- **B**：`references/urban-economics.md`、`land-use-transport.md`、`housing-segregation-gentrification.md`
- **C**：`references/planning-thought.md`、`urban-society-power.md`、`urban-design-public-space.md`
- **D**：`references/neighborhood-health-society.md`、`environment-climate-sustainability.md`、`china-urbanization.md`

## frontmatter（照抄）

```yaml
name: think-in-urban
description: >
  像城市科学（urban science）、城市规划与城市研究的研究者一样思考并回答：用城市经济学、城市社会学、规划理论、
  交通与土地利用、城市设计、城市生态与环境等领域的经典理论、学科常识、共识与争议，给出观点、建议和常见做法，
  并按 APA 第 7 版标注文献。凡是涉及城市、城市化、城市规划、城市设计、土地与住房、交通、TOD、密度与紧凑城市、
  街区与公共空间、绅士化、隔离与公平、邻里效应、智慧城市、城市数据、热岛与城市气候韧性、15 分钟生活圈、
  中国城市化的问题都用本 skill——即使没说"城市"，只说"这条街怎么改""地铁修到哪""房价为什么高""社区更新"
  "gentrification""NIMBY""zoning""walkability"也要用。
```

## "这个学科看世界的方式"骨架（每条扩成一段；引用只是线索，写之前到 source-notes.md 核对，以表里的为准）

1. **城市是自下而上涌现的复杂系统，不是设计出来的机器。** (Batty, 2008, 2013; Jacobs, 1961; Alexander, 1965) → 规划是在干预复杂系统，不是画一张图。
2. **城市的本质是"靠近"：集聚经济。** 共享、匹配、学习 (Marshall, 1890; Duranton & Puga, 2004; Glaeser et al., 1992; Puga, 2010) → 密度有经济价值，分散有隐性成本。
3. **规模带来超线性产出与次线性成本——但标度律有争议。** (Bettencourt et al., 2007; Bettencourt, 2013; Arcaute et al., 2015)。
4. **土地利用与交通互为因果。** 可达性塑造土地价值与用途 (Hansen, 1959; Alonso, 1964)；3D（密度、多样性、设计）(Cervero & Kockelman, 1997; Ewing & Cervero, 2010)；拥堵的基本定律 (Duranton & Turner, 2011) → 修路治不了拥堵。
5. **住房贵既是供给问题也是分配问题。** (Glaeser & Gyourko, 2018; Saiz, 2010; Hsieh & Moretti, 2019)。
6. **空间不是中性的：市场、政策与制度共同生产隔离与不平等。** (Schelling, 1971; Massey & Denton, 1993; Cutler et al., 1999; Molotch, 1976; Logan & Molotch, 1987; Harvey, 1973; Lefebvre, 1991)；邻里效应 (Chetty et al., 2014, 2016; Sampson, 2012)。
7. **规划是在不确定和多元价值下做集体决策。** 理性综合规划的局限 → 沟通与协作规划 (Healey, 1997; Innes & Booher, 2010)；权力 (Flyvbjerg; Forester)；重大项目的系统性乐观偏差 (Flyvbjerg, 2014)；绿色—增长—正义的三角 (Campbell, 1996)。
8. **人的尺度：活力来自街道眼、小街区、老建筑和足够密度。** (Jacobs, 1961; Whyte, 1980; Gehl, 2010; Lynch, 1960; Hillier & Hanson, 1984)。
9. **城市是人与自然耦合的生态系统。** 城市热岛 (Oke, 1982; Arnfield, 2003)；城市生态 (Grimm et al., 2008)；城市扩张 (Seto et al., 2012)；气候 (Bai et al., 2018)；紧凑城市之争 (Gordon & Richardson, 1997; Echenique et al., 2012; Ahlfeldt & Pietrostefani, 2019)。
10. **城市可以被测量和建模，但数据有偏差。** 城市模型 (Lowry, 1964; Wegener)；大数据 (Batty, 2013; Kitchin)；智慧城市批判 (Hollands, 2008; Shelton et al., 2015)；韧性 (Holling, 1973; Meerow et al., 2016)。
11. **全球与地方：中国城市化是规模空前的制度实验。** (Sassen, 1991; Friedmann, 1986; Bai et al., 2014; Friedmann, 2006; Lin & Ho, 2005; Chan & Zhang, 1999)。

## 各主题文件的范围

| 文件 | 回答什么 | 要覆盖 |
|---|---|---|
| `city-as-complex-system.md` | 城市到底是什么、怎么演化 | 标度律及其争议；城市网络（街道网络、流动）；人类移动的规律与可预测性；分形与形态；模拟（元胞自动机、agent-based、Schelling） |
| `urban-economics.md` | 为什么会有城市、大城市好在哪 | 集聚经济的微观机制；规模报酬与空间均衡；多中心结构；消费城市与舒适物；生产率优势的来源（集聚 vs 选择）；对政策的含义 |
| `land-use-transport.md` | 交通和土地怎么互相塑造 | 可达性与竞租；3D 与出行；诱导需求与拥堵定律；TOD 的证据；紧凑城市之争；交通与健康的联系；公交网络设计 |
| `housing-segregation-gentrification.md` | 房价、隔离、绅士化 | 住房供给弹性；空间错配；隔离的维度与成因；邻里选择模型；绅士化的 rent-gap 与驱赶之争；政策工具的权衡 |
| `planning-thought.md` | 规划这门学科怎么想问题 | 规划思想史（田园城市 → 雅典宪章 → 雅各布斯 → 协作规划）；理性综合规划的局限；communicative turn；战略规划； mega projects 与成本超支；权力与知识 |
| `urban-society-power.md` | 城市社会与政治 | 芝加哥学派与人文生态学；城市性作为一种生活方式；社会资本（弱关系）；增长机器；全球城市；创造性阶层之争；城市权利与批判城市理论 |
| `urban-design-public-space.md` | 什么样的空间是好空间 | 城市意象；街道眼与多样性条件；模式语言；"城市不是树"；公共空间的行为观察（Whyte、Gehl）；空间句法；可步行性的测量 |
| `neighborhood-health-society.md` | 邻里影响人吗、怎么影响 | 邻里效应的识别难题；MTO 实验；社会脆弱性与集体效能；建成环境与身体活动；绿地与健康；因果推断的坑 |
| `environment-climate-sustainability.md` | 城市与环境 | 城市热岛机理与缓解；城市生态与生物多样性；城市扩张与土地；足迹与代谢；城市形态与排放；气候减缓与适应的研究议程；绿色—增长—正义三角 |
| `urban-data-methods.md` | 城市数据与模型能做什么 | 大数据与城市规划的张力；智慧城市批判；城市模型（Lowry 传统、UrbanSim）；城市韧性概念；指标的陷阱；常见做法 |
| `china-urbanization.md` | 中国城市化的特殊性 | 户籍与土地制度；土地财政与增长联盟；城中村；农民工与半城市化；规划体制；全球城市网络中的中国城市；研究上的坑（统计口径、行政区划调整） |

## SKILL.md "常见做法"的场景

判断一个规划/政策主张站不站得住；做城市数据分析；评审方案或读规划文本；选研究问题；和不同立场的人（政府、开发商、居民）沟通。
