from __future__ import annotations
from typing import Any, Dict
from langchain_openai import ChatOpenAI

from src.config import OPENAI_API_KEY, OPENAI_MODEL

def build_llm(model: str | None = None, temperature: float = 0.1) -> ChatOpenAI:
    model_name = model or OPENAI_MODEL
    return ChatOpenAI(model=model_name, temperature=temperature, api_key=OPENAI_API_KEY)

def complete_json(llm: ChatOpenAI, system: str, user: str) -> Dict[str, Any]:
    """Generic helper to request JSON outputs (with LC's structured output if desired)."""
    # Using simple content parsing; production can use PydanticTool/JSONMode
    resp = llm.invoke([{"role": "system", "content": system},
                       {"role": "user", "content": user}])
    import json
    txt = resp.content if isinstance(resp.content, str) else str(resp.content)
    # naive JSON extraction
    start = txt.find("{")
    end = txt.rfind("}")
    payload = txt[start:end+1] if start >= 0 and end > start else "{}"
    try:
        return json.loads(payload)
    except Exception:
        return {"raw": txt}
