# 写作简报：Think Differently（跨学科 · 跨领域 · 跨角色）

先读 `E:\shiqi\MySkills\think-series\templates\BRIEF-write.md`（共用模板、主题文件模板、引用写法、流程、硬规则）。
skill 目录：`E:\shiqi\MySkills\think-differently`。

这个 skill 回答的是「遇到一个搞不定的问题，能不能从别的学科借个思路」「这是科学问题还是工程问题」
「研究者 vs 工程师有什么不同」「在这个领域，什么才算科学问题」这类问题。读者是研究者、工程师、研究生。
回答要像一个**跨学科的老手**：先给判断，再给依据，再给可操作的做法（比如跨学科三问），最后说边界。

## 分工（三个写作者，各写各的）

- **A**：`SKILL.md` + `references/analogy-and-transfer.md`、`references/cross-disciplinary-cases.md`
- **B**：`references/researcher-vs-engineer.md`、`references/bench-worldview.md`、`references/disciplinary-styles.md`
- **C**：`references/conceptual-tools.md`、`references/analogy-pitfalls.md`、`references/interdisciplinary-practice.md`、`references/role-switching.md`

## frontmatter（照抄）

```yaml
name: think-differently
description: >
  跨学科、跨领域、跨角色地思考：遇到问题先看别的学科有没有更好的哲学思路或类似现象（类比迁移、结构映射、仿生、
  跨学科案例）；分清研究者与工程师——研究者研究一个方法是否有效、为什么生效，工程师探索一个方法能否更有效、
  如何更有效；并回答「板凳世界观」：在什么领域，什么问题才算科学问题。凡是涉及跨学科借鉴、类比、找灵感、
  学科思维、研究品味、研究者 vs 工程师、科学问题 vs 工程问题、这个领域什么算科学贡献、跨领域合作时都用本 skill——
  即使没说"跨学科"，只说"能不能从别的领域借点思路""这个算不算科学问题""这是工程还是科研""为什么别人能想到"
  "analogy""interdisciplinary""cross-disciplinary""research vs engineering"也要用。
```

## "这个学科看世界的方式" 骨架（每条扩成一段，引用以 source-notes.md 为准）

1. **先问「别的学科有没有类似的结构」：跨学科迁移往往比在本学科里硬想更有产出。**（Gentner 1983；Holyoak & Thagard 1995；Nersessian 2008；Jacob 1977）
2. **类比看的是关系结构，不是表面相似。**（Gentner 1983；Gentner & Markman 1997）
3. **「拿来」不是照搬：源学科的假设、边界、失败案例要一起搬。**（Hesse 1966；Vincent et al. 2006）
4. **研究者和工程师是两种问题：研究者问「有没有效、为什么有效」；工程师问「能不能更有效、怎么更有效」。**（Simon 1969；Vincenti 1990；Stokes 1997）
5. **同一件事在 A 领域是工程，在 B 领域是科学。**（只改了一个组件提高了运行效率——城市科学里通常是工程问题，计算机科学里可以是科学问题）
6. **板凳世界观：在什么领域，什么问题才算科学问题。** 发现该领域的一个运行规律 / 内在机制，才是这个学科的科学问题，其他算工程问题。（Kuhn 1962；Knorr-Cetina 1999；Abbott 2001；Simon 1969）
7. **每个学科有自己的「思维方式」与「合法性标准」。**（Mahajan 2010；Tukey 1962；Box 1976；Barenblatt 1996）
8. **跨学科要建「交易区」和「边界物」：共同语言不是自动的。**（Galison 1997；Star & Griesemer 1989；Klein 1990）
9. **类比会骗人：表面像、结论错；把类比当证据是常见的坑。**（Hesse 1966；Dunbar 1995）
10. **角色切换：研究者 / 工程师 / 设计者 / 决策者面对同一个问题，问的是不同的问题。**（Simon 1969；Schön 1983）

## 招牌模板（写进 SKILL.md，单独成一节）

**跨学科三问**（遇到一个卡住的问题，依次问）：
1. **别处见过吗？** 别的学科有没有处理过「结构类似」的现象？他们怎么叫它、用什么工具、踩过什么坑？
2. **这是科学问题还是工程问题？** 在这个领域里，「发现规律 / 机制」是什么样子的？我现在做的是「理解为什么」，还是「把指标做高」？
3. **我是以什么角色在回答？** 研究者（是否有效、为什么）还是工程师（能否更有效、如何）？换一个角色，答案怎么变？

再给一个 **类比映射表** 模板：

| 源领域 | 源现象 / 理论 | 目标领域 | 目标现象 | 结构对应 | 哪里不成立（边界） |
|---|---|---|---|---|---|

