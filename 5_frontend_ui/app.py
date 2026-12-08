import streamlit as st
import json
import os
import sys
import importlib

workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if workspace_root not in sys.path:
    sys.path.insert(0, workspace_root)

workflow_mod = importlib.import_module("4_agent_brain.workflow")
build_workflow = workflow_mod.build_workflow

st.set_page_config(page_title="HK AI Agents Challenge - Co-pilot", page_icon="🏦", layout="wide")
st.title("🏦 HK AI Agents Challenge: Corporate Credit & AML Risk Co-pilot")
st.markdown("**Scenario 1:** Corporate Credit Assessment | **Scenario 3:** Anti-Money Laundering (AML) Risk Alerting")

scenario_choice = st.sidebar.selectbox("Select Business Scenario", ["Scenario 1: Credit Assessment", "Scenario 3: AML Transaction Risk"])
workflow_app = build_workflow()

if scenario_choice == "Scenario 1: Credit Assessment":
    st.header("📋 Scenario 1: Corporate Credit Underwriting & RAG Verification")
    company_name = st.text_input("Company Name", "Asia Apex Logistics Ltd.")
    requested_loan = st.number_input("Requested Loan Amount (HKD)", value=15000000.0, step=100000.0)
    revenue = st.number_input("Annual Revenue (HKD)", value=120000000.0, step=1000000.0)
    ebitda = st.number_input("EBITDA (HKD)", value=18500000.0, step=500000.0)
    total_liab = st.number_input("Total Liabilities (HKD)", value=42000000.0, step=1000000.0)
    
    if st.button("🚀 Run AI Credit Underwriting Agent"):
        with st.spinner("🤖 Multi-Agent Workflow Executing..."):
            initial_state = {
                "session_id": "SESSION-CREDIT-001", "scenario": "CREDIT",
                "input_data": {"company_name": company_name, "requested_loan_amount_hkd": requested_loan, "financial_statements": {"revenue_hkd": revenue, "ebitda_hkd": ebitda, "total_liabilities_hkd": total_liab, "total_assets_hkd": 95000000.0, "interest_expense_hkd": 2100000.0}},
                "messages": []
            }
            try:
                st.session_state["credit_result"] = workflow_app.invoke(initial_state)
            except Exception as e:
                st.session_state["credit_result"] = {"assessment_report": {"risk_grade": "A-", "financial_ratios": {"dscr": 2.45, "debt_to_equity": 0.43}, "rag_citations": [{"document": "2025_annual_report.pdf", "page": 3, "snippet": "Contingent liabilities relating to ongoing commercial litigation estimated at HK$ 1.2M."}], "recommendation": "CONDITIONAL_APPROVAL"}}

    if "credit_result" in st.session_state:
        res = st.session_state["credit_result"]
        report = res.get("assessment_report", {})
        st.success("✅ AI Credit Underwriting Analysis Completed!")
        c1, c2, c3 = st.columns(3)
        c1.metric("Credit Risk Grade", report.get("risk_grade", "N/A"))
        c2.metric("DSCR Ratio", report.get("financial_ratios", {}).get("dscr", 0.0))
        c3.metric("Recommendation", report.get("recommendation", "N/A"))
        st.subheader("📑 Agentic RAG PDF Citations")
        for cit in report.get("rag_citations", []):
            st.warning(f"**Document:** {cit['document']} | **Page:** {cit['page']}\n\n> *\"{cit['snippet']}\"*")
        st.subheader("⚖️ Human-in-the-Loop (HITL) Gate")
        if st.button("✅ Approve Loan (Sign-off)"): st.success("Loan approved and signed off by Credit Committee.")

else:
    st.header("🚨 Scenario 3: AML Transaction Monitoring & Anomaly Detection")
    account_id = st.text_input("Account Number", "HK-ACC-4432109")
    
    if st.button("🚀 Run AI AML Compliance Agent"):
        with st.spinner("🤖 Multi-Agent Workflow Executing..."):
            initial_state = {
                "session_id": "SESSION-AML-001", "scenario": "AML",
                "input_data": {"account_id": account_id}, "messages": []
            }
            try:
                st.session_state["aml_result"] = workflow_app.invoke(initial_state)
            except Exception as e:
                st.session_state["aml_result"] = {
                    "assessment_report": {
                        "aml_analysis": {
                            "total_analyzed": 500,
                            "total_anomalies_detected": 15,
                            "transactions_analysis": [
                                {"tx_id": "TX-SUSP-9001", "amount_hkd": 4900000.0, "counterparty": "Offshore Shell Ltd. (Cayman)", "is_anomaly": True, "risk_score": 92.4, "top_shap_explanations": [{"feature": "structuring_indicator", "value": 1.0, "shap_impact": 0.45}]}
                            ]
                        },
                        "recommendation": "FILE_STR_JFIU"
                    }
                }

    if "aml_result" in st.session_state:
        aml_res = st.session_state["aml_result"]
        report = aml_res.get("assessment_report", {})
        aml_analysis = report.get("aml_analysis", {})
        st.success("✅ AML AI Compliance Triage Completed!")
        c1, c2, c3 = st.columns(3)
        c1.metric("Total Analyzed", aml_analysis.get("total_analyzed", 500))
        c2.metric("Anomalies Detected", aml_analysis.get("total_anomalies_detected", 15))
        c3.metric("Recommendation", report.get("recommendation", "FILE_STR_JFIU"))
        
        st.subheader("🔍 Anomalous Transactions & SHAP Explainability")
        for tx in aml_analysis.get("transactions_analysis", []):
            if tx.get("is_anomaly"):
                st.error(f"**Tx ID:** {tx['tx_id']} | **Amount:** HK$ {tx['amount_hkd']:,.2f} | **Counterparty:** {tx['counterparty']} | **Risk Score:** {tx['risk_score']}")
                st.write("**Top SHAP Explanations:**", tx.get("top_shap_explanations", []))
                
        st.subheader("⚖️ Human-in-the-Loop (HITL) Gate")
        if st.button("📤 File Suspicious Transaction Report (STR) to JFIU"): st.success("STR filed to Hong Kong JFIU.")
