"""Deterministic release build.

  python3 -I governance/build_release.py            build dist/, RELEASE_DIGESTS.txt, FILE_HASHES_SHA256.txt
  python3 -I governance/build_release.py --verify   rebuild in memory; fail unless the skill and GPT archives
                                                    match RELEASE_DIGESTS.txt byte for byte (reproducibility)

Archives are ZIP_STORED with fixed timestamps, sorted entries, mode 0644 and no extra
fields, so identical inputs give identical bytes on any platform. Standard library only.
"""
from __future__ import annotations

import hashlib
import io
import json
import os
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
VERSION = "1.2.1-rc.1"
SKILL_DIR = "skillscout-safety-gate"
FIXED_TIME = (2026, 12, 11, 0, 0, 0)
EXCLUDE_DIRS = {"dist", ".git", "__pycache__"}
ALLOWED_HIDDEN = {".github/workflows/release.yml", ".gitignore"}
SKILL_ZIP = f"skillscout-safety-gate-v{VERSION}-skill.zip"
GPT_ZIP = f"skillscout-safety-gate-v{VERSION}-chatgpt-gpt.zip"
SRC_ZIP = f"skillscout-safety-gate-v{VERSION}-source.zip"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read(rel: str) -> bytes:
    with open(os.path.join(ROOT, rel), "rb") as fh:
        return fh.read()


def source_files() -> list[str]:
    out = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        rel_dir = os.path.relpath(dirpath, ROOT)
        dirnames[:] = sorted(d for d in dirnames if d not in EXCLUDE_DIRS)
        for f in filenames:
            rel = os.path.normpath(os.path.join(rel_dir, f)).replace(os.sep, "/")
            if rel.startswith("./"):
                rel = rel[2:]
            if f.endswith(".pyc"):
                continue
            out.append(rel)
    return sorted(out)


def make_zip(entries: list[tuple[str, bytes]]) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_STORED) as zf:
        for name, data in sorted(entries):
            info = zipfile.ZipInfo(name, date_time=FIXED_TIME)
            info.compress_type = zipfile.ZIP_STORED
            info.create_system = 3
            info.external_attr = (0o100644 & 0xFFFF) << 16
            zf.writestr(info, data)
    return buf.getvalue()


def skill_zip() -> bytes:
    entries = []
    for rel in source_files():
        if rel.startswith(SKILL_DIR + "/"):
            entries.append((rel, read(rel)))
    return make_zip(entries)


def gpt_zip() -> bytes:
    top = "skillscout-safety-gate-chatgpt-gpt"
    entries = [
        (f"{top}/INSTRUCTIONS.txt", read("adapters/chatgpt-custom-gpt/INSTRUCTIONS.txt")),
        (f"{top}/README.md", read("adapters/chatgpt-custom-gpt/README.md")),
        (f"{top}/knowledge/SKILL.md", read(f"{SKILL_DIR}/SKILL.md")),
        (f"{top}/knowledge/SECURITY_AND_QUALITY_RUBRIC.md", read(f"{SKILL_DIR}/references/SECURITY_AND_QUALITY_RUBRIC.md")),
        (f"{top}/knowledge/OUTPUT_SCHEMA.md", read(f"{SKILL_DIR}/references/OUTPUT_SCHEMA.md")),
        (f"{top}/LICENSE", read("LICENSE")),
    ]
    return make_zip(entries)


def digests_text(skill: bytes, gpt: bytes) -> str:
    return (f"{sha256(skill)}  {SKILL_ZIP}\n"
            f"{sha256(gpt)}  {GPT_ZIP}\n")


def build() -> int:
    skill, gpt = skill_zip(), gpt_zip()
    with open(os.path.join(ROOT, "RELEASE_DIGESTS.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(digests_text(skill, gpt))
    files = [f for f in source_files() if f != "FILE_HASHES_SHA256.txt"]
    manifest = "".join(f"{sha256(read(f))}  {f}\n" for f in files)
    with open(os.path.join(ROOT, "FILE_HASHES_SHA256.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(manifest)
    src = make_zip([(f"skillscout-safety-gate-v{VERSION}/{f}", read(f)) for f in source_files()])
    dist = os.path.join(ROOT, "dist")
    os.makedirs(dist, exist_ok=True)
    outputs = {SKILL_ZIP: skill, "skillscout-safety-gate.skill": skill, GPT_ZIP: gpt, SRC_ZIP: src}
    for name, data in outputs.items():
        with open(os.path.join(dist, name), "wb") as fh:
            fh.write(data)
    with open(os.path.join(dist, "DIST_SHA256SUMS.txt"), "w", encoding="utf-8", newline="\n") as fh:
        for name in sorted(outputs):
            fh.write(f"{sha256(outputs[name])}  {name}\n")
    print(json.dumps({n: sha256(d) for n, d in sorted(outputs.items())}, indent=1))
    return 0


def verify() -> int:
    want = open(os.path.join(ROOT, "RELEASE_DIGESTS.txt"), encoding="utf-8").read()
    got = digests_text(skill_zip(), gpt_zip())
    if want != got:
        print("FAIL reproducible build: rebuilt archives differ from RELEASE_DIGESTS.txt")
        print("committed:\n" + want + "rebuilt:\n" + got)
        return 1
    print("PASS reproducible build: skill and GPT archives match RELEASE_DIGESTS.txt")
    return 0


if __name__ == "__main__":
    sys.exit(verify() if "--verify" in sys.argv else build())
