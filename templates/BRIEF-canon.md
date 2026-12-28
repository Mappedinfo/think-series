# 正典简报（三个学科共用）：为「Think in X」建立经核实的经典文献正典

## 产出

在 skill 目录 `E:\shiqi\MySkills\<skill>\` 下，最终要有：

- `references/sources.json`——文献清单，唯一事实来源（只通过脚本写入）
- `references/references.md`——APA 第 7 版参考文献表（`build` 生成，不手改）
- `references/source-notes.md`——按主题分组的要点卡（`build` 生成，不手改）

每条文献 = 注册元数据（Crossref / DataCite）+ 主题 + 你写的要点 `note` + 引用边界 `caveat`。
后面的写作阶段只会引用这里的文献，所以**漏掉一篇经典，后面就写不了那个观点**；选得准比选得多重要。

## 为什么这么麻烦

实测过：模型记忆里的 DOI 会指向一篇完全无关的论文；按标题检索会把"Attention is all you need"解析到 2025 年的同名转载。
所以文献表不手写，只走脚本：检索 → 三道闸（第一作者姓、年份 ±1、题目片段）→ 入库。
**不要为了"先加上"而放宽闸门**（改年份去迁就错误候选、把 expect 写成两个词）。对不上就是没找到：换检索词，或走 DOI / 手工条目。

## 工具（都在 skill 目录下运行；Windows + Git Bash）

```
S="python -I scripts/build_references.py"
$S search "Batty 2008 size scale shape of cities" -n 5     # Crossref 检索，看候选
$S add-batch plan.json                                      # 主力：一次加几十条
$S add DOI --author Batty --year 2008 --expect "..." --theme "..." --note "..." [--caveat "..."]
$S note ID --theme/--note/--caveat                           # 改要点
$S fix ID --title "..." | --container "..." | --page "..." | --year N   # 修注册元数据里的小错
$S show DOI                                                  # 完整元数据 + 摘要
$S find-book "The image of the city" Lynch 1960              # OpenAlex 查书有没有 DOI 版
$S list | $S build | $S check | $S remove ID
```

`add-batch` 的 JSON 数组，每条三选一：

```json
[
  {"q": "Batty 2008 The size scale and shape of cities Science", "author": "Batty", "year": 2008,
   "expect": "size, scale, and shape of cities", "theme": "城市作为复杂系统",
   "note": "城市是多维标度体：……", "caveat": "基于截面数据，不是因果识别"},
  {"doi": "10.48550/arXiv.1706.03762", "author": "Vaswani", "year": 2017, "expect": "attention is all you need", "theme": "…", "note": "…"},
  {"manual": {"type": "book", "authors": "Jacobs, Jane", "year": 1961, "title": "The death and life of great American cities",
              "publisher": "Random House", "isbn": "9780679741954"}, "author": "Jacobs", "theme": "…", "note": "…"}
]
```

- `q` 写"第一作者姓 + 年份 + 题目里的实词"；`expect` 用题目里**独特**的片段（太短会放过同名高仿）。
- `manual.type` 可选 `book | edited-book | book-chapter | proceedings-article | report | web`；必须给 `isbn` 或 `url`。
  - proceedings-article：`container`（论文集名）、`volume`、`page`、`publisher`、`url`（官方 proceedings 页面）。
  - web：`url`、`container`（站点名）、`date`（YYYY-MM-DD）。
  - 机构作者用 `orgs`；编者用 `editors`；报告编号用 `number`。机构缩写用条目顶层的 `cite_as`。
- 通过的打印 `[OK]` + APA 行；拒绝的打印原因和最近候选，并写回 `plan.json.rejected.json`。

paper-fetch（可选，读摘要 / 开放获取全文）：

```
"C:/Users/Admin/.qoder/skills/paper-fetch-skill-repo/.venv/Scripts/paper-fetch.exe" --query "<DOI>" --format json --no-download --asset-profile none --max-tokens 1500 --output -
```

只传 **DOI**（按标题它会张冠李戴）。只用于读内容，不用它决定条目；不要去掉 `--no-download`，不要保存文件。
先用 `show` 看摘要（Crossref + OpenAlex），不够再用 paper-fetch；整个任务别超过 15 次。

## 选什么

- 目标 65–85 条（AI 可到 95），每个主题 6–12 条；主题名**必须**逐字用学科简报里的主题表。
- 四类搭配：奠基性论文 / 实证标杆 / 权威综述（含 Handbook 章节）/ 教科书或专著。每个主题至少一本教科书或综述。
- 版本：有期刊版不引预印本。NeurIPS / ICML / ICLR / CVPR 等，Crossref 有 DOI 就用 DOI；没有的用 arXiv 的 DataCite DOI
  （`10.48550/arXiv.<id>`，年份按 arXiv 版）或 `manual` + 官方 proceedings URL。书先 `find-book`，有 DOI 用 DOI，没有用 `manual` + ISBN。
- 候选清单 `.build/discovery/<channel>.md` 是 OpenAlex 按被引量找的参考，用来查漏，不必照单全收——里面有偏题的。
- 不收：非英文文献（领域公认的中文经典除外，极少）、来源不可靠的、内容你完全不确定的。

## note / caveat 怎么写

- `note`：中文，1–3 句，**转述这篇主张什么**，写成能直接支撑正文观点的句子，不是"本文研究了……"。
  - 好：Batty (2008)——城市是多维标度体，面积、人口与内部密度之间遵循可预测的标度关系，城市形态是自下而上竞争空间的结果。
  - 差：Batty (2008)——研究了城市的规模、尺度和形态。
- `caveat`：这篇**不能**被拿去证明什么——范围限制、方法局限、常见误引。没有就留空。
- 只转述，不摘录；不要复制摘要原句。
- 不确定内容：先看摘要；仍不确定就在 caveat 里如实写"要点据摘要与通识，未核全文"。**宁可写不确定，不要编。**

## 流程

1. 读候选清单和学科简报 → 写 `.build/plan-<channel>.json`。分 2–3 批，每批 25–35 条。
2. `$S add-batch .build/plan-<channel>-1.json`，逐行看输出。每条 `[OK]` 都瞄一眼 APA 行：
   - 专有名词被小写（detroit → Detroit）、卷页缺失、年份不对 → `fix`；
   - 抓到了会议摘要 / 转载版而不是正文 → `remove`，用正确 DOI 重加；
   - 作者里出现机构或乱码 → `show` 看原始记录，必要时 `fix` 或放弃。
3. 拒绝的：看候选。是正确论文但年份差 >1（转载版）→ 不要改年份硬过；用 arXiv DOI 或 `manual`。
   确实找不到就换同主题的另一篇经典，并记进最终报告。
4. `$S build` → `$S list` 看主题分布 → `$S check`（此时还没有 SKILL.md，只会列"未被引用"，正常）。
5. 最终报告（给主 agent）：每主题条数；全部手工条目及其核对依据（ISBN / URL）；标了"未核全文"的条目；
   放弃的经典及原因；用 `fix` 修过的条目。

## 硬规则

- 只在 `E:\shiqi\MySkills\<skill>\references\` 和 `E:\shiqi\MySkills\.build\` 下写文件；不改 `scripts/`，不动别的 skill。
- `sources.json` 只通过脚本改。
- 不把摘要、全文段落存进 skill 目录。
