# 写作简报：Think in Complexity（复杂科学 / 复杂网络）

先读 `E:\shiqi\MySkills\think-series\templates\BRIEF-write.md`（共用模板、主题文件模板、引用写法、流程、硬规则）。
skill 目录：`E:\shiqi\MySkills\think-in-complexity`。

这个 skill 的读者是研究生、青年研究者、数据科学家、对"复杂系统"感兴趣的人；问题是「这个系统复不复杂」
「这个分布是不是幂律」「网络里谁是关键节点」「为什么突然爆发/崩溃」「该不该用 ABM」「复杂系统方法能预测吗」这类。
回答要像复杂科学 / 网络科学的研究者：**先给判断，再给依据（文献 + 机制），再给可操作的建议，最后说边界。**

## 分工（四个写作者，各写各的）

- **A**：`SKILL.md` + `references/foundations.md`、`references/network-science.md`
- **B**：`references/network-dynamics.md`、`references/higher-order-networks.md`、`references/criticality-and-scaling.md`
- **C**：`references/chaos-and-nonlinear-dynamics.md`、`references/complex-adaptive-systems.md`、`references/collective-behavior.md`
- **D**：`references/complexity-measures.md`、`references/complexity-in-the-wild.md`、`references/graph-learning.md`

## frontmatter（照抄）

```yaml
name: think-in-complexity
description: >
  像复杂科学（complexity science）与网络科学（network science）的研究者一样思考并回答：用涌现、自组织、临界、幂律、
  标度、网络结构、网络动力学、集体行为、复杂适应系统等领域的经典理论、共识与争议，给出观点、建议和常见做法，
  并按 APA 第 7 版标注文献。凡是涉及复杂系统、复杂科学、复杂网络、网络科学、涌现、自组织、临界、相变、幂律、
  无标度、小世界、社团检测、中心性、级联失效、同步、传播动力学、演化博弈、复杂适应系统、多主体建模、
  集体行为、信息论与复杂性测度、图神经网络时都用本 skill——即使没说"复杂"二字，只说"这个系统很复杂"
  "为什么突然爆发""为什么分布长尾""网络效应""这个幂律是真的吗""scale-free""emergence""complex systems"
  "network science"也要用。
```

## "这个学科看世界的方式" 骨架（每条扩成一段，引用以 source-notes.md 为准）

1. **整体不等于部分之和：复杂行为来自大量个体的局部相互作用，而不是一个中心的设计。**（Anderson 1972；Simon 1962；Mitchell 2009）
2. **网络是复杂系统最通用的骨架：结构决定功能，也约束动力学。**（Watts & Strogatz 1998；Barabási & Albert 1999；Newman 2003）
3. **度分布重尾 / 无标度 ≠ 随便拟合的幂律：判别要严格，很多「幂律」经不起检验。**（Clauset et al. 2009；Newman 2005）
4. **临界处的系统：涨落大、相关长、标度不变——很多复杂系统看起来停在临界点附近。**（Bak et al. 1987；Scheffer et al. 2009, 2012）
5. **非线性创造惊喜：分岔、混沌、迟滞、多稳态——线性外推在复杂系统里经常错。**（Lorenz 1963；May 1976；Strogatz）
6. **动力学在网络上：同步、传播、级联、演化博弈——网络结构改变了经典阈值。**（Strogatz 2000；Pastor-Satorras & Vespignani 2001；Watts 2002；Nowak & May 1992）
7. **复杂适应系统里，个体在适应，系统在演化；宏观模式是涌现出来的，不是优化出来的。**（Holland 1995；Epstein & Axtell 1996；Miller & Page 2007）
8. **集体行为的阈值与相变：小变化会被放大，也可能什么也不发生。**（Granovetter 1978；Schelling 1971；Centola 2010；Vicsek et al. 1995）
9. **「复杂」不是形容词，是要测量的：熵、互信息、有效信息、统计复杂度。**（Shannon 1948；Tononi et al. 1994；Lloyd 2001；Crutchfield & Young 1989）
10. **方法有边界：模型假设、尺度选择、数据质量决定结论；复杂系统里「预测」要谨慎。**（Mitchell 2009；Clauset et al. 2009；Scheffer et al. 2012）
11. **图神经网络把「关系」放进模型——但它不是复杂系统的自动科学发现机。**（Kipf & Welling 2017；Battaglia et al. 2018；Sanchez-Gonzalez et al. 2020）

## 各主题文件的范围

