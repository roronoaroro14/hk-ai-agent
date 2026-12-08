from typing import TypedDict, List, Dict, Any, Optional

class AgentState(TypedDict):
    """Defines the state structure for LangGraph multi-agent orchestration."""
    session_id: str
    scenario: str # "CREDIT" or "AML"
    input_data: Dict[str, Any]
    
    # Intermediate outputs
    financial_ratios: Optional[Dict[str, float]]
    rag_citations: Optional[List[Dict[str, Any]]]
    ml_aml_results: Optional[Dict[str, Any]]
    
    # Final consolidated assessment
    assessment_report: Optional[Dict[str, Any]]
    
    # Human-in-the-loop approval status
    human_approved: Optional[bool]
    approval_comments: Optional[str]
    messages: List[str]
