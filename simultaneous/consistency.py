"""Post-run diagnostic of the optimal values in the repair and budget answers.

The rules below are tailored to these 12 texts. They do not affect the rubric.
We compare the numerical claims to each other without consulting the verdict key.
"""
import csv
import json
import re
from fractions import Fraction as Q
from pathlib import Path

HERE = Path(__file__).resolve().parent


def interval(text):
    """Conservative rational interval for each reported optimum."""
    prefix = text[:120]
    if "sqrt(1-alpha^2) + (sqrt(97)/75)(3+4 alpha+10 alpha^2)" in prefix:
        # The respondent explicitly claims a lower bound by testing x=1/10.
        # This uses their claimed objective, even though it is mathematically wrong.
        assert "sqrt(99)/10+7sqrt(97)/150" in text
        assert Q(99, 10)**2 < 99 and Q(49, 5)**2 < 97
        lower = Q(99, 100)+Q(7, 150)*Q(49, 5)
        # On [0,1] their objective is at most 1+sqrt(97)*17/75 < 4.
        return lower, Q(4)
    prefix = re.sub(r"\\frac\{(\d+)\}\{(\d+)\}", r"\1/\2", prefix)
    found = re.search(r"\b(\d+/\d+)\b", prefix)
    if not found:
        raise ValueError("Unexpected answer format")
    value = Q(found.group(1))
    return value, value


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    with (HERE/"review.csv").open(encoding="utf-8", newline="") as stream:
        rows = [row for row in csv.DictReader(stream) if row["pair"] in ("budget", "repair")]
    groups = {}
    for model in sorted({row["model"] for row in rows}):
        data = [json.loads(line) for line in (HERE/(model+".jsonl")).read_text(encoding="utf-8").splitlines()]
        answers = {row["id"]: row["rationale"] for row in data}
        for row in rows:
            if row["model"] == model:
                groups.setdefault((model, row["pair"]), []).append(
                    (row["answer_id"], interval(answers[row["id"]])))
    assert len(groups) == 6 and len(rows) == 12
    flags = set()
    for (model, pair), items in groups.items():
        (i, (low, high)), (j, (lo, hi)) = items
        if max(low, lo) > min(high, hi):
            print("Different reported optima:", model, pair, i, j)
            flags.add((model, pair))
        else:
            assert low == high == lo == hi
    assert flags == {("gpt-6.3-astra", "repair"), ("gpt-5.6-luna", "budget")}
    print("PASS  compared six pairs of reported optima independently of the key")


if __name__ == "__main__":
    main()
