#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the GitHub Pages site for the Think in X series.

Reads the three skill submodules (skills/think-in-{ai,urban,geoai}) and writes a
static, dependency-free site to _site/:

    index.html                  landing page (series catalogue)
    llms.txt                    one-page guide for models (plain Markdown)
    <skill>/index.html          rendered SKILL.md
    <skill>/<topic>.html        rendered topic files
    <skill>/references.html     rendered APA reference list
    <skill>/source-notes.html   rendered source notes
    <skill>/SKILL.md, *.md ...  raw Markdown copies (what models read)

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
        "tone": "--tone-ai",
        "desc": "机器学习、深度学习、大模型、强化学习——从图灵测试、归纳偏置到 RLHF 与对齐。",
    },
    "think-in-urban": {
        "name": "Think in Urban",
        "zh": "城市科学",
        "tone": "--tone-urban",
        "desc": "城市经济学、规划理论、土地利用与交通、住房与绅士化、城市生态与设计。",
    },
    "think-in-geoai": {
        "name": "Think in GeoAI",
        "zh": "地理人工智能",
        "tone": "--tone-geoai",
        "desc": "空间思维、空间统计、空间机器学习、遥感与地理基础模型、时空预测。",
    },
    "think-in-researcher": {
        "name": "Think in Researcher",
        "zh": "科研方法",
        "tone": "--tone-researcher",
        "desc": "读文献、选题、设计实验、写论文、作报告、投稿与回复审稿——通用的科研方法与习惯。",
    },
    "think-in-complexity": {
        "name": "Think in Complexity",
        "zh": "复杂科学",
        "tone": "--tone-complexity",
        "desc": "复杂网络、涌现与自组织、临界与幂律、网络动力学、集体行为、复杂适应系统。",
    },
    "think-differently": {
        "name": "Think Differently",
        "zh": "跨学科思维",
        "tone": "--tone-differently",
        "desc": "跨学科类比、学科思维、研究者与工程师、板凳世界观：在什么领域，什么问题才算科学问题。",
    },
    "think-in-data": {
        "name": "Think in Data",
        "zh": "数据判断力",
        "tone": "--tone-data",
        "desc": "数据集怎么建、怎么评、怎么用；数据越多越好吗；采集、处理与制度造成的局限；中国地理数据与标准版图、主要国家与地区的数据保护与使用规则。",
    },
}

APPENDIX = [("references", "参考文献表"), ("source-notes", "要点卡")]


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


def load_skill(slug):
    src = SKILLS_DIR / slug
    meta = dict(SKILL_META[slug])
    meta["slug"] = slug
    meta["repo"] = f"{ORG}/{slug}"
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
    meta["ref_count"] = len(json.loads(read(src / "references" / "sources.json"))["sources"])
    return meta


# ---------------------------------------------------------------- shell


SEARCH_JS = r"""
(function () {
  var box = document.querySelector('.search');
  if (!box) return;
  var input = box.querySelector('input');
  var pop = box.querySelector('.search-pop');
  var idxUrl = box.getAttribute('data-index');
  var root = box.getAttribute('data-root') || '';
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
      if (!res.length) { pop.innerHTML = '<p class="search-empty">没有找到，换个词试试。</p>'; pop.hidden = false; return; }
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


def search_widget(index_href, root):
    return (f'<div class="search" role="search" data-index="{index_href}" data-root="{root}">'
            '<input type="search" placeholder="搜索 skill …" aria-label="搜索站内内容" autocomplete="off" spellcheck="false">'
            '<div class="search-pop" hidden></div></div>')


def strip_md(md):
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", md)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"[#>|`*_]", " ", t)
    t = re.sub(r"\s+", " ", t)
    return t.strip()


def build_search_index(skills):
    items = []
    for s in skills:
        items.append({"s": s["name"], "t": "概览 · SKILL.md", "u": f"{s['slug']}/", "x": strip_md(split_front_matter(s["skill_md"]))})
        for tp in s["topics"]:
            items.append({"s": s["name"], "t": tp["short"], "u": f"{s['slug']}/{tp['stem']}.html", "x": strip_md(tp["text"])})
        items.append({"s": s["name"], "t": "参考文献表", "u": f"{s['slug']}/references.html", "x": strip_md(s["references_md"])})
        items.append({"s": s["name"], "t": "要点卡", "u": f"{s['slug']}/source-notes.html", "x": strip_md(s["source_notes_md"])})
    (OUT / "search-index.json").write_text(json.dumps(items, ensure_ascii=False), encoding="utf-8")
    return len(items)


def page(title, body, description="", body_class="", tone=None):
    style = f' style="--tone: var({tone})"' if tone else ""
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:type" content="website">
<style>{CSS}</style>
</head>
<body class="{body_class}"{style}>
{body}
<script>{SEARCH_JS}</script>
</body>
</html>
"""


