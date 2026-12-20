"""Streamlit UI for AI Governance & Compliance Readiness Dashboard."""

import json
import streamlit as st
from src.governance import CONTROL_CATALOG, evaluate_governance_readiness

st.set_page_config(page_title="AI Governance Readiness Dashboard", layout="wide")
st.title("AI Governance & Compliance Readiness Dashboard")
st.caption("Prototype mapping AI/LLM system metadata to EU AI Act, NIST AI RMF & ISO/IEC 42001 controls.")

with st.sidebar:
    st.header("System Metadata")
    system_name = st.text_input("AI System Name", value="Enterprise RAG Assistant")
    domain = st.selectbox(
        "Application Domain",
        [
            "General Productivity",
            "Customer Support Chatbot",
            "Hiring & Recruitment",
            "Credit Scoring & Finance",
            "Healthcare & Diagnostics",
            "Critical Infrastructure",
        ],
    )
    is_genai = st.checkbox("Uses Generative AI / LLMs", value=True)
    lineage_ok = st.checkbox("Data Lineage & PII Policy Documented", value=True)

st.subheader("Control Review Checklist (NIST AI RMF & ISO/IEC 42001)")
passed_ids = []
for ctrl in CONTROL_CATALOG:
    if st.checkbox(f"**{ctrl['id']}** — {ctrl['control']} *({ctrl['framework']})*", value=True):
        passed_ids.append(ctrl["id"])

result = evaluate_governance_readiness(system_name, domain, is_genai, passed_ids, lineage_ok)

col1, col2, col3 = st.columns(3)
col1.metric("EU AI Act Risk Tier", result["eu_ai_act_tier"])
col2.metric("Readiness Score", f"{result['readiness_score']}%")
col3.metric("Controls Passed", f"{result['controls_passed']} / {result['total_controls']}")

st.subheader("Structured Risk Assessment Summary")
if result["recommendations"]:
    for rec in result["recommendations"]:
        st.warning(rec)
else:
    st.success("All baseline governance controls are satisfied.")

st.download_button(
    "Download Risk Summary (JSON)",
    data=json.dumps(result, indent=2),
    file_name="ai_governance_summary.json",
    mime="application/json",
)
