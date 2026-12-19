import re
from typing import List, Dict, Any

def detect_cross_document_conflicts(documents: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Compare statements across uploaded client documents and flag contradictions with verbatim quotes."""
    conflicts: List[Dict[str, Any]] = []
    if not documents:
        return conflicts

    sentences = []
    for doc in documents:
        name = doc.get("filename") or doc.get("name") or "Untitled Document"
        text = doc.get("content") or ""
        for idx, raw in enumerate(re.split(r'(?<=[.!?])\s+|\n+', text)):
            s = raw.strip()
            if len(s) >= 8:
                sentences.append({"doc": name, "section": f"Section {idx + 1}", "text": s, "low": s.lower()})

    # Rule 1: No third-party integrations vs explicit third-party services (Stripe, Google, Apple, PayPal, Twilio)
    no_third_party = [s for s in sentences if re.search(r'(no|not|without|avoid).{0,25}third[-\s]?party', s["low"])]
    third_party_req = [s for s in sentences if re.search(r'\b(stripe|google login|google oauth|apple login|paypal|twilio|social login)\b', s["low"])]
    if no_third_party and third_party_req:
        a, b = no_third_party[0], third_party_req[0]
        conflicts.append({
            "id": f"CONF-{len(conflicts)+1:02d}",
            "title": "Third-Party Integrations Excluded vs. External Services Requested",
            "severity": "High",
            "requirement_a": "No third-party integrations in the initial release",
            "requirement_b": "Integrate external third-party services (Stripe / Google login)",
            "source_a": f"{a['doc']} ({a['section']})",
            "source_b": f"{b['doc']} ({b['section']})",
            "quote_a": a["text"],
            "quote_b": b["text"],
            "explanation": "One document explicitly forbids third-party integrations in v1, while another requests external services such as Stripe payments or Google authentication.",
            "status": "Open",
            "resolution_reason": ""
        })

    # Rule 2: No customer login vs customer accounts/login
    no_login = [s for s in sentences if re.search(r'(no|without|exclude).{0,20}(customer )?(login|account|auth)', s["low"])]
    yes_login = [s for s in sentences if re.search(r'\b(customer accounts?|google login|social login|user login|authentication)\b', s["low"]) and s not in no_login]
    if no_login and yes_login:
        a, b = no_login[0], yes_login[0]
        conflicts.append({
            "id": f"CONF-{len(conflicts)+1:02d}",
            "title": "Customer Login Excluded vs. User Authentication Requested",
            "severity": "High",
            "requirement_a": "Launch without customer login",
            "requirement_b": "Include customer accounts or third-party login",
            "source_a": f"{a['doc']} ({a['section']})",
            "source_b": f"{b['doc']} ({b['section']})",
            "quote_a": a["text"],
            "quote_b": b["text"],
            "explanation": "Initial scope excludes customer login, whereas a later instruction introduces user accounts or social sign-in.",
            "status": "Open",
            "resolution_reason": ""
        })

    # Rule 3: Conflicting page counts
    word_nums = {"three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
    page_mentions = []
    for s in sentences:
        m = re.search(r'\b(\d+|three|four|five|six|seven|eight|nine|ten)\s+(?:additional\s+)?pages?\b', s["low"])
        if m:
            raw_n = m.group(1)
            n = int(raw_n) if raw_n.isdigit() else word_nums.get(raw_n, 0)
            if n:
                page_mentions.append((n, s))
    if len(page_mentions) >= 2 and len({n for n, _ in page_mentions}) >= 2:
        (n1, a), (n2, b) = page_mentions[0], next((x for x in page_mentions[1:] if x[0] != page_mentions[0][0]))
        conflicts.append({
            "id": f"CONF-{len(conflicts)+1:02d}",
            "title": f"Page Count Contradiction ({n1} Pages vs. {n2} Pages)",
            "severity": "High",
            "requirement_a": f"Website launch scope includes {n1} pages",
            "requirement_b": f"Follow-up scope requests {n2} pages",
            "source_a": f"{a['doc']} ({a['section']})",
            "source_b": f"{b['doc']} ({b['section']})",
            "quote_a": a["text"],
            "quote_b": b["text"],
            "explanation": f"Documents specify conflicting page counts ({n1} vs. {n2}), directly affecting design effort, cost, and timeline.",
            "status": "Open",
            "resolution_reason": ""
        })

    # Rule 4: Conflicting budgets
    budgets = []
    for s in sentences:
        m = re.search(r'(?:\$|usd\s*|inr\s*|₹\s*)([0-9,]{3,})', s["low"])
        if m:
            val = int(m.group(1).replace(',', ''))
            budgets.append((val, s))
    if len(budgets) >= 2 and len({v for v, _ in budgets}) >= 2:
        (v1, a), (v2, b) = budgets[0], next((x for x in budgets[1:] if x[0] != budgets[0][0]))
        conflicts.append({
            "id": f"CONF-{len(conflicts)+1:02d}",
            "title": f"Conflicting Budget Caps ({v1:,} vs. {v2:,})",
            "severity": "Medium",
            "requirement_a": f"Budget cap stated as {v1:,}",
            "requirement_b": f"Alternate budget stated as {v2:,}",
            "source_a": f"{a['doc']} ({a['section']})",
            "source_b": f"{b['doc']} ({b['section']})",
            "quote_a": a["text"],
            "quote_b": b["text"],
            "explanation": "Two different budget ceilings appear across client communications and must be reconciled before locking the baseline.",
            "status": "Open",
            "resolution_reason": ""
        })

    return conflicts
