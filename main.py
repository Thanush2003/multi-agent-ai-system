# from unittest import result

from agent.graph import (
    agent_graph
)

memory = []

while True:

    query = input("\nUser: ")

    if not query.strip():

        print("Please enter a query.")

        continue

    if query.lower() == "exit":

        break

    initial_state = {

        "user_query": query,

        "memory": memory,

        "messages": [],

        "research_findings": "",

        "research_findings_1": "",

        "research_findings_2": "",

        "merged_research": "",

        "subtasks": [],

        "parallel_results": [],

        "analysis_result": "",

        "writer_draft": "",

        "critique_feedback": "",

        "approved": False,

        "revision_needed": False,

        "next_agent": "",

        "critique_count": 0,

        "retry_count": 0,

        "tool_results": [],

        "final_answer": "",

        "trace_logs": []
    }
    result = agent_graph.invoke(
        initial_state
    )

    # print(result)

    memory = result["memory"]

    print(
        "\nAssistant:",
        result["final_answer"]
    )

    print("\nTRACE LOGS")

    for log in result["trace_logs"]:

        print(
            f"{log['agent']} | "
            f"{log['duration_ms']} ms | "
            f"{log['output']}"
        )



    # initial_state = {
    #     "user_query": query,

    #     "plan": [],

    #     "tool_results": [],

    #     "final_answer": "",

    #     "memory": memory,

    #     "retry_count": 0,
        
    #     "reflection_score": 0.0
    # }

    # result = agent_graph.invoke(
    #     initial_state
    # )

    # memory = result["memory"]

    # print(
    #     "\nAssistant:",
    #     result["final_answer"]
    # )
