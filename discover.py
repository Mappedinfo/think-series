#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""按主题找高被引候选文献：复用 paper-radar 的 fetch_openalex（get / slim），只读，不改它。

paper-radar 自带脚本的标题过滤正则写死了强化学习关键词，直接跑会把别的学科全滤掉，
所以这里只导入它的网络与瘦身函数，检索由本脚本按主题组织。

输出 .build/discovery/<channel>.json（完整，含摘要倒排索引）和 <channel>.md（人读版）。
"""
import json
import os
import pathlib
import sys
import urllib.parse

sys.path.insert(0, r"C:\Users\Admin\.qoder\skills\paper-radar\scripts")
from fetch_openalex import get, slim  # noqa: E402

API = "https://api.openalex.org/works"
MAILTO = "think-skills@example.com"
OUT = pathlib.Path(__file__).resolve().parent / "discovery"


def openalex_key():
    """OpenAlex API key：系统环境变量优先，其次工作区根目录的 .env。带 key 配额更高（之前匿名跑被 429 过）。"""
    key = os.environ.get("OPENALEX_API_KEY", "").strip()
    if key:
        return key
    env = OUT.parent.parent / ".env"
    for line in env.read_text(encoding="utf-8").splitlines() if env.exists() else []:
        if line.strip().startswith("OPENALEX_API_KEY") and "=" in line:
            return line.split("=", 1)[1].strip().strip("\"'")
    return ""


KEY = openalex_key()

PLAN = {
    "ai": [
        ("思想史与智能观", "computing machinery and intelligence Turing test", 200),
        ("思想史与智能观", "physical symbol system hypothesis search symbols", 100),
        ("学习与泛化", "statistical learning theory generalization bounds", 300),
        ("学习与泛化", "bias variance tradeoff neural networks", 300),
        ("学习与泛化", "no free lunch theorem optimization learning", 200),
        ("深度学习与规模律", "convolutional neural network image classification", 1000),
        ("深度学习与规模律", "long short-term memory recurrent neural network", 1000),
        ("深度学习与规模律", "deep residual learning image recognition", 1000),
        ("深度学习与规模律", "generative adversarial networks variational autoencoder diffusion models", 1000),
        ("大语言模型", "attention transformer language model pretraining", 1000),
        ("大语言模型", "large language model scaling laws emergent abilities", 500),
        ("大语言模型", "large language models reasoning planning", 300),
        ("大语言模型", "reinforcement learning from human feedback preferences", 300),
        ("大语言模型", "large language models hallucination", 300),
        ("评估与可复现性", "benchmark evaluation reproducibility machine learning", 200),
        ("评估与可复现性", "shortcut learning spurious correlations neural networks", 300),
        ("强化学习与决策", "deep reinforcement learning Atari Q-learning", 800),
        ("强化学习与决策", "Mastering the game of Go deep neural networks tree search", 500),
        ("公平、可解释与安全", "fairness machine learning bias discrimination", 500),
        ("公平、可解释与安全", "explainable interpretable machine learning", 500),
        ("公平、可解释与安全", "AI safety alignment reward hacking specification gaming", 100),
        ("人机协作", "trust in automation human-AI interaction", 300),
    ],
    "urban": [
        ("城市作为复杂系统", "urban scaling laws cities", 300),
        ("城市作为复杂系统", "complex systems cities networks urban simulation", 300),
        ("城市作为复杂系统", "human mobility patterns scaling predictability", 500),
        ("集聚经济与城市经济学", "agglomeration economies cities productivity", 500),
        ("集聚经济与城市经济学", "urban spatial structure polycentric monocentric", 200),
        ("集聚经济与城市经济学", "urban economics spatial equilibrium cities wages", 300),
        ("规划思想与历史", "urban planning theory communicative rationality", 200),
        ("规划思想与历史", "smart growth urban containment growth management", 300),
        ("规划思想与历史", "megaprojects cost overruns planning", 200),
        ("土地利用与交通", "built environment travel demand density diversity design", 500),
        ("土地利用与交通", "transit-oriented development rail transit land use", 500),
        ("土地利用与交通", "induced travel demand road congestion", 300),
        ("土地利用与交通", "accessibility land use transportation", 400),
        ("住房、隔离与绅士化", "housing supply affordability zoning regulation", 300),
        ("住房、隔离与绅士化", "gentrification displacement neighborhood change", 500),
        ("住房、隔离与绅士化", "residential segregation neighbourhood ethnic", 500),
        ("邻里、健康与社会", "neighborhood effects social mobility moving to opportunity", 500),
        ("邻里、健康与社会", "green space health mental well-being urban", 600),
        ("邻里、健康与社会", "built environment physical activity obesity", 500),
        ("城市设计与公共空间", "walkability built environment public space street", 500),
        ("城市设计与公共空间", "space syntax street network centrality", 300),
        ("城市设计与公共空间", "street view imagery built environment measurement", 400),
        ("环境、气候与可持续", "urban heat island mitigation green infrastructure", 800),
        ("环境、气候与可持续", "cities climate change mitigation adaptation urban form", 500),
        ("环境、气候与可持续", "urban ecosystem services biodiversity green space", 600),
        ("城市数据与方法", "smart city big data urban analytics", 500),
        ("城市数据与方法", "urban resilience disasters shocks recovery", 400),
        ("中国城市化", "urbanization China land urban growth hukou", 300),
    ],
    "geoai": [
        ("GIScience 与空间思维", "geographical information science spatial data", 300),
        ("GIScience 与空间思维", "Tobler first law geography spatial autocorrelation", 300),
        ("GIScience 与空间思维", "qualitative spatial relations topology representation", 200),
        ("空间统计与不确定性", "spatial autocorrelation Moran local indicators spatial association", 500),
        ("空间统计与不确定性", "geographically weighted regression local modelling", 800),
        ("空间统计与不确定性", "modifiable areal unit problem scale", 400),
        ("空间统计与不确定性", "spatial econometrics panel models", 600),
        ("空间统计与不确定性", "kriging geostatistical interpolation spatial prediction", 600),
        ("空间统计与不确定性", "accuracy assessment land cover classification good practices", 400),
        ("空间机器学习", "spatial cross-validation machine learning map accuracy", 200),
        ("空间机器学习", "random forest Maxent species distribution model", 800),
        ("空间机器学习", "geographic machine learning convolutional neural network geographic data", 200),
        ("遥感与地理基础模型", "deep learning remote sensing scene classification semantic segmentation", 1000),
        ("遥感与地理基础模型", "land cover classification deep learning satellite", 800),
        ("遥感与地理基础模型", "remote sensing foundation model self-supervised pretraining satellite", 100),
        ("遥感与地理基础模型", "location embedding spatial representation learning", 100),
        ("时空预测与城市计算", "traffic forecasting spatiotemporal graph neural network", 500),
        ("时空预测与城市计算", "crowd flow prediction deep learning urban spatiotemporal", 300),
        ("时空预测与城市计算", "urban computing city intelligence data", 500),
        ("移动性与轨迹", "human mobility patterns trajectory mining", 600),
        ("移动性与轨迹", "space-time accessibility time geography", 300),
        ("众源地理数据与知识", "OpenStreetMap volunteered geographic information quality", 500),
        ("众源地理数据与知识", "geospatial ontology semantic interoperability knowledge graph", 400),
        ("地理大模型与推理", "large language models geospatial GeoAI", 50),
        ("地理大模型与推理", "GeoAI spatially explicit artificial intelligence geographic knowledge", 100),
        ("应用与实务", "location allocation covering facility spatial optimization", 300),
        ("应用与实务", "satellite imagery poverty prediction socioeconomic mapping nighttime light", 400),
        ("应用与实务", "population mapping disaggregation census remote sensing", 400),
        ("应用与实务", "flood mapping damage assessment remote sensing deep learning", 300),
        ("应用与实务", "Google Earth Engine planetary-scale geospatial analysis", 300),
        ("地理可视化", "geovisualization cartography map design visual analytics", 300),
        ("伦理、隐私与批判 GIS", "geoprivacy location privacy differential protection", 200),
        ("伦理、隐私与批判 GIS", "critical GIS participatory mapping social justice", 200),
        ("空间模拟", "cellular automata urban land use simulation agent-based", 600),
        ("空间模拟", "scale resolution multiscale landscape ecology remote sensing", 500),
    ],
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for channel, themes in PLAN.items():
        out, seen = [], set()
        for theme, q, minc in themes:
            flt = f"title_and_abstract.search:{q},cited_by_count:>{minc}"
            url = f"{API}?filter={urllib.parse.quote(flt, safe=':,>')}&sort=cited_by_count:desc&per-page=20&mailto={MAILTO}"
            if KEY:
                url += f"&api_key={KEY}"
            try:
                data = get(url)
            except Exception as e:  # 单个主题失败不影响其余
                print(f"{channel} / {theme}: 失败 {e}", file=sys.stderr)
                continue
            for w in data.get("results", []):
                s = slim(w)
                if not s["doi"] or s["openalex_id"] in seen:
                    continue
                seen.add(s["openalex_id"])
                s["theme_hint"] = theme
                out.append(s)
        (OUT / f"{channel}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
        lines = [f"# {channel}：{len(out)} 个候选（OpenAlex 按主题检索，按被引降序；只是候选，入正典前仍需过 add 的三道闸）", ""]
        for s in sorted(out, key=lambda x: -(x["cited_by_count"] or 0)):
            au = ", ".join(a["name"] for a in s["authorships"][:3])
            lines.append(f"- [{s['theme_hint']}] {s['year']} · 被引 {s['cited_by_count']} · {s['title']} · {au} · {s['venue']} · {s['doi']}")
        (OUT / f"{channel}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"{channel}: {len(out)} candidates -> {OUT / (channel + '.md')}")


if __name__ == "__main__":
    main()
