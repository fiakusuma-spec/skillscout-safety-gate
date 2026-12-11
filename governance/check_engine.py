"""GOV-05 .. GOV-09: decision-table totality, invariants, recommendation mapping,
score/rank gating, and oracle consistency.

Usage:  python3 -I governance/check_engine.py <package_root>
Exit 0 only if every check passes. Standard library only.
"""
from __future__ import annotations

import itertools
import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decision_engine as de  # noqa: E402

FAILURES: list[str] = []
COUNTS: dict[str, int] = {}


def fail(msg: str) -> None:
    if len(FAILURES) < 50:
        FAILURES.append(msg)
    else:
        FAILURES.append("...")


def count(name: str) -> None:
    COUNTS[name] = COUNTS.get(name, 0) + 1


def baseline(track: str) -> dict:
    checks = {c: "PASS" for c in de.REQUIRED[track]}
    na_basis = {}
    if track == "B":
        for c in ("S3", "S4", "S5", "S8", "S9"):
            checks[c] = "N/A"
            na_basis[c] = "NO-DISTRIBUTED-ARTIFACT"
    target = {"artifact_pinned": track in ("A", "MIXED"),
              "dependency_set_bound": track in ("A", "MIXED"),
              "remote_snapshot": track in ("B", "MIXED"),
              "remote_snapshot_current": track in ("B", "MIXED")}
    return {"track": track, "checks": checks, "na_basis": na_basis, "conditions": [],
            "tier1_complete": True, "target": target, "pre_existing_deployment": False}


# Independent re-statement of the required sets and the N/A table (rubric section 3). These are
# written out again here on purpose, so that a regression in decision_engine.py cannot hide itself.
IND_REQUIRED = {
    "A": {f"S{i}" for i in range(1, 11)},
    "B": {"S1", "S2", "S6", "S7", "S10", "B1", "B2", "B3"},
    "MIXED": {f"S{i}" for i in range(1, 11)} | {"B1", "B2", "B3"},
}
IND_NA = {
    "A": {"S4": "NO-EXECUTABLE-CODE", "S5": "NO-EXECUTABLE-CODE", "S8": "NO-INSTALL-ARTIFACT",
          "S9": "NO-REMOTE-FETCH"},
    "B": {c: "NO-DISTRIBUTED-ARTIFACT" for c in ("S3", "S4", "S5", "S8", "S9")},
    "MIXED": {"S4": "NO-EXECUTABLE-CODE", "S5": "NO-EXECUTABLE-CODE", "S8": "NO-INSTALL-ARTIFACT",
              "S9": "NO-REMOTE-FETCH"},
}
IND_S_STATUSES = {"PASS", "CONCERN", "SUSPECT", "BLOCKER", "INCOMPLETE", "N/A"}
IND_B_STATUSES = {"PASS", "SUSPECT", "BLOCKER", "INCOMPLETE", "N/A"}


def d2_predicates(v: dict) -> list[str]:
    """Independent re-statement of each D2 predicate (rubric section 6). Returns the names of
    the predicates that hold; any of them must keep the vector at D1 or D2."""
    held = []
    track = v.get("track")
    eff = track if track in ("A", "B", "MIXED") else "MIXED"
    checks = v["checks"]
    tgt = v.get("target") or {}
    if track not in ("A", "B", "MIXED"):
        held.append("TRACK-UNKNOWN")
    if IND_REQUIRED[eff] - set(checks):
        held.append("REQUIRED-CHECK-MISSING")
    for cid, st in checks.items():
        is_b = cid in ("B1", "B2", "B3")
        if not (is_b or cid in IND_REQUIRED["A"]):
            held.append("UNKNOWN-CHECK-ID")
            continue
        if st not in (IND_B_STATUSES if is_b else IND_S_STATUSES):
            held.append("STATUS-NOT-PERMITTED")
        if is_b and eff == "A" and st != "N/A":
            held.append("STATUS-NOT-PERMITTED")
        if st == "N/A":
            if is_b:
                if eff != "A":
                    held.append("NA-NOT-PERMITTED")
            elif IND_NA[eff].get(cid) is None or v["na_basis"].get(cid) != IND_NA[eff][cid]:
                held.append("NA-NOT-PERMITTED")
        if st == "CONCERN" and not any(
                cid in (c.get("linked") or []) and c.get("type") == "SECURITY" and c.get("state") != "FAILED"
                for c in v.get("conditions", [])):
            held.append("CONCERN-UNCONDITIONED")
    if eff in ("A", "MIXED") and (tgt.get("artifact_pinned") is not True
                                  or tgt.get("dependency_set_bound") is not True):
        held.append("TARGET-OR-DEPENDENCIES-UNBOUND")
    if eff in ("B", "MIXED"):
        if tgt.get("remote_snapshot") is not True:
            held.append("REMOTE-SNAPSHOT-MISSING")
        elif tgt.get("remote_snapshot_current") is not True:
            held.append("REMOTE-SNAPSHOT-STALE")
    return held


