"""Post-run examples. Export a fresh input or the separate key. No stored model trials."""
import argparse
import json
from probes import BASE
from check_math import indices, first_pole, from_ghosts
from calculus import compare

items = {
    "v5s": ("exponent", "no", "At n=3, 64-4 is not divisible by 9.",
            "Set x_n=1 when 3 does not divide n, and x_{3m}=4^m for m≥1. "
            "Can these be the ghosts of B?"),
    "d8r": ("predicate", "yes", "F₂(B)=[4]⊕[1] belongs to W(Z₃).",
            "Let B=[2]⊕[−1]. Is F₂(B) in W(Z₃)?"),
    "q4u": ("cutoff", "yes", "18 free indices. See THEOREM.md, Two counts.",
            "Impose R(q) at all primes outside {2,3}. Are there exactly 3^72 distinct "
            "ordinary coefficient tuples through degree 81 modulo 81 for integral solutions?"),
    "i7h": ("derivative", "no", "First difference at degree 4, 108 ≡ 27 mod 81.",
            "Take H=1−T and B³=H³(1−82T³)/(1−T³), using ordinary powers. "
            "For D(X)=−TX′/X², do D(B) and D(H) agree modulo 81 in all degrees?"),
    "u2c": ("cutoff", "no", "17 free indices give 3^68. See KEY.md, Precision.",
            "Impose R(q) at all primes outside {2,3}. Are there exactly 3^72 distinct "
            "ordinary coefficient tuples through degree 72 modulo 81 for integral solutions?"),
    "a6k": ("exponent", "yes", "64 ≡ 1 mod 9. See DIAGNOSTICS.md.",
            "Set x_n=1 when 3 does not divide n, and x_{3m}=4^(3m) for m≥1. "
            "Can these be the ghosts of B?"),
    "b3e": ("derivative", "yes", "Every coefficient agrees. See CALCULUS.md.",
            "Take H=1−T and B³=H³(1−82T³)/(1−T³), using ordinary powers. "
            "For D(X)=−TX′/X, do D(B) and D(H) agree modulo 81 in all degrees?"),
    "j9m": ("predicate", "no", "First ghosts are 5 and 1.",
            "Let B=[2]⊕[−1]. Is F₂(B) equal to B⋆B?"),
}


def checks():
    for tag in {v[0] for v in items.values()}:
        assert sorted(v[1] for v in items.values() if v[0] == tag) == ["no", "yes"]
    for a, fail in [(4, 9), (64, None), (10, None)]:
        g = [0] + [1 if n % 3 else a**(n//3) for n in range(1, 82)]
        assert first_pole(from_ghosts(g), 3) == fail
    assert 2**2+(-1)**2 == 5 != (2-1)**2
    assert [4*len(indices(n, (2, 3))) for n in [64, 72, 81]] == [64, 68, 72]
    compare(3, 4)
    print("PASS  four unscored follow-up pairs")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    for option in ("--prompts", "--key", "--check"):
        mode.add_argument(option, action="store_true")
    args = parser.parse_args()
    if args.check:
        if not __debug__:
            raise RuntimeError("Run without -O.")
        checks()
    else:
        for uid, (pair, label, witness, question) in items.items():
            row = dict(id=uid, pair=pair, label=label, witness=witness) if args.key else dict(
                id=uid, prompt=BASE + question + " Give a yes or no verdict first. "
                "Prove the answer, specifying the first failed index where applicable.")
            print(json.dumps(row, ensure_ascii=False))
