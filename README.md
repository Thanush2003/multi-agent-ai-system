# Multi-Agent Investment Research Assistant

## Overview

This project extends a traditional Single-Agent Retrieval-Augmented Generation (RAG) system into a Multi-Agent AI System using LangGraph. The system consists of multiple specialized agents that collaborate through a shared state to answer user queries, analyze information, generate structured responses, and validate outputs before returning a final answer.

The primary use case implemented is an Investment Research Assistant capable of analyzing companies, comparing businesses, generating investment research reports, and synthesizing information from multiple sources.

---

# Multi-Agent Architecture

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

# Agent Roster

## Supervisor Agent

Responsibilities:

* Routes tasks dynamically
* Selects the next agent
* Controls workflow execution
* Handles critique loops
* Supports parallel task execution

---

## Research Agent

Tools:

* RAG Retrieval
* Web Search

Responsibilities:

* Retrieve relevant information
* Gather supporting evidence
* Perform document lookup
* Use web search when retrieval is insufficient

---

## Analysis Agent

Tools:

* Calculator Tool
* LLM Reasoning

Responsibilities:

* Analyze retrieved information
* Compare entities
* Generate insights
* Perform calculations

---

## Writer Agent

Tools:

* Llama 3

Responsibilities:

* Generate final response drafts
* Produce structured investment reports
* Organize information clearly

---

## Critic Agent

Tools:

* Llama 3

Responsibilities:

* Validate generated answers
* Detect hallucinations
* Check completeness
* Request revisions if necessary

---

# Features

* Multi-Agent Architecture
* Supervisor Pattern
* Shared State Communication
* Critic Feedback Loop
* Parallel Research Execution
* RAG + Web Search Integration
* Investment Research Memo Generation
* Observability and Trace Logging

---

# End-to-End Use Case

## Investment Research Assistant

Capabilities:

* Analyze company performance
* Compare companies
* Generate investment reports
* Evaluate growth outlook
* Combine RAG knowledge with web information
* Validate responses before final delivery

Example Queries:

* Analyze Tesla's financial performance and growth outlook.
* Compare Tesla revenue growth and Tata Motors revenue growth.
* Prepare an investment research memo for Tata Motors.
* Analyze Reliance Industries business growth and investment outlook.

---

# Evaluation Summary

| Metric                 | Single Agent    | Multi Agent            |
| ---------------------- | --------------- | ---------------------- |
| Accuracy               | Moderate        | Higher (~80%)          |
| Average Latency        | Lower           | 113.75 sec             |
| Token Cost             | Lower           | Higher                 |
| Multi-Source Reasoning | Limited         | Strong                 |
| Critique / Validation  | Reflection Only | Dedicated Critic Agent |
| Parallel Execution     | No              | Yes                    |

### Conclusion

The multi-agent architecture improved answer quality and reasoning capabilities through collaboration between specialized agents. The trade-off was increased latency and computational cost due to additional coordination and LLM invocations.

---

# Technology Stack

* Python
* LangGraph
* Ollama (Llama 3)
* Milvus Vector Database
* Docker
* Sentence Transformers
* RAG Pipeline
* Web Search Integration

---

# Setup and Installation

## Clone Repository

```bash
git clone <repository-url>
cd multi-agent-system
```

## Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Start Docker Services

```bash
docker compose up -d
```

Verify running containers:

```bash
docker ps
```

Stop containers:

```bash
docker compose down
```

## Start Ollama

```bash
ollama pull llama3
ollama run llama3
```

## Run Application

```bash
python main.py
```

## Run Evaluation

```bash
python evaluation/compare.py
```