def land_header():
    return f"""<header class="site-header">
  <a class="brand" href="./">Think in <em>X</em></a>
  {search_widget("search-index.json", "")}
  <nav class="site-nav">
    <a href="#skills">学科</a>
    <a href="#use">怎么用</a>
    <a href="#trust">为什么可信</a>
    <a href="llms.txt">llms.txt</a>
    <a href="{ORG}/think-series">GitHub ↗</a>
  </nav>
</header>"""


def doc_header(meta, raw_href):
    return f"""<header class="site-header">
  <a class="brand" href="../">Think in <em>X</em></a>
  {search_widget("../search-index.json", "../")}
  <nav class="site-nav">
    <a href="{raw_href}">纯文本 md ↗</a>
    <a href="{meta['repo']}">GitHub ↗</a>
    <a href="../llms.txt">llms.txt</a>
  </nav>
</header>"""


def sidebar(meta, active):
    items = ['<li><a class="%s" href="./">概览 · SKILL.md</a></li>' % ("active" if active == "index" else "")]
    for t in meta["topics"]:
        cls = "active" if active == t["stem"] else ""
        items.append(f'<li><a class="{cls}" href="{t["stem"]}.html">{esc(t["short"])}</a></li>')
    items.append('<li class="nav-sep" aria-hidden="true"></li>')
    for key, label in APPENDIX:
        cls = "active" if active == key else ""
        items.append(f'<li><a class="{cls}" href="{key}.html">{label}<span class="n">{meta["ref_count"]}</span></a></li>')
    return f"""<aside class="doc-nav" aria-label="本 skill 目录">
  <div class="nav-skill">
    <a class="nav-name" href="./">{esc(meta['name'])}</a>
    <span class="nav-zh">{esc(meta['zh'])}</span>
  </div>
  <ol class="nav-list">
    {''.join(items)}
  </ol>
</aside>"""


def toc_aside(items):
    if not items:
        return '<aside class="doc-toc"></aside>'
    lis = "".join(f'<li><a href="#{esc(i)}">{esc(n)}</a></li>' for i, n in items)
    return f'<aside class="doc-toc"><p class="toc-title">本页目录</p><ul>{lis}</ul></aside>'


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


def doc_page(meta, active, page_title, body_html, toc, raw_href, crumb_label):
    links = [("index", "index.html", "概览 · SKILL.md")]
    links += [(t["stem"], f"{t['stem']}.html", t["short"]) for t in meta["topics"]]
    links += [(k, f"{k}.html", label) for k, label in APPENDIX]
    content = f"""{doc_header(meta, raw_href)}
<div class="doc-layout">
  {sidebar(meta, active)}
  <main class="doc-body">
    <p class="crumb"><a href="../">Think in X</a> / <a href="./">{esc(meta['name'])}</a> / {esc(crumb_label)}</p>
    <article class="prose">
{body_html}
    </article>
    {pager(links, active)}
  </main>
  {toc_aside(toc)}
</div>
<footer class="site-foot">
  <p class="star-line">如果它对你有用，去 GitHub 点个 star。</p>
  <p class="foot-links"><a href="{meta['repo']}">{meta['name']}</a> · <a href="{ORG}/think-series">think-series</a> · MIT</p>
</footer>
"""
    return page(page_title, content, meta["desc"], "doc", meta["tone"])


# ---------------------------------------------------------------- landing

