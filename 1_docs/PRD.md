# Product Requirements Document (PRD)
## Project: Hong Kong AI Agents Challenge - Finance & Business
### Focus: Scenario 1 (Corporate Credit Assessment) & Scenario 3 (AML Risk Alerting)

---

## 1. Executive Summary & Vision
This project delivers an enterprise-grade, hybrid AI agentic platform designed for the **Hong Kong AI Agents Challenge (Finance & Business Track)**. The system solves complex decision-making bottlenecks in commercial banking by combining deterministic financial metrics, machine learning anomaly detection (Isolation Forest + SHAP), Agentic RAG with precise PDF page citation, Model Context Protocol (MCP) standardized tool execution, and stateful LangGraph orchestration with Human-in-the-Loop (HITL) approval gates.

---

## 2. Target Scenarios & Scope

### Scenario 1: Corporate Credit Assessment & Underwriting
* **Objective:** Automate corporate credit evaluation, balance sheet analysis, debt-service coverage ratio (DSCR) computation, credit risk grading (AAA to D), and loan approval/rejection recommendation.
* **Key Features:**
  * Ingestion of corporate annual reports, audited financial statements, and tax returns (PDF format).
  * Extraction of key financial ratios (Liquidity, Leverage, Profitability, Efficiency).
  * ML-based credit risk scoring combined with SHAP local explainability.
  * Agentic RAG to cross-verify qualitative notes (auditor opinions, contingent liabilities) with exact page citations.
  * Human-in-the-Loop review for credit committee sign-off on borderline loan applications ($>HK\$ 10\text{M}$).

### Scenario 3: Anti-Money Laundering (AML) Risk Alerting & Transaction Monitoring
* **Objective:** Detect complex money laundering typologies (layering, smurfing, shell company transactions) in corporate accounts.
* **Key Features:**
  * Unsupervised ML anomaly detection (Isolation Forest) on transaction velocity, amount deviation, and counterparties.
  * Integration with MCP-compliant AML toolsets for Sanction/PEP screening.
  * Automated generation of Suspicious Transaction Report (STR) drafts compliant with Hong Kong Joint Financial Intelligence Unit (JFIU) standards.

---

## 3. System Architecture & Core Modules

1. **Frontend UI (`5_frontend_ui/`):** Streamlit-based executive dashboard providing real-time credit underwriting reports, AML risk alerts, chat interface with the AI agent, and HITL review modals.
2. **Agent Brain (`4_agent_brain/`):** LangGraph state machine orchestrating agent workflows (Supervisor, Credit Analyst, AML Investigator, RAG Retriever).
3. **Tools & MCP Server (`3_tools/`):** Modular Python functions wrapped under the Model Context Protocol (MCP) standard for deterministic calculation, PDF RAG search, ML scoring, and external screening.
4. **Data & Storage (`2_data/`):** Vector database (Chroma/FAISS) for financial document embeddings and structured SQLite/JSON store for audit logs.

---

## 4. Input & Output JSON Specifications

### 4.1. Scenario 1 Input & Output JSON

**Input JSON (`/api/v1/credit/assess`):**
```json
{
  "company_id": "HK-CORP-98765",
  "company_name": "Asia Apex Logistics Ltd.",
  "requested_loan_amount_hkd": 15000000.0,
  "loan_purpose": "Fleet expansion and working capital",
  "financial_statements": {
    "fiscal_year": 2025,
    "revenue_hkd": 120000000.0,
    "ebitda_hkd": 18500000.0,
    "total_assets_hkd": 95000000.0,
    "total_liabilities_hkd": 42000000.0,
    "cash_and_equivalents_hkd": 12500000.0,
    "short_term_debt_hkd": 8000000.0,
    "long_term_debt_hkd": 15000000.0,
    "interest_expense_hkd": 2100000.0
  },
  "documents": [
    "2025_annual_report.pdf",
    "audited_financial_statements_2025.pdf"
  ]
}
```

