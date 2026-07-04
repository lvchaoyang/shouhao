"""回访推送定时任务"""

from src.shared.queue import celery_app


@celery_app.task
def send_weekly_revisit():
    """每周推送：未读收藏回顾"""
    ...


@celery_app.task
def send_daily_recommend():
    """每日推送：随机推荐一篇"""
    ...
