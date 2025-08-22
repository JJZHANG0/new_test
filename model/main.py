import os, requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, Dict, Any

# 环境变量可覆盖
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434")
MODEL_NAME = os.getenv("MODEL_NAME", "qwen2.5:7b")

app = FastAPI(title="Local LLM (Ollama) - Simple API")

class Query(BaseModel):
    prompt: str
    options: Optional[Dict[str, Any]] = None  # 可选：温度/最大tokens等

def generate_text(prompt: str, options: Optional[Dict[str, Any]] = None) -> str:
    """调用本地 Ollama /api/generate 获取模型输出"""
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": options or {}
    }
    try:
        r = requests.post(f"{OLLAMA_URL}/api/generate", json=payload, timeout=120)
        r.raise_for_status()
        data = r.json()
        return data.get("response", "").strip()
    except requests.RequestException as e:
        raise HTTPException(status_code=502, detail=f"Ollama request failed: {e}")

@app.post("/chat/")
def chat(query: Query):
    reply = generate_text(query.prompt, query.options)
    return {"prompt": query.prompt, "response": reply, "model": MODEL_NAME}

@app.get("/health")
def health():
    try:
        r = requests.get(f"{OLLAMA_URL}/api/tags", timeout=5)
        r.raise_for_status()
        return {"ok": True, "ollama": OLLAMA_URL, "model": MODEL_NAME}
    except requests.RequestException as e:
        raise HTTPException(status_code=503, detail=f"Ollama not reachable: {e}")