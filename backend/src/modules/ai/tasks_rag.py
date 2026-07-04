"""RAG 问答任务（Celery Worker 消费）"""

from src.shared.queue import celery_app


@celery_app.task(bind=True, max_retries=2, default_retry_delay=10)
def process_ask(self, user_id: str, question: str, top_k: int = 5):
    """
    RAG 问答管线：
    1. Query Rewrite（查询改写）
    2. Embedding 检索（pgvector）
    3. Rerank 重排序
    4. Augment（Prompt 拼接 + 参考资料注入）
    5. Generate（LLM 生成答案 + [来源N] 标记）
    6. Post-process（引用解析 + 幻觉检测 + 兜底）

    Returns:
        { "answer": "...", "sources": [...], "tokens_used": 0 }
    """
    try:
        # TODO: Sprint 2 实现
        pass
    except Exception as e:
        raise self.retry(exc=e)
