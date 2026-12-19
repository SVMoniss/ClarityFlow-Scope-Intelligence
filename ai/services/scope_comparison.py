import re
from typing import List, Dict, Any

def compare_baselines(old_reqs: List[Dict[str, Any]], new_reqs: List[Dict[str, Any]]) -> Dict[str, Any]:
    old_map = {r.get("code") or r.get("title"): r for r in old_reqs}
    new_map = {r.get("code") or r.get("title"): r for r in new_reqs}
    added = [v for k, v in new_map.items() if k not in old_map]
    removed = [v for k, v in old_map.items() if k not in new_map]
    modified = []
    for k in set(old_map) & set(new_map):
        if old_map[k].get("title") != new_map[k].get("title") or old_map[k].get("description") != new_map[k].get("description"):
            modified.append({"before": old_map[k], "after": new_map[k]})
    return {"added": added, "removed": removed, "modified": modified}

def assess_scope_change(
    baseline_reqs: List[Dict[str, Any]],
    new_request: str,
    hourly_rate: float = 85.0,
    hours_per_day: float = 6.0
) -> Dict[str, Any]:
    req_low = (new_request or "").strip().lower()
    if len(req_low) < 6 or any(w in req_low for w in ("maybe", "something like", "tbd", "not sure")):
        return {
            "classification": "Needs Clarification",
            "explanation": "The request lacks concrete functional or technical boundaries needed to size effort accurately.",
            "matched_requirement": None,
            "scope_creep": True,
            "estimated_hours": 0,
            "estimated_days": 0,
            "estimated_cost": 0,
            "assumptions": ["Client clarification is required before estimating hours or delivery impact."]
        }

    req_tokens = set(re.findall(r'[a-z0-9]{4,}', req_low))
    best_match = None
    best_overlap = 0.0
    for r in baseline_reqs:
        text = f"{r.get('title', '')} {r.get('description', '')}".lower()
        base_tokens = set(re.findall(r'[a-z0-9]{4,}', text))
        if not base_tokens:
            continue
        overlap = len(req_tokens & base_tokens) / max(1, len(req_tokens))
        if overlap > best_overlap:
            best_overlap = overlap
            best_match = r

    # Detect explicit social login / new integration / additive features
    is_additive = bool(re.search(r'\b(add|integrate|social login|google|apple|stripe|webhook|analytics|notification|chat|additional)\b', req_low))
    if best_overlap >= 0.72 and not is_additive:
        return {
            "classification": "Already Included",
            "explanation": f"Closely matches approved baseline item '{best_match.get('title')}'. No additional scope change required.",
            "matched_requirement": best_match.get("title"),
            "scope_creep": False,
            "estimated_hours": 0,
            "estimated_days": 0,
            "estimated_cost": 0,
            "assumptions": ["Covered under the currently approved baseline acceptance criteria."]
        }

    if best_overlap >= 0.35 and not is_additive:
        hrs = 8
        days = max(1, round(hrs / max(1, hours_per_day), 1))
        return {
            "classification": "Modification to Existing Scope",
            "explanation": f"Modifies existing approved requirement '{best_match.get('title')}' rather than adding an unrelated module.",
            "matched_requirement": best_match.get("title"),
            "scope_creep": True,
            "estimated_hours": hrs,
            "estimated_days": days,
            "estimated_cost": round(hrs * hourly_rate, 2),
            "assumptions": [
                f"Estimated at {hourly_rate}/hr and {hours_per_day} productive hrs/day.",
                "Assumes existing database schema remains backwards-compatible."
            ]
        }

    # New Scope
    hrs = 14 if any(k in req_low for k in ("stripe", "payment", "oauth", "google", "apple", "social login")) else 10
    days = max(1, round(hrs / max(1, hours_per_day), 1))
    return {
        "classification": "New Scope",
        "explanation": "Introduces net-new capability not covered in the approved baseline (potential scope creep).",
        "matched_requirement": best_match.get("title") if best_match else None,
        "scope_creep": True,
        "estimated_hours": hrs,
        "estimated_days": days,
        "estimated_cost": round(hrs * hourly_rate, 2),
        "assumptions": [
            f"Preliminary sizing at {hourly_rate}/hr and {hours_per_day} productive hrs/day.",
            "Includes third-party SDK setup, QA verification, and error handling; excludes external vendor fees."
        ]
    }
