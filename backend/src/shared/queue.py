"""Celery 异步任务队列"""

from celery import Celery

from src.shared.config import settings

celery_app = Celery(
    "shouhao",
    broker=settings.REDIS_URL,
    backend=settings.REDIS_URL,
    include=[
        "src.modules.ai.tasks_ingest",   # AI 整理任务
        "src.modules.ai.tasks_rag",      # RAG 问答任务
        "src.modules.revisit.tasks",     # 回访推送任务
    ],
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="Asia/Shanghai",
    enable_utc=True,
    task_track_started=True,
    task_time_limit=120,      # 单个任务超时 2 分钟
    task_soft_time_limit=90,  # 软超时 1.5 分钟
    worker_concurrency=2,     # 2 个并发 worker
)
