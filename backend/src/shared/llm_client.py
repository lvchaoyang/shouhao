"""
LLM API 统一调用层

支持：
- 豆包（主力）：chat / embedding / asr
- DeepSeek（备选）：chat fallback

特性：
- 自动 fallback：豆包不可用时切换到 DeepSeek
- 统一接口：上层业务不感知底层模型切换
- Token 计数：每次调用返回 token 消耗
"""

import json
import time
from dataclasses import dataclass
from typing import Optional

import httpx
import structlog

from src.shared.config import settings

logger = structlog.get_logger()


@dataclass
class LLMResponse:
    text: str
    model: str
    tokens_used: int
    latency_ms: float


class LLMClient:
    """统一 LLM 调用层"""

    def __init__(self):
        self._http = httpx.AsyncClient(timeout=60.0)

    # ---- Chat (摘要/分类/标签/问答) ----

    async def chat(
        self,
        messages: list[dict],
        temperature: float = 0.3,
        max_tokens: int = 1024,
        model: str | None = None,
    ) -> LLMResponse:
        """对话补全，自动 fallback"""
        t0 = time.monotonic()
        model = model or settings.DOUBAO_MODEL_CHAT

        # Try primary (豆包)
        try:
            return await self._doubao_chat(messages, temperature, max_tokens, model, t0)
        except (httpx.TimeoutException, httpx.HTTPStatusError) as e:
            logger.warning("doubao_chat_failed", error=str(e), fallback="deepseek")

        # Fallback (DeepSeek)
        try:
            return await self._deepseek_chat(messages, temperature, max_tokens, t0)
        except Exception as e:
            logger.error("llm_chat_all_failed", error=str(e))
            raise

    async def _doubao_chat(self, messages, temperature, max_tokens, model, t0) -> LLMResponse:
        resp = await self._http.post(
            f"{settings.DOUBAO_BASE_URL}/chat/completions",
            headers={"Authorization": f"Bearer {settings.DOUBAO_API_KEY}"},
            json={
                "model": model,
                "messages": messages,
                "temperature": temperature,
                "max_tokens": max_tokens,
            },
        )
        resp.raise_for_status()
        data = resp.json()
        return LLMResponse(
            text=data["choices"][0]["message"]["content"],
            model=model,
            tokens_used=data.get("usage", {}).get("total_tokens", 0),
            latency_ms=(time.monotonic() - t0) * 1000,
        )

    async def _deepseek_chat(self, messages, temperature, max_tokens, t0) -> LLMResponse:
        resp = await self._http.post(
            f"{settings.DEEPSEEK_BASE_URL}/chat/completions",
            headers={"Authorization": f"Bearer {settings.DEEPSEEK_API_KEY}"},
            json={
                "model": settings.DEEPSEEK_MODEL,
                "messages": messages,
                "temperature": temperature,
                "max_tokens": max_tokens,
            },
        )
        resp.raise_for_status()
        data = resp.json()
        return LLMResponse(
            text=data["choices"][0]["message"]["content"],
            model=settings.DEEPSEEK_MODEL,
            tokens_used=data.get("usage", {}).get("total_tokens", 0),
            latency_ms=(time.monotonic() - t0) * 1000,
        )

    # ---- Embedding ----

    async def embed(self, text: str) -> list[float]:
        """文本向量化（仅豆包）"""
        resp = await self._http.post(
            f"{settings.DOUBAO_BASE_URL}/embeddings",
            headers={"Authorization": f"Bearer {settings.DOUBAO_API_KEY}"},
            json={
                "model": settings.DOUBAO_MODEL_EMBED,
                "input": text,
            },
        )
        resp.raise_for_status()
        data = resp.json()
        return data["data"][0]["embedding"]

    # ---- Structured Output ----

    async def chat_json(
        self,
        messages: list[dict],
        temperature: float = 0.1,
    ) -> dict:
        """要求 LLM 返回 JSON，自动解析和重试"""
        # Add JSON instruction to system prompt
        msgs = [
            {
                "role": "system",
                "content": "你是一个 JSON 输出助手。请始终返回合法的 JSON 对象，不要包含 markdown 代码块标记。",
            },
            *messages,
        ]

        resp = await self.chat(msgs, temperature=temperature, max_tokens=512)

        # Try to parse JSON
        text = resp.text.strip()
        # Strip markdown code fences if present
        if text.startswith("```"):
            text = text.split("\n", 1)[1] if "\n" in text else text[3:]
            if text.endswith("```"):
                text = text[:-3]

        try:
            return json.loads(text)
        except json.JSONDecodeError:
            logger.warning("llm_json_parse_failed", raw=resp.text[:200])
            # Retry once
            retry = await self.chat(
                [*msgs, {"role": "user", "content": "请重新返回合法的 JSON，不要包含任何其他文字。"}],
                temperature=0.0,
                max_tokens=512,
            )
            return json.loads(retry.text.strip().strip("`").strip())

    async def close(self):
        await self._http.aclose()


# Global instance
llm_client = LLMClient()
