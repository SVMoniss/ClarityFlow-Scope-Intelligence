from backend.app.schemas.request import AnalyzeRequest, ScopeCheckRequest
from backend.app.services.analysis_service import analyze_project_text, evaluate_scope_creep

def test_analyze_service():
    out = analyze_project_text(
        AnalyzeRequest(
            project_name="Clarity Demo",
            client_name="Acme",
            raw_text="The app must export PDF reports. Checkout should feel seamless.",
        )
    )
    assert out.project_name == "Clarity Demo"
    assert len(out.requirements) == 2

def test_scope_creep_service():
    out = evaluate_scope_creep(
        ScopeCheckRequest(
            project_name="Clarity Demo",
            confirmed_requirements=["Web portal with PDF export"],
            new_request="Add a native iOS app and WhatsApp bot",
            hourly_rate=100,
        )
    )
    assert out.classification == "out_of_scope"
    assert out.estimated_addon_cost > 0
