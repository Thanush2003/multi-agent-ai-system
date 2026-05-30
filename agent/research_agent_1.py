import time

from state import MultiAgentState

from tools.rag_tool_wrapper import (
    rag_tool
)

from tools.web_search_tool import (
    web_search_tool
)


def research_agent_1(
    state: MultiAgentState
):

    start_time = time.time()

    subtasks = state.get(
        "subtasks",
        []
    )

    if len(subtasks) > 0:

        query = subtasks[0]

    else:

        query = state["user_query"]

    try:

        rag_result = (
            rag_tool["function"](
                query
            )
        )

        duration = round(
            (time.time() - start_time) * 1000,
            2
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

            

            return {

                "research_findings_1":
                rag_result,
            }

        web_result = (
            web_search_tool[
                "function"
            ](query)
        )


        return {

            "research_findings_1":
            web_result,
        }

    except Exception as e:

        return {

            "research_findings_1":
            f"Research error: {str(e)}"
        }