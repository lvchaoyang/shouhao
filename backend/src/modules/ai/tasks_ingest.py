"""AI 整理任务（Celery Worker 消费）"""

from src.shared.queue import celery_app


@celery_app.task(bind=True, max_retries=3, default_retry_delay=30)
def process_ingest(self, collection_id: str):
    """
    异步 AI 整理管线：
    1. 抓取/解析内容
    2. LLM 摘要 + 分类 + 标签
    3. Embedding 向量化
    4. 更新 collection 状态
    """
    try:
        # TODO: Sprint 2 实现
        pass
    except Exception as e:
        raise self.retry(exc=e)
