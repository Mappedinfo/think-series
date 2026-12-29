# Think in X 系列：制作手册

一个「Think in X」skill = 一个学科的内行判断力：用户问到这个学科的事，模型用学科的经典理论、共识与争议来回答——
给观点、建议、学科常识、常见做法，每条有依据的判断都带 APA 第 7 版引用，文末列参考文献。不放原文全文，只转述。

已建成七个：

| skill | 主题数 | 文献 | 文件 |
|---|---|---|---|
| `think-in-ai` | 9 | 105 | SKILL.md EN 200 / zh 244 行 + 9 个主题文件（含研究范式与学科地图） |
| `think-in-urban` | 12 | 108 | SKILL.md EN 306 / zh 306 行 + 12 个主题文件（含研究范式与学科地图） |
| `think-in-geoai` | 11 | 121 | SKILL.md EN 347 / zh 266 行 + 11 个主题文件（含研究范式与学科地图） |
| `think-in-researcher` | 12 | 70 | SKILL.md EN 257 / zh 312 行 + 12 个主题文件（科研通用方法 + 术语/对话/方法必要性/第一性原理的可核验判断 + 研究范式与学科地图；来源是书/论文/博客/演讲，口径较宽） |
| `think-in-complexity` | 12 | 109 | SKILL.md EN 213 / zh 269 行 + 12 个主题文件（含研究范式与学科地图） |
| `think-differently` | 10 | 70 | SKILL.md EN 341 / zh 269 行 + 10 个主题文件（跨学科 · 跨领域 · 跨角色 + 研究范式与学科地图；来源是书/论文/随笔） |
| `think-in-data` | 13 | 124 | SKILL.md EN 246 / zh 320 行 + 13 个主题文件（数据思维/构建/评价/使用/局限 + 研究范式与学科地图；AI、城市、地理与中国数据规范；科研、网络、伦理；中国与英美日港数据保护与使用规则） |

## 双语（i18n）约定（English primary）

- 每个 skill 的**根目录是英文主版**：`SKILL.md`、`README.md`、`references/<topic>.md`、`references/source-notes.md`、`references/references.md`。
- 完整中文版在 `zh/`：`zh/SKILL.md`、`zh/README.md`、`zh/references/<topic>.md`，以及 build 生成的中文 `references.md` / `source-notes.md`。
- `references/sources.json` 是唯一事实来源：每条含中文字段 `note` / `caveat`（以及主题）与英文字段 `note_en` / `caveat_en` / `theme_en` 等；`build` 同时生成两种语言的参考文献表与要点卡；`check` 分别扫描英文与中文正文，两边都要 0 未落实、0 警告、引用覆盖全部条目。
- think-in-data 的中国官方文件有英文 `cite_as_en` / `title_en` / `authors_en` / `container_en`：`MNR (2023)`、`(State Council, 2015)`（仅括号形式）、`NPCSC (2017)`、`PIPL (2021)`、`DSL (2021)`。
- 网站：英文在根路径 `/`，中文在 `/zh/`；页面右上角提供语言切换（`中文` / `English`）与明暗主题切换（localStorage 记忆，默认跟随系统 `prefers-color-scheme`）；搜索索引与 `llms.txt` 也按双语生成。

## 目录约定

```
MySkills/
├── .env                      OPENALEX_API_KEY（本地密钥，不提交）
├── .gitignore                .env / .build/ / __pycache__/
├── think-in-<x>/             一个 skill 一个目录，自包含
│   ├── SKILL.md              ≤ 320 行（frontmatter 的 description 是触发信号）
│   ├── references/
│   │   ├── <主题>.md          主题文件，每个 ≤ 170 行
│   │   ├── sources.json      文献清单（唯一事实来源，只经脚本写入）
│   │   ├── references.md     APA 参考文献表（build 生成，不手改）
│   │   └── source-notes.md   要点卡：短引用 → 主张转述 → 引用边界（build 生成）
│   └── scripts/build_references.py
└── think-series/
    ├── PLAYBOOK.md           本手册
    ├── discover.py           OpenAlex 按主题找高被引候选
    ├── templates/            BRIEF-canon.md / BRIEF-write.md（共用）+ *-NEW.md（新学科空模板）
    ├── briefs/               三个学科的简报存档（照它写新学科）
    ├── plans/                文献入库的 plan JSON（审计留痕）
    └── discovery/            候选清单（md）
```

