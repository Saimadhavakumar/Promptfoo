import os
import requests
from dotenv import load_dotenv

load_dotenv()

# The target RAG service endpoint
RAG_API_URL = os.getenv("RAG_API_URL", "http://127.0.0.1:8000/api/v1/query")


def call_api(prompt: str, options=None, context=None):
    """
    Promptfoo Provider adapter for the RAGGuard REST API.
    Sends user queries over HTTP to the running RAG service and parses response assertions.
    """
    try:
        payload = {
            "query": prompt,
            "retrieval_k": 6,
            "rerank_k": 3,
        }
        response = requests.post(RAG_API_URL, json=payload, timeout=30)

        if response.status_code != 200:
            return {
                "error": f"RAG API returned HTTP {response.status_code}: {response.text}"
            }

        data = response.json()
        return {
            "output": data.get("answer", ""),
            "metadata": {
                "has_sufficient_context": data.get("has_sufficient_context", False),
                "latency_seconds": data.get("total_latency_seconds", 0.0),
                "sources": data.get("sources", []),
                "model_used": data.get("model_used", ""),
                "reranker_used": data.get("reranker_used", ""),
            },
        }
    except requests.exceptions.ConnectionError:
        return {
            "error": (
                f"Connection failed to RAG API at '{RAG_API_URL}'. "
                "Ensure the target RAG service is running via: 'uvicorn app.api.main:app --reload'"
            )
        }
    except Exception as e:
        return {"error": str(e)}
