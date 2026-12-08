#!/usr/bin/env python3
"""从 data/*.json 生成网页（docs/index.html，供 GitHub Pages）和 CSV 表格（data/*.csv）。

用法：python3 scripts/build.py
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def main():
    animals = load("animals.json")
    traits = load("traits.json")
    roadmap = load("roadmap.json")

    ids = {a["aid"] for a in animals}
    for t in traits:
        if t["aid"] not in ids:
            raise SystemExit(f"特点 {t['tid']} 指向不存在的动物 {t['aid']}")
        if not t["src"]:
            raise SystemExit(f"特点 {t['tid']} 没有来源")
        if t["st"] not in ("已核实", "待核实", "存疑"):
            raise SystemExit(f"特点 {t['tid']} 的核实状态无效：{t['st']}")

    js = (
        "var ANIMALS=" + json.dumps(animals, ensure_ascii=False) + ";\n"
        "var TRAITS=" + json.dumps(traits, ensure_ascii=False) + ";\n"
        "var ROADMAP=" + json.dumps(roadmap, ensure_ascii=False) + ";\n"
    )
    html = (ROOT / "web" / "template.html").read_text(encoding="utf-8").replace("/*DATA*/", js)
    out = ROOT / "site"
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(html, encoding="utf-8")

    with open(DATA / "animals.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["编号", "中文名", "别名", "英文名", "学名", "纲", "目", "科", "分布", "栖息环境",
                    "体型", "寿命", "食性", "IUCN等级", "中国保护级别", "来源", "更新日期"])
        for a in animals:
            w.writerow([a["aid"], a["cn"], a["alias"], a["en"], a["sci"], a["cls"], a["ord"], a["fam"],
                        a["range"], a["env"], a["size"], a["life"], a["diet"], a["iucn"], a["cn_protect"],
                        "；".join(f"{s[0]} {s[1]}" for s in a["src"]), a["upd"]])

    with open(DATA / "traits.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["条目编号", "动物编号", "身体系统", "特点", "详细解释", "和人类对比", "常见误区",
                    "为什么会这样", "来源", "核实状态", "待办", "更新日期"])
        for t in traits:
            w.writerow([t["tid"], t["aid"], t["sys"], t["f"], t["d"], t["h"], t["m"], t["w"],
                        "；".join(f"[{s[2]}] {s[0]} {s[1]}" for s in t["src"]),
                        t["st"], t["note"], t["upd"]])

    write_roadmap(animals, traits, roadmap)
    print(f"已生成：{len(animals)} 种动物，{len(traits)} 条特点")


def write_roadmap(animals, traits, roadmap):
    """根据 data/roadmap.json 和当前数据生成 docs/roadmap.md。"""
    p1 = next(p for p in roadmap["phases"] if p["id"] == "P1")
    tg = p1["target"]
    nv = sum(t["st"] == "已核实" for t in traits)
    rate = round(nv / len(traits) * 100) if traits else 0
    lines = ["# 进展与规划", "", f"> 由 `scripts/build.py` 根据 `data/roadmap.json` 自动生成，请勿手改。规划更新于 {roadmap['updated']}。", "",
             "## 阶段1 目标进度", "",
             "| 指标 | 当前 | 目标 |", "| --- | --- | --- |",
             f"| 动物 | {len(animals)} | {tg['animals']} |",
             f"| 特点 | {len(traits)} | {tg['traits']} |",
             f"| 已核实率 | {rate}% | {round(tg['verified_rate'] * 100)}% |", ""]
    for p in roadmap["phases"]:
        lines += [f"## {p['name']}（{p['status']}）", "", p["goal"], ""]
        lines += [f"- [{'x' if done else ' '}] {name}" for name, done in p["tasks"]] + [""]
    lines += ["## 按类群划分", "", "| 类群 | 批次 | 已建档 / 目标 | 候选物种 |", "| --- | --- | --- | --- |"]
    for g in roadmap["groups"]:
        mine = [a for a in animals if a["cls"] in g["classes"]]
        have = {a["sci"] for a in mine}
        names = [f"**{a['cn']}**" for a in mine] + [c[0] for c in g["candidates"] if c[1] not in have]
        lines.append(f"| {g['name']} | 第{g['batch']}批 | {len(mine)} / {g['target']} | {'、'.join(names)} |")
    lines += ["", "## 每一批的迭代流程", ""]
    lines += [f"{i}. **{a}**：{b}" for i, (a, b) in enumerate(roadmap["loop"], 1)]
    (ROOT / "docs" / "roadmap.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
