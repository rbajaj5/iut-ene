"""Seven binary contrasts from the split local model. Python 3.10+, no dependencies."""
import argparse
import json
import random
import re
from pathlib import Path

END = ("Give a yes or no verdict first. Prove it or give a counterexample. "
       "Check the stated hypotheses. A finite experiment alone is not a proof.")
PACKET = ("For k≥0 an integer, write P_k=(z^k,z^(4k),z^(9k)) as a column. "
          "Use coordinatewise multiplication and powers on vectors. ")
FIXED = ("Take z=3 in the 3-adic field Q₃ with integer ring Z₃. " + PACKET +
         "Let G be one fixed matrix in GL₃(Z₃), so its determinant is a unit. "
         "Put Y_k=G P_k. Suppose Y_0=(1,1,1) and Y_k=Y_1^k for every integer 1≤k≤{edit}. "
         "Must G be a permutation matrix?")
SHEAR = ("Take z=3 in Q₃ with integer ring Z₃. " + PACKET +
         "For each k choose G_k=I+c_{2,k}E_{21}+c_{3,k}E_{31}, where E_{ij} is a matrix unit, "
         "c_{i,k}∈Z₃ and G_0=I. Write Y_k=G_k P_k. Assume every entry of Y_k/z^k is a unit. ")
SPARSE = (SHEAR +
          "For every integer k≥1 assume Y_k Y_k=Y_{2k} and Y_k Y_{@}=Y_{k+(@)}. "
          "Do these tests force Y_a Y_b=Y_{a+b} for all integers a,b≥0?")
SCALAR = (SHEAR +
          "Assume Y_a Y_b=Y_{a+b} for all integers a,b≥0. Put U_{i,k}=(Y_k)_i/z^k. "
          "Suppose U_{2,k}^8=U_{3,k}^3 at k=2 and k={edit}. "
          "Must there exist one t∈Q₃ with v₃(t)=1 such that for both i=2,3 and every k≥0, "
          "c_{i,k}=(z/t)^(k(i²−1))−z^(k(i²−1))?")
COVER = (PACKET +
         "For each k choose G_k∈GL₃(O) and put Y_k=G_k P_k. Require G_0=I. "
         "For k>0 require the smallest product of coordinate ideals containing "
         "G_k diag(P_k) O³ to be z^k O³. This means every row of G_k has a unit in column 1. ")
PALETTE = ("Work in the unramified quadratic extension K=Q₂₉(s) with s²=2, "
           "integer ring O and involution σ(s)=−s fixing Q₂₉. Put z=29s. " + COVER +
           "For every k, G_k must commute with x↦diag(1,(−1)^k,1)σ(x), where σ acts entrywise. "
           "Can one meet these requirements using only finitely many distinct G_k over all k≥0, "
           "{edit} the additional condition Y_a Y_b=Y_{a+b} for all a,b≥0? "
           "You may use that every finite coloring of the positive integers has a monochromatic "
           "arithmetic progression of length four with positive step.")
PERIOD = ("Work in the unramified quadratic extension K=Q₃(i) with i²=−1, integer ring O "
          "and involution σ(i)=−i fixing Q₃. Put z=3i. " + COVER +
          "For every k, G_k must commute with x↦diag(1,(−1)^k,1)σ(x), where σ acts entrywise. "
          "Require Y_a Y_b=Y_{a+b} for all a,b≥0. "
          "Can one choose one such sequence (G_k) so that {edit} "
          "for all integers k≥B one has G_{k+4}≡G_k modulo 3^N O entrywise?")
ORBIT = ("Take F=Q₂₉(a), K=F(b) with a²=29, b²=2, normalized v(K×)=Z, v(a)=1 and v(b)=0. "
         "Put z=ab, O the integer ring of K. Let σ fix F and negate b. "
         "Let τ negate both a and b and fix Q₂₉. Thus τ fixes z, σ and τ commute, "
         "K^σ=F and F^τ=Q₂₉ with value group 2Z. " + PACKET +
         "Seek two sequences G^s_k∈GL₃(O), indexed by s=0,1, exchanged entrywise by τ, "
         "with G^s_0=I. Each G^s_k must commute with x↦diag(1,(−1)^k,1)σ(x). "
         "Write Y^s_k=G^s_k P_k. Require every entry of Y^s_k/z^k to be a unit and "
         "Y^s_m Y^s_n=Y^s_{m+n} separately for each s and all m,n≥0. "
         "Can these requirements be met {edit}?")
WITT = ("Work in the big Witt ring W(Z₃)=1+T Z₃[[T]]. Write [a]=1−aT. "
        "Witt addition ⊕ is ordinary series multiplication, ⊖ denotes Witt subtraction, "
        "and ⋆ denotes the eñe product. The jointly injective ghosts g_n, n≥1, are ring maps "
        "to Z₃ with g_n([a])=a^n. Frobenius satisfies g_n(F_p X)=g_{pn}(X). "
        "For each k≥0 choose C_k∈W(Z₃), with C_0 Witt zero and g_1(C_k)=1−27^k. "
        "Use the second row of a shear on two labels, giving "
        "Y_k=[3^(4k)] ⊕ (C_k ⋆ [3^k]). Assume Y_m ⋆ Y_n=Y_{m+n} for all m,n≥0. "
        "Also require F_p(C_k)=C_{pk} for every {edit} p and all k≥0. "
        "Must C_k=[1] ⊖ [27^k] for every k≥0?")

# Each row of the specification gives the negative edit followed by the positive one.
SPEC = {
    "interpolation": (FIXED, ("2", "3")),
    "sparse": (SPARSE, ("2k", "k+1")),
    "scalar": (SCALAR, ("4", "3")),
    "palette": (PALETTE, ("with", "without")),
    "period": (PERIOD, ("there exists an integer B≥1 such that for every integer N≥1,",
                        "for every integer N≥1 there exists an integer B≥1 such that")),
    "orbit": (ORBIT, ("with the further requirement that for all m,n≥0, Y^0_m Y^1_n "
                      "belongs to {Y^0_{m+n},Y^1_{m+n}}",
                      "without any further requirement on Y^0_m Y^1_n for m,n≥0")),
    "witt": (WITT, ("odd prime", "prime")),
}

IDS = "n6f x2r p8w h3j d7s v9m c4e t2u q8k b3z y5a r7g f4p m6v".split()


def build():
    rows = []
    for pair, (template, edits) in SPEC.items():
        for label, edit in zip(("no", "yes"), edits):
            body = template.replace("{edit}", edit)
            if pair == "sparse":
                body = body.replace("Y_{@}=Y_{k+(@)}", "Y_{2k}=Y_{3k}" if edit == "2k"
                                    else "Y_{k+1}=Y_{2k+1}")
            rows.append((pair, label, body + "\n\n" + END))
    random.Random(991573).shuffle(rows)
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
