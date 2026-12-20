# AI Governance & Compliance Readiness Dashboard

An interactive **AI Governance & Risk-Scoring Prototype** that maps AI/ML and LLM application metadata to **EU AI Act** risk tiers, **NIST AI RMF** functions, and **ISO/IEC 42001** control checklists.

## Features
- **EU AI Act Risk Tier Classifier**: Classifies AI use cases into `Unacceptable`, `High-Risk`, `Limited-Risk`, or `Minimal-Risk` based on domain and human-oversight inputs.
- **NIST AI RMF & ISO/IEC 42001 Control Checklist**: Interactive control-review tracker across `GOVERN`, `MAP`, `MEASURE`, and `MANAGE`.
- **Data Lineage & Privacy Tracker**: Logs dataset sources, PII presence, retention policies, and model ownership.
- **Structured Risk Assessment Summary**: Exports JSON/Markdown risk summaries for technical and governance reviews.

## Project Structure
```text
ai-governance-compliance-dashboard/
├── src/
│   ├── __init__.py
│   └── governance.py   # Risk tiering, control mapping, and summary exporter
├── tests/
│   └── test_governance.py
├── app.py              # Streamlit interactive dashboard
├── requirements.txt
└── README.md
```

## Quickstart
```bash
pip install -r requirements.txt
streamlit run app.py
```

### Run Automated Tests
```bash
pytest -v
```
