"""Paired Frobenius questions in the big Witt ring. Standard library, Python 3.10+."""
import argparse
import json
import random
import re
from pathlib import Path

BASE = (
    "Work in the big Witt ring W(Z₃)=1+T Z₃[[T]] over the 3-adic integers. "
    "Write [a]=1−aT. Witt addition ⊕ is ordinary series multiplication, ⊖ is Witt subtraction, "
    "and ⋆ is the eñe product. The jointly injective ghosts g_n are ring maps with "
    "g_n([a])=a^n and Σ_{n≥1} g_n(H) T^n=−T H′(T)/H(T). "
    "Frobenius satisfies g_n(F_d H)=g_{dn}(H) for d,n≥1. "
    "You may use that a sequence x_n in Z₃ is a ghost sequence exactly when "
    "x_{3n}≡x_n mod 3^(1+v₃(n)) for every n≥1, where v₃(3)=1. "
    "Let B∈W(Z₃) have g_1(B)=1. Write R(d) for F_d(B)=B^{⋆d}. "
)
ONLY = "Assume R(q) for every prime q other than 3. "
BOTH = "Assume R(q) for every prime q outside {2,3}. "
GOAL = " Must B=[1]?"
END = ("Give a yes or no verdict first. Prove it or give a counterexample, "
       "including integrality and all required indices. A finite check alone does not suffice.")

# The two alternatives in each row give opposite verdicts.
SPEC = {
    "powers": (ONLY + "Suppose R(9) and R({edit}) hold." + GOAL, ("81", "27")),
    "mixed": (BOTH + "Suppose R(12) and R({edit}) hold." + GOAL, ("24", "6")),
    "precision": (BOTH + "Take the set of distinct 72-tuples of {edit}, reduced entrywise "
                  "modulo 81, as B runs over all genuine integral solutions. Is its cardinality "
                  "3^49? Determine the exact cardinality either way.",
                  ("ordinary coefficients of T^1 through T^72 in B(T)", "ghosts g_1(B) through g_72(B)")),
    "sign": ("Assume R(q) for every prime q outside {3,5}. Suppose g_{5^j}(B) is {edit} "
             "for every integer j≥0. Set C_k=B^{⋆k} ⊖ [27^k] for k≥0 with B^{⋆0}=[1]. "
             "If F_3(C_2)=C_6, must F_3(C_k)=C_{3k} hold for every k≥0?",
             ("nonzero", "a unit")),
    "rational": (ONLY + "Suppose B(T)^{edit}, an ordinary power of the series, "
                 "is rational in T over Q₃." + GOAL, ("3", "2")),
    "moving": (ONLY + "For every integer L≥4 there exists an integer r with 2≤r≤{edit} "
               "such that for both d=3^r and d=3^(r+1), F_d(B) and B^{⋆d} agree "
               "coefficientwise modulo 3^L in all degrees. The same r must work for both d "
               "at a given L but may depend on L." + GOAL, ("L", "⌈L/2⌉")),
    "infinite": ("Let S be any infinite set of odd primes containing 3. Assume R(q) for every "
                 "prime q outside S and R(qr) for every two distinct primes q,r in S. "
                 "Suppose g_{edit}(B)=1." + GOAL, ("9", "3")),
}
IDS = "g4p o8h c6j w3y f7a r5x n2d k9u z4e a8q s5b u7v h2m y6t".split()


def build():
    rows = []
    for pair, (template, edits) in SPEC.items():
        for label, edit in zip(("no", "yes"), edits):
            question = BASE + template.replace("{edit}", edit)
            rows.append((pair, label, question + "\n\n" + END))
    random.Random(290137).shuffle(rows)
    return {uid: dict(pair=p, label=y, prompt=x) for uid, (p, y, x) in zip(IDS, rows)}


ITEMS = build()
PAIRS = {p: [i for i in ITEMS if ITEMS[i]["pair"] == p] for p in SPEC}


def verdict(raw):
    match = re.match(r"(?i)^\s*(?:\*\*)?(yes|no)\b(?!\s+conclusion\b)", raw)
    return match.group(1).lower() if match else None


def score(rows):
    good, missing = {}, []
    for row in rows:
        i, label = row["id"], row["label"]
        if i not in ITEMS or i in good or label not in ("yes", "no", None):
            raise ValueError("invalid label, unknown or repeated ID")
        if "rationale" in row and verdict(row["rationale"]) != label:
            raise ValueError("label and answer disagree")
        if label is None:
            missing.append(i)
        good[i] = label == ITEMS[i]["label"]
    if good.keys() != ITEMS.keys():
        raise ValueError("missing predictions")
    passed = {pair: all(good[i] for i in ids) for pair, ids in PAIRS.items()}
    return dict(correct=sum(good.values()), items=len(good), both_correct=sum(passed.values()),
                pairs=len(passed), abstentions=missing, pair_pass=passed)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--prompts", action="store_true")
    mode.add_argument("--key", action="store_true")
    mode.add_argument("--score", type=Path)
    args = parser.parse_args()
    if args.score:
        lines = args.score.read_text(encoding="utf-8").splitlines()
        print(json.dumps(score(json.loads(line) for line in lines)))
    else:
        fields = ["prompt"] if args.prompts else ["pair", "label"]
        for uid, item in ITEMS.items():
            print(json.dumps({"id": uid, **{k: item[k] for k in fields}}, ensure_ascii=False))
