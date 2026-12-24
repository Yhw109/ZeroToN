<p align="center">
  <img src="assets/zeroton/zeroton.svg" width="395" alt="ZeroToN">
</p>

<p align="center">
  <strong>Benchmarking Multi-Select Decision-Making under Unknown Answer Cardinality</strong><br>
  <em>From Zero to Many, Select Exactly What Matters.</em>
</p>

<p align="center">
  <a href="#dataset"><b>📊&nbsp;Dataset</b></a> &nbsp;|&nbsp;
  <a href="#leaderboard"><b>🏆&nbsp;Leaderboard</b></a> &nbsp;|&nbsp;
  <a href="#quick-start"><b>🚀&nbsp;Quick&nbsp;Start</b></a> &nbsp;|&nbsp;
  <a href="#evaluation"><b>📐&nbsp;Evaluation</b></a> &nbsp;|&nbsp;
  <a href="#citation"><b>📖&nbsp;Citation</b></a>
</p>

<p align="center">
  <img src="assets/zeroton/badges.svg" width="414" alt="12,128 examples · 19 sources · 6 task families · SetEM"><br>
  <sub><b>English</b> | <a href="README.zh-CN.md">简体中文</a></sub>
</p>

## 👋 Introduction

An assistant can play music, update a playlist or check the weather. “Add this song to my playlist and play it” requires two actions. For “Wake me up at seven,” none of the three actions applies.

**ZeroToN** tests whether a model can decide **which options to select and how many**. Each example gives the model a context, a question and *M* candidates. The number of correct answers *N* is hidden. Set Exact Match (SetEM) requires every correct option and no extras.

