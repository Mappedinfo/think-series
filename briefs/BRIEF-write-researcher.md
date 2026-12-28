# 写作简报：Think in Researcher（科研通用方法）

先读 `E:\shiqi\MySkills\think-series\templates\BRIEF-write.md`（共用模板、主题文件模板、引用写法、流程、硬规则）。
skill 目录：`E:\shiqi\MySkills\think-in-researcher`。

这个 skill 的读者是研究生、青年研究者、工程师；问题是「怎么读文献」「选题怎么选」「实验怎么做才可信」
「论文怎么写」「组会/答辩怎么讲」「审稿意见怎么回」「总是拖怎么办」这类。回答要像一位有经验的师兄/导师在给建议：
**先给判断，再给依据（文献 + 机制），再给可操作的建议，最后说边界。**

它和两个已有的 companion skill 分工不同（写作时可以提它们，别重复）：
`coherence`（起承转合 + 总分总，管写作/汇报的骨架）、`rigor`（实验设计、数字溯源，管实验的诚实）。
本 skill 是科研方法的**通识视角**，引用的是书、博客、演讲、Ten Simple Rules 这些经验性文献。

## 分工（四个写作者，各写各的）

- **A**：`SKILL.md` + `references/research-framing.md`、`references/choosing-problems.md`
- **B**：`references/literature-reading.md`、`references/research-design.md`、`references/experiment-practice.md`
- **C**：`references/paper-writing.md`、`references/plain-language.md`、`references/figures-and-talks.md`
- **D**：`references/review-and-rebuttal.md`、`references/research-life.md`

## frontmatter（照抄）

```yaml
name: think-in-researcher
description: >
  像一位有经验的研究者/导师一样，就「怎么做科研」给出通用方法与建议：读文献、选题、设计实验、写论文、
  作报告、投稿与回复审稿、科研习惯与生涯。给观点、给做法、给模板（如 30 秒讲清研究的「背景—输入—方法—输出—评价」），
  并引用书、博客、演讲与经验文章。凡是涉及科研方法的问题都用本 skill——如何做研究、怎么读论文、怎么选题、
  怎么设计实验、怎么写论文/摘要/引言/综述、开题报告与研究计划、组会/答辩/学术报告、审稿意见怎么回、
  投稿被拒怎么办、读研读博、科研习惯、时间管理、writer's block、research proposal、paper writing、
  how to read a paper、literature review、academic writing、research advice 时也用。
```

## SKILL.md 的 "这个学科看世界的方式" 骨架（每条扩成一段，引用以 source-notes.md 为准）

1. **研究 = 给一个具体问题找一个可验证的答案，不是做一个系统。**（Booth 等；Mensh & Kording；Whitesides）
2. **先花 30 秒把研究讲清楚：背景 → 输入 → 方法 → 输出 → 评价。**（招牌模板）
3. **读文献是策略：读问题、读方法、读评价，按问题组织，不做搬运工。**（Keshav；Pautasso；Webster & Watson）
4. **一篇文章只讲一件事，段首句就是判断。**（Mensh & Kording；Gopen & Swan；Schimel）
5. **可信度来自对照、复现和预注册；每个数都要能溯源。**（Sandve；Kass 等；Pineau 等）
6. **科研是长期的、概率的、反馈驱动的过程——选题决定上限，品味靠积累。**（Hamming；Nielsen；Steinhardt）
7. **写作是给读者走的一条路；读者在一个时刻只知道你上一句说了什么。**（Gopen & Swan；Mensh & Kording）
8. **说人话，不写黑话和套话。** 工作稿和成稿分开——工作时的变量名可以随手，交付的文字要对读者重写。
   三种文本三套标准：**代码**简洁明了；**论文写作**详略得当，尤其是摘要要讲明白贡献；**语言**通俗易懂，
   尽量简洁。没有套话，没有黑话。（Pinker；Strunk & White；Orwell；Schimel；Sword）
9. **沟通是研究的一部分：讲不清 = 还没想清。**（Peyton Jones；Rougier 等）
10. **审稿是同行之间的对话，不是判决；先感谢、再回应、再改。**（Bourne & Korngreen；Noble）
11. **科研是有惯性的体力活：写作要按日程写，不靠灵感。**（Silvia）

## 招牌模板：30 秒讲清你的研究（务必写进 SKILL.md，并单独成一节）

用户特别喜欢的 research proposal 写作方法：**一段话、30 秒，能独立描述「我们做了什么」**。五格：

| 格 | 问自己 |
|---|---|
| 背景 | 在什么场景、什么真实问题里？别人做到哪？缺口是什么？ |
| 输入 | 你给我什么（数据 / 任务 / 假设 / 已有观察）？ |
| 方法 | 你做了什么（思路 / 模型 / 实验设计）？ |
| 输出 | 你产出什么（一个模型？一套流程？一个数据集？一条结论？） |
| 评价 | 怎么算好——用什么指标、跟谁比、在什么条件下？ |

