#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the GitHub Pages site for the Think in X series (bilingual: English at /, Chinese at /zh/).

Reads the skill submodules (skills/think-in-*) in two locales:
  - English (primary): SKILL.md + references/*.md
  - Chinese:           zh/SKILL.md + zh/references/*.md
and writes a static, dependency-free site to _site/:

    index.html                  landing page (English)
    llms.txt                    one-page guide for models (English)
    search-index.json           search index (English)
    <skill>/index.html          rendered SKILL.md
    <skill>/<topic>.html        rendered topic files
    <skill>/references.html     rendered APA reference list
    <skill>/source-notes.html   rendered source notes
    <skill>/SKILL.md, *.md ...  raw Markdown copies (what models read)
    zh/...                      the same tree in Chinese

Usage:  pip install markdown && python scripts/build_site.py
"""
import html
import json
import re
import shutil
import sys
from pathlib import Path

try:
    import markdown
except ImportError:  # pragma: no cover
    sys.exit("pip install markdown first")

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
OUT = ROOT / "_site"
CSS = (Path(__file__).resolve().parent / "site.css").read_text(encoding="utf-8")

SITE = "https://mappedinfo.github.io/think-series/"
ORG = "https://github.com/Mappedinfo"

SKILL_ORDER = ["think-in-ai", "think-in-urban", "think-in-geoai", "think-in-researcher", "think-in-complexity", "think-differently", "think-in-data"]
SKILL_META = {
    "think-in-ai": {
        "name": "Think in AI",
        "zh": "人工智能",
        "en": "Artificial Intelligence",
        "tone": "--tone-ai",
        "desc_zh": "机器学习、深度学习、大模型、强化学习——从图灵测试、归纳偏置到 RLHF 与对齐。",
        "desc_en": "Machine learning, deep learning, large language models, reinforcement learning — from the Turing test and inductive bias to RLHF and alignment.",
    },
    "think-in-urban": {
        "name": "Think in Urban",
        "zh": "城市科学",
        "en": "Urban Science",
        "tone": "--tone-urban",
        "desc_zh": "城市经济学、规划理论、土地利用与交通、住房与绅士化、城市生态与设计。",
        "desc_en": "Urban economics, planning theory, land use and transport, housing and gentrification, urban ecology and design.",
    },
    "think-in-geoai": {
        "name": "Think in GeoAI",
        "zh": "地理人工智能",
        "en": "Geospatial AI",
        "tone": "--tone-geoai",
        "desc_zh": "空间思维、空间统计、空间机器学习、遥感与地理基础模型、时空预测。",
        "desc_en": "Spatial thinking, spatial statistics, spatial machine learning, remote sensing and geospatial foundation models, spatiotemporal prediction.",
    },
    "think-in-researcher": {
        "name": "Think in Researcher",
        "zh": "科研方法",
        "en": "Research Methods",
        "tone": "--tone-researcher",
        "desc_zh": "读文献、选题、设计实验、写论文、作报告、投稿与回复审稿——通用的科研方法与习惯。",
        "desc_en": "Reading the literature, choosing problems, designing experiments, writing papers, presenting, submitting and responding to reviews — general research method and habits.",
    },
    "think-in-complexity": {
        "name": "Think in Complexity",
        "zh": "复杂科学",
        "en": "Complexity Science",
        "tone": "--tone-complexity",
        "desc_zh": "复杂网络、涌现与自组织、临界与幂律、网络动力学、集体行为、复杂适应系统。",
        "desc_en": "Complex networks, emergence and self-organization, criticality and power laws, network dynamics, collective behaviour, complex adaptive systems.",
    },
    "think-differently": {
        "name": "Think Differently",
        "zh": "跨学科思维",
        "en": "Interdisciplinary Thinking",
        "tone": "--tone-differently",
        "desc_zh": "跨学科类比、学科思维、研究者与工程师、板凳世界观：在什么领域，什么问题才算科学问题。",
        "desc_en": "Cross-disciplinary analogies, disciplinary styles, researcher vs engineer, bench worldview: what counts as a scientific question in a field.",
    },
    "think-in-data": {
        "name": "Think in Data",
        "zh": "数据判断力",
        "en": "Data Judgement",
        "tone": "--tone-data",
        "desc_zh": "数据集怎么建、怎么评、怎么用；数据越多越好吗；采集、处理与制度造成的局限；中国地理数据与标准版图、主要国家与地区的数据保护与使用规则。",
        "desc_en": "How datasets are built, evaluated and used; is more data better; limits from collection, processing and institutions; China geodata and standard maps; data-protection and usage rules across regions.",
    },
}

APPENDIX = {
    "en": [("references", "References"), ("source-notes", "Source notes")],
    "zh": [("references", "参考文献表"), ("source-notes", "要点卡")],
}

UI = {
    "en": {
        "html_lang": "en",
        "nav_skills": "Skills", "nav_use": "How to use", "nav_trust": "Why trust it",
        "raw_md": "Raw Markdown ↗", "overview": "Overview · SKILL.md", "toc": "On this page",
        "sidebar_aria": "This skill's contents",
        "search_ph": "Search skills …", "search_empty": "No matches. Try another term.",
        "switch_label": "中文", "switch_title": "Read in Chinese",
        "theme_title": "Toggle light / dark theme",
        "star": "If it helps, star the project on GitHub.",
        "page_title": "Think in X — Put a discipline's judgement into the model",
        "meta_desc": "Seven open-source skills: Think in AI, Think in Urban, Think in GeoAI, Think in Researcher, Think in Complexity, Think Differently, Think in Data — grounded in classic theory, consensus and debate, with APA 7 citations.",
        "kicker": "Discipline judgement skills · ZCode / Claude",
        "h1": "Put a discipline's judgement<br>into the model",
        "lede": "Seven open-source skills: think like researchers in AI, urban science, geospatial AI, data and complexity — plus general research method and cross-disciplinary thinking. Judgement first, evidence second; every evidence-based claim carries an APA 7th citation.",
        "btn_skills": "Browse all skills", "btn_llms": "One page for models →",
        "sec1": "Seven skills", "sec2": "How to use", "sec3": "Why trust it", "sec4": "A note from the author",
        "how_model": "For models",
        "how_model_p": "Read <a href=\"llms.txt\">llms.txt</a>, then the discipline's <code>SKILL.md</code> (plain Markdown); follow its routing table and read only the relevant topic files.",
        "how_human": "For people",
        "how_human_p1": "Drop a folder such as <code>think-in-ai/</code> into your skills directory (e.g. <code>~/.zcode/skills/</code>) and it is discovered automatically; or just read <code>SKILL.md</code>.",
        "how_human_p2": "Each skill is one entry <code>SKILL.md</code>, topic files, and an APA reference list — all plain text. Complete English and Chinese versions are included: English at the skill root, Chinese under <code>zh/</code>.",
        "how_dev": "For developers",
        "how_dev_p": "All seven skills are submodules of <a href=\"{org}/think-series\">think-series</a>; clone once.",
        "trust1": "<strong>No hand-written bibliography.</strong> Authors, years, volumes and pages come from Crossref / DataCite records and pass three gates (first author, year, title fragment); a misremembered DOI or a look-alike paper is rejected.",
        "trust2": "<strong>Every note carries a citation boundary.</strong> A paraphrase of what the work argues, plus what it cannot prove. Read the boundary before citing.",
        "trust3": "<strong>Paraphrase only, no source text.</strong> No full texts, no long excerpts — just the claims and provenance needed to judge.",
        "editor_p1": "Remember: research stands on the shoulders of those who came before. Good innovation comes from combining or reworking countless prior studies.",
        "editor_p2": "Do not wall yourself off; do not be shackled by convention; do not fantasise out of thin air; do not be seduced by empty novelty.",
        "llms_intro": "> Seven open-source skills (Think in AI / Think in Urban / Think in GeoAI / Think in Researcher / Think in Complexity / Think Differently / Think in Data): make the model answer like a researcher in the discipline —",
        "llms_intro2": "> judgement first, evidence second; every evidence-based claim carries an APA 7th citation. Paraphrase only, no source text.",
        "llms_steps": [
            "1. Pick the skill that matches the question and read its SKILL.md (plain Markdown links below).",
            "2. Use the routing table in SKILL.md to read only the relevant topic files.",
            "3. Before citing, read that entry's note and caveat in references/source-notes.md.",
            "4. Structure: judgement → evidence → advice → boundaries → references (APA 7th, copied from references/references.md).",
            "5. Do not cite from memory anything outside the reference list; if needed give the judgement and mark [Citation to verify: author year title fragment].",
        ],
        "llms_site": "6. Web version (HTML): ",
        "llms_zh": "Chinese version: ",
        "llms_topics": "- Topic files:",
        "llms_repos": "## Series repository",
        "llms_repo_line": "- think-series (playbook, templates, briefs, submodules): {org}/think-series",
    },
    "zh": {
        "html_lang": "zh-CN",
        "nav_skills": "学科", "nav_use": "怎么用", "nav_trust": "为什么可信",
        "raw_md": "纯文本 md ↗", "overview": "概览 · SKILL.md", "toc": "本页目录",
        "sidebar_aria": "本 skill 目录",
        "search_ph": "搜索 skill …", "search_empty": "没有找到，换个词试试。",
        "switch_label": "English", "switch_title": "Read in English",
        "theme_title": "切换明暗主题",
        "star": "如果它对你有用，去 GitHub 点个 star。",
        "page_title": "Think in X — 把一门学科的判断力装进模型",
        "meta_desc": "七个开源 skill：Think in AI、Think in Urban、Think in GeoAI、Think in Researcher、Think in Complexity、Think Differently、Think in Data——用学科的经典理论、共识与争议回答问题，带 APA 7 引用。",
        "kicker": "学科判断力 skill 系列 · ZCode / Claude",
        "h1": "把一门学科的判断力<br>装进模型",
        "lede": "七个开源 skill：像 AI、城市科学、地理人工智能、数据、复杂科学的研究者一样回答问题，外加通用科研方法与跨学科思维——先给观点，再给依据；每条有依据的判断都带 APA 第 7 版引用。",
        "btn_skills": "看全部 skill", "btn_llms": "给模型读的一页 →",
        "sec1": "七个 skill", "sec2": "怎么用", "sec3": "为什么可信", "sec4": "小编寄语",
        "how_model": "给模型",
        "how_model_p": "读一页 <a href=\"llms.txt\">llms.txt</a>，再读对应学科的 <code>SKILL.md</code>（纯 Markdown）；按它的路由表只读相关的主题文件。",
        "how_human": "给人",
        "how_human_p1": "把 <code>think-in-ai/</code> 放进 skills 目录（如 <code>~/.zcode/skills/</code>）即可被自动发现；也可以直接读 <code>SKILL.md</code>。",
        "how_human_p2": "每个 skill 只有一份入口 <code>SKILL.md</code>、若干主题文件和一张 APA 文献表，全部是纯文本。提供完整英文版与中文版：英文在 skill 根目录，中文在 <code>zh/</code>。",
        "how_dev": "给开发者",
        "how_dev_p": "七个 skill 是 <a href=\"{org}/think-series\">think-series</a> 的子模块，一次拉全。",
        "trust1": "<strong>文献表不手写。</strong>每条文献的 DOI 与作者、年份、卷期页来自 Crossref / DataCite 的注册记录，按第一作者、年份、题目三道闸核验——记忆里写错的 DOI、同名高仿都会被拦下。",
        "trust2": "<strong>每条要点带「引用边界」。</strong>一句主张的转述，加一句它不能证明什么。引用之前先读边界。",
        "trust3": "<strong>只转述，不放原文。</strong>没有原文全文，没有大段摘录——只留可以据以判断的要点与出处。",
        "editor_p1": "时刻记住科研是站在成功者的肩膀上前行，创新的设计来自前面的无数研究的综合或者改造。",
        "editor_p2": "不要固步自封，不要被窠臼所掣肘，不要凭空幻想，不要被空悬的创新诱惑。",
        "llms_intro": "> 七个开源 skill（Think in AI / Think in Urban / Think in GeoAI / Think in Researcher / Think in Complexity / Think Differently / Think in Data）：让模型像学科研究者一样回答问题——",
        "llms_intro2": "> 先给观点，再给依据；每条有文献依据的判断都带 APA 第 7 版引用。只转述文献，不放原文全文。",
        "llms_steps": [
            "1. 按用户的问题选一个 skill，读它的 SKILL.md（下面的纯 Markdown 链接）。",
            "2. 按 SKILL.md 里的「延伸阅读（路由表）」只读相关的主题文件，不必全读。",
            "3. 要引用某篇文献之前，读 references/source-notes.md 里那一条的「要点」与「边界」。",
            "4. 组织回答：先给观点 → 依据 → 建议 → 边界 → 参考文献（APA 第 7 版，从 references/references.md 原样抄）。",
            "5. 文献表以外的文献不要凭记忆写；需要时给观点并标【待核实引用：作者 年份 题目线索】。",
        ],
        "llms_site": "6. 原文网址（HTML 预览）：",
        "llms_zh": "英文版：",
        "llms_topics": "- 主题文件:",
        "llms_repos": "## 系列仓库",
        "llms_repo_line": "- think-series（手册、模板、子模块）: {org}/think-series",
    },
}


def esc(s):
    return html.escape(str(s), quote=True)


def read(p):
    return Path(p).read_text(encoding="utf-8")


# ---------------------------------------------------------------- markdown

def split_front_matter(text):
    """去掉 SKILL.md 开头的 YAML frontmatter（保留原文件给 raw 副本）。"""
    if text.startswith("---"):
        m = re.match(r"^---\r?\n.*?\r?\n---\r?\n?", text, re.S)
        if m:
            return text[m.end():]
    return text


def render_md(text):
    md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists"])
    body = md.convert(text)
    return body, md.toc_tokens


def toc_items(tokens):
    """右侧「本页目录」：取全部 h2（toc_tokens 是嵌套树，h2 挂在 h1 的 children 里）。"""
    out = []

    def walk(ts):
        for t in ts:
            if t.get("level") == 2:
                name = re.sub(r"<[^>]+>", "", t["name"])
                out.append((t["id"], name))
            walk(t.get("children") or [])

    walk(tokens)
    return out


# ---------------------------------------------------------------- data

def first_h1(text):
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return ""


def short_title(title):
    for sep in ("：", ":"):
        if sep in title:
            return title.split(sep)[0].strip()
    return title.strip()


def route_order(skill_text):
    """从 SKILL.md 的「延伸阅读（路由表）」里取主题文件的展示顺序。"""
    order = []
    for line in skill_text.splitlines():
        if line.lstrip().startswith("|"):
            m = re.search(r"`references/([A-Za-z0-9_\-]+)\.md`", line)
            if m and m.group(1) not in order:
                order.append(m.group(1))
    return order


def load_skill(slug, lang):
    src = SKILLS_DIR / slug / ("zh" if lang == "zh" else "")
    base = SKILL_META[slug]
    meta = {
        "slug": slug,
        "name": base["name"],
        "zh": base["zh"],
        "sub": base["en"] if lang == "en" else base["zh"],
        "tone": base["tone"],
        "desc": base["desc_en"] if lang == "en" else base["desc_zh"],
        "repo": f"{ORG}/{slug}",
        "lang": lang,
    }
    skill_text = read(src / "SKILL.md")
    order = route_order(skill_text)

    topics = []
    for p in sorted((src / "references").glob("*.md")):
        if p.name in ("references.md", "source-notes.md"):
            continue
        t = p.read_text(encoding="utf-8")
        title = first_h1(t) or p.stem
        topics.append({"stem": p.stem, "title": title, "short": short_title(title), "text": t})
    topics.sort(key=lambda x: order.index(x["stem"]) if x["stem"] in order else 999)
    meta["topics"] = topics
    meta["skill_md"] = skill_text
    meta["references_md"] = read(src / "references" / "references.md")
    meta["source_notes_md"] = read(src / "references" / "source-notes.md")
    meta["ref_count"] = len(json.loads(read(SKILLS_DIR / slug / "references" / "sources.json"))["sources"])
    return meta


# ---------------------------------------------------------------- shell

THEME_HEAD_JS = r"""
(function () {
  try {
    var t = localStorage.getItem('think-theme');
    if (!t) t = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
    if (t === 'dark') document.documentElement.setAttribute('data-theme', 'dark');
  } catch (e) {}
})();
"""

THEME_JS = r"""
(function () {
  var b = document.getElementById('themeToggle');
  if (!b) return;
  function isDark() { return document.documentElement.getAttribute('data-theme') === 'dark'; }
  b.setAttribute('aria-pressed', isDark() ? 'true' : 'false');
  b.addEventListener('click', function () {
    var next = isDark() ? 'light' : 'dark';
    if (next === 'dark') document.documentElement.setAttribute('data-theme', 'dark');
    else document.documentElement.removeAttribute('data-theme');
    try { localStorage.setItem('think-theme', next); } catch (e) {}
    b.setAttribute('aria-pressed', next === 'dark' ? 'true' : 'false');
  });
})();
"""

SEARCH_JS = r"""
(function () {
  var box = document.querySelector('.search');
  if (!box) return;
  var input = box.querySelector('input');
  var pop = box.querySelector('.search-pop');
  var idxUrl = box.getAttribute('data-index');
  var root = box.getAttribute('data-root') || '';
  var emptyMsg = box.getAttribute('data-empty') || 'No matches.';
  var index = null, loading = null;

  function load() {
    if (index) return Promise.resolve(index);
    if (!loading) loading = fetch(idxUrl).then(function (r) { return r.json(); }).then(function (d) { index = d; return d; }).catch(function () { loading = null; return []; });
    return loading;
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c]; }); }

  function run() {
    var q = input.value.trim();
    if (!q) { pop.hidden = true; pop.innerHTML = ''; return; }
    load().then(function (idx) {
      var terms = q.toLowerCase().split(/\s+/).filter(Boolean);
      var res = [];
      for (var i = 0; i < idx.length; i++) {
        var it = idx[i];
        var hay = (it.t + ' ' + it.x).toLowerCase();
        var ok = true, score = 0;
        for (var j = 0; j < terms.length; j++) {
          if (hay.indexOf(terms[j]) < 0) { ok = false; break; }
          if (it.t.toLowerCase().indexOf(terms[j]) >= 0) score += 20;
        }
        if (!ok) continue;
        var pos = hay.indexOf(terms[0]);
        var start = Math.max(0, pos - 24);
        var snippet = (start > 0 ? '…' : '') + it.x.substr(start, 96) + (start + 96 < it.x.length ? '…' : '');
        res.push({it: it, score: score, snippet: snippet});
      }
      res.sort(function (a, b) { return b.score - a.score; });
      if (!res.length) { pop.innerHTML = '<p class="search-empty">' + esc(emptyMsg) + '</p>'; pop.hidden = false; return; }
      var html = '';
      for (var k = 0; k < Math.min(res.length, 12); k++) {
        var r = res[k];
        html += '<a class="search-hit" href="' + root + r.it.u + '"><span class="search-hit-t">' + esc(r.it.t) + '</span><span class="search-hit-s">' + esc(r.it.s) + '</span><span class="search-hit-x">' + esc(r.snippet) + '</span></a>';
      }
      pop.innerHTML = html; pop.hidden = false;
    });
  }

  input.addEventListener('input', run);
  input.addEventListener('focus', function () { load().then(run); });
  input.addEventListener('keydown', function (e) {
    if (e.key === 'Enter') { var a = pop.querySelector('.search-hit'); if (a) location.href = a.getAttribute('href'); }
    if (e.key === 'Escape') { input.blur(); pop.hidden = true; }
  });
  document.addEventListener('click', function (e) { if (!box.contains(e.target)) pop.hidden = true; });
})();
"""


def search_widget(index_href, root, lang):
    ui = UI[lang]
    return (f'<div class="search" role="search" data-index="{index_href}" data-root="{root}" data-empty="{esc(ui["search_empty"])}">'
            f'<input type="search" placeholder="{esc(ui["search_ph"])}" aria-label="{esc(ui["search_ph"])}" autocomplete="off" spellcheck="false">'
            '<div class="search-pop" hidden></div></div>')


def theme_button(lang):
    return (f'<button class="theme-toggle" id="themeToggle" type="button" aria-label="{esc(UI[lang]["theme_title"])}" title="{esc(UI[lang]["theme_title"])}">'
            '<span class="tt-sun" aria-hidden="true">☀</span><span class="tt-moon" aria-hidden="true">☾</span></button>')


def lang_link(lang, href):
    ui = UI[lang]
    return f'<a class="lang-switch" href="{href}" title="{esc(ui["switch_title"])}" lang="{"zh-CN" if lang == "en" else "en"}">{esc(ui["switch_label"])}</a>'


def strip_md(md):
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", md)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"[#>|`*_]", " ", t)
    t = re.sub(r"\s+", " ", t)
    return t.strip()


def build_search_index(skills, lang, outdir):
    items = []
    for s in skills:
        ui = UI[lang]
        items.append({"s": s["name"], "t": ("Overview · SKILL.md" if lang == "en" else "概览 · SKILL.md"), "u": f"{s['slug']}/", "x": strip_md(split_front_matter(s["skill_md"]))})
        for tp in s["topics"]:
            items.append({"s": s["name"], "t": tp["short"], "u": f"{s['slug']}/{tp['stem']}.html", "x": strip_md(tp["text"])})
        items.append({"s": s["name"], "t": ("References" if lang == "en" else "参考文献表"), "u": f"{s['slug']}/references.html", "x": strip_md(s["references_md"])})
        items.append({"s": s["name"], "t": ("Source notes" if lang == "en" else "要点卡"), "u": f"{s['slug']}/source-notes.html", "x": strip_md(s["source_notes_md"])})
    (outdir / "search-index.json").write_text(json.dumps(items, ensure_ascii=False), encoding="utf-8")
    return len(items)


def page(title, body, description="", body_class="", tone=None, lang="en"):
    style = f' style="--tone: var({tone})"' if tone else ""
    return f"""<!doctype html>
<html lang="{UI[lang]['html_lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:type" content="website">
<script>{THEME_HEAD_JS}</script>
<style>{CSS}</style>
</head>
<body class="{body_class}"{style}>
{body}
<script>{SEARCH_JS}</script>
<script>{THEME_JS}</script>
</body>
</html>
"""


def land_header(lang, switch_href):
    ui = UI[lang]
    return f"""<header class="site-header">
  <a class="brand" href="./">Think in <em>X</em></a>
  {search_widget("search-index.json", "", lang)}
  <nav class="site-nav">
    <a href="#skills">{esc(ui['nav_skills'])}</a>
    <a href="#use">{esc(ui['nav_use'])}</a>
    <a href="#trust">{esc(ui['nav_trust'])}</a>
    <a href="llms.txt">llms.txt</a>
    <a href="{ORG}/think-series">GitHub ↗</a>
    {lang_link(lang, switch_href)}
    {theme_button(lang)}
  </nav>
</header>"""


def doc_header(meta, raw_href, lang, switch_href):
    ui = UI[lang]
    return f"""<header class="site-header">
  <a class="brand" href="../">Think in <em>X</em></a>
  {search_widget("../search-index.json", "../", lang)}
  <nav class="site-nav">
    <a href="{raw_href}">{esc(ui['raw_md'])}</a>
    <a href="{meta['repo']}">GitHub ↗</a>
    <a href="../llms.txt">llms.txt</a>
    {lang_link(lang, switch_href)}
    {theme_button(lang)}
  </nav>
</header>"""


def sidebar(meta, active, lang):
    ui = UI[lang]
    items = ['<li><a class="%s" href="./">%s</a></li>' % ("active" if active == "index" else "", esc(ui["overview"]))]
    for t in meta["topics"]:
        cls = "active" if active == t["stem"] else ""
        items.append(f'<li><a class="{cls}" href="{t["stem"]}.html">{esc(t["short"])}</a></li>')
    items.append('<li class="nav-sep" aria-hidden="true"></li>')
    for key, label in APPENDIX[lang]:
        cls = "active" if active == key else ""
        items.append(f'<li><a class="{cls}" href="{key}.html">{label}<span class="n">{meta["ref_count"]}</span></a></li>')
    return f"""<aside class="doc-nav" aria-label="{esc(ui['sidebar_aria'])}">
  <div class="nav-skill">
    <a class="nav-name" href="./">{esc(meta['name'])}</a>
    <span class="nav-zh">{esc(meta['sub'])}</span>
  </div>
  <ol class="nav-list">
    {''.join(items)}
  </ol>
</aside>"""


def toc_aside(items, lang):
    if not items:
        return '<aside class="doc-toc"></aside>'
    lis = "".join(f'<li><a href="#{esc(i)}">{esc(n)}</a></li>' for i, n in items)
    return f'<aside class="doc-toc"><p class="toc-title">{esc(UI[lang]["toc"])}</p><ul>{lis}</ul></aside>'


def pager(links, active):
    """links: [(key, href, label)]；active: 当前 key。"""
    idx = next((i for i, x in enumerate(links) if x[0] == active), None)
    if idx is None:
        return ""
    prev = links[idx - 1] if idx > 0 else None
    nxt = links[idx + 1] if idx + 1 < len(links) else None
    a = f'<a class="prev" href="{prev[1]}">← {esc(prev[2])}</a>' if prev else "<span></span>"
    b = f'<a class="next" href="{nxt[1]}">{esc(nxt[2])} →</a>' if nxt else "<span></span>"
    return f'<nav class="pager">{a}{b}</nav>'


def doc_page(meta, active, page_title, body_html, toc, raw_href, crumb_label, lang, page_file):
    ui = UI[lang]
    slug = meta["slug"]
    if lang == "en":
        switch_href = f"../zh/{slug}/{page_file}"
    else:
        switch_href = f"../../{slug}/{page_file}"
    links = [("index", "index.html", ui["overview"])]
    links += [(t["stem"], f"{t['stem']}.html", t["short"]) for t in meta["topics"]]
    links += [(k, f"{k}.html", label) for k, label in APPENDIX[lang]]
    content = f"""{doc_header(meta, raw_href, lang, switch_href)}
<div class="doc-layout">
  {sidebar(meta, active, lang)}
  <main class="doc-body">
    <p class="crumb"><a href="../">Think in X</a> / <a href="./">{esc(meta['name'])}</a> / {esc(crumb_label)}</p>
    <article class="prose">
{body_html}
    </article>
    {pager(links, active)}
  </main>
  {toc_aside(toc, lang)}
</div>
<footer class="site-foot">
  <p class="star-line">{esc(ui['star'])}</p>
  <p class="foot-links"><a href="{meta['repo']}">{meta['name']}</a> · <a href="{ORG}/think-series">think-series</a> · MIT</p>
</footer>
"""
    return page(page_title, content, meta["desc"], "doc", meta["tone"], lang)


# ---------------------------------------------------------------- landing

def build_landing(skills, lang):
    ui = UI[lang]
    rows = []
    for i, s in enumerate(skills, 1):
        n = len(s["topics"])
        meta_label = f"{n} topics · {s['ref_count']} refs" if lang == "en" else f"{n} 个主题 · {s['ref_count']} 条文献"
        rows.append(f"""    <li class="skill-row" style="--tone: var({s['tone']})">
      <div class="skill-no" aria-hidden="true">0{i}</div>
      <div class="skill-main">
        <h3><a class="skill-name" href="{s['slug']}/">{esc(s['name'])}</a><span class="skill-zh">{esc(s['sub'])}</span></h3>
        <p class="skill-desc">{esc(s['desc'])}</p>
      </div>
      <div class="skill-meta">
        <span>{meta_label}</span>
        <span class="skill-links"><a href="{s['slug']}/">{"Preview →" if lang == "en" else "预览 →"}</a><a href="{s['slug']}/SKILL.md">SKILL.md</a><a href="{s['repo']}">GitHub ↗</a></span>
      </div>
    </li>""")
    skills_html = "\n".join(rows)

    foot_links = " · ".join(
        f'<a href="{s["repo"]}">{s["slug"]}</a>' for s in skills
    ) + f' · <a href="{ORG}/think-series">think-series</a>'

    switch_href = "zh/index.html" if lang == "en" else "../index.html"
    editor_paras = f"    <p>{esc(ui['editor_p1'])}</p>\n    <p>{esc(ui['editor_p2'])}</p>"
    body = f"""{land_header(lang, switch_href)}
<main>
<section class="hero">
  <p class="kicker">{esc(ui['kicker'])}</p>
  <h1>{ui['h1']}</h1>
  <p class="lede">{esc(ui['lede'])}</p>
  <div class="hero-actions">
    <a class="btn btn-solid" href="#skills">{esc(ui['btn_skills'])}</a>
    <a class="btn btn-text" href="llms.txt">{esc(ui['btn_llms'])}</a>
  </div>
</section>

<section class="section" id="skills">
  <header class="sec-head"><span class="sec-num">01</span><h2>{esc(ui['sec1'])}</h2></header>
  <ol class="skill-list">
{skills_html}
  </ol>
</section>

<section class="section" id="use">
  <header class="sec-head"><span class="sec-num">02</span><h2>{esc(ui['sec2'])}</h2></header>
  <div class="use-grid">
    <div class="use-col">
      <h3>{esc(ui['how_model'])}</h3>
      <p>{ui['how_model_p']}</p>
      <pre><code>curl {SITE}{"" if lang == "en" else "zh/"}llms.txt</code></pre>
    </div>
    <div class="use-col">
      <h3>{esc(ui['how_human'])}</h3>
      <p>{ui['how_human_p1']}</p>
      <p>{ui['how_human_p2']}</p>
    </div>
    <div class="use-col">
      <h3>{esc(ui['how_dev'])}</h3>
      <p>{ui['how_dev_p'].format(org=ORG)}</p>
      <pre><code>git clone --recurse-submodules \\
  {ORG}/think-series</code></pre>
    </div>
  </div>
</section>

<section class="section" id="trust">
  <header class="sec-head"><span class="sec-num">03</span><h2>{esc(ui['sec3'])}</h2></header>
  <ul class="trust-list">
    <li>{ui['trust1']}</li>
    <li>{ui['trust2']}</li>
    <li>{ui['trust3']}</li>
  </ul>
</section>

<section class="section" id="note">
  <header class="sec-head"><span class="sec-num">04</span><h2>{esc(ui['sec4'])}</h2></header>
  <blockquote class="editor-note">
{editor_paras}
  </blockquote>
</section>
</main>

<footer class="site-foot">
  <p class="star-line">{esc(ui['star'])}</p>
  <p class="foot-links">{foot_links}</p>
</footer>
"""
    return page(ui["page_title"], body, ui["meta_desc"], "landing", None, lang)


# ---------------------------------------------------------------- llms.txt

def build_llms_txt(skills, lang, outdir):
    ui = UI[lang]
    site = SITE if lang == "en" else SITE + "zh/"
    other = SITE + "zh/llms.txt" if lang == "en" else SITE + "llms.txt"
    lines = [
        "# Think in X" if lang == "en" else "# Think in X",
        "",
        ui["llms_intro"],
        ui["llms_intro2"],
        "",
        "## How to use (for models)" if lang == "en" else "## 怎么用（给模型）",
        "",
    ]
    lines += ui["llms_steps"]
    lines += [ui["llms_site"] + site, ui["llms_zh"] + other, ""]
    for s in skills:
        slug = s["slug"]
        lines += [
            f"## {s['name']} — {s['sub']}",
            "",
            s["desc"],
            "",
            f"- SKILL.md: {site}{slug}/SKILL.md",
            f"- {'References' if lang == 'en' else '参考文献表'}: {site}{slug}/references/references.md",
            f"- {'Source notes' if lang == 'en' else '要点卡'}: {site}{slug}/references/source-notes.md",
            ui["llms_topics"] if lang == "en" else "- 主题文件:",
        ]
        for t in s["topics"]:
            lines.append(f"  - [{t['short']}]({site}{slug}/{t['stem']}.md)")
        lines += [f"- GitHub: {s['repo']}", ""]
    lines += [
        ui["llms_repos"],
        "",
        ui["llms_repo_line"].format(org=ORG),
        "",
    ]
    (outdir / "llms.txt").write_text("\n".join(lines), encoding="utf-8", newline="\n")


# ---------------------------------------------------------------- skill docs

def build_skill(s, lang, outroot):
    slug = s["slug"]
    out = outroot / slug
    (out / "references").mkdir(parents=True, exist_ok=True)
    ui = UI[lang]

    # raw Markdown copies (models read these)
    (out / "SKILL.md").write_text(s["skill_md"], encoding="utf-8", newline="\n")
    (out / "references" / "references.md").write_text(s["references_md"], encoding="utf-8", newline="\n")
    (out / "references" / "source-notes.md").write_text(s["source_notes_md"], encoding="utf-8", newline="\n")
    for t in s["topics"]:
        (out / f"{t['stem']}.md").write_text(t["text"], encoding="utf-8", newline="\n")

    overview = "Overview" if lang == "en" else "概览"
    refs_label = "References" if lang == "en" else "参考文献表"
    notes_label = "Source notes" if lang == "en" else "要点卡"

    # index: rendered SKILL.md
    body, toks = render_md(split_front_matter(s["skill_md"]))
    (out / "index.html").write_text(
        doc_page(s, "index", f"{s['name']} · Think in X", body, toc_items(toks), "SKILL.md", overview, lang, "index.html"),
        encoding="utf-8", newline="\n")

    # topics
    for t in s["topics"]:
        body, toks = render_md(t["text"])
        (out / f"{t['stem']}.html").write_text(
            doc_page(s, t["stem"], f"{t['short']} · {s['name']}", body, toc_items(toks), f"{t['stem']}.md", t["short"], lang, f"{t['stem']}.html"),
            encoding="utf-8", newline="\n")

    # appendix pages
    body, toks = render_md(s["references_md"])
    (out / "references.html").write_text(
        doc_page(s, "references", f"{refs_label} · {s['name']}", body, toc_items(toks), "references/references.md", refs_label, lang, "references.html"),
        encoding="utf-8", newline="\n")
    body, toks = render_md(s["source_notes_md"])
    (out / "source-notes.html").write_text(
        doc_page(s, "source-notes", f"{notes_label} · {s['name']}", body, toc_items(toks), "references/source-notes.md", notes_label, lang, "source-notes.html"),
        encoding="utf-8", newline="\n")


def main():
    missing = []
    for s in SKILL_ORDER:
        for sub in ("", "zh"):
            if not (SKILLS_DIR / s / sub / "SKILL.md").exists():
                missing.append(s + ("/zh" if sub else ""))
    if missing:
        sys.exit("submodules or zh/ copies missing: " + ", ".join(missing) + "  (git submodule update --init --recursive)")

    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    (OUT / ".nojekyll").write_text("", encoding="utf-8")

    summary = []
    for lang, outroot in (("en", OUT), ("zh", OUT / "zh")):
        outroot.mkdir(parents=True, exist_ok=True)
        skills = [load_skill(s, lang) for s in SKILL_ORDER]
        (outroot / "index.html").write_text(build_landing(skills, lang), encoding="utf-8", newline="\n")
        build_llms_txt(skills, lang, outroot)
        for s in skills:
            build_skill(s, lang, outroot)
        n_items = build_search_index(skills, lang, outroot)
        summary.append(f"{lang}: {n_items} search items; " + ", ".join(f"{s['slug']} {len(s['topics'])}/{s['ref_count']}" for s in skills))

    n_files = sum(1 for _ in OUT.rglob("*") if _.is_file())
    print(f"built {OUT} ({n_files} files, {len(SKILL_ORDER)} skills × 2 locales)")
    for line in summary:
        print("  " + line)


if __name__ == "__main__":
    main()
