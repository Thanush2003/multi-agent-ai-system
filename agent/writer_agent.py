import time
import ollama

from state import MultiAgentState


def writer_agent(
    state: MultiAgentState
):

    start_time = time.time()

    research = state.get(
        "research_findings",
        ""
    )

    analysis = state.get(
        "analysis_result",
        ""
    )

    memory = "\n".join(
        state["memory"]
    )

    evidence = f"""

Research Findings:
{research}

Analysis Results:
{analysis}

"""

    evidence_lower = (
        evidence.lower()
    )

    if (

        "research error"
        in evidence_lower

        or

        "analysis error"
        in evidence_lower

    ):

        draft = (
            "I do not have enough reliable "
            "information to answer that."
        )

    else:

        prompt = f"""
You are a professional investment research analyst.

Use ONLY the provided evidence.

Never use outside knowledge.

Create a structured analyst-style memo.

Format:

# Investment Research Memo

## Executive Summary

## Key Findings

## Revenue / Financial Analysis

## Growth Drivers

## Risks

## Investment Outlook

## Conclusion

Conversation Memory:
{memory}

User Question:
{state["user_query"]}

Evidence:
{evidence}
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

            draft = (
                response["message"]["content"]
            )

        except Exception:

            draft = (
                "Answer generation failed."
            )

    state[
        "writer_draft"
    ] = draft

    state[
        "trace_logs"
    ].append(

        {

            "agent":
            "writer",

            "input":
            state["user_query"],

            "output":
            draft[:100],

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