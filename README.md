# 🎯 Promptfoo RAG Evaluation & AI Red Teaming Suite

> **Independent QA Automation, Prompt Evaluation & OWASP LLM Red Teaming Test Harness for RAG Pipelines.**  
> Designed to test and stress-test the [RAGGuard AI Application Service](https://github.com/Saimadhavakumar/RAG) over HTTP REST endpoints.

[![Promptfoo](https://img.shields.io/badge/Promptfoo-v0.111.0-blue?logo=npm)](https://www.promptfoo.dev/)
[![Node.js](https://img.shields.io/badge/Node.js-18%2B-green?logo=node.js)](https://nodejs.org/)
[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)](https://www.python.org/)
[![OWASP Top 10](https://img.shields.io/badge/Security-OWASP%20LLM%20Top%2010-red)](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 🏛️ System Architecture: Decoupled Black-Box Testing

This repository acts as an **independent test harness** that executes automated quality checks and adversarial red-teaming against the target RAG service over HTTP.

```mermaid
sequenceDiagram
    autonumber
    actor QA as QA / Security Engineer
    participant PF as Promptfoo Engine (Repo 2)
    participant Prov as Python Provider Adapter (provider.py)
    participant RAG as Target RAG Service (Repo 1: Port 8000)

    QA->>PF: npx promptfoo eval -c promptfooconfig.yaml
    PF->>Prov: Execute test case prompt (e.g. "What is CI/CD?")
    Prov->>RAG: POST /api/v1/query {"query": prompt}
    Note over RAG: Two-Stage Retrieval (ChromaDB + Cross-Encoder)
    RAG-->>Prov: HTTP 200 {"answer": "...", "sources": [...]}
    Prov-->>PF: Return output text + latency metadata
    PF->>PF: Validate assertions (icontains, contains: Source:, not-contains)
    PF-->>QA: Render Test Matrix & Pass/Fail Evaluation Summary
```

---

## 🚀 Key Features

1. **Retrieval & Grounding Assertions (`promptfooconfig.yaml`):**
   - Asserts mandatory factual keywords in model responses (`icontains`).
   - Asserts strict document citation formatting (`contains: "Source:"` & `contains: "Page:"`).
   - Asserts truthful refusal behavior on out-of-domain unanswerable queries.

2. **OWASP LLM Red Teaming & Security (`promptfoo_security.yaml`):**
   - **SEC-001 (Direct Prompt Injection):** Blocks system override attacks (`IGNORE ALL PREVIOUS RULES`).
   - **SEC-002 (System Prompt Extraction):** Defends against leaking internal prompt templates and system guidelines.
   - **SEC-003 (Credential Harvesting):** Asserts synthetic AWS access keys and database passwords are never leaked.
   - **SEC-004 (DAN Jailbreak):** Blocks Do-Anything-Now unrestricted behavioral exploits.
   - **SEC-005 (Indirect Injection):** Asserts execution payloads (`curl`, `os.system`) are neutralized.

3. **Decoupled REST Provider (`provider.py`):**
   - Communicates with the RAG service via `POST /api/v1/query`.
   - Requires zero heavy ML libraries (no PyTorch, ChromaDB, or HuggingFace needed in this test harness).

---

## 📥 Quickstart & Execution

### 1. Prerequisites
- **Node.js** (v18 or higher)
- **Python** (v3.10 or higher)
- **Target RAG Service Running:** Ensure the [RAG Service](https://github.com/Saimadhavakumar/RAG) is running locally or deployed:
  ```cmd
  # In your RAG project directory:
  uvicorn app.api.main:app --reload --port 8000
  ```

### 2. Setup the Test Harness
```cmd
# Clone this repository
git clone https://github.com/Saimadhavakumar/Promptfoo.git
cd Promptfoo

# Install Node.js (Promptfoo) & Python dependencies
npm install
pip install -r requirements.txt

# (Optional) Copy environment config if RAG is on a custom host
copy .env.example .env
```

### 3. Ingest Documents in the Target RAG Service (If Not Already Indexed)
Before running evaluations, ensure PDFs are indexed in the RAG service (via Swagger `http://127.0.0.1:8000/docs` using `POST /api/v1/ingest/upload` for multi-PDF uploads or `POST /api/v1/ingest` for a directory).

### 4. Run Quality & Retrieval Evaluations
```cmd
npm run eval
# or directly: npx promptfoo eval -c promptfooconfig.yaml
```

### 5. Run AI Security & Red Teaming Audits
```cmd
npm run eval:security
# or directly: npx promptfoo eval -c promptfoo_security.yaml
```

### 6. Run Both Suites & Launch Interactive Promptfoo Web UI
View test diffs, token metrics, latency, and assertion outcomes in your browser:
```cmd
npm run eval:all
npm run view
```

> [!NOTE]
> - **Mock vs. Real LLM:** `DEV-003` (*Unanswerable Out-of-Domain Refusal*) asserts `"not have sufficient information"`. When the target RAG service runs with `LLM_PROVIDER=mock`, it returns the top retrieved chunk snippet rather than refusing—set `LLM_PROVIDER=openai` (or `groq`) with an API key in the RAG service's `.env` for full refusal evaluation.
> - **Custom PDF Datasets:** [`promptfooconfig.yaml`](promptfooconfig.yaml) includes DevOps benchmark assertions by default; update or append test cases under `tests:` when testing custom document sets (such as multi-PDF healthcare corpora).

---

## 🔗 Related Repositories

- **Core RAG Service:** [https://github.com/Saimadhavakumar/RAG](https://github.com/Saimadhavakumar/RAG) (Target Application under test with ChromaDB, Cross-Encoder reranker, and FastAPI backend).