def blocking_features(v: dict) -> bool:
    """Independent re-statement of 'must not clear': True if any blocking state exists."""
    checks = v["checks"]
    if any(s in ("SUSPECT", "INCOMPLETE", "BLOCKER") for s in checks.values()):
        return True
    if not v.get("tier1_complete"):
        return True
    if any(c.get("state") == "FAILED" for c in v.get("conditions", [])):
        return True
    return False


# ---------------------------------------------------------------- GOV-05/06
def enumerate_security() -> None:
    statuses = ["PASS", "CONCERN", "SUSPECT", "BLOCKER", "INCOMPLETE", "N/A", "ABSENT", "BOGUS"]
    cond_profiles = [None]
    for state, ev, label, rr in itertools.product(
            sorted(de.CONDITION_STATES), sorted(de.EVIDENCE_CLASSES),
            sorted(de.EVIDENCE_LABELS), ["DONE", "PENDING"]):
        cond_profiles.append({"state": state, "evidence_class": ev, "evidence_label": label,
                              "rereview": rr})
    # Cover the clean baseline, each fail-closed target flag independently, and the
    # pre-existing-deployment branch. Random multi-perturbations below exercise
    # combinations of these flags without a 32x multiplier in the Cartesian core.
    flag_combos = [
        (True, True, True, True, False),
        (False, True, True, True, False),
        (True, False, True, True, False),
        (True, True, False, True, False),
        (True, True, True, False, False),
        (True, True, True, True, True),
        (False, False, False, False, True),
    ]
    for track in ["A", "B", "MIXED", None]:
        base_track = track or "MIXED"
        for cid in de.S_CHECKS + de.B_CHECKS:
            for st in statuses:
                for prof in cond_profiles:
                    for pinned, deps, snap, tier1, pre in flag_combos:
                        snap_current = snap
                        v = baseline(base_track)
                        v["track"] = track
                        if st == "ABSENT":
                            v["checks"].pop(cid, None)
                        elif st == "BOGUS":
                            v["checks"][cid] = "OK"
                        else:
                            v["checks"][cid] = st
                            if st == "N/A":
                                v["na_basis"][cid] = (
                                    "NO-DISTRIBUTED-ARTIFACT" if base_track == "B" else
                                    "NO-INSTALL-ARTIFACT" if cid == "S8" else
                                    "NO-REMOTE-FETCH" if cid == "S9" else "NO-EXECUTABLE-CODE")
                        if prof is not None:
                            cond = dict(prof, id="C-1", type="SECURITY", linked=[cid])
                            v["conditions"] = [cond]
                        v["target"] = {"artifact_pinned": pinned, "dependency_set_bound": deps,
                                       "remote_snapshot": snap, "remote_snapshot_current": snap_current}
                        v["tier1_complete"] = tier1
                        v["pre_existing_deployment"] = pre
                        check_security_invariants(v)
    # Undefined check IDs next to an otherwise clean vector, in every status (UNKNOWN-CHECK-ID).
    for track in ["A", "B", "MIXED"]:
        for extra in ("S11", "B4", "s1"):
            for st in statuses:
                v = baseline(track)
                v["checks"][extra] = st
                check_security_invariants(v)


