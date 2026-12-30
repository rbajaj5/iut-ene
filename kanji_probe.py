"""Leave-one-page-out retrieval on transcribed Japanese text. Python 3.10+."""

import argparse
import json
from hashlib import sha256
import re
from collections import Counter, defaultdict
from math import sqrt
from unicodedata import normalize

# Official dataset description and label map are linked in NLP.md.
KMNIST = frozenset("おきすつなはまやれを")
KANJI_RUN = re.compile(r"[一-鿿]{2,}")
JAPANESE = re.compile(r"[一-鿿ぁ-ゖァ-ヺー]")
HAN = re.compile(r"[一-鿿]")
BUDGETS = {"kana": 0, "kanji_1": 1, "kanji_2": 2, "kanji_4": 4, "kanji_8": 8}
MODES = ("frequency", "kmnist", *BUDGETS, "japanese")


def clean(s):
    s = re.sub(r"<visual_element\b.*?</visual_element>", "", s, flags=re.S)
    s = re.sub(r"<[^>\n]*>", " ", s) if "<td" in s else s
    return normalize("NFC", s)


def features(left, right, mode):
    """Sets of sided character n-grams. Width is fixed BEFORE filtering."""
    if mode not in MODES:
        raise ValueError("unknown feature set")
    if mode == "frequency":
        return frozenset()
    out = set()
    for side, text in enumerate((left[::-1][:12], right[:12])):
        if mode == "kmnist":
            text = "".join(c for c in text if c in KMNIST)
        if mode in BUDGETS:
            remaining = BUDGETS[mode]
            kept = []
            for c in text:
                if HAN.fullmatch(c):
                    if not remaining:
                        continue
                    remaining -= 1
                kept.append(c)
            text = "".join(kept)
        if text:
            out.add((side, "^", text[0]))
        for width in (1, 2, 3):
            for k in range(len(text)-width+1):
                out.add((side, width, text[k:k+width]))
    return frozenset(out)


def records(pages, task):
    """The target string and its position do not enter the feature vector."""
    if task not in ("whole_run", "last_character"):
        raise ValueError("unknown masking task")
    for page, text in enumerate(pages, start=2):
        for m in KANJI_RUN.finditer(text):
            cut = m.start() if task == "whole_run" else m.end()-1
            left = "".join(JAPANESE.findall(text[:cut]))[-12:]
            right = "".join(JAPANESE.findall(text[m.end():]))[:12]
            yield page, text[cut:m.end()], left, right


def evaluate(rows, mode, targets=None):
    """Each label's best training example determines its score. Ties use frequency."""
    vectors = [features(l, r, mode) for _, _, l, r in rows]
    index = defaultdict(list)
    train_freq = Counter()
    page_freq = defaultdict(Counter)
    for i, (page, label, _, _) in enumerate(rows):
        train_freq[label] += 1
        page_freq[page][label] += 1
        for token in vectors[i]:
            index[token].append(i)

    result = {}
    for page in sorted(page_freq):
        counts = train_freq - page_freq[page]
        hits = [0, 0, 0]
        for i, (held_page, truth, _, _) in enumerate(rows):
            if page != held_page or not counts[truth]:
                continue
            common = Counter(j for token in vectors[i] for j in index[token]
                             if rows[j][0] != page)
            best = defaultdict(float)
            for j, matches in common.items():
                score = matches / sqrt(len(vectors[i]) * len(vectors[j]))
                label = rows[j][1]
                best[label] = max(best[label], score)
            ranking = sorted(counts, key=lambda t: (-best[t], -counts[t], t))
            if targets is not None and page == 11 and truth == "両立的":
                targets.append(ranking.index(truth) + 1)
            hits[0] += 1
            hits[1] += ranking[0] == truth
            hits[2] += truth in ranking[:5]
        result[page] = hits
    return result


def run(raw_pages):
    if not isinstance(raw_pages, list) or len(raw_pages) < 2 or not all(
            isinstance(s, str) for s in raw_pages):
        raise ValueError("supply an array with one string per page, starting with p. 2")
    pages = list(map(clean, raw_pages))
    chars = JAPANESE.findall("".join(pages))
    kanji = list(filter(HAN.fullmatch, chars))
    out = {"pages": len(pages), "jp_characters": len(chars), "kanji": len(kanji),
           "kanji_types": len(set(kanji)), "kmnist_supported_instances": sum(
               c in KMNIST for c in chars), "kanji_in_kmnist": len(set(kanji) & KMNIST)}
    # Fingerprint what affects the downstream tasks. Collapse non-Japanese
    # separators to a space while preserving the boundaries between runs.
    canonical = [re.sub(r"[^一-鿿ぁ-ゖァ-ヺー]+", " ", p).strip() for p in pages]
    out["normalized_sha256"] = sha256(
        "\n".join(canonical).encode("utf-8")).hexdigest()
    out["candidate_substrings"] = {
        word: sum(p.count(word) for p in pages)
        for word in ("共通", "個別", "両立的")
    }
    for task in ("whole_run", "last_character"):
        rows = list(records(pages, task))
        report = {"all_positions": len(rows), "modes": {}}
        for mode in MODES:
            focus = [] if task == "whole_run" else None
            by_page = evaluate(rows, mode, focus)
            n, hit, top5 = map(sum, zip(*by_page.values())) if by_page else (0, 0, 0)
            report["modes"][mode] = {
                "eligible": n, "top1": hit, "top5": top5,
                "by_page_n_top1_top5": by_page}
            if focus:
                report["modes"][mode]["p11_compatibility_ranks"] = focus
        out[task] = report
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pages", help="UTF-8 JSON list of Japanese page strings")
    args = parser.parse_args()
    with open(args.pages, encoding="utf-8") as source:
        print(json.dumps(run(json.load(source)), indent=1, ensure_ascii=False))
