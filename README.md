# 动物特点数据库

整理不同动物的身体特点，作为动物科普内容和相关产品的数据底座。

**网页是这个项目的核心展示方式：<https://bluesky-rgb.github.io/animal-traits-db/>**

所有数据最终都通过网页呈现；JSON 和 CSV 是网页的数据源。

当前阶段：**打好数据基础**。先按统一规范建档、逐条核实来源，再讨论系列内容和产品形态。

## 现状

- 已建档：3 种（西部菱斑响尾蛇、普通章鱼、帝企鹅），共 9 条特点，其中 7 条已核实
- 阶段1目标：50 种动物、约 200 条特点，进度见网页“进展与规划”或 `docs/roadmap.md`

## 目录

| 路径 | 内容 |
| --- | --- |
| `data/animals.json` | 动物档案表（每种动物一条） |
| `data/traits.json` | 特点条目表（每条特点附来源和核实状态） |
| `data/roadmap.json` | 阶段、类群划分、候选物种和迭代流程 |
| `data/*.csv` | 由脚本生成的表格版本，可直接用表格软件打开 |
| `web/template.html` | 网页模板 |
| `site/index.html` | 由脚本生成的网页，部署到 GitHub Pages |
| `docs/data-standards.md` | 数据规范与核实规则 |
| `docs/product-exploration.md` | 产品方向探索记录 |
| `docs/roadmap.md` | 进展与规划（脚本自动生成） |
| `scripts/build.py` | 校验数据并生成网页和 CSV |

## 更新数据

1. 编辑 `data/animals.json` 或 `data/traits.json`
2. 运行 `python3 scripts/build.py`（会检查编号关联、来源和核实状态）
3. 提交后，GitHub Actions 自动重新部署网页
