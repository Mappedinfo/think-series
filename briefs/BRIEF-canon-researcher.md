# 正典简报：Think in Researcher（科研通用方法）

- channel：`researcher`　　skill 目录：`E:\shiqi\MySkills\think-in-researcher`
- 定位：像一位有经验的研究者 / 导师一样，就「**怎么做科研**」给通用建议——如何读文献、选题、设计实验、
  写论文、作报告、投稿、回复审稿、管时间。用户是研究生、青年研究者、工程师。
- **收录标准（和前面三个学科不同，放宽）**：不要求顶级期刊、不要求同行评议。**书、博客、演讲、随笔、
  "Ten Simple Rules" 这类经验性指导都可以收录**——只要它逻辑自洽、宣称有用、与已有建议不冲突。
  但**不能编造**：每条必须能落到实处（DOI 或真实 URL 或 ISBN）。

## 主题表（`theme` 必须逐字用；"主题文件"是写作阶段要写的）

| 主题 | 主题文件 | 种子文献（作者 年份 —— 题目线索；凭记忆给，能搜就搜，搜不到换同主题别的） |
|---|---|---|
| 研究问题的表述 | `references/research-framing.md` | Booth 等 *The Craft of Research*（4th ed. 2016）；Mensh & Kording 2017 Ten simple rules for structuring papers（PLOS CB）；Whitesides 2004 Whitesides' group: writing a paper（Adv. Mater.）；Gopen & Swan 1990 The science of scientific writing（American Scientist）；Alley *The Craft of Scientific Writing*；Schimel *Writing Science* 2011 |
| 选题与研究品味 | `references/choosing-problems.md` | Hamming 1986 You and your research；Nielsen 2004 Principles of effective research；Steinhardt 2015 Research as a stochastic decision process；Karpathy 2016 A survival guide to a PhD；Schwarz 2008 The importance of stupidity in scientific research（J Cell Sci）；Might 2010 The illustrated guide to a Ph.D.；Graham 2010 The top idea in your mind；Tao "Advice on research and writing" |
| 读文献与综述 | `references/literature-reading.md` | Keshav 2007 How to read a paper（SIGCOMM CCR）；Pautasso 2013 Ten simple rules for writing a literature review（PLOS CB）；Adler & Van Doren *How to Read a Book* 1972；Webster & Watson 2002 Analyzing the past to prepare for the future（MIS Quarterly）；Bem 1995 Writing a review article for Psychological Bulletin；Booth 等 *The Craft of Research* |
| 研究设计与实验 | `references/research-design.md` | Kass 等 2016 Ten simple rules for effective statistical practice（PLOS CB）；Booth 等 *The Craft of Research*；Fisher *The Design of Experiments*（1935，可选）；"Ten Simple Rules for Designing …"类；Whitesides?；以及 research design 通用教材（如 Shadish, Cook & Campbell *Experimental and Quasi-Experimental Designs*）；"How to design a good experiment" 类博客 |
| 实验执行与复现 | `references/experiment-practice.md` | Sandve 等 2013 Ten simple rules for reproducible computational research（PLOS CB）；Perez-Riverol 等 2016 Ten simple rules for taking advantage of Git and GitHub（PLOS CB）；Karpathy 2019 A recipe for training neural networks；Wilkinson 等 2016 FAIR Guiding Principles（Scientific Data）；"Ten Simple Rules for the Care and Feeding of Scientific Data"；Pineau 等 2021 Improving reproducibility in machine learning research；Karpathy 2019 recipe |
| 论文写作 | `references/paper-writing.md` | Gopen & Swan 1990；Mensh & Kording 2017；Whitesides 2004；Schimel *Writing Science* 2011；Silvia *How to Write a Lot* 2018（或 2007）；Pinker *The Sense of Style* 2014；Strunk & White *The Elements of Style*；Becker *Writing for Social Scientists* 2007；Glasman-Deal *Science Research Writing* 2010；Day & Gastel *How to Write and Publish a Scientific Paper*；Peyton Jones How to write a great research paper；Widom Tips for Writing Technical Papers；Ernst How to write a paper |
| 语言与表达 | `references/plain-language.md` | Orwell 1946 Politics and the English Language（essay）；Pinker 2014 *The Sense of Style*；Strunk & White *The Elements of Style*；Gopen & Swan 1990；Schimel 2011；Sword 2012 *Stylish Academic Writing*（Harvard UP）；Plain English Campaign 指南；"A–Z of alternative words"；Manchester Academic Phrasebank |
| 图表与汇报 | `references/figures-and-talks.md` | Rougier 等 2014 Ten simple rules for better figures（PLOS CB）；Erren & Bourne 2007 Ten simple rules for a good poster presentation（PLOS CB）；Peyton Jones How to give a great research talk；"Ten Simple Rules for a Good Talk"类；Tufte *The Visual Display of Quantitative Information*；Doumont *Trees, Maps, and Theorems*（可选） |
| 审稿与回复 | `references/review-and-rebuttal.md` | Bourne & Korngreen 2006 Ten simple rules for reviewers（PLOS CB）；Noble 2017 Ten simple rules for writing a response to reviewers（PLOS CB）；Ernst How to review a paper；"Responding to reviewers" 类指南 |
| 科研习惯与生涯 | `references/research-life.md` | Silvia *How to Write a Lot*；Feibelman *A PhD Is Not Enough!* 2011；desJardins 1994 How to succeed in graduate school；Hamming 1986；Karpathy 2016；Schwarz 2008；Might 2010；"Ten Simple Rules for …"类（研究管理/导师关系/时间管理）；Tao 的 career advice；"The PhD Grind" 等 |