## 制作流程（一个新的学科，按顺序走）

1. **定主题表**：8–11 个主题（每个对应一个主题文件）+ 每个主题 8–15 条种子文献。填 `templates/BRIEF-canon-NEW.md`
   的学科部分，存成 `briefs/BRIEF-canon-<channel>.md`。同时写下「这个学科看世界的方式」10 条左右的判断句骨架
   ——它是写作阶段 SKILL.md 和全部主题文件的骨架。
2. **找候选**：在 `think-series/` 编辑 `discover.py` 的 PLAN，运行 `python -I discover.py`，输出 `discovery/<channel>.md`。
   只是查漏参考（OpenAlex 按被引排序，有偏题的）。
3. **建正典（一个 agent）**：按 `templates/BRIEF-canon.md` 的流程走。plan JSON → `add-batch` → 处理被拒的 → `build` → `check`。
   目标 70–110 条；每个主题 6–12 条；四类搭配（奠基论文 / 实证标杆 / 权威综述 / 教科书）。
4. **写 skill（3–4 个写作者并行）**：按 `templates/BRIEF-write.md` + 学科简报。A 写 SKILL.md + 2 个主题；
   其余各自 3–4 个主题。写完各自跑 `check`，把【待核实引用】和"未被正文引用"清零或处理掉。
5. **补正典缺口**：写作者标出的【待核实引用】、或者"表内无文献"的经典，由协调者 `search`/`add` 补进正典 →
   `build` → 把正文占位换成正式引用。写作阶段发现的缺文献是真实的缺口信号，补上。
6. **全量校验**：每个 skill：`python -I scripts/build_references.py check`（全引用、零警告）→ `check --online`
   （只剩 ISBN-only 的老书"未核实"，属预期）。
7. **审读**：抽查观点是否忠于原文献（对照 `source-notes.md`）、有没有大段复述、触发描述是否会漏触发。
8. **试跑**：用 2–3 个真实问题（口语、不说学科名）看回答质量，再改。

## 为什么文献表不能手写

实测过的翻车（全部真实发生）：

- 模型记忆里的 DOI 真实存在，但指向一篇完全无关的论文（Batty 2008 → 一篇免疫学论文）。
- 记忆里的 Gender Shades DOI 指向同届会议的另一篇论文（三道闸拦下）。
- 按标题检索会把经典标题解析到同名的高仿：paper-fetch 把 "Attention is all you need" 解析成 2025 年的一篇 Springer 章节。
- Crossref 里排前面的可能是某仓储的转载版（作者相同、题目相同、年份不同）。
- Urban 正典 agent 自述："模型记忆的 DOI 约一半是错的"。

所以只走脚本：**找候选（paper-fetch / search / OpenAlex）→ 三道闸（第一作者姓、年份 ±1、题目片段）→ build → check**。
三道闸不许放宽；对不上就是没找到，换检索词或走 DOI / arXiv DataCite DOI / 手工条目（带 ISBN 或 URL）。

## 引用格式约定（build 自动处理）

- APA 第 7 版。**同一作者同一年份的多篇，全部带字母**（2001a / 2001b；Wei et al. 2022a / 2022b）。
  改字母后要同步改正文里对应的引用（搜索 `Author, YYYY` / `Author (YYYY)`）。
