# think-series

[Think in X](https://github.com/Mappedinfo) 系列（`think-in-ai`、`think-in-urban`、`think-in-geoai`）的制作手册与工具。

一个「Think in X」skill = 一个学科的内行判断力：用学科的经典理论、共识与争议回答问题，给观点、建议、学科常识、
常见做法，每条有依据的判断都带 APA 第 7 版引用。只转述文献，不放原文全文。

## 内容

| 路径 | 说明 |
|---|---|
| `PLAYBOOK.md` | 制作流程、为什么文献表不能手写、引用格式约定、踩过的坑 |
| `templates/` | 简报模板：`BRIEF-canon.md` / `BRIEF-write.md`（共用）+ `*-NEW.md`（新学科空模板） |
| `briefs/` | 三个学科的简报存档（新学科照它写） |
| `discover.py` | 按主题用 OpenAlex 找高被引候选（复用 paper-radar 的 `fetch_openalex.py`） |
| `discovery/` | 三个学科的候选清单 |
| `plans/` | 文献入库的 plan JSON（审计留痕） |

## 加一个新学科

1. 复制 `templates/BRIEF-canon-NEW.md` 与 `BRIEF-write-NEW.md`，填学科主题表与世界观骨架；
2. 在 `discover.py` 的 `PLAN` 里加一个 channel，运行它拿到候选清单；
3. 按 `PLAYBOOK.md` 的「制作流程」走：建正典 → 写作 → 补缺口 → 校验 → 试跑。

## License

MIT