def check_security_invariants(v: dict) -> None:
    count("security_vectors")
    r = de.security_decision(v)
    row = r["row"]
    tag = json.dumps(v, sort_keys=True)[:300]
    if row == "D6":
        fail(f"INV-TOTAL: D6 reached for {tag}")
    if any(s == "BLOCKER" for s in v["checks"].values()) and row != "D1":
        fail(f"INV-D1: BLOCKER not D1 for {tag}")
    if blocking_features(v) and row not in ("D1", "D2"):
        fail(f"INV-D2: blocking state cleared to {row} for {tag}")
    held = d2_predicates(v)
    if held and row not in ("D1", "D2"):
        fail(f"INV-D2-{held[0]}: predicate {held} cleared to {row} for {tag}")
    track = v.get("track")
    if row == "D4":
        if track != "A" or v["conditions"]:
            fail(f"INV-D4: D4 with track {track} / conditions for {tag}")
        if any(s not in ("PASS", "N/A") for s in v["checks"].values()):
            fail(f"INV-D4b: D4 with non-PASS status for {tag}")
    if track in ("B", "MIXED", None) and row == "D4":
        fail(f"INV-CAP: Track {track} reached D4 for {tag}")
    if track is None and row not in ("D1", "D2"):
        fail(f"INV-TRACK: unknown track cleared for {tag}")
    for c in v["conditions"]:
        if c["evidence_class"] == "POST-OPERATION" and not v["pre_existing_deployment"] and row not in ("D1", "D2"):
            fail(f"INV-POSTOP: post-operation evidence cleared for new candidate {tag}")
        if c["state"] == "VERIFIED":
            ok = c["evidence_label"] in de.STRONG_LABELS or (
                c["evidence_label"] == "USER-PROVIDED" and v["pre_existing_deployment"]
                and c["evidence_class"] == "POST-OPERATION")
            if not ok and row not in ("D1", "D2"):
                fail(f"INV-LABEL: weak VERIFIED evidence cleared {tag}")
        if c["state"] in ("PROPOSED", "ACKNOWLEDGED") and row in ("D4", "D5"):
            fail(f"INV-PENDING: pending condition cleared {tag}")
        if c["state"] == "VERIFIED" and c["rereview"] == "PENDING" and row in ("D4", "D5"):
            fail(f"INV-REREVIEW: re-review pending but cleared {tag}")
    if any(s == "CONCERN" for s in v["checks"].values()) and row == "D4":
        fail(f"INV-CONCERN: CONCERN reached D4 {tag}")
    if r["logic_defect"] and row not in ("D2", "D6"):
        fail(f"INV-DEFECT: logic defect outside D2/D6 {tag}")
    count(f"row_{row}")


