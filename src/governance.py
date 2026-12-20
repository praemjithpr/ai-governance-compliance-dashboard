"""EU AI Act risk tiering, NIST AI RMF / ISO 42001 control mapping, and summary export."""

from dataclasses import dataclass, asdict
from typing import List, Dict, Any

HIGH_RISK_DOMAINS = {
    "Hiring & Recruitment",
    "Credit Scoring & Finance",
    "Healthcare & Diagnostics",
    "Biometrics & Law Enforcement",
    "Critical Infrastructure",
}

UNACCEPTABLE_DOMAINS = {
    "Social Scoring",
    "Subliminal Manipulation",
}

CONTROL_CATALOG = [
    {"id": "GOV-01", "framework": "NIST AI RMF / ISO 42001", "control": "AI System Inventory & Ownership"},
    {"id": "MAP-01", "framework": "NIST AI RMF / EU AI Act", "control": "Intended Use & Risk Tier Classification"},
    {"id": "MEA-01", "framework": "NIST AI RMF / ISO 42001", "control": "Bias, Fairness & Accuracy Evaluation"},
    {"id": "MEA-02", "framework": "OWASP LLM / ISO 42001", "control": "Prompt Injection & PII Guardrail Testing"},
    {"id": "MAN-01", "framework": "EU AI Act / ISO 42001", "control": "Human-in-the-Loop Oversight & Logging"},
]


@dataclass
class GovernanceAssessment:
    system_name: str
    domain: str
    eu_ai_act_tier: str
    readiness_score: int
    controls_passed: int
    total_controls: int
    data_lineage_documented: bool
    recommendations: List[str]


def classify_eu_ai_act_tier(domain: str, is_generative_ai: bool = True) -> str:
    """Classify an AI system into EU AI Act risk tiers."""
    if domain in UNACCEPTABLE_DOMAINS:
        return "Unacceptable Risk"
    if domain in HIGH_RISK_DOMAINS:
        return "High-Risk"
    if is_generative_ai:
        return "Limited-Risk (Transparency Obligations)"
    return "Minimal-Risk"


def evaluate_governance_readiness(
    system_name: str,
    domain: str,
    is_generative_ai: bool,
    passed_control_ids: List[str],
    data_lineage_documented: bool,
) -> Dict[str, Any]:
    """Compute governance readiness score and structured risk summary."""
    tier = classify_eu_ai_act_tier(domain, is_generative_ai)
    total = len(CONTROL_CATALOG)
    passed = len([c for c in CONTROL_CATALOG if c["id"] in passed_control_ids])
    score = int((passed / total) * 100) if total else 0

    recommendations: List[str] = []
    for ctrl in CONTROL_CATALOG:
        if ctrl["id"] not in passed_control_ids:
            recommendations.append(f"Implement {ctrl['id']}: {ctrl['control']} ({ctrl['framework']})")
    if not data_lineage_documented:
        recommendations.append("Document dataset provenance, PII handling, and retention policy.")

    assessment = GovernanceAssessment(
        system_name=system_name,
        domain=domain,
        eu_ai_act_tier=tier,
        readiness_score=score,
        controls_passed=passed,
        total_controls=total,
        data_lineage_documented=data_lineage_documented,
        recommendations=recommendations,
    )
    return asdict(assessment)
