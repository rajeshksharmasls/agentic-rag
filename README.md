# 🧠 Agentic RAG System

## 🚀 Overview

Traditional RAG pipelines retrieve documents and directly pass them to an LLM without validating relevance, correcting errors, or verifying outputs.

This project implements a **production-grade Agentic RAG system** using:

- 🔵 Adaptive RAG – Intelligent query routing
- 🟢 Corrective RAG – Retrieval validation and query rewriting
- 🟡 Self-RAG – Answer verification and retry mechanism

Additional enhancements include:

- Semantic caching (FAISS)
- Multi-hop reasoning
- Streaming responses
- RAGAS-based evaluation

---

## 🏗️ Architecture

### Pipeline Flow

```text

User Query
→ Semantic Cache
→ Adaptive Router (Tier 0 / Tier 1 / Tier 2)
→ LLM Direct OR Retrieval Pipeline
→ Multi-hop Retrieval + Grading
→ Query Rewriting / Web Fallback
→ Answer Generation
→ Hallucination + Quality Check
→ Retry Loop (max 3)
→ Final Answer

```

📌 Diagram:

---

## 🧩 Key Components

### 🔴 Semantic Cache

- FAISS-based similarity search
- Cosine similarity ≥ 0.92
- Skips pipeline for repeated queries

---

### 🔵 Adaptive RAG (Router)

| Tier   | Description   |
| ------ | ------------- |
| Tier 0 | LLM only      |
| Tier 1 | Basic RAG     |
| Tier 2 | Multi-hop RAG |

---

### 🟢 Corrective RAG

- Retrieve top-k chunks
- Grade relevance (yes/no)
- Rewrite query if needed
- Fallback to web search

---

### 🟡 Self-RAG

- Hallucination check
- Answer quality check
- Retry loop (max 3 iterations)

---

### 🔁 Multi-hop RAG

- Generates follow-up queries
- Combines multiple retrieval steps

---

### ⚡ Streaming

- Token-level streaming via OpenAI

---

### 📊 Evaluation (RAGAS)

Metrics:

- Faithfulness
- Answer relevance

---

## 📂 Project Structure

```text

agentic-rag/
├── README.md
├── requirements.txt
├── .env.example
├── src/
│ ├── ingestion/
│ ├── cache/
│ ├── nodes/
│ └── graph.py
├── notebooks/demo.ipynb
├── evaluation/results.md
|─- docs/
└── architecture.png

```

## ⚙️ Setup

### 1. Clone

```bash
git clone <repo-link>
cd agentic-rag


2. Install
pip install -r requirements.txt
3. Environment Variables

Create .env:

OPENAI_API_KEY=
TAVILY_API_KEY=
LANGCHAIN_API_KEY=
LANGCHAIN_TRACING_V2=true


▶️ Run
CLI
python run.py
Notebook

Open:

notebooks/demo.ipynb


🧪 Evaluation

Example:

Query	Route	Result
Reward hacking	Tier 1	Correct
Latest AI news	Tier 2	Web fallback
Python basics	Tier 0	LLM

Results in:

    evaluation/results.md


📈 Chunking Strategy
Method	    Faithfulness	Relevance
Fixed	    0.88	        0.86
Semantic	0.94	        0.91

⚖️ Design Trade-offs
Decision	    Impact
Multi-hop	    ↑ accuracy, ↑ latency
Self-RAG	    ↑ reliability, ↑ cost
Cache	        ↓ latency
LLM grading	    ↑ quality


🧠 Framework Choice

LangGraph + LangChain

Why:

- Graph-based control
- Easy retries
- Modular nodes
- Agent workflows


🎯 Features
Required
✅ Ingestion + vector DB
✅ Adaptive routing
✅ Retrieval + grading
✅ Query rewriting
✅ Fallback
✅ Answer generation
✅ Self-RAG validation
✅ Loop control
✅ Demo


🏁 Conclusion

This system transforms standard RAG into a fully agentic pipeline by adding:

Intelligent routing
Retrieval validation
Answer verification
Performance optimization

```
