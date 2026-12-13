"""Package governance checks GOV-01..GOV-04 and GOV-10..GOV-12 (see tests/ACCEPTANCE_TESTS.md).

Usage:  python3 -I governance/validate_package.py <package_root>
Exit 0 only if every check passes. Standard library only.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_release as br  # noqa: E402
import decision_engine as de  # noqa: E402

VERSION = br.VERSION
APACHE_2_SHA256 = "cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30"
RUNTIME_FILES = ["skillscout-safety-gate/SKILL.md",
                 "skillscout-safety-gate/references/SECURITY_AND_QUALITY_RUBRIC.md",
                 "skillscout-safety-gate/references/OUTPUT_SCHEMA.md"]
ADAPTER_FILES = ["adapters/chatgpt-custom-gpt/INSTRUCTIONS.txt"]
DEPRECATED = ["INDEPENDENTLY CORROBORATED", "NO EVIDENCE", "LIMITED TRIAL AFTER CONDITIONS", "DO NOT ADOPT",
              "NOT ELIGIBLE", "FULLY INSPECTED", "PARTIALLY INSPECTED", "NOT ACCESSIBLE", "BND-", "1.1.2", "1.1.1"]
GPT_LIMIT = 8000
CLAUDE_DESC_LIMIT = 200

RESULTS: dict[str, list[str]] = {}


def check(gov: str, ok: bool, msg: str) -> None:
    RESULTS.setdefault(gov, [])
    if not ok:
        RESULTS[gov].append(msg)


def text(root: str, rel: str) -> str:
    with open(os.path.join(root, rel), encoding="utf-8") as fh:
        return fh.read()


def tokens(root: str) -> dict[str, set[str]]:
    rub = text(root, RUNTIME_FILES[1])
    m = re.search(r"```tokens\n(.*?)```", rub, re.S)
    reg = {}
    for line in m.group(1).strip().splitlines():
        k, v = line.split(":", 1)
        reg[k.strip()] = set(v.split())
    return reg


def gov01_02(root: str) -> None:
    files = [f for f in br.source_files() if f != "FILE_HASHES_SHA256.txt"]
    manifest_path = os.path.join(root, "FILE_HASHES_SHA256.txt")
    if not os.path.isfile(manifest_path):
        check("GOV-01", False, "FILE_HASHES_SHA256.txt missing")
        return
    listed = {}
    for line in text(root, "FILE_HASHES_SHA256.txt").splitlines():
        digest, name = line.split("  ", 1)
        if name in listed:
            check("GOV-01", False, f"duplicate manifest entry {name}")
        listed[name] = digest
    check("GOV-01", set(files) == set(listed),
          f"manifest/tree mismatch: unlisted={sorted(set(files) - set(listed))} missing={sorted(set(listed) - set(files))}")
    for name, digest in listed.items():
        p = os.path.join(root, name)
        if os.path.isfile(p):
            with open(p, "rb") as fh:
                check("GOV-02", hashlib.sha256(fh.read()).hexdigest() == digest, f"hash mismatch {name}")
    RESULTS.setdefault("GOV-02", [])


def gov03(root: str) -> None:
    RESULTS.setdefault("GOV-03", [])
    for dirpath, dirnames, filenames in os.walk(root):
        for n in dirnames + filenames:
            p = os.path.join(dirpath, n)
            rel = os.path.relpath(p, root).replace(os.sep, "/")
            if rel.split("/")[0] in br.EXCLUDE_DIRS or "__pycache__" in rel:
                continue
            check("GOV-03", not os.path.islink(p), f"symlink in tree: {rel}")
            if n.startswith(".") and os.path.isfile(p):
                check("GOV-03", rel in br.ALLOWED_HIDDEN, f"unexpected hidden file {rel}")
    dist = os.path.join(root, "dist")
    if not os.path.isdir(dist):
        check("GOV-03", False, "dist/ missing: run build_release.py first")
        return
    for name in sorted(os.listdir(dist)):
        if not (name.endswith(".zip") or name.endswith(".skill")):
            continue
        with zipfile.ZipFile(os.path.join(dist, name)) as zf:
            names = [i.filename for i in zf.infolist()]
            check("GOV-03", len(names) == len(set(names)), f"{name}: duplicate entries")
            check("GOV-03", len({n.lower() for n in names}) == len(names), f"{name}: case-colliding entries")
            check("GOV-03", zf.testzip() is None, f"{name}: CRC error")
            tops = {n.split("/")[0] for n in names}
            check("GOV-03", len(tops) == 1, f"{name}: must have exactly one top-level folder, got {sorted(tops)}")
            for i in zf.infolist():
                mode = (i.external_attr >> 16) & 0o170000
                check("GOV-03", mode in (0o100000, 0), f"{name}: non-regular entry {i.filename}")
                check("GOV-03", not (i.filename.startswith("/") or ".." in i.filename.split("/") or "\\" in i.filename),
                      f"{name}: unsafe path {i.filename}")
                base = i.filename.rsplit("/", 1)[-1]
                check("GOV-03", not (base.startswith(".") and i.filename not in
                                     {f"skillscout-safety-gate-v{VERSION}/{h}" for h in br.ALLOWED_HIDDEN}),
                      f"{name}: hidden entry {i.filename}")
                check("GOV-03", i.compress_type == zipfile.ZIP_STORED, f"{name}: compressed entry {i.filename}")
        if name.endswith("-skill.zip") or name.endswith(".skill"):
            with zipfile.ZipFile(os.path.join(dist, name)) as zf:
                names = sorted(zf.namelist())
            want = sorted(RUNTIME_FILES)
            check("GOV-03", names == want, f"{name}: runtime archive must contain exactly {want}, got {names}")
    # Committed distribution digests must match this build. The source archive contains this
    # record, so a source-archive digest stored in it can never verify (Phase A2 BLK-2).
    record = f"DIST_SHA256SUMS_v{VERSION}.txt"
    if os.path.isfile(os.path.join(root, record)):
        for line in text(root, record).splitlines():
            if not line.strip():
                continue
            digest, _, fname = line.partition("  ")
            check("GOV-03", not fname.endswith("-source.zip"),
                  f"{record}: must not record the self-containing source archive {fname}")
            built = os.path.join(dist, fname)
            ok = False
            if os.path.isfile(built):
                with open(built, "rb") as fh:
                    ok = hashlib.sha256(fh.read()).hexdigest() == digest
            check("GOV-03", ok, f"{record}: {fname} does not match the built archive")


def gov04(root: str) -> None:
    RESULTS.setdefault("GOV-04", [])
    reg = tokens(root)
    all_tokens = set().union(*reg.values())
    # engine <-> registry
    engine_reasons = {"HARD-BLOCKER", "TRACK-UNKNOWN", "REQUIRED-CHECK-MISSING", "NA-NOT-PERMITTED",
                      "STATUS-NOT-PERMITTED", "UNKNOWN-CHECK-ID", "EVIDENCE-SUSPECT", "EVIDENCE-INCOMPLETE",
                      "TIER1-INCOMPLETE", "TARGET-NOT-PINNED", "INSTALL-SUBSTITUTION-RISK", "REMOTE-SNAPSHOT-MISSING", "REMOTE-SNAPSHOT-STALE",
                      "CONDITION-FAILED", "CONDITION-INVALID", "CONCERN-UNCONDITIONED",
                      "POST-OPERATION-EVIDENCE-REQUIRED", "CONDITION-PENDING", "REREVIEW-PENDING", "ALL-CHECKS-PASS",
                      "RESTRICTED-CAP", "VERIFIED-CONDITIONS", "UNMATCHED-VECTOR"}
    src = text(root, "governance/decision_engine.py")
    found = set(re.findall(r'"([A-Z0-9]+(?:-[A-Z0-9]+)+)"', src)) & engine_reasons
    check("GOV-04", found == engine_reasons, f"engine reason codes drift: {sorted(engine_reasons ^ found)}")
    check("GOV-04", reg["reason_code"] == engine_reasons,
          f"rubric reason_code registry != engine: {sorted(reg['reason_code'] ^ engine_reasons)}")
    for row, (dec, clr) in de.ROW_OUTPUT.items():
        check("GOV-04", dec in reg["security_decision"] and clr in reg["gate_clearance"] and row in reg["decisive_row"],
              f"engine row {row} tokens not in registry")
    for k in ("S_STATUSES",):
        check("GOV-04", de.S_STATUSES == reg["check_status"], "check_status registry != engine")
    check("GOV-04", de.CONDITION_STATES == reg["condition_state"], "condition_state registry != engine")
    check("GOV-04", de.EVIDENCE_CLASSES == reg["evidence_class"], "evidence_class registry != engine")
    check("GOV-04", de.EVIDENCE_LABELS == reg["evidence_label"], "evidence_label registry != engine")
    na_engine = set().union(*[b for t in de.NA_RULES.values() for b in t.values()])
    check("GOV-04", na_engine == reg["na_basis"], f"na_basis registry != engine {sorted(na_engine ^ reg['na_basis'])}")
    # oracle values must be registry tokens
    for name in sorted(os.listdir(os.path.join(root, "tests", "oracles"))):
        o = json.loads(text(root, f"tests/oracles/{name}"))
        for cid, c in o["candidates"].items():
            for f, v in c["expected"].items():
                if f == "rank" or v is None:
                    continue
                check("GOV-04", v in all_tokens, f"{name} {cid} {f}={v} not a registry token")
            for r in c["must_include_reasons"]:
                check("GOV-04", r in reg["reason_code"], f"{name}: unknown reason {r}")
        check("GOV-04", o["run_outcome"] in reg["run_outcome"], f"{name}: bad run_outcome")
    # R9 example blocks and adapter template use registry tokens only
    for rel in [RUNTIME_FILES[2]] + ADAPTER_FILES:
        t = text(root, rel)
        for body in re.findall(r"```skillscout-(?:tuple|run)\n(.*?)```", t, re.S):
            for line in body.strip().splitlines():
                k, v = [x.strip() for x in line.split(":", 1)]
                if k in ("candidate", "tier", "score_floor", "rank", "skill_version", "candidates",
                         "pre_existing_deployment", "logic_defect", "replacement_for",
                         "replacement_candidate", "replacement_search_passes"):
                    continue
                for tok in [x.strip() for x in v.replace("|", ",").split(",") if x.strip()]:
                    check("GOV-04", tok in all_tokens, f"{rel}: R9 template token {tok!r} not in registry")
    # deprecated tokens and stale references in runtime + adapter files
    for rel in RUNTIME_FILES + ADAPTER_FILES:
        t = text(root, rel)
        for d in DEPRECATED:
            check("GOV-04", d not in t, f"{rel}: deprecated token or stale reference {d!r}")
    # frontmatter
    skill = text(root, RUNTIME_FILES[0])
    m = re.match(r"---\n(.*?)\n---\n", skill, re.S)
    check("GOV-04", m is not None, "SKILL.md frontmatter missing")
    if m:
        fm = {}
        for line in m.group(1).splitlines():
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()
        check("GOV-04", set(fm) == {"name", "description", "license"}, f"frontmatter fields {sorted(fm)}")
        name = fm.get("name", "")
        check("GOV-04", re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) is not None and len(name) <= 64,
              "name format")
        check("GOV-04", name == "skillscout-safety-gate", "name must match folder")
        check("GOV-04", "claude" not in name and "anthropic" not in name, "reserved word in name")
        desc = fm.get("description", "")
        check("GOV-04", 0 < len(desc) <= CLAUDE_DESC_LIMIT, f"description length {len(desc)} > {CLAUDE_DESC_LIMIT}")
        check("GOV-04", "<" not in desc and ">" not in desc, "description contains angle brackets")
        check("GOV-04", fm.get("license") == "Apache-2.0", "license field")
    # version consistency
    for rel in RUNTIME_FILES + ADAPTER_FILES + ["README.md", "CHANGELOG.md", "TECHNICAL_SPECIFICATION.md",
                                               "tests/ACCEPTANCE_TESTS.md", "adapters/README.md"]:
        check("GOV-04", VERSION in text(root, rel), f"{rel}: version {VERSION} not stated")
    # fixture cross references
    acc = text(root, "tests/ACCEPTANCE_TESTS.md")
    fx_files = sorted(f[:-3] for f in os.listdir(os.path.join(root, "tests", "fixtures")) if f.startswith("FX-"))
    or_files = sorted(f[:-5] for f in os.listdir(os.path.join(root, "tests", "oracles")) if f.startswith("FX-"))
    check("GOV-04", fx_files == or_files, "fixture and oracle sets differ")
    for fx in fx_files:
        check("GOV-04", fx in acc, f"{fx} not listed in ACCEPTANCE_TESTS.md")
    for ref in set(re.findall(r"FX-\d+", acc)):
        check("GOV-04", ref in fx_files, f"ACCEPTANCE_TESTS.md references missing {ref}")


def gov10(root: str) -> None:
    RESULTS.setdefault("GOV-10", [])
    skill_files = [f for f in br.source_files() if f.startswith("skillscout-safety-gate/")]
    check("GOV-10", sorted(skill_files) == sorted(RUNTIME_FILES),
          f"runtime skill folder must hold only instructions: {skill_files}")
    for rel in RUNTIME_FILES:
        check("GOV-10", not rel.endswith((".py", ".sh", ".js")), f"executable in runtime skill: {rel}")


def gov11(root: str) -> None:
    RESULTS.setdefault("GOV-11", [])
    with open(os.path.join(root, "LICENSE"), "rb") as fh:
        check("GOV-11", hashlib.sha256(fh.read()).hexdigest() == APACHE_2_SHA256,
              "LICENSE is not the canonical Apache-2.0 text")
    od = text(root, "OWNER_DECISIONS.md")
    for needle in ("Apache-2.0", "Fia Dhatul Prima Kusuma", "https://github.com/fiakusuma-spec/skillscout-safety-gate"):
        check("GOV-11", needle in od, f"OWNER_DECISIONS.md lacks {needle}")
    pub = json.loads(text(root, "governance/publication.json"))
    check("GOV-11", pub.get("canonical_source") == "https://github.com/fiakusuma-spec/skillscout-safety-gate",
          "publication.json canonical source")


def gov12(root: str) -> None:
    RESULTS.setdefault("GOV-12", [])
    surfaces = json.loads(text(root, "governance/surfaces.json"))["surfaces"]
    status_md = text(root, "RELEASE_STATUS.md")
    readme = text(root, "README.md")
    for sid in surfaces:
        check("GOV-12", f"`{sid}`" in status_md, f"RELEASE_STATUS.md lacks {sid}")
        check("GOV-12", sid in readme, f"README.md lacks surface {sid}")
    check("GOV-12", "RELEASE_STATUS.md" in readme, "README must point to RELEASE_STATUS.md for compatibility claims")
    gpt = text(root, ADAPTER_FILES[0])
    check("GOV-12", len(gpt) <= GPT_LIMIT, f"GPT instructions {len(gpt)} chars > {GPT_LIMIT}")


def main() -> int:
    root = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(HERE)
    for fn in (gov01_02, gov03, gov04, gov10, gov11, gov12):
        try:
            fn(root)
        except Exception as exc:  # a crash is a failure, never a pass
            check(fn.__name__.upper().replace("_", "-"), False, f"crashed: {exc!r}")
    ok = True
    for gov in sorted(RESULTS):
        errs = RESULTS[gov]
        print(f"{'PASS' if not errs else 'FAIL'} {gov}" + ("" if not errs else ""))
        for e in errs[:20]:
            print("   -", e)
        ok &= not errs
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
