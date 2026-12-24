"""Reference SetEM calculation for normalized ZeroToN choice IDs."""
import argparse
import json
from collections import defaultdict
from pathlib import Path
from statistics import mean


def records(path):
    seen = set()
    with Path(path).open(encoding="utf-8") as stream:
        for number, line in enumerate(stream, 1):
            row = json.loads(line)
            key = row["id"]
            if key in seen:
                raise ValueError(f"{path}:{number}: duplicate id {key}")
            seen.add(key)
            yield key, row


def score(gold, predictions):
    preds = {key: row.get("pred") for key, row in records(predictions)}
    groups = defaultdict(list)
    sources = defaultdict(list)
    invalid = 0
    for key, row in records(gold):
        m, n = row["M"], row["N"]
        choices = {c["id"] for c in row["choices"]}
        answers = set(row["answers"])
        if not (m == len(choices) == len(row["choices"]) and
                n == len(answers) == len(row["answers"]) and answers <= choices):
            raise ValueError(f"Inconsistent gold record {key}")
        pred = preds.pop(key, None)
        valid = (isinstance(pred, list) and
                 all(isinstance(v, str) and v in choices for v in pred) and
                 len(pred) == len(set(pred)))
        invalid += int(not valid)
        hit = int(valid and set(pred) == answers)
        mi = sum(m > edge for edge in (8, 20, 64))
        ni = sum(n > edge for edge in (0, 1, 3))
        groups[(mi, ni)].append(hit)
        sources[row["source"]].append(hit)
    if preds:
        raise ValueError(f"Unexpected prediction ids: {len(preds)}")
    if not groups:
        raise ValueError("No gold records")
    total = sum(map(len, groups.values()))
    hits = sum(map(sum, groups.values()))
    return {
        "examples": total, "hits": hits, "invalid_or_missing": invalid,
        "nonempty_groups": len(groups), "sources": len(sources),
        "micro_setem_pct": 100 * hits / total,
        "mn_macro_setem_pct": 100 * mean(map(mean, groups.values())),
        "source_macro_setem_pct": 100 * mean(map(mean, sources.values())),
        "groups": [
            {"M": ("2-8", "9-20", "21-64", "65+")[i],
             "N": ("0", "1", "2-3", "4+")[j],
             "examples": len(g), "hits": sum(g), "setem_pct": 100 * mean(g)}
            for (i, j), g in sorted(groups.items())
        ],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gold", required=True, type=Path)
    parser.add_argument("--pred", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    if args.out.resolve() in {args.gold.resolve(), args.pred.resolve()}:
        parser.error("Output must differ from both inputs")
    metrics = score(args.gold, args.pred)
    args.out.write_text(json.dumps(metrics, indent=2) + "\n", encoding="utf-8")
    for name in ("micro_setem_pct", "mn_macro_setem_pct", "source_macro_setem_pct"):
        print(f"{name} = {metrics[name]:.2f}")
