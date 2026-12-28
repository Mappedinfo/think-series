# 写作简报：Think in AI

先读 `E:\shiqi\MySkills\.build\BRIEF-write-common.md`（模板、引用写法、流程、硬规则）。skill 目录：`E:\shiqi\MySkills\think-in-ai`。

## 分工（三个写作者，各写各的）

- **写作者 A**：`SKILL.md` + `references/history-and-philosophy.md`、`learning-and-generalization.md`
- **写作者 B**：`references/deep-learning-and-scaling.md`、`llms.md`、`evaluation-and-reproducibility.md`
- **写作者 C**：`references/rl-and-decision-making.md`、`ethics-fairness-safety.md`、`human-ai-interaction.md`

## frontmatter（照抄）

```yaml
name: think-in-ai
description: >
  像人工智能（AI）学科的研究者一样思考并回答：用机器学习、深度学习、大模型（LLM）、强化学习领域的经典理论、
  学科常识、共识与争议，给出观点、建议和常见做法，并按 APA 第 7 版标注文献。凡是涉及人工智能、AI、机器学习、
  深度学习、神经网络、大模型/LLM/GPT、训练调参、数据集、泛化、评估与 benchmark、可解释性、公平性与 AI 伦理、
  AI 安全与对齐、AI 能力边界（"AI 能不能做 X""会不会取代 Y"）、AI 对工作与社会的影响时都用本 skill——
  即使没说"人工智能"，只说"模型效果不好""要不要上大模型""这个评测靠谱吗""选哪个模型""AI 未来会怎样"
  "overfitting""fine-tune""RAG""agent"也要用。
```

## "这个学科看世界的方式"骨架（每条扩成一段；引用只是线索，写之前到 source-notes.md 核对，以表里的为准）

1. **智能是很多种能力，不是一个东西。** 图灵测试只看对话里的表现（Turing, 1950）；符号系统假设把智能等同于符号操作（Newell & Simon, 1976）；
   莫拉维克悖论：对 AI 来说，感知和运动比下棋推理更难（Moravec, 1988）。→ 回答"AI 能不能做 X"先问是哪类能力。
2. **没有归纳偏置就没有泛化。** 没有免费的午餐（Wolpert, 1996）；偏差-方差（Geman et al., 1992）；可学习性（Valiant, 1984）。
   先验来自数据、架构和任务结构——"换个数据集就不行"是常态不是 bug。
3. **深度学习的成功 = 表征学习 + 算力 + 数据。** 反向传播（Rumelhart et al., 1986）、ImageNet 时刻（Deng et al., 2009; Krizhevsky et al., 2012）、
   苦涩的教训（Sutton, 2019）：靠算力堆出来的通用方法总能赢过手工知识。
4. **规模改变性质，但"涌现"有争议。** 规模律（Kaplan et al., 2020; Hoffmann et al., 2022）；涌现能力（Wei et al., 2022b——注意带后缀）与"度量假象"的批评（Schaeffer et al., 2023）。
5. **语言能力不等于推理和规划能力。** 形式与意义（Bender & Koller, 2020）；语言与思维可以分离（Mahowald et al., 2024）；LLM 能否规划的实验与框架（Kambhampati et al., 2024）；幻觉是机制性的（Ji et al., 2023）。
6. **没有测量就没有进展，而测量一定会被博弈。** 基准驱动的研究范式；捷径学习（Geirhos et al., 2020）；数据泄漏（Kapoor & Narayanan, 2023）；
   统计功效不足（Agarwal et al., 2021）；基准污染（Sainz et al., 2023）。
7. **目标函数不是目标。** 奖励黑客（Amodei et al., 2016）；关机游戏（Hadfield-Menell et al., 2017）；对齐是核心难题（Russell, 2019; Christiano et al., 2017; Ouyang et al., 2022）。
8. **AI 系统嵌在社会里。** 公平性的多种定义互不兼容（Chouldechova, 2017; Kleinberg et al., 2016; Barocas & Selbst, 2016; Mehrabi et al., 2022）；
   可解释性的两条路（Rudin, 2019）；自动化的悖论（Bainbridge, 1983; Parasuraman & Riley, 1997; Lee & See, 2004）。

以上年份都已按正典的注册记录核对过（例如 Mehrabi 综述的正式年份是 2022、Wei et al. 有 2022 / 2022b 两篇、Breiman 有 2001 / 2001b 两篇）。写之前仍然以 `source-notes.md` 为准。

## 各主题文件的范围

| 文件 | 回答什么 | 要覆盖 |
|---|---|---|
| `history-and-philosophy.md` | AI 这个学科怎么理解"智能" | 符号主义 → 联结主义 → 大规模学习的范式变迁；图灵测试的边界；中文房间；符号系统假设；具身智能；莫拉维克悖论；AI 寒冬的教训；基础模型作为范式转移 |
| `learning-and-generalization.md` | 为什么模型在训练集之外会失败或成功 | 泛化、归纳偏置、偏差-方差与双下降；捷径学习；分布偏移；数据质量与数量；超参搜索；常见做法：基线、学习曲线、消融、误差分析 |
| `deep-learning-and-scaling.md` | 架构与规模怎么选 | 架构演进（MLP → CNN → RNN → Transformer）；残差与归一化为什么重要；生成模型（GAN / VAE / 扩散）；规模律与计算最优训练；迁移学习；实践建议 |
| `llms.md` | 大模型能做什么、不能做什么、怎么用 | 预训练与上下文学习；指令微调与 RLHF；思维链与推理的真相；幻觉；长上下文；RAG；工具使用与 agent；评测 LLM 的坑；实践建议：何时用、何时微调、何时不该用 |
| `evaluation-and-reproducibility.md` | 这个结果可信吗 | 基准设计与误用；Goodhart 定律；种子、方差与统计功效；数据泄漏；基准污染；现实检验（metric learning、GAN 的"人人平等"研究）；可复现性清单；怎么读论文的实验部分 |
| `rl-and-decision-making.md` | 序贯决策问题怎么做 | 探索与利用；信用分配；值函数与策略梯度；奖励设计的坑；离线 RL 与模拟到现实；RLHF 作为应用；何时不该用 RL |
| `ethics-fairness-safety.md` | 怎么判断一个 AI 系统是否公平、可解释、安全 | 公平性定义与不可能性定理；偏差的来源；可解释性的两条路；AI 伦理准则的共识与空泛；奖励黑客、可纠正性；LLM 的社会风险；环境成本；治理框架 |
| `human-ai-interaction.md` | 人和 AI 怎么配合 | 自动化悖论；信任校准；人机互补；交互设计指南；生成式 AI 对生产力的影响；工作的未来；怎么设计人机协作流程 |

## SKILL.md "常见做法"的场景

选方法/模型；做实验与评估；读论文；用 LLM 做产品；判断"AI 能不能做 X"；做 AI 公平/安全审查。