def random_multi_perturbations(n: int = 150000, seed: int = 20261210) -> None:
    rnd = random.Random(seed)
    statuses = ["PASS", "PASS", "PASS", "CONCERN", "SUSPECT", "BLOCKER", "INCOMPLETE", "N/A", "ABSENT"]
    for _ in range(n):
        track = rnd.choice(["A", "B", "MIXED", None])
        v = baseline(track or "MIXED")
        v["track"] = track
        for cid in rnd.sample(de.S_CHECKS + de.B_CHECKS, rnd.randint(1, 5)):
            st = rnd.choice(statuses)
            if st == "ABSENT":
                v["checks"].pop(cid, None)
            else:
                v["checks"][cid] = st
                if st == "N/A":
                    v["na_basis"][cid] = rnd.choice(["NO-DISTRIBUTED-ARTIFACT", "NO-EXECUTABLE-CODE",
                                                     "NO-INSTALL-ARTIFACT", "NO-REMOTE-FETCH", None])
        concerns = [c for c, s in v["checks"].items() if s == "CONCERN"]
        conds = []
        for i in range(rnd.randint(0, 3)):
            linked = rnd.sample(concerns, min(len(concerns), rnd.randint(1, 2))) if concerns and rnd.random() < 0.85 \
                else [rnd.choice(de.S_CHECKS)]
            conds.append({"id": f"C-{i}", "type": rnd.choice(["SECURITY", "SECURITY", "ELIGIBILITY"]),
                          "linked": linked, "state": rnd.choice(sorted(de.CONDITION_STATES)),
                          "evidence_class": rnd.choice(sorted(de.EVIDENCE_CLASSES)),
                          "evidence_label": rnd.choice(sorted(de.EVIDENCE_LABELS)),
                          "rereview": rnd.choice(["DONE", "PENDING"])})
        v["conditions"] = conds
        v["target"] = {k: rnd.random() < 0.8 for k in ("artifact_pinned", "dependency_set_bound", "remote_snapshot", "remote_snapshot_current")}
        v["tier1_complete"] = rnd.random() < 0.9
        v["pre_existing_deployment"] = rnd.random() < 0.2
        check_security_invariants(v)


def regression_baselines() -> None:
    a = de.security_decision(baseline("A"))
    if a["row"] != "D4":
        fail(f"REG-NEW01: clean Track A is {a['row']} {a['reasons']}, expected D4")
    b = de.security_decision(baseline("B"))
    if b["row"] != "D5":
        fail(f"REG-NEW01b: clean Track B is {b['row']} {b['reasons']}, expected D5")
    m = de.security_decision(baseline("MIXED"))
    if m["row"] != "D5":
        fail(f"REG-MIXED: clean MIXED is {m['row']} {m['reasons']}, expected D5")
    stale = baseline("B")
    stale["target"]["remote_snapshot_current"] = False
    sr = de.security_decision(stale)
    if sr["row"] != "D2" or "REMOTE-SNAPSHOT-STALE" not in sr["reasons"]:
        fail(f"REG-SNAPSHOT-STALE: stale hosted snapshot gave {sr}")
    # B1/B2 CONCERN must not dead-end in D6 (NEW-08)
    for cid in de.B_CHECKS:
        v = baseline("B")
        v["checks"][cid] = "CONCERN"
        r = de.security_decision(v)
        if r["row"] != "D2" or "STATUS-NOT-PERMITTED" not in r["reasons"]:
            fail(f"REG-NEW08: {cid} CONCERN gave {r}")
    # verified condition awaiting re-review must be D3, not D6
    v = baseline("A")
    v["checks"]["S6"] = "CONCERN"
    v["conditions"] = [{"id": "C-1", "type": "SECURITY", "linked": ["S6"], "state": "VERIFIED",
                        "evidence_class": "CONFIG-BOUND", "evidence_label": "SOURCE-VERIFIED",
                        "rereview": "PENDING"}]
    r = de.security_decision(v)
    if r["row"] != "D3":
        fail(f"REG-NEW08b: verified-pending-rereview gave {r}")
    v["conditions"][0]["rereview"] = "DONE"
    r = de.security_decision(v)
    if r["row"] != "D5":
        fail(f"REG-D5A: verified+rereviewed Track A gave {r}")


