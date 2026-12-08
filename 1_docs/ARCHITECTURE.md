# System Architecture & Technical Design Document
## Project: Hong Kong AI Agents Challenge - Finance & Business

---

## 1. Architecture Overview

The system follows a **Hybrid AI & Agentic Microservices Architecture**, combining deterministic financial algorithms, unsupervised machine learning (Isolation Forest + SHAP), Model Context Protocol (MCP) tool standardization, Agentic RAG with precise PDF page citation, and LangGraph-powered multi-agent orchestration.

```
+-------------------------------------------------------------------------+
|                        5_frontend_ui (Streamlit)                        |
+-------------------------------------------------------------------------+
                                     |
                                     v (REST API / JSON)
+-------------------------------------------------------------------------+
|                         FastAPI Gateway Server                          |
+-------------------------------------------------------------------------+
                                     |
                                     v (LangGraph State Machine)
+-------------------------------------------------------------------------+
|                        4_agent_brain (LangGraph)                        |
|   - Supervisor Agent                                                    |
|   - Credit Underwriting Agent                                           |
|   - AML Investigation Agent                                             |
|   - RAG Research Agent                                                  |
+-------------------------------------------------------------------------+
       |                             |                             |
       v                             v                             v
+------------------+      +--------------------+      +-------------------+
| 3_tools/         |      | 3_tools/           |      | 3_tools/          |
| Credit Scoring   |      | AML Anomaly Detect |      | Agentic RAG       |
| & Ratio Engine   |      | (Isolation Forest) |      | (Chroma + PDF)    |
+------------------+      +--------------------+      +-------------------+
       |                             |                             |
       +-----------------------------+-----------------------------+
                                     | (MCP Standard Protocol)
                                     v
+-------------------------------------------------------------------------+
|                        2_data / Vector Store                            |
+-------------------------------------------------------------------------+
```

---

## 2. Detailed Component Specifications

### 2.1. Hybrid AI Core
1. **Deterministic Calculators:** Financial ratios (DSCR, Debt/Equity, Quick Ratio, Net Margin) are computed via strict Python math formulas (`3_tools/credit_scoring_tool.py`) to eliminate LLM hallucination in numeric computation.
2. **ML Isolation Forest + SHAP:** Unsupervised anomaly detection (`3_tools/aml_detector_tool.py`) scores transaction patterns and computes SHAP feature attribution values for explainability.
3. **Agentic RAG with Page Citation:** Uses LangChain / LlamaIndex over ChromaDB (`3_tools/rag_pdf_tool.py`). When retrieving context from PDFs, chunk metadata explicitly stores `page_number` and `document_name`, which are preserved in the final agent response.

### 2.2. Model Context Protocol (MCP) Tools
All tools in `3_tools/` expose standardized JSON schema interfaces conforming to the Model Context Protocol (MCP), enabling seamless plug-and-play execution by LLM agents:
* `credit_scoring_tool`: Evaluates financial statements against credit risk models.
* `aml_detector_tool`: Runs Isolation Forest on transaction batches.
* `rag_pdf_tool`: Searches vector store and returns snippets with exact page references.

### 2.3. LangGraph Orchestration & Human-in-the-Loop (HITL)
* **State Management (`4_agent_brain/state.py`):** Maintains graph state including messages, extracted data, risk scores, audit logs, and HITL flags.
* **State Machine (`4_agent_brain/graph.py`):**
  1. `supervisor_node`: Analyzes incoming request and routes to Credit or AML specialist.
  2. `credit_analyst_node` / `aml_investigator_node`: Executes respective tool suites.
  3. `hitl_checkpoint`: Pauses execution if loan amount $> HK\$ 10\text{M}$ or AML risk score $> 80$, awaiting human approval via FastAPI / Streamlit.
  4. `synthesizer_node`: Compiles final JSON response.

---

## 3. Technology Stack
* **Language:** Python 3.10+
* **Orchestration:** LangGraph, LangChain
* **API Framework:** FastAPI, Uvicorn
* **ML & Analytics:** Scikit-Learn (Isolation Forest), SHAP, Pandas, NumPy
* **Vector Database:** ChromaDB
* **Frontend:** Streamlit
* **Protocol:** Model Context Protocol (MCP)