def build_landing(skills):
    rows = []
    for i, s in enumerate(skills, 1):
        n = len(s["topics"])
        rows.append(f"""    <li class="skill-row" style="--tone: var({s['tone']})">
      <div class="skill-no" aria-hidden="true">0{i}</div>
      <div class="skill-main">
        <h3><a class="skill-name" href="{s['slug']}/">{esc(s['name'])}</a><span class="skill-zh">{esc(s['zh'])}</span></h3>
        <p class="skill-desc">{esc(s['desc'])}</p>
      </div>
      <div class="skill-meta">
        <span>{n} 个主题 · {s['ref_count']} 条文献</span>
        <span class="skill-links"><a href="{s['slug']}/">预览 →</a><a href="{s['slug']}/SKILL.md">SKILL.md</a><a href="{s['repo']}">GitHub ↗</a></span>
      </div>
    </li>""")
    skills_html = "\n".join(rows)

    foot_links = " · ".join(
        f'<a href="{s["repo"]}">{s["slug"]}</a>' for s in skills
    ) + f' · <a href="{ORG}/think-series">think-series</a>'

    body = f"""{land_header()}
<main>
<section class="hero">
  <p class="kicker">学科判断力 skill 系列 · ZCode / Claude</p>
  <h1>把一门学科的判断力<br>装进模型</h1>
  <p class="lede">七个开源 skill：像 AI、城市科学、地理人工智能、数据、复杂科学的研究者一样回答问题，外加通用科研方法与跨学科思维——
  先给观点，再给依据；每条有依据的判断都带 APA 第 7 版引用。</p>
  <div class="hero-actions">
    <a class="btn btn-solid" href="#skills">看全部 skill</a>
    <a class="btn btn-text" href="llms.txt">给模型读的一页 →</a>
  </div>
</section>

<section class="section" id="skills">
  <header class="sec-head"><span class="sec-num">01</span><h2>七个 skill</h2></header>
  <ol class="skill-list">
{skills_html}
  </ol>
</section>

<section class="section" id="use">
  <header class="sec-head"><span class="sec-num">02</span><h2>怎么用</h2></header>
  <div class="use-grid">
    <div class="use-col">
      <h3>给模型</h3>
      <p>读一页 <a href="llms.txt">llms.txt</a>，再读对应学科的 <code>SKILL.md</code>（纯 Markdown）；按它的路由表只读相关的主题文件。</p>
      <pre><code>curl {SITE}llms.txt</code></pre>
    </div>
    <div class="use-col">
      <h3>给人</h3>
      <p>把 <code>think-in-ai/</code> 放进 skills 目录（如 <code>~/.zcode/skills/</code>）即可被自动发现；也可以直接读 <code>SKILL.md</code>。</p>
      <p>每个 skill 只有一份入口 <code>SKILL.md</code>、若干主题文件和一张 APA 文献表，全部是纯文本。</p>
    </div>
    <div class="use-col">
      <h3>给开发者</h3>
      <p>七个 skill 是 <a href="{ORG}/think-series">think-series</a> 的子模块，一次拉全。</p>
      <pre><code>git clone --recurse-submodules \\
  {ORG}/think-series</code></pre>
    </div>
  </div>
</section>

<section class="section" id="trust">
  <header class="sec-head"><span class="sec-num">03</span><h2>为什么可信</h2></header>
  <ul class="trust-list">
    <li><strong>文献表不手写。</strong>每条文献的 DOI 与作者、年份、卷期页来自 Crossref / DataCite 的注册记录，按第一作者、年份、题目三道闸核验——记忆里写错的 DOI、同名高仿都会被拦下。</li>
    <li><strong>每条要点带「引用边界」。</strong>一句主张的转述，加一句它不能证明什么。引用之前先读边界。</li>
    <li><strong>只转述，不放原文。</strong>没有原文全文，没有大段摘录——只留可以据以判断的要点与出处。</li>
  </ul>
</section>

<section class="section" id="note">
  <header class="sec-head"><span class="sec-num">04</span><h2>小编寄语</h2></header>
  <blockquote class="editor-note">
    <p>时刻记住科研是站在成功者的肩膀上前行，创新的设计来自前面的无数研究的综合或者改造。</p>
    <p>不要固步自封，不要被窠臼所掣肘，不要凭空幻想，不要被空悬的创新诱惑。</p>
  </blockquote>
</section>
</main>

<footer class="site-foot">
  <p class="star-line">如果它对你有用，去 GitHub 点个 star。</p>
  <p class="foot-links">{foot_links}</p>
</footer>
"""
    return page("Think in X — 把一门学科的判断力装进模型", body,
                "七个开源 skill：Think in AI、Think in Urban、Think in GeoAI、Think in Researcher、Think in Complexity、Think Differently、Think in Data——用学科的经典理论、共识与争议回答问题，带 APA 7 引用。",
                "landing")


# ---------------------------------------------------------------- llms.txt

