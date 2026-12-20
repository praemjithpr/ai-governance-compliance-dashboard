# AI Governance & Compliance Readiness Dashboard

[![Python](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.32%2B-FF4B4B.svg)](https://streamlit.io/)
[![EU AI Act](https://img.shields.io/badge/Framework-EU%20AI%20Act%20%7C%20NIST%20AI%20RMF-0d47a1.svg)](#framework-mapping)

An interactive **AI Governance & Risk-Scoring Prototype** that maps AI/ML and LLM application metadata to **EU AI Act** risk tiers, **NIST AI RMF** functions, and **ISO/IEC 42001** control checklists.

---

## System Architecture

```mermaid
flowchart LR
    A[AI System Metadata<br/>Domain, GenAI Flag, Lineage] --> B[EU AI Act Risk Tier Classifier]
    C[Control Review Checklist<br/>GOV-01 to MAN-01] --> D[Readiness Scoring Engine]
    B --> D
    D --> E[Structured Risk Assessment Summary<br/>JSON Export + Recommendations]
```

## Key Capabilities

- **EU AI Act Risk Tier Classifier**: Classifies AI use cases into `Unacceptable Risk`, `High-Risk`, `Limited-Risk (Transparency Obligations)`, or `Minimal-Risk` based on application domain and GenAI usage.
- **NIST AI RMF & ISO/IEC 42001 Control Checklist**: Interactive control-review tracker covering system inventory, risk tiering, bias/fairness evaluation, guardrail testing, and human-in-the-loop oversight.
- **Data Lineage & Privacy Tracker**: Verifies whether dataset provenance, PII handling, and retention policies are documented.
- **Structured Risk Assessment Summary**: Exports a clean JSON risk summary with actionable remediation recommendations.

## Framework Mapping

| Control ID | Framework Alignment | Control Description |
| :--- | :--- | :--- |
| `GOV-01` | NIST AI RMF / ISO 42001 | AI System Inventory & Ownership |
| `MAP-01` | NIST AI RMF / EU AI Act | Intended Use & Risk Tier Classification |
| `MEA-01` | NIST AI RMF / ISO 42001 | Bias, Fairness & Accuracy Evaluation |
| `MEA-02` | OWASP LLM / ISO 42001 | Prompt Injection & PII Guardrail Testing |
| `MAN-01` | EU AI Act / ISO 42001 | Human-in-the-Loop Oversight & Logging |

## Project Structure

```text
ai-governance-compliance-dashboard/
├── src/
│   ├── __init__.py
│   └── governance.py       # Risk tiering, control mapping, and summary exporter
├── tests/
│   └── test_governance.py  # Automated pytest unit tests
├── .gitignore
├── app.py                  # Streamlit interactive dashboard
├── requirements.txt
└── README.md
```

## Quickstart

```bash
git clone https://github.com/praemjithpr/ai-governance-compliance-dashboard.git
cd ai-governance-compliance-dashboard
pip install -r requirements.txt
streamlit run app.py
```

## Running Tests

```bash
pytest -v
```
