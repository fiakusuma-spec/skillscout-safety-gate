"""Mutation test for the decision engine (GOV-06 strength check).

Removes each D2 reason code from a temporary copy of decision_engine.py, one at a time, and
confirms that check_engine.py fails on that copy. A mutant that survives means an invariant is
missing. Standard library only; the package itself is never modified.

Usage:  python3 -I governance/mutation_test.py <package_root>
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

MUTANTS = [  # (label, reason code, which occurrence: None = all)
    ("track-unknown", "TRACK-UNKNOWN", None), ("required-missing", "REQUIRED-CHECK-MISSING", None),
    ("na-not-permitted", "NA-NOT-PERMITTED", None), ("status-not-permitted-1", "STATUS-NOT-PERMITTED", 0),
    ("status-not-permitted-2", "STATUS-NOT-PERMITTED", 1), ("unknown-check-id", "UNKNOWN-CHECK-ID", None),
    ("suspect", "EVIDENCE-SUSPECT", None), ("incomplete", "EVIDENCE-INCOMPLETE", None),
    ("tier1", "TIER1-INCOMPLETE", None), ("not-pinned", "TARGET-NOT-PINNED", None),
    ("substitution", "INSTALL-SUBSTITUTION-RISK", None), ("snapshot", "REMOTE-SNAPSHOT-MISSING", None), ("snapshot-stale", "REMOTE-SNAPSHOT-STALE", None),
    ("condition-failed", "CONDITION-FAILED", None), ("post-operation", "POST-OPERATION-EVIDENCE-REQUIRED", None),
    ("concern-unconditioned", "CONCERN-UNCONDITIONED", None),
]


def run_one(root: str, work: str, label: str, code: str, nth) -> tuple[str, bool]:
    dest = os.path.join(work, label)
    shutil.copytree(os.path.join(root, "governance"), os.path.join(dest, "governance"),
                    ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(os.path.join(root, "tests"), os.path.join(dest, "tests"))
    shutil.copytree(os.path.join(root, "skillscout-safety-gate"), os.path.join(dest, "skillscout-safety-gate"))
    path = os.path.join(dest, "governance", "decision_engine.py")
    with open(path, encoding="utf-8") as fh:
        src = fh.read()
    hits = list(re.finditer(r'(reasons\.add|problems\.append)\("' + re.escape(code) + r'"\)', src))
    if not hits or (nth is not None and nth >= len(hits)):
        return label, False
    for m in reversed(hits if nth is None else [hits[nth]]):
        src = src[:m.start()] + "None" + src[m.end():]
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(src)
    r = subprocess.run([sys.executable, "-I", "-B", os.path.join(dest, "governance", "check_engine.py"), dest, "--mutation-smoke"],
                       capture_output=True, text=True)
    return label, r.returncode != 0


def main() -> int:
    root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
    with tempfile.TemporaryDirectory() as work:
        with ThreadPoolExecutor(max_workers=min(8, os.cpu_count() or 2)) as ex:
            results = list(ex.map(lambda m: run_one(root, work, *m), MUTANTS))
    survived = [label for label, detected in results if not detected]
    for label, detected in results:
        print(f"{'DETECTED' if detected else 'SURVIVED'} {label}")
    if survived:
        print(f"FAIL mutation test: {len(survived)} of {len(results)} mutants survived")
        return 1
    print(f"PASS mutation test: all {len(results)} engine mutants detected")
    return 0


if __name__ == "__main__":
    sys.exit(main())
