import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)







import json
import time
import pandas as pd

from agent.graph import agent_graph


# =====================================
# LOAD DATASET
# =====================================

with open(
    "evaluation/golden_qa.json",
    "r",
    encoding="utf-8"
) as f:

    golden_data = json.load(f)


results = []

total_latency = 0


# =====================================
# EVALUATION LOOP
# =====================================

for item in golden_data:

    question = item["question"]

    print("\n" + "=" * 60)
    print("QUESTION:", question)

    state = {

        "user_query": question,

        "memory": [],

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

    try:

        start = time.time()

        result = agent_graph.invoke(
            state
        )

        latency = round(
            time.time() - start,
            2
        )

        answer = result.get(
            "final_answer",
            ""
        )

        print(
            "LATENCY:",
            latency,
            "seconds"
        )

        total_latency += latency

    except Exception as e:

        answer = f"ERROR: {str(e)}"

        latency = 0

        print(answer)

    results.append({

        "question": question,

        "answer": answer,

        "ground_truth": item[
            "ground_truth"
        ],

        "latency_seconds": latency
    })


# =====================================
# SAVE RESULTS
# =====================================

df = pd.DataFrame(
    results
)

df.to_csv(
    "evaluation_results.csv",
    index=False
)

print("\n" + "=" * 60)

print(
    "Results saved to evaluation_results.csv"
)

avg_latency = round(

    total_latency
    /
    len(golden_data),

    2
)

print(
    "Average Latency:",
    avg_latency,
    "seconds"
)