<p align="center">
  <img src="assets/zeroton/zeroton.svg" width="395" alt="ZeroToN">
</p>

<p align="center">
  <strong>面向未知答案数量的通用多选决策评测基准</strong><br>
  <em>From Zero to Many, Select Exactly What Matters.</em>
</p>

<p align="center">
  <a href="#dataset"><b>📊&nbsp;数据集</b></a> &nbsp;|&nbsp;
  <a href="#leaderboard"><b>🏆&nbsp;排行榜</b></a> &nbsp;|&nbsp;
  <a href="#quick-start"><b>🚀&nbsp;快速开始</b></a> &nbsp;|&nbsp;
  <a href="#evaluation"><b>📐&nbsp;评测方法</b></a> &nbsp;|&nbsp;
  <a href="#citation"><b>📖&nbsp;引用</b></a>
</p>

<p align="center">
  <img src="assets/zeroton/badges.svg" width="414" alt="12,128 examples · 19 sources · 6 task families · SetEM"><br>
  <sub><a href="README.md">English</a> | <b>简体中文</b></sub>
</p>

## 👋 项目简介

假设助手只能播放音乐、更新歌单和查询天气。用户说“把这首歌加入歌单并播放”，助手需要执行两个动作。用户说“明早七点叫醒我”，三个功能都不适用，正确答案就是空集。

**ZeroToN** 评测模型能否自主判断**选哪些、选几项**。每道题给出上下文、问题和 *M* 个候选项，模型看不到正确答案数量 *N*。集合精确匹配（SetEM）要求选出全部正确项，且不能多选。