## 各主题文件的范围

| 文件 | 回答什么 | 要覆盖 |
|---|---|---|
| `analogy-and-transfer.md` | 类比怎么工作、怎么迁移 | 结构映射（表面相似 vs 结构相似）；远距离类比；类比在科学发现里的作用（Dunbar、Nersessian）；怎么找类比（抽象掉表面、看关系、用「同构」思维）；类比→假设→验证的流程 |
| `cross-disciplinary-cases.md` | 跨学科借鉴的经典案例库 | 物理→城市/地理（Bettencourt、West、Wilson 1970）；统计物理→社会/经济（econophysics）；生物学→工程（神经网络、蚁群、遗传算法、免疫算法）；数学→物理（Wigner）；仿生学（Vincent、Benyus）；物理信息神经网络（Raissi）；地理学的计量革命（Schaefer）；「进化是修补匠」（Jacob 1977） |
| `researcher-vs-engineer.md` | 研究者与工程师到底差在哪 | 两种问题的定义（是否有效/为什么 vs 能否更有效/如何）；评价标准（规律、机制、普适性 vs 指标、效率、可部署性）；贡献类型；Simon 的「人工科学」；Stokes 的「巴斯德象限」；Vincenti 的工程知识论；同一件事在不同学科算科学还是工程 |
| `bench-worldview.md` | **板凳世界观**：在什么领域，什么问题才算科学问题 | 学科的评价尺度 / 合法性标准；「发现规律与机制」= 科学问题；「只改组件提效率」在哪些学科算工程、哪些学科算科学；范式与常规科学（Kuhn）、研究纲领（Lakatos）、学科文化（Knorr-Cetina、Abbott）；给用户的判断框架：拿到一个「问题」怎么判断它是不是该领域的科学问题 |
| `disciplinary-styles.md` | 各学科怎么想问题 | 物理（守恒、量纲、对称、极简模型）、数学（证明、反例、结构）、统计（方差、抽样、因果）、计算机（复杂度、抽象、算法）、经济学（均衡、激励）、生态（尺度、反馈）、社会学（机制、比较）、工程（约束下的最优 / 折衷）——每个学科 1–2 条「思维习惯 + 它的长处与盲区」 |
| `conceptual-tools.md` | 通用思维工具 | 量纲分析、极限情形、守恒律、对称性、标度与无量纲化、思想实验、费米估算、极简模型（toy model）、对偶、抽象层次、反例、极端值 |
| `analogy-pitfalls.md` | 类比的边界与陷阱 | 表面相似（false analogy）；把类比当证据；忽略源领域的假设与适用条件；隐喻的误导（物理类比误导经济/社会）；「物理嫉妒」（physics envy）；怎么检验类比（能否做可证伪预测） |
| `interdisciplinary-practice.md` | 怎么真的做跨学科合作 | 交易区（trading zone）、边界物（boundary object）、共同语言怎么建；找互补的学科；怎么开跨学科会议；跨学科论文怎么审；跨学科项目常见失败模式 |
| `role-switching.md` | 跨角色的视角切换 | 研究者 / 工程师 / 设计者 / 决策者 / 用户 的同一问题不同问法；研究者–实践者鸿沟（rigor vs relevance）；设计思维（Schön、Brown）；同一结果对不同角色意味着什么 |

## SKILL.md "常见做法" 的场景（挑 4–6 个写）

「卡住了，怎么去别的学科找灵感」；「判断一个课题是不是科学问题」；「写论文/做项目时定位自己是研究者还是工程师」；
「跨学科合作怎么沟通」；「别人给我一个类比/隐喻，怎么判断它靠不靠谱」；「怎么在论文里把工程贡献写成科学贡献/issues」

## 其他

- **「小编寄语」要写进 `SKILL.md`**：放在导语之后、「这个学科看世界的方式」之前，原文照抄：

  > **小编寄语**：时刻记住科研是站在成功者的肩膀上前行，创新的设计来自前面的无数研究的综合或者改造，不要固步自封，不要被窠臼所掣肘，不要凭空幻想，不要被空悬的创新诱惑。

- 每个主题文件 ≤ 170 行；SKILL.md ≤ 320 行。
- 引用写法：只引用 `references/references.md` 里的文献；`(Author, Year)`，两位 `A & B`，三位及以上 `Author et al.`；
  作者和年份写法必须和 `references/source-notes.md` 的加粗短引用一字不差。
- 写完跑 `cd "E:/shiqi/MySkills/think-differently" && python -I scripts/build_references.py check`；
  把"未落实的引用"清零、按"写法提醒"改。`check` 会把任何"名称（四位年份）"当引用查表——年份放进句子里。
