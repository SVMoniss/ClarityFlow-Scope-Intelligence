from ai.pipeline import run_analysis_pipeline

def test_pipeline_extracts_and_flags_vague_terms():
    sample = (
        "Users must log in with email and password. "
        "The dashboard should be fast and modern."
    )
    res = run_analysis_pipeline("Portal", sample)
    assert len(res.requirements) == 2
    assert res.requirements[0].status == "confirmed"
    assert res.requirements[1].status == "unclear"
    assert "fast" in res.requirements[1].ambiguous_terms
    assert len(res.clarification_questions) >= 1
