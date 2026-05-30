import time
import ollama

from state import MultiAgentState


def critic_agent(
    state: MultiAgentState
):

    start_time = time.time()

    draft = state.get(
        "writer_draft",
        ""
    )

    if not draft:

        state["approved"] = False

        state["revision_needed"] = True

        state["critique_feedback"] = (
            "No draft generated."
        )

        state[
            "trace_logs"
        ].append(

            {

                "agent":
                "critic",

                "input":
                "writer_draft",

                "output":
                "No draft generated",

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

    prompt = f"""
You are a critic agent.

Review this answer.

User Question:
{state["user_query"]}

Answer:
{draft}

Check:

1. Does it answer the question?
2. Is it factually consistent with evidence?
3. Is it clear?
4. Is it concise?

Reply ONLY:

APPROVED

or

REVISE: <reason>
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

        review = (
            response["message"]["content"]
        )

        if review.startswith(
            "APPROVED"
        ):

            state["approved"] = True

            state["revision_needed"] = False

            state["final_answer"] = draft

        else:

            state["approved"] = False

            state["revision_needed"] = True

        state["critique_feedback"] = review

        state[
            "trace_logs"
        ].append(

            {

                "agent":
                "critic",

                "input":
                state["user_query"],

                "output":
                review[:100],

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

    except Exception:

        state["approved"] = True

        state["revision_needed"] = False

        state["final_answer"] = draft

        state["critique_feedback"] = (
            "Critic failed."
        )

        state[
            "trace_logs"
        ].append(

            {

                "agent":
                "critic",

                "input":
                state["user_query"],

                "output":
                "Critic failed",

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