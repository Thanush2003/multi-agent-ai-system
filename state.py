from typing import TypedDict
from typing import List
from typing import Dict
from typing import Any


class MultiAgentState(TypedDict):

    # =========================================
    # USER INPUT
    # =========================================

    user_query: str

    # =========================================
    # CHAT MEMORY
    # =========================================

    memory: List[str]

    messages: List[str]

    # =========================================
    # RESEARCH OUTPUT
    # =========================================

    research_findings: str

    research_findings_1: str

    research_findings_2: str

    merged_research: str

    subtasks: List[str]

    parallel_results: List[str]
    # =========================================
    # ANALYSIS OUTPUT
    # =========================================

    analysis_result: str

    # =========================================
    # WRITER OUTPUT
    # =========================================

    writer_draft: str

    # =========================================
    # CRITIC OUTPUT
    # =========================================

    critique_feedback: str

    approved: bool

    revision_needed: bool

    # =========================================
    # SUPERVISOR CONTROL
    # =========================================

    next_agent: str

    critique_count: int

    retry_count: int

    # =========================================
    # TOOL RESULTS
    # =========================================

    tool_results: List[Dict[str, Any]]

    # =========================================
    # FINAL OUTPUT
    # =========================================

    final_answer: str

    # =========================================
    # OBSERVABILITY / TRACING
    # =========================================

    trace_logs: List[Dict[str, Any]]