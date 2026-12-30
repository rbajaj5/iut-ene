"""Print the mathematical audit as a standalone Markdown document, offline."""

import argparse
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
NOTES = ("AUDIT.md", "excess.md", "excess_proof.md", "local_excess.md",
         "conductor.md", "representative.md", "ramification.md",
         "fixed_curve.md", "height.md", "adelic.md", "union.md", "graded.md",
         "kummer.md", "repair.md", "sources.md", "spectra.md", "hulls.md",
         "transport.md", "witt.md")
CODE = ("excess.py", "test_excess.py", "test_local_excess.py",
        "conductor.py", "test_conductor.py", "test_fixed_curve.py",
        "height_bound.py", "test_height_bound.py", "adelic.py", "test_adelic.py",
        "union_volume.py", "test_union_volume.py", "kummer.py", "test_graded.py",
        "test_kummer.py", "spectra.py", "hulls.py", "transport.py", "witt.py")


def packet(include_code=False):
    for name in NOTES:
        doc = (ROOT/name).read_text(encoding="utf-8")
        # Replace relative links with filenames, preserving public sources.
        doc = re.sub(r'\[([^\]\n]+)\]\(([\w.]+\.(?:md|py))(?:#[^)]*)?\)',
                     r'\1 (\2)', doc)
        yield "## File " + name + "\n\n" + doc.rstrip()
    if include_code:
        for name in CODE:
            doc = (ROOT/name).read_text(encoding="utf-8")
            yield "## File " + name + "\n\n~~~python\n" + doc.rstrip() + "\n~~~"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--code", action="store_true", help="also include the volume code and tests")
    args = parser.parse_args()
    sys.stdout.buffer.write(("\n\n---\n\n".join(packet(args.code)) + "\n").encode("utf-8"))
