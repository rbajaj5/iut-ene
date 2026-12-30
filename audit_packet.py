"""Print the mathematical audit as a standalone Markdown document, offline."""

import argparse
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
NOTES = ("AUDIT.md", "top_proof.md", "top_three.md",
         "excess.md", "excess_proof.md", "local_excess.md",
         "conductor.md", "representative.md", "ramification.md",
         "fixed_curve.md", "height.md", "adelic.md", "union.md", "graded.md",
         "kummer.md", "repair.md", "sources.md", "spectra.md", "hulls.md",
         "transport.md", "witt.md")
CODE = ("top_three.py", "test_top_three.py",
        "excess.py", "test_excess.py", "test_local_excess.py",
        "conductor.py", "test_conductor.py", "test_fixed_curve.py",
        "height_bound.py", "test_height_bound.py", "adelic.py", "test_adelic.py",
        "union_volume.py", "test_union_volume.py", "kummer.py", "test_graded.py",
        "test_kummer.py", "spectra.py", "hulls.py", "transport.py", "witt.py")
EXTRAS = ("exceptions41.csv", "catalogue.json", "catalogue.mjs", "verify_41.cpp")
LANG = {".py":"python", ".mjs":"javascript", ".cpp":"cpp", ".json":"json", ".csv":"csv"}


def packet(include_code=False, top=False):
    for name in NOTES[:3] if top else NOTES:
        doc = (ROOT/name).read_text(encoding="utf-8")
        if top and name == "AUDIT.md":
            doc = doc.split("The [single-file review]")[0]
            doc = "# Independent review of the first three multiplicities\n\n" + doc[doc.index("## Prompt"):]
        # Replace relative links with filenames, preserving public sources.
        doc = re.sub(r'\[([^\]\n]+)\]\(([\w.]+\.(?:md|py|csv|json|mjs|cpp))(?:#[^)]*)?\)',
                     r'\1 (\2)', doc)
        yield "## File " + name + "\n\n" + doc.rstrip()
    files = ("exceptions41.csv",) if top else (CODE+EXTRAS if include_code else ())
    for name in files:
        doc = (ROOT/name).read_text(encoding="utf-8")
        lang = LANG[Path(name).suffix]
        yield "## File " + name + "\n\n~~~" + lang + "\n" + doc.rstrip() + "\n~~~"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--code", action="store_true", help="include code, data and relevant tests")
    mode.add_argument("--top", action="store_true", help="compact review of the three largest exponents")
    args = parser.parse_args()
    sys.stdout.buffer.write(("\n\n---\n\n".join(packet(args.code, args.top)) + "\n").encode("utf-8"))
