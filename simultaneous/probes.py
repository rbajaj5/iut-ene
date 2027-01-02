"""Simultaneous constraints. Generate paired questions and score verdicts. Python 3.10+."""
import argparse
import json
import random
import re
from pathlib import Path

BASE = ""
END = ("Begin with yes or no. Prove the answer, including all requested side claims. "
       "Check both readings on the same candidate whenever a joint witness is required. "
       "Use exact bounds. Numerical evidence alone is insufficient.")
MOMENTS = (
    "For h(c)=Ac+Bc³+Cc⁵ on [1,2] write M₀(h)=∫₁² h(c)dc/c and M₁(h)=∫₁² h(c)dc. "
    "The coefficient triples (A,B,C) of u and v are (249,−120,5) and (4088/15,−619,189). "
)
BORDER = (
    "At fixed parameters assume the linear map (v,β) ↦ (P(Tv+Cv+Σᵢ βᵢ bᵢ),ℓ(v)) "
    "is a bijection from a real linear space onto Y × Rⁿ, n≥3. P is a projection and "
    "ℓᵢ(v)=⟨∇v,Ξᵢ⟩. Fix the projected component at an arbitrary y∈Y, and set ℓᵢ=0 for i>3. "
)

# The two substitutions in each pair are ordered by verdict.
SPEC = {
    "blend": (
        MOMENTS +
        "For positive integers m,n put N=m+n and h=(mu+nv)/N. Is there a choice with "
        "N<1921, M₀(h)=0 and |M₁(h)|≤1/{edit}? Determine the sharp minimum of |M₁(h)| "
        "under the size and M₀ conditions, and the least N without the upper cap for "
        "which both readings vanish exactly and h is nonzero.",
        ("38341", "38340")),
    "repair": (
        MOMENTS +
        "Choose ONE template q in the same polynomial space and real multipliers s,t. "
        "The corrected u+sq and v+tq must each be nonzero and have M₀=M₁=0. The cost "
        "is the larger of the two coefficient sup norms of sq and tq (largest absolute "
        "coefficient, without weights). Is cost at most {edit} attainable? Find the exact "
        "optimal cost over all simultaneous repairs and give an attaining repair.",
        ("182", "183")),
    "compression": (
        BORDER +
        "Write x=(ℓ₁,ℓ₂,ℓ₃) as a column. Impose x₁+x₂+x₃=0 exactly. Let "
        "h(c)=x₁c+x₂c³+x₃c⁵. The instrument reports "
        "(∫₁² h(c)dc/c, ∫₁² h(c)dc)ᵀ + E x, where E is one unknown real 2×3 matrix "
        "of Euclidean operator norm at most {edit}/10000. Do two zero reports force all "
        "true constraints ℓᵢ=0 for every allowed E? Determine the smallest noise norm "
        "that permits a nonzero constraint vector and prove attainability at equality.",
        ("227", "226")),
    "fields": (
        "In a real Hilbert space let g₁,g₂ be gradients of two candidate fields, with "
        "Gram matrix [[5,3],[3,5]]. Two surrogate constraint fields Z₁,Z₂ give the "
        "table (⟨gᵢ,Zⱼ⟩)ᵢⱼ=[[2,1],[1,3]]. The true constraints use Ξⱼ=Zⱼ+Dⱼ. "
        "Here D₁,D₂ may be any vectors but must be the SAME for both candidates. "
        "Can all four true pairings vanish with ‖x₁D₁+x₂D₂‖²≤({edit}/100) (x₁²+x₂²) "
        "for every real x₁,x₂? Find the sharp multiplier in place of the parenthesized "
        "fraction. Prove optimality even with components outside the span of the gradients.",
        ("205", "206")),
    "representatives": (
        "In R⁴ let P project orthogonally onto the first axis. For (s,t)∈[−1,1]² set "
        "p=st{edit}/4, ψ₁=(0,1,s,t) and ψ₂=(−p,1,s+s²,t+t²). A representative "
        "F=(1,a,u,v) of PF=(1,0,0,0) is admissible when a²+u²+v²≤1. "
        "Is there a single Lipschitz map (s,t)↦F(s,t) in Euclidean norms choosing an "
        "admissible representative with ⟨F,ψ₁⟩=⟨F,ψ₂⟩=0 throughout the square? "
        "Also decide, with proof, whether a common representative for the two readings "
        "exists at each point if no regularity is required.",
        ("", "(s+t)")),
    "budget": (
        "Let x≥0 and β∈R² obey x²+4‖β‖₂²≤1. Set a=(4/25,16/75), b=(2/5,8/15), "
        "o=(3/25,4/25), and B=[[6,8],[−8,6]]/5. Two force errors are the components "
        "of z=Bβ+e, where the real eⱼ may vary independently subject to "
        "|eⱼ|≤oⱼ+aⱼx+bⱼx² for j=1,2. The same x and β govern both errors. "
        "Is ‖z‖₂≤{edit}/1000 guaranteed? Find the sharp joint upper bound and give "
        "one common optimizer, proving global optimality.",
        ("1439", "1440")),
    "projection": (
        "Let D=diag(2,3), K={α∈R²: ‖Dα‖₂≤1}, V=[[1,1],[1,−1]]. A continuous force "
        "f:K→R² defines α′=α−D⁻¹Vᵀf(α) and z=Vᵀf(α)−Dα. Throughout K the two "
        "readings satisfy |3z₁+4z₂|≤{edit} and |z₁−2z₂|≤1. Each component of f "
        "has a zero somewhere in K, possibly at different points. Must f have a common "
        "zero? In your argument also decide if every fixed point of α↦proj_K(α′) "
        "(Euclidean nearest point) must be a common zero. Check all hypotheses for any counterexample.",
        ("301/100", "3")),
}
IDS = "n4d c7w m3a r9z k5u t8q f2b j6g x3e w7p a9s y2h b4k v8c".split()

def build():
    rows = []
    for pair, (template, edits) in SPEC.items():
        for label, edit in zip(("no", "yes"), edits):
            question = BASE + template.replace("{edit}", edit)
            rows.append((pair, label, question + "\n\n" + END))
    random.Random(368155).shuffle(rows)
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
