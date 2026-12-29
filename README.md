<div align="center">

<img src="docs/banner.svg" alt="Think in X — Put a discipline's judgement into the model" width="100%">

**Put a discipline's judgement into the model.**

Language / 语言：**English** · [中文](README.zh.md)

Three entry points: [**Website (EN)**](https://mappedinfo.github.io/think-series/) · [**中文站**](https://mappedinfo.github.io/think-series/zh/) · [**One page for models `llms.txt`**](https://mappedinfo.github.io/think-series/llms.txt) · [**Playbook**](PLAYBOOK.md)

[![Pages](https://img.shields.io/badge/pages-mappedinfo.github.io%2Fthink--series-8c2f1b?style=flat-square)](https://mappedinfo.github.io/think-series/)
[![llms.txt](https://img.shields.io/badge/llms.txt-for%20models-2e4d6b?style=flat-square)](https://mappedinfo.github.io/think-series/llms.txt)
[![skills](https://img.shields.io/badge/skills-7%20live-5a3b6e?style=flat-square)](https://mappedinfo.github.io/think-series/)
![references](https://img.shields.io/badge/verified%20references-707-1a5a63?style=flat-square)
![i18n](https://img.shields.io/badge/i18n-English%20%7C%20%E4%B8%AD%E6%96%87-8a4a1c?style=flat-square)
![theme](https://img.shields.io/badge/theme-light%20%7C%20dark-5a3b6e?style=flat-square)
[![license](https://img.shields.io/badge/license-MIT-2d5c44?style=flat-square)](LICENSE)

</div>

---

A **Think in X** is one discipline's **insider judgement**, packed into a skill folder.
It does not give you a textbook summary; it gives you judgement: first the claim (a judgement sentence), then the basis (classic theory + literature), then actionable advice, and finally the boundaries.
Every evidence-based claim carries an **APA 7th edition** citation; only paraphrase, never the full source text.

> **English primary / bilingual**: every skill's root directory is the **English main version** (`SKILL.md`, `references/*.md`, `README.md`), with the complete Chinese version under `zh/`. `build_references.py` generates both English and Chinese `references.md` / `source-notes.md` and checks citations in both locales. The website defaults to English, with a top-right **English / 中文** switch and a **light / dark** theme switch.

| What's in a skill folder | For whom |
|---|---|
| **`SKILL.md`** — how the discipline sees the world · core concepts · common misconceptions · common practice · how to answer · citation rules · routing table | Model: read this first (English primary; Chinese in `zh/SKILL.md`) |
| **`references/<topic>.md`** — 9–13 topic files: core claims / how to use when giving advice / common misconceptions / controversies and frontiers / citation boundaries | Model: read only the topics selected by the routing table (Chinese in `zh/references/`) |
| **`references/references.md`** — APA 7th reference list; every DOI resolvable | Model: copy entries verbatim at the end of an answer |
| **`references/source-notes.md`** — source notes: short citation → paraphrase of the claim → citation boundary | Check before citing |
| **`scripts/build_references.py`** — add references, verify, build, and bilingual `check` | Maintainers |

## 📚 The skills

| # | Skill | What it covers | Topics | Refs | Entry |
|---|---|:---|---:|---:|:---|
| 01 | **Think in AI** | Machine learning · Deep learning · LLMs · Reinforcement learning | 9 | 105 | [Preview](https://mappedinfo.github.io/think-series/think-in-ai/) · [SKILL.md](https://mappedinfo.github.io/think-series/think-in-ai/SKILL.md) |
| 02 | **Think in Urban** | Urban economics · Planning theory · Land use & transport · Housing & gentrification | 12 | 108 | [Preview](https://mappedinfo.github.io/think-series/think-in-urban/) · [SKILL.md](https://mappedinfo.github.io/think-series/think-in-urban/SKILL.md) |
| 03 | **Think in GeoAI** | Spatial thinking · Spatial statistics · Spatial ML · Remote sensing foundation models | 11 | 121 | [Preview](https://mappedinfo.github.io/think-series/think-in-geoai/) · [SKILL.md](https://mappedinfo.github.io/think-series/think-in-geoai/SKILL.md) |
| 04 | **Think in Researcher** | Literature · Choosing problems · Designing experiments · Writing · Presenting · Peer review · Terminology, dialogue, method necessity, first principles | 12 | 70 | [Preview](https://mappedinfo.github.io/think-series/think-in-researcher/) · [SKILL.md](https://mappedinfo.github.io/think-series/think-in-researcher/SKILL.md) |
| 05 | **Think in Complexity** | Complex networks · Emergence · Criticality · Network dynamics · Collective behaviour | 12 | 109 | [Preview](https://mappedinfo.github.io/think-series/think-in-complexity/) · [SKILL.md](https://mappedinfo.github.io/think-series/think-in-complexity/SKILL.md) |
| 06 | **Think Differently** | Cross-disciplinary analogies · Researcher vs engineer · Bench worldview | 10 | 70 | [Preview](https://mappedinfo.github.io/think-series/think-differently/) · [SKILL.md](https://mappedinfo.github.io/think-series/think-differently/SKILL.md) |
| 07 | **Think in Data** | Dataset construction · Evaluation · Use · Is more data better? · Data protection & usage rules | 13 | 124 | [Preview](https://mappedinfo.github.io/think-series/think-in-data/) · [SKILL.md](https://mappedinfo.github.io/think-series/think-in-data/SKILL.md) |

> **Research paradigms and discipline maps**: every skill ships `references/research-paradigms.md` (with a one-screen overview in `SKILL.md`): dominant paradigms, research frameworks, typical workflow, common data, common methods, data processing and evaluation metrics; the detailed analysis lives in the 7 `research-map-*` notes on GIStudioNote.

## 🚀 How to use

**For models** — read `llms.txt`, which explains what to read, in what order, and how to cite:

```bash
curl -s https://mappedinfo.github.io/think-series/llms.txt
```

**For people** — open the [website](https://mappedinfo.github.io/think-series/); any skill is a three-column document (left: contents, middle: body, right: on this page).
To install locally, drop a folder such as `think-in-ai/` into your ZCode skills directory (e.g. `~/.zcode/skills/`) and it is discovered automatically.

**For developers** — all seven skills are git submodules; clone them in one go:

```bash
git clone --recurse-submodules https://github.com/Mappedinfo/think-series
```

## 📖 Knowledge base: GIStudioNote

Think gives **method and judgement** (the operating style); [**GIStudioNote**](https://notes.gistudio.xyz/) gives **deeper explanation** (concepts, derivations, cases).
Each `SKILL.md` has a "Knowledge base: GIStudioNote" section linking to the matching notes; GIStudioNote's [Think section](https://notes.gistudio.xyz/think/index) links back.

| Skill | GIStudioNote entry points |
|---|---|
| Think in AI | [AI](https://notes.gistudio.xyz/ai/index) · [LLM](https://notes.gistudio.xyz/ai/llm/index) · [DL](https://notes.gistudio.xyz/dl/index) · [RL](https://notes.gistudio.xyz/rl/index) |
| Think in Urban | [Philosophy & urban science](https://notes.gistudio.xyz/philosophy/index) · [City, Territory, Planet reading guide](https://notes.gistudio.xyz/reading/city-territory-planet-critical-urban-theory) |
| Think in GeoAI | [GeoAI & autonomous geospatial intelligence](https://notes.gistudio.xyz/ai/geoai/index) · [Awesome Autonomous GeoAI](https://notes.gistudio.xyz/awesome-autonomous-geoai/index) · [Graph](https://notes.gistudio.xyz/graph/index) |
| Think in Researcher | [Writing & research communication](https://notes.gistudio.xyz/writing/index) · [NSFC](https://notes.gistudio.xyz/nsfc/index) |
| Think in Complexity | [Complexity](https://notes.gistudio.xyz/philosophy/complexity) · [Emergence](https://notes.gistudio.xyz/philosophy/emergence) |
| Think Differently | [Philosophy & urban science: 20 concepts](https://notes.gistudio.xyz/philosophy/index) · [Research Philosophy](https://notes.gistudio.xyz/awesome-autonomous-geoai/research-philosophy) |
| Think in Data | [Data & spatial analysis](https://notes.gistudio.xyz/data/index) · [Think in Data section](https://notes.gistudio.xyz/think/think-in-data) |

> Note: GIStudioNote is a personal garden of notes; it may be outdated, limited in explanatory depth, or contain errors. Use it cautiously and verify key claims against primary sources.

## 🔬 Why trust it

- **No hand-written bibliography.** For every reference, the DOI, authors, year, volume/issue/pages come from Crossref / DataCite registry records and pass three gates (first author · year · title fragment) — misremembered DOIs and look-alike papers are rejected; books and web pages without a DOI must provide an ISBN or a working URL.
- **Every note has a citation boundary.** A paraphrase of the claim, plus what it cannot prove — read the boundary before citing.
- **Paraphrase only, no source text.** No full texts, no long excerpts; only the claims and provenance you need to judge.
- **Machine-checkable.** `python scripts/build_references.py check` maps every in-text citation back to the reference list: zero unresolved citations and zero warnings, in both English and Chinese, is the bar.

## ⚙️ How a reference enters the library

```mermaid
flowchart LR
    A["Discipline brief<br>theme table · worldview · seed references"] --> B["Find candidates<br>Crossref · DataCite · ISBN · URL"]
    B --> C{"Three gates<br>first author · year · title"}
    C -->|"pass"| D["add → sources.json"]
    C -->|"reject"| B
    D --> E["build → references.md + source-notes.md"]
    E --> F["Writers → SKILL.md + topic files"]
    F --> G{"check<br>citations ↔ reference list"}
    G -->|"unresolved"| F
    G -->|"0 unresolved"| H["GitHub Pages<br>HTML previews · llms.txt · raw Markdown"]
```

## 🗂 Repository layout

```text
think-series/
├── skills/                    # git submodules: think-in-ai · urban · geoai · researcher · complexity · differently · data (English at root, Chinese under zh/)
├── scripts/
│   ├── build_site.py          # read submodules (EN + zh/) → generate _site/ and _site/zh/ (HTML + bilingual llms.txt + raw Markdown copies)
│   └── site.css
├── .github/workflows/pages.yml # build · deploy · weekly submodule sync and rebuild
├── docs/banner.svg            # banner
├── PLAYBOOK.md                # playbook: workflow, conventions, pitfalls
├── templates/                 # BRIEF-canon / BRIEF-write templates (shared + blank for new disciplines)
├── briefs/                    # archived briefs for each skill
├── discovery/ · plans/        # candidate lists · reference ingestion plans
├── README.md                  # English (default)
└── README.zh.md               # Chinese
```

## ➕ Adding a new skill

1. Copy `templates/BRIEF-canon-NEW.md` and `BRIEF-write-NEW.md`, fill in the discipline's theme table and worldview skeleton, and save them under `briefs/`;
2. Add a channel to `PLAN` in `discover.py` and run it to collect highly cited candidates (for gap-finding);
3. Follow the "Workflow" section in `PLAYBOOK.md`: build the canon → write → fill gaps → `check` → trial runs;
4. Create the repository → `git submodule add ../think-in-<new>.git skills/think-in-<new>` → add an entry to `SKILL_ORDER` / `SKILL_META` in `scripts/build_site.py`.

## ⭐ Star

If it helps you, give it a **star** on GitHub — the most direct support for the people who curate these references.

## A note from the author

> Remember: research stands on the shoulders of those who came before. Good innovation comes from combining or reworking countless prior studies. Do not wall yourself off; do not be shackled by convention; do not fantasise out of thin air; do not be seduced by empty novelty.

## License

MIT
