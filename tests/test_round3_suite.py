import os
import sys
import pytest
from fastapi.testclient import TestClient

# Use isolated test SQLite DB
os.environ["DATABASE_URL"] = "sqlite:///./test_clarityflow_r3.db"
if os.path.exists("test_clarityflow_r3.db"):
    os.remove("test_clarityflow_r3.db")

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT)
from backend.app.main import app

client = TestClient(app)

def test_end_to_end_food_delivery_round3():
    # Create Food Delivery App project
    res = client.post("/api/v1/projects", json={
        "name": "QuickBite Food Delivery App",
        "client_name": "QuickBite Hospitality",
        "description": "Modern mobile food delivery platform",
        "currency": "USD",
        "hourly_rate": 90,
        "hours_per_day": 6
    })
    assert res.status_code == 200
    prj = res.json()
    pid, token = prj["id"], prj["portal_token"]

    # Test 1: Cross-Document Conflict Detection (Food Delivery Demo)
    d1 = client.post(f"/api/v1/projects/{pid}/documents", json={
        "filename": "initial_client_brief.txt",
        "content": "We need a modern food delivery app. Customers should browse restaurants, order food and pay online. It should be fast and easy to use. We do not want third-party integrations in the first version."
    })
    d2 = client.post(f"/api/v1/projects/{pid}/documents", json={
        "filename": "followup_message.txt",
        "content": "Please integrate Stripe payments and Google login."
    })
    assert d1.status_code == 200 and d2.status_code == 200

    ana = client.post(f"/api/v1/projects/{pid}/analyze")
    assert ana.status_code == 200
    body = ana.json()
    assert body["ai_engine"]["mode"] == "rule_based_fallback"
    assert len(body["conflicts"]) >= 1
    conf = body["conflicts"][0]
    assert conf["severity"] == "High"
    assert "third-party" in conf["quote_a"].lower()
    assert "stripe" in conf["quote_b"].lower()

    # Duplicate analysis must not duplicate clarification questions
    ana2 = client.post(f"/api/v1/projects/{pid}/analyze")
    assert ana2.json()["new_questions_count"] == 0

    # Test 2: Isolated Client Decision Portal
    bad_portal = client.get("/api/v1/portal/invalid_token_xyz")
    assert bad_portal.status_code == 403

    portal = client.get(f"/api/v1/portal/{token}")
    assert portal.status_code == 200
    qs = portal.json()["questions"]
    assert len(qs) >= 1

    dec = client.post(f"/api/v1/portal/{token}/decisions", json={
        "question_id": qs[0]["id"],
        "client_name": "QuickBite Founder",
        "answer": "Allow Stripe payments in v1.0, defer Google login to v1.1.",
        "decision": "Approved",
        "comments": "Confirmed with finance team."
    })
    assert dec.status_code == 200
    assert dec.json()["status"] == "Approved"
    assert dec.json()["decided_at"] is not None

    # Test 3: Approved Scope Baseline (V1.0) & Scope Creep Impact Analysis -> V1.1
    bl = client.post(f"/api/v1/projects/{pid}/baselines", json={
        "version": "V1.0",
        "requirements": [
            {"code": "REQ-01", "title": "Customer registration and email login", "description": "Standard email/password signup."},
            {"code": "REQ-02", "title": "Restaurant browsing and food ordering", "description": "Browse menus and place orders."}
        ]
    })
    assert bl.status_code == 200
    bl_id = bl.json()["id"]

    appr = client.post(f"/api/v1/projects/{pid}/baselines/{bl_id}/approve", json={"approved_by": "Moniss Vijayabaskaran"})
    assert appr.status_code == 200 and appr.json()["status"] == "Approved"

    cr = client.post(f"/api/v1/projects/{pid}/change-requests", json={
        "request_text": "Add Google and Apple social login."
    })
    assert cr.status_code == 200
    cr_data = cr.json()
    assert cr_data["classification"] == "New Scope"
    assert cr_data["scope_creep"] is True
    assert cr_data["estimated_hours"] > 0

    cr_appr = client.post(f"/api/v1/projects/{pid}/change-requests/{cr_data['id']}/approve", json={
        "approved_by": "Moniss Vijayabaskaran",
        "estimated_hours": 12,
        "estimated_days": 2,
        "promote_version": "V1.1"
    })
    assert cr_appr.status_code == 200
    assert cr_appr.json()["new_baseline_version"] == "V1.1"
    assert len(cr_appr.json()["diff"]["added"]) == 1

def test_edge_cases_invalid_upload_and_empty_form():
    # Empty project name rejected (422)
    bad_prj = client.post("/api/v1/projects", json={"name": "", "client_name": "Acme"})
    assert bad_prj.status_code == 422

    prj = client.post("/api/v1/projects", json={"name": "Edge Case App", "client_name": "Acme Corp"}).json()
    # Invalid file extension rejected (400)
    bad_doc = client.post(f"/api/v1/projects/{prj['id']}/documents", json={
        "filename": "unsupported.exe",
        "content": "binary payload"
    })
    assert bad_doc.status_code == 400
