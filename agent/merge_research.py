from state import MultiAgentState


def merge_research_agent(
    state: MultiAgentState
):

    result_1 = state.get(
        "research_findings_1",
        ""
    )

    result_2 = state.get(
        "research_findings_2",
        ""
    )

    merged = f"""

Research Topic 1:
{result_1}

Research Topic 2:
{result_2}

"""

    state[
        "merged_research"
    ] = merged

    state[
        "research_findings"
    ] = merged

    logs = state.get(
        "trace_logs",
        []
    )

    logs.append(
        {
            "agent":
            "parallel_research",

            "input":
            state.get(
                "subtasks",
                []
            ),

            "output":
            "Merged Research",

            "duration_ms":
            0
        }
    )

    state[
        "trace_logs"
    ] = logs

    return state