## 这个学科看世界的方式（骨架）

1. **研究 = 给一个具体问题找一个可验证的答案，不是做一个系统。**（Booth 等 *Craft of Research*；Mensh & Kording；Whitesides）
2. **先花 30 秒把研究讲清楚：背景 → 输入 → 方法 → 输出 → 评价。**（这是这个 skill 的招牌模板；见下）
3. **读文献是策略：读问题、读方法、读评价，按问题组织，不做搬运工。**（Keshav；Pautasso；Webster & Watson）
4. **一篇文章只讲一件事，段首句就是判断。**（Mensh & Kording；Gopen & Swan；Schimel）
5. **可信度来自对照、复现和预注册；每个数都要能溯源。**（Sandve；Kass 等；Pineau 等）
6. **科研是长期的、概率的、反馈驱动的过程——选题决定上限，品味靠积累。**（Hamming；Nielsen；Steinhardt）
7. **写作是给读者走的一条路；读者在一个时刻只知道你上一句说了什么。**（Gopen & Swan；Mensh & Kording）
8. **说人话，不写黑话和套话。** 工作稿和成稿分开；代码简洁明了、写作详略得当（摘要讲清贡献）、语言通俗易懂；没有套话黑话。（Pinker；Strunk & White；Orwell；Schimel；Sword）
8. **沟通是研究的一部分：讲不清 = 还没想清。**（Peyton Jones；Rougier 等）
9. **审稿是同行之间的对话，不是判决；先感谢、再回应、再改。**（Bourne & Korngreen；Noble）
10. **科研是有惯性的体力活：写作要按日程写，不靠灵感。**（Silvia *How to Write a Lot*）

## 招牌模板（写作阶段写进 SKILL.md，务必保留）

用户特别喜欢的「30 秒讲清自己的研究」：一段话，包含 **背景 / 输入 / 方法 / 输出 / 评价** 五个要素，
能独立地描述「我们做了什么」，也是 research proposal 的写作骨架（防止自己迷路）：

> 在【背景/场景】里，我们有【问题】。给定【输入】，我们提出【方法】，输出【产出】，用【评价方式】衡量它。

写法：填空式模板 + 一个完整示例 + 每格写不出来的诊断（哪一格写不出来，说明还没想清楚）。

## 学科特别提醒

- 这一类文献的“经典”很分散：书、个人博客、演讲、PLOS Computational Biology 的 "Ten Simple Rules" 系列是重镇。
- **PLOS Computational Biology 的 Ten Simple Rules 系列很多有 DOI**（Crossref 能搜到），例如：
  `Ten simple rules for structuring papers`、`Ten simple rules for better figures`、
  `Ten simple rules for reproducible computational research`、`Ten simple rules for writing a literature review`、
  `Ten simple rules for reviewers`、`Ten simple rules for writing a response to reviewers`、
  `Ten simple rules for a good poster presentation`、`Ten simple rules for effective statistical practice`、
  `Ten simple rules for taking advantage of Git and GitHub`。
- 书：优先 `find-book` 找有 DOI 的版本，没有就用 `add-manual --type book --isbn …`（ISBN 用 OpenLibrary 或
  Google Books 核对，或 Open Library 搜索页）。整本书的要点可以写宽一点（"全书的主张"）。
- 博客/网页：`add-manual --type web --authors "姓, 名" --year YYYY --title "…" --container "站点名" --url "…"`
  （`--date YYYY-MM-DD` 有就写；年份查不到就另选或注明）。
- 年份拿不准时宁可换一篇有明确年份的。不要为了凑一条去猜年份。
- 目标 35–55 条（不要更多，这是个轻量 skill）；9 个主题每个 4–8 条。
- 务必收：Booth 等 *The Craft of Research*、Mensh & Kording 2017、Whitesides 2004、Gopen & Swan 1990、
  Keshav 2007、Hamming 1986、Sandve 等 2013、Rougier 等 2014、Silvia *How to Write a Lot*、Noble 2017。
- 与已有的两个 companion skill 划界（它们不是文献，不用收录，但写作时会提及）：`coherence`（起承转合+总分总的写作/汇报骨架）、
  `rigor`（实验设计、数字溯源）。本 skill 是方法论视角，可引用它们作为「姊妹 skill」。