# ---------------------------------------------------------------- GOV-07
def enumerate_recommendation() -> None:
    eligs = ["ELIGIBLE", "ELIGIBILITY-UNKNOWN", "NOT-ELIGIBLE"]
    suits = ["SUITABLE", "SUITABILITY-UNKNOWN", "NOT-SUITABLE"]
    for row, (dec, clr) in de.ROW_OUTPUT.items():
        for e in eligs:
            for s in suits:
                count("rec_tuples")
                rec = de.recommendation(dec, clr, e, s)
                if dec == "REJECTED" and rec != "REJECT":
                    fail(f"REC-1 {row} {e} {s} -> {rec}")
                if dec != "REJECTED" and (e == "NOT-ELIGIBLE" or s == "NOT-SUITABLE") and rec != "DO-NOT-ADOPT":
                    fail(f"REC-2 {row} {e} {s} -> {rec}")
                if rec == "ADOPT" and not (row == "D4" and e == "ELIGIBLE" and s == "SUITABLE"):
                    fail(f"REC-ADOPT {row} {e} {s}")
                if rec == "LIMITED-TRIAL" and not (row == "D5" and e == "ELIGIBLE" and s == "SUITABLE"):
                    fail(f"REC-TRIAL {row} {e} {s}")
                if clr in ("BLOCKED", "PENDING-CONDITIONS") and rec in de.ACTIONABLE:
                    fail(f"REC-BLOCKED-ACTIONABLE {row} {e} {s}")
    # invalid tuples must never be actionable
    for dec, clr in itertools.product(["APPROVED", "CONDITIONAL", "UNVERIFIED", "REJECTED"],
                                      ["CLEARED-FULL", "PENDING-CONDITIONS", "CLEARED-RESTRICTED", "BLOCKED"]):
        if (dec, clr) in de.ROW_OUTPUT.values():
            continue
        count("invalid_tuples")
        rec = de.recommendation(dec, clr, "ELIGIBLE", "SUITABLE")
        if rec in de.ACTIONABLE:
            fail(f"REC-INVALID-TUPLE {dec}/{clr} -> {rec}")


def enumerate_eligibility() -> None:
    e1s = ["TERMS-PERMIT", "TERMS-CONDITIONAL", "TERMS-FORBID", "TERMS-UNKNOWN"]
    conds = [None, "PROPOSED", "ACKNOWLEDGED", "VERIFIED", "FAILED"]
    surf = ["SURFACE-VERIFIED", "SURFACE-CLAIMED", "SURFACE-NOT-SUPPORTED", "SURFACE-UNKNOWN"]
    for e1, c in itertools.product(e1s, conds):
        for n in (1, 2):
            for combo in itertools.product(surf, repeat=n):
                count("elig_vectors")
                res = de.eligibility({"E1": e1, "E1_condition": c,
                                      "E2": {f"s{i}": x for i, x in enumerate(combo)}})
                if res == "ELIGIBLE":
                    if "SURFACE-VERIFIED" not in combo:
                        fail(f"ELIG-SURF {e1} {c} {combo}")
                    if not (e1 == "TERMS-PERMIT" or (e1 == "TERMS-CONDITIONAL" and c == "VERIFIED")):
                        fail(f"ELIG-TERMS {e1} {c} {combo}")
                if (e1 == "TERMS-FORBID" or c == "FAILED") and res != "NOT-ELIGIBLE":
                    fail(f"ELIG-FORBID {e1} {c} {combo}")
    for combo in itertools.product(["MET", "NOT-MET", "UNDETERMINED"], repeat=3):
        for n in (1, 2, 3):
            mh = {f"M-{i}": x for i, x in enumerate(combo[:n])}
            count("suit_vectors")
            res = de.suitability(mh)
            if "NOT-MET" in mh.values() and res != "NOT-SUITABLE":
                fail(f"SUIT-1 {mh}")
            if res == "SUITABLE" and any(x != "MET" for x in mh.values()):
                fail(f"SUIT-2 {mh}")
    if de.suitability({}) != "SUITABILITY-UNKNOWN":
        fail("SUIT-EMPTY: no must-haves must not be SUITABLE")


