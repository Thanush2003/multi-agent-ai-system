import time

from state import MultiAgentState

from tools.rag_tool_wrapper import (
    rag_tool
)

from tools.web_search_tool import (
    web_search_tool
)


def research_agent(
    state: MultiAgentState
):

    start_time = time.time()

    query = state["user_query"]

    try:

        rag_result = (
            rag_tool["function"](
                query
            )
        )

        if (

            rag_result

            and

            "could not find"
            not in rag_result.lower()

            and

            "failed"
            not in rag_result.lower()

        ):

            state[
                "research_findings"
            ] = rag_result

            state[
                "trace_logs"
            ].append(

                {

                    "agent":
                    "research",

                    "input":
                    query,

                    "output":
                    "RAG Retrieval",

                    "duration_ms":
                    round(
                        (
                            time.time()
                            -
                            start_time
                        ) * 1000,
                        2
                    )
                }
            )

            return state

        web_result = (
            web_search_tool[
                "function"
            ](query)
        )

        state[
            "research_findings"
        ] = web_result

        state[
            "trace_logs"
        ].append(

            {

                "agent":
                "research",

                "input":
                query,

                "output":
                "Web Search",

                "duration_ms":
                round(
                    (
                        time.time()
                        -
                        start_time
                    ) * 1000,
                    2
                )
            }
        )

        return state

    except Exception as e:

        state[
            "research_findings"
        ] = (
            f"Research error: {str(e)}"
        )

        state[
            "trace_logs"
        ].append(

            {

                "agent":
                "research",

                "input":
                query,

                "output":
                "Error",

                "duration_ms":
                round(
                    (
                        time.time()
                        -
                        start_time
                    ) * 1000,
                    2
                )
            }
        )

        return state