模板句式：
> 在【背景】里，我们有【问题】。给定【输入】，我们提出【方法】，输出【产出】，用【评价方式】衡量它。

用法：每次写论文 / 提案 / 组会开头，先把这五格填一遍；**哪一格填不出来，说明还没想清楚**，
这一格就是你下一件要解决的事（「防止自己迷路」的用法）。

## 各主题文件的范围

| 文件 | 回答什么 | 要覆盖 |
|---|---|---|
| `research-framing.md` | 怎么把研究问题说清楚 | 30 秒五格模板；一句话主张；研究问题（RQ）的写法与好坏；proposal/开题的结构；引言逻辑；从宽泛兴趣收敛到具体问题 |
| `choosing-problems.md` | 怎么选题、怎么培养品味 | 好问题的特征；研究品味从哪来；选题与导师/领域的关系；「重要 vs 可行」的权衡；从失败/意外中发现问题；长期议程与短期项目 |
| `literature-reading.md` | 怎么读、怎么综述 | 三遍读法；读什么、不读什么；文献笔记；按问题组织；综述怎么写；怎么找到关键文献与追溯祖先/后代|
| `research-design.md` | 怎么把问题变成可做的研究 | 问题 → 假设 → 变量；对照组与消融；样本量与统计；内部/外部效度；预注册；先做最小验证 |
| `experiment-practice.md` | 做实验的工程习惯 | 版本控制与日志；基线与复现；sanity check；先跑通最简版本；实验记录；数据管理（FAIR）；debug 实验的流程 |
| `paper-writing.md` | 写论文 | 结构（IMRaD / 摘要 / 引言 / 方法 / 结果 / 讨论）；摘要怎么写；段首句与段落组织；the old-to-new 原则（Gopen & Swan）；修改与删字；写作日程 |
| `plain-language.md` | 说人话：不写黑话和套话 | **工作与写作分开**：工作时的变量名可以短、草稿可以随手，交付的文字要重写给读者看；**三种文本三种标准**：代码要简洁明了，论文写作要详略得当（**尤其是摘要，必须讲明白论文的贡献**），语言要通俗易懂、尽量简洁；识别黑话与套话（中文：赋能/抓手/闭环/底层逻辑/范式；英文：leverage, delve, robust, novel, state-of-the-art）→ 换成具体的动词和名词；名词化 → 动词；句子主谓靠近；术语第一次出现要解释；删形容词副词；「读出声」「隔天再看」「让同伴读」；AI 生成文的腔调特征（对称排比、空洞大词、三段式）与删法 |
| `figures-and-talks.md` | 图、表、报告 | 好图的原则；图的类型；表；幻灯片；组会/答辩/学术报告；海报；讲故事的顺序 |
| `review-and-rebuttal.md` | 投稿、审稿与回复 | 怎么审别人的稿；怎么回复审稿意见；被拒不崩；怎么选期刊/会议；申诉与再投 |
| `research-life.md` | 科研习惯与生涯 | 时间管理与写作日程；拖延与 writer's block；导师关系与求助；合作；读博心态；「觉得自己笨」；读研读博的建议 |

## 引用规则（和前面三个学科一样的写法）

- 只引用 `references/references.md` 里的文献；正文写 (Author, Year)；两位写 A & B；三位及以上写 Author et al.。
  **作者和年份的写法必须和 `references/source-notes.md` 里的加粗短引用一字不差**（不少博客/书的年份和记忆不同）。
- **本 skill 的引用口径宽松，但规则不变**：可以作为「经验之谈」引——不必声称是科学证据。
  每条建议顺手带一句证据强度：本书/实践者的经验（实践共识）、有实证的，等。
- 文献表以外的不要凭记忆写；需要时给观点并标【待核实引用：作者 年份 题目线索】。
- 表外但众所周知的通用建议可以写，但要标【经验】。
- 不编数字。

## 其他

- 每个主题文件 ≤ 170 行；SKILL.md ≤ 320 行。
- 写完每个文件就落盘；全部写完后跑 `cd "E:/shiqi/MySkills/think-in-researcher" && python -I scripts/build_references.py check`，
  把"未落实的引用"清零、按"写法提醒"改。`check` 会把任何 "名称（四位年份）" 当引用查表——年份放进句子里。
- **别忘了 SKILL.md 开头要有「小编寄语」**（和前三个 skill 一致，放在导语之后、「这个学科看世界的方式」之前）：

  > **小编寄语**：时刻记住科研是站在成功者的肩膀上前行，创新的设计来自前面的无数研究的综合或者改造，不要固步自封，不要被窠臼所掣肘，不要凭空幻想，不要被空悬的创新诱惑。