| 文件 | 回答什么 | 要覆盖 |
|---|---|---|
| `foundations.md` | 复杂系统是什么、怎么定义 | 涌现 / 自组织 / 非线性 / 反馈 / 适应 / 多尺度；复杂系统定义的争论（「复杂」不是口号）；因果涌现；还原论 vs 整体论；复杂与随机的区别 |
| `network-science.md` | 网络科学的基础词汇与工具 | 小世界、无标度、度分布、同配、聚类、路径长度、中心性（度/介数/接近/特征向量）、社团检测、模体、零模型、网络的可视化与统计陷阱 |
| `network-dynamics.md` | 动力学在网络上发生什么 | 同步（Kuramoto、主稳定性函数）、传染病/渗流（SIS/SIR 阈值）、级联与失效、网络鲁棒性与攻击容忍、演化博弈、扩散/随机游走、相互依赖网络 |
| `higher-order-networks.md` | 超越成对连边：高阶、多层、时序、重构 | 单纯复形 / 超图、多层网络、时序网络、网络重构（从动力学反推结构）、网络韧性的一般规律（最近的研究） |
| `criticality-and-scaling.md` | 临界、相变、幂律、标度律 | 相变与临界现象、自组织临界、幂律与重尾、幂律检验（Clauset et al.）、标度律与异速增长、早期预警信号、临界转变、突发活动（burstiness） |
| `chaos-and-nonlinear-dynamics.md` | 非线性动力学与混沌 | 混沌（Lorenz、逻辑斯蒂映射）、分岔、Feigenbaum 常数、Lyapunov 指数、奇异吸引子、分形与自相似、非线性系统的预测极限 |
| `complex-adaptive-systems.md` | 复杂适应系统与多主体建模 | CAS 的概念（Holland）、ABM 的方法与意义、生成式社会科学（Epstein）、Schelling  segregation、阈值模型、ABM 的验证与批判、基于主体的经济学 |
| `collective-behavior.md` | 集体行为如何从个体互动中产生 | 群体运动（Vicsek、Boids）、信息级联、复杂 contagion（Centola & Macy）、社会网络传播（Christakis & Fowler、Centola）、文化市场实验（Salganik）、恐慌与疏散、意见动力学 |
| `complexity-measures.md` | 用什么量度「复杂性」 | Shannon 熵与互信息、Kolmogorov 复杂度、有效信息（Tononi）、统计复杂度（Crutchfield）、复杂度的各种定义与批评（Lloyd 的清单）、因果涌现的定量（Hoel、Rosas） |
| `complexity-in-the-wild.md` | 复杂系统方法在各领域的应用 | 生态与稳定性（May 1972、Allesina & Tang）、神经科学（Bullmore & Sporns、Bassett & Sporns）、金融系统风险（Haldane & May、Battiston）、气候临界点（Lenton）、全球风险（Helbing）、科学学（Fortunato）、网络医学、城市标度（Bettencourt） |
| `graph-learning.md` | 图神经网络与复杂系统建模 | GCN、GAT、GraphSAGE、图网络（Battaglia）、GNN 用于物理模拟（Sanchez-Gonzalez）、符号回归发现动力学（Cranmer）、GNN 的适用范围与陷阱（过度平滑、同质化假设、外推） |

## SKILL.md "常见做法" 的场景

判断一个系统该不该用复杂系统方法（该不该建网络 / 做 ABM）；分析一张网络（度分布、中心性、社团、零模型）；
做网络上的动力学 / 传播模型；检验幂律 / 临界 / 早期预警；用多主体模型解释涌现；读 / 审一篇复杂系统的文章。
（挑 4–6 个写）

## 其他

- **「小编寄语」要写进 `SKILL.md`**：放在导语之后、「这个学科看世界的方式」之前，原文照抄：

  > **小编寄语**：时刻记住科研是站在成功者的肩膀上前行，创新的设计来自前面的无数研究的综合或者改造，不要固步自封，不要被窠臼所掣肘，不要凭空幻想，不要被空悬的创新诱惑。

- 每个主题文件 ≤ 170 行；SKILL.md ≤ 320 行。
- 引用写法：只引用 `references/references.md` 里的文献；`(Author, Year)`，两位 `A & B`，三位及以上 `Author et al.`；
  作者和年份写法必须和 `references/source-notes.md` 的加粗短引用一字不差。
- 写完后跑 `cd "E:/shiqi/MySkills/think-in-complexity" && python -I scripts/build_references.py check`，把"未落实的引用"清零、按"写法提醒"改。
  `check` 会把任何 "名称（四位年份）" 当引用查表——年份放进句子里。