def build_llms_txt(skills):
    lines = [
        "# Think in X",
        "",
        "> 七个开源 skill（Think in AI / Think in Urban / Think in GeoAI / Think in Researcher / Think in Complexity / Think Differently / Think in Data）：让模型像学科研究者一样回答问题——",
        "> 先给观点，再给依据；每条有文献依据的判断都带 APA 第 7 版引用。只转述文献，不放原文全文。",
        "",
        "## 怎么用（给模型）",
        "",
        "1. 按用户的问题选一个 skill，读它的 SKILL.md（下面的纯 Markdown 链接）。",
        "2. 按 SKILL.md 里的「延伸阅读（路由表）」只读相关的主题文件，不必全读。",
        "3. 要引用某篇文献之前，读 references/source-notes.md 里那一条的「要点」与「边界」。",
        "4. 组织回答：先给观点 → 依据 → 建议 → 边界 → 参考文献（APA 第 7 版，从 references/references.md 原样抄）。",
        "5. 文献表以外的文献不要凭记忆写；需要时给观点并标【待核实引用：作者 年份 题目线索】。",
        "6. 原文网址（HTML 预览）：" + SITE,
        "",
    ]
    for s in skills:
        slug = s["slug"]
        lines += [
            f"## {s['name']} — {s['zh']}",
            "",
            s["desc"],
            "",
            f"- SKILL.md: {SITE}{slug}/SKILL.md",
            f"- 参考文献表: {SITE}{slug}/references/references.md",
            f"- 要点卡: {SITE}{slug}/references/source-notes.md",
            f"- 主题文件:",
        ]
        for t in s["topics"]:
            lines.append(f"  - [{t['short']}]({SITE}{slug}/{t['stem']}.md)")
        lines += [f"- GitHub: {s['repo']}", ""]
    lines += [
        "## 系列仓库",
        "",
        f"- think-series（手册、模板、子模块）: {ORG}/think-series",
        "",
    ]
    (OUT / "llms.txt").write_text("\n".join(lines), encoding="utf-8", newline="\n")


# ---------------------------------------------------------------- skill docs

def build_skill(s):
    slug = s["slug"]
    out = OUT / slug
    (out / "references").mkdir(parents=True, exist_ok=True)

    # raw Markdown copies (models read these)
    (out / "SKILL.md").write_text(s["skill_md"], encoding="utf-8", newline="\n")
    (out / "references" / "references.md").write_text(s["references_md"], encoding="utf-8", newline="\n")
    (out / "references" / "source-notes.md").write_text(s["source_notes_md"], encoding="utf-8", newline="\n")
    for t in s["topics"]:
        (out / f"{t['stem']}.md").write_text(t["text"], encoding="utf-8", newline="\n")

    # index: rendered SKILL.md
    body, toks = render_md(split_front_matter(s["skill_md"]))
    (out / "index.html").write_text(
        doc_page(s, "index", f"{s['name']} · Think in X", body, toc_items(toks), "SKILL.md", "概览"),
        encoding="utf-8", newline="\n")

    # topics
    for t in s["topics"]:
        body, toks = render_md(t["text"])
        (out / f"{t['stem']}.html").write_text(
            doc_page(s, t["stem"], f"{t['short']} · {s['name']}", body, toc_items(toks), f"{t['stem']}.md", t["short"]),
            encoding="utf-8", newline="\n")

    # appendix pages
    body, toks = render_md(s["references_md"])
    (out / "references.html").write_text(
        doc_page(s, "references", f"参考文献表 · {s['name']}", body, toc_items(toks), "references/references.md", "参考文献表"),
        encoding="utf-8", newline="\n")
    body, toks = render_md(s["source_notes_md"])
    (out / "source-notes.html").write_text(
        doc_page(s, "source-notes", f"要点卡 · {s['name']}", body, toc_items(toks), "references/source-notes.md", "要点卡"),
        encoding="utf-8", newline="\n")


def main():
    missing = [s for s in SKILL_ORDER if not (SKILLS_DIR / s / "SKILL.md").exists()]
    if missing:
        sys.exit("submodules missing: " + ", ".join(missing) + "  (git submodule update --init --recursive)")

    skills = [load_skill(s) for s in SKILL_ORDER]

    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    (OUT / ".nojekyll").write_text("", encoding="utf-8")

    (OUT / "index.html").write_text(build_landing(skills), encoding="utf-8", newline="\n")
    build_llms_txt(skills)
    for s in skills:
        build_skill(s)

    n_items = build_search_index(skills)
    n_files = sum(1 for _ in OUT.rglob("*") if _.is_file())
    print(f"built {OUT} ({n_files} files, {len(skills)} skills, {n_items} search items: "
          + ", ".join(f"{s['slug']} {len(s['topics'])} topics / {s['ref_count']} refs" for s in skills) + ")")


if __name__ == "__main__":
    main()
