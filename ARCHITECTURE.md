# Multi-Agent System Architecture

## Architecture Overview

The system follows LangGraph's Supervisor Pattern where a Supervisor Agent coordinates multiple specialized agents through a shared state.

```text
                    User Query
                         |
                         v
                 +---------------+
                 |  Supervisor   |
                 +---------------+
                         |
        -------------------------------------
        |                 |                 |
        v                 v                 v
   Research         Analysis           Writer
        \               |                 /
         \              |                /
          \             |               /
           -----------------------------
                         |
                         v
                 +---------------+
                 |    Critic     |
                 +---------------+
                         |
                         v
                    Final Answer
```

---

# Supervisor Pattern

The Supervisor Agent is responsible for controlling execution flow.

Responsibilities:

* Determine which agent executes next
* Route tasks dynamically
* Manage critique loops
* Dispatch parallel research tasks
* Terminate execution when approved

Routing Examples:

### Research Query

```text
User
→ Supervisor
→ Research
→ Writer
→ Critic
→ Final Answer
```

### Analysis Query

```text
User
→ Supervisor
→ Analysis
→ Writer
→ Critic
→ Final Answer
```

### Research + Analysis Query

```text
User
→ Supervisor
→ Research
→ Analysis
→ Writer
→ Critic
→ Final Answer
```

---

# Shared State Design

All agents communicate through a shared state.

Key Fields:

```python
user_query
memory
messages

research_findings
research_findings_1
research_findings_2
merged_research

subtasks
parallel_results

analysis_result

writer_draft

critique_feedback
approved
revision_needed

next_agent

critique_count
retry_count

tool_results

trace_logs

final_answer
```

Benefits:

* Structured communication
* No free-form handoffs
* Consistent agent interaction
* Easy debugging and observability

---

# Agent Communication

## Research Agent

Input:

* user_query

Output:

* research_findings

---

## Analysis Agent

Input:

* research_findings

Output:

* analysis_result

---

## Writer Agent

Input:

* research_findings
* analysis_result

Output:

* writer_draft

---

## Critic Agent

Input:

* writer_draft
* user_query

Output:

* critique_feedback
* approved
* revision_needed

---

# Critic Loop

The Critic Agent validates:

* Accuracy
* Completeness
* Relevance
* Clarity

If issues are found:

```text
Writer
→ Critic
→ Writer
→ Critic
```

Maximum Revision Cycles:

```text
2
```

This prevents infinite execution loops.

---

# Parallel Execution

To satisfy the parallel execution requirement, the system supports multiple research agents working simultaneously.

Example Query:

```text
Compare Tesla revenue growth and Tata Motors revenue growth
```

Generated Subtasks:

```text
Research Agent 1
→ Tesla Revenue Growth

Research Agent 2
→ Tata Motors Revenue Growth
```

Execution Flow:

```text
Supervisor
→ Parallel Dispatch
→ Research Agent 1
→ Research Agent 2
→ Merge Research
→ Analysis
→ Writer
→ Critic
→ Final Answer
```

Benefits:

* Faster evidence collection
* Better comparison tasks
* Improved multi-source synthesis

---

# Observability and Tracing

The system records execution traces for every agent.

Tracked Information:

* Agent Name
* Input
* Output
* Execution Time

Example:

```text
TRACE LOGS

parallel_research | 0 ms

analysis | 46460 ms

writer | 66689 ms

critic | 1413 ms
```

This improves debugging, transparency, and performance analysis.

---

# Trade-Off Analysis

## Latency vs Quality

Advantages:

* Better answer quality
* Improved reasoning
* Dedicated answer validation
* Stronger evidence synthesis

Disadvantages:

* Increased latency
* More LLM calls
* Higher computational cost

---

## Parallel vs Sequential Execution

Sequential Execution:

* Simpler workflow
* Lower resource usage
* Slower for multi-topic queries

Parallel Execution:

* Faster information gathering
* Better handling of comparison tasks
* Increased orchestration complexity

---

# End-to-End Use Case

## Investment Research Assistant

Capabilities:

* Company analysis
* Revenue comparison
* Financial performance evaluation
* Growth outlook analysis
* Investment memo generation

Example Queries:

* Analyze Tesla's financial performance and growth outlook.
* Compare Tesla revenue growth and Tata Motors revenue growth.
* Prepare an investment research memo for Tata Motors.

---

# Conclusion

The Multi-Agent Investment Research Assistant demonstrates how specialized agents coordinated through LangGraph can improve answer quality, reasoning capability, and validation compared to a traditional single-agent architecture. The primary trade-off is increased latency and computational cost due to additional agent coordination and LLM invocations.
