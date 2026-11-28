from __future__ import annotations

import json
import os
from typing import Any

import requests


class LLMClient:
    def __init__(
        self,
        provider: str | None = None,
        model: str | None = None,
        api_key: str | None = None,
        ollama_url: str | None = None,
        timeout: int = 120,
    ) -> None:
        self.provider = (provider or os.getenv("LLM_PROVIDER", "ollama")).lower()
        self.model = model or os.getenv("LLM_MODEL")
        self.api_key = api_key or os.getenv("LLM_API_KEY") or os.getenv("OPENAI_API_KEY")
        self.ollama_url = ollama_url or os.getenv("OLLAMA_URL", "http://localhost:11434")
        self.timeout = timeout

        if self.provider == "openai" and not self.model:
            self.model = "gpt-4o-mini"
        if self.provider == "ollama" and not self.model:
            self.model = "qwen2.5-coder:3b"

    def chat(self, system: str, user: str, json_mode: bool = False) -> str:
        if self.provider == "openai":
            return self._openai(system, user, json_mode)
        if self.provider == "ollama":
            return self._ollama(system, user)
        raise ValueError(f"Proveedor no soportado: {self.provider}")

    def _openai(self, system: str, user: str, json_mode: bool) -> str:
        if not self.api_key:
            raise RuntimeError("Defina LLM_API_KEY/OPENAI_API_KEY para usar OpenAI.")
        url = "https://api.openai.com/v1/chat/completions"
        headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
        payload: dict[str, Any] = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            "temperature": 0.1,
        }
        if json_mode:
            payload["response_format"] = {"type": "json_object"}
        r = requests.post(url, headers=headers, json=payload, timeout=self.timeout)
        r.raise_for_status()
        return r.json()["choices"][0]["message"]["content"]

    def _ollama(self, system: str, user: str) -> str:
        url = f"{self.ollama_url}/api/generate"
        prompt = f"{system}\n\n{user}"
        payload = {"model": self.model, "prompt": prompt, "stream": False}
        r = requests.post(url, json=payload, timeout=self.timeout)
        r.raise_for_status()
        return r.json().get("response", "")
