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
→ Router (Tier 0 / 1 / 2)
→ Retrieval / Multi-hop
→ Document Grading
→ Query Rewrite (if needed)
→ Answer Generation
→ Self-RAG Validation
→ Cache Update
→ Final Output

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
│   ├── ingestion/
│   │   ├── loader.py
│   │   ├── chunker.py
│   │   └── indexer.py
│   ├── nodes/
│   │   ├── router.py
│   │   ├── retriever.py
│   │   ├── grader.py
│   │   ├── rewriter.py
│   │   ├── generator.py
│   │   ├── fallback.py
│   │   └── self_rag.py
│   └── graph.py
├── notebooks/
│   └── demo.ipynb
└── evaluation/
├── notebooks/
│__ docs/
    └── architecture_diagram.png
```

## ⚙️ Setup

### 1. Clone

```bash
git clone https://github.com/rajeshksharmasls/agentic-rag.git
cd agentic-rag
```

### 2. Install

```bash
pip install -r requirements.txt
```

### 3. Environment Variables

Create .env:

```bash
OPENAI_API_KEY=<your_openai_api_key_here>
TAVILY_API_KEY=<your_tavily_api_key_here>
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=<your_langchain_api_key_here>

```

### ▶️ Run

CLI

```bash
python run.py
```

Notebook

Open:

notebooks/demo.ipynb

### 🧪 Evaluation

Example:

Query Route Result

- Reward hacking Tier 1 Correct
- Latest AI news Tier 2 Web fallback
- Python basics Tier 0 LLM

Results in:

    evaluation/results.md

### Semantic Cache

FAISS-based cosine similarity cache (threshold 0.92) avoids redundant LLM calls.

### Multi-hop RAG

Two-stage retrieval:

1. Initial retrieval
2. LLM-generated follow-up query

### Self-RAG

Hallucination + usefulness check with retry loop.

### Streaming

Token streaming enabled via OpenAI streaming API.

### Evaluation

RAGAS used for:

- Faithfulness
- Answer relevance

### 📈 Chunking Strategy

Method Faithfulness Relevance

- Fixed 0.88 0.86
- Semantic 0.94 0.91

### ⚖️ Design Trade-offs

- Decision Impact
- Multi-hop ↑ accuracy, ↑ latency
- Self-RAG ↑ reliability, ↑ cost
- Cache ↓ latency
- LLM grading ↑ quality

### 🧠 Framework Choice

LangGraph + LangChain

Why:

- Graph-based control
- Easy retries
- Modular nodes
- Agent workflows

### Why LangGraph?

Chosen for explicit control over:

- routing
- retries
- multi-agent orchestration

### Chunking Strategy

Semantic chunking improved retrieval relevance by ~6%

### Trade-offs

- Slight latency increase due to multi-hop retrieval
- Higher cost due to grading loops
- Improved accuracy justified cost

### 🎯 Features Required

- ✅ Ingestion + vector DB
- ✅ Adaptive routing
- ✅ Retrieval + grading
- ✅ Query rewriting
- ✅ Fallback
- ✅ Answer generation
- ✅ Self-RAG validation
- ✅ Loop control
- ✅ Demo

### 🏁 Conclusion

This system transforms standard RAG into a fully agentic pipeline by adding:

- Intelligent routing
- Retrieval validation
- Answer verification
- Performance optimization
