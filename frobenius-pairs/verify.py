"""Offline replay of stored predictions and rubric totals. Standard library, Python 3.10+."""
import csv
import hashlib
import json
import subprocess
import random
import sys
from pathlib import Path

import probes

HERE = Path(__file__).resolve().parent
SCORER = HERE / "probes.py"
MODELS = ("gpt-6.3-astra", "gpt-6.1-terra", "gpt-5.6-luna")
SOURCE = "8102383189c6e2be780f7d0f9b4117c009b7f4bfac04d433baf2980eec9b379d"
PROMPTS = "871e0914a291e5105c7a40286b45d968709628ca52c10a982038d7c91b69ecd9"


def digest(path):
    # Accept a Git checkout with CRLF line endings.
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def cli(*args):
    return subprocess.check_output([sys.executable, "-B", "-X", "utf8", str(SCORER), *args],
                                   text=True, encoding="utf-8")


def by_id(text):
    rows = [json.loads(line) for line in text.splitlines()]
    result = {row["id"]: row for row in rows}
    assert len(result) == len(rows) == 14, "missing or repeated row"
    return result


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    subprocess.run([sys.executable, "-B", str(HERE / "check_math.py")], check=True)
    subprocess.run([sys.executable, "-B", str(HERE / "examples.py")], check=True)
    subprocess.run([sys.executable, "-B", str(HERE / "calculus.py")], check=True)
    subprocess.run([sys.executable, "-B", str(HERE / "diagnostics.py"), "--check"], check=True)
    assert hashlib.sha256(cli("--key").encode()).hexdigest() == (
        "5fc4a8983ad03c25910dffa1e7b46abf360abc397894c6a9d62733c34b561cc8"
    )
    assert digest(SCORER) == SOURCE, "use the scorer from the pinned commit"
    assert digest(HERE / "prompts.jsonl") == PROMPTS
    assert cli("--prompts") == (HERE / "prompts.jsonl").read_text(encoding="utf-8")
    prompts = by_id(cli("--prompts"))
    key = by_id(cli("--key"))
    assert set(prompts) == set(key)
    pairs = {}
    for uid, row in key.items():
        pairs.setdefault(row["pair"], []).append(uid)
    assert len(pairs) == 7
    assert all(sorted(key[i]["label"] for i in ids) == ["no", "yes"] for ids in pairs.values())
    with (HERE / "review.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    grades = {(r["model"], r["id"]): r for r in rows}
    assert len(grades) == len(rows) == 42
    assert {r["answer_id"] for r in rows} == {f"R{n:02d}" for n in range(1, 43)}
    order = [(model, uid) for model in MODELS for uid in key]
    random.Random(531727).shuffle(order)
    for n, item in enumerate(order, 1):
        assert grades[item]["answer_id"] == f"R{n:02d}"
    for constant in ("yes", "no", None):
        control = probes.score(dict(id=i, label=constant) for i in key)
        assert control["correct"] == (7 if constant else 0) and control["both_correct"] == 0
    results = {}
    for name in MODELS:
        path = HERE / (name + ".jsonl")
        answers = by_id(path.read_text(encoding="utf-8"))
        assert list(answers) == list(key)
        points, correct = {}, {}
        for uid, row in answers.items():
            raw = row["rationale"]
            assert probes.verdict(raw) == row["label"], (name, uid)
            correct[uid] = row["label"] == key[uid]["label"]
            grade = grades[name, uid]
            assert hashlib.sha256(raw.encode()).hexdigest() == grade["sha256"]
            assert grade["label"] == (row["label"] or "abstain") and grade["expected"] == key[uid]["label"]
            assert grade["pair"] == key[uid]["pair"]
            assert all(grade[k] in ("0", "1", "2") for k in ("reviewer1", "reviewer2"))
            points[uid] = int(grade["points"])
            assert points[uid] in (0, 1, 2) and (correct[uid] or points[uid] == 0)
        both = {pair: all(correct[i] for i in ids) for pair, ids in pairs.items()}
        justified = {pair: all(points[i] == 2 for i in ids) for pair, ids in pairs.items()}
        counts = json.loads(cli("--score", str(path)))
        assert counts["items"] == 14 and counts["pairs"] == 7
        assert counts["correct"] == sum(correct.values()) and counts["both_correct"] == sum(both.values())
        assert counts["pair_pass"] == both
        results[name] = dict(**counts, reasoning_points=sum(points.values()),
                             fully_justified_pairs=sum(justified.values()),
                             pair_justified=justified)
        print(f"{name}   labels {counts['correct']}/14   pairs {counts['both_correct']}/7   "
              f"rubric {sum(points.values())}/28   fully justified pairs {sum(justified.values())}/7")
    assert results == json.loads((HERE / "scores.json").read_text(encoding="utf-8"))
    print("All 42 answers cross-checked. Mathematical grades are supplied judgments.")


if __name__ == "__main__":
    main()