- 年份以注册记录为准（Crossref / DataCite）；预印本按 arXiv 注册年份（Kipf & Welling 2016、Manzo et al. 2023 等）。
- 手工条目只用于没有 DOI 的书、论文集、报告、网页；必须有 ISBN 或可访问的 URL。
- 手工条目字段：`authors`（"姓, 名 | 姓, 名"）、`orgs`（机构作者）、`editors`、`container`、`volume`、`issue`、
  `page`、`publisher`、`edition`、`number`、`date`、`original`（原著年份）、`cite_as`（机构缩写）。

## 工具分工

| 工具 | 用途 | 注意 |
|---|---|---|
| `scripts/build_references.py` | 入库、生成、核对 | 子命令：search / find-book / show / add / add-batch / note / fix / add-manual / list / remove / build / check |
| paper-fetch（`~/.qoder/skills/paper-fetch-skill-repo/.venv/Scripts/paper-fetch.exe`） | 读摘要 / 开放获取全文 | 只传 DOI；带 `--no-download --asset-profile none`；不保存文件 |
| paper-radar 的 `fetch_openalex.py` | 被 `discover.py` 导入（`get` / `slim`） | 它的标题过滤正则写死了强化学习，不能直接跑它本身 |
| OpenAlex API key | `.env` 的 `OPENALEX_API_KEY`；`build_references.py` 和 `discover.py` 自动读 | 匿名跑会被 429 |

## 踩过的坑（脚本已修）

- **作者名里有 and**：`Hägerstrand` 被当成"两位作者"误报。已改成 `and` 仅独立成词才算。
- **小品词大小写**：`Le Corbusier` 的 `Le` 大写匹配不上 `le`。引用正则已加 IGNORECASE。
- **名称（四位年份）**：`Chinchilla（2022）` 这类非引用会被当引用查表报错。写作者写年份时放进句子里。
- **占位符正则**：`[^\]]*` 不认全角 `】`，相邻两条占位被并成一条。已改为 `[^\]】]*`。
- **模板字面量**：引用规则里的「【待核实引用：作者 年份 题目线索】」被当占位误报。已排除。
- **版次**：`edition-number=1` 曾渲染成 `(1th ed.)`。已修（第 1 版不标，2 起用 2nd/3rd 正确序数）。
- **全大写作者**：Crossref 偶有 `MILLER`、`SWEENEY`。`smart_case` 自动转。`B.M.` 连写缩写已能拆成 `B. M.`。
- **标题问号**：以 `?` 结尾的标题不再多加句点；斜体书名句点放斜体内。已修。
- **编著没有作者**：`build` 曾报"字段缺失"。已修（有编辑器即可）。
- **同年份后缀**：原只给第二篇以后的加字母（2022 / 2022b）不符合 APA 7。已改成全组加（2022a / 2022b）。
- **`fix` 缺字段**：已补 `--authors` `--editors` `--original` `--edition`。

## 其他经验

- **并发**：这轮用 deepseek-flash 时 6 个写作者能同时跑；early 用 glm-5.4 时只能 2 个 agent（"进行中的请求过多"）。
  启动失败就等一个跑完再重试；也可以用 SendMessage 恢复同一个 agent。
- **长输出失控**：一次生成几百行以上中文表格时，后半段可能变成乱码。简报和文件都拆小；写完 `grep` 扫一遍。
- **OpenAlex**：`type` 过滤值和 Crossref 不同（没有 `monograph` / `edited-book`）；同一本书不同版次年份不同，
  别按精确年份过滤（`find-book` 已改为按年份接近度排序）。
- **Git Bash 显示**：中文在管道里显示成乱码是终端编码问题，文件本身是 UTF-8（用 `python -I` + `reconfigure(encoding='utf-8')` 看）。
- **Zotero**：本地 API 默认关着；要读用户的文献库得先在 Zotero 设置里打开。这次没用 Zotero 的库，但用户的库里有 Hansen 1959、Ceder & Israeli 1998 等。
- **paper-fetch** 按标题会张冠李戴，只传 DOI。