ZeroToN 收录来自 **19 个数据来源的 12,128 道题**，每题有 **2–147 个候选项**和 **0–28 个正确答案**。[榜首模型](#leaderboard)的 MN Macro SetEM 为 **68.50%**，Micro SetEM 为 **83.14%**。

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/zeroton/overview-zh-small.svg">
    <img src="assets/zeroton/overview-zh.svg" width="100%" alt="六类任务的空集、单项及多项选择示例。">
  </picture>
  <br><em>图 1　六类任务示例。每题均有三个候选项，绿色对勾标出正确答案。</em>
</p>

### 为什么要评测答案数量？

- **大多数题无法通过单选答对。** 74.30% 的题需要返回空集或选择多项。即使排序完全正确，固定取第一项的 Micro SetEM 也最多只有 25.70%。
- **排序正确也可能少选。** 正确答案为 `["A", "C"]` 时，即便模型把 A 和 C 排在最前，只返回 A 仍会失分。
- **候选集合随任务变化。** 意图识别、合同分析和商品匹配各有不同的候选空间。按 *M* 和 *N* 联合分组，可以比较模型在不同候选规模和答案数量下的表现。

<a id="leaderboard"></a>

## 🏆 排行榜

榜单以 **MN Macro SetEM** 排序，13 个非空的 *M* × *N* 分组各占 1/13。**Micro SetEM** 则让每道题的权重相同。模型以匿名代号展示，同一代号在主榜、图表和成绩文件中对应同一条结果。

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/zeroton/leaderboard-small.svg">
    <img src="assets/zeroton/leaderboard.svg" width="100%" alt="按 MN Macro 得分排名的前八个模型及对应的 Micro 得分和名次。">
  </picture>
  <br><em>图 2　两种加权方式下的同一组预测。最右列为该模型按 Micro 得分在全部 22 个参榜模型中的名次。</em>
</p>

**加权方式会改变排名。** 22 个参榜模型中有 **14 个**在两种加权方式下的名次不同。按题平均时，Model F 比 Model C 高 5.26 个百分点。按组平均时，Model C 反超 3.91 个百分点。Model A 的 MN Macro 和 Micro 得分分别领先 Model B 0.42 和 0.61 个百分点。

<details>
<summary><b>完整成绩 · 22 个参榜模型和 1 条未排名结果</b></summary>

| 排名 | 匿名模型 | MN Macro (%) ↑ | Micro (%) ↑ | Micro 排名 |
| ---: | :--- | ---: | ---: | ---: |
| 1 | Model A | **68.50** | **83.14** | 1 |
| 2 | Model B | 68.08 | 82.53 | 2 |
| 3 | Model C | 65.43 | 73.91 | 6 |
| 4 | Model D | 65.29 | 71.98 | 7 |
| 5 | Model E | 64.27 | 71.10 | 8 |
| 6 | Model F | 61.52 | 79.17 | 3 |
| 7 | Model G | 61.25 | 78.45 | 4 |
| 8 | Model H | 59.91 | 68.53 | 9 |
| 9 | Model I | 59.80 | 78.01 | 5 |
| 10 | Model J | 55.92 | 63.33 | 10 |
| 11 | Model K | 54.39 | 60.02 | 11 |
| 12 | Model L | 47.94 | 48.55 | 13 |
| 13 | Model M | 47.55 | 53.34 | 12 |
| 14 | Model N | 40.34 | 42.49 | 15 |
| 15 | Model O | 40.32 | 40.82 | 16 |
| 16 | Model P | 39.48 | 43.52 | 14 |
| 17 | Model Q | 38.98 | 37.59 | 17 |
| 18 | Model R | 28.14 | 28.45 | 18 |
| 19 | Model S | 23.09 | 25.44 | 19 |
| 20 | Model T | 16.66 | 15.27 | 21 |
| 21 | Model U | 13.67 | 15.56 | 20 |
| 22 | Model V | 3.76 | 5.38 | 22 |
| — | Model W | — | 77.95 | — |

Model W 的 Micro 得分由各来源的答对题数汇总。由于缺少逐题预测，无法计算 MN Macro，因此两列排名均不包含该结果。

</details>

[下载匿名成绩 CSV](results/core.csv) · 包含按 19 个来源等权计算的 Source Macro。

<details>
<summary><b>补充分析 · 多答案题的准确率与吞吐量</b></summary>

在同一批 **800 道多答案题**上，S1 吞吐最高，达到 **16.832 题/秒**。S2 答对 **519 题**，比 S1 多 31 题，吞吐为 10.573 题/秒。

| 测试代号 | 答对题数 | SetEM (%) | F1 (%) | 题/秒 ↑ |
| :--- | ---: | ---: | ---: | ---: |
| S1 | 488 | 61.000 | 85.87 | **16.832** |
| S2 | 519 | **64.875** | 88.68 | 10.573 |
| S3 | 502 | 62.750 | 82.80 | 3.921 |
| S4 | 373 | 46.625 | 81.01 | 0.830 |
| S5 | 469 | 58.625 | 88.12 | 0.052 |

每个候选规模区间各取 200 道题，均满足 *N* ≥ 2。测速覆盖编码、推理和解码，取三轮中位数。独立的长输入测试中，最高吞吐为 **4.2134 请求/秒**。两项测试分别编号，只在同一测试内比较，无法据此对应主榜模型或推断其他环境下的速度。

[多答案测速 CSV](results/speed-core.csv) · [长输入测速 CSV](results/speed-long.csv)

</details>

<a id="dataset"></a>

## 📊 数据集

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/zeroton/analysis-small.svg">
    <img src="assets/zeroton/analysis.svg" width="100%" alt="ZeroToN 题量热力图和各候选规模下的答案数量占比。">
  </picture>
  <br><em>图 3　(a) M × N 分组题量。(b) 各组中空集、单答案和多答案题的占比。</em>
</p>

| 答案集合 | Zero (N = 0) | One (N = 1) | Many (N ≥ 2) | 合计 |
| :--- | ---: | ---: | ---: | ---: |
| 题量 | 873 | 3,117 | 8,138 | 12,128 |
| 占比 | 7.20% | 25.70% | 67.10% | 100% |

**为什么按组等权？** M 为 2–8 且 N 为 2–3 的一组有 3,093 题，M 为 21–64 且 N ≥ 4 的一组仅有 50 题。计算 Micro 时，两组权重分别为 25.50% 和 0.41%。计算 MN Macro 时，两组各占 1/13。

<details>
<summary><b>六类任务与 19 个数据来源</b></summary>

| 任务 | 数据来源 |
| :--- | :--- |
| 意图识别与路由 | BlendX（CLINC150、SNIPS、Banking77、ATIS） |
| 情感理解与内容安全 | BRIGHTER-EN、GoEmotions、Jigsaw |
| 知识理解与推理 | SATA、MultiRC、TruthfulQA-MC2、ValueEval |
| 对话状态追踪 | SGD、MultiWOZ |
| 法律与医学 | Unfair-ToS、ECtHR-B、EURLEX、CUAD、PubMed-MeSH |
| 商品匹配与检索 | Amazon ESCI |

ZeroToN 对公开数据进行格式统一、质量筛查和必要的标注修订。

</details>

<details>
<summary><b>分组题量与覆盖范围</b></summary>

| M | N = 0 | N = 1 | N = 2–3 | N ≥ 4 | 合计 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 2–8 | 873 | 1,203 | 3,093 | 474 | 5,643 |
| 9–20 | 0 | 163 | 946 | 492 | 1,601 |
| 21–64 | 0 | 759 | 193 | 50 | 1,002 |
| ≥ 65 | 0 | 992 | 2,762 | 128 | 3,882 |
| **合计** | **873** | **3,117** | **6,994** | **1,144** | **12,128** |

全部 873 道空集题均在 M ≤ 8 的范围内，无法据此评估更大候选池中的空集判断。4,884 道题有至少 21 个候选项，其中 178 道至少有 4 个正确答案。不同分组的任务构成也有差异。

</details>

<a id="quick-start"></a>

## 🚀 快速开始

### 1. 运行示例

在仓库根目录运行以下命令。评分脚本只使用 Python 3 标准库，无需模型或网络。

```bash
python3 examples/score_setem.py \
  --gold examples/demo.jsonl \
  --pred examples/predictions.jsonl \
  --out metrics.json
```

[示例题](examples/demo.jsonl)对应图 1。[示例预测](examples/predictions.jsonl)故意漏掉了酒店需求中的“价格低”，因此 **6 题答对 5 题**。终端输出如下。

```text
micro_setem_pct = 83.33
mn_macro_setem_pct = 83.33
source_macro_setem_pct = 83.33
```

将预测文件中 `hotel` 这一行改为下方内容，再运行同一命令，三项得分都会变为 100%。示例仅用于验证评分流程。

```json
{"id":"hotel","pred":["A","C"]}
```

### 2. 接入自己的模型

每题只向模型提供 **`context`、`question` 和 `choices`**。保留 `id` 对齐预测，其他字段留给评分程序。每题写入一条预测，返回空集时写 `"pred":[]`，不能省略该行。

<details>
<summary><b>展开查看示例记录和生成式模型提示词</b></summary>

JSONL 文件每行一条记录。这里展开酒店题，展示全部字段。

```json
{
  "id": "hotel",
  "source": "demo",
  "context": "A cheap hotel in the north.",
  "question": "Which slots did the user specify?",
  "choices": [
    {"id": "A", "text": "Area: north"},
    {"id": "B", "text": "Wi-Fi: yes"},
    {"id": "C", "text": "Price: low"}
  ],
  "answers": ["A", "C"],
  "M": 3,
  "N": 2
}
```

```text
Context:
{context}

Question:
{question}

Choices:
{choices}

Select all valid choice IDs. There may be zero, one, or multiple correct choices.
Output only a JSON array of selected choice IDs. Return [] if none apply.
```

生成式模型可以直接输出候选 ID 数组。逐项打分的模型应预先确定选择规则，再将分数转换为集合。

</details>

### 3. 评测完整数据

本仓库附带六道演示题、[评分脚本](examples/score_setem.py)和汇总成绩。完整题库 `core.jsonl` 需另行获取。准备好题库和自己的预测后，将命令中的 `--gold` 和 `--pred` 分别指向这两个文件。

检查 `metrics.json` 中的题量和非空分组数，完整 Core 应有 **12,128 题、13 组**。若每题都返回 `[]`，Micro 应为 **7.20%**，MN Macro 应为 **7.69%**。

<a id="evaluation"></a>

## 📐 评测方法

**集合精确匹配（SetEM）** 要求预测集合与参考集合完全一致，忽略顺序。缺失预测、重复选择或非法选项 ID 计零分，空数组是有效预测。重复或未知的题目 ID 会使脚本报错。

| 指标 | 计算方式 |
| :--- | :--- |
| **MN Macro SetEM ↑** | 先在每个 M × N 分组内按题平均，再对 13 个非空组等权平均。空组不参与。 |
| **Micro SetEM ↑** | 全部 12,128 道题等权平均。 |
| Source Macro SetEM ↑ | 对 19 个来源各自的 SetEM 等权平均，作为补充指标。 |

<details>
<summary><b>诊断指标与参评规则</b></summary>

参考脚本只计算 SetEM 及其分组统计。其他诊断指标可单独报告。

| 指标 | 衡量什么 | 计算方式 |
| :--- | :--- | :--- |
| **Sample-F1 ↑** | 选对了多少 | 逐题计算集合 F1 后取平均，两个集合均为空时计 1 分 |
| Count MAE ↓ | 数量偏差 | 预测数量与正确数量之差的绝对值取平均 |
| RankEM ↑ | 是否把所有正确项排在前面 | 最低正确项得分严格高于最高错误项得分的题目比例 |
| Invalid Rate ↓ | 输出是否可用 | 缺失、格式错误或含非法候选 ID 的预测比例 |

例如，正确答案是 `["A","B"]`，模型打分为 A > B > C，却只选了 A。这道题的 **RankEM = 1，SetEM = 0**。排序正确，错误出在少选了一项。

- RankEM 仅统计同时存在正确项和错误项、且提供完整有效候选分数的题目。
- 不向模型提供真实 N，不限制输出数量，不使用评测集参考答案调整提示词、阈值或解码策略。
- 分享结果时请说明选择规则，并披露已知的训练数据与评测数据重叠情况。

</details>

<a id="citation"></a>

## 📖 引用

```bibtex
@misc{zeroton2026,
  title  = {{ZeroToN}: Benchmarking Multi-Select Decision-Making
            under Unknown Answer Cardinality},
  author = {{ZeroToN Team}},
  year   = {2026}
}
```

## 许可与贡献

数据使用与再分发须遵守各上游数据集的许可协议。ZeroToN 原创内容及评测代码的许可条款尚待公布。

欢迎通过 GitHub Issues 提交题目纠错、评测结果和新任务建议。
