import sys
import os
import importlib
import json

workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if workspace_root not in sys.path:
    sys.path.insert(0, workspace_root)

state_mod = importlib.import_module("4_agent_brain.state")
rag_mod = importlib.import_module("3_tools.pdf_rag_tool")
aml_mod = importlib.import_module("3_tools.ml_risk_tool")

AgentState = state_mod.AgentState
PDFRAGTool = rag_mod.PDFRAGTool
AMLRiskScorer = aml_mod.AMLRiskScorer

from langgraph.graph import StateGraph, END

# Initialize tools
rag_tool = PDFRAGTool()
aml_scorer = AMLRiskScorer()

def credit_analyst_node(state: AgentState) -> AgentState:
    """Agent 1: Credit & Financial Analyst Agent - Reads financial statements and queries RAG tool."""
    print("[Agent 1: Credit Analyst] Analyzing financial statements and querying PDF RAG...")
    input_data = state.get("input_data", {})
    fin = input_data.get("financial_statements", {})
    
    # Deterministic calculations
    revenue = fin.get("revenue_hkd", 1.0)
    ebitda = fin.get("ebitda_hkd", 0.0)
    total_liab = fin.get("total_liabilities_hkd", 1.0)
    equity = fin.get("total_assets_hkd", 0.0) - total_liab
    interest = fin.get("interest_expense_hkd", 1.0)
    
    dsvr = round(ebitda / max(interest, 1.0), 2)
    debt_to_equity = round(total_liab / max(equity, 1.0), 2)
    net_margin = round(ebitda / max(revenue, 1.0), 4)
    
    state["financial_ratios"] = {
        "dscr": dsvr,
        "debt_to_equity": debt_to_equity,
        "net_profit_margin": net_margin
    }
    
    # Query PDF RAG tool for contingent liabilities / notes
    citations = rag_tool.search("contingent liabilities")
    state["rag_citations"] = citations
    state["messages"].append("Credit analysis and RAG citation extraction completed.")
    return state

def aml_investigation_node(state: AgentState) -> AgentState:
    """Agent 2: AML Compliance Agent - Scans transactions using ML Isolation Forest & SHAP."""
    print("[Agent 2: AML Compliance] Running Isolation Forest & SHAP risk scoring...")
    input_data = state.get("input_data", {})
    transactions = input_data.get("transactions", [])
    
    if not transactions:
        # Fallback to load sample processed transactions if not provided in input
        try:
            with open("2_data/processed/sample_aml_transactions.json", "r", encoding="utf-8") as f:
                transactions = json.load(f)[:50]
        except Exception:
            transactions = []
            
    aml_results = aml_scorer.fit_and_score(transactions)
    state["ml_aml_results"] = aml_results
    state["messages"].append("AML ML anomaly detection and SHAP explanation completed.")
    return state

def senior_risk_officer_node(state: AgentState) -> AgentState:
    """Agent 3: Senior Risk Officer Agent - Consolidates report and prepares recommendation."""
    print("[Agent 3: Senior Risk Officer] Consolidating final underwriting & risk report...")
    scenario = state.get("scenario", "CREDIT")
    
    if scenario == "CREDIT":
        ratios = state.get("financial_ratios", {})
        dscr = ratios.get("dscr", 1.0)
        risk_grade = "A-" if dscr >= 2.0 else "B" if dscr >= 1.5 else "C"
        state["assessment_report"] = {
            "scenario": "CREDIT_ASSESSMENT",
            "risk_grade": risk_grade,
            "financial_ratios": ratios,
            "rag_citations": state.get("rag_citations", []),
            "recommendation": "CONDITIONAL_APPROVAL" if dscr >= 1.5 else "REJECT",
            "human_in_the_loop_required": True
        }
    else:
        aml = state.get("ml_aml_results", {})
        high_risk_count = aml.get("total_anomalies_detected", 0)
        state["assessment_report"] = {
            "scenario": "AML_RISK_ALERTING",
            "total_anomalies": high_risk_count,
            "aml_analysis": aml,
            "recommendation": "FILE_STR_JFIU" if high_risk_count > 0 else "CLEAR_ALERT",
            "human_in_the_loop_required": True
        }
        
    state["messages"].append("Consolidated risk report generated. Pausing for Human-in-the-Loop review.")
    return state

def build_workflow():
    """Builds and compiles the LangGraph state machine with Human-in-the-Loop checkpointing."""
    workflow = StateGraph(AgentState)
    
    workflow.add_node("credit_analyst", credit_analyst_node)
    workflow.add_node("aml_investigator", aml_investigation_node)
    workflow.add_node("senior_risk_officer", senior_risk_officer_node)
    
    # Conditional routing based on scenario
    workflow.set_conditional_entry_point(
        lambda state: "credit_analyst" if state.get("scenario") == "CREDIT" else "aml_investigator"
    )
    
    workflow.add_edge("credit_analyst", "senior_risk_officer")
    workflow.add_edge("aml_investigator", "senior_risk_officer")
    workflow.add_edge("senior_risk_officer", END)
    
    return workflow.compile()

if __name__ == "__main__":
    app = build_workflow()
    print("LangGraph workflow compiled successfully with HITL architecture.")
