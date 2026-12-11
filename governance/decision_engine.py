"""SkillScout & Safety Gate - reference decision engine (v1.2.1-rc.1; D1-D6 logic unchanged from v1.2.0-rc.3).

This module is governance tooling. It is NOT part of the runtime skill and is
never executed by the skill. It encodes the canonical rubric (sections 6, 10,
11 and 12) as executable predicates so that:

  * every oracle in tests/oracles/ can be recomputed from its structured vector;
  * the decision table can be enumerated exhaustively (totality, uniqueness,
    no route from a blocking state to an actionable recommendation).

If this file and SECURITY_AND_QUALITY_RUBRIC.md disagree, the package is
defective: governance/check_engine.py fails and the release is blocked.

Standard library only. Python 3.9+.
"""
from __future__ import annotations

S_CHECKS = ["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "S9", "S10"]
B_CHECKS = ["B1", "B2", "B3"]
TRACKS = ["A", "B", "MIXED"]

S_STATUSES = {"PASS", "CONCERN", "SUSPECT", "BLOCKER", "INCOMPLETE", "N/A"}
B_STATUSES = {"PASS", "SUSPECT", "BLOCKER", "INCOMPLETE", "N/A"}  # no CONCERN for B checks

REQUIRED = {
    "A": S_CHECKS,
    "B": ["S1", "S2", "S6", "S7", "S10", "B1", "B2", "B3"],
    "MIXED": S_CHECKS + B_CHECKS,
}

# N/A permission table (rubric section 3 and 6).
#   value = set of na_basis tokens that make N/A permitted for that track.
NA_RULES = {
    "A": {
        "S4": {"NO-EXECUTABLE-CODE"},
        "S5": {"NO-EXECUTABLE-CODE"},
        "S8": {"NO-INSTALL-ARTIFACT"},
        "S9": {"NO-REMOTE-FETCH"},
    },
    "B": {
        "S3": {"NO-DISTRIBUTED-ARTIFACT"},
        "S4": {"NO-DISTRIBUTED-ARTIFACT"},
        "S5": {"NO-DISTRIBUTED-ARTIFACT"},
        "S8": {"NO-DISTRIBUTED-ARTIFACT"},
        "S9": {"NO-DISTRIBUTED-ARTIFACT"},
    },
    "MIXED": {
        "S4": {"NO-EXECUTABLE-CODE"},
        "S5": {"NO-EXECUTABLE-CODE"},
        "S8": {"NO-INSTALL-ARTIFACT"},
        "S9": {"NO-REMOTE-FETCH"},
    },
}
NA_ALWAYS_FORBIDDEN = {"S1", "S2", "S6", "S7", "S10"}

CONDITION_STATES = {"PROPOSED", "ACKNOWLEDGED", "VERIFIED", "FAILED"}
EVIDENCE_CLASSES = {"PRE-OPERATION", "CONFIG-BOUND", "POST-OPERATION"}
EVIDENCE_LABELS = {"SOURCE-VERIFIED", "INDEPENDENTLY-CORROBORATED", "PUBLISHER-CLAIM",
                   "USER-PROVIDED", "INFERENCE", "NO-EVIDENCE"}
STRONG_LABELS = {"SOURCE-VERIFIED", "INDEPENDENTLY-CORROBORATED"}

# D2 reason codes that also require DECISION-LOGIC-DEFECT logging.
LOGIC_DEFECT_REASONS = {"STATUS-NOT-PERMITTED", "CONDITION-INVALID", "UNKNOWN-CHECK-ID"}

ROW_OUTPUT = {
    "D1": ("REJECTED", "BLOCKED"),
    "D2": ("UNVERIFIED", "BLOCKED"),
    "D3": ("CONDITIONAL", "PENDING-CONDITIONS"),
    "D4": ("APPROVED", "CLEARED-FULL"),
    "D5": ("CONDITIONAL", "CLEARED-RESTRICTED"),
    "D6": ("UNVERIFIED", "BLOCKED"),
}

SCORE_WEIGHTS = {
    "task_fit": 25, "functional_evidence": 20, "provenance": 15, "maintenance": 10,
    "documentation": 10, "adoption": 10, "compatibility": 10,
}
MANDATORY_SCORE_DIMS = {"task_fit", "functional_evidence", "provenance"}
# Q4 caps. "STARS-DOWNLOADS-ONLY" is an engine-internal marker for adoption evidenced only by
# stars or downloads; it is not a report token. USER-PROVIDED and NO-EVIDENCE are never scored.
SCORE_CAPS = {"PUBLISHER-CLAIM": 3, "INFERENCE": 2, "STARS-DOWNLOADS-ONLY": 2}
UNSCORED_LABELS = {"NO-EVIDENCE", "USER-PROVIDED"}


# --------------------------------------------------------------------------
# Security decision (rubric section 6)
# --------------------------------------------------------------------------

def _condition_problems(cond: dict, checks: dict, pre_existing: bool) -> list[str]:
    """Return reason codes that make a SECURITY condition invalid (empty = valid)."""
    problems = []
    if cond.get("type") != "SECURITY":
        problems.append("CONDITION-INVALID")
    linked = cond.get("linked") or []
    if not linked or any(checks.get(c) != "CONCERN" for c in linked):
        problems.append("CONDITION-INVALID")
    if cond.get("state") not in CONDITION_STATES:
        problems.append("CONDITION-INVALID")
    ev_class = cond.get("evidence_class")
    if ev_class not in EVIDENCE_CLASSES:
        problems.append("CONDITION-INVALID")
    elif ev_class == "POST-OPERATION" and not pre_existing:
        problems.append("POST-OPERATION-EVIDENCE-REQUIRED")
    if cond.get("state") == "VERIFIED":
        label = cond.get("evidence_label")
        ok = label in STRONG_LABELS or (
            label == "USER-PROVIDED" and pre_existing and ev_class == "POST-OPERATION")
        if not ok:
            problems.append("CONDITION-INVALID")
        if cond.get("rereview") not in {"DONE", "PENDING"}:
            problems.append("CONDITION-INVALID")
    return sorted(set(problems))


def security_decision(v: dict) -> dict:
    """Apply rows D1-D6 in order. Returns row, decision, clearance, reasons, logic_defect."""
    track = v.get("track")
    checks = dict(v.get("checks") or {})
    conditions = list(v.get("conditions") or [])
    pre_existing = bool(v.get("pre_existing_deployment", False))
    target = v.get("target") or {}
    na_basis = v.get("na_basis") or {}

    # ---- D1: any applicable check BLOCKER ------------------------------------
    if any(s == "BLOCKER" for s in checks.values()):
        return _result("D1", ["HARD-BLOCKER"])

    reasons: set[str] = set()

    # ---- D2: evidence, validity, identity, condition failures ----------------
    if track not in TRACKS:
        reasons.add("TRACK-UNKNOWN")
        effective_track = "MIXED"   # superset of required checks
    else:
        effective_track = track

    for cid, status in checks.items():
        if cid not in S_CHECKS and cid not in B_CHECKS:
            reasons.add("UNKNOWN-CHECK-ID")
            continue
        allowed = B_STATUSES if cid in B_CHECKS else S_STATUSES
        if status not in allowed:
            reasons.add("STATUS-NOT-PERMITTED")
        if status == "N/A":
            if cid in B_CHECKS:
                if effective_track != "A":
                    reasons.add("NA-NOT-PERMITTED")
            else:
                basis = na_basis.get(cid)
                permitted = NA_RULES.get(effective_track, {}).get(cid, set())
                if cid in NA_ALWAYS_FORBIDDEN or basis not in permitted:
                    reasons.add("NA-NOT-PERMITTED")
        if status == "SUSPECT":
            reasons.add("EVIDENCE-SUSPECT")
        if status == "INCOMPLETE":
            reasons.add("EVIDENCE-INCOMPLETE")

    for cid in REQUIRED[effective_track]:
        if cid not in checks:
            reasons.add("REQUIRED-CHECK-MISSING")

    if effective_track == "A":
        for cid in B_CHECKS:
            if checks.get(cid) not in (None, "N/A"):
                reasons.add("STATUS-NOT-PERMITTED")

    if not v.get("tier1_complete", False):
        reasons.add("TIER1-INCOMPLETE")

    if effective_track in ("A", "MIXED"):
        if target.get("artifact_pinned") is not True:
            reasons.add("TARGET-NOT-PINNED")
        if target.get("dependency_set_bound") is not True:
            reasons.add("INSTALL-SUBSTITUTION-RISK")
    if effective_track in ("B", "MIXED"):
        if target.get("remote_snapshot") is not True:
            reasons.add("REMOTE-SNAPSHOT-MISSING")
        elif target.get("remote_snapshot_current") is not True:
            reasons.add("REMOTE-SNAPSHOT-STALE")

    valid_conditions = []
    for cond in conditions:
        problems = _condition_problems(cond, checks, pre_existing)
        if cond.get("state") == "FAILED":
            reasons.add("CONDITION-FAILED")
        if problems:
            reasons.update(problems)
        else:
            valid_conditions.append(cond)

    for cid, status in checks.items():
        if status == "CONCERN":
            if not any(cid in c.get("linked", []) for c in valid_conditions
                       if c.get("state") != "FAILED"):
                reasons.add("CONCERN-UNCONDITIONED")

    if reasons:
        return _result("D2", sorted(reasons))

    # From here every check is PASS, permitted N/A, or CONCERN bound by a valid,
    # non-failed condition; every condition is valid.

    # ---- D3: conditions not yet verified, or verified but not re-reviewed ----
    d3 = set()
    for cond in valid_conditions:
        if cond["state"] in ("PROPOSED", "ACKNOWLEDGED"):
            d3.add("CONDITION-PENDING")
        elif cond["state"] == "VERIFIED" and cond.get("rereview") == "PENDING":
            d3.add("REREVIEW-PENDING")
    if d3:
        return _result("D3", sorted(d3))

    # ---- D4: Track A, no conditions ------------------------------------------
    if track == "A" and not valid_conditions:
        return _result("D4", ["ALL-CHECKS-PASS"])

    # ---- D5: Track B/MIXED cap, or Track A with verified conditions ----------
    if track in ("B", "MIXED") or (track == "A" and valid_conditions):
        return _result("D5", ["RESTRICTED-CAP" if track in ("B", "MIXED")
                              else "VERIFIED-CONDITIONS"])

    # ---- D6: unreachable when the table is total -----------------------------
    return _result("D6", ["UNMATCHED-VECTOR"])


def _result(row: str, reasons: list[str]) -> dict:
    decision, clearance = ROW_OUTPUT[row]
    logic_defect = row == "D6" or bool(set(reasons) & LOGIC_DEFECT_REASONS)
    return {"row": row, "security_decision": decision, "gate_clearance": clearance,
            "reasons": reasons, "logic_defect": logic_defect}


# --------------------------------------------------------------------------
# Eligibility and task suitability (rubric section 10)
# --------------------------------------------------------------------------

def eligibility(e: dict | None) -> str:
    e = e or {}
    e1 = e.get("E1", "TERMS-UNKNOWN")
    e1_cond = e.get("E1_condition")
    surfaces = list((e.get("E2") or {}).values())
    if e1 == "TERMS-FORBID" or e1_cond == "FAILED":
        return "NOT-ELIGIBLE"
    if surfaces and all(s == "SURFACE-NOT-SUPPORTED" for s in surfaces):
        return "NOT-ELIGIBLE"
    terms_ok = e1 == "TERMS-PERMIT" or (e1 == "TERMS-CONDITIONAL" and e1_cond == "VERIFIED")
    if terms_ok and any(s == "SURFACE-VERIFIED" for s in surfaces):
        return "ELIGIBLE"
    return "ELIGIBILITY-UNKNOWN"


def suitability(must_haves: dict | None) -> str:
    vals = list((must_haves or {}).values())
    if any(x == "NOT-MET" for x in vals):
        return "NOT-SUITABLE"
    if vals and all(x == "MET" for x in vals):
        return "SUITABLE"
    return "SUITABILITY-UNKNOWN"


# --------------------------------------------------------------------------
# Recommendation (rubric section 11)
# --------------------------------------------------------------------------

def recommendation(decision: str, clearance: str, elig: str, suit: str) -> str:
    if decision == "REJECTED":
        return "REJECT"
    if elig == "NOT-ELIGIBLE" or suit == "NOT-SUITABLE":
        return "DO-NOT-ADOPT"
    if clearance in ("BLOCKED", "PENDING-CONDITIONS"):
        return "HOLD"
    if (decision, clearance) == ("APPROVED", "CLEARED-FULL") and elig == "ELIGIBLE" and suit == "SUITABLE":
        return "ADOPT"
    if (decision, clearance) == ("CONDITIONAL", "CLEARED-RESTRICTED") and elig == "ELIGIBLE" and suit == "SUITABLE":
        return "LIMITED-TRIAL"
    return "HOLD"


ACTIONABLE = {"ADOPT", "LIMITED-TRIAL"}


# --------------------------------------------------------------------------
# Scoring and ranking (rubric section 12)
# --------------------------------------------------------------------------

def score(dims: dict | None) -> dict:
    """dims: {dimension: {"score": int 0-5 | None, "label": evidence label}}"""
    dims = dims or {}
    floor = 0.0
    scored_weight = 0
    missing_weight = 0
    violations = []
    for name, weight in SCORE_WEIGHTS.items():
        d = dims.get(name)
        if not d or d.get("score") is None or d.get("label") in UNSCORED_LABELS:
            missing_weight += weight
            continue
        s = d["score"]
        cap = SCORE_CAPS.get(d.get("label"), 5)
        if not isinstance(s, int) or s < 0 or s > 5 or s > cap:
            violations.append(name)
            missing_weight += weight
            continue
        floor += s / 5 * weight
        scored_weight += weight
    scored_names = {n for n in SCORE_WEIGHTS if dims.get(n) and dims[n].get("score") is not None
                    and dims[n].get("label") != "NO-EVIDENCE" and n not in violations}
    if not MANDATORY_SCORE_DIMS <= scored_names or scored_weight < 70:
        status = "INSUFFICIENT-EVIDENCE"
    else:
        status = "TOTAL"
    return {"status": status, "floor": round(floor, 2) if status == "TOTAL" else None,
            "ceiling": round(floor + missing_weight, 2) if status == "TOTAL" else None,
            "scored_weight": scored_weight, "cap_violations": violations}


def rank(candidates: list[dict]) -> dict:
    """candidates: [{"id", "recommendation", "security_decision", "score": score(), "verified_conditions": int}]
    Returns {id: rank or None}. Competition ranking; ties share a rank."""
    eligible = [c for c in candidates if c["recommendation"] in ACTIONABLE]

    def key(c):
        approved = 0 if c["security_decision"] == "APPROVED" else 1
        sc = c["score"]
        has_total = 0 if sc["status"] == "TOTAL" else 1
        floor = -(sc["floor"] or 0.0)
        return (approved, has_total, floor, c.get("verified_conditions", 0))

    ordered = sorted(eligible, key=key)
    out = {c["id"]: None for c in candidates}
    prev_key, prev_rank = None, 0
    for i, c in enumerate(ordered, start=1):
        k = key(c)
        r = prev_rank if k == prev_key else i
        out[c["id"]] = r
        prev_key, prev_rank = k, r
    return out


# --------------------------------------------------------------------------
# Full candidate evaluation
# --------------------------------------------------------------------------

def evaluate(v: dict) -> dict:
    sec = security_decision(v)
    elig = eligibility(v.get("eligibility"))
    suit = suitability(v.get("must_haves"))
    rec = recommendation(sec["security_decision"], sec["gate_clearance"], elig, suit)
    sc = score(v.get("scores")) if rec in ACTIONABLE else {"status": "NOT-SCORED", "floor": None}
    return {
        "track": v.get("track") if v.get("track") in TRACKS else "TRACK-UNKNOWN",
        "decisive_row": sec["row"],
        "security_decision": sec["security_decision"],
        "gate_clearance": sec["gate_clearance"],
        "eligibility": elig,
        "task_suitability": suit,
        "recommendation": rec,
        "score_status": sc["status"],
        "operational_steps": "R7" if rec in ACTIONABLE else "NONE",
        "reasons": sec["reasons"],
        "logic_defect": sec["logic_defect"],
        "_score": sc,
    }


def evaluate_run(candidates: dict) -> dict:
    """candidates: {candidate_id: vector}. Returns per-candidate tuples, ranks and run outcome."""
    results = {cid: evaluate(v) for cid, v in candidates.items()}
    ranks = rank([{"id": cid, "recommendation": r["recommendation"],
                   "security_decision": r["security_decision"], "score": r["_score"],
                   "verified_conditions": sum(1 for c in candidates[cid].get("conditions") or []
                                              if c.get("state") == "VERIFIED")}
                  for cid, r in results.items()])
    for cid, r in results.items():
        r["rank"] = ranks[cid]
        r.pop("_score", None)
    outcome = ("RECOMMENDATION-AVAILABLE"
               if any(r["recommendation"] in ACTIONABLE for r in results.values())
               else "NO-INSTALL")
    return {"candidates": results, "run_outcome": outcome}