**Output JSON:**
```json
{
  "assessment_id": "CREDIT-ASSESS-2026-0042",
  "company_id": "HK-CORP-98765",
  "timestamp": "2026-12-08T14:30:00Z",
  "credit_score": 78.5,
  "risk_grade": "A-",
  "recommendation": "CONDITIONAL_APPROVAL",
  "max_recommended_limit_hkd": 12000000.0,
  "financial_ratios": {
    "dscr": 2.45,
    "debt_to_equity": 0.43,
    "current_ratio": 1.56,
    "net_profit_margin": 0.112
  },
  "ml_shap_explanation": [
    {"feature": "DSCR (2.45)", "impact": "+15.2", "description": "Strong cash flow coverage relative to debt service."},
    {"feature": "Debt-to-Equity (0.43)", "impact": "+8.1", "description": "Conservative leverage profile."},
    {"feature": "Short-term Debt Maturity", "impact": "-4.5", "description": "Concentrated debt due within 12 months."}
  ],
  "rag_citations": [
    {
      "document": "2025_annual_report.pdf",
      "page": 42,
      "snippet": "Contingent liabilities relating to ongoing litigation estimated at HK$ 1.2M."
    }
  ],
  "human_in_the_loop_required": true,
  "approval_status": "PENDING_CREDIT_COMMITTEE"
}
```

### 4.2. Scenario 3 Input & Output JSON

**Input JSON (`/api/v1/aml/investigate`):**
```json
{
  "alert_id": "AML-ALRT-88321",
  "account_id": "HK-ACC-4432109",
  "entity_name": "Global Trade Ventures (HK) Co.",
  "monitoring_period": "2026-11-01_to_2026-12-01",
  "transactions_summary": {
    "total_inflow_hkd": 48500000.0,
    "total_outflow_hkd": 48200000.0,
    "transaction_count": 142,
    "high_risk_jurisdictions_involved": ["Jurisdiction X"]
  },
  "recent_transactions": [
    {
      "tx_id": "TX-998811",
      "timestamp": "2026-12-01T09:15:00Z",
      "amount_hkd": 4900000.0,
      "direction": "INFLOW",
      "counterparty": "Offshore Shell Ltd.",
      "counterparty_bank": "Global Trust Bank, Cayman"
    }
  ]
}
```

**Output JSON:**
```json
{
  "investigation_id": "AML-INV-2026-0991",
  "alert_id": "AML-ALRT-88321",
  "timestamp": "2026-12-08T14:35:00Z",
  "risk_score": 89.2,
  "risk_level": "HIGH_RISK",
  "typology_matches": [
    "Rapid Layering / Pass-through Account",
    "Structuring / Smurfing just below HK$ 5M threshold"
  ],
  "ml_isolation_forest": {
    "anomaly_score": 0.94,
    "is_anomaly": true,
    "contributing_factors": ["Extreme velocity of funds", "Immediate outflow post-inflow (>95% ratio)"]
  },
  "sanction_pep_screening": {
    "matched": false,
    "details": "No direct hits on HKMA, OFAC, or UNSC sanction lists."
  },
  "draft_str": {
    "filing_recommended": true,
    "reasoning": "Account exhibited textbook layering behavior with incoming funds from high-risk offshore entity transferred out within 2 hours without clear commercial rationale.",
    "jfiu_template_fields": {
      "suspect_name": "Global Trade Ventures (HK) Co.",
      "account_number": "HK-ACC-4432109",
      "total_suspicious_amount_hkd": 48500000.0,
      "summary_of_suspicion": "Pass-through activity indicative of money laundering."
    }
  },
  "human_in_the_loop_required": true,
  "compliance_officer_review": "PENDING"
}
```

---

## 5. Non-Functional Requirements
* **Performance:** End-to-end credit assessment response time $< 8$ seconds; AML alert triage $< 5$ seconds.
* **Security & Compliance:** Strict adherence to Hong Kong Personal Data (Privacy) Ordinance (PDPO) and HKMA AML/CFT guidelines. All financial numbers parsed with decimal precision.
* **Auditability:** Every decision step logged with timestamp, agent reasoning, and exact tool outputs.
