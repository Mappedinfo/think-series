# think-series

[Think in X](https://github.com/Mappedinfo) 系列（`think-in-ai`、`think-in-urban`、`think-in-geoai`、`think-in-researcher`、`think-in-complexity`）的制作手册与工具。

一个「Think in X」skill = 一个学科的内行判断力：用学科的经典理论、共识与争议回答问题，给观点、建议、学科常识、
常见做法，每条有依据的判断都带 APA 第 7 版引用。只转述文献，不放原文全文。
（`think-in-researcher` 是通用科研方法：读文献、选题、设计实验、写作、汇报、审稿——来源是书、博客、演讲与经验文章。）

## 在线预览

**站点：<https://mappedinfo.github.io/think-series/>**

| 入口 | 链接 |
|---|---|
| 首页（五个 skill 索引） | <https://mappedinfo.github.io/think-series/> |
| 给模型读的一页（`llms.txt`） | <https://mappedinfo.github.io/think-series/llms.txt> |
| Think in AI | <https://mappedinfo.github.io/think-series/think-in-ai/> · [SKILL.md](https://mappedinfo.github.io/think-series/think-in-ai/SKILL.md) |
| Think in Urban | <https://mappedinfo.github.io/think-series/think-in-urban/> · [SKILL.md](https://mappedinfo.github.io/think-series/think-in-urban/SKILL.md) |
| Think in GeoAI | <https://mappedinfo.github.io/think-series/think-in-geoai/> · [SKILL.md](https://mappedinfo.github.io/think-series/think-in-geoai/SKILL.md) |
| Think in Researcher | <https://mappedinfo.github.io/think-series/think-in-researcher/> · [SKILL.md](https://mappedinfo.github.io/think-series/think-in-researcher/SKILL.md) |
| Think in Complexity | <https://mappedinfo.github.io/think-series/think-in-complexity/> · [SKILL.md](https://mappedinfo.github.io/think-series/think-in-complexity/SKILL.md) |

站点由 GitHub Actions 从 `skills/` 下的五个子模块自动构建：push 到 `main`、手动触发、每周定时都会
把子模块更新到最新后重建（`scripts/build_site.py` → `_site/` → GitHub Pages）。
每个 skill 既有 HTML 预览（`<skill>/index.html` + 各主题 `.html`），也有纯 Markdown（`<skill>/SKILL.md`、`<skill>/<topic>.md`、
`<skill>/references/*.md`）给模型直接读。

## 内容

| 路径 | 说明 |
|---|---|
| `skills/` | 五个 skill 仓库的 **git 子模块**：`think-in-ai`、`think-in-urban`、`think-in-geoai`、`think-in-researcher`、`think-in-complexity` |
| `scripts/build_site.py` + `site.css` | 站点构建：读子模块 → 生成 `_site/`（HTML 预览 + llms.txt + 纯 Markdown 副本） |
| `.github/workflows/pages.yml` | GitHub Pages：构建、部署、同步子模块 |
| `PLAYBOOK.md` | 制作流程、为什么文献表不能手写、引用格式约定、踩过的坑 |
| `templates/` | 简报模板：`BRIEF-canon.md` / `BRIEF-write.md`（共用）+ `*-NEW.md`（新学科空模板） |
| `briefs/` | 各 skill 的简报存档（新学科照它写） |
| `discover.py` | 按主题用 OpenAlex 找高被引候选（复用 paper-radar 的 `fetch_openalex.py`） |
| `discovery/` | 三个学科的候选清单 |
| `plans/` | 文献入库的 plan JSON（审计留痕） |

## 本地构建

```bash
git clone --recurse-submodules https://github.com/Mappedinfo/think-series
cd think-series
pip install markdown
python scripts/build_site.py       # 生成 _site/
```

## 加一个新学科

1. 复制 `templates/BRIEF-canon-NEW.md` 与 `BRIEF-write-NEW.md`，填学科主题表与世界观骨架；
2. 在 `discover.py` 的 `PLAN` 里加一个 channel，运行它拿到候选清单；
3. 按 `PLAYBOOK.md` 的「制作流程」走：建正典 → 写作 → 补缺口 → 校验 → 试跑；
4. 建仓库 → `git submodule add ../think-in-<new>.git skills/think-in-<new>` → 在 `scripts/build_site.py` 的
   `SKILL_ORDER` / `SKILL_META` 里加一项。

## 小编寄语

> 时刻记住科研是站在成功者的肩膀上前行，创新的设计来自前面的无数研究的综合或者改造，不要固步自封，不要被窠臼所掣肘，不要凭空幻想，不要被空悬的创新诱惑。

## License

MIT
