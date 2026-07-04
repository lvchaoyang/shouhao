"""输入模块 — 链接/文件/文字/语音"""

from fastapi import APIRouter

router = APIRouter()


@router.post("/link")
async def ingest_link(url: str, note: str | None = None):
    """提交链接收藏 → 入队 AI 整理"""
    ...


@router.post("/file")
async def ingest_file():
    """上传文件（PDF/Word/图片）→ 入队 AI 整理"""
    ...


@router.post("/text")
async def ingest_text(content: str):
    """提交文字笔记 → 入队 AI 整理"""
    ...


@router.post("/voice")
async def ingest_voice():
    """上传语音 → ASR 转文字 → 入队 AI 整理"""
    ...


@router.get("/{task_id}/status")
async def ingest_status(task_id: str):
    """查询处理状态"""
    ...