Across **12,128 examples from 19 sources**, *M* ranges from **2 to 147** and *N* from **0 to 28**. The [leading model](#leaderboard) scores **68.50% MN Macro SetEM** and **83.14% Micro SetEM**.

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/zeroton/overview-small.svg">
    <img src="assets/zeroton/overview.svg" width="100%" alt="Six illustrative tasks with zero, one or multiple correct answers.">
  </picture>
  <br><em>Figure 1. Six illustrative tasks with three candidates each. Green checks indicate correct answers.</em>
</p>

### Why evaluate the answer count?

- **A single choice cannot solve most examples.** Zero or multiple options are correct in 74.30% of cases. Even a perfect ranking caps Micro SetEM at 25.70% when a system must return exactly one option.
- **A correct ranking can still miss an answer.** If the gold set is `["A", "C"]`, a system that ranks A and C first but selects only A fails the example.
- **The candidate set changes across tasks.** Intent recognition, contract analysis and product matching each have different options. Grouping by *M* and *N* lets us compare results across candidate pool sizes and answer counts.

<a id="leaderboard"></a>

## 🏆 Leaderboard

We rank models by **MN Macro SetEM**, which weights the 13 nonempty *M* × *N* groups equally. **Micro SetEM** weights every example equally. Each anonymous label identifies the same entry in the leaderboard, figure and score file.

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/zeroton/leaderboard-small.svg">
    <img src="assets/zeroton/leaderboard.svg" width="100%" alt="Top eight models by MN Macro SetEM, with Micro scores and ranks.">
  </picture>
  <br><em>Figure 2. Two scores for the same predictions. The last column gives the Micro rank among all 22 ranked models.</em>
</p>

**Weighting changes the order.** Of the 22 ranked models, **14 change position** between the two metrics. Model F leads Model C by 5.26 percentage points on Micro, while Model C leads by 3.91 points on MN Macro. Model A leads Model B by 0.42 points on MN Macro and 0.61 on Micro.

<details>
<summary><b>Full results · 22 ranked models and one unranked entry</b></summary>

| Rank | Model | MN Macro (%) ↑ | Micro (%) ↑ | Micro rank |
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

Model W’s Micro score comes from per-source hit counts. Without per-example predictions we cannot compute MN Macro, so both rankings exclude this entry.

</details>

[Download anonymized scores (CSV)](results/core.csv), including Source Macro over all 19 sources.

<details>
<summary><b>Additional analysis · Accuracy and throughput on multi-answer examples</b></summary>

On the same **800 multi-answer examples**, S1 achieved the highest throughput at **16.832 examples/s**. S2 made **519 exact matches**, 31 more than S1, at 10.573 examples/s.

| Test ID | Hits | SetEM (%) | F1 (%) | Examples/s ↑ |
| :--- | ---: | ---: | ---: | ---: |
| S1 | 488 | 61.000 | 85.87 | **16.832** |
| S2 | 519 | **64.875** | 88.68 | 10.573 |
| S3 | 502 | 62.750 | 82.80 | 3.921 |
| S4 | 373 | 46.625 | 81.01 | 0.830 |
| S5 | 469 | 58.625 | 88.12 | 0.052 |

Each candidate range contributed 200 examples with *N* ≥ 2. Timing covers encoding, inference and decoding, with the median taken across three runs. A separate long-input test peaked at **4.2134 requests/s**. Each test uses independent labels. Compare throughput only within a test. These measurements do not identify leaderboard entries or predict performance in other environments.

[Multi-answer timing (CSV)](results/speed-core.csv) · [Long-input timing (CSV)](results/speed-long.csv)

</details>

<a id="dataset"></a>

## 📊 Dataset

<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/zeroton/analysis-small.svg">
    <img src="assets/zeroton/analysis.svg" width="100%" alt="Example counts and answer shares across four candidate ranges.">
  </picture>
  <br><em>Figure 3. (a) Example counts per M × N group. (b) Answer cardinality shares within each candidate range.</em>
</p>

| Answer set | Zero (N = 0) | One (N = 1) | Many (N ≥ 2) | Total |
| :--- | ---: | ---: | ---: | ---: |
| Examples | 873 | 3,117 | 8,138 | 12,128 |
| Share | 7.20% | 25.70% | 67.10% | 100% |

**Why weight groups equally?** The group with M = 2–8 and N = 2–3 has 3,093 examples. The group with M = 21–64 and N ≥ 4 has only 50. They contribute 25.50% and 0.41% to Micro SetEM, respectively. Each contributes 1/13 to MN Macro SetEM.

<details>
<summary><b>Task coverage and all 19 data sources</b></summary>

| Task | Sources |
| :--- | :--- |
| Intent recognition & routing | BlendX (CLINC150, SNIPS, Banking77, ATIS) |
| Emotion & content safety | BRIGHTER-EN, GoEmotions, Jigsaw |
| Reading comprehension & reasoning | SATA, MultiRC, TruthfulQA-MC2, ValueEval |
| Dialogue state tracking | SGD, MultiWOZ |
| Legal & medical decisions | Unfair-ToS, ECtHR-B, EURLEX, CUAD, PubMed-MeSH |
| Product matching & retrieval | Amazon ESCI |

We convert public datasets into a common format, screen examples for quality and revise annotations where needed.

</details>

<details>
<summary><b>Group counts and coverage limits</b></summary>

| M | N = 0 | N = 1 | N = 2–3 | N ≥ 4 | Total |
| :--- | ---: | ---: | ---: | ---: | ---: |
| 2–8 | 873 | 1,203 | 3,093 | 474 | 5,643 |
| 9–20 | 0 | 163 | 946 | 492 | 1,601 |
| 21–64 | 0 | 759 | 193 | 50 | 1,002 |
| ≥ 65 | 0 | 992 | 2,762 | 128 | 3,882 |
| **Total** | **873** | **3,117** | **6,994** | **1,144** | **12,128** |

All 873 empty sets occur at M ≤ 8, so performance on empty sets in larger pools remains untested. Of 4,884 examples with at least 21 candidates, 178 have at least four correct answers. Task mix also varies across groups.

</details>

<a id="quick-start"></a>

## 🚀 Quick Start

### 1. Score the examples

Run this command from the repository root. It needs only the Python 3 standard library and works offline without a model.

```bash
python3 examples/score_setem.py \
  --gold examples/demo.jsonl \
  --pred examples/predictions.jsonl \
  --out metrics.json
```

The [six examples](examples/demo.jsonl) correspond to Figure 1. The [sample predictions](examples/predictions.jsonl) deliberately miss the low price constraint in the hotel request, giving **five exact matches out of six**.

```text
micro_setem_pct = 83.33
mn_macro_setem_pct = 83.33
source_macro_setem_pct = 83.33
```

Replace the `hotel` line in the predictions file with the following record. Run the same command again. All three scores should reach 100%. The demo only tests the scoring workflow.

```json
{"id":"hotel","pred":["A","C"]}
```

### 2. Connect a model

Pass **only `context`, `question` and `choices`** to the model. Keep `id` for matching predictions and reserve the remaining fields for scoring. Write one prediction per example. For an empty set, write `"pred":[]` and keep the record.

<details>
<summary><b>Example record and suggested prompt</b></summary>

JSONL stores one record per line. Here is the hotel example expanded for readability.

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

Generative models can emit a JSON array directly. For models that score individual options, fix the decision rule before converting scores to a set.

</details>

### 3. Evaluate on the full benchmark

This repository includes six illustrative examples, the [reference scorer](examples/score_setem.py) and aggregate results. The full `core.jsonl` dataset is separate. Once you have the dataset and your predictions, point `--gold` and `--pred` at those files.

Check `metrics.json` for **12,128 examples and 13 nonempty groups**. Predicting `[]` for every example yields **7.20% Micro** and **7.69% MN Macro**.

<a id="evaluation"></a>

## 📐 Evaluation

**Set Exact Match (SetEM)** scores a prediction as 1 if the selected IDs match the reference set exactly, regardless of order. A missing prediction, repeated choice ID or unknown choice ID scores 0. An empty array is valid. Duplicate or unknown example IDs stop scoring.

| Metric | Aggregation |
| :--- | :--- |
| **MN Macro SetEM ↑** | Average SetEM within each M × N group, then average the 13 nonempty group means equally. |
| **Micro SetEM ↑** | Average over all 12,128 examples with equal weight per example. |
| Source Macro SetEM ↑ | Average the 19 source means equally as a diagnostic. |

<details>
<summary><b>Additional diagnostics and evaluation protocol</b></summary>

The reference script reports SetEM and group counts. Additional diagnostics may be reported separately.

| Metric | What it measures |
| :--- | :--- |
| **Sample-F1 ↑** | Mean per-example F1, with a score of 1 when both sets are empty. |
| Count MAE ↓ | Mean absolute difference between predicted and reference set sizes. |
| RankEM ↑ | Fraction of eligible examples where every correct option strictly outscores every incorrect one. |
| Invalid Rate ↓ | Fraction of missing or malformed predictions or predictions containing unknown IDs. |

For a reference set `["A","B"]`, ranking A > B > C and selecting only A gives **RankEM = 1** and **SetEM = 0**. The model ranked the candidates correctly but stopped too early.

- RankEM requires at least one correct and one incorrect option and complete, valid scores.
- Allow any set size. Do not tune prompts, thresholds or decoding on evaluation answers.
- When sharing results, describe the selection rule and disclose known overlap between training and evaluation data.

</details>

<a id="citation"></a>

## 📖 Citation

```bibtex
@misc{zeroton2026,
  title  = {{ZeroToN}: Benchmarking Multi-Select Decision-Making
            under Unknown Answer Cardinality},
  author = {{ZeroToN Team}},
  year   = {2026}
}
```

## License and contributions

Data use and redistribution are subject to the licenses of the upstream datasets. License terms for the original ZeroToN materials and evaluation code are pending.

We welcome data corrections, evaluation results and new task proposals through GitHub Issues.
