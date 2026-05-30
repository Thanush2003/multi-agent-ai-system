import time
import ollama

from state import MultiAgentState


def analysis_agent(
    state: MultiAgentState
):

    start_time = time.time()

    research = state.get(
        "research_findings",
        ""
    )

    if not research:

        state[
            "analysis_result"
        ] = (
            "No research findings available."
        )

        return state

    prompt = f"""
You are a financial analysis agent.

Analyze the research findings.

Return ONLY:

1. Financial Strengths
2. Growth Drivers
3. Risks
4. Key Metrics

Do not invent facts.

Use only the provided evidence.

Research Findings:

{research}
"""

    try:

        response = ollama.chat(

            model="llama3",

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        analysis = (
            response["message"]["content"]
        )

        state[
            "analysis_result"
        ] = analysis

        state[
            "trace_logs"
        ].append(
            {
                "agent":
                "analysis",

                "input":
                "research_findings",

                "output":
                analysis[:100],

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
            "analysis_result"
        ] = (
            f"Analysis error: {str(e)}"
        )

        return state