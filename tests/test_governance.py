"""Unit tests for AI Governance & Compliance Readiness Dashboard."""

from src.governance import classify_eu_ai_act_tier, evaluate_governance_readiness


def test_eu_ai_act_high_risk():
    assert classify_eu_ai_act_tier("Hiring & Recruitment", is_generative_ai=True) == "High-Risk"


def test_eu_ai_act_limited_risk():
    tier = classify_eu_ai_act_tier("Customer Support Chatbot", is_generative_ai=True)
    assert tier == "Limited-Risk (Transparency Obligations)"


def test_readiness_score_calculation():
    res = evaluate_governance_readiness(
        system_name="TestBot",
        domain="General Productivity",
        is_generative_ai=True,
        passed_control_ids=["GOV-01", "MAP-01"],
        data_lineage_documented=False,
    )
    assert res["readiness_score"] == 40
    assert res["controls_passed"] == 2
    assert len(res["recommendations"]) == 4
