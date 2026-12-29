<div align="center">

<img src="docs/banner.svg" alt="Think in X — 把一门学科的判断力装进模型" width="100%">

**把一门学科的判断力装进模型。**

语言 / Language：[English](README.md) · **中文**

三条入口：[**在线站点（English）**](https://mappedinfo.github.io/think-series/) · [**中文站**](https://mappedinfo.github.io/think-series/zh/) · [**给模型读的一页 `llms.txt`**](https://mappedinfo.github.io/think-series/llms.txt) · [**制作手册**](PLAYBOOK.md)

[![Pages](https://img.shields.io/badge/pages-mappedinfo.github.io%2Fthink--series-8c2f1b?style=flat-square)](https://mappedinfo.github.io/think-series/)
[![llms.txt](https://img.shields.io/badge/llms.txt-for%20models-2e4d6b?style=flat-square)](https://mappedinfo.github.io/think-series/llms.txt)
[![skills](https://img.shields.io/badge/skills-7%20live-5a3b6e?style=flat-square)](https://mappedinfo.github.io/think-series/)
![references](https://img.shields.io/badge/verified%20references-707-1a5a63?style=flat-square)
![i18n](https://img.shields.io/badge/i18n-English%20%7C%20%E4%B8%AD%E6%96%87-8a4a1c?style=flat-square)
![theme](https://img.shields.io/badge/theme-light%20%7C%20dark-5a3b6e?style=flat-square)
[![license](https://img.shields.io/badge/license-MIT-2d5c44?style=flat-square)](LICENSE)

</div>

---

一个 **Think in X** = 一门学科的**内行判断力**，装进一个 skill 文件夹。
它不给你科普，它给判断：先给观点（判断句），再给依据（经典理论 + 文献），再给可操作的建议，最后说边界。
每条有依据的判断都带 **APA 第 7 版**引用；只转述文献，不放原文全文。

> **English primary / 双语**：每个 skill 的根目录是**英文主版**（`SKILL.md`、`references/*.md`、`README.md`），完整中文版在 `zh/`；`build_references.py` 同时生成英文与中文的 `references.md` / `source-notes.md` 并分别核对引用。站点默认英文，右上角可切换 **English / 中文**，并可切换 **明 / 暗**主题。

| 文件夹里的东西 | 给谁 |
|---|---|
| **`SKILL.md`** — 学科看世界的方式 · 核心概念 · 常见误区 · 常见做法 · 回答流程 · 引用规则 · 路由表 | 模型：先读这个（English primary；中文在 `zh/SKILL.md`） |
| **`references/<topic>.md`** — 9–13 个主题文件：核心观点 / 给建议时怎么用 / 常见误区 / 争议与前沿 / 引用边界 | 模型：按路由表挑着读（中文在 `zh/references/`） |
| **`references/references.md`** — APA 第 7 版文献表，每条 DOI 可解析 | 模型：文末照原样抄 |
| **`references/source-notes.md`** — 要点卡：短引用 → 主张转述 → 引用边界 | 引用之前先查这里 |
| **`scripts/build_references.py`** — 文献入库、生成、双语核对（`check`） | 维护者 |

## 📚 Skill 全景

| # | Skill | 它是什么 | 主题 | 文献 | 入口 |
|---|---|:---|---:|---:|:---|
| 01 | **Think in AI** | 机器学习 · 深度学习 · 大模型 · 强化学习 | 9 | 105 | [预览](https://mappedinfo.github.io/think-series/think-in-ai/) · [SKILL.md](https://mappedinfo.github.io/think-series/think-in-ai/SKILL.md) |
| 02 | **Think in Urban** | 城市经济学 · 规划理论 · 交通与土地 · 住房与绅士化 | 12 | 108 | [预览](https://mappedinfo.github.io/think-series/think-in-urban/) · [SKILL.md](https://mappedinfo.github.io/think-series/think-in-urban/SKILL.md) |
| 03 | **Think in GeoAI** | 空间思维 · 空间统计 · 空间机器学习 · 遥感基础模型 | 11 | 121 | [预览](https://mappedinfo.github.io/think-series/think-in-geoai/) · [SKILL.md](https://mappedinfo.github.io/think-series/think-in-geoai/SKILL.md) |
| 04 | **Think in Researcher** | 读文献 · 选题 · 设计实验 · 写论文 · 作报告 · 审稿 · 术语/对话/方法必要性/第一性原理 | 12 | 70 | [预览](https://mappedinfo.github.io/think-series/think-in-researcher/) · [SKILL.md](https://mappedinfo.github.io/think-series/think-in-researcher/SKILL.md) |
| 05 | **Think in Complexity** | 复杂网络 · 涌现 · 临界 · 网络动力学 · 集体行为 | 12 | 109 | [预览](https://mappedinfo.github.io/think-series/think-in-complexity/) · [SKILL.md](https://mappedinfo.github.io/think-series/think-in-complexity/SKILL.md) |
| 06 | **Think Differently** | 跨学科类比 · 研究者 vs 工程师 · 板凳世界观 | 10 | 70 | [预览](https://mappedinfo.github.io/think-series/think-differently/) · [SKILL.md](https://mappedinfo.github.io/think-series/think-differently/SKILL.md) |
| 07 | **Think in Data** | 数据集构建 · 评价 · 使用 · 数据越多越好吗 · 数据保护与使用规则 | 13 | 124 | [预览](https://mappedinfo.github.io/think-series/think-in-data/) · [SKILL.md](https://mappedinfo.github.io/think-series/think-in-data/SKILL.md) |

> **研究范式与学科地图**：每个 skill 都带 `references/research-paradigms.md`（SKILL.md 里有一屏速览）：主导范式、研究框架、典型流程、常用数据、常用方法、数据处理与评价指标；详细解析在 GIStudioNote 的 7 篇 `research-map-*` 笔记。

## 🚀 怎么用

**给模型** —— 读一页 `llms.txt`，它说清该读什么、按什么顺序读、引用怎么写：

```bash
curl -s https://mappedinfo.github.io/think-series/llms.txt
```

**给人** —— 打开 [站点首页](https://mappedinfo.github.io/think-series/)，点开任意一个 skill 就是三栏文档（左：目录，中：正文，右：本页目录）；
想装进本机，把 `think-in-ai/` 这类目录放进 ZCode 的 skills 目录（如 `~/.zcode/skills/`）即可自动发现。

**给开发者** —— 七个 skill 都是子模块，一次拉全：

```bash
git clone --recurse-submodules https://github.com/Mappedinfo/think-series
```

## 📖 知识底座：GIStudioNote

Think 给**方法论与判断**（操作风格）；[**GIStudioNote**](https://notes.gistudio.xyz/) 给**更深的讲解**（概念、推导、案例）。
每个 `SKILL.md` 的「知识底座：GIStudioNote」一节链到对应笔记；GIStudioNote 的 [Think 专区](https://notes.gistudio.xyz/think/index) 再链回来。

| Skill | GIStudioNote 的对应入口 |
|---|---|
| Think in AI | [AI](https://notes.gistudio.xyz/ai/index) · [LLM](https://notes.gistudio.xyz/ai/llm/index) · [DL](https://notes.gistudio.xyz/dl/index) · [RL](https://notes.gistudio.xyz/rl/index) |
| Think in Urban | [哲学与城市科学](https://notes.gistudio.xyz/philosophy/index) · [《城市，地域，星球》导读](https://notes.gistudio.xyz/reading/city-territory-planet-critical-urban-theory) |
| Think in GeoAI | [GeoAI 与自主地理智能](https://notes.gistudio.xyz/ai/geoai/index) · [Awesome Autonomous GeoAI](https://notes.gistudio.xyz/awesome-autonomous-geoai/index) · [Graph](https://notes.gistudio.xyz/graph/index) |
| Think in Researcher | [写作与科研表达](https://notes.gistudio.xyz/writing/index) · [NSFC](https://notes.gistudio.xyz/nsfc/index) |
| Think in Complexity | [复杂性](https://notes.gistudio.xyz/philosophy/complexity) · [涌现](https://notes.gistudio.xyz/philosophy/emergence) |
| Think in Differently | [哲学与城市科学：20 个概念](https://notes.gistudio.xyz/philosophy/index) · [Research Philosophy](https://notes.gistudio.xyz/awesome-autonomous-geoai/research-philosophy) |
| Think in Data | [数据与空间分析](https://notes.gistudio.xyz/data/index) · [Think in Data 专区](https://notes.gistudio.xyz/think/think-in-data) |

> 注意：GIStudioNote 为个人维护的笔记，可能存在更新不及时、解释能力有限或错误；请谨慎使用，关键论点请回到原始文献自行求证。

## 🔬 为什么可信

- **文献表不手写。** 每条文献的 DOI、作者、年份、卷期页取自 Crossref / DataCite 的注册记录，按「第一作者 · 年份 · 题目」三道闸核验——记忆里写错的 DOI、同名高仿都会被拦下；没有 DOI 的书与网页必须给出 ISBN 或可访问的 URL。
- **每条要点带「引用边界」。** 一句主张的转述，加一句它不能证明什么——引用之前先读边界。
- **只转述，不放原文。** 没有原文全文，没有大段摘录；只留可以据以判断的要点与出处。
- **可机检。** `python scripts/build_references.py check` 把每个正文引用对回文献表：未落实的引用为 0、零警告，才算完。

## ⚙️ 一条文献怎么进的库

```mermaid
flowchart LR
    A["学科简报<br>主题表 · 世界观 · 种子文献"] --> B["检索候选<br>Crossref · DataCite · ISBN · URL"]
    B --> C{"三道闸<br>第一作者 · 年份 · 题目"}
    C -->|"过"| D["add → sources.json"]
    C -->|"拒"| B
    D --> E["build → references.md + source-notes.md"]
    E --> F["写作者 → SKILL.md + 主题文件"]
    F --> G{"check<br>引文 ↔ 文献表"}
    G -->|"未落实"| F
    G -->|"0 未落实"| H["GitHub Pages<br>HTML 预览 · llms.txt · 纯 Markdown"]
```

## 🗂 仓库结构

```text
think-series/
├── skills/                    # git 子模块：think-in-ai · urban · geoai · researcher · complexity · differently · data（根目录英文，zh/ 中文）
├── scripts/
│   ├── build_site.py          # 读子模块（EN + zh/）→ 生成 _site/ 与 _site/zh/（HTML + 双语 llms.txt + 纯 Markdown 副本）
│   └── site.css
├── .github/workflows/pages.yml # 构建 · 部署 · 每周把子模块同步到最新后重建
├── docs/banner.svg            # 本页横幅
├── PLAYBOOK.md                # 制作手册：流程、约定、踩过的坑
├── templates/                 # BRIEF-canon / BRIEF-write 模板（共用 + 新学科空模板）
├── briefs/                    # 各 skill 的简报存档
├── discovery/ · plans/        # 候选清单 · 文献入库 plan
└── README.md
```

## ➕ 加一个新 skill

1. 复制 `templates/BRIEF-canon-NEW.md` 与 `BRIEF-write-NEW.md`，填学科主题表与世界观骨架 → 存进 `briefs/`；
2. 在 `discover.py` 的 `PLAN` 里加一个 channel，运行它拿到高被引候选（查漏）；
3. 按 `PLAYBOOK.md` 的「制作流程」走：建正典 → 写作 → 补缺口 → `check` → 试跑；
4. 建仓库 → `git submodule add ../think-in-<new>.git skills/think-in-<new>` → 在 `scripts/build_site.py` 的 `SKILL_ORDER` / `SKILL_META` 里加一项。

## ⭐ Star

如果它对你有用，去 GitHub 点个 **star** —— 这是对整理这些文献的人最直接的支持。

## 小编寄语

> 时刻记住科研是站在成功者的肩膀上前行，创新的设计来自前面的无数研究的综合或者改造，不要固步自封，不要被窠臼所掣肘，不要凭空幻想，不要被空悬的创新诱惑。

## License

MIT
