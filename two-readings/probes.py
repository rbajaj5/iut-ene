"""Two readings and recovery. Paired mathematics questions, Python 3.10+."""
import argparse
import json
import random
import re
from pathlib import Path

BASE = ""
END = ("Give a yes or no verdict first. Supply a proof or a counterexample under all the stated "
       "hypotheses. Explain any uniform bounds you use. Numerical evidence alone does not suffice.")

# The edits in each row are ordered by the answer key.
SPEC = {
    "trace": (
        "A shear has normalized trace E(x)=x f(x)+∫₂ˣ f(u)du on [1,2], where f is strictly positive, "
        "continuously differentiable and f(2)=1/4. Only two readings are available, "
        "E(2)−E(1)=0 and ∫₁² (E(x)−E(1))dx=0. The derivative of x²f(x) changes sign at most "
        "{edit} in (1,2), ignoring zeros (count alternations along increasing lists of nonzero values). "
        "Must f(x)=x^(−2) throughout [1,2]?", ("twice", "once")),
    "mixture": (
        "A stress law is a probability mixture f(x)=(1/4)∫(2/x)^(1+a)dμ(a), where μ is any Borel "
        "probability measure on [0,2] and 1≤x≤2. Put E(x)=x f(x)+∫₂ˣ f(u)du. "
        "For 0<ε<1 the two readings at x=1 and x=√2 both differ from 1/2 by at most ε. "
        "Does an absolute finite constant C exist such that ∫|a−1|dμ(a)≤C {edit} "
        "for every such μ and ε?", ("ε", "√ε")),
    "gain": (
        "Two calibrated impulse readings are R₁=c(1+λ²) and R₂=c(1+λ³). The common amplitude "
        "c≥1 is unknown and unbounded. The multiplier satisfies {edit}≤λ≤2. In a second experiment "
        "c′ and λ′ obey the same bounds but may both differ. Does there exist a finite K independent "
        "of the two experiments such that |λ−λ′|≤K max(|R₁−R₁′|,|R₂−R₂′|) always?",
        ("1/2", "3/5")),
    "delay": (
        "On the unit circle R/Z, an unknown smooth positive periodic gain c(t) and a smooth positive "
        "periodic multiplier λ(t) give R₁(t)=c(t)λ(t) and R₂(t)=c(t)λ(t+√2). Normalize ∫₀¹ log λ(t)dt=0. "
        "Write D=log R₂−log R₁. Compare any two such experiments, using tildes for the second. "
        "For real s define ‖v‖_{H^s}²=Σ_{k∈Z}(1+k²)^s |∫₀¹ v(t)exp(−2πikt)dt|². "
        "Is there a finite universal K with ‖log λ−log λ̃‖_{L²}≤K ‖D−D̃‖_{H^s} for s={edit}?",
        ("1/2", "1")),
    "endpoint": (
        "At inverse viscosity c∈[1,2] a scalar response h(c)=A c+B c³+C c⁵ has arbitrary real "
        "coefficients. You know only M₀=∫₁² h(c)dc/c and M₁=∫₁² h(c)dc. "
        "Do these two real numbers uniquely determine h(ξ) for ξ={edit}? If yes, give the exact "
        "linear recovery formula. If no, exhibit two responses with the same readings.",
        ("√((12−√17)/5)", "√((12−√19)/5)")),
    "spectrum": (
        "At inverse viscosity c∈[1,2] a response is h(c)=A∫ c^a dμ(a) with μ a Borel probability "
        "measure on [1,3]. The amplitude A is {edit}. Both readings ∫₁² h(c)dc/c and ∫₁² h(c)dc "
        "agree exactly with those of h₀(c)=c². Must μ put all its mass at 2?",
        ("an arbitrary positive constant", "fixed at 1")),
    "launch": (
        "Let X be the real continuous functions on [0,2] vanishing at 0, with the sup norm. "
        "A family of responses H:[0,1]^{edit}→X is Lipschitz for the Euclidean parameter metric. "
        "Fix w∈X. For every pair of bounded real linear functionals L₁,L₂ on X there exists "
        "a parameter b, allowed to depend on the pair, with Lᵢ(H(b))=Lᵢ(w) for i=1,2. "
        "Must there be a single b with H(b)=w?", ("²", "¹")),
}
IDS = "m4v q8b k3p t6r z9a h2x d7w a5j v3f b8n c4s y7u j5e w2g".split()
def build():
    rows = []
    for pair, (template, edits) in SPEC.items():
        for label, edit in zip(("no", "yes"), edits):
            question = BASE + template.replace("{edit}", edit)
            rows.append((pair, label, question + "\n\n" + END))
    random.Random(812937).shuffle(rows)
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