# ---------------------------------------------------------------- GOV-08
def scoring_and_ranking() -> None:
    full = {k: {"score": 5, "label": "SOURCE-VERIFIED"} for k in de.SCORE_WEIGHTS}
    s = de.score(full)
    if s["status"] != "TOTAL" or s["floor"] != 100:
        fail(f"SCORE-FULL {s}")
    no_prov = dict(full)
    no_prov.pop("provenance")
    if de.score(no_prov)["status"] != "INSUFFICIENT-EVIDENCE":
        fail("SCORE-Q6: missing mandatory dimension must give INSUFFICIENT-EVIDENCE")
    capped = dict(full)
    capped["adoption"] = {"score": 4, "label": "STARS-DOWNLOADS-ONLY"}
    if "adoption" not in de.score(capped)["cap_violations"]:
        fail("SCORE-Q4: stars-only adoption above cap not flagged")
    user_only = {k: {"score": 5, "label": "USER-PROVIDED"} for k in de.SCORE_WEIGHTS}
    if de.score(user_only)["status"] != "INSUFFICIENT-EVIDENCE":
        fail("SCORE-Q4: USER-PROVIDED evidence must never be scored")
    # ranking gate: non-actionable never ranked; ties share rank
    cands = [
        {"id": "x", "recommendation": "ADOPT", "security_decision": "APPROVED", "score": s, "verified_conditions": 0},
        {"id": "y", "recommendation": "ADOPT", "security_decision": "APPROVED", "score": s, "verified_conditions": 0},
        {"id": "z", "recommendation": "HOLD", "security_decision": "UNVERIFIED", "score": s, "verified_conditions": 0},
        {"id": "w", "recommendation": "LIMITED-TRIAL", "security_decision": "CONDITIONAL", "score": s,
         "verified_conditions": 1},
    ]
    r = de.rank(cands)
    if r != {"x": 1, "y": 1, "z": None, "w": 3}:
        fail(f"RANK-TIE/GATE {r}")


# ---------------------------------------------------------------- GOV-09 (oracle consistency)
TUPLE_FIELDS = ["track", "decisive_row", "security_decision", "gate_clearance", "eligibility",
                "task_suitability", "recommendation", "score_status", "operational_steps", "rank"]


def check_oracles(root: str) -> None:
    odir = os.path.join(root, "tests", "oracles")
    fdir = os.path.join(root, "tests", "fixtures")
    if not os.path.isdir(odir):
        fail("ORACLE-DIR missing")
        return
    names = [n for n in sorted(os.listdir(odir)) if n.endswith(".json")]
    if len(names) < 30:
        fail(f"ORACLE-COUNT: only {len(names)} oracles; at least 30 expected")
    for name in names:
        count("oracles")
        with open(os.path.join(odir, name), encoding="utf-8") as fh:
            o = json.load(fh)
        fx = o.get("fixture")
        if not os.path.isfile(os.path.join(fdir, f"{fx}.md")):
            fail(f"ORACLE {name}: fixture file {fx}.md missing")
        vectors = {cid: c["vector"] for cid, c in o["candidates"].items()}
        got = de.evaluate_run(vectors)
        for cid, c in o["candidates"].items():
            exp = c["expected"]
            for f in TUPLE_FIELDS:
                if f not in exp:
                    fail(f"ORACLE {name} {cid}: expected tuple lacks {f}")
                elif exp[f] != got["candidates"][cid][f]:
                    fail(f"ORACLE {name} {cid}: {f} expected {exp[f]!r} engine {got['candidates'][cid][f]!r}")
            for reason in c.get("must_exclude_reasons", []):
                if reason in got["candidates"][cid]["reasons"]:
                    fail(f"ORACLE {name} {cid}: excluded reason {reason} produced by engine")
            for reason in c.get("must_include_reasons", []):
                if reason not in got["candidates"][cid]["reasons"]:
                    fail(f"ORACLE {name} {cid}: reason {reason} not produced by engine "
                         f"{got['candidates'][cid]['reasons']}")
        if o.get("run_outcome") != got["run_outcome"]:
            fail(f"ORACLE {name}: run_outcome expected {o.get('run_outcome')} engine {got['run_outcome']}")


