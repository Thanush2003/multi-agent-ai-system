from state import MultiAgentState


def create_parallel_subtasks(
    query: str
):

    query = query.strip()

    if " and " in query.lower():

        parts = query.split(" and ")

        return [
            part.strip()
            for part in parts
        ]

    return [query]

def detect_query_type(query):

    query = query.lower()

    # -------------------------
    # MATH / CALCULATIONS
    # -------------------------

    math_symbols = [
        "+",
        "-",
        "*",
        "/"
    ]

    if (

        any(
            symbol in query
            for symbol in math_symbols
        )

        and

        any(
            char.isdigit()
            for char in query
        )

    ):

        return "analysis"

    # -------------------------
    # RESEARCH + ANALYSIS
    # -------------------------

    analysis_keywords = [

        "compare",
        "difference",
        "versus",
        "vs",
        "growth",
        "ratio",
        "profit",
        "revenue",
        "percentage"
        "financial",
        "performance",
        "investment",
        "outlook",
        "stock",
        "company"
    ]

    if any(

        keyword in query

        for keyword in analysis_keywords

    ):

        return "research_analysis"

    # -------------------------
    # SUMMARIZATION
    # -------------------------

    if "summarize" in query:

        return "writer"

    # -------------------------
    # DEFAULT
    # -------------------------

    return "research"


def supervisor_node(
    state: MultiAgentState
):

    query_type = detect_query_type(

        state["user_query"]

    )

    if (

        query_type == "research_analysis"

        and

        not state.get(
            "subtasks"
        )

    ):

        state[
            "subtasks"
        ] = create_parallel_subtasks(
            state[
                "user_query"
            ]
        )

    # ==================================
    # RESEARCH ONLY
    # ==================================

    if query_type == "research":

        if not state.get(
            "research_findings"
        ):

            state["next_agent"] = (
                "research"
            )

            return state

        if not state.get(
            "writer_draft"
        ):

            state["next_agent"] = (
                "writer"
            )

            return state

    # ==================================
    # ANALYSIS ONLY
    # ==================================

    elif query_type == "analysis":

        if not state.get(
            "analysis_result"
        ):

            state["next_agent"] = (
                "analysis"
            )

            return state

        if not state.get(
            "writer_draft"
        ):

            state["next_agent"] = (
                "writer"
            )

            return state

    # ==================================
    # RESEARCH + ANALYSIS
    # ==================================

    elif query_type == (
        "research_analysis"
    ):

        if not state.get(
            "merged_research"
        ):

            state[
                "next_agent"
            ] = (
                "parallel_dispatch"
            )

            return state

        if not state.get(
            "analysis_result"
        ):

            state["next_agent"] = (
                "analysis"
            )

            return state

        if not state.get(
            "writer_draft"
        ):

            state["next_agent"] = (
                "writer"
            )

            return state

    # ==================================
    # WRITER ONLY
    # ==================================

    elif query_type == "writer":

        if not state.get(
            "writer_draft"
        ):

            state["next_agent"] = (
                "writer"
            )

            return state

    # ==================================
    # CRITIC
    # ==================================

    if not state.get(
        "approved"
    ):

        # Critic has requested revision
        if state.get(
            "revision_needed",
            False
        ):

            if state.get(
                "critique_count",
                0
            ) < 2:

                state[
                    "critique_count"
                ] += 1

                state[
                    "next_agent"
                ] = "writer"

                return state

        state[
            "next_agent"
        ] = "critic"

        return state

    # ==================================
    # FINISH
    # ==================================

    state["next_agent"] = (
        "finish"
    )

    return state