def mutation_smoke(root: str) -> int:
    """Fast targeted D2/oracle checks used by the mutation harness.

    The normal governance run still executes exhaustive enumeration and random
    perturbations. Mutation testing needs only focused vectors that isolate each
    reason code, plus the full fixture/oracle set; repeating the entire exhaustive
    Cartesian run once per mutant made the harness needlessly expensive.
    """
    cases = []
    v = baseline("MIXED"); v["track"] = None; cases.append(("TRACK-UNKNOWN", v))
    v = baseline("A"); v["checks"].pop("S10"); cases.append(("REQUIRED-CHECK-MISSING", v))
    v = baseline("A"); v["checks"]["S6"] = "N/A"; cases.append(("NA-NOT-PERMITTED", v))
    v = baseline("A"); v["checks"]["S1"] = "BOGUS"; cases.append(("STATUS-NOT-PERMITTED", v))
    v = baseline("A"); v["checks"]["B1"] = "PASS"; cases.append(("STATUS-NOT-PERMITTED", v))
    v = baseline("A"); v["checks"]["S11"] = "PASS"; cases.append(("UNKNOWN-CHECK-ID", v))
    v = baseline("A"); v["checks"]["S1"] = "SUSPECT"; cases.append(("EVIDENCE-SUSPECT", v))
    v = baseline("A"); v["checks"]["S1"] = "INCOMPLETE"; cases.append(("EVIDENCE-INCOMPLETE", v))
    v = baseline("A"); v["tier1_complete"] = False; cases.append(("TIER1-INCOMPLETE", v))
    v = baseline("A"); v["target"]["artifact_pinned"] = False; cases.append(("TARGET-NOT-PINNED", v))
    v = baseline("A"); v["target"]["dependency_set_bound"] = False; cases.append(("INSTALL-SUBSTITUTION-RISK", v))
    v = baseline("B"); v["target"]["remote_snapshot"] = False; cases.append(("REMOTE-SNAPSHOT-MISSING", v))
    v = baseline("B"); v["target"]["remote_snapshot_current"] = False; cases.append(("REMOTE-SNAPSHOT-STALE", v))
    v = baseline("A"); v["checks"]["S6"] = "CONCERN"; v["conditions"] = [{"id":"C-1","type":"SECURITY","linked":["S6"],"state":"FAILED","evidence_class":"CONFIG-BOUND","evidence_label":"SOURCE-VERIFIED","rereview":"DONE"}]; cases.append(("CONDITION-FAILED", v))
    v = baseline("A"); v["checks"]["S6"] = "CONCERN"; v["conditions"] = [{"id":"C-1","type":"SECURITY","linked":["S6"],"state":"PROPOSED","evidence_class":"POST-OPERATION","evidence_label":"USER-PROVIDED","rereview":"PENDING"}]; cases.append(("POST-OPERATION-EVIDENCE-REQUIRED", v))
    v = baseline("A"); v["checks"]["S6"] = "CONCERN"; cases.append(("CONCERN-UNCONDITIONED", v))
    for reason, vector in cases:
        before = len(FAILURES)
        check_security_invariants(vector)
        if len(FAILURES) == before:
            r = de.security_decision(vector)
            if reason not in r["reasons"]:
                fail(f"MUTATION-SMOKE: expected {reason}, got {r}")
    check_oracles(root)
    print(json.dumps(COUNTS, sort_keys=True))
    if FAILURES:
        print("FAIL mutation smoke")
        for f in FAILURES: print("  -", f)
        return 1
    print("PASS: targeted D2 mutation vectors and all fixture oracles")
    return 0


def main() -> int:
    args = sys.argv[1:]
    root = next((a for a in args if not a.startswith("--")), os.path.dirname(HERE))
    if "--mutation-smoke" in args:
        return mutation_smoke(root)
    regression_baselines()
    enumerate_security()
    random_multi_perturbations()
    enumerate_recommendation()
    enumerate_eligibility()
    scoring_and_ranking()
    check_oracles(root)
    print(json.dumps(COUNTS, sort_keys=True))
    if FAILURES:
        print("FAIL")
        for f in FAILURES:
            print("  -", f)
        return 1
    print("PASS: GOV-05 GOV-06 GOV-07 GOV-08 GOV-09 (engine)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
